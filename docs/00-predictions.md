# 00 — Predictions

Written **before** any measurement was taken on this material. Nothing below is
edited after the fact. Wrong predictions stay wrong; they are scored in
`docs/17-prediction-scoring.md` and the misses are the interesting half.

## What I knew when I wrote this

I was handed a briefing with starting figures in it. Those figures are *not*
predictions — I did not derive them and I owe every one of them a command
before I quote it. What I was given, and must re-derive:

- the tree is 142 files in 15 directories, 222,271,591 bytes, under `883/`;
- there is no ISO, no BIN, no CUE — this is the data session copied onto a
  filesystem, so there are no volume descriptors, no extents, no padding, no
  physical order;
- twenty distinct mtimes survive, from `1996-10-08 22:41:22` (`RVRPLAY.X32`) to
  `1999-10-04 21:13` (`PICTURES/` and `CDPLUS/`);
- `883.exe` is 2,638,704 bytes, PE i386, linker 5.10, COFF `1999-05-23
  23:32:34 UTC`, sections end at 162,816;
- `dati/VR.EXE` is 2,634,801 bytes, linker 3.10, COFF `1997-12-10 08:17:13 UTC`;
- `dati/install/883d.exe` is 3,811,012 bytes and is a 16-bit **NE**;
- three `.dxr` files start `XFIR` with codec `39VM`;
- `dati/xtras/RVRPLAY.X32` is 1,069,056 bytes, COFF 1996-10-09;
- `CDPLUS/SUB_INFO.en` holds the ten-track listing and an album-title field
  reading "Viaggio al centro del Mondo";
- `PICTURES/JACKET01.00J` is JFIF; `.00A/.00L/.00P` are `RIFF....CDXA`;
- the root `AUTORUN.INF` is zero bytes; a second one in `dati/install/` is 51;
- three files in `dati/install/Macintosh/` are zero bytes.

Everything above gets a command in `notes/`. Everything below is a guess.

## The prior I am carrying, and the one I am refusing

The briefing warns that the prior waiting to mug me is **"it's a music CD, so
it's mostly video and audio."** The two headline numbers point opposite ways:
`.mov` is 53.29 % of the tree and `dati/install` is 32.62 %. Half the disc is
somebody's movie reel and a third of it is somebody else's installer.

So I am writing the predictions with an explicit stance, and it is neither of
those two: **the story of this disc is the 6 MB slot machine and the 3.8 MB
16-bit installer, which together are 4.4 % of the bytes and 100 % of what
anybody actually made.** The movies are footage. The installer is Microsoft's.
The part that had to be authored for this specific object is small, and I
predict the session's best chapters come out of the small part.

I may be wrong about that, and if I am, the scoring file will say so in one
line without softening it.

## Marking

`[analogy]` marks any clause that is borrowing a shape from one of the four
previously-measured Italian discs (Zero Comico, Blood & Lace, Grande Fratello,
Lucignolo). Per the standing lesson, I am marking **content** analogies as well
as method analogies — on Lucignolo the method analogies went 7 hit / 2 mixed /
0 miss while the unmarked content analogies were the worst failures of the run.

`[census]` marks a claim that would need knowledge of *other* products of the
era to settle, i.e. a claim this repository is structurally unable to check.
There should be very few, and they should all be flagged as out of scope rather
than answered.

---

## A. The tree, the twenty dates, the two clocks

**P01.** The tree re-derives to exactly 142 files, 15 directories,
222,271,591 bytes. *(Given to me; I am predicting the copy has not changed
under me, not predicting the number.)*

**P02.** The mtimes are genuine disc timestamps, not artefacts of the copy. The
proof: at least **two** of the PE files in the tree have `mtime − COFF` equal to
a whole number of hours within ±3 seconds, which cannot happen by accident under
a copy that rewrote times. [analogy — this is the chapter-07 method from
pc-lucignolo-doc]

**P03.** `RVRPLAY.X32` is the one that pays. Its mtime `1996-10-08 22:41:22`
read as a **literal wall clock with no zone** (which is what FAT stores) will
sit exactly **7:00:00** behind its COFF timestamp, i.e. COFF = `1996-10-09
05:41:22 UTC`. Seven hours is US Pacific Daylight Time, and RealVR was American
software. If this lands, it means the mtimes are the *build machines'* local
clocks preserved through mastering, which is a stronger statement than "the
mtimes survived".

**P04.** The Italian-authored files behave differently from P03: for `883.exe`,
`mtime − COFF` will be **+2:00:00** (CEST, since 1999-05-23 is inside Italian
summer time) rather than the +1:00:00 that a winter date would give.

**P05.** Applying the Lucignolo method without checking the season would produce
a one-hour discrepancy on at least **6** of the twenty dates. I am predicting
the trap the briefing warned about is real and countable, not hypothetical.
[analogy]

**P06.** The modal mtime is `1999-10-04 21:13` and it covers exactly **6**
files (the four in `PICTURES/`, the two in `CDPLUS/`).

**P07.** The root `AUTORUN.INF`, despite being zero bytes, carries an mtime, and
that mtime is `1999-10-04 21:13` — the same minute as the Blue Book
directories. If so, it was written by the mastering pass and the zero length is
a fact of the disc, not damage from the copy.

**P08.** Exactly **3** files in the tree are zero bytes, all three in
`dati/install/Macintosh/`, and all three are resource-fork-only Mac files
flattened by the copy.

**P09.** The Macintosh side takes more damage than those three files. At least
**one** further file under `dati/install/Macintosh/` is a data fork with a
plausible size but a missing or wrong type/creator, detectable because it has
no recognisable magic in its first 16 bytes.

**P10.** The 14,493,531-byte `.sea` lives under `dati/install/Macintosh/` and is
a StuffIt self-extracting archive whose first four bytes are **not** `MZ` and
**not** `SIT!` (a `.sea` is code-first).

**P11.** Distinct mtimes number exactly **20**.

**P12.** The oldest and newest mtimes span **1,092 days**. (1996-10-08 to
1999-10-04.)

**P13.** No file in the tree has an mtime later than `1999-10-04 21:13`. If one
does, it is copy damage and will be a single outlier, not a cluster.

---

## B. The small files that talk

**P14.** `LEGGIMI.TXT` uses CRLF line endings and is pure 7-bit-ish CP1252 with
accented characters written as apostrophes (`e'`, `piu'`), not as accented
codepoints — 1999 Italian commercial text habits.

**P15.** `LEGGIMI.TXT` names **no** development studio. The only organisations
it names are the record label, Microsoft, Apple/QuickTime and Tiscali.

**P16.** No file anywhere in the tree, outside of binaries, names the company
that authored the CD-ROM. The producer's name, if it exists at all, is inside
`883.exe`, `VR.EXE` or a Director cast — not in any plain-text file.

**P17.** `CDPLUS/INFO.CDP` has fewer than **128** non-zero bytes out of its
2,048, and every non-zero byte is inside the first 64. The other 1,984 are
zero-fill and carry no information at all.

**P18.** The `CD_PLUS 0100` signature is followed, inside those first 64 bytes,
by at least one 16-bit or 32-bit count field whose value is **10** — the track
count — appearing somewhere before offset 64.

**P19.** `CDPLUS/SUB_INFO.en` is 722 bytes and is record-structured: a fixed
header followed by ten fixed-size records. I predict the record stride is
**64 bytes** and the header is **82 bytes** (82 + 640 = 722).

**P20.** `SUB_INFO.en` contains an artist field reading exactly **`883`**, and
that string appears separately from the album title field.

**P21.** The ten track titles in `SUB_INFO.en` are stored with no length
prefixes, NUL-padded, and at least **2** of the ten are truncated or abbreviated
relative to the printed sleeve because the field is too short.

**P22.** `PICTURES/JACKET01.00J` and the three CDXA files are the same artwork.
At least **2** of the three `RIFF....CDXA` files contain a JFIF `SOI` marker
(`FF D8 FF`) somewhere in their payload after the CDXA sector headers are
stripped.

**P23.** The three CDXA files are built from 2,336-byte Mode 2 sectors and each
file's payload length after the 44-byte RIFF/CDXA header is an exact multiple of
**2,336**.

**P24.** There are exactly **5** `.ivr` files. All five contain the token
`"SPHERE"` and the node name `Vista`. The 73-vs-74 byte difference is entirely
explained by the length of the JPEG filename quoted inside — one character.

**P25.** All five `.ivr` files reference a JPEG that exists in the same
directory, with matching case. (I am predicting **zero** broken references here,
which given the `Monaco01.JPG` / `monaco07.JPG` case chaos elsewhere is a real
bet, not a freebie.)

**P26.** `dati/install/autorun.inf` (51 bytes) contains an `[autorun]` section
and an `open=` line pointing at `Win32\ie.exe`, and **no** `icon=` line. Its
existence inside the installer folder, not at the root, means it was shipped as
part of a redistributable and never meant to be the disc's autorun.

---

## C. The PE files, and why there are two projectors

**P27.** The tree holds exactly **18** files with a `.exe` extension, and of
those, **16** are valid PE, **1** is the NE (`883d.exe`), and **1** is something
else or a stub.

**P28.** Of the 16 PEs, at least **11** are Microsoft Internet Explorer 5
setup/redistributable binaries under `dati/install/win32/it/`, and their COFF
timestamps cluster in a window narrower than **60 days**, all in 1999 and all
earlier than `883.exe`'s 1999-05-23.

**P29.** `883.exe` is a Macromedia Director **7** projector. Its embedded
version resource, if present, will name Macromedia and not the Italian
producer. [analogy — on Grande Fratello and Lucignolo the version resource named
the engine vendor, never the local studio]

**P30.** The first `XFIR` inside `883.exe` sits at a byte offset greater than
162,816 (the end of the sections) and less than **200,000** — i.e. the projector
header between the PE and the movie data is small.

**P31.** `VR.EXE` with linker 3.10 and a 1997-12-10 stamp is a Director **5**
or **6** projector, i.e. an *older major version of the same engine*, and the
reason there are two projectors is that `VR.EXE` was not rebuilt: it was reused
whole from an earlier product or from RealVR's own sample kit. I predict this is
visible as a version string inside `VR.EXE` naming Director 6 or lower while
`883.exe` names 7.

**P32.** `VR.EXE`'s thirteen `XFIR` occurrences versus `883.exe`'s ten do
**not** mean it holds a bigger movie. They mean it holds more *Xtras* linked
into the projector. The count of embedded casts will be lower in `VR.EXE`, not
higher.

**P33.** At least **one** of the three `.x32` files carries a version resource
naming a company that is neither Macromedia nor the record label.

**P34.** `RVRPLAY.X32`'s version resource names **Live Picture** or **RealSpace**
(RealVR's owners), not Macromedia.

**P35.** `883.exe` contains the string `FileIO` and the string `CDPro` (or
`CDPRO`) as Xtra references, proving the two Xtras in `xtras/` are the ones the
main projector loads.

**P36.** No PE in the tree is packed or obfuscated. `zob.py` returns zero
findings, and the zero is worth one line. [analogy — the empty result was worth
a line on Lucignolo]

**P37.** No file in the tree is digitally signed. Zero Authenticode
certificates, including on the Microsoft binaries — 1999 predates routine
signing of redistributables.

**P38.** `883.exe`'s subsystem is GUI (2), its image base is 0x00400000, and it
declares a stack reserve of exactly 1 MB.

---

## D. Opening Director

**P39.** The three `.dxr` files and the two projectors' overlays are all the
same container: `XFIR` (RIFX little-endian), 4-byte length, `39VM` codec, then a
chunk table addressed through `imap` → `mmap`.

**P40.** The `mmap` entry stride is **20 bytes** (tag, length, offset, flags,
unused, link) in Director 7 format.

**P41.** I will get the chunk alignment wrong **twice** before it reads clean,
and both wrong versions will be documented in the tools chapter with the reason
they looked right. [analogy — the documented bugs were the best part of the
tools chapter on both Grande Fratello and Lucignolo]

**P42.** Chunk tags present in `menuDir7.dxr` include all of: `imap`, `mmap`,
`KEY*`, `CAS*`, `CASt`, `Lscr`, `STXT`, `BITD`, `snd `, `VWCF`. Additionally
present: `LctX` (the Director 7 script-context chunk, capital X), `Lnam`
(the name table), `Sord`, and `Fmap` or `FXmp`.

**P43.** `Lnam` is the single most useful chunk in the file, because it is the
handler-and-variable name table in plain text, and it will give me Italian
identifier names without needing a decompiler.

**P44.** `menuDir7.dxr` holds **1,400** cast members. (A number, not a range,
per the standing lesson. I expect to be badly wrong on the value and roughly
right that it is four digits.)

**P45.** `SLOT.DXR` holds fewer cast members than `menuDir7.dxr` but a higher
*proportion* of `snd ` members — a slot machine is mostly noises.

**P46.** `SLOT.DXR` holds **14** `Lscr` chunks.

**P47.** `menuDir7.dxr` holds more than **60** `Lscr` chunks.

**P48.** These are `.dxr`, i.e. *protected* movies, so there is no `Sscr`
(source) chunk anywhere and the `STXT` chunks are field/text cast members, not
script source. Script text is unrecoverable; bytecode and names are not.

**P49.** The `Lnam` tables across the three `.dxr` files contain at least
**20** identifiers that are Italian words rather than Lingo built-ins.

**P50.** At least one Lingo literal pool contains a string with `slot`,
`gettone`, `vinci`, `premio` or `jackpot` in it (case-insensitive).

**P51.** `VWCF` gives a stage size, and it is **640×480** for `menuDir7.dxr`.

**P52.** `menuDir7.dxr` at 15.3 MB is mostly `BITD` (bitmap) bytes, not sound:
`BITD` chunks will account for more than **55 %** of the file's bytes.

**P53.** `SLOT.DXR` at 6.05 MB is the opposite: `snd ` chunks account for more
than **40 %** of its bytes.

**P54.** `VRMAC.DXR` (930,324 bytes) is the RealVR viewer movie and references
`RVRPLAY` by name in a cast member or literal.

**P55.** The projectors' overlays contain a *stub* movie only — the real content
is in the external `.dxr` files. `883.exe`'s overlay will be under **2.5 MB**,
i.e. the overlay is big only because a projector carries the whole Director
runtime, not because it carries the whole product.

---

## E. The slot machine, and what it writes

**P56.** The unlock state persists between runs. It is not a session-only toy.

**P57.** It persists to a **file**, not to the registry, because `FileIo.x32` is
shipped and a registry Xtra is not. Zero occurrences of `HKEY_` in `SLOT.DXR`.

**P58.** The state file's name appears as a literal string inside `SLOT.DXR` or
`883.exe`, and it is a bare filename or a relative path — no drive letter — so
it lands next to the projector, i.e. **on the CD**, which cannot be written to.
If that is what it does, the unlock is broken by design on a real disc and works
only from a hard-disk copy. This is my single most-likely-to-be-wrong and
most-interesting prediction.

**P59.** Alternative I am predicting against, but naming so the scoring is
honest: it writes to the Windows directory or to `%TEMP%`. I give this the
lower probability.

**P60.** `CDPRO.X32` is used to play red-book audio tracks from session 1, and
the track numbers **1** through **10** appear as literals near the CDPro calls.

**P61.** Therefore the "redundant" joke has a real answer: the program does not
contain the songs at all. It contains a remote control for the *other session of
the same disc*. Zero song audio (as `snd ` cast members longer than 30 seconds)
exists in `SLOT.DXR` or `menuDir7.dxr`.

**P62.** The slot machine has exactly **10** unlockable items, one per track.

---

## F. `883d.exe`, and what 883D actually is

**P63.** `883d.exe` is a 16-bit self-extracting installer. I predict the
authoring tool is the **Wise Installation System** (the `%TargetDir%` token is
Wise's dialect), not InstallShield.

**P64.** Its NE header names a module and a description string, and the
description will name the installer vendor, not the record label.

**P65.** The payload is compressed and there is at least one recognisable
compressed-stream signature repeated once per contained file.

**P66.** Inside is `AWORLD.EXE`, and `AWORLD.EXE` is a **32-bit PE**, not
another NE — a 16-bit installer wrapping a 32-bit payload was completely normal
in 1999 because the installer had to run from a Win3.1-era autorun path.

**P67.** The engine is Activeworlds. The literal string `Activeworlds` or
`Active Worlds` appears somewhere in `883d.exe` or its payload. I am *not*
taking this on the briefing's word — if the string is not there, this is a miss
and the claim goes in a labelled external-context section.

**P68.** The Activeworlds version is **3.0** or later. (Browser 3.0 shipped
1999; 2.2 was 1998.)

**P69.** `Aworld.ini` contains a `[Universe]` (or similarly named) section with
a hostname and a port, and the port is **5670** — the Activeworlds universe
default.

**P70.** The hostname is a `.com` or `.it` host that no longer resolves, and
naming it is the strongest single fact this session can produce.

**P71.** A world name is specified, and it is **`883`** or **`883D`** rather
than a generic public world.

**P72.** The customisation the record label paid for is cosmetic: a renamed
executable or window title, a splash bitmap, and the `c:\883D` default
directory. **No** engine code was changed, and no custom avatar model files ship
in the installer — avatars stream from the universe server.

**P73.** The string `Tribumatta` appears **zero** times anywhere in the 883-file
tree, including inside the NE payload. It is a later name, and this disc predates
it. [census — the fact that it *became* Tribumatta is history, not measurement]

**P74.** A copyright string names a company that is neither the record label nor
Macromedia — I predict **Activeworlds Inc.** or **Circle of Fire Studios**.

**P75.** `883d.exe` names at least one URL, and it is not `www.883.com`.

---

## G. The other 3D

**P76.** The five `Vrmedia` JPEGs are equirectangular spherical panoramas with a
width-to-height ratio of exactly **2.000**.

**P77.** All five are baseline (non-progressive) JFIF, and at least **3** carry
no EXIF at all — 1996–99 stitching software wrote bare JFIF.

**P78.** The `Vista` node with `type "SPHERE"` is RealVR's proprietary extension
and appears in **no** published VRML 2.0 specification. [census — I can state
that it is not in the VRML97 node list, which I can check against the spec's own
node names appearing nowhere in the file; I cannot state it was unique in the
industry]

**P79.** The Monaco panoramas are stock or promotional material, not shot for
this product: their mtimes will differ from the 1999-10-04 cluster and sit
earlier, and their filenames' inconsistent casing (`Monaco01.JPG` vs
`monaco07.JPG`) betrays two different sources merged by hand.

**P80.** The numbering of the five panoramas is **not** contiguous — there is a
gap (e.g. 01, 02, 05, 07, 09), proving a larger set was subsetted.

---

## H. Nineteen QuickTime movies

**P81.** Exactly **19** `.mov`/`.Mov` files, totalling 118,454,148 bytes.

**P82.** **15** of the 19 begin with a `moov` atom (fast-start / web-optimised)
and **4** begin with `mdat` (not optimised).

**P83.** The split is not random: the `VIDEO_nn.mov` batch is uniformly one way
and the hand-named files (`HIntro.Mov`, `monAzz.mov`) are the other. It records
two different production passes by two different people.

**P84.** The video codec is Sorenson Video (`SVQ1`) in at least **15** of the 19.
QuickTime 3.02 is named in `LEGGIMI.TXT` and SVQ1 was QuickTime 3's flagship.

**P85.** The audio codec is IMA 4:1 (`ima4`) rather than QDesign Music (`QDMC`)
in the majority.

**P86.** Total playing time across all 19 is **2,400** seconds (40 minutes).
[A number, not a range. I expect the value to be wrong.]

**P87.** At least **2** movies share an identical `mdat` size, i.e. duplicated
content shipped twice under different names.

**P88.** Movie `creation time` atoms (Mac epoch, 1904-based) fall in 1999 and
are internally consistent with the file mtimes to within **one day** for at
least 12 of the 19.

---

## I. How much of this disc is other people's software

**P89.** `dati/install` re-derives to **32.62 %** of 222,271,591 bytes.

**P90.** The honest "third-party software" figure is **higher** than that,
because `dati/xtras` and `xtras` are Macromedia's too, and the projectors are
93 % Macromedia runtime by bytes. Counting Microsoft + Apple + Macromedia
redistributable bytes I predict **35.4 %** of the data track.

**P91.** Within `dati/install`, Internet Explorer 5 (the 51 CABs plus its
setup executables) accounts for more than **85 %** of the bytes, and
`SWDIR.CAB` + `SWFLASH.CAB` together are under **4 MB**.

**P92.** The three-point curve (883 1999 → Grande Fratello 2003 → Lucignolo
2007 = 32.62 → 15.57 → 3.15) will survive re-derivation, but it will need the
denominator caveat printed next to it, because 222 MB is a data track and the
other two were whole discs. The curve is real; the trend line is not yet a
finding. [analogy]

---

## J. Against the other four discs

**P93.** `discdiff.py` returns **0** shared files against all four previous
discs, and the zero is only worth printing next to the count of files compared.
[analogy — zero four times out of six pairs already]

**P94.** `SWDIR.CAB` and `SWFLASH.CAB` are the interesting near-miss and they
still return zero, because none of the other four discs shipped a Shockwave
runtime.

**P95.** `refcheck.py` finds **3** references to filenames that do not exist in
the tree — the karaoke tracks, and at least one path inside an `.ini` pointing
at something that only exists after installation.

**P96.** The `LEGGIMI.TXT` mention of "tracce karaoke" resolves to the session-1
audio tracks read through `CDPRO.X32`, and **not** to any missing file in the
data session. There is no karaoke asset in this tree.

---

## K. The session itself

**P97.** This repo ends with **15** chapters (excluding predictions, scoring,
open questions, tools and leftovers).

**P98.** The prediction score lands at **48** hits out of roughly 100 clauses.
[Blood & Lace 45/70, Grande Fratello 40/76, Lucignolo 45/83 — I am predicting
the raw count keeps drifting up while the rate stays near 55 %.] [analogy]

**P99.** The single best finding of the session is the universe hostname and
world name in `Aworld.ini` — the address of a place that is gone. If that string
is not in the payload, the best finding is whatever `Lnam` gives up instead.

**P100.** At least **4** of the predictions above are destroyed by a single bit
each, and at least one of them is in section D, where I know the least.

**P101.** The five unexplained sectors stay unexplained. This session is not
equipped to touch them, which is a different sentence from "I don't know", and
the difference is the point. [analogy]
