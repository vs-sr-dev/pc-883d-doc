# 02 — The tree

```
$ python tools/census.py 883
$ python tools/mtimes.py 883 --dirs
```
Saved: [notes/census-full.txt](../notes/census-full.txt),
[notes/tree-listing.txt](../notes/tree-listing.txt).

## The whole thing

**142 files, 15 directories holding at least one file, 222,271,591 bytes.**

Five top-level entries, and one of them is the disc:

| top level | files | bytes | share |
|---|---:|---:|---:|
| `dati/` | 131 | 219,345,912 | 98.684 % |
| (root) | 3 | 2,640,768 | 1.188 % |
| `PICTURES/` | 4 | 180,253 | 0.081 % |
| `xtras/` | 2 | 101,888 | 0.046 % |
| `CDPLUS/` | 2 | 2,770 | 0.001 % |

The three files in the root are `883.exe` (the projector), `LEGGIMI.TXT` (the
readme), and `AUTORUN.INF` — **which is zero bytes long**. That is dealt with
in [05](05-four-files-that-explain.md); it is not a rounding artefact, the file
really is empty.

`CDPLUS/` and `PICTURES/` are Blue Book structures — the CD Extra standard's
own directories — and they are 0.082 % of the data track between them. They are
also, per byte, the most informative things on the disc, which is
[06](06-blue-book-and-the-mac.md) and [07](07-twenty-four-sectors.md).

## Inside `dati/`

| directory | files | bytes | share of tree |
|---|---:|---:|---:|
| `dati/video/` | 19 | 118,454,148 | 53.293 % |
| `dati/install/` | 86 | 72,508,284 | 32.621 % |
| `dati/` itself | 4 | 24,939,928 | 11.220 % |
| `dati/Vrmedia/` | 10 | 2,134,658 | 0.960 % |
| `dati/xtras/` | 1 | 1,069,056 | 0.481 % |
| `dati/flash/` | 11 | 239,838 | 0.108 % |

The briefing's starting figures reproduce exactly. `dati/install` is
**32.621 %** and `.mov` is **53.293 %**, and those two numbers point in
opposite directions about what this disc is. [17](17-other-peoples-software.md)
settles the first and [15](15-nineteen-movies.md) settles the second, and the
short version is that both are misleading and for different reasons.

## By extension

| ext | count | bytes | share | mean entropy |
|---|---:|---:|---:|---:|
| `.mov` | 19 | 118,454,148 | 53.29 % | 7.038 |
| `.cab` | 51 | 35,180,825 | 15.83 % | 7.913 |
| `.dxr` | 3 | 22,305,127 | 10.04 % | 5.081 |
| `.exe` | 18 | 21,822,635 | 9.82 % | 5.449 |
| `.sea` | 1 | 14,493,531 | 6.52 % | 7.995 |
| `.compressed` | 1 | 6,033,146 | 2.71 % | 7.826 |
| `.jpg` | 5 | 2,134,291 | 0.96 % | 7.974 |
| `.x32` | 3 | 1,170,944 | 0.53 % | 5.792 |
| `.swf` | 11 | 239,838 | 0.11 % | 7.197 |
| `.bmp` | 2 | 216,176 | 0.10 % | 1.676 |

and then a long tail: `.00j` `.00l` `.00a` `.00p` one each (that is `PICTURES/`,
[07](07-twenty-four-sectors.md)), `.ins` 1, `.txt` 2, four files with no
extension at all, `.cdp` 1, `.ico` 1, `.ini` 3, `.en` 1, `.ivr` 5, `.isk` 3,
`.inf` 2, `.dat` 1.

Twenty-five extensions for 142 files. The `.bmp` entropy of 1.676 is the
give-away that the two bitmaps are flat-coloured installer wallpaper rather
than photographs, and they are: `back.bmp` and `btns.bmp` in Microsoft's IE
setup folder.

## The four files with no extension

```
dati/install/Macintosh/Installer                          0 bytes
dati/install/Macintosh/Install QuickTime™                 0 bytes
dati/install/Macintosh/QuickTime™ Pieces/SimpleText       0 bytes
dati/install/Macintosh/QuickTime™ READ ME              4,294 bytes
```

Three of them are zero bytes. **This is damage from the copy, not a hole in the
product.** Those three are Macintosh applications, and a classic Mac
application keeps its executable code in its *resource fork*; the data fork is
legitimately empty. A copy onto a Windows filesystem writes the data fork and
discards the fork it cannot represent, so a 400 KB installer arrives as a
zero-byte file with its name intact.

The fourth, `QuickTime™ READ ME`, is 4,294 bytes because a read-me is text and
text lives in the data fork.

This matters beyond those four files, and it is the standing caveat for the
whole Macintosh half of this disc: **everything on this disc that was Macintosh
reached this repository damaged.** Where a chapter touches the Mac side —
[17](17-other-peoples-software.md) mostly — it says so.

`ie45.sea`, 14,493,531 bytes, is the other Mac payload and it survived, because
a `.sea` self-extracting archive on the Mac side of a hybrid CD was normally
built to be data-fork-only precisely so it could be copied across platforms.
Entropy 7.995 says it is compressed and intact.

## Duplicates

```
$ python tools/discdiff.py 883 ...
D:/Homebrew7/pc-883d-doc/883    142 files,    139 distinct,    222271591 bytes
```
142 files, **139 distinct SHA-1s**. The three collisions are the three
zero-byte Macintosh files, which all hash to the empty-string digest. There are
no duplicated assets on this disc — nothing is shipped twice under two names.

That is worth one line because it is unusual. Zero Comico had 491 duplicate
files, Blood & Lace 1,390.

## Naming

The names are inconsistent in three ways that matter to any tool that reads
them:

- **case**: `Monaco01.JPG` next to `monaco07.JPG`; `HIntro.Mov` next to
  `monAzz.mov`; `883.exe` next to `dati/VR.EXE`. Fifteen references inside the
  Director movies resolve only case-insensitively —
  [10](10-three-movies-and-a-stub.md);
- **a `™` and a space** in `dati/install/Macintosh/QuickTime™ Pieces/`, which
  breaks any unquoted shell loop and any hand-written glob. Every tool here
  walks with `os.walk` and every shell command in `notes/` uses `find -print0`;
- **separators**: the Director scripts carry `shared:` and `shared\` as two
  adjacent string literals, because the same movie had to run on both
  platforms. `install:ie45.sea` appears with a Macintosh colon.

None of this was a defect in 1999. Both target filesystems were
case-insensitive and each host understood its own separator. It becomes visible
only when the tree is read by something that compares strings, which is what
this repository is.
