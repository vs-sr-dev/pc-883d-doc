# 11 — The slot machine, and the twenty-one characters it writes down

```
$ python tools/director.py 883/dati/SLOT.DXR --names
$ python tools/director.py 883/dati/SLOT.DXR --scripts
$ python tools/director.py 883/dati/menuDir7.dxr --scripts
$ python tools/hunt.py 883 --tokens pref883CD --min 6 --context
```
Saved: [notes/director-names-SLOT.txt](../notes/director-names-SLOT.txt),
[notes/director-scripts-SLOT.txt](../notes/director-scripts-SLOT.txt),
[notes/director-scripts-menuDir7.txt](../notes/director-scripts-menuDir7.txt).

`SLOT.DXR` is 6,053,234 bytes — **2.72 % of the data track** — and it is the
only thing on this disc anyone would call a game. This chapter is what it does,
where it writes it down, and why unlocking songs on a CD that already has the
songs on it is not the joke it looks like.

## 6 MB of slot machine is 158 bitmaps

```
BITD    158    5,406,682    89.39 %
sndS      8      419,898     6.94 %
Lscr     88       33,148     0.55 %
CASt    290       28,802     0.48 %
```

A slot machine is a picture of a slot machine. The eight sounds are 419,898
bytes — 6.94 %, not the 40 % I predicted — and the 88 scripts that run the
whole thing are **33,148 bytes**, half of one per cent.

## The vocabulary

Two name tables, 67 and 205 entries. The Italian ones say what it is:

```
RitornoLeva          the lever returning
percentualeLeva      lever percentage
gLampeggio           blinking
gLampeggiaMerdone    blinking, of something unprintable
proceduraVittoria    win procedure
DefinisciVincite     define the wins
ControllaVincite     check the wins
gHaiVinto            you have won
vinto / vincita      won / win
tipoVittoria         win type
ultimaVittoria       last win
numPallinaVittoria   winning ball number
gUsaPallina          use ball
gPallineAttive       active balls
bloccaPallini        lock the balls
bloccaPalliniIntervista   lock the interview balls
bloccaPalliniAzzurri      lock the blue balls
controllaAttivi      check which are active
culoRand             (luck)-random
sicurezza            safety
limiteMax limMax limMin   bounds
rand rand1 rand2 rand3    randoms
Prepos1 Prepos2 Prepos3   pre-positions
pos1 pos2 pos3            positions
okGiri okGo okStartPoint  spin flags
uno due tre               one two three
Seq                       sequence
soundWin loopWin          
gTrackVinte               tracks won
gCanzone0 .. gCanzone9    ten song globals
```

`gCanzone0` through `gCanzone9`. Ten of them. And in the same table, on its
own:

```
karaoke
```

Which is the word `LEGGIMI.TXT` uses and the one thing there is no file for.

## What it plays with: `CDPRO.X32`

The other half of the name table is not slot-machine vocabulary at all:

```
CurrentTrack   TrackTimeElapsed   trackTimeUsed   currTrack   cdPos
GetPosition    Status             play            playTime    playTrack
stopTrack      pause              Paused          Resume      rtStatus
NumTracks      TrackLength        TotalTime       SelectDrive
Eject          Inject             traccia         numTraccia
```

and the literal pools carry the calls:

```
Lscr 3553   currTrack   trackTime   posizione   status   1   1
Lscr 3554   cdPro   durata   tracks   trackList   trackList   trackList   :
Lscr 3556   currTrack   trackTime   posizione   status
Lscr 3558   trackPlay
Lscr 3591   track1 track2 track3 track4 track5 track6 track7 track8 track9 track10
Lscr 3598   t  track1 ... track10
```

`cdPro` is the Xtra's own name — `xtras/CDPRO.X32`, "CD Pro Xtra by Penworks
Corporation", ©1998, version 0.1.0.0 ([08](08-twenty-one-binaries.md)). Ten
track names, twice.

**So the program contains no songs.** It contains a remote control for the
*other session of the same disc*. That is why `LEGGIMI.TXT` insists on a
multi-session drive and warns that without one "the karaoke tracks" may not
work: the program is reading red-book audio from session 1 while running from
session 2, and a single-session drive cannot see both.

The prediction that no `snd ` cast member on this disc is longer than thirty
seconds holds trivially — there are twelve sound cast members across all five
containers and 542,174 bytes of `sndS` in total, which at any plausible sample
rate is button clicks and a fanfare.

The joke about unlocking songs that are already on the disc has a real answer,
and it is that they are on the *other* session, and that reaching them at all
required a commercial third-party Xtra at version 0.1.

## Where the state goes

The unlock persists. I predicted it would go to a bare relative filename beside
the projector — that is, onto the CD, which cannot be written — and named the
alternative I thought less likely so the scoring would be honest. The
alternative is what happens.

The name table of `menuDir7.dxr` has the FileIO vocabulary in it:

```
initFilePreferenze   gFilePref   gFilePath   gOldFile
getOSDirectory       createFile  openFile    readFile
writeString          closeFile   DeleteFile  filePath
resultCode           theFile     decodevinti
```

**`getOSDirectory`** is the FileIO Xtra call that returns the operating
system's own directory. The preference file goes into the Windows folder, not
next to the projector, which is the only choice that works from a CD.

And `Lscr 2989` in `menuDir7.dxr` is the whole thing in eight literals:

```
FileIO
pref883CD.txt
X00-000000-0000000000
X00-000000-0000000000
X00-000000-0000000000
11
111111
1111111111
```

**The file is `pref883CD.txt`.** It appears exactly once in the whole tree —
`hunt.py` finds one hit, in `menuDir7.dxr` at offset 0x236EA — and it does not
exist on the disc, because it is created at runtime.

`Lscr 2652`, the script that also holds `http://www.883.com` and
`http://www.energybank.it`, carries `X00-000000-0000000000` twice more. And
`Lscr 2634`, next to the literal `slot`, carries the other end of the range:

```
X11-111111-1111111111
```

## The twenty-one characters

```
X 1 1 - 1 1 1 1 1 1 - 1 1 1 1 1 1 1 1 1 1
| |_|   |_________|   |_________________|
X   2         6                10
```

An `X`, then **two digits, six digits and ten digits**, separated by hyphens.
Twenty-one characters. The default is all zeros; the fully-unlocked value is
all ones; and the three group lengths ship as three separate literals — `11`,
`111111`, `1111111111` — which is how the code assembles and compares them.

Ten is not ambiguous. There are ten audio tracks, ten `gCanzone` globals, and
ten `track1`…`track10` literals in two different scripts.

Six is almost as clear. `SLOT.DXR` carries `Mx1` through `Mx6` in `Lscr 3535`
and `Int1` through `Int6` in `Lscr 3294`, and the disc holds exactly six
interview movies, `I01web` through `I06mill`. `bloccaPalliniIntervista` locks
"the interview balls".

Two is the group this repository cannot name with confidence. The two obvious
candidates are the two large videos — the Lingo calls them `video1` and
`video2` — and `bloccaPalliniAzzurri`, "lock the blue balls", suggests a
second colour of token distinct from the interview ones. `SLOT.DXR` also
carries `8831`, `8832`, `8833`, `8834`, which is four of something, and
`Tr1`–`Tr10` alongside `Mx1`–`Mx5` in one script and `Mx1`–`Mx6` in another.
The arithmetic does not close. [20](20-open-questions.md).

What is certain: **eighteen things can be unlocked, and ten of them are the
songs.**

## `decodevinti`

The handler that reads the file back is called `decodevinti` — "decode [the]
won". Together with `initFilePreferenze`, `createFile`, `writeString`,
`readFile`, `closeFile` and `DeleteFile` that is the entire persistence layer,
and it is seven handler names and one twenty-one-character string.

The file is plain text with a `.txt` extension, in the Windows directory, and
its contents are twenty-one characters of ones and zeros. Anyone who found it
could have unlocked the album by opening Notepad. Nobody was ever going to.

## What is missing from this chapter

Whether the slot machine is *winnable* — the odds, the `percentualeLeva`, what
`culoRand` does with `limMin` and `limMax` — is in the bytecode, and this
repository reads names and literals rather than decompiling. `sicurezza`
("safety") sitting next to `culoRand` and `DefinisciVincite` is suggestive of a
guaranteed-win path after enough attempts, and suggestive is not measured.

The one thing that would settle it is running the disc, and
[01](01-what-this-cannot-see.md) explains why that is not on the table.
