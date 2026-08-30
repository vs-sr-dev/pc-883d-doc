# 18 — Against the other four

```
$ python tools/discdiff.py 883 \
    ../pc-zerocomico-doc/_work/iso ../pc-bloodandlace-doc/_work/iso \
    ../pc-lucignolo-doc/_work/game ../pc-grandefratello-doc/_work/extract
```
Saved: [notes/discdiff.txt](../notes/discdiff.txt).

This is the fifth Italian disc measured with these tools, and it is the one
furthest from the other four. It is not a game, it was not made by a games
studio, and it is four years older than the oldest of the others.

## Content overlap: one file, and the one is an artefact

```
D:/Homebrew7/pc-883d-doc/883                     142 files,   139 distinct,   222271591 bytes
pc-zerocomico-doc/_work/iso                     2862 files,  2371 distinct,   502623549 bytes
pc-bloodandlace-doc/_work/iso                   6918 files,  5528 distinct,   510213970 bytes
pc-lucignolo-doc/_work/game                     2440 files,  2419 distinct,  1411108085 bytes
pc-grandefratello-doc/_work/extract               20 files,    20 distinct,   255955451 bytes

-- 883  vs  zerocomico
   files hashing the same on both   1
      AUTORUN.INF                              == r21_MapCam.bsp
-- 883  vs  bloodandlace
   files hashing the same on both   1
      AUTORUN.INF                              == room1_3acam.bsp
-- 883  vs  lucignolo
   files hashing the same on both   0
-- 883  vs  grandefratello
   files hashing the same on both   0
```

The tool reports one match against two discs and **the match is degenerate**:
`AUTORUN.INF` is zero bytes ([05](05-four-files-that-explain.md)), and so are
`r21_MapCam.bsp` and `room1_3acam.bsp`. All empty files share a SHA-1. The
honest count is **zero shared files across 12,362 files on five discs**, and
the zero is worth printing only next to that number.

That is now five discs and ten pairs, and the answer has been zero on every
pair that crosses a publisher. The tool exists to keep saying zero credibly.

**The collision was checked against the other repositories rather than
assumed.** Both of them already document their own zero-byte files, precisely:

- pc-zerocomico-doc records **two** zero-byte `.bsp` files by name — chapter 09
  ("Two of the 82 are zero bytes: `r21_MapCam.bsp` and `r24_MapCam00.bsp`") and
  again in its leftovers;
- pc-bloodandlace-doc records **56 of 227**, and states the share: "24.7 % of
  its floor plans are zero bytes".

Re-counting both trees from here gives 2 of 2,862 and 56 of 6,918, which is
exactly what those repositories say. **Nothing measured in this session
contradicts any of the four earlier ones**, and this was the one place it might
have. No correcting commits were needed.

## The interesting near-miss, and why it missed

`SWDIR.CAB` and `SWFLASH.CAB` — the Shockwave runtimes — were the one plausible
route to a non-zero result, because 1998-vintage Macromedia redistributables
travelled identically on a great many discs. They return zero here, and
[17](17-other-peoples-software.md) explains why the reasoning that flagged them
was wrong anyway: they are Internet Explorer components, not this product's
runtime.

Grande Fratello (2003) and Lucignolo (2007) shipped DirectX, not Shockwave.
Zero Comico and Blood & Lace are both from the same publisher and share 37 files
with each other — the only non-zero cell in the whole matrix, and it was
established two repositories ago.

## Where the comparison says nothing

Most of it. Setting the five side by side:

| | Zero Comico | Blood & Lace | Grande Fratello | Lucignolo | **883** |
|---|---|---|---|---|---|
| year | 2000s | 2000s | 2003 | 2007 | **1999** |
| studio, per its own files | (not re-checked here) | (not re-checked here) | (not re-checked here) | (not re-checked here) | **Moltimedia** |
| what it is | game | game | game | game | **CD Extra data track** |
| engine | in-house 3D | in-house 3D | in-house | in-house | **Macromedia Director 7** |
| arrived as | ISO | ISO | CloneCD + subchannel | ISO | **a copied folder** |
| files compared here | 2,862 | 6,918 | 20 (extracted) | 2,440 (installed) | **142** |
| third-party share | — | — | 15.57 % | 3.15 % | **32.62 %** |

There is no shared engine, no shared middleware, no shared publisher, no shared
decade in any meaningful sense, and no shared genre. Comparisons of level
format, asset packing, script language, texture budget or install footprint have
nothing to work with in the last column. **This is a chapter that mostly reports
that the comparison does not apply**, which is a sentence that appears in each
of the previous four repositories and has not been wasted yet.

## The three places it does say something

**One: the sole measurement that crosses all of them is the third-party share**,
and [17](17-other-peoples-software.md) shows it does not survive contact with
the denominator. 32.62 % here is over a data track and 15.57 % and 3.15 % are
over whole discs. Corrected for the missing audio session the figure lands near
11 % and the trend inverts. The absolute number is the durable one: 72.5 MB of
other people's installers in 1999, against DirectX 8.1 in 2003 and DirectX 9.0c
in 2007.

**Two: the method transfers and the content does not.** The chapter-07 method of
pc-lucignolo-doc — subtract an internal clock from a filesystem clock and read
the residue as a UTC offset — is the single most productive thing carried into
this session. It produced [04](04-the-year-that-is-one-too-early.md), which is
the best chapter here. But it needed a new trap defusing on arrival: on
Lucignolo the residue came out at 59:59 and closed because Italy in November is
UTC+1, and here the answer is UTC+2 because Italy in September is not November.
Applying the method without checking the season would have produced a
one-hour discrepancy that looks like an error and is not.

And the method had to survive one further thing that Lucignolo did not have:
a residue can be *perfect* and both clocks can still be wrong, if one machine
wrote both. That took a page to work through and it is the reason chapter 04 has
two conclusions instead of one.

**Three: the tools chapter.** Six inherited tools do not apply here at all and
one applies for a reason nobody expected. That is [22](22-tools.md), and a tool
that does not apply is not a tool that returned nothing.

## The one prior that had to be dismantled

The briefing warned that the trap on Lucignolo was not a sentence but a *prior*
— that a gigabyte of television tie-in must mean video, when it meant texture —
and that the prior waiting here was "it is a music CD, so it will be mostly
video and audio", with `.mov` at 53.29 % standing ready to confirm it.

It confirms nothing. Of that 53.293 %:

- 21.589 % of the whole disc is **lossless RLE animation of the user interface**;
- 25.036 % is **two files nothing on the disc names**;
- 6.667 % is six interviews running four minutes and fifty-two seconds.

Fourteen minutes and forty-six seconds of video, total, on 118 MB. The disc is
not long on video; it is *heavy* on it, for the specific reason that eleven of
its nineteen movies are menus recorded losslessly.

And the answer to "which half is the story" — the 53 % or the 32 % — is
**neither**. It is [12](12-883d-from-the-file.md) and
[13](13-the-world-that-is-gone.md): a 3.8 MB installer, 1.715 % of the disc,
that contains an address.

I wrote in the predictions that "the story of this disc is the 6 MB slot machine
and the 3.8 MB installer, which together are 4.4 % of the bytes and 100 % of
what anybody actually made". Half of that was right. The slot machine turned out
to be a well-built and completely ordinary thing that writes twenty-one
characters to a text file. The installer turned out to be the reason this disc
is worth measuring at all.

## What would change if the disc turned up

Four of the five items in [01](01-what-this-cannot-see.md), and one that belongs
specifically here: **this would become the collection's first CD Extra**, and
the five unaccounted-for sectors that Blood & Lace, Grande Fratello and
Lucignolo each failed to explain would be back on the table against a
multi-session Blue Book layout — a completely different shape of disc from the
four single-session ones. That is not a promise that they would be explained. It
is the first materially new case in five attempts.

This session is not equipped to touch them, which is a different sentence from
"I do not know" and a different result from the four before it.
