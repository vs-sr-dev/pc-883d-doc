# 12 — 883D, from the file

```
$ python tools/ne.py 883/dati/install/883d.exe --entries
$ python tools/vise.py 883/dati/install/883d.exe
$ python tools/strdump.py 883/dati/install/883d.exe --min 6 --high
$ python tools/hunt.py 883 --tokens aworld activeworld "active world" tribumatta 883D --min 5 --context
```
Saved: [notes/ne-883d.txt](../notes/ne-883d.txt),
[notes/vise-883d-manifest.txt](../notes/vise-883d-manifest.txt),
[notes/hunt-883d.txt](../notes/hunt-883d.txt),
[notes/director-text-menuDir7.txt](../notes/director-text-menuDir7.txt).

Everything in this chapter is quoted from the disc. Nothing is quoted from the
person who supplied it, who described 883D in advance and turned out to be
right — but "turned out to be right" is not a measurement, and the difference is
the point of this repository. The engine's name is on the disc, in two
independent places, and it is quoted from there.

## The wrapper

`dati/install/883d.exe`, 3,811,012 bytes, begins `MZ` and has `NE` at offset
0x80. `pe.py` refuses it and says why:

```
ValueError: no PE signature at e_lfanew=128
```

```
$ python tools/ne.py 883/dati/install/883d.exe
format          : NE (16-bit New Executable)
linker version  : 5.60
target OS       : 2 Windows
expected Windows: 3.10
segments        : 3   module refs: 3   movable entries: 1
imported modules: KERNEL  GDI  USER

resident name table (first entry is the module name): 2 entries
    ord 0     VISESTUB
    ord 1     ___EXPORTEDSTUB
non-resident name table (first entry is the module DESCRIPTION): 1 entries
    ord 0     STUB.exe

segment table   : 3 segments, 101522 bytes of code/data total
                  that is 2.6639 % of the file
last segment ends at byte 65536; the file is 3811012 bytes.
bytes after the last segment: 3745476  (98.2804 % of the file)

resource table  : alignment shift 4 (16 bytes), 4 type blocks
    type GROUP_ICON     1 entries   id 102   32 bytes
    type BITMAP         1 entries   id 26567  1520 bytes
    type STRING         1 entries   id 1     128 bytes
    type ICON           1 entries   id 1     752 bytes
```

**`VISESTUB`.** The installer is **MindVision Installer VISE**, not the Wise
Installation System I predicted from the `%TargetDir%` token. The strings
confirm it three more times:

```
0000858E  ViseMain
0000854A  %s~vis000%s
00008556  %s~vis00%s
00008562  %s~vis0%s
0000856C  %s~vis%s
00008576  %s~visxxxx
00008598  rebootnt.exe /r
```

`%s~vis000%s` is VISE's temporary-file naming, with four fallbacks for
collisions. Expecting Windows **3.10** and importing only `KERNEL`, `GDI` and
`USER` is what makes it 16-bit: this had to launch from a Windows 3.1-era
autorun chain, so the wrapper is 16-bit and the payload is not.

2.66 % of the file is code. **98.28 % is payload**, and most of that payload is
compressed. But not all of it.

## The Italian text, in the clear

```
0002EDAF  Select LanguageNPlease select the language that you would like to use during the installation.
0002EE5E  %ProductName% Setup
0002EE87  Benvenuti nel mondo 3D degli 883.
0002EEAC  Questo programma di installazione copierà sul vostro disco gli strumenti
          necessari per accedere a 883D.
0002EF17  Accertarsi di avere a disposizione sul proprio disco fisso almeno 30 Mbyte
          liberi per la corretta installazione.
0002EF8B  Una volta terminata la procedura l'icona 883D vi permetterà di accedere al
          mondo in linea.
0002F022  Setup has detected that this system does not meet the following requirements
          for %ProductName%.
0002F0AA  Setup installerà %ProductName% nella directory selezionata.
0002F0F3  c:\883D
0002F114  Select the components you want to install, clear the components you do not
          want to install.
00031459  Typical Setup
000314B6  Compact Setup
00031513  Silent Setup
```

Italian dialogs interleaved with VISE's untranslated English defaults, `à`
written as `0xE0` — CP1252, a Windows machine, unlike the Mac Roman of
[06](06-blue-book-and-the-mac.md). The default target directory is `c:\883D`
and the installer asks for **30 MB free**, which is eight times the size of the
installer.

## The manifest

VISE keeps its file list in the clear. `vise.py` walks the Pascal strings and
prints the path-shaped ones in file order; `strdump.py` gives the leaf names
between them. Together they reconstruct the whole installed tree.

**The client:**

```
AWORLD.EXE        Aworld.ini        SPLASH\SPLASH.BMP
Rwl21.dll         Rwdl6d21.dll      Rwdl8d21.dll      RWDLDD21.DLL    Rwdlmd21.dll
PATCHW32.DLL      Uninstall.exe     Upgrade.exe       INSTALL.LOG
CONTACTS.TXT      TELEGRAM.DAT      TELEGRAM.IDX      TELEPORT.TXT
Help\DEFAULT.AWH  help.html         readme.html
Images\  Incoming\  Messages\  MessagesNx\
%TargetDir%\aworld.exe
```

**The language files:**

```
Castellano.awm   Copy of Italiano.awm   Danish.awm    Default.awm
Dutch.awm        Francais.awm           Italiano.awm  Norsk.awm
Portuguese.awm   Suomi.awm              Svenska.awm
```

## What that names, and it is not a guess

`AWORLD.EXE` and `Aworld.ini` are the executable and configuration file of the
**Activeworlds** browser. Five DLLs named `Rw…21` are **RenderWare 2.1** — the
library and four device drivers, which is exactly how a RenderWare 2.1
application shipped. `.awm` message files, `.awh` help files, `TELEGRAM.DAT`,
`TELEPORT.TXT`, `CONTACTS.TXT`: telegrams, teleports and a contact list are
Activeworlds' own three features, under their own names.

That is the file layout. The disc also says the name in words, twice, in
`menuDir7.dxr`'s on-screen help text:

> Grazie al software contenuto in questo CD è possibile entrare nel mondo
> tridimensionale degli 883 semplicemente installando ed eseguendo il programma
> **Active World 883** e collegandosi ad Internet.

> **Cos'è ActiveWorlds 883?** […] Per poter accedere invece al nostro MONDO 883D
> è necessario un client diverso, chiamato **ActiveWorlds 883**. Cliccando sul
> pulsante "INSTALLAZIONE" il programma verrà copiato nel vostro computer.

So the disc names the engine, and it names the product built on it:
**ActiveWorlds 883**. Quoted from `menuDir7.dxr`, not from anybody's memory.

## What 883D was, in the disc's own words

The help text in `menuDir7.dxr` describes the whole service, and it is worth
reading because it is the only surviving description of a thing that no longer
exists:

> Terminata l'installazione attivate il collegamento del modem alla rete e
> avviate il programma cliccando sull'icona "883D" presente sul vostro Desktop.
> Vi troverete così ad entrare nel MONDO 883D come turista: sarà sufficiente
> inserire nelle caselle il nome che si desidera usare in rete e la vostra
> e.mail. Successivamente potrete ottenere la **cittadinanza** di 883D
> compilando il modulo di registrazione che trovate alla destra della finestra
> 3D.

> Una volta collegati vedrete il MONDO 883D attraverso gli occhi del vostro
> **Avatar**. […] Potete percorrere strade, vedere case, locali e quant'altro,
> incontrando sul vostro cammino altri utenti, rappresentati dal proprio avatar
> (il personaggio al quale si possono far compiere diverse azioni come
> **ballare, salutare, disperarsi, esultare**…).

> Per parlare con gli altri dovrete semplicemente scrivere il messaggio nelle
> area di chat in basso. Il testo apparirà **sopra la testa del vostro avatar**.
> Se volete arrivare velocemente nella parte del mondo che più vi attira,
> potete usare il **teletrasporto**. Dovete inserire le coordinate del luogo
> dove volete essere rimaterializzati. […] Cliccando invece con il tasto destro
> sugli avatar che incrociate e con cui chattate potete creare una **rubrica di
> contatti** utile per saper chi è in linea in quel momento, per raggiungerlo o
> per inviare **telegrammi**.

Tourist access by name and email, citizenship by registration, avatars, chat
above the head, teleport by coordinates, a contact list, telegrams.

**Every one of those maps onto a file in the manifest**, and the mapping is the
strongest single check in this chapter because the two sources are independent —
one is Italian prose in a Director text asset, the other is a Pascal string
table inside a 16-bit installer:

| the help text says | the manifest holds |
|---|---|
| contact list | `CONTACTS.TXT` |
| telegrams | `TELEGRAM.DAT`, `TELEGRAM.IDX` |
| teleport by coordinates | `TELEPORT.TXT` |
| chat above the head | `Messages\`, `MessagesNx\`, `*.awm` |
| **ballare** | `cache\art\…\seqs\balla.seq` |
| **salutare** | `…\seqs\wave.seq` |
| **disperarsi** | `…\seqs\disperato.seq` |
| **esultare** | `…\seqs\esultare.seq` |

The four avatar actions the Italian text lists by name are four of the
twenty-nine animation sequence files the installer writes, and three of the four
filenames are Italian. That is [13](13-the-world-that-is-gone.md).

## Two URLs

```
Lscr 2988   http://www.883d.com     install\883d.exe
```

`www.883d.com`, its own domain, separate from `www.883.com`, and the help text
gives it:

> Informazioni continuamente aggiornate sulla vita del mondo 883D ed eventuali
> aggiornamenti del software li potete trovare all'indirizzo **www.883d.com**

## `Tribumatta`: zero

```
$ python tools/hunt.py 883 --tokens tribumatta --min 5
tribumatta              0
```

Zero occurrences in 142 files and 1,569,177 printable runs. The story that 883D
later became Tribumatta is a historical claim about what happened afterwards; it
is not on this disc, and this repository has no way to check it. It is
labelled as external context in the README and it is not a finding here.

## What is measured and what is not

Measured, and citable from the file:

- the installer is MindVision Installer VISE, 16-bit NE, module `VISESTUB`;
- the payload is the **Activeworlds** browser: `AWORLD.EXE`, `Aworld.ini`,
  eleven `.awm` language files, `.awh` help, telegrams, teleports, contacts;
- the renderer is **RenderWare 2.1** — `Rwl21.dll` plus four device drivers;
- the default install directory is `c:\883D` and it wants 30 MB;
- the product name in the on-screen help is **ActiveWorlds 883**;
- the world's object-path server is **`vrml.moltimedia.it`**, which is
  [13](13-the-world-that-is-gone.md);
- the string `Tribumatta` does not occur.

**Not** measured, because the payload is compressed and this repository does not
decompress it:

- the Activeworlds **version number**. The RenderWare 2.1 DLLs and the eleven
  language files narrow it, but narrowing is not reading, and `Aworld.ini` —
  which would carry the universe host, the port and the version — is inside the
  compressed stream. [20](20-open-questions.md);
- whether the client binary was modified beyond a renamed shortcut and a splash
  screen. `SPLASH\SPLASH.BMP` is in the manifest and its contents are not
  readable from here;
- any copyright or licence text belonging to the engine's authors. None appears
  in the uncompressed region. The only companies named anywhere on this disc are
  Microsoft, Apple, Macromedia, Penworks, Moltimedia and Energybank.

## And the thing this repository will not say

The person who supplied this material described 883D as one of the earliest —
possibly the first — 3D avatar chat engines. That may well be true. It is not
something a folder can answer.

"883D was among the first X" is a census of everything else that existed in
1999. This repository has one directory. What it can say is what was shipped,
what it was called, what it was built on and where it pointed, and it has said
all four with a command beside each. The other half of the question is a
different job, done with a different method, and the line between them is drawn
here and in the README rather than blurred.

### One external item, because it disagrees with the disc

Moltimedia still exists, and its own public description says **"In 2000, the
company also came up with the pioneering 883D"**. The full quotation and its
provenance are in the README's labelled external-context section.

The disc says 1999. `CDPLUS/SUB_INFO.en`, the last file written, is stamped
**1999-10-04 21:13:54**, and `883d.exe` carries **1999-09-24** once
[04](04-the-year-that-is-one-too-early.md)'s one-year correction is applied.

This repository does not treat that as a contradiction, and it does not adjust
either source to fit the other. A world can be finished in 1999, manufactured in
October 1999 and *opened* in 2000, and a retrospective written years later can
round. What the disc establishes, and all it establishes, is a floor: **the
client was complete and on a pressed CD by 4 October 1999.** Where the world's
doors opened is not a question a folder can answer.
