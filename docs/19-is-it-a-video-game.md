# 19 — Is it a video game?

No. And the question has to be answered rather than dodged, because the last
line of this session goes into **pc-gamelist-doc**, which is an index of games.

## The arithmetic

```
SLOT.DXR                     6,053,234 bytes    2.723 % of the data track
everything else            216,218,357 bytes   97.277 %
```

There is a game on this disc. It is a slot machine, it is well built, it
persists its state to `pref883CD.txt` in the Windows directory, it drives the
audio session through a commercial Xtra, and it unlocks eighteen things of which
ten are the album's tracks ([11](11-the-slot-machine.md)).

It is **2.723 %** of the data track. The other 97.277 % is a hypertext menu,
nineteen QuickTime movies, five spherical panoramas, eleven Flash banners, two
web browsers, two copies of QuickTime and a network client for a chat world.

## What the object actually is

A **CD Extra**: session 1 is ten audio tracks, session 2 is this. Put it in a
stereo and it plays *Grazie mille*. Put it in a computer and it opens a program
that the disc calls, twice and in two files, **"Viaggio al centro del Mondo"** —
which is not the album's title, it is track 6's ([06](06-blue-book-and-the-mac.md)).

The program is four things:

1. a menu of video, photographs and interviews;
2. a slot machine that unlocks the songs — which are on the *other session*, so
   the program is a remote control, not a jukebox;
3. two panorama viewers, showing five photographs of Monaco;
4. an installer for **883D**, a client for a 3D avatar chat world that was
   running at `vrml.moltimedia.it` in the autumn of 1999
   ([13](13-the-world-that-is-gone.md)).

The fourth is the one that matters and it is not a game either. It is a door.

## The decision

`pc-gamelist-doc` gets a row, and the row says what this is in the column where
it says what things are:

> **What it is:** the multimedia session of a CD Extra music album, containing a
> slot-machine minigame (2.7 % of the data track) and an installer for the 883D
> Activeworlds chat client — not a game

An index that admits its edge cases is more useful than one that hides them. The
alternative — leaving it out — loses the fact that a record label shipped an
Activeworlds client in every copy of an album in 1999, which is exactly the sort
of thing an index of Italian PC discs should be able to find.

The write-up under the table says the same thing in a sentence, and this chapter
is the long version of it.

## Studio and year, for the row

**Studio: Moltimedia.** The disc does not name it in any human-readable
document — `LEGGIMI.TXT` names Microsoft, Apple and Tiscali and nobody else
([05](05-four-files-that-explain.md)). It names itself in three places inside
the binaries:

```
SLOT.DXR      VWFI   Alessandro ciao - Moltimedia
menuDir7.dxr  VWFI   Alessandro ciao - Moltimedia
883d.exe      VISE   cache\art\vrml.moltimedia.it-aw
```

The third is the one that makes it more than a credit: the company that authored
the Director movies is also the one whose subdomain served the 3D world's art.
`Emanuele Belloni` is named in two `VWFI` fields as a person.

Two further companies appear and neither is the studio: **Penworks Corporation**
wrote the CD Pro Xtra ([08](08-twenty-one-binaries.md)) and **Energybank** has a
link and three interface bitmaps in the menu ([10](10-three-movies-and-a-stub.md)).
The record label is not named anywhere on the disc at all.

Moltimedia is a real company that still trades, and its own account of 883D —
including a date that disagrees with the disc's by a year — is quoted and
labelled in the README. None of it is used to support anything above.

**Year: 1999.** The disc says so in several independent places and the latest is
**4 October 1999 21:13:54**, the mtime of `CDPLUS/SUB_INFO.en`, which is the
last file written and is the CD Extra directory itself.

Nothing on the disc is dated later. Nine files carry mtimes in 1999 that are not
skewed, and everything else is either third-party or a year early
([04](04-the-year-that-is-one-too-early.md)). If any date on this disc looks
like 1998, chapter 04 is the reason it should not be quoted.

## The line about primacy

The person who supplied this material described 883D as one of the earliest, and
possibly the first, 3D avatar chat engines. This repository does not repeat that
claim and does not contradict it, because it cannot do either.

What it can do is say what shipped, and it has: an **Activeworlds** client on
**RenderWare 2.1**, wrapped in a **MindVision VISE** installer, defaulting to
`c:\883D`, pointing at **`http://vrml.moltimedia.it/aw`** and a world called
**`city`**, with fourteen custom Italian avatar animations and four custom
objects in a pre-populated cache.

That is a measurement and anybody with this folder can reproduce every word of
it. Whether it was first is a census of everything else that existed in 1999,
and a census needs an archive, not a directory listing.
