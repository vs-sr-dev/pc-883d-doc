# 09 — Opening Director

```
$ python tools/director.py 883/dati/SLOT.DXR --map
$ python tools/director.py 883/dati/menuDir7.dxr --map
$ python tools/director.py 883/883.exe --overlay --map
$ python tools/director.py 883/dati/VR.EXE --overlay --map
```
Saved: [notes/director-map-SLOT.txt](../notes/director-map-SLOT.txt),
[notes/director-map-VRMAC.txt](../notes/director-map-VRMAC.txt),
[notes/director-map-menuDir7.txt](../notes/director-map-menuDir7.txt),
[notes/director-map-883exe.txt](../notes/director-map-883exe.txt),
[notes/director-map-VRexe.txt](../notes/director-map-VRexe.txt).

No disc in this collection has contained a Macromedia Director file before, so
`director.py` was written from the container up. This chapter is the container.
[10](10-three-movies-and-a-stub.md) is what is inside it.

## The container

A Director movie is **RIFX** — IFF with big-endian lengths. On Windows the whole
file is byte-swapped instead, which produces a file whose first four bytes read
`XFIR`, whose lengths are little-endian, and whose four-character chunk tags are
themselves reversed: `imap` is stored `pami`, `mmap` is stored `pamm`, `CASt` is
stored `tSAC`. The codec tag after the outer length reads `39VM`, which is
`MV93` reversed, and `MV93` is Director's own marker from version 4 through 8.

All five containers on this disc are `XFIR`.

Chunks are not found by scanning. `imap` sits immediately after the 12-byte
outer header and holds the file offset of `mmap`; `mmap` is the memory map —
a header giving entry count and stride, then one 20-byte entry per chunk with a
tag, a length, a file offset and a flags word. Everything else is addressed
through those entries. A scanning reader finds `snd ` inside compressed bitmap
data and invents chunks; `director.py` never searches.

```
imap entries    : 1   file version field: 1406
mmap at         : offset 44
mmap props/entry: 24 / 20 bytes
mmap used/max   : 3624 / 5166
```

## The version field, and how it was calibrated

`imap` carries a file-version number. On this disc it takes two values, and the
two projectors calibrate it without any outside knowledge:

| container | `fileVersion` | the PE around it says |
|---|---:|---|
| `dati/VR.EXE` overlay | **1223** | `Projector Skeleton`, `6.5r1`, © 1985-1997 |
| `883.exe` overlay | **1406** | `Director Player`, `7.0.2r85`, © 1985-1999 |
| `dati/VRMAC.DXR` | 1406 | — |
| `dati/SLOT.DXR` | 1406 | — |
| `dati/menuDir7.dxr` | 1406 | — |

**1223 is Director 6.5 and 1406 is Director 7**, and the disc proves it itself:
each projector's version resource describes the runtime that wrote its own
overlay. That calibration is what lets [04](04-the-year-that-is-one-too-early.md)
say that two files dated September 1998 cannot be from September 1998.

## The chunk census

```
$ python tools/director.py 883/dati/menuDir7.dxr --map
```

| tag | count | bytes | share |
|---|---:|---:|---:|
| `BITD` | 230 | 14,925,673 | 97.45 % |
| `sndS` | 3 | 117,668 | 0.77 % |
| `XMED` | 5 | 88,735 | 0.58 % |
| `mmap` | 1 | 68,904 | 0.45 % |
| `VWSC` | 1 | 31,260 | 0.20 % |
| `Lscr` | 106 | 28,756 | 0.19 % |
| `CASt` | 337 | 28,026 | 0.18 % |
| `FXmp` | 1 | 6,655 | 0.04 % |
| `KEY*` | 1 | 4,056 | 0.03 % |
| `Lnam` | 2 | 3,675 | 0.02 % |
| … | | | |
| `free` | 2,293 | 0 | 0.00 % |

and the summary lines that matter:

```
entry 0 (the outer container) declares 15321562 bytes and is excluded above.
free/junk entries : 2297 of 3019 (76.1% of the map is dead space)
chunk bytes + headers: 15321218 of 15321569 file bytes (100.00%)
```

Three things fall out.

**A 15 MB Director movie is 97.45 % bitmaps.** Not sound, not video, not
script. `menuDir7.dxr` holds 230 `BITD` chunks averaging 64,894 bytes each, and
they are the interface: backgrounds, buttons, panels, the lot. The same is true
of the other two — `SLOT.DXR` is 89.39 % `BITD` and `VRMAC.DXR` is 92.04 %.

**Three-quarters of the memory map is dead.** 2,297 of 3,019 entries in
`menuDir7.dxr` are `free` or `junk`, 2,297 slots that once pointed at something
and no longer do. `SLOT.DXR` is worse at 83.1 %. Director's save was
incremental: it appended and marked the old copy free rather than rewriting, so
the map is a fossil record of the editing session. The *bytes* are gone — the
freed chunks have length zero in the map — so this is a count of erasures and
not a recovery of them.

**The map accounts for the whole file.** Chunk bytes plus 8-byte headers come to
15,321,218 of 15,321,569, which is 100.00 % to two decimals and 351 bytes short
in absolute terms. That is the tightest check available that the parse is
right, and it lands on all five containers.

The scripts, by contrast, are almost nothing: 106 `Lscr` chunks in
`menuDir7.dxr` total 28,756 bytes, **0.19 % of the file**. Everything anyone
would call the program is a fifth of one per cent of it.

## The four bugs, and why each one looked like it was working

The briefing predicted two wrong readers and said to write down why they looked
right. There were four, and they are all the same bug wearing different hats.
The rule, once it was finally written down properly:

> **The XFIR byte-swap applies to the chunk FRAMING ONLY** — the four-character
> tags, and the lengths and offsets inside `imap` and `mmap`. **Every chunk BODY
> stays big-endian.**

That rule is not obvious and it is not what "the file is byte-swapped" suggests.
Worse, breaking it never crashes. Reading a big-endian field little-endian
yields a *plausible positive integer*, and a plausible positive integer looks
like a result.

**Bug 1 — `Lnam`, the name table.** The reader printed:

```
=== Lnam chunk 3291: 17152 names ===
names read: 0 of 17152 declared
```

17,152 is `0x4300`. Read the other way it is `0x0043` = 67. The second table
said 52,480, which is `0xCD00` = 205. Both are positive, both are the right
order of magnitude for *something*, and the tool reported "0 of 17152" rather
than failing — a message that reads like a parser limitation instead of a wrong
number. What falsified it was dumping the bytes instead of trusting the field:
`00 14 00 43` at offset 16 is `namesOffset = 20, namesCount = 67` big-endian,
and 20 is exactly the header length, which is the shape a name table has to
have.

**Bug 2 — `Lscr`, the script header.** The reader put the handler count at
0x30, the literal count at 0x3A, and the tables at 0x3C and 0x44. It printed:

```
handlers, total      : 5767080
```

Every script reported **65,535 handlers**, because 0x30 is `factoryNameID` and
an ordinary non-factory script stores −1 there. 65,535 is a number. Eighty-eight
scripts times 65,535 is 5,767,080, and the tool printed it without complaint.

The real layout has `handlersCount` at 0x48 and `literalsCount` at 0x4E, and the
check that proves it rather than making it look plausible is arithmetic:

```
literalsOffset + 8 × literalsCount  must equal  literalsDataOffset
```

because the literal table is eight bytes per entry and the string data follows
it immediately. On `Lscr` 3606 that is 1,360 + 8 × 321 = 3,928, which is exactly
what the field at 0x58 holds. The tool now prints how many scripts pass:

```
literal tables self-consistent (off + 8*count == dataOff): 88 of 88
```

Three fields agreeing is a parse. Two fields that look reasonable is a guess.

**Bug 3 — `CASt`, the cast member type.** The census came out as:

```
type 16777216        158
type 184549376        69
type 251658240        27
```

Those are `0x01000000`, `0x0B000000` and `0x0F000000` — 1, 11 and 15 with the
bytes reversed. Bitmap, script and Xtra. This one had the best falsifier
available, and it is why the tool now prints it every time:

```
cross-check against the chunk census (these must be equal):
    bitmap   cast members 158   vs BITD chunks 158     agree
    sound    cast members 8     vs sndS chunks 8       agree
    palette  cast members 0     vs CLUT chunks 0       agree
```

The number of type-1 cast members must equal the number of `BITD` chunks,
because each bitmap member owns exactly one. With the wrong endianness there is
no type 1 at all and the check fails silently by producing zero on both sides of
nothing. With the right one it agrees **on all five containers**, including the
`palette`/`CLUT` pair which is 1 in `menuDir7.dxr` and 0 everywhere else.

**Bug 4 — `STXT`, the text members.** The projector's dialog came out as:

```
--- STXT 144 (301989888 bytes)
INSTALLA QUICKTIME
--- STXT 146 (33554432 bytes)
Si
```

301,989,888 is `0x12000000` = 18. `INSTALLA QUICKTIME` is eighteen characters.
33,554,432 is `0x02000000` = 2, and `Si` is two. The *text* was right because
the fallback path sliced from a fixed offset; only the declared length was
absurd, and an absurd length next to correct text is easy to read past.

There is a fifth thing that was wrong and was not a bug in the parser. The
first chunk census counted `mmap` entry 0 — the outer `RIFX` container, whose
declared length is the whole file — and so double-counted every byte and pinned
every real tag's share at half its true value. `BITD` came out as 44.68 %
instead of 89.39 %. The tool now excludes entry 0 and prints it on its own line
so the exclusion is visible rather than assumed.

## What the reader does and does not do

It reports the map, the cast, the name tables, the script sizes and literal
pools, the text members, and it locates and parses the containers embedded in
projectors. It **does not decompile Lingo bytecode**. Handler names, literal
strings, counts and sizes are a census; a census is checkable by anyone with
the file, and a decompilation is a claim about somebody's compiler.

That distinction is doing real work here. `.dxr` is a *protected* movie: the
source text is stripped at protection time and there is no `Sscr` chunk in any
of the five containers. The names survive because Lingo is late-bound and needs
its name table at runtime. So what this repository can read is exactly what the
runtime can read, and no more.
