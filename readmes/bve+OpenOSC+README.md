# OpenOSC

[![Total release downloads](https://github.com/bve/OpenOSC/raw/refs/tags/download-badges/downloads-total.svg)](https://github.com/bve/OpenOSC/releases)
[![Trending on Trendoday](https://trendoday.com/badge/github/repo/bve/openosc.svg?theme=dark)](https://trendoday.com/github/repo/bve/openosc)
<a href="https://upstar.dev/r/bve/OpenOSC"><picture><source media="(prefers-color-scheme: dark)" srcset="https://upstar.dev/badge/bve/OpenOSC/rank-card-dark.svg"><img alt="Upstar" src="https://upstar.dev/badge/bve/OpenOSC/rank-card.svg" width="250" height="55"></picture></a>
<a href="https://upstar.dev/t/embedded/week/2026-11-23"><picture><source media="(prefers-color-scheme: dark)" srcset="https://upstar.dev/badge/bve/OpenOSC/award/embedded-dark.svg"><img alt="Upstar: #3 Riser Of The Week in Embedded, November 23–29, 2026" src="https://upstar.dev/badge/bve/OpenOSC/award/embedded.svg" width="250" height="55"></picture></a>

Open-source firmware for the **ZT703S** and **ZT706S** handheld oscilloscope multimeters.

OpenOSC replaces the stock application with its own oscilloscope, multimeter and signal generator
firmware. It also adds a small Recovery bootloader that updates the firmware from a USB drive.

**Documentation:** the [wiki](https://github.com/bve/OpenOSC/wiki) has a user guide for every
instrument, the SCPI reference, troubleshooting and pages for contributors.

> **Status:** work in progress. ZT703S is the main development and test device.
> **ZT706S:** I don't have one. Users run it, but many features are untested on that model.
> **Clones of the ZT703S and ZT706S** should work too: install the files for the model they are based on.
> If something does not work on a clone, please [open an issue](https://github.com/bve/OpenOSC/issues/new/choose).

> [!NOTE]
> [Blog posts](https://ko-fi.com/val23/posts)

> [!WARNING]
> **OpenOSC is in active development.** Use the stock firmware if you need its established operation.
>
> **I take no responsibility for bricked or damaged devices.** You install this firmware entirely
> at your own risk.

> [!NOTE]
> **You can always go back to the stock firmware.** OpenOSC never modifies the factory bootloader,
> your calibration or the factory settings. The factory bootloader still accepts official updates,
> so installing the official firmware replaces OpenOSC completely.
> See [Going back to the stock firmware](#going-back-to-the-stock-firmware).

## Screenshots

Captured on a ZT703S running OpenOSC. The Bode screens replay a recorded twin-T sweep in the current interface.

<table>
  <tr>
    <td><img src=".github/images/scope.png" width="320" alt="Oscilloscope: CH1 and CH2 square waves at about 20 kHz and 40 kHz, with frequency and peak-to-peak readouts and the record memory label"></td>
    <td><img src=".github/images/multimeter-charge.png" width="320" alt="Multimeter: DC milliamps, signed charge in mAh beside the range, and MIN/MAX/AVG statistics"></td>
  </tr>
  <tr>
    <td align="center">Oscilloscope, two channels</td>
    <td align="center">Multimeter with charge counter</td>
  </tr>
  <tr>
    <td><img src=".github/images/bode.png" width="320" alt="Bode analyzer: recorded twin-T sweep with f1 and f2 cutoffs and the f0 notch marker"></td>
    <td><img src=".github/images/multimeter-range.png" width="320" alt="Multimeter: DC voltage on the 2.5 V range with bar graph notches aligned to the 0.5 V scale"></td>
  </tr>
  <tr>
    <td align="center">Bode plot (recorded sweep replay)</td>
    <td align="center">Multimeter bar graph on the 2.5 V range</td>
  </tr>
  <tr>
    <td><img src=".github/images/scope-record-memory.png" width="320" alt="Oscilloscope: 512K record memory at 140 MS/s, with a less-than marker for capture headroom"></td>
    <td><img src=".github/images/multimeter-capacitance.png" width="320" alt="Multimeter analog capacitance view: 9.999 nF range with a nominal 10 nF dial"></td>
  </tr>
  <tr>
    <td align="center">512K record memory at 140 MS/s</td>
    <td align="center">Multimeter analog capacitance scale</td>
  </tr>
  <tr>
    <td><img src=".github/images/scope-readouts.png" width="320" alt="Oscilloscope: two readouts per channel, time cursors and the STOP status word"></td>
    <td><img src=".github/images/multimeter-large.png" width="320" alt="Multimeter: large 80 px reading under the analog dial"></td>
  </tr>
  <tr>
    <td align="center">Two readouts per channel, time cursors</td>
    <td align="center">Multimeter, large reading</td>
  </tr>
  <tr>
    <td><img src=".github/images/interleave-703.png" width="320" alt="Performance settings: Interleave CH1 on, 200 MS/s"></td>
    <td><img src=".github/images/interleave-offset.png" width="320" alt="Scope calibration: interleave offset of +9.8 codes saved for 200 MHz"></td>
  </tr>
  <tr>
    <td align="center">CH1 interleave on the ZT703S (experimental)</td>
    <td align="center">Interleave offset calibration</td>
  </tr>
  <tr>
    <td><img src=".github/images/bode-notch-table.png" width="320" alt="Bode table: the notch row is marked f0 and low CH2, with phase shown as dashes"></td>
    <td><img src=".github/images/multimeter-type-k.png" width="320" alt="Multimeter: thermocouple reading 22.5 °C"></td>
  </tr>
  <tr>
    <td align="center">Bode table (recorded sweep replay)</td>
    <td align="center">Thermocouple temperature</td>
  </tr>
  <tr>
    <td><img src=".github/images/decoder-split.png" width="320" alt="Protocol decoder, split view: SPI waveform above, decoded table below"></td>
    <td><img src=".github/images/decoder-can.png" width="320" alt="Protocol decoder: CAN frames table with IDs, data and status"></td>
  </tr>
  <tr>
    <td align="center">Protocol decoder: split view (SPI)</td>
    <td align="center">Protocol decoder: CAN table</td>
  </tr>
  <tr>
    <td><img src=".github/images/decoder-i2c.png" width="320" alt="Protocol decoder: I2C transactions table with addresses and data"></td>
    <td><img src=".github/images/decoder-canfd-detail.png" width="320" alt="Protocol decoder: detail of a CAN FD frame with its 64-byte payload"></td>
  </tr>
  <tr>
    <td align="center">Protocol decoder: I²C table</td>
    <td align="center">CAN FD frame detail</td>
  </tr>
  <tr>
    <td><img src=".github/images/decoder-uart.png" width="320" alt="Protocol decoder: UART frames table"></td>
    <td><img src=".github/images/decoder-uart-autobaud.png" width="320" alt="Decoder settings: UART baud rate detected automatically"></td>
  </tr>
  <tr>
    <td align="center">Protocol decoder: UART table</td>
    <td align="center">UART baud rate detection</td>
  </tr>
  <tr>
    <td><img src=".github/images/decoder-dmx512-detail.png" width="320" alt="DMX512 packet detail with the start code, numbered slots, BREAK and mark-after-break timing"></td>
    <td><img src=".github/images/menu-high-contrast.png" width="320" alt="Display settings with white menu text on black and a cyan selection outline"></td>
  </tr>
  <tr>
    <td align="center">DMX512 packet detail</td>
    <td align="center">High-contrast menus</td>
  </tr>
  <tr>
    <td><img src=".github/images/multimeter-analog.png" width="320" alt="Multimeter analog view: 1 kV DC range with dial markings from 0 to 1000 V"></td>
    <td><img src=".github/images/generator.png" width="320" alt="Signal generator: sine at 1 kHz with frequency, waveform preview and soft-keys at the bottom"></td>
  </tr>
  <tr>
    <td align="center">Multimeter analog view, 1 kV DC range</td>
    <td align="center">Signal generator</td>
  </tr>
  <tr>
    <td><img src=".github/images/multimeter-hold-modes.png" width="320" alt="Multimeter HOLD settings: Manual, Delayed, Stable and Auto modes"></td>
    <td><img src=".github/images/multimeter-auto-hold.png" width="320" alt="Multimeter in Auto HOLD: a stable reading held automatically"></td>
  </tr>
  <tr>
    <td align="center">Multimeter HOLD modes</td>
    <td align="center">Auto HOLD</td>
  </tr>
  <tr>
    <td><img src=".github/images/scheme-daylight.png" width="320" alt="Oscilloscope with the Daylight color scheme"></td>
    <td><img src=".github/images/scheme-amber.png" width="320" alt="Oscilloscope with the Amber color scheme"></td>
  </tr>
  <tr>
    <td align="center">Daylight color scheme</td>
    <td align="center">Amber color scheme</td>
  </tr>
  <tr>
    <td><img src=".github/images/settings-uptime.png" width="320" alt="Settings menu showing elapsed time since startup in the header"></td>
    <td><img src=".github/images/generator-layout.png" width="320" alt="Generator layout editor: choosing the position of the frequency, preview and buttons blocks"></td>
  </tr>
  <tr>
    <td align="center">Settings with uptime</td>
    <td align="center">Generator layout</td>
  </tr>
  <tr>
    <td><img src=".github/images/fft.png" width="320" alt="FFT, Blackman window, 2048 points, with frequency cursors"></td>
    <td><img src=".github/images/xy.png" width="320" alt="XY mode: two square waves in quadrature"></td>
  </tr>
  <tr>
    <td align="center">FFT with cursors</td>
    <td align="center">XY mode</td>
  </tr>
</table>

## Features

**Oscilloscope**

- Two channels, up to 512K points, selectable performance profiles and CH1 interleave up to 280 MS/s (experimental on ZT703S)
- Auto Setup, Roll, zoom and pan, channel calibration, and edge, pulse-width, runt, rise/fall and video triggering
- Measurements, cursors, a hardware frequency counter, XY, MATH, FFT, reference traces, persistence and waveform density
- UART, RS-232, RS-485, DMX512, I²C, SPI, LIN, CAN, ISO CAN FD, 1-Wire, Modbus RTU, WS2812, IR (NEC, RC-5, RC-6), MDIO, MAVLink, SBUS, CRSF and DShot decoding with CSV export
- Bode analysis with gain, phase and stability margins
- Compressed CSV and RAW waveform export and on-device file management

**Multimeter**

- AC/DC voltage and current, resistance, continuity, diode, capacitance and thermocouple temperature
- Auto and manual ranging, REL, four HOLD modes, statistics, trend chart, bar graph and analog dial
- High-voltage warning: a sign and a reading color from adjustable DC and AC thresholds
- On-device CSV session logging and ampere-hour counting

**Signal generator**

- Six built-in waveforms, adjustable square-wave duty cycle and [arbitrary waveform playback](docs/AWG.md)
- Background output in Scope and DMM with configurable startup behavior

**USB and remote control**

- USBTMC and USB CDC with SCPI, live remote control and firmware updates in the 200/100 performance profile
- Selectable USB controller modes with automatic activation
- Rigol DS and OWON XDM1041 command profiles and [desktop SCPI extensions](docs/SCPI_DESKTOP.md)
- Web and desktop clients from contributors. [OpenOSC Panel](https://github.com/Fyfar/openosc-panel) · [zoyi_gui](https://github.com/fletto2/zoyi_gui)
- Wi-Fi and Bluetooth LE SCPI with the optional [ESP32-C3 or ESP32-S3 companion for ZT703S](src/esp32/README.md)
- Wireless Module power and Wi-Fi mode restored at startup, a status bar Wi-Fi indicator and
  automatic clock sync. [Startup and status bar](src/esp32/README.md#startup-and-status-bar)

**Interface and files**

- English, German, Simplified Chinese, Russian, Spanish, Ukrainian and French, with customizable layouts, color schemes and high-contrast menus
- PNG screenshots with a built-in viewer and editable JSON settings
- Device uptime, wake on measurement, hold-to-power-off and watchdog restart

**Recovery bootloader**

- USB mass storage, firmware installation and package verification
- FAT check, repair and format, calibration viewer and factory-block backup
- Automatic startup when the main firmware is missing or invalid

On a 16 MiB SPI NOR, **FORMAT EXTERNAL DISK** in Recovery creates a 14 MiB FAT volume compatible
with the factory bootloader. OpenOSC uses a rotating journal outside that volume to recover an
interrupted 4 KiB rewrite before mounting the disk. Update both OpenOSC Recovery and firmware before
formatting. Installing an update preserves the existing volume. Formatting erases files and user
calibration, so export the data you want to keep first. To reformat a protected volume, use Recovery.
The factory bootloader writes directly to FAT. Safe eject still flushes the computer's writes and
lets it finish file operations that span several blocks.
When the factory boot recreates its directories before a root-directory replay, OpenOSC keeps
the first copy and gives the extra copies `OSCRxxxx.DIR` names while preserving their data.

## How it works

The device's own factory bootloader occupies the first 128 KiB of internal Flash. OpenOSC never
modifies it. OpenOSC is installed on top of it in two parts:

| Part | Address | Purpose |
| --- | --- | --- |
| Factory bootloader | `0x08000000` | Untouched, together with the calibration and factory settings stored in the same block. Accepts the stock `.ZTK` update containers. |
| OpenOSC Recovery | `0x08020000` | Second-stage bootloader (128 KiB). Exposes a USB drive and installs the main firmware. |
| OpenOSC firmware | `0x08040400` | The main application. |

## Installation

Installation takes two steps. First, the Recovery bootloader is installed through the device's
standard firmware update mechanism. Then Recovery installs the OpenOSC firmware.
The same steps, with more detail, are in the wiki: [Installation](https://github.com/bve/OpenOSC/wiki/Installation)
and [Updating](https://github.com/bve/OpenOSC/wiki/Updating).

### Step 1: install the Recovery bootloader (standard update)

Recovery is packed as a regular factory update container (`.ZTK`):

- ZT703S: `OpenOSC-Recovery-ZT703S-vX.Y.Z.ZTK`
- ZT706S: `OpenOSC-Recovery-ZT706S-vX.Y.Z.ZTK`

Earlier releases and local PlatformIO builds use the same names without the version suffix.
The bootloader reads the target model from the file header. On most units the file name can be
changed, as long as it keeps the upper-case `.ZTK` extension.

> [!IMPORTANT]
> **If Recovery does not install** (the file disappears from the drive, but the stock application
> still starts), rename the file to `ZOYI-703S-FW-V143.ZTK` and copy it again. Some ZT703S units
> (Boot v1.0.15) install only files with this kind of name
> ([#16](https://github.com/bve/OpenOSC/issues/16)). Units with later boot versions install it too,
> so you can also use this name from the start if you do not know your unit's boot version.
>
> If a large `.ZTK` does not fit on the drive ("not enough free space"), free up the device's storage
> or format it from the stock application: **Scope → MENU → Apps → Image Viewer → F1 → Format (F3)**.

Install it the same way as an official firmware update:

1. Put the device into the factory USB update mode: switch it off, hold **F1** and switch it on.
   Release **F1** when the screen shows **USB: Disk Driver**. These keys were checked on the ZT703S.
2. Connect the device to a computer. A USB drive appears (on the ZT703S it is named `FLASH`).
3. Copy the `.ZTK` file for your model into the `firmware` folder on that drive.
4. Wait until the bootloader finishes. It installs the file and deletes it from the drive.
5. The device restarts into OpenOSC Recovery; restart it manually if it does not.
   The stock application has been replaced, so Recovery opens its menu.

### Optional: back up the factory block

**This step is optional.** You can skip it and go straight to step 2.

OpenOSC never writes to the factory block. The only Flash write code in OpenOSC accepts addresses
from `0x08040000` upward, the firmware area, so neither Recovery nor the firmware can erase or
change the factory block, even by mistake. Installing, updating and running OpenOSC leave it
exactly as it was.

The backup is a precaution for rare events outside OpenOSC, such as a hardware fault. If you want
one:

1. In Recovery, select **BACKUP FACTORY BOOT** and confirm it with **F3**.
2. Recovery copies the whole factory block (`0x08000000`–`0x0801FFFF`, 128 KiB) to the USB drive
   and verifies the copy:
   - `/openosc/BACKUP/FACTORY_BOOT_08000000.bin`: the backup itself;
   - `/openosc/BACKUP/FACTORY_BOOT_08000000.txt`: its address, size and CRC32.
3. Press **MENU** to return to the Recovery menu. The USB drive appears on the computer again
   in the menu.
4. Copy both files from the `openosc/BACKUP/` folder on the drive to your computer and keep them
   somewhere safe.

The block contains the factory bootloader and **this unit's own calibration and settings**.
Keep a separate backup for each device and never write one device's backup to another.
Writing a backup back requires an SWD programmer.

### Step 2: install the OpenOSC firmware (through Recovery)

1. Start Recovery. It opens automatically when no valid firmware is installed.
   Later, you can open it by holding **F2** while the device starts.
2. Connect the device to a computer. Recovery shows the device's storage as a USB drive.
3. Copy the firmware `.OSC` file for your model into `/openosc/UPDATE/`, created by Recovery.
   If Recovery reports an update folder error, select **CHECK / REPAIR FAT** before copying the file.
   If the release includes `OpenOSC-Localized-Firmware-vX.Y.Z.zip`, the standalone `.OSC` is
   English-only. For another language, extract the matching model and language `.OSC` from the ZIP
   first. Each of those builds has English and one other language.
4. Finish copying and safely eject the drive on the computer.
5. On the device, select **UPDATE FIRMWARE**, choose the file and confirm it with **F3**.
6. After Recovery verifies the installation, press **F3** to delete the update file or **F2** to keep it.
   **MENU** keeps the file by default.
7. At the separate start prompt, press **MENU** or **F3** to start the application.

Recovery controls: **MENU** = OK, **F4** = back/cancel, arrow keys = navigation.
In a confirmation, **F3** takes the right-hand choice and **F2** takes the left-hand choice.
Left/right change the selection, and **MENU** takes the highlighted choice.
If the computer still has the USB drive mounted, Recovery first asks **DISCONNECT USB DISK?**.
Confirm it and Recovery detaches the drive itself; the cable can stay connected. The drive
reconnects when you return to the Recovery menu.

Use `python3 scripts/scpi_flash.py <CDC port> <file.OSC>` with pyserial to update a running OpenOSC
device over USB. The script checks for compatible firmware and Recovery before transferring the package,
then verifies the uploaded size and CRC-32. Recovery installs the package, keeps the update file and
starts the firmware without a key press. The script verifies that the same device returns and reports
the version in the package. Recovery shows an error on the instrument if installation fails.
Follow step 1 once to update Recovery if the script requests it.

Recovery checks the board model, CRC and vector table of the image before erasing anything.
An image for another model is rejected. Later updates of the main firmware use step 2 only.

Localized `.OSC` files also carry the font pack their language selection needs. Recovery
checks both parts, copies the pack to `/openosc/FONTS/` and verifies it there before erasing the
firmware. After a successful install, Recovery removes the previous firmware's pack. The copy needs
about 220 KiB of free space on the drive. If that space is split into many small pieces, Recovery
stops with **DISK TOO FRAGMENTED FOR FONTS** before erasing. Delete files from the drive and try again.
If an update stops, start it again. Recovery reuses a verified copy.

> **One-time Recovery update.** An `.OSC` with the localized font pack needs
> the Recovery of the same release. A Recovery built before package format 2 rejects it with
> **INVALID OPENOSC IMAGE HEADER**. A Recovery that installs the earlier Chinese-only font pack does
> not read this pack and rejects it with **FONT PACK IS INVALID**. Both leave the installed firmware
> as it is. Install the Recovery `.ZTK` of the same release once, as in
> [step 1](#step-1-install-the-recovery-bootloader-standard-update), then install the firmware
> `.OSC` in step 2. This Recovery also installs older `.OSC` files, including those with the
> Chinese-only pack, and raw `.bin` images.

After **FORMAT EXTERNAL DISK** in Recovery (or formatting the drive on a computer), the font pack
is gone with the other files. If the selected language needs the pack, the firmware starts in English
and shows a notice. Install the firmware `.OSC` again in Recovery to restore the pack.

### Going back to the stock firmware

You can return to the stock firmware at any time. OpenOSC only replaces the application area. The
factory bootloader is never modified, and it starts before OpenOSC every time the device is
switched on.

1. Get the official firmware update (`.ZTK`) for your model from the manufacturer. It is a good idea
   to download it before you install OpenOSC.
2. Install it exactly like [step 1](#step-1-install-the-recovery-bootloader-standard-update):
   put the device into the factory USB update mode (hold **F1** while switching it on) and copy the
   file into the `firmware` folder.
3. The factory bootloader replaces OpenOSC Recovery and the OpenOSC firmware with the stock
   application.

The calibration and the factory settings are stored in the factory block, which OpenOSC never
writes, so the stock firmware uses them as before. OpenOSC's own files in the `/openosc/` folder
on the storage drive are not needed by the stock firmware and can be deleted.

The [factory block backup](#optional-back-up-the-factory-block) is not needed for this. It is a
safety copy for the unlikely case that the block itself is ever damaged.

## Copying screenshots

In OpenOSC, open **Settings → Files & USB → Recovery USB files** and connect the USB cable.
Copy the images from `openosc/SCREENSHOTS` on the Recovery drive, then safely eject the drive.
The device records timestamps once it has the time from the Wireless Module. OpenOSC fetches it
automatically when the module has valid time, and **Wireless Module → Sync time** fetches it on
demand. Otherwise new screenshots have no timestamp on the drive. Some systems display January 1, 1980 for an unset FAT timestamp.

## Building

Requirements: [PlatformIO](https://platformio.org/). The ST platform and the ARM toolchain are
pinned in `platformio.ini` and installed automatically.

```sh
pio run
```

This builds both STM32 instruments with all languages. Use `python3 scripts/build_firmware.py` to
stage the release or pre-release assets in `build/releases/vX.Y.Z/assets/` with a `SHA256SUMS` manifest
next to that directory. The script stages these files.

- One `.ZTK` Recovery and one English `.OSC` for each model.
- `OpenOSC-Localized-Firmware-vX.Y.Z.zip` with both models' English + German, English + Chinese,
  English + Russian, English + Spanish, English + Ukrainian and English + French `.OSC` files.
- `OpenOSC-ESP32-C3-vX.Y.Z.zip` and `OpenOSC-ESP32-S3-vX.Y.Z.zip`, each with the USB installer, the
  module app update and the module Recovery update for that SuperMini board.
  [Wireless Module installation](src/esp32/README.md#build-and-install)

GitHub Actions runs this build on pushes and pull requests. Download the installable packages and
checksums from the **OpenOSC-firmware** artifact on the workflow run.

STM32 output files:

| Device | Recovery (step 1) | Firmware (step 2) |
| --- | --- | --- |
| ZT703S | `.pio/build/recovery/OpenOSC-Recovery-ZT703S.ZTK` | `.pio/build/firmware/OpenOSC-Firmware-ZT703S.OSC` |
| ZT706S | `.pio/build/zt706s_recovery/OpenOSC-Recovery-ZT706S.ZTK` | `.pio/build/zt706s_firmware/OpenOSC-Firmware-ZT706S.OSC` |

Each build folder also contains `firmware.bin`. For the firmware environments, this `.bin`
has a board marker and Recovery accepts it as well. After a `.bin` install, localized text uses the
matching font pack already on the drive.

The firmware build keeps the metrics of the localized fonts (`src/ui/fonts/`) and the bitmaps English
needs in the firmware and takes the other bitmaps into the font pack of the `.OSC`
([`scripts/font_pack.py`](scripts/font_pack.py)).
The host tests draw the checked-in fonts as they are.
To build one device only, run, for example, `pio run -e recovery -e firmware` for ZT703S.

The firmware version is taken from [`VERSION`](VERSION).

## Third-party components

The STM32 dependencies are included in [`vendor/`](vendor):

- STM32CubeH7: CMSIS, HAL and USB Device library (ST)
- CMSIS-DSP (Arm, Apache-2.0)
- zlib (zlib License)
- FatFs (ChaN)
- LVGL 9.6.0 (MIT)
- ArduinoJson 6.21.5 (MIT)
- IBM Plex Sans, Noto Sans Mono and Noto Sans SC fonts (SIL OFL 1.1)

Each component keeps its own license file. The optional ESP32-C3 and ESP32-S3 companion includes [Arm CMSIS-DAP](src/esp32/main/swd/arm) and builds against ESP-IDF.

## Contributing

Bug reports, ZT706S test results and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md)
and the [Code of Conduct](CODE_OF_CONDUCT.md). Questions go to
[Discussions](https://github.com/bve/OpenOSC/discussions); security problems are reported as described
in [SECURITY.md](SECURITY.md).

For the code base, see the contributor pages in the wiki:
[Building](https://github.com/bve/OpenOSC/wiki/Building),
[Architecture Overview](https://github.com/bve/OpenOSC/wiki/Architecture-Overview),
[Source Layout](https://github.com/bve/OpenOSC/wiki/Source-Layout) and
[Memory and Flash Layout](https://github.com/bve/OpenOSC/wiki/Memory-and-Flash-Layout).

## License

OpenOSC is licensed under the [GNU General Public License v3.0](LICENSE).

All product names and trademarks belong to their respective owners. This project is not
affiliated with or endorsed by the device manufacturer.

## Support the project

If OpenOSC is useful to you, you can support its development:

- [Ko-fi](https://ko-fi.com/val23)
- [Liberapay](https://liberapay.com/Val23)

## Releases

Releases come out often, and you do not need to install every one: see
[Why are there so many releases?](https://github.com/bve/OpenOSC/wiki/FAQ) in the FAQ.

## Retro gaming

If you'd like to turn your scopemeter into a retro gaming handheld, check out my
just-for-fun dual-boot builds at [OpenOSC-RetroGo](https://github.com/bve/OpenOSC-RetroGo).

## Other devices

OpenOSC currently targets the ZT703S and ZT706S, and I can port it to other devices. A port needs
the device on my bench: its board has to be traced, its peripherals identified and every function
tested on real hardware. If you'd like OpenOSC on another oscilloscope or multimeter, I'd be
grateful if you could send me a unit to study. Please get in touch in
[Discussions](https://github.com/bve/OpenOSC/discussions) first, so we can check the device and
agree on shipping.
