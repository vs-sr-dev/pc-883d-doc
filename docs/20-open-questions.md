# 20 — Open questions

Each one names the measurement that was attempted, what it returned, and what
would settle it.

---

### 1. Was there really no September 1998?

[04](04-the-year-that-is-one-too-early.md) proves that at least one machine in
the build chain wrote 1998 into directory entries during September 1999, and
argues from cluster contiguity that waves 9, 11 and 12 are therefore entirely
1999 — which would mean the whole authored production is seventeen days long
and there was no earlier CD-ROM.

**Attempted:** `twoclocks.py` over 89 files with two clocks each. Seven show an
exact one-year skew; thirteen show both clocks agreeing.

**Why it does not close:** a file encoded and written by *one* machine takes
both its timestamps from that machine's one system clock, so if the clock's year
is wrong both are wrong by the same year and the residue is a flawless
+2:00:04. The thirteen agreeing files prove mutual consistency, not correctness.

**Would settle it:** the ISO 9660 volume descriptor's creation date and the
per-file recording dates in the directory records — a third clock, written by
the mastering software rather than by any workstation. One command, if the disc
is dumped.

---

### 2. `I04canz.mov` — 1998 or 1999?

Both its clocks read 1998-09-20 with a clean +2:00:17 residue, while the four
other interviews from the same afternoon have `mvhd` stamps in **1999**-09-20.
It is either the one interview genuinely made a year earlier, or it went through
the wrong-year machine twice.

**Attempted:** the same subtraction. It is the exact case question 1 describes.

**Would settle it:** the disc, as above.

---

### 3. Are `SLOT.DXR` and `VRMAC.DXR` from 1999?

Their mtimes say 1998-09-27, eight seconds apart. Their container version says
Director 7 (`fileVersion` 1406), calibrated against the two projectors whose PE
resources say 6.5 and 7.0.2. `SLOT.DXR` carries the literal `menuDir7`, and
`menuDir7.dxr`'s mtime is unskewed 1999.

**Attempted:** `director.py --map` on all five containers; `pecensus.py` for the
projector version resources.

**Why it does not close:** neither `.dxr` carries an internal timestamp of any
kind. Director does not write one.

**Would settle it:** the disc. Failing that, a Director 6.5 `.dxr` from a known
1998 product would confirm the 1223/1406 boundary from the outside, which is an
archive job and not this repository's.

---

### 4. What is `0x004C` in `INFO.CDP`?

Thirty-four non-zero bytes in a 2,048-byte file. `0x02D2` at offset 0x38 is 722,
exactly the length of `SUB_INFO.en`. The value `0x004C` = 76 at offset 0x34 is
not the file's size, not an offset within either file, and not the track count.

**Attempted:** exhaustive inspection of all 34 bytes; comparison against every
length and count on the disc.

**Would settle it:** the Blue Book specification, which this repository does not
have and which is not on the disc.

---

### 5. Where is Tokyo?

`menuDir7.dxr` has a frame label `Tokyo`, three scripts naming a `tokyo` camera,
and `Lscr 2976` navigating between `Tokyo`, `Monaco`, `Menu` and `fine`.
`dati/Vrmedia/` contains five Monaco panoramas and nothing else. No file
anywhere in the tree is named for Tokyo.

**Attempted:** `hunt.py` over the whole tree; the `.ivr` census; the `BITD`
census.

**Why it does not close:** `menuDir7.dxr` holds 230 bitmaps totalling 14.9 MB,
and this repository reads chunk headers rather than decoding images. A Tokyo
scene built from internal bitmaps would be invisible to it, and so would a
section that was cut with its navigation left in.

**Would settle it:** decoding the 230 `BITD` chunks, which is a Director bitmap
decompressor this session did not write.

---

### 6. What are the two extra digits in `X11-111111-1111111111`?

The state string is `X` + 2 + 6 + 10 digits. Ten is the songs, beyond doubt. Six
matches the six interview movies and `Int1`–`Int6` and `Mx1`–`Mx6`. **The group
of two is not identified.**

The candidates are the two large videos (`video1`/`video2` in the Lingo), or
something implied by `bloccaPalliniAzzurri` — "lock the blue balls" — as a class
distinct from `bloccaPalliniIntervista`. Against both: `SLOT.DXR` also carries
`8831` `8832` `8833` `8834` (four of something) and `Mx1`–`Mx5` in one script
next to `Mx1`–`Mx6` in another. The arithmetic does not close.

**Attempted:** the full literal pool of all 88 `Lscr` chunks and both name
tables.

**Would settle it:** the bytecode, or running the disc.

---

### 7. Is the slot machine winnable, and on what odds?

`percentualeLeva`, `culoRand`, `limMin`, `limMax`, `sicurezza`,
`DefinisciVincite`, `ControllaVincite`. The names suggest a bounded random with a
safety path; the values are in the bytecode.

**Attempted:** name table and literal pool only.

**Not attempted:** Lingo decompilation. This repository reports names, literals
and counts — a census anyone can reproduce — rather than a reading of somebody's
compiler output.

---

### 8. Which projector actually runs, `VR.EXE` or `VRMAC.DXR`?

They are the same movie: 77 cast members each, identical type distribution but
for one `richText` that became an `xtra` in the Director 7 conversion; identical
`CAS*` with 127 slots and 77 filled, ids 4..607. `menuDir7.dxr`'s `Lscr 2996`
names **both** `vr.exe` and `Vrmac`.

**Attempted:** `director.py --cast` on both; `hunt.py` for the literals.

**Why it does not close:** a literal pool shows both names are reachable from
the code; it does not show which branch is taken.

---

### 9. `RVRPLAY.X32`'s impossible clock

```
COFF  1996-10-09 03:24:50 UTC
mtime 1996-10-08 22:41:22 local
```

The mtime precedes the link by 4 h 43 m 28 s, which no single time zone
explains. UTC−5 puts the write 16 m 32 s after the link and works; UTC−4, which
is the correct offset for US Eastern on 8 October 1996, puts it 43 minutes
*before* and does not.

**Attempted:** `pecensus.py`; every whole- and half-hour offset.

**Reading:** a build machine running on standard time through the daylight-saving
period, which was common and is not provable from one file.

---

### 10. Did the two foreign cache entries come from a developer or from Activeworlds?

```
cache\art\misc\194.121.52.190-video-grabs-cnn.awb
cache\art\misc\www.ccc.nottingham.ac.uk-pub-sat-images-d2m.awb
```

CNN video grabs and University of Nottingham satellite images, in an art cache
shipped on an Italian pop album. Either somebody's working copy went into the
installer, or these are Activeworlds' own sample content.

**Attempted:** the uncompressed VISE manifest region, in full.

**Why it does not close:** the `.awb` files themselves are inside the compressed
payload and carry no date this repository can read.

**Would settle it:** a stock Activeworlds 2.x/3.x distribution of the period to
compare against — an archive job.

---

### 11. What version of Activeworlds, and what universe server?

The manifest names `AWORLD.EXE`, `Aworld.ini`, five RenderWare 2.1 DLLs and
eleven `.awm` language files. **`Aworld.ini` would name the universe host and
port**, which is the one thing missing from [13](13-the-world-that-is-gone.md) —
the object path is known, the *identity and chat* server is not.

**Attempted:** `strdump.py` across the whole 3.8 MB; `hunt.py` for `universe`,
`awlogin`, port numbers.

**Why it does not close:** 98.28 % of `883d.exe` is payload and the payload past
offset 0x36549 is compressed. VISE's compression was not implemented here.

**Would settle it:** a VISE decompressor. That is a real piece of work and it is
the single highest-value thing a follow-up session could build.

---

### 12. Is the zero-byte `AUTORUN.INF` a fact of the disc?

Zero bytes, mtime 1999-09-30 19:09:51 — the same second as `883.exe`.

**Attempted:** the mtime comparison, which is evidence that the file was created
by the build rather than truncated by the copy, and is not proof.

**Would settle it:** the disc.

---

### 13. The five unexplained sectors

Blood & Lace called them a Nero signature. Grande Fratello explained 150 of 155
through channel P. Lucignolo showed a fifth writer produces a fully determined
64 KiB rounding and no tail.

**This session was not equipped to touch them.** There is no image, therefore no
sector map, therefore nothing to count. That is a different sentence from "I do
not know", and it is the fifth different answer in five repositories.

If the disc is dumped it becomes the collection's first **CD Extra** — a
multi-session Blue Book layout, structurally unlike the four single-session
discs — and the question is materially new rather than a fifth attempt at the
same one.
