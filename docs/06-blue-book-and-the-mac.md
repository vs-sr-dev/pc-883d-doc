# 06 — Blue Book, and the Macintosh that wrote it

Two files, 2,770 bytes, in a directory called `CDPLUS/`. They are the CD Extra
standard's own metadata, they contain the album's track listing in plain text,
and one of them proves which platform the disc was mastered on.

```
CDPLUS/INFO.CDP      2,048 bytes   1999-10-04 21:13:53
CDPLUS/SUB_INFO.en     722 bytes   1999-10-04 21:13:54
```

These, plus the four files in `PICTURES/`, are the last six things written to
this disc — six files in two seconds, 44 minutes after `LEGGIMI.TXT`. That is
the Blue Book layer being laid over a finished data track, and it is the
mastering step.

## `INFO.CDP`: twelve bytes of content and 1,984 bytes of nothing

```
$ xxd -l 64 883/CDPLUS/INFO.CDP
00000000: 4344 5f50 4c55 5320 3031 3030 2020 2020  CD_PLUS 0100
00000010: 2020 2020 2020 2020 2020 2020 0000 0000
00000020: 0100 0000 0000 0000 0000 0000 0000 0000
00000030: 656e 0000 004c 0000 02d2 0000 0000 0000  en...L..........
```

```
$ python -c "d=open('883/CDPLUS/INFO.CDP','rb').read(); nz=[i for i,b in enumerate(d) if b]; print(len(d), len(nz), max(nz))"
2048 34 57
```

**Thirty-four non-zero bytes out of 2,048, and every one of them below offset
58.** The file is one 2,048-byte sector with a header in it and the rest
zero-filled — which is what you write when the format's unit is a sector and
your content is a header.

What is in the thirty-four:

- `CD_PLUS 0100` — the signature and a version, followed by twelve spaces
  (`0x20`), i.e. a fixed-width 24-byte field padded with blanks;
- at offset 0x20, `01 00 00 00` — a count of one. There is one language entry
  and one `SUB_INFO` file, so this reads as the entry count;
- at offset 0x30, `en` then two zero bytes — the language tag, matching the
  filename extension of `SUB_INFO.en`;
- at 0x34, `00 4c 00 00`, and at 0x38, `02 d2 00 00`.

**`0x02D2` is 722, which is exactly the size of `SUB_INFO.en`.** Read
big-endian, in a little-endian-looking file. That is the directory entry: a
language, something, and the length of the file it points at. The `0x004C` = 76
at 0x34 is unexplained by this repository — it is not the file's size, not its
offset in this file, not the track count. [20](20-open-questions.md).

I predicted the header would contain a field holding **10**, the track count.
It does not. There is no track count in `INFO.CDP`; the track count is implicit
in `SUB_INFO.en`.

## `SUB_INFO.en`: the album, in a TLV stream

```
$ xxd 883/CDPLUS/SUB_INFO.en
```
Saved in full in [notes/](../notes/) as part of the session log.

The header is `SUB_INFO0100` — the same twelve-byte signature-plus-version
shape as `INFO.CDP` — then `25 52` at offset 0x0C, then zeros to 0x2D.

From 0x2D the file is **not** fixed-size records. I predicted a 64-byte stride
with an 82-byte header (82 + 10×64 = 722, which is arithmetically tidy and
completely wrong). It is a **tag-length-value stream**, and the tags repeat per
entry:

| tag | meaning | example |
|---:|---|---|
| `0x01 0x02` | entry marker + a two-ASCII-digit index | `"00"`, `"01"` … `"10"` |
| `0x02` len | title | `Grazie Mille` |
| `0x06` len | title again, second field | `Grazie Mille` |
| `0x08` 0x03 | performer, three bytes | `883` |
| `0x41` / `0x42` / `0x43` | three trailing fields, mostly zero | |

Entry `"00"` is the album; entries `"01"` through `"10"` are the tracks. Strings
are **length-prefixed**, not NUL-padded — the byte before each string is its
length, and every one of the ten checks out. Nothing is truncated; I predicted
at least two titles would be abbreviated by a short field and none are.

The album entry:

```
01 02 "00"  02 1b "Viaggio al centro del Mondo"  06 1b "Viaggio al centro del Mondo"  08 03 "883"
```

**The album title field does not say "Grazie Mille". It says "Viaggio al centro
del Mondo"**, which is the title of track 6. `LEGGIMI.TXT` says the same thing
in the same week — "Viaggio Al Centro Del Mondo - CDROM" — so the disc states it
twice, in two files, in two encodings, written by two different machines 44
minutes apart. **The CD-ROM has its own name and it is not the album's name.**

The ten tracks, verbatim from the file:

```
01  Grazie Mille
02  La Regina del Celebrità
03  Le Luci di Natale
04  Almeno una volta
05  Nient'altro che noi
06  Viaggio al Centro del Mondo
07  Tenendomi
08  Dopo il solito Bip
09  La Rana e lo Scorpione
10  Tutto ciò che ho
```

Track 6's title is capitalised differently in the track entry (`al Centro del
Mondo`) from the album entry (`al centro del Mondo`). Two fields, one string,
typed twice.

`883` appears eleven times, once per entry including the album.

## The encoding, which is the finding

`SUB_INFO.en` contains three bytes above 0x7F. Two of them are inside strings:

```
$ python tools/... (see notes)
0x88 x2    cp1252: MODIFIER LETTER CIRCUMFLEX ACCENT   mac_roman: à
0x98 x2    cp1252: SMALL TILDE                          mac_roman: ò
```

`Celebrit` + `0x88` and `ci` + `0x98`. Under CP1252 those are a spacing
circumflex and a small tilde, which spell nothing in Italian. Under **Mac
Roman** they are `à` and `ò`, and the titles read `La Regina del Celebrità` and
`Tutto ciò che ho`, which is what they are.

**`SUB_INFO.en` is Mac Roman.**

`LEGGIMI.TXT`, written 44 minutes earlier, uses `0xE0` for `à` and `0xE8` for
`è` — **CP1252**. Under Mac Roman those would be a double dagger and a capital
Ë.

Two authored text files. Two encodings. Two platforms. Forty-four minutes
apart, in the last hour of the disc's life.

The third high byte in `SUB_INFO.en`, `0xE3` at offset 126, is inside a binary
field between two entries and is not a character.

## Three more Macintosh fingerprints, and one that points the other way

The Mac Roman finding does not stand alone.

**`PICTURES/JACKET01.00J`** — the cover artwork, 800×600 baseline JPEG — carries
exactly one comment segment:

```
$ python tools/jpeg.py 883/PICTURES/JACKET01.00J
COM comment     : b'AppleMark\n'
marker sequence : SOI APP0 COM DQT DHT SOF0 SOS EOI
```

`AppleMark` is written by Apple's imaging stack and by nothing else.

**The five Monaco panoramas** in `dati/Vrmedia/`:

```
COM comment     : b'File written by Adobe Photoshop\xa8 4.0\x00'
```

`0xA8` is `®` in Mac Roman and `¨` in CP1252. Photoshop wrote its own copyright
symbol, and it wrote it as a Mac.

**`883.exe`'s Lingo** carries `Macintosh,PowerPC` and `Macintosh,68K` as machine
strings, and `shared:` and `shared\` as two adjacent literals — the Mac and
Windows path separators, side by side, in one movie.

**`883d.exe`'s installer is MindVision Installer VISE**
([12](12-883d-from-the-file.md)), whose module name is `VISESTUB` — a product
that started life on the Macintosh.

And pointing the other way, decisively, for the Director half:

**`VWFI`, the Director movie-info chunk, records the authoring machine's own
path**, and all three movies say the same thing:

```
E:\883\CD\dati\
```

A drive letter. The Director authoring was done on Windows, in a folder called
`E:\883\CD\`, and the movies were saved from `dati\` inside it — the same
relative layout the disc ships.

So the production was split and the split is measurable: **the Director work
was Windows, the imaging and the CD Extra mastering were Macintosh.** That is
two rooms, not one, and chapter 04's two workstations seven minutes apart are a
third measurement of the same fact.
