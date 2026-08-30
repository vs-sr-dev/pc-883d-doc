# 14 — Four kinds of 3D on one disc

```
$ python tools/jpeg.py 883/dati/Vrmedia/*.JPG
$ cat -A 883/dati/Vrmedia/Monaco01.ivr
$ python tools/pe.py 883/dati/xtras/RVRPLAY.X32 --imports
$ python tools/director.py 883/dati/menuDir7.dxr --names
$ python tools/strdump.py 883/dati/install/win32/it/VRML2C.EXE --min 6
```
Saved: [notes/jpeg.txt](../notes/jpeg.txt),
[notes/pe-core.txt](../notes/pe-core.txt),
[notes/director-names-menuDir7.txt](../notes/director-names-menuDir7.txt),
[notes/director-meta-chunks.txt](../notes/director-meta-chunks.txt).

The briefing described two three-dimensional technologies on this disc and
asked for a chapter comparing them. There are four, and the fourth is the
funniest.

## 1. RealVR — photographic, spherical, 1996

`dati/xtras/RVRPLAY.X32`, 1,069,056 bytes, is **the oldest file on the disc**:
COFF 1996-10-09 03:24:50 UTC, linker 3.10, no version resource. It is a
Director Xtra, and `dati/VRMAC.DXR`'s Xtra list names it in full:

```
$ grep RealVR notes/director-meta-chunks.txt
      110  RealVRXtra Authoring
```

`RealVRXtra Authoring` appears in the `XTRl` list of `VRMAC.DXR` and
`menuDir7.dxr` and **not** in `SLOT.DXR`'s. Whatever RealVR does on this disc,
the slot machine does not do it.

Its media is five JPEGs and five 73-or-74-byte descriptors:

```
#VRML V2.0 utf8

Vista {
	type "SPHERE"
	filename "Monaco01.jpg"

}
```

A `#VRML V2.0 utf8` header — the real one, byte for byte — followed by a node
called **`Vista`** with a field `type` set to `"SPHERE"`. `Vista` is in no
version of the VRML97 node set; VRML's own header is being used as a wrapper for
a single proprietary node, which is exactly the kind of thing that happened to
VRML in 1996. The five files contain nothing else.

The five JPEGs are, every one of them:

```
dimensions      : 2000 x 1000   (aspect 2.0000)
SOF             : SOF0  baseline DCT, Huffman
components      : 3   id1=1x1/q0 id2=1x1/q1 id3=1x1/q1
subsampling     : 4:4:4
APP0 JFIF       : version 1.02, units 1 (pixels per inch), density 72x72
other APPn      : APP13, APP14
COM comment     : b'File written by Adobe Photoshop\xa8 4.0\x00'
```

**Exactly 2000 × 1000, aspect exactly 2.0000, all five.** A sphere unwrapped
equirectangularly is 2:1, so the `.ivr` files are telling the truth about what
they point at. **4:4:4 chroma** — no subsampling at all, which is an expensive
choice and the right one for something that will be resampled as the viewer
pans. No EXIF on any of them.

The `0xA8` in `Photoshop®` is Mac Roman, so these were written on a Macintosh
([06](06-blue-book-and-the-mac.md)).

Two things about the set. The numbering is **`Monaco01`, `Monaco05`,
`Monaco06`, `monaco07`, `monaco08`** — a gap between 01 and 05, so a larger
shoot was cut down to five. And the capitalisation changes at 07: the first
three have a capital `M` and the last two do not. The `.ivr` files split the
same way for a second, independent reason — `Monaco01/05/06.ivr` are 73 bytes
and end with `}`, while `monaco07/08.ivr` are 74 bytes and end with `}\r`. The
one-byte difference is a trailing carriage return, not the filename length I
predicted. **Two batches, visible in the case of one letter and in one byte of
whitespace.**

All five `.ivr` files quote their JPEG as `.jpg` while the files on disc are
`.JPG`. Five references, five case mismatches, zero consequences — the standing
theme of [10](10-three-movies-and-a-stub.md).

And the Xtra's imports are the most interesting thing about it:

```
imports: 5 DLLs
  KERNEL32.dll  86    USER32.dll  30    GDI32.dll  16
  comdlg32.dll   1    WSOCK32.dll 24
```

**Twenty-four Winsock calls in a panorama viewer.** RealVR streamed panoramas
over a network. On this disc it opens five files off a CD, and it carries the
whole networking stack it does not need — the oldest binary here, and the only
one on the disc that can open a socket.

## 2. QuickTime VR — Apple's, and it came with the furniture

`menuDir7.dxr`'s name table contains sixty-odd QuickTime VR names:

```
QTVROpen  QTVRClose  QTVRGetQTVRType  IsQTVRMovie
QTVRSetFOV  QTVRSetPanAngle  QTVRSetTiltAngle  QTVRSetQuality  QTVRUpdate
QTVRSetNodeID  QTVRGetNodeID  SetPanoNode  SwingPanoMovie  CollapsePanoMovie
QTVRSetTransitionMode  QTVRSetTransitionSpeed  QTVRZoomOutEffect  ZoomNavMovie
QTVRGetHotSpotName  QTVRSetHotSpotID  QTVRPassMouseDown  QTVRCollapseToHotSpotRgn
InitPanoCallbacks  resetCallbackCheckboxes  processNavgResult
gQTVRInstance  gQTVRObj  gLastPanoMovieData  gSceneLoaded  gNodoVR
```

with literal pools to match:

```
Lscr 2918   QTVRPanorama  QTVRPanorama  MouseOverHandler Check
            RolloverHotSpotHandler Check  MouseDownHandler Check
            PanZoomStartHandler Check  MouseStillDownHandler Check
            NodeLeaveHandler Check
Lscr 2931   jump  Current Node ID  stil  Current Hot Spot ID  navg  misc
            undf  pan   invisible  Object From Pano  visible
Lscr 2941   The QuickTime VR movie '  ' has been opened. It is currently using
            k of RAM.  To see the movie go to the next section: 'Display'
            Movie Info  ' could not be opened.  Make sure the pathname is
            correct and the movie is a valid QTVR movie. If that still doesn't
            work try resaving it in QTVRPlayer.
```

That last one is an **English error message, complete, with instructions
referring to a section called 'Display' that does not exist in this product**.
Together with the `Test…`/`Sample…` handler pairs and the `Eric Blanpied - Apple
Computer` author field ([10](10-three-movies-and-a-stub.md)), the conclusion is
not subtle: `menuDir7.dxr` was started from **Apple's QuickTime VR Director
sample movie**, and the sample's scaffolding — its handlers, its diagnostic
dialogs, its author name — is still in the shipped product.

Is any of it reachable? There is no `.mov` file on this disc that is a QTVR
panorama. All nineteen are flat video ([15](15-nineteen-movies.md)). So the
QuickTime VR layer is, on the evidence available here, **dead code carried into
a commercial product because it came with the template**.

Except that it is not quite dead, because it is doing one job:
`menuDir7.dxr`'s panorama navigation — `speedGiro`, `startGiro`, `gNodoVR`,
`testnodo`, `verso`, `tempYaw`, `tempOrientation` — is Italian code written on
top of Apple's scaffolding, and `Lscr 2968` names `RealVRXtra` in the same
movie. **The Italian authors used Apple's QuickTime VR sample as the chassis
and put RealVR in it.**

That is a small, specific, slightly absurd fact about how this thing was made,
and it took two independent chunk types and a name table to see it.

## 3. Microsoft VRML 2.0 Viewer — 3.3 MB of accident

```
dati/install/win32/it/VRML2C.EXE   3,294,464 bytes
    version resource: "Win32 Cabinet Self-Extractor", Wextract, Microsoft
    strings:  vrml.inf     Microsoft VRML 2.0 Viewer
```

A third rendering technology, **1.482 % of the data track**, sitting in the
Internet Explorer folder. Nobody chose it. It is a standard optional component
of the IE distribution and it arrived because the whole distribution arrived.

It is worth a paragraph rather than a footnote for one reason: it means this
disc ships Microsoft's VRML renderer and never uses it, ships Apple's
QuickTime VR scaffolding and barely uses it, and ships RealVR — the one it
does use — as a 1996 Xtra with a networking stack it does not need. Three
different companies' answers to "how do you put 3D on a CD" are on the same
222 MB, and the product uses one and a half of them.

## 4. Activeworlds and RenderWare 2.1 — the only one that mattered

[12](12-883d-from-the-file.md) and [13](13-the-world-that-is-gone.md). Polygonal,
networked, avatars, and the only one of the four that is a *place* rather than a
picture.

## The comparison, since that was the question

| | RealVR | QuickTime VR | MS VRML 2.0 | Activeworlds |
|---|---|---|---|---|
| oldest artefact | 1996-10-09 (COFF) | inherited template | 1997-07-15 (COFF) | 1999 installer |
| geometry | none — a photograph | none — a photograph | polygons | polygons |
| navigation | pan/tilt/zoom, fixed point | pan/tilt/zoom, node graph | free | free, and shared |
| other people | no | no | no | **yes** |
| media on this disc | 5 JPEGs, 2,134,291 bytes (30 MB of pixels) | none | none | 39 cached assets |
| bytes on this disc | 1,069,056 + 2,134,658 | 0 | 3,294,464 | 3,811,012 |
| used by the product | yes | as scaffolding | no | yes |

Two of the four are **photographic**: you stand at one point and turn your head,
and the world is a picture wrapped round you. Two are **polygonal**: there is
geometry, and you move through it.

And exactly one of the four has anybody else in it. That is the whole
distinction the year 1999 was arguing about, and this one disc — a music CD-ROM
with a slot machine on it — happens to contain all four positions in the
argument, three of them by accident.
