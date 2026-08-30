# 07 — Twenty-four sectors that still know where they were

```
$ python tools/cdxa.py 883/PICTURES/JACKET01.00A 883/PICTURES/JACKET01.00L 883/PICTURES/JACKET01.00P
$ python tools/cdxa.py 883/PICTURES/JACKET01.00* --map
$ python tools/cdxa.py 883/PICTURES/JACKET01.00A --extract _work/cdxa/A.mpg
$ python tools/mpeg1.py _work/cdxa/A.mpg
$ python tools/jpeg.py 883/PICTURES/JACKET01.00J
```
Saved: [notes/cdxa-pictures.txt](../notes/cdxa-pictures.txt),
[notes/cdxa-map.txt](../notes/cdxa-map.txt),
[notes/mpeg-pictures.txt](../notes/mpeg-pictures.txt),
[notes/jpeg.txt](../notes/jpeg.txt).

[Chapter 01](01-what-this-cannot-see.md) says this repository has no disc
geometry. That is true of 141 files out of 142, and this chapter is about the
exception, which is the best thing the copy failed to destroy.

## Four files, one picture, two containers

```
PICTURES/JACKET01.00A     16,508 bytes
PICTURES/JACKET01.00J    123,673 bytes
PICTURES/JACKET01.00L     32,972 bytes
PICTURES/JACKET01.00P      7,100 bytes
```

`.00J` is a plain JFIF. The other three begin `RIFF....CDXA`.

`RIFF/CDXA` is a container Microsoft defined so that Mode 2 Form 2 CD sectors
could be handed around as an ordinary file: a 44-byte RIFF header, and then the
sectors **raw and complete**. Not the 2,048 bytes of user data an ISO reader
would hand you, and not the 2,336 bytes of a Form 2 payload plus subheader —
the whole **2,352-byte sector**, sync pattern and address header included.

```
sectors of 2352 : 7, remainder 0
sync patterns   : 7 of 7 correct
mode bytes      : 0x02
subheader dup   : 7 of 7 match (the spec requires the copy)
```

Seven sectors in `.00A`, fourteen in `.00L`, three in `.00P`. Twenty-four
sectors, every one of them length-exact, every sync pattern correct, and every
8-byte XA subheader present twice and identical — which the standard requires
as its own error check and which is therefore twenty-four independent
confirmations that these are real sectors and not something shaped like them.

## Where they were

The 4-byte header after each sync pattern is the sector's **absolute address on
the disc it was read from**, in BCD minutes, seconds and frames.

```
$ python tools/cdxa.py 883/PICTURES/JACKET01.00A 883/PICTURES/JACKET01.00L 883/PICTURES/JACKET01.00P --map

LBA       MSF        file                     sector # within file
204602    45:30:02   JACKET01.00A             0
204603    45:30:03   JACKET01.00A             1
   ...
204608    45:30:08   JACKET01.00A             6
204609    45:30:09   JACKET01.00L             0
   ...
204622    45:30:22   JACKET01.00L             13
204623    45:30:23   JACKET01.00P             0
204624    45:30:24   JACKET01.00P             1
204625    45:30:25   JACKET01.00P             2

sectors mapped : 24
LBA range      : 204602 .. 204625  (span 24)
```

**Twenty-four contiguous, ascending sectors, LBA 204,602 to 204,625, in file
order A → L → P.** No gaps, no repeats, no re-ordering. The three files were
written to the master consecutively in that order, and they were read back off
a disc — because a sector address is not something an authoring tool invents,
it is something a drive reports.

So this repository does, after all, know the physical position of three of its
142 files. It knows it for exactly 56,448 bytes out of 222,271,591, which is
0.025 % of the material, and it is the only 0.025 % there is.

## What that says about the disc it came from

MSF `45:30:02` is 45 minutes, 30 seconds and 2 frames into the disc. **The data
session's `PICTURES/` directory sits 45½ minutes in**, and everything before it
is the first session plus the gap between sessions.

On a CD Extra the first session is the audio. Ten tracks, a lead-out, a
session gap, a second lead-in, and then the data track. So the ten songs of
*Grazie mille*, plus the standard multi-session overhead, occupy the first
204,602 sectors of this disc.

That is a statement about the audio session, derived entirely from a file in
the data session, on material that contains no audio session at all. It is the
closest this repository gets to the half of the disc it does not have.

**It is a bound, not a measurement, and the direction matters.** These are not
necessarily the first files in the data track — an ISO 9660 layout puts
directory records and often the volume descriptors before the file data, so the
data track starts *somewhere at or before* LBA 204,602. So: the audio session
plus its overhead is **at most** 45:30, and probably slightly less. Nothing here
gives the track boundaries, the individual durations, the pre-gaps, or the TOC.
Only the disc gives those, and [01](01-what-this-cannot-see.md) says so.

## What is inside the sectors

The XA subheaders say what the sectors were for:

```
distinct subheaders:
    file=1  channel=1  submode=0x62 RT|FORM2|VIDEO   coding=0x2F  x5
    file=1  channel=1  submode=0x62 RT|FORM2|VIDEO   coding=0x0F  x1
    file=1  channel=1  submode=0xE3 EOF|RT|FORM2|VIDEO|EOR  coding=0x2F  x1
```

Real-time, Form 2, video. Every file's last sector sets EOF and EOR, which is
what a correctly built XA file looks like.

Form 2 trades error correction for capacity: 2,324 bytes of payload per sector
instead of 2,048. Extracting and concatenating them:

```
$ python tools/mpeg1.py _work/cdxa/A.mpg
-- container
   packs                       7
   bytes not at a start code   0
   ISO 11172 end code          True
   mux rate                    3528 x 50 = 176400 byte/s = 1411200 bit/s
   pack spacing                2324 bytes (x6)
-- stream 0xE1  video  13544 bytes, 6 packets
   352x288  aspect code 8 (4:3, 625 line)  25.000 fps
   pictures 1   I 1 (100.00 %)
```

**MPEG-1 system streams, one intra-coded picture each.** Not JPEG — I predicted
at least two of the three would hold a JFIF marker and none of them do.

| file | sectors | resolution | video bytes |
|---|---:|---|---:|
| `JACKET01.00P` | 3 | **176 × 144** | 3,646 |
| `JACKET01.00A` | 7 | **352 × 288** | 13,544 |
| `JACKET01.00L` | 14 | **704 × 576** | 29,208 |
| `JACKET01.00J` | — | **800 × 600** | 123,673 (JFIF) |

The three MPEG stills are a clean **1 : 2 : 4** ladder — QCIF, CIF, 4CIF — all
25 fps, all aspect code 8 (4:3, 625-line), all PAL geometry. One image, three
resolutions, so that a player of any capability could show the sleeve.

The mux rate is 176,400 byte/s = 1,411,200 bit/s, which is CD audio's exact
bit rate. Pack spacing is 2,324 bytes, which is the Form 2 payload size. The
whole thing is built to be streamed off a CD at 1× and nothing else.

Each stream declares itself finished with an ISO 11172 end code, each has
exactly one GOP with exactly one I-frame, and each sets the GOP's
`broken_link` flag — which is meaningless for a single still and is simply what
the encoder wrote.

The JPEG is the odd one out: 800 × 600 is not in the ladder, it is 4:3 SVGA,
and it is the only one a computer would show. The three MPEGs are for the disc.

## The extension letters

The four files differ only in the last character: `P`, `A`, `L`, `J`.
Measured, on this one disc, they map to:

```
.00P    176 x 144   MPEG-1
.00A    352 x 288   MPEG-1
.00L    704 x 576   MPEG-1
.00J    800 x 600   JFIF
```

Size order P < A < L, and J for JPEG. That is a one-sample observation about a
naming convention, not a reading of the Blue Book specification, which this
repository does not have. It is stated as what these four files are, and
nothing more.

## The tool that was supposed not to apply

The briefing listed `rawsect.py` among the tools that could not be used, with a
note to look before declaring it dead. It was right to. `rawsect.py` itself
still does not apply — it wants an image — but the *question* it exists to ask
turned out to have an answer, in three files, and `cdxa.py` was written to ask
it. Twenty-four sectors is not a disc. It is twenty-four more than this
repository expected to have.
