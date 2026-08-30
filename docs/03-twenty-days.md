# 03 — Twenty days

```
$ python tools/mtimes.py 883 --distinct
$ python tools/mtimes.py 883 --waves --gap 86400
$ python tools/mtimes.py 883 --dirs
```
Saved: [notes/mtimes-distinct.txt](../notes/mtimes-distinct.txt),
[notes/mtimes-waves-1d.txt](../notes/mtimes-waves-1d.txt),
[notes/mtimes-dirs.txt](../notes/mtimes-dirs.txt).

**This chapter reads the mtimes at face value, and the face value is wrong.**
[04](04-the-year-that-is-one-too-early.md) proves that a workstation in this
production chain had its system year set to 1998 while the year was 1999, and
that the September 1998 this chapter describes did not happen. The two chapters
are kept separate deliberately: what the mtimes literally say is a real result,
worth stating before it is corrected, because the corrected calendar is only
legible against the uncorrected one. Read them in order, and do not quote a
date from this chapter without the correction from the next.

## What survived

**118 distinct mtimes to the second, 20 distinct calendar days**, spanning
1996-10-08 22:41:22 to 1999-10-04 21:13:54 — 94,257,152 seconds, 1,090.94 days.

The briefing said "twenty distinct dates" and that is right at day granularity
and wrong at second granularity, which is worth stating because the two
readings answer different questions. Twenty days is a production calendar. A
hundred and eighteen timestamps is a set of individual write events, and the
gaps between them are what make the waves legible.

## Fifteen waves

Splitting on any gap longer than 24 hours gives fifteen clusters:

| # | from | to | files | bytes | share |
|---:|---|---|---:|---:|---:|
| 1 | 1996-10-08 22:41:22 | same second | 1 | 1,069,056 | 0.48 % |
| 2 | 1997-05-30 14:00:00 | same second | 1 | 0 | 0.00 % |
| 3 | 1997-08-15 14:00:00 | same second | 1 | 0 | 0.00 % |
| 4 | 1998-01-14 14:33:38 | same second | 1 | 7,198,006 | 3.24 % |
| 5 | 1998-03-11 16:54:22 | 16:54:26 | 9 | 27,284 | 0.01 % |
| 6 | 1998-03-26 13:00:00 | same second | 2 | 6,033,146 | 2.71 % |
| 7 | 1998-03-28 13:00:00 | same second | 1 | 4,294 | 0.00 % |
| 8 | 1998-04-15 20:54:44 | 21:34:44 | 3 | 221,713 | 0.10 % |
| 9 | 1998-09-08 20:10:02 | 20:49:00 | 58 | 39,466,994 | 17.76 % |
| 10 | 1998-09-18 19:07:20 | 19:08:18 | 3 | 3,008,433 | 1.35 % |
| 11 | 1998-09-20 15:16:58 | 1998-09-21 12:54:22 | 18 | 13,395,922 | 6.03 % |
| 12 | 1998-09-23 04:39:04 | 1998-09-27 08:51:56 | 24 | 116,270,787 | 52.31 % |
| 13 | 1999-09-17 18:38:00 | same second | 1 | 14,493,531 | 6.52 % |
| 14 | 1999-09-30 19:09:51 | 19:33:11 | 12 | 20,897,338 | 9.40 % |
| 15 | 1999-10-04 20:29:36 | 21:13:54 | 7 | 185,087 | 0.08 % |

Waves 1 through 9 are other people's software arriving: RealVR's Xtra (1),
Apple's Macintosh installer pieces (2, 3, 6, 7 — the ones at exactly 14:00:00
and 13:00:00 are Mac HFS dates, which have their own granularity habits),
Apple's Windows QuickTime installer (4), and Microsoft's Internet Explorer
distribution (5, 8, 9). Wave 9 alone is 58 files and 17.76 % of the disc, all
written inside 39 minutes on a single evening.

Waves 10 to 12 are the ones that were made here, and wave 12 is over half the
disc.

## The shape of it, at face value

Read literally, the mtimes say the product was authored in **September 1998**
and finished in **September and October 1999**, with a year of nothing in
between. Every date in this section is one year too early for the files that
came off the wrong-year machine; the corrected calendar is at the end of
[04](04-the-year-that-is-one-too-early.md):

- **1998-09-18** — three short movies, `monAzz`, `monGia`, `monVer`;
- **1998-09-20 to 09-21** — six interview movies, the five `.ivr` panorama
  descriptors, and the Internet Explorer branding package;
- **1998-09-23 to 09-27** — the bulk: eight interface animations, the two big
  videos, the five Monaco panoramas, `883d.exe`, `VR.EXE`, four Flash files,
  and finally `SLOT.DXR` at 08:51:48 on the 27th with `VRMAC.DXR` eight
  seconds behind it;
- *(a year)*
- **1999-09-17** — `ie45.sea`, Internet Explorer 4.5 for Macintosh;
- **1999-09-30 19:09:51** — `883.exe` and `AUTORUN.INF` in the same second,
  `xtras/CDPRO.X32` and `xtras/FileIo.x32` two seconds later, six Flash
  banners at 19:27, `menuDir7.dxr` at 19:30:53, `I01web.mov` at 19:33:11;
- **1999-10-04 20:29:36** — `LEGGIMI.TXT`;
- **1999-10-04 21:13:53–54** — `PICTURES/` and `CDPLUS/`, six files in two
  seconds. This is the last thing that happened, and it is the CD Extra
  directory being written.

That last wave is the mastering itself. Everything before it is production;
those six files are the Blue Book layer being laid over a finished data track,
and 44 minutes separate them from the readme.

## Three things that fall out immediately

**Only twelve files carry a 1999 date.** A projector, an autorun, two Xtras,
six Flash banners, one menu movie and one video. Everything else on the disc
that anybody made is *dated* 1998 — which chapter 04 shows is a property of one
machine's clock and not of the calendar.

**`883.exe` and the empty `AUTORUN.INF` share a timestamp to the second.**
1999-09-30 19:09:51, both. Whatever wrote the projector wrote the autorun in
the same operation. That does not tell you whether the emptiness was deliberate
— see [05](05-four-files-that-explain.md) — but it does say the file was
created by the build and not left over from something else.

**The five `.ivr` files were written before the JPEGs they point at.** The
descriptors are 1998-09-21 12:51–12:54; `Monaco01.JPG` and its four siblings
are 1998-09-25 18:48–19:20, four days later. A pointer written four days before
its target is normal enough in an authoring pipeline — the shot list existed
before the stitching finished — but it is worth noticing, and
[14](14-four-kinds-of-3d.md) picks it up.

## The directory view

```
$ python tools/mtimes.py 883 --dirs
```

| directory | files | earliest | latest | span |
|---|---:|---|---|---:|
| `dati/install/win32/it` | 57 | 1998-09-08 20:10:02 | 1998-09-21 11:40:28 | 1,092,626 s |
| `dati/video` | 19 | 1998-09-18 19:07:20 | 1999-09-30 19:33:11 | 31,881,591 s |
| `dati/flash` | 11 | 1998-09-23 04:39:04 | 1999-09-30 19:27:52 | 32,097,528 s |
| `dati/Vrmedia` | 10 | 1998-09-21 12:51:32 | 1998-09-25 19:03:14 | 367,902 s |
| `dati` | 4 | 1998-09-26 14:52:48 | 1999-09-30 19:30:53 | 32,057,285 s |
| `PICTURES` | 4 | 1999-10-04 21:13:53 | 21:13:53 | 0 s |
| `CDPLUS` | 2 | 1999-10-04 21:13:53 | 21:13:54 | 1 s |
| `xtras` | 2 | 1999-09-30 19:09:53 | 19:09:53 | 0 s |

The three directories with a span near zero are the ones that were *written*
rather than *worked in*. The three with a span near a year are the ones that
were revisited.

## A caveat this chapter cannot resolve on its own

Every number above is a FAT wall clock: local time, no zone recorded,
two-second granularity. Nothing in this material states which zone, and nothing
in it states whether the values are the disc's or an artefact of the copy that
produced this tree.

That the oldest is 1996 and that there are 118 of them is strong circumstantial
evidence they are real — a copy that rewrote timestamps would have flattened
them to one value. But circumstantial evidence is not a measurement, and this
repository has a rule about that.

So the next chapter does not argue. It finds every file on the disc that
carries a **second, independent timestamp inside itself**, subtracts, and reads
the residue.
