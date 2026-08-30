# 22 — Tools

Forty-four scripts in [tools/](../tools/), Python 3, standard library only.
Thirty came from pc-lucignolo-doc — **ten of which applied and twenty of which
did not** — and **fourteen were written for this disc**.
Every number in every chapter has a command here that reproduces it, and every
command's saved output is in [notes/](../notes/).

## Written for this disc

| tool | what it measures | which chapter |
|---|---|---|
| `mtimes.py` | filesystem mtimes: distinct values, production waves, per-directory spans | [03](03-twenty-days.md) |
| `twoclocks.py` | every file with a second timestamp inside it, against its mtime | [04](04-the-year-that-is-one-too-early.md) |
| `pecensus.py` | one line per binary: format, linker, COFF, mtime, company, signature | [08](08-twenty-one-binaries.md) |
| `cabdates.py` | a cabinet's internal build dates against its own mtime | [04](04-the-year-that-is-one-too-early.md) |
| `cdxa.py` | RIFF/CDXA containers: raw sectors, sync, MSF addresses, XA subheaders | [07](07-twenty-four-sectors.md) |
| `jpeg.py` | JFIF markers, dimensions, subsampling, COM comments | [06](06-blue-book-and-the-mac.md), [14](14-four-kinds-of-3d.md) |
| `director.py` | Macromedia Director containers: map, cast, names, scripts, text, overlays | [09](09-opening-director.md)–[11](11-the-slot-machine.md) |
| `mov.py` | QuickTime atom trees: order, codecs, 1904-epoch dates, durations | [15](15-nineteen-movies.md) |
| `swf.py` | SWF headers and tag streams | [16](16-eleven-flash-banners.md) |
| `ne.py` | 16-bit New Executable headers, segments, name tables, resources | [12](12-883d-from-the-file.md) |
| `vise.py` | the uncompressed manifest of a MindVision VISE installer | [12](12-883d-from-the-file.md), [13](13-the-world-that-is-gone.md) |
| `thirdparty.py` | three tiers of other people's bytes, with the denominator on every line | [17](17-other-peoples-software.md) |
| `resolve.py` | do the filenames the product says out loud exist, and in what case | [10](10-three-movies-and-a-stub.md) |
| `collectrefs.py` | harvests those filenames out of the five Director containers and the text files | [10](10-three-movies-and-a-stub.md) |

## Inherited and applied

| tool | used for |
|---|---|
| `census.py` | the whole-tree census: extensions, magics, entropy, SHA-1 |
| `pe.py` | every PE file; `pecensus.py` and `twoclocks.py` both call its parser |
| `strdump.py` | every string in this repository. There is no `strings` in this shell |
| `hunt.py` | token search over printable runs, never over raw bytes |
| `discdiff.py` | content overlap against the four previous discs |
| `cab.py` | the 51 cabinets; `cabdates.py` calls its reader |
| `mpeg1.py` | the three MPEG-1 stills recovered from `PICTURES/` |
| `bmp.py` | the two BMPs in Microsoft's installer folder |
| `rsrc.py` | resource directory census of the projectors and Xtras |
| `zob.py` | the obfuscation scan. Returned empty, which is a result |

## Did not apply, and why

A tool that does not apply is not a tool that returned nothing. Each of these
was run or examined and the reason it produced nothing is a fact about the
material, not about the tool.

| tool | why not |
|---|---|
| `iso9660.py` | there is no image. No volume descriptors, no directory records, no path table |
| `padecho.py` | no image, therefore no padding, therefore no writer fingerprint |
| `ccd.py` | no CloneCD control file |
| `subch.py` | no subchannel |
| `rawsect.py` | wants an image. **The question it asks was answered anyway** — by `cdxa.py`, on the contents of three files rather than on a disc. See below |
| `dates.py` | its entire subject is the seven-byte ISO 9660 recording date, which this material does not contain |
| `timeline.py` | requires `--iso`; its other three clocks (CAB, PE, archive member) are covered by `twoclocks.py` and `cabdates.py` |
| `clocks.py` | subtracts an Inno Setup timestamp from a COFF timestamp. There is no Inno Setup here |
| `inno.py`, `msi.py` | no Inno Setup, no MSI. The installers here are VISE and IEAK |
| `accounting.py` | three denominators for an image, an install and an expanded tree. Only one exists here; `thirdparty.py` replaces it and prints its denominator on every line |
| `refcheck.py` | its pattern matches `..\`-relative paths, which is the shape Lucignolo's engine used. This disc addresses media by bare filename, so it returns zero — and its zero means "pattern did not match", not "no broken references". `resolve.py` was written to ask the same question in this disc's shape |
| `gamestats.py`, `stock.py` | no game statistics, no stock-art census applicable |
| `avi.py`, `avibytes.py` | no AVI |
| `tga.py` | no TGA |
| `cast.py` | a Blood & Lace character-data reader. Nothing to do with a Director cast, despite the name |
| `audio.py`, `compare.py` | `compare.py` compares two namespaces of one image; there is one namespace here and no image |

### `rawsect.py`, and the one that came back

The briefing listed `rawsect.py` as inapplicable with a note to look before
declaring it dead. That was right. The tool itself still wants an image and
still cannot run — but three files in `PICTURES/` turned out to be
`RIFF....CDXA` containers holding **raw 2,352-byte Mode 2 sectors with their
sync patterns and absolute MSF addresses intact**. `cdxa.py` exists because of
that note, and [07](07-twenty-four-sectors.md) is the only physical geometry
this repository has.

## The four bugs in `director.py`

The briefing asked for two wrong readers with the reason each looked right.
There were four, all the same bug in four places, and the fourth was found only
because the third had a falsifier attached.

**The rule that was missing:** the `XFIR` byte-swap applies to the chunk
**framing** — the four-character tags, and the lengths and offsets inside `imap`
and `mmap`. Every chunk **body** stays big-endian.

Breaking it never crashes. It yields plausible positive integers.

| # | chunk | wrong value | what it really is | what falsified it |
|---:|---|---:|---:|---|
| 1 | `Lnam` | 17,152 names | `0x4300` → 67 | dumping bytes; `namesOffset` came out as 20, the header length |
| 2 | `Lscr` | 65,535 handlers | 0x30 is `factoryNameID` = −1 | `literalsOffset + 8×count == literalsDataOffset`, 88 of 88 |
| 3 | `CASt` | type 16,777,216 | `0x01000000` → 1, bitmap | bitmap members must equal `BITD` chunks. They do, on all five containers |
| 4 | `STXT` | 301,989,888 bytes of text | `0x12000000` → 18 | `INSTALLA QUICKTIME` is eighteen characters |

Bug 2 is the instructive one. **Eighty-eight scripts × 65,535 handlers =
5,767,080**, printed without complaint, and the number is only obviously absurd
if you already know what a Director movie looks like. The fix was not a better
guess at the offsets; it was finding an *arithmetic identity between three
fields* that the right offsets satisfy and wrong ones do not.

Bug 3's falsifier is the pattern to copy: two independent censuses of the same
file must agree. The number of type-1 cast members and the number of `BITD`
chunks are computed from different chunks by different code paths, and they
agree exactly on `SLOT.DXR` (158), `menuDir7.dxr` (230), `VRMAC.DXR` (42),
`VR.EXE`'s overlay (42) and `883.exe`'s overlay (1). So does sound against
`sndS`, and palette against `CLUT`. `director.py --cast` prints that check on
every run.

**A fifth thing was wrong and was not a parser bug.** The first chunk census
counted `mmap` entry 0 — the outer `RIFX` container, whose declared length is
the whole file — and therefore double-counted every byte, reporting `BITD` in
`SLOT.DXR` as 44.68 % when it is 89.39 %. The tool now excludes entry 0 and
prints its size on a separate line, so the exclusion is visible rather than
assumed.

## Two smaller things that went wrong

**`vise.py --tree` does not work and the output says so.** The adjacency
heuristic — pair each name with the path that follows it — produces garbage,
because compressed data generates false Pascal strings by the thousand and they
interleave with the real manifest. It reported 22 destinations including `%3\`
and `1LV80\`. The path listing, which does not guess at pairing, is correct and
is what [13](13-the-world-that-is-gone.md) uses. The broken mode is left in
place with its output shown, because "this heuristic does not work on this data"
is worth more than a tool that silently omits it.

**`VRML2C.EXE`'s embedded cabinet did not parse.** Slicing from the first `MSCF`
signature yields a file table offset of 16,981,028 in a 3,270,966-byte buffer,
so that signature is not the cabinet's start. Wextract's container layout was
not chased further because the identification did not need it — two strings,
`vrml.inf` and `Microsoft VRML 2.0 Viewer`, settled what the file is. That is a
deliberate stop, not a silent failure.

## Reproducing everything

```
python tools/census.py     883
python tools/mtimes.py     883 --distinct
python tools/mtimes.py     883 --waves --gap 86400
python tools/twoclocks.py  883
python tools/pecensus.py   883 --sort coff
python tools/cabdates.py   883
python tools/thirdparty.py 883
python tools/mov.py        883/dati/video --recurse --summary
python tools/swf.py        883/dati/flash --recurse
python tools/jpeg.py       883/PICTURES/JACKET01.00J 883/dati/Vrmedia/*.JPG
python tools/cdxa.py       883/PICTURES/JACKET01.00A 883/PICTURES/JACKET01.00L 883/PICTURES/JACKET01.00P --map
python tools/ne.py         883/dati/install/883d.exe --entries
python tools/vise.py       883/dati/install/883d.exe
python tools/director.py   883/dati/menuDir7.dxr --map --cast --names --scripts
python tools/director.py   883/883.exe --overlay --map --names --scripts --text
python tools/director.py   883/dati/VR.EXE --overlay --map --cast
python tools/resolve.py    notes/refs-collected.txt 883
python tools/zob.py        883 --scan
python tools/discdiff.py   883 ../pc-zerocomico-doc/_work/iso ../pc-bloodandlace-doc/_work/iso ../pc-lucignolo-doc/_work/game ../pc-grandefratello-doc/_work/extract
```

`notes/refs-collected.txt` is produced by `tools/collectrefs.py`, which is a
collector rather than a measurement and is kept separate from `resolve.py` for
that reason:

```
python tools/collectrefs.py 883 notes/refs-collected.txt
```

Paths on Windows must be given as `D:/...` or relative; `os.walk` does not
understand `/d/...`, which works in this shell and nowhere else.
