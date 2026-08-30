# 10 — Three movies and a stub

```
$ python tools/director.py 883/dati/menuDir7.dxr --cast
$ python tools/director.py 883/dati/menuDir7.dxr --names
$ python tools/director.py 883/883.exe --overlay --names
$ python tools/director.py 883/883.exe --overlay --scripts
$ python tools/resolve.py notes/refs-collected.txt 883
```
Saved: [notes/director-cast.txt](../notes/director-cast.txt),
[notes/director-names-menuDir7.txt](../notes/director-names-menuDir7.txt),
[notes/director-names-SLOT.txt](../notes/director-names-SLOT.txt),
[notes/director-names-VRMAC.txt](../notes/director-names-VRMAC.txt),
[notes/director-names-883exe.txt](../notes/director-names-883exe.txt),
[notes/director-meta-chunks.txt](../notes/director-meta-chunks.txt),
[notes/resolve.txt](../notes/resolve.txt).

## The five containers, side by side

| | `883.exe` stub | `menuDir7.dxr` | `SLOT.DXR` | `VRMAC.DXR` | `VR.EXE` stub |
|---|---:|---:|---:|---:|---:|
| bytes | 53,456 | 15,321,569 | 6,053,234 | 930,324 | 939,084 |
| Director | 7 | 7 | 7 | 7 | 6.5 |
| cast members | 23 | 337 | 290 | 77 | 77 |
| bitmaps | 1 | 230 | 158 | 42 | 42 |
| sounds | 0 | 3 | 8 | 1 | 1 |
| `Lscr` scripts | 11 | 106 | 88 | 25 | 25 |
| handlers | 10 | 100 | 75 | 31 | 31 |
| names in `Lnam` | 35 | 68 + 276 = 344 | 67 + 205 = 272 | 93 | 85 |
| string-literal bytes | 150 | 2,814 | 2,330 | 890 | 890 |

Everything anyone wrote is in the last three rows. Counting the three `.dxr`
files and the `883.exe` stub — `VR.EXE`'s overlay is the same movie as
`VRMAC.DXR` and would be counted twice — that is **216 handlers, 744 names and
6,184 bytes of string literal** for the entire product.

## Who made it

The `VWFI` chunk is Director's movie-info block and it carries the "created by"
and "modified by" fields plus the authoring machine's own path. All three
movies:

```
SLOT.DXR       Emanuele Belloni -            Alessandro ciao - Moltimedia    E:\883\CD\dati\
menuDir7.dxr   Eric Blanpied - Apple Computer  Alessandro ciao - Moltimedia  E:\883\CD\dati\
VRMAC.DXR      Eric Blanpied - Apple Computer  ema eee - ema                 E:\883\CD\dati\
VR.EXE stub    Emanuele Belloni -                                            E:\883\CD\dati\
```

**`Moltimedia`** — with an `o`, and it is spelt that way in all three files, so
it is a name and not a typo. It is the only company on this disc that made any
of it, and [12](12-883d-from-the-file.md) finds the same string again in a
place that matters much more.

**`Emanuele Belloni`** is a person. `ema eee - ema` is somebody filling in a
dialog box without caring.

**`Eric Blanpied - Apple Computer`** is not. It is the *created-by* field of
`menuDir7.dxr` and `VRMAC.DXR`, and it is inherited: both movies were started
from an Apple-supplied QuickTime VR Director template and the original author
field was never cleared. That is not speculation — the name table of
`menuDir7.dxr` carries the entire Apple sample-code vocabulary alongside it:

```
QTVROpen  QTVRClose  QTVRSetFOV  QTVRSetPanAngle  QTVRSetTiltAngle
QTVRSetQuality  QTVRUpdate  QTVRSetNodeID  QTVRGetHotSpotName
InitPanoCallbacks  resetCallbackCheckboxes
TestMouseOverHandler  SampleMouseOverHandler
TestRolloverHotSpotHandler  SampleRolloverHotSpotHandler
TestPanZoomStartHandler  SamplePanZoomStartHandler
TestNodeLeaveHandler  SampleNodeLeaveHandler
```

`Test…` and `Sample…` pairs are the signature of a demonstration file. The
Italian menu of an 883 CD-ROM is descended from Apple's QuickTime VR Director
demo, and the provenance is still sitting in the file. That is
[14](14-four-kinds-of-3d.md)'s problem as much as this chapter's.

`E:\883\CD\dati\` is the authoring machine's own path — a Windows drive letter,
which places the Director half of the production on Windows while
[06](06-blue-book-and-the-mac.md) places the imaging and mastering half on
Macintosh.

## `883.exe`'s stub: a launcher, 35 names long

Thirty-five names, eleven scripts, ten handlers, one bitmap. The whole
literal pool:

```
Lscr 131   dati\MenuDir7.dir
Lscr 132   Macintosh,PowerPC   Macintosh,68K   shared:   shared\
Lscr 133   Migliaia
Lscr 136   dati\install\qtime30.exe
Lscr 138   Start   Setup
```

and three text members:

```
STXT 144 (18 bytes)   INSTALLA QUICKTIME
STXT 146 (2 bytes)    Si
STXT 147 (2 bytes)    No
```

with a name table containing `platform`, `machineType`, `colourdepth`,
`quickTimePresent`, `QuickTimeVersion`, `open`, `quit`, `alertHook`.

So the entire program `883.exe` is: work out the platform, check the colour
depth is `Migliaia` — thousands, 16-bit, exactly what `LEGGIMI.TXT` demands —
check whether QuickTime is present and what version, offer `INSTALLA
QUICKTIME` / `Si` / `No`, run `dati\install\qtime30.exe` if asked, then open
`dati\MenuDir7.dir`.

It names the **source** movie, `MenuDir7.dir`, not the protected `menuDir7.dxr`
that ships. Director projectors substitute the extension at load time, which is
why the reference is "broken" and the product works.

`shared:` and `shared\` sit adjacent in the same script — the Macintosh and
Windows path separators, both compiled into one movie, because one movie had to
run on both.

## `menuDir7.dxr`: the product

337 cast members, 230 of them bitmaps totalling 14.9 MB. Its frame-label list,
from the `VWLB` chunk, is the site map:

```
0  Ric  PN  Esci  FOTO  Menu  Monaco  Tokyo  Fine  Notte  883d  Tiscali
```

Twelve sections. `Menu`, `Ric` (*ricerca*? *ricomincia*?), `FOTO`, `Esci`
(quit), `Fine`, `Notte` (night), and then three destinations: **`Monaco`**,
**`Tokyo`**, and the two installers **`883d`** and **`Tiscali`**.

Its literal pools name every other file the product touches:

```
Lscr 2988   http://www.883d.com          install\883d.exe
Lscr 2986   tiscali
Lscr 2999   install\cdsetup.exe          install:ie45.sea
Lscr 2996   vr.exe                       Vrmac
Lscr 2652   http://www.energybank.it     http://www.883.com
Lscr 2649   H883D1.Mov H883D2.mov H883D3.mov HIntro.mov Hfoto.mov Hpuls.mov Hexit.mov
Lscr 2634   slot
```

`Lscr 2999` carries `install\cdsetup.exe` **and** `install:ie45.sea` — a
backslash and a colon, the Windows installer and the Macintosh one, in one
script.

`Lscr 2996` names **both** `vr.exe` and `Vrmac`, which is as close as this disc
comes to explaining why it ships two projectors: the menu knows about the
standalone executable and about the movie version of the same thing.
[20](20-open-questions.md) still has the question of which one actually runs.

**`http://www.energybank.it`** is the third company name on the disc, after
Moltimedia and Penworks, and the only one that appears as a link the user could
click. The cast member names around it are `coll_energybank`,
`Interfaccia_energybank_01/02/03`.

## Tokyo

`Tokyo` is a frame label, a camera name in three scripts (`Lscr 2954`:
`camera`, `tokyo`, `menu`; `Lscr 2976`: `camera`, `Tokyo`, `NX`, `Menu`,
`Tokyo`, `Tokyo`, `fine`), and there is **no Tokyo file anywhere in this tree**.
`dati/Vrmedia/` holds five Monaco panoramas and nothing else.

Either the Tokyo scene is built from bitmaps inside `menuDir7.dxr` — which has
230 of them and 14.9 MB to hide it in — or it is a section that was cut and
whose navigation survived. This repository cannot tell which without rendering
the movie, which it does not do. [20](20-open-questions.md).

There is a related list in `Lscr 2957` that reads like hot-spot names in a
scene:

```
Telefono  Lab1  Lab2  EKG  Muletto  Pompa  Tagliere  Pompa2  Muletto2
```

Telephone, two labs, an EKG, a forklift, two pumps, a chopping board. Plus
`motorb1` in `Lscr 2977`. Whatever that room is, it is not Monaco.

## The names, and what they are made of

`menuDir7.dxr` carries **344 names in two tables** (68 and 276). Sorting them by
origin is itself a measurement of how the product was assembled:

| origin | examples | roughly |
|---|---|---|
| Lingo built-ins | `sprite`, `member`, `puppetSound`, `updateStage`, `rollOver` | ~90 |
| Apple's QTVR sample | `QTVRSetFOV`, `InitPanoCallbacks`, `SampleNodeLeaveHandler` | ~60 |
| FileIO Xtra | `createFile`, `openFile`, `writeString`, `getOSDirectory`, `DeleteFile` | ~12 |
| CD Pro Xtra | `TrackTimeElapsed`, `cd`, `currTrack` | ~6 |
| RealVR | `RealVRXtra`, `Map`, `texCoords` | ~4 |
| **written here, in Italian** | `initFilePreferenze`, `decodevinti`, `gTrackVinte`, `gPallineAttive`, `suonomono`, `speedGiro`, `glingua`, `startGiro`, `attivatore`, `testnodo`, `magicroll`, `rollme`, `esci` | **~50** |

Across all five containers there are **well over fifty Italian identifiers**,
which was the prediction, and they cluster in exactly the places you would
expect: the preference file, the unlock logic, the panorama spin, the language
switch.

`suonomono` (mono sound), `culoRand` in `SLOT.DXR` (which translates
approximately as "luck-random" and less approximately as something else), and
`gLampeggiaMerdone` — also `SLOT.DXR`, also untranslatable in a document — are
the three that make it clear nobody expected these names to be read again.

## Fifteen references that work only by luck

```
$ python tools/resolve.py notes/refs-collected.txt 883

names checked : 37
  EXACT       1
  CASE       15
  BASENAME   15
  ABSENT      6
```

Thirty-seven filename references harvested from the Lingo literal pools, the
name tables and the disc's plain-text files. **Fifteen of them differ from
the shipped filename in letter case:**

```
883mach.mov     ->  dati/video/883mach.Mov
H883D2.mov      ->  dati/video/H883D2.Mov
HIntro.mov      ->  dati/video/HIntro.Mov
Hpuls.mov       ->  dati/video/Hpuls.Mov
Monaco01.jpg    ->  dati/Vrmedia/Monaco01.JPG
monaco08.jpg    ->  dati/Vrmedia/monaco08.JPG
monazz.mov      ->  dati/video/monAzz.mov
vr.exe          ->  dati/VR.EXE
closeie.EXE     ->  dati/install/win32/it/bin/closeie.exe
   ... and six more
```

Every one of them worked, on every machine this disc ever ran on, because both
target filesystems were case-insensitive. They are invisible until something
compares strings, which is what this repository does.

Interestingly, `Lscr 2649` gets it wrong within a single literal pool:
`H883D1.Mov` with a capital M and `H883D2.mov`, `H883D3.mov`, `HIntro.mov`,
`Hfoto.mov`, `Hpuls.mov`, `Hexit.mov` with a small one — seven filenames typed
in one sitting, one of them differently. The disc's own files are `H883D1.Mov`,
`H883D2.Mov`, `H883D3.Mov`, `HIntro.Mov`, `Hfoto.Mov`, `Hpuls.Mov`,
`Hexit.Mov` — all capital. So the *one* that matches is the first one typed.

## Six references that resolve to nothing

```
dati\MenuDir7.dir     the projector's source movie — substituted at load time
pref883CD.txt         written at runtime, in the OS directory — chapter 11
ICWCONN1.EXE          Microsoft's Internet Connection Wizard, installed by a cabinet
.swf                  a fragment of a constructed path, not a name
video1.mov            <-- nothing on this disc
video2.mov            <-- nothing on this disc
```

Four of the six are explained and are not defects. The other two are
[15](15-nineteen-movies.md), and between them they are 55,648,873 bytes.
