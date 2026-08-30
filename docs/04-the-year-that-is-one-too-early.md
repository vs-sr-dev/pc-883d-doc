# 04 — The year that is one too early

```
$ python tools/twoclocks.py 883
$ python tools/pecensus.py 883 --sort coff
$ python tools/cabdates.py 883
```
Saved: [notes/twoclocks.txt](../notes/twoclocks.txt),
[notes/pecensus.txt](../notes/pecensus.txt),
[notes/cabdates.txt](../notes/cabdates.txt).

The previous chapter read the mtimes at face value and got a coherent story: a
product made in September 1998, then finished in September 1999 after a year of
nothing. This chapter shows that story is wrong, that the mtimes are wrong in a
very specific and measurable way, and that the year of nothing did not happen.

## The method

An mtime is a FAT wall clock: local time, no zone recorded, two-second
granularity. It is a *reading*, and the machine that took the reading is part of
the measurement.

Some files carry a second timestamp **inside** themselves, written by a
different program at a different moment for a different reason:

| clock | epoch | zone | written by |
|---|---|---|---|
| PE COFF header | Unix, 1970 | UTC, always | the linker, at link time |
| QuickTime `mvhd` | 1904 | UTC | the authoring app, at movie creation |
| MS-CAB file table | MS-DOS | local, no zone | the cabinet builder, at build time |

For a file that went straight from its maker onto the master:

```
mtime (local) − internal (UTC) = the maker's UTC offset + however long the write took
```

Italy in September is CEST, **UTC+2**. `twoclocks.py` finds **89 files with two
clocks** and subtracts.

## Thirteen files where the two clocks agree

```
dati/video/monAzz.mov     mtime 1998-09-18 19:07:20   mvhd 1998-09-18 17:07:16   +2:00:04
dati/video/monGia.mov     mtime 1998-09-18 19:07:46   mvhd 1998-09-18 17:07:43   +2:00:03
dati/video/monVer.mov     mtime 1998-09-18 19:08:18   mvhd 1998-09-18 17:08:07   +2:00:11
dati/video/H883D3.Mov     mtime 1998-09-26 15:11:33   mvhd 1998-09-26 13:11:29   +2:00:04
dati/video/I04canz.mov    mtime 1998-09-20 21:19:20   mvhd 1998-09-20 19:19:03   +2:00:17
dati/video/883mach.Mov    mtime 1998-09-23 22:10:08   mvhd 1998-09-23 20:16:50   +1:53:18
dati/video/Hpuls.Mov      mtime 1998-09-24 00:27:02   mvhd 1998-09-23 22:33:43   +1:53:19
dati/video/Hfoto.Mov      mtime 1998-09-24 00:38:44   mvhd 1998-09-23 22:45:27   +1:53:17
dati/video/H883D2.Mov     mtime 1998-09-25 13:34:04   mvhd 1998-09-25 11:40:56   +1:53:08
dati/video/VIDEO_01.mov   mtime 1998-09-26 12:44:38   mvhd 1998-09-26 10:51:14   +1:53:24
dati/video/Hexit.Mov      mtime 1998-09-26 13:58:02   mvhd 1998-09-26 12:05:01   +1:53:01
dati/video/H883D1.Mov     mtime 1998-09-26 14:29:46   mvhd 1998-09-26 12:36:45   +1:53:01
dati/video/HIntro.Mov     mtime 1998-09-24 22:32:30   mvhd 1998-09-24 20:35:10   +1:57:20
```

Two hours, give or take, thirteen times. September in Italy is UTC+2, so the
mtimes are Italian local wall clock time and the internal stamps are UTC. Good.

Two smaller results are visible in the same table. The residues split into a
group at **+2:00:0x** (five files) and a group at **+1:53:0x** (seven), with
`HIntro.Mov` alone at +1:57:20. A residue of +2:00:04 means the file hit the
disk four seconds after QuickTime stamped it: one machine did both. A residue
of +1:53:18 means it hit the disk six minutes and forty-two seconds *before*
QuickTime stamped it, which is impossible on one clock and ordinary on two.
**Two workstations about seven minutes apart**, in the same office in the same
week.

Hold on to that, because it is about to matter for a different reason.

## Seven files where the two clocks disagree by exactly one year

```
$ python tools/twoclocks.py 883 --only-skew
```

| file | clock | mtime | internal (UTC) | residue after +1 year |
|---|---|---|---|---:|
| `dati/install/win32/it/BRANDING.CAB` | CAB | 1998-09-21 11:37:38 | 1999-09-21 09:37:36 | +2:00:02 |
| `dati/install/win32/it/IECIF.CAB` | CAB | 1998-09-21 11:37:42 | 1999-09-21 09:37:36 | +2:00:06 |
| `dati/video/I05timid.mov` | mvhd | 1998-09-20 19:37:08 | 1999-09-20 17:37:05 | +2:00:03 |
| `dati/video/VIDEO_02.mov` | mvhd | 1998-09-24 05:14:14 | 1999-09-24 03:07:50 | +2:06:24 |
| `dati/video/I03bar.mov` | mvhd | 1998-09-20 16:15:00 | 1999-09-20 14:02:15 | +2:12:45 |
| `dati/video/I02tras.mov` | mvhd | 1998-09-20 15:16:58 | 1999-09-20 13:03:56 | +2:13:02 |
| `dati/video/I06mill.mov` | mvhd | 1998-09-20 15:47:42 | 1999-09-20 13:34:27 | +2:13:15 |

**The month agrees. The day agrees. The hour, minute and second agree** once the
same +2:00 CEST correction is applied that worked on the thirteen above. Only
the year differs, by exactly one, in the same direction, seven times, across two
completely different internal clock formats.

## Which of the two years is the right one

`BRANDING.CAB` settles it. It is the Internet Explorer branding cabinet — the
file the Internet Explorer Administration Kit emits when a distributor
customises a copy of IE for its own brand. On this disc the distributor is
Tiscali and [05](05-four-files-that-explain.md) reads the script. Its file
table says it was built **1999-09-21 09:37:36 UTC**, which is 11:37:36 Italian
local time.

Its neighbours:

```
dati/install/win32/it/bin/INSTALL.INS      23,523   1998-09-21 11:37:16
dati/install/win32/it/BRANDING.CAB        717,079   1998-09-21 11:37:38
dati/install/win32/it/iesetup.ini             157   1998-09-21 11:37:40
dati/install/win32/it/IECIF.CAB            16,544   1998-09-21 11:37:42
dati/install/win32/it/ie5setup.exe        494,336   1998-09-21 11:37:42
dati/install/win32/locale.ini                 534   1998-09-21 11:38:14
dati/install/win32/it/filelist.dat             22   1998-09-21 11:40:28
```

The cabinet was built at 11:37:36 local and its directory entry says 11:37:38 —
**two seconds later, which is one tick of FAT's two-second granularity.** The
whole IEAK run takes three minutes and twelve seconds and reads perfectly,
except that every mtime says 1998.

And the product cannot be 1998. The disc states its own version: `INSTALL.INS`
contains `prd=ie&pver=5.0`, and the filenames are `IE5COMP.EXE`, `ie5setup.exe`,
`MDAC_IE5.CAB`, `WPIE5X86.CAB`. Internet Explorer 5 did not exist in September
1998. The mtime is wrong and the internal date is right.

Two more lines of corroboration, neither of which involves QuickTime:

**Eleven binaries have an mtime that precedes their own link timestamp**, which
cannot happen:

```
$ python tools/pecensus.py 883 --sort coff
impossible mtimes : 11 of 19 datable binaries

dati/install/win32/it/ie5setup.exe     COFF 1999-03-10 20:13:08   mtime 1998-09-21 11:37:42
dati/install/win32/it/IE5COMP.EXE      COFF 1999-03-10 20:13:08   mtime 1998-09-08 20:11:22
dati/install/win32/it/bin/iecd.exe     COFF 1999-03-12 21:02:51   mtime 1998-09-08 20:10:02
dati/install/win32/it/bin/ie3inst.exe  COFF 1999-03-10 20:14:40   mtime 1998-09-08 20:10:02
        ... and seven more
```

**Forty-nine of fifty-one cabinets contain files dated after their own mtime:**

```
$ python tools/cabdates.py 883
cabinets whose newest INTERNAL date is later than their own mtime: 49
internal date range across all cabinets: 1996-02-19 .. 1999-09-21
distinct cabinet mtimes (day): 1998-09-08, 1998-09-21
```

So: **at least one machine in this production chain had its system year set to
1998 while the year was 1999.** Its clock was right about the month, the day
and the time of day, and wrong about nothing else. That is what a wrong year
looks like: somebody set the date and got three fields right.

## The uncomfortable part, which changes the answer

Go back to the thirteen agreeing files and ask what their agreement actually
proves.

It proves the two clocks are **mutually consistent**. It does not prove either
is **correct**. If one workstation both encoded a movie and wrote it to the
build folder, then both timestamps come from that machine's one system clock —
and if that clock's year is wrong, both are wrong by the same year, and the
residue is a flawless +2:00:04.

The five files in the +2:00:0x group are exactly that shape: encoded and
written within seconds, on one machine. Their agreement is worth nothing as
evidence of the year.

The seven files in the +1:53:0x group involve two machines about seven minutes
apart — but two machines that agree on the year prove only that *those two*
agreed, and both could be the wrong-year one, or one wrong-year one plus
another set the same way.

**So the thirteen "control" files do not establish that September 1998
happened.** They establish that a set of machines agreed with each other. That
is a weaker claim than the one chapter 03 leaned on, and it has to be said
plainly.

## What does settle it: the clusters

The mtimes are not scattered. They fall into contiguous runs — a build folder
being filled, file after file, by one clock. Chapter 03's waves 9, 11 and 12
are three such runs, and each of them contains at least one file that is
provably 1999:

| wave | mtime range | files | provably-1999 member | why |
|---:|---|---:|---|---|
| 9 | 1998-09-08 20:10:02 – 20:49:00 | 58 | the whole IE5 cabinet set | 49 cabinets hold files built up to 1999-03-24; the binaries were linked in March 1999 |
| 11 | 1998-09-20 15:16:58 – 1998-09-21 12:54:22 | 18 | `BRANDING.CAB`, `IECIF.CAB`, `I02tras`, `I03bar`, `I05timid`, `I06mill` | six of eighteen |
| 12 | 1998-09-23 04:39:04 – 1998-09-27 08:51:56 | 24 | `VIDEO_02.mov` | `mvhd` 1999-09-24 |

Wave 12 is a monotonic run of twenty-four writes over four days with no jump in
it. `VIDEO_02.mov` sits at 1998-09-24 05:14:14 inside that run and is proven to
have been created on 1999-09-24. For any other member of the same run to be
genuinely 1998, its directory entry would have to have been written by a
*different* machine that happened to read 1998 correctly and to be interleaved,
minute by minute, with the one that read 1998 incorrectly. That needs an extra
entity and buys nothing.

Wave 12 also contains `SLOT.DXR` and `VRMAC.DXR`, and
[09](09-opening-director.md) reads their container version:

| file | `fileVersion` | Director |
|---|---:|---|
| `dati/VR.EXE` overlay | 1223 | 6.5 |
| `dati/VRMAC.DXR` | 1406 | 7 |
| `dati/SLOT.DXR` | 1406 | 7 |
| `dati/menuDir7.dxr` | 1406 | 7 |
| `883.exe` overlay | 1406 | 7 |

That mapping is measured, not assumed: the two projectors' PE version resources
say `Projector Skeleton 6.5r1` and `Director Player 7.0.2r85`, and their
overlays carry 1223 and 1406. The same disc dates Director 7.0.2's runtime to
**1999-05-23** — the COFF timestamps of `883.exe` and `FileIo.x32`, seventy
seconds apart, both from Macromedia's build.

**A Director 7 file cannot have been written on 27 September 1998**, and
`SLOT.DXR` and `VRMAC.DXR` are dated 1998-09-27 08:51:48 and 08:51:56, eight
seconds apart, at the end of wave 12.

`SLOT.DXR` also carries the literal string `menuDir7`, and `menuDir7.dxr` has an
unskewed mtime of 1999-09-30.

## The conclusion

**There was no September 1998.** The authored production of this disc runs from
**18 September to 4 October 1999**, seventeen days, and one workstation in the
chain was writing 1998 into every directory entry it touched.

The corrected calendar:

| corrected date | what happened |
|---|---|
| 1999-09-08 | the Italian Internet Explorer 5 package is assembled — 58 files, 39 minutes |
| 1999-09-17 | `ie45.sea`, IE 4.5 for Macintosh, added *(unskewed mtime — a correct-clock machine)* |
| 1999-09-18 | `monAzz`, `monGia`, `monVer` — three short movies, 58 seconds apart |
| 1999-09-20 | five interview movies encoded |
| 1999-09-21 11:37 | the Tiscali IEAK build, 3 min 12 s |
| 1999-09-21 12:51 | the five `.ivr` panorama descriptors, 74 minutes later, same machine |
| 1999-09-23/24 | `883mach`, `Hpuls`, `Hfoto`, `VIDEO_02`, `883d.exe`, `HIntro` |
| 1999-09-25 | `H883D2`, the five Monaco panoramas |
| 1999-09-26 | `VIDEO_01`, `Hexit`, `H883D1`, `VR.EXE`, `H883D3` |
| 1999-09-27 08:51 | `SLOT.DXR`, then `VRMAC.DXR` eight seconds later |
| 1999-09-30 19:09 | `883.exe` and the empty `AUTORUN.INF` in the same second; the two Xtras two seconds later *(unskewed)* |
| 1999-09-30 19:27–19:33 | six Flash banners, `menuDir7.dxr`, `I01web.mov` *(unskewed)* |
| 1999-10-04 20:29 | `LEGGIMI.TXT` *(unskewed)* |
| 1999-10-04 21:13 | `PICTURES/` and `CDPLUS/` — the CD Extra layer, six files in two seconds *(unskewed)* |

Everything from 30 September onward is unskewed. The wrong-year machine's last
contribution is `SLOT.DXR` on the 27th; from the 30th the build is on a machine
that knows what year it is.

## The mirror case that confirms the mechanism

`I01web.mov` runs the other way and is the neatest single confirmation in the
chapter:

```
dati/video/I01web.mov   mtime 1999-09-30 19:33:11   mvhd 1998-09-30 11:18:21
```

Its **mtime** says 1999 and its **`mvhd`** says 1998. Under the wrong-year
reading it is one file exported in the morning on the machine that thought it
was 1998, and written into the build folder that evening by the machine that
knew it was 1999 — 1999-09-30, 11:18 UTC and 19:33 local, eight hours apart on
the same day, and its mtime places it in the final build wave with
`menuDir7.dxr` three minutes earlier.

Under the face-value reading it is a file made in 1998 and copied in 1999,
which is possible but leaves the coincidence of the identical month and day
unexplained. There are now eight such coincidences and no explanation for any
of them except the wrong year.

## What is still not settled

`I04canz.mov` has both clocks reading 1998-09-20 with a clean +2:00:17 residue,
while its four siblings from the same afternoon have `mvhd` stamps in 1999. It
is either the only interview genuinely made a year earlier, or it was encoded
and written on the same wrong-year machine and both its clocks are wrong. This
material cannot tell the two apart. [20](20-open-questions.md).

The same undecidability applies, in principle, to every file in waves 10 and 12
whose only evidence is a self-consistent pair. The cluster argument above is an
argument, not a measurement, and it is labelled as one.

**What the disc would settle:** the ISO 9660 volume descriptor carries a
creation date with an explicit UTC offset, and the directory records carry a
recording date per file. If the original CD is found and dumped, that is a
third clock, written by the mastering software rather than by any workstation,
and it would end this chapter's argument in one command.
