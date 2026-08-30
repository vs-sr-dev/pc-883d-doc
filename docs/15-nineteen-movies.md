# 15 — Nineteen movies, and the 55 MB nobody names

```
$ python tools/mov.py 883/dati/video --recurse --summary
$ python tools/hunt.py 883 --tokens "VIDEO_0" video1 video2 --min 6 --context
$ python tools/resolve.py notes/refs-collected.txt 883
```
Saved: [notes/mov-summary.txt](../notes/mov-summary.txt),
[notes/resolve.txt](../notes/resolve.txt).

`.mov` is 53.293 % of this disc, which is the number that makes it look like a
video CD-ROM. It is not, and the codec column is why.

## The nineteen

| file | bytes | first atom | duration | video | audio | `mvhd` created |
|---|---:|---|---:|---|---|---|
| `883mach.Mov` | 6,130,519 | moov | 12.00 s | rle | QDMC | 1998-09-23 20:16:50 |
| `H883D1.Mov` | 3,607,178 | moov | 10.80 s | rle | QDMC | 1998-09-26 12:36:45 |
| `H883D2.Mov` | 3,824,182 | moov | 12.00 s | rle | QDMC | 1998-09-25 11:40:56 |
| `H883D3.Mov` | 6,805,085 | moov | 20.00 s | rle | QDMC | 1998-09-26 13:11:29 |
| `HIntro.Mov` | 8,573,755 | **mdat** | 16.00 s | rle | **twos** | 1998-09-24 20:35:10 |
| `Hexit.Mov` | 4,399,445 | moov | 8.80 s | rle | QDMC | 1998-09-26 12:05:01 |
| `Hfoto.Mov` | 4,732,100 | moov | 9.00 s | rle | QDMC | 1998-09-23 22:45:27 |
| `Hpuls.Mov` | 6,906,472 | moov | 12.90 s | rle | QDMC | 1998-09-23 22:33:43 |
| `monAzz.mov` | 1,045,184 | moov | 3.60 s | rle | — | 1998-09-18 17:07:16 |
| `monGia.mov` | 1,019,855 | moov | 3.60 s | rle | — | 1998-09-18 17:07:43 |
| `monVer.mov` | 943,394 | moov | 3.60 s | rle | — | 1998-09-18 17:08:07 |
| `I01web.mov` | 2,674,855 | moov | 47.23 s | SVQ1 | QDMC | 1998-09-30 11:18:21 |
| `I02tras.mov` | 3,164,133 | moov | 63.76 s | SVQ1 | QDMC | **1999**-09-20 13:03:56 |
| `I03bar.mov` | 1,941,576 | moov | 38.48 s | SVQ1 | QDMC | **1999**-09-20 14:02:15 |
| `I04canz.mov` | 4,326,761 | moov | 88.88 s | SVQ1 | QDMC | 1998-09-20 19:19:03 |
| `I05timid.mov` | 966,909 | moov | 19.04 s | SVQ1 | QDMC | **1999**-09-20 17:37:05 |
| `I06mill.mov` | 1,743,872 | moov | 34.88 s | SVQ1 | QDMC | **1999**-09-20 13:34:27 |
| `VIDEO_01.mov` | 22,209,674 | moov | 236.30 s | SVQ1 | QDMC | 1998-09-26 10:51:14 |
| `VIDEO_02.mov` | 33,439,199 | moov | 245.59 s | SVQ1 | QDMC | **1999**-09-24 03:07:50 |

```
files                 : 19
fast-start (moov 1st) : 18
not fast-start        : 1
total bytes           : 118454148
total duration        : 886.45 s = 14.77 min
```

**Fourteen minutes and forty-six seconds**, for 118 MB. I predicted forty
minutes, which is wrong by a factor of 2.7 and wrong in the interesting
direction: the disc is not long on video, it is *heavy* on video.

## Two codecs, two purposes

| codec | files | bytes | share of movies | duration | share of time | bytes/second |
|---|---:|---:|---:|---:|---:|---:|
| `rle` (Apple Animation) | 11 | 47,987,169 | 40.51 % | 112.30 s | 12.67 % | **427,312** |
| `SVQ1` (Sorenson Video) | 8 | 70,466,979 | 59.49 % | 774.16 s | 87.33 % | **91,024** |

Eleven of the nineteen are **Apple Animation (`rle`)**, which is a *lossless*
run-length codec. It is a terrible choice for camera footage and the correct
one for flat-shaded synthetic animation, and it costs **four and a half times
as many bytes per second** as Sorenson does here.

Those eleven are the interface. The names give them away: `Hpuls` (pulsanti,
buttons), `Hfoto` (photos), `HIntro`, `Hexit`, `H883D1/2/3` (the three-part
883D presentation), `883mach` (la macchina — the slot machine), and
`monAzz`/`monGia`/`monVer` — *azzurro*, *giallo*, *verde*, blue, yellow and
green, three 3.6-second silent clips of the same thing in three colours.

**21.589 % of this entire disc is lossless animation of a user interface.**
Twelve and a half per cent of the running time and forty per cent of the movie
bytes.

The eight Sorenson files are the content: six interviews `I01`–`I06` (web,
*trasmissione*, *bar*, *canzoni*, *timidezza*, *mille*) and the two large
videos.

Sorenson Video is QuickTime 3's flagship codec, which fits: `LEGGIMI.TXT`
demands QuickTime 3.02 and the projector checks for it. I predicted SVQ1 in at
least fifteen of nineteen, which was right about the codec and wrong about the
count, because I had not considered that most of the movies would not be
footage at all.

## The audio, and the one file that is different

Fifteen of the sixteen movies with sound use **QDesign Music (`QDMC`)** — a
heavily compressed music codec, again QuickTime 3's flagship. Three have no
audio track at all.

`HIntro.Mov` uses **`twos`**, which is uncompressed big-endian PCM.

`HIntro.Mov` is also **the only file of the nineteen that is not fast-start** —
its `mdat` comes before its `moov`, so a player must read to the end of an
8.5 MB file before it can begin.

Two anomalies, one file, and they point the same way: `HIntro.Mov` did not go
through whatever pass the other eighteen went through. Somebody exported it
once, differently, and it shipped. It is also the largest of the eleven
interface animations and the first thing the product plays.

I predicted the split would be four not-fast-start against fifteen fast-start
and that the divide would follow the naming. It is one against eighteen and it
follows nothing except that one file. The *shape* of the prediction — that the
split records production passes rather than content — survives, and one file is
a much less interesting result than four would have been.

## No duplicates

No two movies share an `mdat` size or a SHA-1. Nothing is shipped twice under
two names ([02](02-the-tree.md)).

## The 55 MB nobody names

`VIDEO_01.mov` and `VIDEO_02.mov` are 22,209,674 and 33,439,199 bytes.
Together: **55,648,873 bytes, 25.036 % of the entire data track**, and 46.98 %
of all movie bytes. They are the two longest things on the disc at 236 and 246
seconds, and they are the only two files that look like actual promotional
video.

```
$ python tools/hunt.py 883 --tokens "VIDEO_0" --min 6 --context
VIDEO_0                11
      SLOT.DXR +0x20FE7    883_machine_video_01
      SLOT.DXR +0x2104F    883_machine_video_02
        ... eight more, all of the same shape
```

Every hit is a **cast member name** inside `SLOT.DXR` — `883_machine_video_01`
through `_08`, which are bitmaps. **The string `VIDEO_01.mov` does not appear
anywhere in this tree.** Neither does `VIDEO_02.mov`.

What does appear, in `SLOT.DXR`'s literal pool:

```
Lscr 3294   monazz.mov  monVer.mov  monGia.mov  video1.mov  video2.mov
            883mach.mov  I01web.mov  I02tras.mov  I03bar.mov
            I04canz.mov  I05timid.mov  I06mill.mov
            monAzz  monVer  monGia  video1  video2  Hmac
            Int1 Int2 Int3 Int4 Int5 Int6
```

A flat list of every movie the slot machine can unlock — and in it,
`video1.mov` and `video2.mov`. Those files do not exist. Every other name in
the list resolves, ten of them only case-insensitively; these two resolve to
nothing at all.

```
$ python tools/resolve.py notes/refs-collected.txt 883
video1.mov                     ABSENT
video2.mov                     ABSENT
```

The two lists are the same length and in the same position. The obvious reading
is that the files were **renamed from `video1.mov`/`video2.mov` to
`VIDEO_01.mov`/`VIDEO_02.mov` after the Lingo was written**, and nobody updated
the script — leaving a quarter of the disc, by bytes, unreachable by the only
code that names it.

**This repository states that as the likely reading and not as a finding**, and
the reason is honest rather than cautious: `SLOT.DXR` is a protected movie, so
what can be read is its literal pool and not its bytecode. Lingo can build a
filename by concatenation at runtime, and a handler that assembles
`"VIDEO_0" & i & ".mov"` would leave no literal for `hunt.py` to find. The
string `VIDEO_0` does not occur either — the eleven hits are all cast-member
names — so there is no evidence *for* that mechanism, only the absence of
evidence against it.

What can be said flatly, in one sentence with a command behind it: **no string
in any Director movie, projector overlay, text file or configuration file on
this disc names `VIDEO_01.mov` or `VIDEO_02.mov`, and two scripts name
`video1.mov` and `video2.mov`, which are not there.**

Running the disc would settle it in thirty seconds, and
[01](01-what-this-cannot-see.md) explains why that is not on offer.

## The prior, checked

The briefing warned that the prior waiting to mug this session was "it is a
music CD, so it will be mostly video and audio", and pointed at `.mov` = 53.29 %
as the number that confirms it.

The prior is wrong, and it is wrong in a way that needed the codec column to
see. Of the 53.293 %:

- **21.589 %** of the whole disc is lossless RLE animation of the user
  interface — menus, buttons, transitions;
- **25.036 %** is two files that nothing on the disc names;
- **6.667 %** is six interviews (14,818,106 bytes) totalling 292.27 seconds —
  four minutes and fifty-two seconds.

More than half the disc is `.mov` and less than seven per cent of the disc is
video anybody would call content. The interface is bigger than the content, and
the two files that are unambiguously content are the two nothing points at.
