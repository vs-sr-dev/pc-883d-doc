# 01 — What this repository cannot see

Read this before any number in any other chapter.

## The material is not a disc

The four discs measured before this one arrived as images. Zero Comico and
Blood & Lace and Lucignolo as ISOs, Grande Fratello as a CloneCD set with its
subchannel. An image is a statement about a physical object: it has sectors in
an order, a volume descriptor with a burn date and an application identifier,
directory records with recording times, gaps, padding, and unclaimed space
whose contents identify the software that wrote the disc.

This is not an image. It is **the data session of a CD Extra, copied file by
file onto a filesystem**:

```
$ python tools/census.py 883
extensions: 25   files: 142   bytes: 222271591
directories holding at least one file: 15
```

There is no `.iso`, no `.bin`, no `.cue`, no `.ccd`, no `.sub`. What that
costs, precisely:

| gone | what it would have answered |
|---|---|
| primary volume descriptor | volume label, application id, publisher, preparer, **burn date** |
| directory records | per-file recording date with a signed UTC offset |
| extent map | the physical order of the 142 files, and therefore the layout strategy |
| unclaimed sectors | the mastering software's fingerprint — the whole of chapter 10 of pc-lucignolo-doc |
| padding | the writer's block-rounding behaviour, which on Lucignolo was completely determined |
| ISO/Joliet dual namespace | whether the disc had long names, and what got truncated |
| subchannel | everything channel P and Q would say |
| audio session | ten tracks, their lengths, pre-gaps, ISRCs, indices, and the TOC |

Five tools inherited from pc-lucignolo-doc read images and **do not apply
here**: `iso9660.py`, `padecho.py`, `rawsect.py`, `ccd.py`, `subch.py`. They
are listed with that verdict in [22-tools.md](22-tools.md), together with a
sixth, `dates.py`, whose entire subject is the seven-byte ISO 9660 recording
date that this material does not contain.

This is a bigger regression than the last one. On Lucignolo the subchannel was
missing and the descriptors survived; here the descriptors are the thing that
is missing, and the padding chapter — the best chapter in that repository —
could not be written at all.

## The disc exists

It was not lost. The person who supplied this material has the original CD and
looked for it during this session without finding it; a longer search is a
future job. If it turns up and is dumped with both sessions preserved, this
repository gains, in order of value:

1. the **audio session** — ten tracks, and with it the only thing that makes
   this object a CD Extra rather than a CD-ROM;
2. the **physical layout**, which would confirm or destroy the one inference
   chapter 07 makes from the twenty-four sectors that survived;
3. the **burn date**, which is the one clock this repository most wants and
   does not have, given what chapter 04 found;
4. an answer to whether the zero-byte `AUTORUN.INF` in the root is a fact of
   the disc or damage from the copy — see [05](05-four-files-that-explain.md);
5. the **five unexplained sectors** that four previous repositories have failed
   to account for. This one is not equipped to touch them, which is a different
   sentence from "I don't know", and the difference is the point.

Every chapter that depends on the missing session says so in its own text.

## Two things came back that should not have

The copy was not a total loss, and two recoveries are worth flagging here
because they are the load-bearing measurements of the whole repository.

**The filesystem mtimes survived.** Twenty distinct calendar days, from
1996-10-08 to 1999-10-04, across 142 files. That is a real clock, and
[03](03-twenty-days.md) reads it. But it is a clock that *lies about seven
files*, and [04](04-the-year-that-is-one-too-early.md) proves it with two
independent internal clocks and then works out exactly how.

**Twenty-four raw CD sectors survived, inside three files.** Three of the four
files in `PICTURES/` are `RIFF....CDXA` containers, which hold Mode 2 Form 2
sectors *complete with their sync patterns and their absolute MSF addresses*.
So this repository does, after all, know where twenty-four sectors physically
sat on the disc: LBA 204,602 to 204,625. That is the whole of
[07](07-twenty-four-sectors.md), and it is a genuine piece of the geometry the
copy was supposed to have destroyed.

## What this repository is not

It measures one folder. It cannot tell you whether 883D was among the first 3D
avatar chat worlds, because that is a claim about everything else that existed
in 1999 and this repository has a directory listing. Where that question comes
up — and it does, because it is the reason this material is interesting — the
line is drawn in [12](12-883d-from-the-file.md) and in the README, and it is
always the same line:

> "883D was one of the first X" is a historical thesis and needs an archive.
> "883D installs `AWORLD.EXE`, its object path server was
> `vrml.moltimedia.it`, and its renderer was RenderWare 2.1" is a measurement
> and needs this folder.

Everything here is the second kind.
