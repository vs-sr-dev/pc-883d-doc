# 08 — Twenty-one binaries, and why there are two projectors

```
$ python tools/pecensus.py 883 --sort coff
$ python tools/pe.py 883/883.exe
$ python tools/pe.py 883/dati/VR.EXE
$ python tools/ne.py 883/dati/install/883d.exe
$ python tools/zob.py 883 --scan
```
Saved: [notes/pecensus.txt](../notes/pecensus.txt),
[notes/pe-core.txt](../notes/pe-core.txt),
[notes/ne-883d.txt](../notes/ne-883d.txt),
[notes/zob.txt](../notes/zob.txt).

Eighteen `.exe` and three `.x32`. Nineteen are PE32, **two are 16-bit NE**, and
the whole set is a supply chain rather than a product.

```
by format       : NE16 2, PE32 19
COFF range      : 1996-08-01 .. 1999-05-23
distinct COFF days: 11

CompanyName / module name, by count:
    Microsoft Corporation                    13
    Macromedia, Inc.                          3
    (none)                                    2
    STUB.exe                                  1
    IESETUP.exe                               1
    Penworks Corporation                      1
```

Thirteen of twenty-one belong to Microsoft. Three to Macromedia. One to a
company nobody involved has heard of. **Zero belong to whoever made this
CD-ROM**, which is a fact about Director products in general: nothing you
author is a binary.

Two housekeeping results. Nothing on this disc is packed or obfuscated —
`zob.py` examined the tree and accepted nothing, which is an empty result and is
printed because an empty result is still a measurement.

And the second one is not the answer this chapter first wrote down. Checking the
security data directory of all nineteen PE files:

```
SIGNED: dati/install/win32/it/DCOM95.EXE
SIGNED: dati/install/win32/it/IE5COMP.EXE
SIGNED: dati/install/win32/it/VRML2C.EXE
PE files with a security directory checked: 19, signed: 3
```

**Three files carry an Authenticode signature.** All three are Microsoft
self-extractors, and every other binary on the disc — including Macromedia's
projector and both Xtras — is unsigned. In 1999 signing was not routine; what
this shows is that it was already routine *for a self-extracting executable
Microsoft expected a user to download*, and for nothing else.

## `883.exe` — Director Player 7.0.2r85

```
size                : 2638704 bytes
COFF timestamp      : 1999-05-23 23:32:34 UTC
linker version      : 5.10
Rich header         : present, XOR key 0x00104696
  0x0006   1668     1        Cvtres 5.00
  0x0002   7303     1        Linker 5.10 (VC++ 5.0)
size of image       : 184320
VS_VERSIONINFO      : file version 7.0.2.85
      CompanyName       Macromedia, Inc.
      FileDescription   Director Player
      InternalName      OTTO
      OriginalFilename  Otto.exe
      LegalCopyright    Copyright © 1985-1999 Macromedia, Inc.
      ProductName       Macromedia Director
      ProductVersion    7.0.2
```

`Otto.exe`, internal name `OTTO`. That is Macromedia's own filename for the
Director 7 player skeleton, and it is the reason the COFF timestamp is May
1999: **the COFF stamp dates Macromedia's build of the runtime, not the
authoring of this product.** Getting that backwards is the trap this disc sets
for the chapter-07 method of pc-lucignolo-doc, and the file next door proves
it — `xtras/FileIo.x32` is stamped 1999-05-23 23:33:44, **seventy seconds
later**, and is a different file from the same Macromedia release.

`FileIo.x32` then confirms its own COFF stamp in plain text, which is a fourth
clock and the only one on this disc that anybody wrote out by hand:

```
$ python tools/strdump.py 883/xtras/FileIo.x32 --min 6
00004BFC  FileIO for Director 7.0.2.r85 (May 23 1999)
00004C28  xtra fileio -- CH 18apr97
00004A24  The FileSupport Xtra is required by the FileIO Xtra. Please place it
          in your Xtras folder and restart...
```

`May 23 1999` and a COFF timestamp of 1999-05-23 agree. The `CH 18apr97` line is
somebody's initials and the date they started.

The sections end at 162,816 and the file is 2,638,704 bytes, so **93.830 % of
`883.exe` is overlay**. Of that overlay, `director.py` finds the embedded
Director container at offset 2,585,248, which means:

```
162,816       PE headers and sections
2,422,432     Director runtime, appended
53,456        the embedded movie
```

The movie is **2.03 % of the file**. A projector is not a program with a movie
in it; it is a runtime with a launcher stapled on, and
[10](10-three-movies-and-a-stub.md) reads the launcher, which is 35 Lingo names
long.

## `dati/VR.EXE` — Projector Skeleton 6.5r1

```
size                : 2634801 bytes
COFF timestamp      : 1997-12-10 08:17:13 UTC
linker version      : 3.10
Rich header         : ABSENT
size of image       : 1314816
VS_VERSIONINFO      : file version 6.5.0.0
      CompanyName       Macromedia, Inc.
      FileDescription   Projector Skeleton
      InternalName      PROJECTR
      OriginalFilename  Projectr.skl
      LegalCopyright    Copyright © 1985-1997 Macromedia, Inc.
      ProductVersion    6.5
```

A second projector, from **Director 6.5**, seventeen months older by COFF and
built with a different linker (3.10 versus 5.10) which leaves no Rich header at
all. Its embedded container starts at offset 1,695,717, so its movie is
**939,084 bytes** — eighteen times larger than `883.exe`'s.

Two projectors on one disc is the question the briefing asked, and the answer
is not "one is old". The answer is that they hold different things:

| | `883.exe` | `dati/VR.EXE` |
|---|---:|---:|
| Director | 7.0.2 | 6.5 |
| file size | 2,638,704 | 2,634,801 |
| runtime bytes | 2,585,248 | 1,695,717 |
| embedded movie | 53,456 | 939,084 |
| cast members | 23 | 77 |
| `Lscr` scripts | 11 | 25 |
| bitmaps | 1 | 42 |

`883.exe` is a launcher that opens an external movie. `VR.EXE` is a
self-contained application with its whole cast inside it.

And `VR.EXE`'s cast is `VRMAC.DXR`'s cast:

```
VR.EXE overlay :  77 CASt — 42 bitmap, 21 script, 5 xtra, 4 button, 2 shape, 1 field, 1 richText, 1 sound
VRMAC.DXR      :  77 CASt — 42 bitmap, 21 script, 6 xtra, 4 button, 2 shape, 1 field,               1 sound
   both: CAS* with 127 slots, 77 filled, ids 4..607
```

Same movie, twice. The one difference is a **`richText` cast member that has
become an `xtra`**, which is precisely what Director 7 did when it opened a 6.5
movie: rich text became a Text Xtra asset. So `VRMAC.DXR` is `VR.EXE`'s movie
after a Director 7 conversion pass, and the conversion is visible as one cast
member changing type.

That also orders them: **`VR.EXE` is the older artefact and `VRMAC.DXR` is
derived from it**, which matters to [04](04-the-year-that-is-one-too-early.md).

Why ship both? The disc does not say. `VR.EXE` is a standalone RealVR viewer
and `VRMAC.DXR` is the same viewer as a movie the main projector can open. One
is a fallback and the other is the integrated path, or the standalone was
simply never removed. [20](20-open-questions.md).

## The three Xtras

```
xtras/FileIo.x32       25,088   1999-05-23 23:33:44   Macromedia, Inc.   "Director Support" 7.0.2r85
xtras/CDPRO.X32        76,800   1999-02-08 02:18:14   Penworks Corporation
dati/xtras/RVRPLAY.X32 1,069,056  1996-10-09 03:24:50  (no version resource)
```

**`CDPRO.X32` is the one that changes the reading of the whole product.**

```
      Comments          CD Pro Xtra by Penworks Corporation
      CompanyName       Penworks Corporation
      LegalCopyright    Copyright © 1998 by Penworks Corporation.  All rights reserved.
      LegalTrademarks   CD Pro and Penworks are trademarks of Penworks Corporation.
      OriginalFilename  CDPRO.x32
      ProductName        CDPro Xtra
      FileVersion       0, 1, 0, 0
```

A commercial third-party Xtra whose entire purpose is driving an audio CD from
Lingo — play, pause, seek, track lengths, eject. Its presence on a CD Extra is
the answer to "why would a program let you unlock songs that are already on the
disc", and [11](11-the-slot-machine.md) has the handler names to go with it.

Note the version: **0.1.0.0**. A shipped commercial product built on somebody's
0.1 release.

**`RVRPLAY.X32`** has no version resource at all, so it names no company — but
its imports do the job:

```
imports: 5 DLLs
  KERNEL32.dll  86 functions
  USER32.dll    30
  GDI32.dll     16
  comdlg32.dll   1
  WSOCK32.dll   24 functions
```

**Twenty-four Winsock imports in a panorama viewer.** RealVR could stream
panoramas over a network, and this Xtra keeps the code for it even though this
disc plays five JPEGs off a CD. It also imports `CreateDirectoryA`,
`CreateFileA` and `WriteFile` — it writes files. This is the oldest binary on
the disc and the only one on it that can open a socket.

Its clocks are the strangest on the disc and this repository could not settle
them:

```
COFF  1996-10-09 03:24:50 UTC
mtime 1996-10-08 22:41:22 local
```

The mtime is **4 h 43 m 28 s before** the link, which is impossible in any one
zone. It resolves under a US clock — the file was made in America and its date
travelled with it — but the residue does not land on a whole hour either way:
UTC−4 (Eastern daylight, correct for 8 October 1996) puts the write 43 minutes
*before* the link; UTC−5 puts it 16 m 32 s after. The second is possible and the
first is not, which is a reason to prefer it and not a proof.
[20](20-open-questions.md).

## The two 16-bit executables

```
dati/install/883d.exe    3,811,012   NE, linker 5.60, module VISESTUB,  description STUB.exe
dati/install/cdsetup.exe    11,680   NE, linker 5.60, module IESETUP.exe
```

`pe.py` refuses both, correctly and loudly:

```
ValueError: no PE signature at e_lfanew=128
```

`ne.py` was written for them. `883d.exe` is [12](12-883d-from-the-file.md) and
is the second most interesting file on this disc.

`cdsetup.exe` is Microsoft's — 11,680 bytes of 16-bit stub whose whole job is to
be launchable from a Windows 3.1-era autorun and hand off to the 32-bit
installer. It is why `dati/install/autorun.inf` exists.

A 16-bit binary on a CD mastered in October 1999 is not an anachronism. It is
the only kind of executable that runs on every machine the disc claims to
support, and the disc claims Windows 95.

## The Microsoft thirteen

```
dati/install/win32/it/VRML2C.EXE       3,294,464  COFF 1997-07-15  Microsoft Corporation
dati/install/win32/it/DCOM95.EXE       1,232,928  COFF 1998-03-11  Microsoft Corporation
dati/install/win32/it/bin/ie3inst.exe    366,656  COFF 1999-03-10  Microsoft Corporation
dati/install/win32/it/ie5setup.exe       494,336  COFF 1999-03-10  Microsoft Corporation
dati/install/win32/it/IE5COMP.EXE         82,064  COFF 1999-03-10  Microsoft Corporation
   ... and eight more
```

Eleven of the thirteen have an mtime **earlier than their own COFF stamp**,
which is chapter 04's subject and not this one's.

One of them deserves its own sentence, and it needs care, because its version
resource lies about it:

```
$ python tools/pe.py 883/dati/install/win32/it/VRML2C.EXE
      CompanyName       Microsoft Corporation
      FileDescription   Win32 Cabinet Self-Extractor
      InternalName      Wextract
      OriginalFilename  WEXTRACT.EXE
      ProductName       Microsoft(R) Windows NT(R) Operating System
```

That is the **extractor's** version block, not the payload's. `VRML2C.EXE` is a
Wextract self-extracting cabinet and the version resource describes the wrapper.
What it actually holds is in its strings:

```
$ python tools/strdump.py 883/dati/install/win32/it/VRML2C.EXE --min 6
00011E7C  vrml.inf
00322194  vrml.inf
003221A4  Microsoft VRML 2.0 Viewer
```

**`VRML2C.EXE`, 3,294,464 bytes, is the Microsoft VRML 2.0 Viewer**, and it
means this disc ships **three separate 3D technologies** rather than the two the
briefing described. It is [14](14-four-kinds-of-3d.md). It arrived here by
accident — it is a standard component of the Internet Explorer distribution and
nobody chose it — but it is 1.48 % of the data track and it is on the disc.

(The cabinet inside it did not parse. Slicing from the first `MSCF` signature
gives a file table offset of 16,981,028 in a 3,270,966-byte buffer, so that
signature is not the cabinet's start. Wextract's layout was not chased further,
because the identification did not need it — see [22](22-tools.md).)

`qtime30.exe`, 7,198,006 bytes, is Apple's QuickTime 3 installer for Windows.
It has no version resource, its COFF stamp is **1996-08-01** and its linker is
4.20, both of which say the installer *shell* is older than the product it
installs. It is the largest single binary on the disc.
