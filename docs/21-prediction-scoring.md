# 21 — Prediction scoring

[00-predictions.md](00-predictions.md) was written before any measurement and
has not been edited since. This is the scoring. Wrong predictions stay wrong and
the reasons they were wrong are the point.

**HIT** = right as stated. **MIXED** = the shape right, the value or a clause
wrong. **MISS** = wrong.

## The total

```
  hits    44
  mixed   20
  misses  37
  ------------
  total  101      hit rate 43.6 %      hit-or-mixed 63.4 %
```

Against the collection:

| repo | hits | of | rate |
|---|---:|---:|---:|
| Blood & Lace | 45 | 70 | 64.3 % |
| Grande Fratello | 40 | 76 | 52.6 % |
| Lucignolo | 45 | 83 | 54.2 % |
| **883** | **44** | **101** | **43.6 %** |

**P98 predicted 48 hits out of roughly 100, on the reasoning that "the raw count
keeps drifting up while the rate stays near 55 %".** The raw count went *down*
by one and the rate fell eleven points. It is the worst score in the collection
and the reason is in the section table below.

## By section

| § | subject | hit | mixed | miss | rate |
|---|---|---:|---:|---:|---:|
| A | tree, dates, clocks | 4 | 3 | 6 | 31 % |
| B | the small files | 4 | 4 | 5 | 31 % |
| C | the binaries | 5 | 1 | 6 | 42 % |
| D | Director | 10 | 3 | 4 | 59 % |
| E | the slot machine | 5 | 0 | 2 | 71 % |
| F | `883d.exe` | 2 | 5 | 6 | 15 % |
| **G** | **RealVR, panoramas** | **5** | **0** | **0** | **100 %** |
| H | QuickTime | 1 | 2 | 5 | 13 % |
| I | third-party share | 2 | 1 | 1 | 50 % |
| J | the other four discs | 3 | 1 | 0 | 75 % |
| K | the session | 3 | 1 | 1 | 60 % |

Two sections carry the whole loss, and they failed for two completely different
reasons.

---

## The three lessons, before the list

### 1. Section H: the prior I named and refused still ate eight predictions

The predictions file has a heading called **"The prior I am carrying, and the
one I am refusing"**, in which I wrote that the trap was "it's a music CD, so
it's mostly video and audio", declared I was refusing it, and said the story
would be the slot machine and the installer.

Then I wrote eight predictions about the nineteen movies, and **every one of
them assumed the movies were footage**:

- SVQ1 in at least 15 of 19 — actual 8, because eleven are lossless RLE
  animation of the user interface;
- IMA 4:1 audio — actual QDesign Music in 15 of 16;
- 2,400 seconds of running time — actual 886;
- 15 fast-start against 4 — actual 18 against 1;
- at least two duplicated `mdat` sizes — actual zero.

**Refusing a prior in a paragraph does not remove it from the sentences you
write afterwards.** I refused it at the level of "which half is the story" and
kept it completely at the level of "what is a `.mov` on this disc". The
codec column was two commands away and I never asked what the files were *for*.

This is the same failure mode Lucignolo recorded — a prior imported without
being named — with the twist that here it *was* named, in writing, on the same
page, and it still ran the section.

### 2. Section F: predicting the contents of a compressed payload is not a
prediction

Six of section F's thirteen predictions were about things inside `883d.exe`'s
compressed stream: the Activeworlds version number, `Aworld.ini`'s `[Universe]`
section, port 5670, the world name, whether `AWORLD.EXE` is a 32-bit PE, and a
copyright string. **None of them could be scored by measurement**, because 98 %
of the file is compressed and this session did not write a VISE decompressor.

An unverifiable prediction is scored as a miss, which is right, but the real
error was earlier: I wrote predictions about a region I had already been told
was compressed. A prediction I have no plan to test is a wish.

What saved the section from zero is that the *disc* answered around the payload
— the manifest is in the clear, and it gave the engine, the renderer, the world
and the address without any decompression at all. The address came from a
directory name.

### 3. Section G: 5 for 5, and why

The five predictions about the RealVR panoramas were all of the form "this file
will have this property, and here is the command that reads it". Aspect ratio
exactly 2.000. Baseline JFIF. No EXIF. Non-contiguous numbering. Earlier mtimes.
Every one was a single measurement on a single file with no inference chain, and
every one landed.

**The predictions that worked were the ones that named a field.** The
predictions that failed were the ones that named a story.

---

## A. The tree, the twenty dates, the two clocks — 4 / 3 / 6

**P01 HIT.** 142 files, 15 directories, 222,271,591 bytes, exactly.

**P02 MISS.** "At least two PE files have `mtime − COFF` equal to a whole number
of hours within ±3 seconds." No PE file does. The whole-hour residues came from
**QuickTime `mvhd`**, not from PE, and the PE residues are either months (the
Macromedia and Apple binaries) or negative (the Microsoft ones). The
*conclusion* — that the mtimes are genuine — was reached, by a clock I had not
thought of. Marked `[analogy]`, and it is the analogy that failed.

**P03 MISS.** `RVRPLAY.X32`: predicted `COFF − mtime` = exactly 7:00:00 with
COFF = 1996-10-09 05:41:22 UTC. Actual COFF 1996-10-09 03:24:50, difference
4:43:28, which lands on no whole hour. [20](20-open-questions.md).

**P04 MISS.** "`883.exe`: `mtime − COFF` will be +2:00:00." Actual: 130 days,
because the COFF stamp is Macromedia's build of the Director 7.0.2 runtime and
not this product's authoring. The most instructive miss in the section — it is
the trap the briefing warned about and I walked into it in writing.

**P05 MIXED.** The season trap was real and the correction mattered: the residue
is +2:00 (CEST) and not the +1:00 (CET) that Lucignolo's November answer would
have suggested. But "on at least 6 of the twenty dates" was not a scoreable
formulation. `[analogy]`.

**P06 MIXED.** The minute `1999-10-04 21:13` does cover exactly 6 files. It is
not the *modal* mtime — that is `1998-03-11 16:54:26` with 7.

**P07 MISS.** Root `AUTORUN.INF` mtime predicted as 1999-10-04 21:13. Actual
1999-09-30 19:09:51 — the same second as `883.exe`, which turned out to be a
more interesting fact than the one I predicted.

**P08 HIT.** Exactly 3 zero-byte files, all in `dati/install/Macintosh/`, all
resource-fork-only.

**P09 HIT.** "At least one further Macintosh file is a data fork with no
recognisable magic in its first 16 bytes." `QuickTime™.compressed` begins
`6b 63 00 01` and `QuickTime™ READ ME` begins `ca 0d 0d 0d`. Both.

**P10 MISS.** Predicted the `.sea` would be under `Macintosh/` and would begin
with neither `MZ` nor `SIT!`. It is in `dati/install/`, and it begins `SIT!`.
Wrong twice.

**P11 MIXED.** "Distinct mtimes number exactly 20." There are **118** distinct
mtimes and **20** distinct calendar days. Right at the granularity the briefing
used, wrong at the one I wrote.

**P12 MISS.** Span predicted 1,092 days; actual 1,090.94. Off by one.

**P13 HIT.** Nothing later than 1999-10-04 21:13.

## B. The small files that talk — 4 / 4 / 5

**P14 MIXED.** CRLF: hit. "Accented characters written as apostrophes, not
codepoints": miss — `0xE8` and `0xE0`, real CP1252.

**P15 HIT.** `LEGGIMI.TXT` names no development studio.

**P16 HIT.** No plain-text file names the producer; `Moltimedia` is inside the
binaries.

**P17 HIT.** `INFO.CDP`: fewer than 128 non-zero bytes (34), all below offset 64
(max 57).

**P18 MISS.** No count field of 10 anywhere in the header.

**P19 MISS.** Predicted a 64-byte record stride with an 82-byte header. It is a
tag-length-value stream.

**P20 HIT.** An artist field reading exactly `883`, separate from the title
field, once per entry.

**P21 MISS.** Predicted no length prefixes, NUL padding, and at least two
truncated titles. Strings **are** length-prefixed and none is truncated.

**P22 MISS.** Predicted a JFIF `SOI` inside at least two of the three CDXA
files. They are MPEG-1 system streams.

**P23 MIXED.** "An exact multiple of 2,336." Exact multiple: yes. Of **2,352** —
raw sectors including sync and header, not Form 2 payload plus subheader.

**P24 MIXED.** Five `.ivr`, all with `SPHERE` and `Vista`: hit. The 73-vs-74
byte difference is a **trailing carriage return**, not the filename length.

**P25 MISS.** Predicted zero broken references among the five. All five quote
`.jpg` against files named `.JPG` — five case mismatches out of five.

**P26 MIXED.** `[autorun]` and `OPEN=`: hit. "No `icon=` line": miss, there is
one, and it spells the directory with different casing from the line above it.

## C. The binaries — 5 / 1 / 6

**P27 MISS.** 18 `.exe` predicted as 16 PE + 1 NE + 1 other. Actual **16 PE + 2
NE** — `cdsetup.exe` is 16-bit too.

**P28 MIXED.** "At least 11 Microsoft binaries" — 13. "COFF within 60 days, all
1999" — they span 1997-07-15 to 1999-03-12. "All earlier than `883.exe`" — yes.

**P29 HIT.** Director 7 projector; version resource names Macromedia, not the
local studio. `[analogy]`, and the analogy held.

**P30 MISS.** First `XFIR` in `883.exe` predicted between 162,816 and 200,000.
Actual **2,585,248** — I had the projector's architecture backwards, assuming
the runtime followed the movie rather than preceding it.

**P31 HIT.** `VR.EXE` is Director **6.5**, an older major version, reused rather
than rebuilt, and its version string says 6.5 while `883.exe`'s says 7.0.2.

**P32 MISS.** Predicted `VR.EXE`'s thirteen `XFIR` occurrences meant more Xtras
and a *smaller* cast than `883.exe`. Its movie is **eighteen times larger** and
its cast is **more than three times bigger**. Exactly backwards.

**P33 HIT.** An `.x32` naming a third company: **Penworks Corporation**.

**P34 MISS.** Predicted `RVRPLAY.X32`'s version resource would name Live Picture
or RealSpace. It has **no version resource at all**.

**P35 MISS.** Predicted `883.exe` contains the strings `FileIO` and `CDPro`. It
does not. Those strings live in `SLOT.DXR`, `menuDir7.dxr` and the Xtras
themselves — the projector stub never names an Xtra.

**P36 HIT.** Nothing packed or obfuscated; `zob.py` returns empty and the empty
result gets its line. `[analogy]`.

**P37 MISS.** "No file carries an Authenticode signature." **Three do** —
`DCOM95.EXE`, `IE5COMP.EXE` and `VRML2C.EXE`, all Microsoft self-extractors.
This one had been written into [08](08-twenty-one-binaries.md) as fact before it
was checked, and the chapter has been corrected.

**P38 HIT.** Subsystem 2 (GUI), image base `0x00400000`, stack reserve
1,048,576 bytes — exactly 1 MB. All three.

## D. Opening Director — 10 / 3 / 4

**P39 HIT.** All five containers are `XFIR` / `39VM` addressed through
`imap` → `mmap`.

**P40 HIT.** `mmap` entry stride is 20 bytes.

**P41 HIT.** "I will get the chunk alignment wrong twice, and both wrong
versions will be documented." Wrong **four** times, all four documented in
[09](09-opening-director.md) and in `director.py`'s source. `[analogy]`.

**P42 MIXED.** Present as predicted: `imap` `mmap` `KEY*` `CAS*` `CASt` `Lscr`
`BITD` `snd ` `Lnam` `Sord` `Fmap` `FXmp`. **Absent from `menuDir7.dxr`:
`STXT`** (it has none; `SLOT.DXR` and `VRMAC.DXR` do) and **`VWCF`** (the movie
config chunk is not in any container on this disc). And the script-context chunk
is `Lctx`, lower-case x, not `LctX`.

**P43 HIT.** `Lnam` is the single most informative chunk in a protected movie,
and it is what made chapters 10, 11 and 14 possible.

**P44 MISS.** 1,400 cast members predicted for `menuDir7.dxr`. **337.** Wrong by
a factor of four, and wrong about the order of magnitude I said I expected to be
roughly right about.

**P45 HIT.** `SLOT.DXR` has fewer cast members (290 < 337) and a higher
proportion of sounds (2.76 % against 0.89 %).

**P46 MISS.** 14 `Lscr` predicted in `SLOT.DXR`. **88.**

**P47 HIT.** More than 60 `Lscr` in `menuDir7.dxr`: 106.

**P48 HIT.** No `Sscr` in any container; script source is stripped.

**P49 HIT.** Far more than 20 Italian identifiers.

**P50 HIT.** `slot` appears as a literal in two `menuDir7.dxr` scripts.

**P51 MISS.** "`VWCF` gives a stage size, and it is 640×480." There is no `VWCF`
chunk on this disc. A prediction destroyed by the absence of the thing it was
about.

**P52 HIT.** `BITD` above 55 % of `menuDir7.dxr`: **97.45 %.**

**P53 MISS.** `snd` above 40 % of `SLOT.DXR`: **6.94 %.** A slot machine is a
picture of a slot machine, not a noise.

**P54 MIXED.** `VRMAC.DXR` does reference RealVR — as `RealVRXtra Authoring` in
`XTRl` and `RealVRXtra` in a literal — but not by the filename `RVRPLAY`.

**P55 MIXED.** `883.exe`'s overlay under 2.5 MB: 2,475,888, hit by 24,112 bytes.
"The projectors contain a stub only": true of `883.exe` (53,456-byte movie),
false of `VR.EXE`, whose overlay is the entire 939,084-byte application.

## E. The slot machine — 5 / 0 / 2

**P56 HIT.** The unlock persists between runs.

**P57 HIT.** To a file, not the registry. Zero `HKEY_` anywhere.

**P58 MISS.** Predicted a bare relative filename landing on the read-only CD,
and called it "my single most-likely-to-be-wrong and most-interesting
prediction". It was the first of those.

**P59 HIT.** The alternative I named and gave the lower probability to: it
writes to the OS directory, via FileIO's `getOSDirectory`. Naming the
alternative in advance is the only reason this is scoreable rather than
retrofitted.

**P60 HIT.** `CDPRO.X32` drives red-book audio, with `track1`…`track10` as
literals in two scripts.

**P61 HIT.** No song audio in the movies: twelve sound cast members across all
five containers, 542,174 bytes in total.

**P62 MISS.** Ten unlockable items predicted. **Eighteen** — `X` + 2 + 6 + 10.

## F. `883d.exe` — 2 / 5 / 6

**P63 MISS.** Wise Installation System predicted from the `%TargetDir%` token.
It is **MindVision Installer VISE** — module `VISESTUB`, `ViseMain`,
`%s~vis000%s`.

**P64 MIXED.** The vendor is named — but in the **resident** name table
(`VISESTUB`), not in the description, which reads `STUB.exe`.

**P65 MIXED.** The payload is compressed. No per-file signature was identified,
because no decompressor was written.

**P66 MIXED.** `AWORLD.EXE` is in the manifest. Whether it is a 32-bit PE is
**unverified** — it is inside the compressed stream.

**P67 HIT.** `ActiveWorlds 883` and `Active World 883`, quoted from
`menuDir7.dxr`'s help text, and `AWORLD.EXE` / `Aworld.ini` from the manifest.

**P68 MISS (unresolved).** No version number is readable.

**P69 MISS (unresolved).** `Aworld.ini`'s contents are compressed. Port 5670 was
never testable.

**P70 MIXED.** A hostname was found and named, it is a `.it` host, and it is the
strongest single fact this session produced — but it is the **object path**
server recovered from a cache directory name, not the universe host from
`Aworld.ini` that P69 referred to.

**P71 MISS.** World name predicted `883` or `883D`. It is **`city`**.

**P72 MIXED.** Cosmetic customisation — renamed shortcut, `SPLASH\SPLASH.BMP`,
`c:\883D` — all confirmed. But "no custom avatar model files ship": **fourteen
Italian animation sequences, four custom objects and an avatar do ship**, in a
pre-populated cache. The substantive clause is wrong and it is wrong in the
direction that made [13](13-the-world-that-is-gone.md) possible.

**P73 HIT.** `Tribumatta`: zero occurrences in 1,569,177 printable runs.
`[census]`.

**P74 MISS.** No copyright string naming Activeworlds Inc. or anyone else.

**P75 MISS.** No URL inside `883d.exe`. The URLs are in `menuDir7.dxr`.

## G. The other 3D — 5 / 0 / 0

**P76 HIT.** All five panoramas exactly 2000 × 1000, aspect exactly 2.0000.

**P77 HIT.** All five baseline JFIF; none carries EXIF.

**P78 HIT.** `Vista` with `type "SPHERE"` is in no VRML97 node set. `[census]`,
and scoped to what could be checked.

**P79 HIT.** The panorama mtimes sit earlier than the mastering cluster, and the
inconsistent casing does betray two batches — corroborated by a second,
independent split in the `.ivr` trailing bytes.

**P80 HIT.** Numbering is 01, 05, 06, 07, 08 — a gap.

## H. Nineteen QuickTime movies — 1 / 2 / 5

**P81 HIT.** Exactly 19, totalling 118,454,148 bytes.

**P82 MISS.** 15 / 4 predicted; **18 / 1** actual.

**P83 MIXED.** "The split records two production passes, not content." True —
`HIntro.Mov` is anomalous twice over (not fast-start, and the only `twos` audio).
But it is one file and not a batch, and the divide does not follow the naming.

**P84 MISS.** SVQ1 in at least 15 of 19. **Eight.** Eleven are Apple Animation
`rle`, because eleven are user interface and not footage.

**P85 MISS.** IMA 4:1 majority predicted. **QDesign Music in 15 of 16**, and no
`ima4` at all.

**P86 MISS.** 2,400 seconds predicted. **886.45.** Wrong by 2.7×.

**P87 MISS.** At least two identical `mdat` sizes. **Zero** — nothing on this
disc is shipped twice.

**P88 MIXED.** "Creation times consistent with mtime to within one day for at
least 12 of 19": **13 agree to within about two hours.** But the same
predictions says they fall in 1999 and most fall in 1998 — which turned out to
be the entire subject of [04](04-the-year-that-is-one-too-early.md).

## I. Other people's software — 2 / 1 / 1

**P89 HIT.** `dati/install` = **32.621 %**, exactly as given.

**P90 MISS.** 35.4 % predicted for the tier-1-plus-tier-2-plus-`883d.exe`
figure. **35.074 %.** The closest a numeric prediction came all session, and
still a miss, which is the correct outcome for writing a number instead of a
range.

**P91 MIXED.** `SWDIR.CAB` + `SWFLASH.CAB` under 4 MB: 1,590,936, hit. Internet
Explorer above 85 % of `dati/install`: **76.48 %**, miss — I had not counted the
Macintosh QuickTime as a separate item.

**P92 HIT.** The curve survives re-derivation and needs the denominator printed
next to it — and the caveat turned out to **invert the trend**, which is a
stronger result than the prediction claimed. `[analogy]`.

## J. Against the other four — 3 / 1 / 0

**P93 HIT.** `discdiff.py` returns zero real matches. The one it reports is a
zero-byte collision. `[analogy]`.

**P94 HIT.** `SWDIR.CAB` and `SWFLASH.CAB` return zero.

**P95 MIXED.** Three broken references predicted. `resolve.py` finds six
`ABSENT` out of 37, of which four are explainable (a source `.dir`, a
runtime-created preferences file, a post-install executable, a path fragment)
and **two are genuinely broken** — `video1.mov` and `video2.mov`.

**P96 HIT.** "Tracce karaoke" resolves to the session-1 audio through
`CDPRO.X32` and not to a missing file — and `karaoke` turns up as a literal in
`SLOT.DXR`'s name table, which is better evidence than the prediction asked for.

## K. The session — 3 / 1 / 1

**P97 MISS.** 15 chapters predicted; **19**.

**P98 MISS.** 48 hits predicted; **44**, and the rate fell rather than holding.
`[analogy]`, and the analogy was about myself, which is the least defensible
kind.

**P99 HIT.** "The single best finding of the session is the universe hostname
and world name — and if that string is not in the payload, the best finding is
whatever `Lnam` gives up instead." Both halves happened: the string was not
readable, `Lnam` gave up the whole vocabulary of chapters 10 and 11, and a
hostname turned up anyway from the cache directory names.

**P100 HIT.** "At least 4 predictions destroyed by a single bit each, at least
one in section D." P51 was destroyed by the absence of a four-byte chunk tag;
P34 by an absent version resource; P37 by three set bits in a data directory;
P35 by two strings not being where I said. Section D supplied P51.

**P101 HIT.** The five sectors remain unexplained, and this session was not
equipped to touch them. `[analogy]`.

---

## The `[analogy]` tally

The standing lesson from Lucignolo was that method analogies work (7 hit, 2
mixed, 0 miss there) and content analogies fail, and to mark both kinds.

Nine clauses were marked. **6 hit, 1 mixed, 2 miss.**

| | hit | mixed | miss |
|---|---:|---:|---:|
| method analogies (8) | 5 | 1 | 2 |
| content analogies (1) | 1 | 0 | 0 |

The method analogies did **worse** than on Lucignolo, and the one content
analogy landed — the reverse of the expected pattern, on a sample far too small
to mean anything.

The two failures are worth naming because they are the same failure:

- **P02** assumed the two-clock method would work on the *same file type* it
  worked on last time. It worked, on a different file type. Importing a method
  is safe; importing the file it was applied to is not.
- **P98** assumed my own hit rate was a stable property. It is a property of how
  hard the disc is, and this disc has a 3.8 MB compressed region in it.

## What the misses were made of

Sorting all 37 misses by cause:

| cause | count |
|---|---:|
| assumed the movies were footage (section H) | 5 |
| predicted the contents of a compressed payload | 6 |
| invented a plausible binary layout instead of naming a field | 7 |
| wrong specific number, right shape | 6 |
| assumed a structure the file does not have (`VWCF`, fixed records, `SIT!`) | 5 |
| got a projector's architecture backwards (P30, P32) | 2 |
| stated as fact before checking (P37) | 1 |
| self-referential (P97, P98) | 2 |
| unscoreable as written (P05 counted mixed, P11 counted mixed) | — |
| other | 3 |

**Seven misses came from inventing a layout rather than naming a field**, and
they are the ones that should not have been written at all: P19's 64-byte
stride, P23's 2,336, P24's filename-length arithmetic, P30's overlay offset,
P44's 1,400 cast members, P46's 14 scripts, P62's ten unlockables. Every one of
those was a guess dressed as a number, and the standing instruction to write a
number rather than a range does not mean writing a number rather than a field
name.

The instruction survives — writing 2,400 seconds instead of "half an hour to an
hour" made P86 a clean, scoreable, informative miss, and knowing it was wrong by
2.7× is worth more than a range that would have been technically satisfied. But
there is a difference between *a number you can be wrong about usefully* and *a
number you fabricated to have something to be wrong about*, and seven of these
were the second kind.
