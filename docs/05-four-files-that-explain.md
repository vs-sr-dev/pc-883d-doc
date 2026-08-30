# 05 — The files that say what the disc thinks it is

Seven small text files, 2,986 bytes between them, and they carry more of the
product's self-description than the 222 MB around them.

## `LEGGIMI.TXT`, 2,064 bytes, mtime 1999-10-04 20:29:36

CRLF line endings, CP1252 — the accented characters are real codepoints,
`0xE8` for `è` and `0xE0` for `à`, five and three occurrences. Not the
apostrophe convention (`e'`, `piu'`) that Italian commercial text of the period
often used, and worth checking rather than assuming, because
[06](06-blue-book-and-the-mac.md) finds a file on the same disc, written 44
minutes later, in a different encoding entirely.

It opens by naming the product, and the name is not the album's:

> **Viaggio Al Centro Del Mondo - CDROM**

It then says four things the rest of this repository has to live with.

**It requires a multi-session drive.**

> Per una corretta visualizzazione dei materiali di questo CDROM è necessario
> disporre di un lettore MULTISESSIONE, che consenta di accedere
> contemporaneamente alle canzoni del CD e alle sezioni interattive.
> Se il vostro tipo di lettore non è conforme a questo standard potreste
> riscontrare dei problemi nel funzionamento delle **tracce karaoke**.

"The karaoke tracks." There is no karaoke asset anywhere in this tree — no
`.kar`, no `.mid`, no lyric file, nothing named for it. And the sentence itself
explains why: what needs a multi-session drive is *reaching the songs on the
other session while the program is running*. The karaoke is the audio session,
read by the program. [11](11-the-slot-machine.md) finds the mechanism —
`CDPRO.X32` and a set of Lingo handlers called `playTrack`, `currTrack`,
`trackTimeElapsed` — and confirms it. **The copy cannot answer this; the disc
answers it, and the disc is not here.**

**It requires QuickTime 3.02 or later**, offering to install it. The projector
does exactly that; [10](10-three-movies-and-a-stub.md) reads the launcher stub
and finds `QuickTimeVersion`, a dialog reading `INSTALLA QUICKTIME` with `Si`
and `No`, and the literal `dati\install\qtime30.exe`.

**It describes the two installers on the disc**, and this is the only
plain-text description of 883D anywhere on the disc:

> - **883D** per la navigazione e il collegamento al mondo virtuale degli 883
>   in Internet;
> - MICROSOFT EXPLORER e l'ABBONAMENTO con TISCALI per collegarsi da subito
>   GRATIS ad INTERNET.

**It gives minimum requirements**, and they date the product precisely:
Windows 95/98, 16 MB, Pentium 100, quad-speed CD-ROM, SuperVGA at 640×480 "a
migliaia di colori"; Macintosh, 32 MB, PowerPC, quad-speed, 640×480. Thousands
of colours — 16-bit — is exactly what the projector checks for, and the Lingo
name table has the literal `Migliaia` in it.

It closes with `www.883.com`.

**What it does not contain: any company name except Microsoft, Apple and
Tiscali.** No studio, no developer, no producer. The people who made this
CD-ROM are not named in the one document written for the person who bought it.
They are named inside the binaries, and [09](09-opening-director.md) finds
them.

## The two `AUTORUN.INF` files, and the one that is empty

```
AUTORUN.INF                     0 bytes   1999-09-30 19:09:51
dati/install/autorun.inf       51 bytes   1998-03-11 16:54:26
```

The one that has content is the wrong one:

```
[autorun]
OPEN=Win32\ie.exe
ICON=win32\isk3.ICO
```

That is Microsoft's, not the album's. It came inside the Internet Explorer
distribution kit, it points at `Win32\ie.exe` relative to its own directory, and
`dati/install/win32/ie.exe` exists — 5,984 bytes, `CompanyName: Microsoft
Corporation`, linked 1999-02-11. It was never meant to be the disc's autorun;
it is a leftover from a redistributable that expected to be at the root of its
own CD. Note also that it names the directory twice with different casing,
`Win32\` and `win32\`, in three lines.

**The one at the root of the disc is zero bytes long.** Its mtime is
1999-09-30 19:09:51 — the same second as `883.exe`, which is 2,638,704 bytes of
projector. So it was created by the same build operation that produced the
program it should have launched, and then left empty.

This repository cannot decide what that means, and says so rather than
guessing. There are three readings and the file tree distinguishes none of
them:

1. it was empty on the pressed disc, and the CD-ROM never auto-started;
2. it had content on the pressed disc and the copy that produced this tree
   truncated it — but nothing else in the tree is truncated, and the three
   other zero-byte files have a completely different and well-understood cause
   ([02](02-the-tree.md));
3. it was a deliberate placeholder — a build script touching a file to reserve
   the name.

The mtime is a real piece of evidence for (1) and (3) over (2): a truncating
copy would not have given the file the same second as `883.exe`, it would have
given it the copy's own time. But it is evidence, not proof.

**The disc would settle this in one command**, and it is on the list in
[01](01-what-this-cannot-see.md).

## The IEAK branding script, `INSTALL.INS`, 23,523 bytes

This is the Internet Explorer Administration Kit script — the file that turns a
generic IE 5 into a branded one — and it is the most specific dated artefact on
the disc, because [04](04-the-year-that-is-one-too-early.md) uses the cabinet it
produced to fix the calendar.

```
CompanyName=Tiscali S.p.A.
Window_Title=Microsoft Internet Explorer fornito da Tiscali S.p.A.
Window_Title=Outlook Express fornito da Tiscali S.p.A.
User Agent=Tiscali Free Net
WizardTitle=Installazione Tiscali Free Net
POP_Server=pop.tiscalinet.it
SMTP_Server=smtp.tiscalinet.it
NNTP_Server=news.tiscalinet.it
Home_Page=http://www.tiscalinet.it
Search_Page=http://www.virgilio.it/gw/tiscalibrowser?minisearch
Help_Page=http://www.microsoft.com/italy/support/default.asp
Quick_Link_1=http://www.microsoft.com/isapi/redir.dll?prd=ie&pver=5.0&ar=CLinks
Quick_Link_2_Name=Hotmail gratuita.url
Quick_Link_4=http://www.virgilio.it/gw/tiscalibrowser?
Quick_Link_7_Name=Novità.url
```

`pver=5.0` is the disc stating its own Internet Explorer version, which is what
lets chapter 04 say that a directory dated September 1998 cannot contain it.

Seven "Quick Links" ship as desktop shortcuts, four of them pointing at
Virgilio's Tiscali gateway and three at Microsoft redirectors. One of them is
called `Novità.url` with a real `à`, so the IEAK script is CP1252 as well.

## The three small `.ini` files

```
dati/install/win32/locale.ini          534 bytes   35 language codes, default=\IT\
dati/install/win32/it/iesetup.ini      157 bytes   ProductID "71929-932-2000023-12347"
dati/install/win32/it/bin/iecd.ini     109 bytes   Title=Installazione Tiscali Free Net
```

`locale.ini` maps 34 Windows locale IDs to two-letter directory names and then
says `default=\IT\`. Only the `\IT\` directory ships. It is the generic kit's
table with one branch taken.

`iecd.ini` sets the wizard's colours as decimal integers: `NormalColor=8323072`
is `0x7F0000`, dark red; `HighlightColor=16711680` is `0xFF0000`, pure red.

## The three `.isk` files, 171 bytes total

```
closeie.isk    Command=closeie.EXE      NoNT=0  CloseIE=1  RetPage=
icw.isk        Command=ICWCONN1.EXE     NoNT=0  CloseIE=1  RetPage=
isp.isk        Command=runisp32.exe     NoNT=0  CloseIE=1  RetPage=
```

`ICWCONN1.EXE` — the Internet Connection Wizard — **does not exist on this
disc**. It is one of the two genuinely unresolvable references
[10](10-three-movies-and-a-stub.md) finds, and it is not a defect: it is
installed by one of the 51 cabinets and the `.isk` file addresses it after
installation. `closeie.EXE` and `runisp32.exe` both resolve, case-insensitively
(`closeie.exe` on disc).

## `filelist.dat`, 22 bytes

```
[General]
Version=1
```

The smallest file on the disc with any content in it. It closes the IEAK build
at 1999-09-21 11:40:28 — three minutes and twelve seconds after `INSTALL.INS`
opened it — and that interval is what chapter 04 uses to show the whole
sequence is one operation on one clock.
