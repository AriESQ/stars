# TurVJ

A real-time VJ app for the **Anbernic RG35XX Plus**, a pocket retro game
console. The show goes out over HDMI, the interface stays on the handheld's own
640x480 screen, and you play it with the built-in buttons, a MIDI controller or
a web page on your phone. It runs on battery.

**Video:** <https://youtu.be/5UAKV1isMfY>

[![TurVJ on the RG35XX Plus: watch the video](docs/img/turvj.jpg)](https://youtu.be/5UAKV1isMfY)

## What it does

- 4 layers with 10 blend modes, a crossfader and 12 kinds of transition
- **HAP** and **Resolume DXV 3** clips decoded on the GPU, straight from the SD card
- 70 shader generators and 48 shader effects in real time; your own GLSL files are picked up while it runs
- live camera input from a USB webcam
- beat slicer, tap tempo, BPM sync
- output mapping: corner pin, crop and mask, and a forced video mode per monitor
- shows with cue lists that play themselves
- three ways to play it: the console's buttons, a MIDI controller (Akai APC mini mk1 preset with LED feedback, MIDI learn for anything else), or a web remote in any browser

## Pictures

The panel on the handheld's own screen, with the demo show loaded:

![The TurVJ panel: four layers, the clip grid, master and slicer](docs/img/panel.png)

| | |
|---|---|
| ![Effects on a clip, the panel in hand](docs/img/effects.jpg) | ![On the table next to a MIDI controller](docs/img/on-the-table.jpg) |
| ![Live camera through the edge effect](docs/img/camera-edge.jpg) | ![Live camera, posterised](docs/img/camera-rgb.jpg) |
| ![The output with the tile effect](docs/img/fx-tiles.jpg) | ![The output with the hexagon mosaic](docs/img/fx-hex.jpg) |
| ![The output with the LED panel effect](docs/img/fx-led.jpg) | ![The output with the halftone effect](docs/img/fx-halftone.jpg) |
| ![Before mapping: the picture spills over the door](docs/img/mapping-before.jpg) | ![The corner pin grid](docs/img/mapping-pin.jpg) |
| ![After mapping, crop and mask: the picture sits in the window of the door](docs/img/mapping-after.jpg) | ![The web remote in a browser (demo mode)](docs/img/web-remote.png) |

The photos are frames from the video, shot off the device. The panel in them
is the earlier Czech version; the app in this repository is in English.

## Get it running

You need an Anbernic RG35XX Plus, a microSD card (8 GB or larger) and a
mini-HDMI cable.

**The quick way:** flash the ready-made SD card image from the
[Releases](../../releases) page. It is [Handtop](https://github.com/junsulee119/handtop)
with TurVJ, the camera driver and a set of public-domain demo clips already
installed. Put the card in the left slot (TF1), plug in HDMI, switch on and tap
the TurVJ icon.

**On a Handtop card you already have:** see [docs/INSTALL.md](docs/INSTALL.md).

Then read the [quick start](docs/QUICKSTART.md): five minutes from the first
clip to a mapped output.

## What it runs on

TurVJ runs on [Handtop](https://github.com/junsulee119/handtop), a Debian
desktop for the RG35XX H by junsulee119 (Debian 13 arm64, labwc, Mesa/Panfrost
on a Mali-G31, with the kernel and firmware of
[ROCKNIX](https://github.com/ROCKNIX/distribution)). Handtop officially
supports the RG35XX H; the image here carries the RG35XX Plus device trees from
ROCKNIX. TurVJ itself was developed and tested on the **Plus** only. The H has
the same chip and should work, but nobody has tried it yet.

It is a plain Wayland + OpenGL ES 3 program, so it also builds on any Linux
desktop for development.

## How it was made

The code was written by an AI (Claude), directed and tested by a VJ on the real
hardware. The design, the feature set and every decision about how it should
play are human; the typing is not. Measurements, decisions and dead ends are in
[docs/DESIGN.md](docs/DESIGN.md) and [CHANGELOG.md](CHANGELOG.md).

## Documentation

| | |
|---|---|
| [docs/INSTALL.md](docs/INSTALL.md) | the SD card image, installing on Handtop, the camera driver, updating |
| [docs/QUICKSTART.md](docs/QUICKSTART.md) | first steps on the device |
| [docs/WEB.md](docs/WEB.md) | the web remote and its HTTP interface |
| [docs/MIDI.md](docs/MIDI.md) | controllers, the APC mini layout, MIDI learn |
| [docs/CAMERA.md](docs/CAMERA.md) | USB camera as a live input |
| [docs/SHADERS.md](docs/SHADERS.md) | writing your own generators and effects |
| [docs/DESIGN.md](docs/DESIGN.md) | how it works inside, and why |
| [docs/KNOWN_ISSUES.md](docs/KNOWN_ISSUES.md) | known faults and limits of this version |
| [tools/convert/README.md](tools/convert/README.md) | converting your videos to HAP on Windows |

The rest of this page is the reference manual.

## Clips

- Best: **HAP** (`.mov`), 960x540. The GPU decodes it; the CPU does almost
  nothing. Make one with FFmpeg:
  `ffmpeg -i in.mp4 -vf scale=960:540 -an -c:v hap out.mov`
- Just as good: **Resolume DXV 3** in normal quality, with or without alpha.
  The clips made for Resolume play as they are, on the same GPU path (three
  960x540 layers cost the same as three HAP layers). Mind the size: a 1920x1080
  DXV clip is 13-21 MB/s, about all the card can deliver for one layer.
  DXV 3 in high quality and old DXV 2 clips play too, but on the CPU.
- Also plays: anything FFmpeg decodes (MJPEG, MPEG-4, H.264, ProRes ...), on the
  CPU. Fine for one or two clips, too slow for three 720p H.264 layers.
- Hap Q Alpha, Hap R (BC7) and Hap HDR are not supported.

On Windows, drop files or a folder on `tools/convert/turvj-convert.bat`: it
makes HAP clips and thumbnails (see `tools/convert/README.md`).

Clips are read from `/mnt/games/TurVJ/clips` (TurVJ's own folder on the games
card; the launcher creates it) or, if that card is absent, from `~/TurVJ/clips`.
Change with `--clips DIR`.

## Shaders

Generators and effects are text files in `shaders/sources` and
`shaders/effects`; your own go to `~/TurVJ/shaders/...` on the device and are
picked up while TurVJ runs. How to write one: [docs/SHADERS.md](docs/SHADERS.md).

## Controls

The panel shows, top to bottom: output preview and master section, the four
layers (top layer first) with their strip and eight slots, a row that triggers
whole columns, and the parameters of whatever is under the cursor.

The grid is 8 to 32 columns wide. The panel has room for eight, and the view
scrolls sideways with the cursor (the column row says which part is on screen).
Put the cursor on the "+" cell after the last column in the column row and
press A to add a column; B on the column row removes the last column, if it is
empty (never below eight). Triggering a column makes it the whole
picture: layers with something in it start that, layers with nothing in it fade
out, so nothing of another column stays on air. A column that is empty in every
layer therefore fades everything to black, which is the pause between songs.

Each layer has its own transition between the clip that leaves and the one
that comes: its time (the "0.5s" cell, L1 / R1) and its kind (X on that cell):
crossfade, wipe sideways, wipe down, diagonal, iris, clock, blinds,
checkerboard, dissolve in grain, blocks, glitch, dip through black. A time
shown in colour means the kind is not the plain crossfade. The kinds add no
render pass: they are a mask in the pass that draws the layer anyway.

| Button | In the grid |
|---|---|
| D-pad | move the cursor |
| A | trigger the slot (an empty slot opens the browser); toggle an effect; on a layer's opacity: bypass; on the "+" cell: add a column |
| A held on a note key of the beat slicer (1/1 .. 1/32, right of the preview) | the picture repeats a slice as long as that note until A is let go; left / right while holding A moves on to the next note; A on V1..V4 above the keys: whether the slicer covers that layer |
| B | stop the layer; on the column row: remove the last column if it is empty |
| X | choose the slot's content, or the effect of an effect cell; on a layer's opacity: crossfader side (none, A, B); on a layer's transition time: the kind of transition |
| Y | edit the parameters of the generator or effect under the cursor |
| X in the parameter editor of a text generator | the keyboard: D-pad key, A type, B delete, X space, L1 capitals, R1 accented letters, Y done |
| L1 / R1 | value down / up: layer opacity, master, crossfader, transition time |
| L2 / R2 | blend mode back / forward |
| Start | blackout on / off (works everywhere) |
| Select | freeze on / off (works everywhere) |
| Menu + X | tap tempo |
| Menu + Y | MIDI learn for what the cursor is on |
| Menu (pressed and released alone) | beat accents on / off (shaders then ignore the tempo) |
| Menu + Select | tempo back to 120 BPM |
| Menu + A | the Shows menu (below); the composition itself is autosaved |
| Menu + B | stop all layers |
| Menu + Start | quit |

Parameter editor: up/down choose, left/right change (L2/R2 big steps), A = back
to the default, B or Y = leave. A centre (two parameters, X and Y) is one row
with a small picture of the frame: A on it hands the D-pad over to the point,
which then moves over the output in all four directions; X puts it back in the
middle, A or B ends the moving. Browser: up/down, left/right = page, A = take,
B = cancel.

## Crossfader

The crossfader (right half of the top bar) moves the layers that stand on one of
its sides. A layer on side A is at full level from the left end of the
crossfader to the middle and fades out towards the right end; side B is the
mirror image. Layers on no side are not affected. On the pad, X on a layer's
opacity cell cycles none, A, B; the layer then shows "A" or "B" before its
percentage, in the crossfader's colour. The web page and MIDI set the sides too.

## Preview of a generator

While the parameters or the text of a generator that is not on air are being
edited, the top-left preview shows that generator (192x108, framed, labelled
PREVIEW) instead of the output, so you can set it up before it goes out.

## Corner pin of the output

"Output resolution" in the Menu + A menu lists the video modes the connected
display offers. Choosing one forces it for that monitor: TurVJ remembers it
(`~/TurVJ/output.mode`, one line per monitor) and sets it again at every start
and every time that monitor is plugged in, whatever the system picked. Other
monitors keep their own choice, since a mode that suits one may show nothing
on another; a monitor nothing was chosen for gets the line without a monitor
name if the file has one (older versions wrote only that), else the system's
mode. "System default" stops the forcing for the connected monitor.

"Output mapping" in the Menu + A menu squares the picture up on a wall or
screen the projector does not face straight on: L1/R1 choose a corner, the
D-pad moves it (Y switches between fine and coarse steps), A puts the corner
back, X twice puts all four back, B saves and leaves. While a corner is being
moved the output shows a grid with that corner marked in red. The pin is one
quad for the whole output (not per layer), costs no extra rendering pass, and
is kept in `~/TurVJ/output.warp`: it stays when another show is loaded.

"Output crop and mask" in the same menu sets two more things for the place,
each with one amount per edge of the picture. The crop ("crop") cuts that
much of the finished picture away and stretches what is left over the whole
output - for something at the edge of the picture that must not be seen. The
mask ("mask") blacks that much of the output out and leaves the picture its
size - for light that would fall beside the screen. L1/R1 choose one of the
eight edges, the D-pad moves the edge the way it points on the screen (Y:
fine or coarse steps), A puts the edge back, X twice puts all of them back, B
saves and leaves. While an edge is being moved the output shows the grid with
that edge marked in red. Both are applied before the corner pin, so a masked
edge stays on the edge of the pinned picture, and they are kept in
`~/TurVJ/output.frame`.

## Shows

A show is a composition with its cue list, saved under a name in
`~/TurVJ/shows/<name>.turvj`. Menu + A opens the Shows menu: save (under the
current name), save as (type the name on the on-screen keyboard, Y saves, an
empty name goes back), new empty show, and the list of saved shows. A on a saved
show loads it with a second press of A (what is on air fades out); X twice
deletes it; B leaves the menu. The composition you work on is still autosaved to
`~/TurVJ/session.turvj`, which is the working copy: changes reach the show's file
only when you save. The session remembers the name of the show it came from, and
the name is displayed in the top area of the panel. Shows cannot be managed from
the web interface yet.

## Web interface

Open `http://<ip-of-handheld>:8090/` in a browser on the same network and
enter the PIN shown in the header of the panel. The page controls everything
and has a "Show" section for programming cue lists that play themselves (the
cue list is saved with the show). See
[docs/WEB.md](docs/WEB.md).

## MIDI

Controllers are picked up automatically through the ALSA sequencer. The Akai
APC mini mk1 has a built-in layout with LED feedback; anything else can be
bound with MIDI learn. See [docs/MIDI.md](docs/MIDI.md).

A webcam and a bus-powered controller such as the APC mini need a **powered
USB hub**: the handheld's USB-C port does not supply enough power for them.

## Build

On the device, or on any Debian/Ubuntu machine:

```
sudo apt install build-essential pkg-config libsdl2-dev libgles-dev libegl-dev \
  libavformat-dev libavcodec-dev libavdevice-dev libavutil-dev libswscale-dev \n  libfreetype-dev libasound2-dev
make            # build/turvj
make test       # unit tests
make check      # warning-free build + tests + cppcheck + clang-format
make install    # device: /opt/turvj, /usr/local/bin/turvj, desktop icon
```

From the Windows PC the tree is copied to the handheld and built there:

```
sh tools/deploy.sh <ip-of-handheld> all test
```

## Running

Tap the **TurVJ** icon on the handtop desktop, or `turvj` in a terminal. The
launcher goes through `gamepad-direct`, so the buttons reach TurVJ; when it
exits, the desktop's own controls come back. Log: `~/.cache/turvj.log`.

Useful while developing: `--windowed`, `--profile` (where the frame time goes),
`--novsync` (real cost per frame), `--frames N --dump PREFIX` (screenshots),
`--comp examples/demo.turvj --trigger 1,1 --trigger 2,1` (a layered composition).

## License

TurVJ is free software: you can redistribute it and/or modify it under the
terms of the GNU General Public License, version 3 or (at your option) any
later version. See [LICENSE](LICENSE). It comes with no warranty.

Copyright (C) 2026 Jan Turek.

The SD card image contains Handtop (MIT), Debian and the ROCKNIX kernel, each
under its own license; see [ACKNOWLEDGEMENTS.md](ACKNOWLEDGEMENTS.md). The text of
Handtop's license is in [licenses/Handtop-MIT.txt](licenses/Handtop-MIT.txt).
