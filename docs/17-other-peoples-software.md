# 17 — How much of this disc is other people's software

```
$ python tools/thirdparty.py 883
$ python tools/cabdates.py 883
$ python tools/cab.py 883/dati/install/win32/it/SWDIR.CAB --list
```
Saved: [notes/thirdparty.txt](../notes/thirdparty.txt),
[notes/cabdates.txt](../notes/cabdates.txt),
[notes/cab-info.txt](../notes/cab-info.txt).

## The denominator, before any number

This material is the **data session** of a CD Extra, copied to a filesystem. The
disc also has a first session with ten audio tracks and that session is not
here. So:

```
DENOMINATOR
  data track, as copied : 222271591 bytes in 142 files
  audio session         : NOT PRESENT in this material
  whole disc            : unknown; every share below is over the
                          data track only, and is therefore an
                          upper bound on the whole-disc share.
```

Every percentage in this chapter is over 222,271,591 bytes. The same numerators
over a whole-disc denominator would be roughly half as large and would still
look like real numbers. If the original CD is found and dumped, every figure
here needs recomputing.

## Three tiers, because they are three different claims

```
TIER 1 -- redistributed third-party installers
dati/install/win32/  (76 files)                   40956564  18.426%   Microsoft Internet Explorer 5 (Italian, Tiscali-branded)
dati/install/ie45.sea  (1 files)                  14493531   6.521%   Microsoft Internet Explorer 4.5 for Macintosh
dati/install/qtime30.exe  (1 files)                7198006   3.238%   Apple QuickTime 3 installer, Windows
dati/install/macintosh/  (5 files)                 6037440   2.716%   Apple QuickTime 3 installer, Macintosh
dati/install/cdsetup.exe  (1 files)                  11680   0.005%   Microsoft IE setup stub
dati/install/autorun.inf  (1 files)                     51   0.000%   Microsoft IE setup stub
TIER 1 TOTAL                                      68697272  30.907%

TIER 2 -- engine runtime shipped inside the product
dati/xtras/RVRPLAY.X32                             1069056   0.481%   Live Picture / RealVR Xtra
xtras/CDPRO.X32                                      76800   0.035%   Penworks CD Pro Xtra
xtras/FileIo.x32                                     25088   0.011%   Macromedia FileIO Xtra
883.exe [runtime part]                             2585248   1.163%   Director runtime (53456 bytes are the embedded movie)
dati/VR.EXE [runtime part]                         1695717   0.763%   Director runtime (939084 bytes are the embedded movie)
TIER 2 TOTAL                                       5451909   2.453%

REPORTED SEPARATELY -- mixed, not split
dati/install/883d.exe                              3811012   1.715%   MindVision VISE stub + Activeworlds client payload

TIER 3 -- authored content
  files                 : 51
  bytes                 : 144311398  (includes 992540 bytes of embedded
                          Director movie recovered from the projectors)
  share of data track   : 64.926 %

SUMMARY
  tier 1 redistributed  :    68697272    30.907 %
  tier 2 engine runtime :     5451909     2.453 %
  883d.exe (mixed)      :     3811012     1.715 %
  tier 3 authored       :   144311398    64.926 %
  ------------------------------------------------------
  checksum              :   222271591   100.000 %
```

The checksum is exact.

**Tier 1** is software nobody involved in this CD-ROM wrote a byte of.
**Tier 2** is engine runtime that ships as part of the product — a Director
projector is 93 % Macromedia's code by bytes, and that code is not a
redistributable the user installs, it is the product's own skin, so it is
counted separately rather than lumped in.

The projector split is measured, not assumed: `director.py` reports where each
embedded Director container begins, so the boundary between "runtime" and
"authored" is a byte offset and not an estimate. `883.exe` is 2,585,248 bytes of
runtime and 53,456 bytes of movie; `VR.EXE` is 1,695,717 and 939,084.

**`883d.exe` is not split** and is on its own line. Its 16-bit VISE stub and its
Italian dialog text were written for this product; its Activeworlds payload was
not; and the payload is compressed, so there is no honest place to draw the
line. Reporting it separately is the only way to avoid choosing a number.

## The answers

```
  'somebody else's software', tiers 1+2  : 33.360 % of the data track
  the same, counting 883d.exe as well    : 35.074 %

  the whole of dati/install              : 32.621 % of the data track
```

The briefing's starting figure of **32.621 %** for `dati/install` reproduces
exactly. The honest third-party figure is a little higher — **33.360 %** — and
higher again at **35.074 %** if the Activeworlds installer is counted, which it
probably should be.

I predicted 35.4 % for the middle definition. The measured value under the same
definition is 35.074 %, which is the closest a numeric prediction came in this
session and is still not right.

## Inside `dati/install`

```
$ python tools/cabdates.py 883
cabinets            : 51
bytes on disc       : 35180825
bytes expanded      : 64394959
expansion ratio     : 1.830 x
files inside        : 1241
```

Fifty-one cabinets holding **1,241 files** which expand to 64.4 MB — nearly
three times what the CD-ROM's authors made. They are Microsoft's Internet
Explorer 5 for Italian, branded for Tiscali, and this repository takes the same
scope decision that pc-lucignolo-doc took on DirectX: **identify them, count
them, and do not census Microsoft's contents.**

Within `dati/install` (72,508,284 bytes):

| | bytes | share of `dati/install` |
|---|---:|---:|
| `win32/` — Internet Explorer 5, Windows | 40,956,564 | 56.49 % |
| `ie45.sea` — Internet Explorer 4.5, Macintosh | 14,493,531 | 19.99 % |
| `qtime30.exe` — QuickTime 3, Windows | 7,198,006 | 9.93 % |
| `Macintosh/` — QuickTime 3, Macintosh | 6,037,440 | 8.33 % |
| `883d.exe` — Activeworlds | 3,811,012 | 5.26 % |
| stubs | 11,731 | 0.02 % |

**Internet Explorer is 76.48 % of `dati/install`** across both platforms, and
QuickTime is 18.26 %. I predicted IE alone would be above 85 % and it is not,
because I had not counted the Macintosh half of QuickTime as a separate item.

Note that this is a **hybrid disc**: it ships the browser twice and QuickTime
twice, once for each platform. 20,530,971 bytes — 9.24 % of the data track — is
Macintosh software that a Windows user will never touch, and vice versa for
another 48,154,570.

## The two exceptions, which turned out not to be exceptions

The briefing singled out `SWDIR.CAB` and `SWFLASH.CAB` as in scope, on the
reasoning that they are the Shockwave runtimes this product runs on. **They are
not**, and the measurement says so.

```
$ python tools/cab.py 883/dati/install/win32/it/SWDIR.CAB --list
       24060  swdir.inf        1999-02-03 18:58:44
      287232  SwDir.dll        1999-02-03 18:22:52
      375808  iml32.dll        1998-12-20 02:29:44
      945152  dirapi.dll       1998-12-20 02:29:40
       12288  CBrowser.x32     ...
      204288  flashass.x32
      ... 19 files, 2,868,368 bytes

$ python tools/cab.py 883/dati/install/win32/it/SWFLASH.CAB --list
        3207  swflash.inf      1998-12-09 17:31:06
      184320  SwFlash.ocx      1998-10-29 16:15:58
       2 files, 187,527 bytes
```

`SwDir.dll` and `SwFlash.ocx` are the **browser plug-ins** — Shockwave for
Director and Flash as an ActiveX control, for viewing Shockwave content inside
Internet Explorer. This product does not run in a browser. It runs from
`883.exe`, which carries its own Director 7.0.2 runtime in its overlay
([08](08-twenty-one-binaries.md)), and it loads its Flash through Director's
own `Flash Asset.x32`, which is listed in every `XTRl` chunk on the disc.

Both cabinets sit in `dati/install/win32/it/` with mtimes of 1998-09-08
20:42:12 and 20:45:00 — inside the same 39-minute run that wrote the other 49
cabinets. They are components of the Internet Explorer distribution and arrived
with it.

So they are **tier 1, not tier 2**: Microsoft's package, not this product's
runtime. Together they are 1,590,936 bytes, 0.716 % of the data track. The
prediction that they would be under 4 MB holds; the reasoning behind singling
them out does not.

## The three-point curve

Three Italian discs, three dates, one measurement:

| disc | year | third-party software | denominator |
|---|---:|---:|---|
| **883 / Viaggio al centro del Mondo** | 1999 | **32.621 %** | 222 MB data track of a CD Extra |
| Grande Fratello | 2003 | 15.57 % | whole disc |
| Lucignolo | 2007 | 3.15 % | whole disc |

**The denominator is not the same in all three rows and the row that differs is
the new one.** This disc's figure is over a data track; the other two are over
whole discs. If the audio session is roughly 45½ minutes
([07](07-twenty-four-sectors.md)) and the data track runs to the end of a
74-minute disc, the whole disc is on the order of 650 MB, and 72.5 MB of
installers over that is around **11 %** — which is *below* Grande Fratello's
15.57 % and inverts the trend.

So the curve, stated honestly, has two forms and they disagree:

- **per data track**, 32.62 → 15.57 → 3.15, monotonically down over eight years;
- **per disc**, ~11 → 15.57 → 3.15, up then down.

Neither is wrong. They measure different things, and which one is meaningful
depends on a question this repository cannot answer: whether "how much of a disc
is other people's software" should be normalised by the medium or by the
software.

**What can be said without a denominator argument** is the absolute number:
**72.5 MB of installers on a 1999 CD, against DirectX 8.1 four times over on a
2003 one and DirectX 9.0c on a 2007 one.** The 1999 disc ships an entire web
browser twice and an entire media framework twice, because in 1999 you could not
assume the buyer had either. By 2003 you could assume the browser and by 2007
you could assume nearly everything.

That is the real trend and it is not a percentage. It is a list of what a
publisher believed was already on your machine, and it got longer every year.
