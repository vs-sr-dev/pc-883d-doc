# 16 — Eleven Flash banners, one of them empty

```
$ python tools/swf.py 883/dati/flash --recurse
```
Saved: [notes/swf.txt](../notes/swf.txt).

`dati/flash/` holds eleven files, 239,838 bytes, **0.108 % of the disc**. It is
the smallest authored directory on it and the most uniform thing on it.

```
file              bytes  ver       stage     fps frames   tags
1.swf             47834    4     255x103   10.00    229    575
2.swf             20754    4     255x103   10.00    317    584
3.swf             31802    4     255x103   10.00    240    483
4.swf             13254    4     255x103   12.00    267    460
5.swf             28542    4     255x103   12.00    233    609
6.swf             19610    4     255x103   12.00    208    376
7.swf             12516    4     255x103   12.00    151    273
8.swf             16472    4     255x103   12.00    193    390
9.swf             14918    4     255x103   12.00    258    394
10.swf            34107    4     255x103   12.00    325    537
null.swf             29    4     255x103   12.00      1      3

distinct SWF versions : [4]
distinct stage sizes  : ['255x103']
distinct frame rates  : [10.0, 12.0]
```

**Eleven files, one stage size, one SWF version.** 255 × 103 pixels is a
banner strip — a slot on a page that something animates in. Ten numbered
animations and one placeholder.

## `null.swf`, 29 bytes

```
$ xxd 883/dati/flash/null.swf
00000000: 4657 5304 1d00 0000 7000 09f6 0000 4060  FWS.....p.....@`
00000010: 000c 0100 4302 00ff ff40 0000 00         ....C....@...

signature       : FWS  (uncompressed)
version         : 4
declared length : 29   (file is 29; match)
stage RECT      : nbits 14, twips x 0..5100 y 0..2060
stage size      : 255.0 x 103.0 px
frame rate      : 12.000 fps  (8.8 fixed: 12 + 0/256)
frame count     : 1
tags            : 3
    SetBackgroundColor     1
    ShowFrame              1
    End                    1
```

A **completely valid, completely empty** Flash movie: one frame, a background
colour, and stop. Its declared length matches its actual length exactly. It is
29 bytes and it is not a stub or a truncation — it is a deliberate object.

`SLOT.DXR`'s literal pool says what it is for:

```
Lscr 3294   \  :  track  flash  .swf  track  flash  .swf
            null  flash  null.swf  null  flash  null.swf
```

Two path-building sequences. The first assembles `flash\track<n>.swf` — or
`flash:track<n>.swf` on the Macintosh, which is why `\` and `:` are the first
two literals in the pool. The second is the constant `flash\null.swf`.

So the banner shows a numbered animation when a track is selected and
`null.swf` when nothing is. **The 29-byte file is the "nothing playing"
state**, and it exists because loading an empty movie is cheaper and more
reliable than tearing down a Flash sprite.

## Ten banners, ten tracks

There are ten numbered files and ten songs. `1.swf` through `10.swf`, and the
Lingo builds `track` + a number + `.swf`. Each banner runs 151 to 325 frames —
between 12.6 and 32.5 seconds at its own frame rate — and each is a few tens of
kilobytes.

That is the third place on this disc where the number ten appears as a
structure rather than a coincidence: ten Blue Book track entries
([06](06-blue-book-and-the-mac.md)), ten `gCanzone` globals and ten `track<n>`
literals ([11](11-the-slot-machine.md)), and ten Flash banners.

## The frame rate splits the same way the dates do

```
10 fps : 1.swf  2.swf  3.swf                     mtime 1999-09-30 19:27:50–51
12 fps : 4  5  6  7  8  9  10  null              mtime mixed
```

Cross-referencing against [03](03-twenty-days.md):

| file | fps | mtime |
|---|---:|---|
| `1.swf` | 10 | 1999-09-30 19:27:50 |
| `2.swf` | 10 | 1999-09-30 19:27:51 |
| `3.swf` | 10 | 1999-09-30 19:27:51 |
| `5.swf` | 12 | 1999-09-30 19:27:51 |
| `8.swf` | 12 | 1999-09-30 19:27:51 |
| `9.swf` | 12 | 1999-09-30 19:27:52 |
| `4.swf` | 12 | 1998-09-27 06:35:36 |
| `6.swf` | 12 | 1998-09-27 05:38:24 |
| `7.swf` | 12 | 1998-09-27 03:04:16 |
| `10.swf` | 12 | 1998-09-27 04:31:16 |
| `null.swf` | 12 | 1998-09-23 04:39:04 |

(The mtimes are as recorded. Per
[04](04-the-year-that-is-one-too-early.md) the 1998-09-2x values are one year
early, so the two passes are **1999-09-27** and **1999-09-30** — three days
apart, not a year.)

**Every 10 fps file is in the final build wave; every file from the earlier wave
is 12 fps.** Six of the ten banners were rebuilt in a three-second window on the
evening of 30 September — the same two minutes that produced `menuDir7.dxr` and
`I01web.mov` — and three of those six came out at a different frame rate from
everything that came before.

Five files were left alone: `4`, `6`, `7`, `10` and `null`. Note that `null.swf`
is four days older than the rest and never needed touching, because an empty
movie does not go out of date.

The four surviving 12 fps banners were written between 03:04 and 06:35 in the
morning, at roughly 80-minute intervals — 7, 10, 6, 4 in that order, which is
not the order of their names. Whoever made them was up all night, and it was
three days before the build.

## What the version says

Every one of the eleven is **SWF version 4**, which is the release that gave
ActionScript real variables and expressions. All ten numbered banners use it:

```
$ awk '/^file *: /{f=$NF} /DoAction/{print f, $0}' notes/swf.txt
1.swf   DoAction 27      6.swf   DoAction 32
2.swf   DoAction 46      7.swf   DoAction 24
3.swf   DoAction 37      8.swf   DoAction 25
4.swf   DoAction 45      9.swf   DoAction 29
5.swf   DoAction 41     10.swf   DoAction 61
```

Between 24 and 61 `DoAction` blocks each, 367 in total — which for a
twenty-second banner strip means script on most frames, and is the shape of
hand-animated timeline code rather than a program. `null.swf` has none, which is
the whole point of `null.swf`.

So the banners are not the dumb loops the stage size suggests. What they are
*not* is interactive with the rest of the disc: nothing in the Director side
passes them variables, and the only thing the Lingo does is build a filename and
load it.

Eleven files, 239,838 bytes, one tenth of one per cent of the disc, and they
carry the same structural fingerprint as everything else on it: **two passes
three days apart, distinguishable in a field nobody would have thought to
check.** The frame rate is not metadata anyone edits. It is what the authoring
tool was set to on the day, and it dates the file as well as the mtime does —
better, in fact, since it cannot be wrong by a year.
