# 23 — Leftovers

Things that are true, measured, and did not need a chapter.

---

**`883.exe` and the empty `AUTORUN.INF` share a timestamp to the second.**
1999-09-30 19:09:51, both. The two Xtras follow two seconds later. Four files,
three seconds, one build step.

---

**The last two files written to this disc are one second apart and in different
encodings.** `CDPLUS/INFO.CDP` at 1999-10-04 21:13:53 and `CDPLUS/SUB_INFO.en`
at 21:13:54. The second is Mac Roman; `LEGGIMI.TXT`, 44 minutes earlier, is
CP1252.

---

**Nothing on this disc is shipped twice.** 142 files, 139 distinct SHA-1s, and
the three collisions are the three zero-byte Macintosh files. Zero Comico had
491 duplicates and Blood & Lace 1,390.

---

**`Migliaia`.** The projector checks the screen is in thousands of colours by
comparing against an Italian string. Sixteen-bit colour, spelled out.

---

**The two BMPs are Microsoft's and they are exact.**

```
back.bmp   539 x 357, 8 bpp, BI_RGB, 0 palette entries used
btns.bmp   177 x 118, 8 bpp, BI_RGB, 256 palette entries used
```

Both declare a file size equal to their actual size, both have `biSizeImage`
equal to the computed pixel bytes, and in both `pixel offset + pixels` lands
exactly on the end of the file. `back.bmp` declares **zero** palette entries
used while carrying a full 1,024-byte palette, which is legal and means "all
256"; `btns.bmp` declares 256. Two files from the same kit, written by two
different tools.

---

**The `.bmp` mean entropy in the census is 1.676**, which is the give-away that
they are flat installer wallpaper before you open either of them.

---

**`883.exe` carries 54,048 bytes of resources and five bitmaps.** `VR.EXE`
carries 16,384 bytes, twelve bitmaps, three cursors and an `RCDATA` leaf of
2,270 bytes. `CDPRO.X32` carries exactly one resource: its version block.
Neither projector's resource section has anything to do with the product — they
are Macromedia's skeleton furniture.

---

**`RVRPLAY.X32` imports `CreateDirectoryA`, `CreateFileA`, `WriteFile`,
`SetFilePointer` and `FlushFileBuffers`.** A panorama viewer that writes files.
With twenty-four Winsock imports next door, it is a downloader that this disc
uses as a decoder.

---

**`FileIo.x32` dates itself in plain text**: `FileIO for Director 7.0.2.r85
(May 23 1999)`, matching its COFF stamp of 1999-05-23 to the day. Two lines
below it: `xtra fileio -- CH 18apr97`. Somebody's initials and the day they
started, shipped for two and a half years.

---

**`FileIo.x32` also carries an error message for a file that is not on this
disc**: *"The FileSupport Xtra is required by the FileIO Xtra. Please place it
in your Xtras folder and restart"*. There is no `FileSupport` Xtra in either
`xtras/` directory. Either Director 7's FileIO no longer needed it and kept the
string, or the disc ships an incomplete Xtra set. Nothing here distinguishes
them.

---

**Three Microsoft self-extractors are Authenticode-signed and nothing else on
the disc is.** `DCOM95.EXE`, `IE5COMP.EXE`, `VRML2C.EXE`. Not the projector, not
the Xtras, not `883d.exe`, not `ie5setup.exe`.

---

**The IEAK build takes three minutes and twelve seconds.** `INSTALL.INS` at
11:37:16, `filelist.dat` at 11:40:28, with `BRANDING.CAB`, `iesetup.ini`,
`IECIF.CAB`, `ie5setup.exe` and `locale.ini` in between. It is the most precisely
dated event on the disc and it is somebody else's software being wrapped.

---

**Tiscali's mail servers, preserved**: `pop.tiscalinet.it`,
`smtp.tiscalinet.it`, `news.tiscalinet.it`, home page `www.tiscalinet.it`,
search through `www.virgilio.it/gw/tiscalibrowser?minisearch`.

---

**`iecd.ini` sets the wizard's colours in decimal.** `NormalColor=8323072` is
`0x7F0000` and `HighlightColor=16711680` is `0xFF0000`. Dark red and red.

---

**51 cabinets expand 1.830×** — 35,180,825 bytes on disc to 64,394,959, holding
1,241 files.

---

**`VMX86_02.CAB` contains one file.** 2,558,804 bytes on disc expanding to
2,534,223 — the only cabinet on the disc whose contents are *larger* compressed
than expanded, because a single already-compressed payload was cabineted anyway.

---

**Every `XTRl` list on this disc includes `Flash Asset.x32` and `Flash Asset
PPC`**, side by side — the Windows and PowerPC names of the same Xtra, so that
one movie could name its Xtra on either platform. Same for `TextXtra.x32` /
`TextXtra PPC`, `Font Xtra.x32` / `Font Xtra PPC`, `INETURL.X32` / `INetUrl PPC
Xtra` and six more pairs.

---

**Neither `FileIO` nor `CDPro` appears in any `XTRl` list.** They are
instantiated by name at runtime — `new(xtra "FileIO")` — which is why they sit
loose in `xtras/` beside the projector rather than being declared by the movies
that use them.

---

**`SLOT.DXR`'s memory map is 83.1 % dead space**: 3,012 `free` or `junk` entries
out of 3,623. Director saved incrementally, appending and marking the old copy
free. The freed chunks have length zero, so this is a count of erasures and not
a recovery of them — but it does say the file was edited a great many times.

---

**`menuDir7.dxr` is the only container with a palette.** One `CLUT` chunk, one
type-4 cast member. The other four have none and use the system palette.

---

**`VR.EXE`'s overlay has one `RTE2` chunk and one `RTE1`.** `VRMAC.DXR`, the
Director 7 conversion of the same movie, has neither and one more `xtra` cast
member instead. That is the rich-text-to-Text-Xtra conversion, visible as two
chunks disappearing and one cast member changing type.

---

**`cupt` — a cue-point chunk — exists in `VRMAC.DXR` and `menuDir7.dxr` and
contains the string `Cue 1`.** One cue point, named by default, never renamed.

---

**Eight sound cast members in `SLOT.DXR`, 419,898 bytes.** Three in
`menuDir7.dxr`, 117,668. One each in `VRMAC.DXR` and `VR.EXE`, 4,608. Twelve
sounds for the whole product, 542,174 bytes in total — which is why no song can
be hiding in them.

---

**`Hmac` and `Int1`–`Int6` are in `SLOT.DXR`'s literal pool** alongside the
movie filenames, so the slot machine's unlockable list has a named slot called
`Hmac` that resolves to no file. It is most likely a frame label rather than a
filename, since `H883D1.Mov` and friends are the "H" movies and `Hmac` fits that
family.

---

**`gStrina`.** In `menuDir7.dxr`'s name table at index 264, sixteen entries
after `gStringa` at 248. A global variable with a typo in its name, compiled
into a commercial product, and **both spellings are in the table** — because
Lingo is late-bound and creates a new global for whatever you type, so the typo
did not fail, it just made a second variable that is always empty.

---

**`shoutdown`.** Same category, in `SLOT.DXR`.

---

**`framelable` sits immediately after `frameLabel`** in `menuDir7.dxr` — index
268 and 269. Three typo'd identifiers survive in the shipped name tables.

---

**`883.exe`'s Lingo names `alertHook`.** The projector installs an alert handler
before doing anything else, which is what you do when you expect the QuickTime
check to fail on somebody's machine.

---

**`null.swf` is 29 bytes and it is legal.** Declared length 29, actual length
29, three tags, one frame, and a stage identical to the ten real banners.

---

**Ten Flash banners contain 367 `DoAction` blocks between them**, from 24 in
`7.swf` to 61 in `10.swf`. `null.swf` contains none.

---

**Three of the ten banners run at 10 fps and seven at 12**, and all three of the
10 fps ones were written in the same two seconds of the final build.

---

**The four surviving 12 fps banners were written between 03:04 and 06:35 in the
morning**, at roughly 80-minute intervals, in the order 7, 10, 6, 4 — which is
not the order of their names.

---

**`monAzz`, `monGia`, `monVer` are 3.60 seconds each, to the hundredth**, and
were written 26 and 32 seconds apart. Three renders of one thing in blue, yellow
and green.

---

**Nineteen movies, and not one of them is a QuickTime VR panorama**, despite
sixty QTVR names and three diagnostic dialogs in `menuDir7.dxr`'s scripts.

---

**The QuickTime VR error message in `menuDir7.dxr` refers the user to "the next
section: 'Display'".** There is no section called Display on this disc. It is
Apple's sample-movie text, shipped verbatim.

---

**`883d.exe` asks for 30 MB of free disk space** and is 3.8 MB. The other 26 MB
is the Activeworlds client, its eleven language files, and a pre-populated art
cache.

---

**Eleven `.awm` language files ship and one of them is called `Copy of
Italiano.awm`.**

---

**`comemai.wav`.** One of four sounds in the world's art cache, named for a song
from 1993 that is not on this album.

---

**The world's property cache is called `city`**, and it is the only
`cache\property\` directory in the manifest.

---

**`avatars\4.rwx`.** One avatar model, numbered four.

---

**Twenty-nine avatar animations, fourteen with Italian names.** Six of the
fourteen are idle states: `attesa`, `attesa1`, `attesa2`, `attesa3`,
`fineattesa`, `fineattesa1`.

---

**`incudine.wav`** — an anvil — in a chat world for an Italian pop group.

---

**The two `.awb` files in `cache\art\misc` are keyed to a CNN video-grab
directory on a bare IP address and to a satellite-image directory at the
University of Nottingham**, and shipped in Italian record shops in October 1999.

---

**`Uninstall.exe` and `Upgrade.exe` both ship.** Somebody expected there to be a
version two.

---

**`PATCHW32.DLL`** ships with them, which is the shape of a client that expected
to be patched over the wire.

---

**`TELEPORT.TXT`, `CONTACTS.TXT`, `TELEGRAM.DAT` and `TELEGRAM.IDX` are all in
the manifest.** Their contents are in the compressed payload and unread here.
The installer lays down the files for a social life that had not happened yet.

---

**Neither the record label nor the album's title appears anywhere on this disc.**
Not in `LEGGIMI.TXT`, not in `SUB_INFO.en` (whose album field says *Viaggio al
centro del Mondo*), not in any binary, not in any Director literal. The disc
carries the artist — `883`, eleven times in `SUB_INFO.en` — and the CD-ROM's own
title, and nothing else.
