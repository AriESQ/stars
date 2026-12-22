<p align="center">
  <img width="500" src="app/assets/logo.svg" alt="OpenSnout">
  <h3 align="center">Open-source Bluetooth Low Energy sniffer and analyzer</h3>
  <p align="center">
    <img alt="license" src="https://img.shields.io/badge/license-Apache--2.0-blue">
    <img alt="Bluetooth LE" src="https://img.shields.io/badge/Bluetooth-LE%20Audio-blue">
    <img alt="macOS" src="https://img.shields.io/badge/macOS-blue">
    <img alt="Tauri" src="https://img.shields.io/badge/Tauri-blue">
    <img alt="MCP" src="https://img.shields.io/badge/MCP-blue">
  </p>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/screenshot-dark.png">
    <img src="docs/screenshot.png" alt="OpenSnout with its own live capture of an LE Audio broadcast">
  </picture>
</p>

## About

OpenSnout decodes Bluetooth LE traces and plays their LE Audio streams. It captures live with two low-cost ESP32-S31 boards, or opens Ellisys traces and Bluetooth LE `.pcap` files. BabbleSim simulations should open too, after conversion (not tested).

OpenSnout covers daily trace work on low-cost hardware, and you can extend it for your own protocols. It is **NOT** a professional sniffer and will not become one: see [how it compares](#how-it-compares-to-a-professional-sniffer).

## Features

- **Live capture** of all 40 channels at once with two ESP32-S31 boards, no channel hopping.
- **Decoding** of advertising, extended and periodic advertising, connections, LL control, L2CAP, ATT, GATT and SMP.
- **LE Audio:** BIG, BIS, CIS and ASCS. Plays LC3, LC3plus and LC3plus High-Resolution, and saves any stream as WAV.
- **Decryption** with an LTK or a broadcast code. OpenSnout derives the LTK itself from SMP debug-key pairings.
- **Timing view** with every packet on a time axis. Drag to measure, with snapping to packet edges.
- **Sharing:** a `.snout` file holds the packets and, optionally, the extensions and keys the trace needs. Also saves `.pcap` and a packet list as `.txt`.
- **MCP server** for AI agents such as Claude to open, analyze and capture traces.

## Hardware

Live capture uses two ESP32-S31 boards, one for each half of the band. Ours sit in a [3D-printed box](hardware/housing/README.md) with two Ethernet adapters and a USB hub. See [what it runs on](#what-it-runs-on) for the parts.

<p align="center">
  <img width="600" src="docs/sniffer.jpg" alt="The open sniffer box with two ESP32-S31 boards, in front of a laptop that runs a live capture in OpenSnout">
</p>

## Extensions

Every built-in protocol is an extension, and yours use the same interface. An extension can:

- decode your own PDUs, AD structures, LL control, L2CAP or ATT data,
- claim your own access addresses, CRC and whitening (live capture follows them too),
- add list items, **Details** fields and **Timing** lanes,
- decode vendor audio or bring your own audio codec,
- add its own kind of key, or find keys in the trace.

Write one in the app's **Extensions** window. Your code can stay private. Start from [`grptlk.js`](app/ext/grptlk.js) (vendor audio) or a built-in protocol in [`app/ext/builtin/`](app/ext/builtin/), and see [docs/extensions.md](docs/extensions.md) for the interface.

## What it reads

| Input | Status |
| --- | --- |
| OpenSnout trace (`.snout`) | Yes, with its extensions and keys |
| Ellisys `.btt` trace | Yes, without Ellisys software. OpenSnout uses the LTKs stored in the trace. |
| Ellisys CSV, XML and TXT exports | Yes, with fewer details than `.btt` |
| OpenSnout live capture (`.txt`) | Yes |
| BabbleSim simulation | Possible, not tested: convert the results with BabbleSim's `convert_results_to_ellisys` script, then open the output |
| `.pcap` / `.pcapng` with Bluetooth LE link type 256 | Yes |
| Frontline `.cfa`, Nordic nRF Sniffer (link type 272), HCI logs | Not yet |

## What it runs on

| Platform or hardware | Status |
| --- | --- |
| macOS on Apple silicon | Tested on a MacBook Pro with M3 Pro |
| Linux (x86-64) | |
| Windows (x86-64) | Tested on a ThinkPad P16 |
| ESP32-S31 Function-CoreBoard with [esp-sdr](https://github.com/ESPARGOS/esp-sdr) firmware | Live capture. One board per half of the band, gigabit Ethernet. |
| TP-Link UE306 USB Ethernet adapter ×2, RSHTECH RSH-ST07C USB hub | What we use to connect the boards. Optional: you can also connect the two boards straight to your computer. A 3D-printed [housing](hardware/housing/README.md) holds it all. |

> **Beta:** the hardware setup is at a very early stage. We tested live capture with two ESP32-S31 boards on a MacBook Pro with M3 Pro and a ThinkPad P16 with Windows. OpenSnout does not support Bluetooth Classic, Coded PHY in live capture or High Data Throughput (HDT) yet: see the [roadmap](#roadmap).

## How it compares to a professional sniffer

> **OpenSnout is NOT a replacement for a professional analyzer**, such as those from Ellisys or Teledyne LeCroy, and it will not become one.

With a strong signal, OpenSnout gets close. In a side-by-side test with an Ellisys analyzer, both received practically all packets of a nearby LE Audio broadcast. With weaker signals, the professional analyzer was clearly better.

Limits of OpenSnout:

- **A missing packet proves nothing.** With a weak signal, whole channels can go silent. Keep the device under test close to the boards.
- **Live capture shows CRC errors only where it hears the packet.** A damaged preamble or access address still hides a packet.
- **Signal levels are not calibrated.**

For qualification, range or coexistence tests, use a professional analyzer.

## Install

Download the installer for macOS (Apple silicon), Windows or Linux from [Releases](https://github.com/GatCode/OpenSnout/releases).

From version 0.1.3, OpenSnout tells you when there is a new version and installs it if you agree. It checks when it starts, or when you choose **Check for Updates…** in the menu.

On macOS, the first start is blocked because the app is not notarized by Apple. To allow it, open System Settings › Privacy & Security and click **Open Anyway**.

### Build the desktop app (macOS)

You need [Node.js](https://nodejs.org) 20 or newer, [Rust](https://rustup.rs) (stable) and the Xcode Command Line Tools (`xcode-select --install`).

```bash
npm install
```

```bash
npm run build
```

Start the app and drop a trace on its window:

```bash
open src-tauri/target/release/bundle/macos/OpenSnout.app
```

To connect the boards for live capture, follow [Live capture](docs/user-guide.md#live-capture-esp32-s31) in the user guide.

If the boards connect through USB adapters, use USB 3 ports, hubs and cables: USB 2 is too slow. OpenSnout warns you if it finds a USB 2 connection.

**Windows:** Windows Firewall can block the samples from the boards. If the status bar says "no samples yet" or "NO SAMPLES", leave the firewall on and allow OpenSnout on private and public networks in its settings.

### Browser version

No Rust needed. Serve the `app` folder and open http://localhost:8770:

```bash
python3 -m http.server 8770 -d app
```

The browser version reads and saves traces and plays audio. Live capture and firmware install need the desktop app.

### AI agents (headless)

The MCP server needs only Node.js 20 or newer. To open and analyze traces, you do not need `npm install` or a build:

```bash
claude mcp add opensnout -- node /path/to/OpenSnout/mcp/opensnout-mcp.mjs
```

For live capture, build the desktop app first (see above). Then start the server with capture turned on:

```bash
claude mcp add opensnout -e OPENSNOUT_CAPTURE=1 -- node /path/to/OpenSnout/mcp/opensnout-mcp.mjs
```

By default, the server's tools open and save files only in your home folder. Extensions you load run with your user's rights. [docs/mcp.md](docs/mcp.md) lists the tools and safety settings.

## Roadmap

**Next**

- ~~Show packets with CRC errors in live capture, marked as errors~~
- Follow connections that were already running when the capture started
- Bluetooth Coded PHY (long range) in live capture
- Open Nordic nRF Sniffer captures (link type 272) and HCI logs
- Test live capture on Linux with real boards

**Later**

- Bluetooth High Data Throughput (HDT)
- Proprietary vendor PHYs, such as Nordic's 4 Mbit/s PHY
- Bluetooth Classic: first Basic Rate (packet types, channels and timing), then EDR, and audio if you have the link key
- Open Frontline `.cfa` traces
- Bluetooth Channel Sounding: decode the setup and show the timing, without distance measurement

## Documentation

- [User guide](docs/user-guide.md): the views, keys, audio, packet exports and live capture
- [Extensions](docs/extensions.md): write your own decoder
- [MCP server](docs/mcp.md): tools and safety settings for AI agents
- [Development](docs/development.md): code layout, tests and the `.btt` format

## Licence

OpenSnout is licensed under the [Apache License 2.0](LICENSE).

## Credits and third-party licences

OpenSnout uses the work of these projects. Thank you.

| Project | Used for | Licence | Included in OpenSnout? |
| --- | --- | --- | --- |
| [liblc3](https://github.com/google/liblc3) (Google) | LC3 and LC3plus audio decoder, compiled to WebAssembly | Apache-2.0 | Yes: source in `vendor/liblc3` with its licence, binary in `app/wasm/lc3.wasm` |
| [esp-sdr](https://github.com/ESPARGOS/esp-sdr) (ESPARGOS) | The `esp32s31-stream` firmware that turns an ESP32-S31 into an I/Q receiver | GPL-3.0 | Yes, as separate firmware files with a small change: see [firmware](firmware/README.md). OpenSnout downloads them, writes them to the board and talks to it over the network. |
| [SoapyESPSDR](https://github.com/ESPARGOS/SoapyESPSDR) (ESPARGOS) | Reference for the board's control and streaming protocol | GPL-3.0 | No |
| [espflash](https://github.com/esp-rs/espflash) | Writes the firmware to the board over USB | MIT or Apache-2.0 | Yes, as a Rust library |
| [Tauri](https://tauri.app) and its dialog and updater plugins | Desktop app shell, file dialogs, app updates | MIT or Apache-2.0 | Yes, as Rust libraries |
| [cpal](https://github.com/RustAudio/cpal) | Audio output in the desktop app | Apache-2.0 | Yes, as a Rust library |
| [RustFFT](https://github.com/ejmahler/RustFFT) | FFT in the live-capture receiver | MIT or Apache-2.0 | Yes, as a Rust library |
| [serialport-rs](https://github.com/serialport/serialport-rs) | USB serial ports for firmware install | MPL-2.0 | Yes, as an unchanged Rust library |
| [serde_json](https://github.com/serde-rs/json), [socket2](https://github.com/rust-lang/socket2), [percent-encoding](https://github.com/servo/rust-url) | JSON, network sockets, URL encoding | MIT or Apache-2.0 | Yes, as Rust libraries |
| [nusb](https://github.com/kevinmehall/nusb), [winreg](https://github.com/gentoo90/winreg-rs) | Find USB 2 connections on Windows | MIT or Apache-2.0; MIT | Yes, as Rust libraries, on Windows only |
| [if-addrs](https://github.com/messense/if-addrs) | Lists the computer's network addresses to find boards | MIT or BSD-3-Clause | Yes, as a Rust library |

`cargo tree` in `src-tauri` lists all indirect Rust dependencies. Most licences are permissive (such as MIT, Apache-2.0, BSD, Zlib and Unicode). A few are MPL-2.0, which has a file-level copyleft.
