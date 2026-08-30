#!/usr/bin/env python3
"""swf.py -- read SWF headers and tag streams. No rendering, no ActionScript.

Eleven `.swf` files sit in `dati/flash/`, named `1.swf` through `10.swf` plus
`null.swf`. `null.swf` is 29 bytes, which is small enough that the question
"is that a valid file at all" has an answer worth writing down.

The header:

    3 bytes  'FWS' (uncompressed) or 'CWS' (zlib-compressed body, SWF 6+)
    1 byte   version
    4 bytes  file length, uncompressed, little-endian, INCLUDING the 8 bytes
             of signature+version+length itself
    RECT     the stage bounds, bit-packed: 5 bits of nbits, then four
             signed fields of nbits each, in twips (1/20 px)
    2 bytes  frame rate as 8.8 fixed point
    2 bytes  frame count

The RECT is the part that goes wrong. It is *bit*-packed, not byte-packed, and
its length depends on its own first five bits, so the frame rate and frame
count are at a byte offset that differs from file to file. A reader that
assumes a fixed offset gets a plausible frame rate on some files and nonsense
on others, and nonsense that happens to be 12 or 24 fps looks correct.

After the header, tags: a 16-bit code-and-length word where the top 10 bits are
the tag code and the bottom 6 are the length; length 0x3F means a 32-bit length
follows. Walking the tag list says what a movie actually contains -- shapes,
sounds, sprites, ActionScript blocks -- without interpreting any of it.

    python tools/swf.py FILE [FILE ...]
    python tools/swf.py DIR --recurse
    python tools/swf.py FILE --tags
"""
import argparse
import os
import struct
import sys
import zlib

TAGS = {
    0: "End", 1: "ShowFrame", 2: "DefineShape", 4: "PlaceObject",
    5: "RemoveObject", 6: "DefineBits", 7: "DefineButton",
    8: "JPEGTables", 9: "SetBackgroundColor", 10: "DefineFont",
    11: "DefineText", 12: "DoAction", 13: "DefineFontInfo",
    14: "DefineSound", 15: "StartSound", 17: "DefineButtonSound",
    18: "SoundStreamHead", 19: "SoundStreamBlock", 20: "DefineBitsLossless",
    21: "DefineBitsJPEG2", 22: "DefineShape2", 24: "Protect",
    26: "PlaceObject2", 28: "RemoveObject2", 32: "DefineShape3",
    33: "DefineText2", 34: "DefineButton2", 35: "DefineBitsJPEG3",
    36: "DefineBitsLossless2", 37: "DefineEditText", 39: "DefineSprite",
    43: "FrameLabel", 45: "SoundStreamHead2", 46: "DefineMorphShape",
    48: "DefineFont2", 56: "ExportAssets", 57: "ImportAssets",
    58: "EnableDebugger", 59: "DoInitAction", 60: "DefineVideoStream",
    61: "VideoFrame", 69: "FileAttributes", 76: "SymbolClass",
    82: "DoABC", 88: "DefineFontName",
}


class Bits(object):
    def __init__(self, data, pos):
        self.d = data
        self.byte = pos
        self.bit = 0

    def read(self, n):
        v = 0
        for _ in range(n):
            if self.byte >= len(self.d):
                return v
            b = (self.d[self.byte] >> (7 - self.bit)) & 1
            v = (v << 1) | b
            self.bit += 1
            if self.bit == 8:
                self.bit = 0
                self.byte += 1
        return v

    def read_signed(self, n):
        v = self.read(n)
        if n and (v >> (n - 1)) & 1:
            v -= 1 << n
        return v

    def align(self):
        if self.bit:
            self.bit = 0
            self.byte += 1
        return self.byte


def describe(path, show_tags=False):
    raw = open(path, "rb").read()
    print("file            : %s" % path)
    print("size            : %d bytes" % len(raw))
    sig = raw[0:3]
    if sig not in (b"FWS", b"CWS"):
        print("NOT an SWF: signature %r" % sig)
        return None
    version = raw[3]
    declared = struct.unpack_from("<I", raw, 4)[0]
    print("signature       : %s  (%s)"
          % (sig.decode("ascii"),
             "uncompressed" if sig == b"FWS" else "zlib-compressed body"))
    print("version         : %d" % version)
    print("declared length : %d   (file is %d; %s)"
          % (declared, len(raw),
             "match" if declared == len(raw) else "MISMATCH"))

    body = raw
    if sig == b"CWS":
        try:
            body = raw[:8] + zlib.decompress(raw[8:])
        except zlib.error as exc:
            print("zlib body would not decompress: %s" % exc)
            return None

    b = Bits(body, 8)
    nbits = b.read(5)
    xmin = b.read_signed(nbits)
    xmax = b.read_signed(nbits)
    ymin = b.read_signed(nbits)
    ymax = b.read_signed(nbits)
    pos = b.align()
    w = (xmax - xmin) / 20.0
    h = (ymax - ymin) / 20.0
    print("stage RECT      : nbits %d, twips x %d..%d y %d..%d"
          % (nbits, xmin, xmax, ymin, ymax))
    print("stage size      : %.1f x %.1f px" % (w, h))
    if pos + 4 <= len(body):
        rate_frac, rate_int = body[pos], body[pos + 1]
        frames = struct.unpack_from("<H", body, pos + 2)[0]
        rate = rate_int + rate_frac / 256.0
        print("frame rate      : %.3f fps  (8.8 fixed: %d + %d/256)"
              % (rate, rate_int, rate_frac))
        print("frame count     : %d   -> %.2f s at that rate"
              % (frames, frames / rate if rate else 0))
        pos += 4
    else:
        print("header truncated before frame rate")
        return None

    counts = {}
    total_tag_bytes = 0
    n = 0
    trunc = False
    while pos + 2 <= len(body):
        cl = struct.unpack_from("<H", body, pos)[0]
        code = cl >> 6
        length = cl & 0x3F
        pos += 2
        if length == 0x3F:
            if pos + 4 > len(body):
                trunc = True
                break
            length = struct.unpack_from("<I", body, pos)[0]
            pos += 4
        if pos + length > len(body):
            trunc = True
            break
        name = TAGS.get(code, "tag %d" % code)
        counts[name] = counts.get(name, 0) + 1
        total_tag_bytes += length
        n += 1
        if show_tags:
            print("    %-22s %d bytes at %d" % (name, length, pos))
        pos += length
        if code == 0:
            break

    print("tags            : %d, %d bytes of tag payload%s"
          % (n, total_tag_bytes, "  (STREAM TRUNCATED)" if trunc else ""))
    for k in sorted(counts, key=lambda x: -counts[x]):
        print("    %-22s %d" % (k, counts[k]))
    return {"path": path, "size": len(raw), "version": version,
            "w": w, "h": h, "frames": frames, "rate": rate,
            "tags": n, "counts": counts}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--tags", action="store_true")
    ap.add_argument("--recurse", action="store_true")
    args = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    except (AttributeError, ValueError):
        pass

    files = []
    for p in args.paths:
        if os.path.isdir(p) and args.recurse:
            for dp, dn, fn in os.walk(p):
                dn.sort()
                for f in sorted(fn):
                    if f.lower().endswith(".swf"):
                        files.append(os.path.join(dp, f))
        else:
            files.append(p)

    infos = []
    for i, f in enumerate(files):
        if i:
            print()
        r = describe(f, args.tags)
        if r:
            infos.append(r)

    if len(infos) > 1:
        print()
        print("=== summary ===")
        print("%-14s %8s %4s %11s %7s %6s %6s"
              % ("file", "bytes", "ver", "stage", "fps", "frames", "tags"))
        for r in infos:
            print("%-14s %8d %4d %11s %7.2f %6d %6d"
                  % (os.path.basename(r["path"]), r["size"], r["version"],
                     "%dx%d" % (r["w"], r["h"]), r["rate"], r["frames"],
                     r["tags"]))
        vers = sorted({r["version"] for r in infos})
        print()
        print("distinct SWF versions : %s" % vers)
        print("distinct stage sizes  : %s"
              % sorted({"%dx%d" % (r["w"], r["h"]) for r in infos}))
        print("distinct frame rates  : %s"
              % sorted({round(r["rate"], 3) for r in infos}))


if __name__ == "__main__":
    main()
