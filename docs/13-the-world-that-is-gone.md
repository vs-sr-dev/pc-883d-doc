# 13 — The world that is gone, shipped in a folder

```
$ python tools/vise.py 883/dati/install/883d.exe
$ python tools/strdump.py 883/dati/install/883d.exe --min 4
$ python tools/hunt.py 883 --tokens moltimedia avatar --min 5 --context
```
Saved: [notes/vise-883d-manifest.txt](../notes/vise-883d-manifest.txt),
[notes/hunt-883d.txt](../notes/hunt-883d.txt).

[Chapter 12](12-883d-from-the-file.md) established what `883d.exe` installs.
This chapter is about **where it installs it**, because the destination paths in
the VISE manifest contain the one thing on this disc that cannot be reconstructed
from anywhere else.

## The installed tree

The manifest's destination paths, in file order:

```
cache
cache\art
cache\art\misc
cache\art\vrml.moltimedia.it-aw
cache\art\vrml.moltimedia.it-aw\avatars
cache\art\vrml.moltimedia.it-aw\models
cache\art\vrml.moltimedia.it-aw\seqs
cache\art\vrml.moltimedia.it-aw\sounds
cache\art\vrml.moltimedia.it-aw\textures
cache\property
cache\property\city
```

That is an Activeworlds browser's **art cache and property cache**, and the
installer ships them **pre-populated**. This is not a client with an empty
folder waiting to download a world. It is a client with the world's furniture
already in it, so that the first thing a user on a 1999 Italian modem saw was
not four minutes of downloading.

## The address

Activeworlds keys its art cache by the world's **object path** — the web
location the world's models, textures and sounds are served from — with the
non-alphanumeric characters of the URL flattened to hyphens. Three cache
directories exist and two of them have a shape that makes the rule readable:

```
cache\art\misc\194.121.52.190-video-grabs-cnn.awb
cache\art\misc\www.ccc.nottingham.ac.uk-pub-sat-images-d2m.awb
cache\art\vrml.moltimedia.it-aw\
```

`www.ccc.nottingham.ac.uk` is a hostname and `pub-sat-images-d2m` is
unmistakably `/pub/sat/images/d2m`. `194.121.52.190` is an IP address and
`video-grabs-cnn` is `/video/grabs/cnn`. Both are host-then-path with the
slashes turned into hyphens, and each independently confirms the rule.

Applying it to the third:

> **`http://vrml.moltimedia.it/aw`**

That is the object path of the 883D world. `vrml.moltimedia.it` — a subdomain of
**Moltimedia**, which is the same company named in the `VWFI` author field of
all three Director movies ([10](10-three-movies-and-a-stub.md)): `Alessandro
ciao - Moltimedia`. The people who built the CD-ROM also ran the server the
world's art was served from.

And the property cache:

```
cache\property\city\cell.dat  cell.idx  world.dat  world.idx
```

Activeworlds names the property cache after the **world**. There is exactly one
property-cache directory on this disc and it is called **`city`**.

So the disc names a host and a world, and neither of them is anywhere else in
this material or, as far as this repository can tell, anywhere else at all. It
is a postal address for a place that does not exist, printed on 1999's most
disposable object, and it survived because somebody shipped a cache folder.

## What was in the world

**Four models**, in RenderWare's ASCII object format:

```
cache\art\vrml.moltimedia.it-aw\models\insegnatele.rwx
cache\art\vrml.moltimedia.it-aw\models\panel883.rwx
cache\art\vrml.moltimedia.it-aw\models\panelbustina.rwx
cache\art\vrml.moltimedia.it-aw\models\tv2bs.rwx
```

`panel883` — an 883 panel. `panelbustina` — a *bustina* panel; the word means a
small envelope or sachet. `tv2bs` — a television. `insegnatele` — which parses
as *insegna* + *tele*, a television sign, or as the verb *insegnatele*, "teach
her". Four objects. That is not a world; that is the handful of custom props
that were not already in Activeworlds' stock object path, cached because they
would otherwise have been fetched from Moltimedia's server on first sight.

**One avatar**, `avatars\4.rwx`, plus `avatars.dat`.

**Four sounds**:

```
sounds\centro.wav      sounds\ciuvvv.wav
sounds\comemai.wav     sounds\incudine.wav
```

`incudine` is an anvil. `ciuvvv` is a noise written down. `comemai` — "Come
mai" — is an 883 song title from six years earlier. On the evidence of this
folder, walking into 883D and touching the right object played a fragment of an
883 record at you, and the record was not one of the ten on this disc.

**One texture**, `textures\sky.bmp`, plus `texture.dat` and `texture.idx`. One
bitmap named `sky` is the whole sky.

**Twenty-nine avatar animation sequences.** These are the most informative
files in the manifest, because their names split cleanly into two languages:

| Italian — made for 883D | stock Activeworlds |
|---|---|
| `attesa.seq` `attesa1` `attesa2` `attesa3` | `artistic.seq` |
| `fineattesa.seq` `fineattesa1.seq` | `drink.seq` |
| `balla.seq` (dance) | `egiph.seq` |
| `calcio.seq` (kick) | `fight.seq` |
| `cammina.seq` (walk) | `kiss.seq` |
| `capriccioso.seq` | `maca.seq` |
| `disperato.seq` (despairing) | `sangry.seq` |
| `esultare.seq` (cheer) | `shappy.seq` |
| `siediti.seq` (sit down) | `sp1end` `sp1wait` `sp1walk` |
| `vattene.seq` (go away) | `sp2end` `sp2wait` `sp2walk` |
| | `wave.seq` |

**Fourteen Italian, fifteen English.** Six of the Italian ones are waiting and
end-of-waiting states — `attesa`, `attesa1`, `attesa2`, `attesa3`,
`fineattesa`, `fineattesa1` — which is what an idle animation set looks like
when somebody has bothered to make the avatar fidget four different ways.

And the help text in `menuDir7.dxr` lists four things your avatar can do:

> …il personaggio al quale si possono far compiere diverse azioni come
> **ballare, salutare, disperarsi, esultare**…

`balla.seq`, `wave.seq`, `disperato.seq`, `esultare.seq`. Four for four,
written by different people in different files in different formats a year apart
in the file dates and about nine days apart in reality. This is the cleanest
cross-confirmation in the repository.

## The two files that should not be there

```
cache\art\misc\194.121.52.190-video-grabs-cnn.awb
cache\art\misc\www.ccc.nottingham.ac.uk-pub-sat-images-d2m.awb
cache\art\misc\download.dat
cache\art\misc\download.idx
```

`cache\art\misc` is where an Activeworlds browser puts art fetched from object
paths **other than the current world's**. These two entries are keyed to a
CNN video-grab directory on a numeric IP and to a satellite-image directory at
the University of Nottingham. Neither has anything to do with 883, with
Moltimedia, or with an Italian pop record.

They are cache entries from **somebody else's browsing**, or from Activeworlds'
own sample content, and they were packaged into an installer that went into
Italian record shops in the autumn of 1999.

**This repository cannot tell which of the two it is**, and the distinction
matters. If the cache was taken from a developer's own working copy, these are
the residue of an afternoon spent visiting other worlds. If they shipped inside
the stock Activeworlds distribution, they are Activeworlds' residue and not
Moltimedia's. The disc contains no evidence either way: the `.awb` files are in
the compressed payload, and nothing in the uncompressed region dates them.
[20](20-open-questions.md).

What is certain is that the folder was not curated. Along with them the
installer ships **`Copy of Italiano.awm`** — a language file named the way
Windows Explorer names a file you duplicate with Ctrl-C, Ctrl-V. Somebody made
a working copy of the Italian translation while editing it, and the working
copy was still sitting in the build folder when the disc was mastered, and it
was pressed onto every copy.

## The distance, measured

The briefing asked for the distance between what the disc contains and what the
disc promises, counted rather than mourned. Here it is.

**The disc contains**, in full and installable today:

- an Activeworlds browser built on RenderWare 2.1, with eleven languages;
- twenty-nine avatar animations, fourteen of them made for this world;
- four objects, one avatar, four sounds, one sky texture;
- a property cache for a world called `city`;
- an address: `http://vrml.moltimedia.it/aw`;
- 30 MB of free disk space is all it asks for.

**The disc does not contain**, and never did:

- the world. `cell.dat`, `cell.idx`, `world.dat` and `world.idx` are a *cache*
  of a world held on a server, not the world. The buildings, the streets, the
  *case* and *locali* the help text promises, and every other person's avatar,
  were all on the other end of a modem;
- the universe server. `Aworld.ini` — the file that would name the host and
  port the client connects to for identity and chat — is in the compressed
  payload and this repository does not read it;
- anything at all for the thing the whole object is a door to.

**Thirty-nine art assets, out of a world.** One avatar, four objects,
twenty-nine animations, four sounds and one sky, plus seven `.dat`/`.idx` index
files to find them with. That is the ratio. Everything the buyer of this CD
got, in exchange for their 30 MB, was the key and a photograph of the doorstep.

The client is here. It runs. It will resolve `vrml.moltimedia.it`, fail, and
sit there. That is not an elegy and it is not a metaphor: it is the observable
behaviour of a correctly-built 1999 installer whose server was switched off,
and the reason this chapter can be written at all is that the installer was
built well enough to still say where it was going.
