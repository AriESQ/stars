<div align="center">

<img src="readme-assets/tt-beamer-logo.svg" width="96" height="96" alt="TableTop Beamer logo" />

# TableTop Beamer

<p>
  <a href="https://buymeacoffee.com/mcfredward">
    <img src="https://img.shields.io/badge/Buy%20me%20a%20coffee-ffdd00.svg?logo=buymeacoffee&amp;logoColor=black" alt="Buy me a coffee" />
  </a>
</p>

**Atmospheric projection mapping for tabletop board games.**

A short-throw ceiling projector beams animations onto your board — alarms, lights,
intruders, space backdrops — and you trigger them from your phone, room by
room, in real time. In Nemesis and Nemesis: Lockdown, a board camera can also
align the projection, trigger effects from the state of the physical game, and
optionally power an AI-controlled Xeno Player.

[![License: GPL v3](https://img.shields.io/badge/License-GPL_v3-blue.svg)](LICENCE)
[![Platform](https://img.shields.io/badge/platform-Linux%20%7C%20Windows%20%7C%20RPi-orange.svg)](#requirements)
[![Node.js](https://img.shields.io/badge/Node.js-22%20LTS-339933?logo=node.js&logoColor=white)](https://nodejs.org/)
[![Version](https://img.shields.io/badge/version-2.2.1-7c3aed.svg)](CHANGELOG.md)

[Board camera](#board-camera) · [AI Xeno Player](#ai-xeno-player-optional) · [Quick start](#quick-start) · [Training and contributions](docs/BOARD-VISION.md)

<br>

<img src="readme-assets/tt-beamer-readme.png" width="760" alt="TableTop Beamer setup showing the USB camera and projector connected to the Raspberry Pi. The Pi sends camera frames to the PC for detection and auto calibration, and the PC streams rendered effects back to the Pi." />

</div>

> [!NOTE]
> Hobby project, not a perfectly polished product. AI was
> used heavily during development. Bugs exist 🕷️ — suggestions and PRs welcome.

---

## What is it?

TableTop Beamer turns a ceiling-mounted short-throw projector into an
interactive atmosphere layer for board games. You define <b>rooms</b>
(polygons painted onto the board), assign <b>animations</b> (alarms,
fires, scanners, intruders, MP4 loops…), group rooms into <b>clusters</b>,
and trigger everything from your phone during play.

<p align="center">
  <img
    src="readme-assets/example_board.gif"
    width="250"
    alt="TableTop Beamer overview"
  />
  <img
    src="readme-assets/example_board_frostpunk.gif"
    width="250"
    alt="TableTop Beamer overview"
  />
</p>

Two browsers run side-by-side:

- **Control dashboard** (`/`) — on your phone or tablet. Tap rooms to fire
  effects, manage what's running, alter speed/opacity/sound on the fly.
  <div align="center">
  <img src="./readme-assets/tab_animations.gif" width="" />
  </div>
- **Output view** (`/output`) — fullscreen on a Raspberry Pi connected to the
  projector. No UI, just the rendered animations warped to fit your physical
  board.
  <div align="center">
  <img src="./readme-assets/output_mode.gif" width="" />
  </div>

Both browsers stay in sync through the server: a change made on one client
appears on every other within a frame. Multiple controllers can be connected
at once.

---

## Board camera

A USB camera on the Raspberry Pi sends images to the TT-Beamer PC for local processing.

> [!IMPORTANT]
> **All current Nemesis training images come from my setup**, including my
> table, camera angle, lighting, and projector. The recognition model may miss
> or misclassify more pieces on other setups. Images from your table can help
> improve recognition across different setups.
> [How to contribute your own camera images](docs/BOARD-VISION.md#submit-labeled-camera-scenes)

- **Auto calibrate.** The camera watches a series of projected patterns while TT-Beamer aligns the projection to the board. The result is saved as `autocalibrated` and activated immediately. Clear the board before calibrating.
- **Camera effects on Nemesis & Nemesis: Lockdown (Boards A & B).** The 24-class local EdgeCrafter detector reads miniatures, tokens, damage cubes, Lockdown power slots, the moving Elevator, and the round / time / self-destruct tracks. Fire, malfunction, power, alert, and ship-wide finale sequences can all respond automatically. In the animation editor, each count condition can be scoped to **Anywhere on board**, the board's **Time Track only** (configured via `cameraTracks`), or **Selected rooms / zones only**.
- **Game observations.** On the TT-Beamer PC, open the dashboard via `localhost` to switch between the live image and labeled detections. Zoom in, filter the bounding boxes by class, and inspect the track readings and observed effects.

![Game observations showing miniatures and tokens on a real Nemesis table and the round counter at 9, 1, and 0](readme-assets/camera-recognition.gif)

*Three recorded sequences from a real Nemesis table, with model detections under active projection and both track readings in the sidebar.*

---

## Highlights

- 📐 **Automatic projection calibration.** TT-Beamer uses the board camera and
  projected test patterns to align the projection to the board. It fine-tunes
  the fit against the printed room outlines, then saves and applies the new
  calibration profile. Tested on Nemesis (A & B) and Nemesis: Lockdown (A & B).
  <div align="center">
  <img src="readme-assets/auto-calibration.gif" width="320" alt="Nemesis auto-calibration recording cutting from projected measurement points to the illuminated room outlines" />
  </div>
- 📦 **Pre-shipped boards.** `Nemesis` (both base-game boards) and `Nemesis
  Lockdown` (both boards) & `Frostpunk the board game` are included with hand-crafted polygons and a starter
  animation library. Both Lockdown sides have high-resolution artwork aligned
  to the printed boards, with editable Outside areas for the exposed terrain.
  [Lockdown A board reference](https://awakenrealms.com/images/download/Nemesis_Lockdown/DE/DE_Nemesis_LD_Rulebook_280x280mm_bleed3mm-32-pages.pdf#page=4)
  [Lockdown B board reference](https://www.nemesisgames.eu/documents/lockdown/Rulebook.pdf#page=31)
- 🎯 **In-browser projection mapping.** A WebGL-accelerated mesh-warp grid you
  drag, rotate, and scale until the projection sits perfectly on the physical
  board. Profiles are saved per-board on the server. Corner scale handles stay
  reachable even at extreme zoom (they clamp into the viewport rather than
  disappearing off-screen).
  <div align="center">
  <img src="./readme-assets/align_mode.gif" width="75%" />
  </div>
- 📱 **Mobile-first control UI.** Designed for one-thumb operation during a game.
- 🪐 **Animation editor.** Built-in coded effects, plus your own GIF / MP4 /
  audio uploads. Per-scope library (Room / Inside / Outside) with drag-and-drop reorder.
  The same coded-effect catalog is offered in every scope.
  <div align="center">
  <img src="./readme-assets/edit_animations.gif" width="75%" />
  </div>
- ❄️ **Rich coded effects.** Decode-free, resolution-independent effects that
  never hitch like a video: **Snow** — with a menacing, gusting **Snowstorm**
  blizzard mode and density / speed / mean-flake-size controls — plus
  **City Workers** (lantern-carrying figures, configurable count, size, and
  stronger-lighting mode), **Heat**, scanners, alarms, hull-flicker, solid
  colour, and parallax space.
- 🎚️ **Fade & live editing.** Fade-in / fade-out for any animation, and live
  editing of a running coded effect's settings straight from the Active
  Animations list — tweak it on the fly, then keep it as the new default.
- 🎬 **Per-animation playback modes.** Each GIF or MP4 can be set to loop,
  play-once-disappear, play-then-freeze, or boomerang. Freeze mode supports
  re-trigger to reverse: tap again and the animation plays backward, freezing
  at the first frame or disappearing. An initial direction control lets you
  start any animation in reverse. Works on room, inside, and outside scopes,
  for single rooms and clusters, on dashboard and `/output/` alike. Re-triggering
  flips direction mid-play — no need to wait for the freeze.
- 🧩 **Rooms, play areas, clusters.** Paint any polygonal region. Group rooms
  so one tap fires across many at once.
  <div align="center">
  <img src="./readme-assets/edit_polygons.gif" width="75%" />
  </div>
- 🔊 **Per-animation sounds & dynamic Ambience** with loop and volume controls,
  a global master volume, and configurable **Ambience** (including camera-driven
  distant alien shrieks on Nemesis boards). Nemesis announcements are available
  in German and English.
- 🛗 **Movable projection objects.** Drag pieces like the Lockdown Elevator on
  the dashboard or let the board camera follow them live on the table.
- 💾 **Self-contained board packages.** Export everything as a single `.zip`;
  re-import on another machine, nothing else required.
- 🥧 **Raspberry Pi management & Server-Side Rendering.** Pair and launch `/output/`
  fullscreen over SSH from **Projection → Pi output** (including **Refresh browser**
  and **Restart Pi**), with verified one-click GitHub release updates. Adaptive
  video quality (default on) automatically downswitches playing MP4 instances to
  a 480p proxy under sustained frame-drop pressure, with position-preserving
  mid-play swaps, and recovers to full resolution once load drops.

---

## AI Xeno Player *(optional)*

> [!NOTE]
> **100% optional and off by default.** Prefer classic tabletop Nemesis? Leave the **AI Xeno Player** switch off — or hide the option completely under **Settings → AI** (activating the AI requires a connected board camera).

For **Nemesis** and **Nemesis: Lockdown** (Boards A & B, when playing with normal Intruders), TT-Beamer includes an optional AI module that plays the official *Xeno Player* variant (Rulebook p. 27) right on your table:

<div align="center">
  <img src="readme-assets/ai-xeno-player.gif" width="576" alt="Live tabletop demo of the AI Xeno Player: dropping a red cube triggers a projected board scan, the AI highlights Intruder movement and special-effect targets directly on the Nemesis Lockdown board, and scans physical Event cards laid on the table" />
</div>

*Live tabletop play on Nemesis: Lockdown — dropping a red cube triggers a full-board camera scan, the AI projects its chosen card and highlights Intruder moves/targets directly on the board, and reads physical Event cards laid onto the projected scanner slots.*

- **Live board awareness & persistent match memory.** Combines overhead camera photos with live piece detections, authentic Intruder/Event card decks, and a continuous stateful CLI session across the entire game to plan legal moves, attacks, and ambushes across three playstyles (*Ruthless*, *Tactical*, *Cinematic Horror*).
- **Beamed Xeno Hive HUD & board highlights.** Drag and scale the HUD directly on the dashboard; it projects 1:1 alongside your physical board with public hand/discard counts, active card display, dimmed spotlight focus, and glowing room/corridor highlights (including Mars Surface Crossroads on Lockdown B).
- **Physical cube Trigger Pad & real-card scanner.** Drop a red cube onto the calibrated pad to start the AI turn (or disable the pad to run purely via dashboard buttons). When a card calls for Event/Attack choices, lay the physical cards on the projected slots so the camera scans and matches them automatically.
- **Bring your own AI subscription or API key.** A built-in 3-step setup wizard in **Settings → AI** automatically installs and connects **Google Antigravity**, **Claude Code**, or **OpenAI Codex** subscriptions — or runs your **Anthropic**, **OpenAI**, or **Google Gemini** API key through its official stateful CLI (`claude`, `codex`, or `gemini`) so sessions always preserve full game history.
- **Audio, optional neural voice narration & table controls.** Includes sci-fi scanning/action SFX, optional on-the-fly voice narration (local GPU/CPU models like Qwen3-TTS, Chatterbox, Kokoro, Piper, or OpenAI/Gemini TTS — off by default), **Undo / Redo**, a collapsible **Chat with Xeno** panel for mid-game corrections, and saved session resume.

Full setup and gameplay guide: [**docs/USAGE.md — AI Xeno Player**](docs/USAGE.md#ai-xeno-player-optional).

---

## Requirements

| | |
|---|---|
| 🎥 **Projector** | Short-throw, DLP, ceiling-mounted |
| 🖥️ **Output device** | Raspberry Pi 4/5 (or any Linux mini PC) connected to the projector |
| 🌐 **Server** | Any 64-bit Linux (Debian/Ubuntu) or Windows 10/11 machine on the same LAN. A GPU is recommended if you use camera-driven effects. |
| 📱 **Controller** | Phone / tablet / desktop with a modern browser |
| 📷 **Board camera (optional)** | USB camera with 4K (3840 × 2160) resolution or higher, connected to the Raspberry Pi for auto calibration and camera-driven effects. Position it so the whole board is visible. |

**Reference setup** I use: BenQ TH671ST projector, ONKRON ceiling holder,
Raspberry Pi 5 (8 GB), and an SVPRO IMX678 4K USB camera
(`SV-USB4KCAM678U3-IB(5-50B)`) with a 5–50 mm CS-mount lens.

<p align="center">
  <img src="readme-assets/projector-camera-setup.jpg" width="320" alt="Ceiling-mounted BenQ short-throw projector with a USB board camera on an adjustable arm" />
  <br />
  <em>The short-throw projector and board camera in the reference setup.</em>
</p>

---

## Quick start

[Download the latest release](https://github.com/McFredward/TableTop-Beamer/releases/latest) or clone the repository.

```bash
git clone https://github.com/McFredward/TableTop-Beamer
cd TableTop-Beamer
./start.sh             # Linux
# Windows: double-click start.bat in File Explorer
```

The launcher downloads a portable Node 22, installs system deps (with one
`sudo`/UAC prompt), runs `npm ci`, boots the server, and opens the dashboard.

The console prints the LAN URLs to open from your phone + Pi:

```
TT-Beamer is running.
  Dashboard (open on phone/tablet):  http://192.168.x.x:4173/
  Output view (open on the Pi):      http://192.168.x.x:4173/output/
```

For camera setup, connect the Pi to the projector and USB camera. Open
**Projection → Pi output** on the server PC. Pair a Pi with SSH enabled from the dialog, or use **Manual setup
command** and run the command in the Pi desktop terminal. The starter opens the
projection fullscreen and installs **TT-Beamer Output** in the Pi's application
menu. Clear the board, choose **Projection → Auto calibrate**, then turn on
**Camera effects**.

Full walkthrough, manual setup, and troubleshooting: [**docs/INSTALL.md**](docs/INSTALL.md).

---

## Documentation

| | |
|---|---|
| 📘 [**INSTALL.md**](docs/INSTALL.md) | Click-and-run launcher, manual / dev setup, troubleshooting |
| 📗 [**USAGE.md**](docs/USAGE.md) | Aligning the projection, dashboard + settings reference, animation editor, camera event regions, AI Xeno Player, boards, export/import, data layout |
| 🛠️ [**UTILITIES.md**](docs/UTILITIES.md) | Optional helper scripts — hardware-level `xrandr` cropping, seamless video looping |
| 📷 [**BOARD-VISION.md**](docs/BOARD-VISION.md) | Optional EdgeCrafter fine-tuning and how to submit labeled camera scenes as a pull request |

[Nemesis camera dataset on Hugging Face](https://huggingface.co/datasets/McFredward/tt-beamer-nemesis-board-vision)

---

## Performance tips

- **Keep `/output/` in the foreground** on the projector Pi. Chromium throttles
  background tabs, which causes spurious "lost connection" cycles. Fullscreen-kiosk
  mode on the projector display avoids this entirely.
- **Default stream settings** (H.264, 1080p, 30 fps source / 60 fps stream
  cap, 16 Mbit/s) are tuned for a Pi 5 + a 1080p projector on a quiet LAN.
  In Settings → System (Server Side Rendering) you can set the **codec mode**
  (Board-specific / Force H.264 / Force VP9), pick a content-hint (detail /
  motion / auto), and step the bitrate up to Maximum (30 Mbit) or down to Low
  (3 Mbit) if you see jitter. The codec is **per board** in Board-specific
  mode (Settings → Board) — Nemesis boards default to VP9, Frostpunk to H.264.
  **Keep boards on H.264 unless your server has a hardware VP9 encoder** —
  software VP9 only sustains ~15 fps at 1080p and makes fast effects (e.g. the
  Snow blizzard) stutter on `/output/`; H.264 reaches the full ~30 fps. Use
  **Force H.264** to override every board at once.
- **Adaptive video quality** — when multiple play-then-freeze MP4 rooms are
  active simultaneously, the runtime automatically downswitches to 480p proxy
  variants under frame-drop pressure. The toggle is in Settings → System
  ("Adaptive video quality (auto 480p on frame drops)") and is on by default. You can disable it if you
  prefer consistent full resolution regardless of load.
- **Dashboard preview budget** — in **Settings → System → Dashboard preview**,
  cap the operator dashboard preview frame rate and resolution to reduce CPU/GPU
  load on the controller without affecting the projector output.

---

## Known issues

- **Camera recognition can miss or misclassify pieces**, especially when they are
  partly hidden or washed out by projector light. In one replay test, the round
  counter was read correctly in 327 of 350 recorded camera frames.
- Mediasoup ships **no prebuilt worker for ARM64 Windows** — the click-and-run
  launcher bails fast on ARM64 Windows with a clear message. AMD64
  (Intel/AMD 64-bit) is fully supported.

---

## Roadmap

- More pre-shipped boards: `Twilight Imperium IV`, `This War of Mine`, …
- Per-cluster live editor (long-press a cluster pad to open it).

---
---

If you want to fork or extend, the full architecture + decision history is
documented under `.planning/phases/`. Open a
[GitHub issue](https://github.com/McFredward/TableTop-Beamer/issues) for
suggestions, or reach me as **McFredward** on Discord.

[GNU General Public License v3.0](LICENCE)
