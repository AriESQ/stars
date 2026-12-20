# DipStick: Dude Tested and Friends firmware for the NanoVNA

DipStick makes a NanoVNA easy to use: hold it with the connectors on top, pick
a band, and read one big number. It is free.

## Start here

### 1. Find your unit

| Your unit | Does DipStick run on it? | What to do |
|---|---|---|
| **NanoVNA-H4** (4" screen) | **Yes** | [Install it on an H4](#install) |
| **NanoVNA-H** (2.8" screen) | **Yes.** It is called DipStick Lite | [Install DipStick Lite](#dipstick-lite-for-the-28-nanovna-h) |
| **NanoVNA-F V2** | Yes, but still experimental | [Read this first](#other-hardware-nanovna-f-v2-experimental) |
| **NanoVNA-F V3** | Yes, but still experimental | [Read this first](NANOVNA_F_V2/README.md#nanovna-f-v3-experimental-build) |
| **NanoVNA-F** (the original) or **DeepVNA 101** | Yes, but still experimental | [Read this first](#other-hardware-the-original-nanovna-f-experimental) |
| **SAA-2N** (NanoVNA V2_2) | Yes, ukbodypilot's port. Official support here is on the way | [Read this first](#other-hardware-nanovna-v2_2-saa-2n) |
| **LiteVNA 64** | A first test file, still experimental | [Read this first](../../releases/tag/litevna64-0.1-test1) |
| **NanoVNA-H4 PLUS** | Not yet | [Follow it here](../../issues/223) |
| Anything else | No | |

Not sure which one you have? The name is printed on the back of the unit, and
it shows on the screen when you switch on. The
[FAQ](FAQ.md#which-nanovna-do-i-need) has more.

### 2. Install it

On a Windows PC it is three steps, and it makes a backup first, so you can go
back to what you had:

1. Download the kit for your unit:
   [the H4 kit](../../releases/download/DT-1.17/DipStick-H4-DT-1.17-Windows-kit.zip) or
   [the 2.8" H kit](../../releases/download/lite-0.16/DipStick-Lite-0.16-Windows-kit.zip).
2. Unzip the folder.
3. Double-click `install.bat` and follow the screen.

On a Mac or on Linux, follow [Install](#install). You do not need a GitHub
account for any of this.

**Or install from your browser** at
[nanovna-dipstick.com](https://nanovna-dipstick.com). On an H4 or a 2.8" H it
saves a backup of the unit first, then installs the same release files, from
Chrome or Edge on a computer. On Windows the browser needs the WinUSB driver:
run [Zadig](https://zadig.akeo.ie/), pick "STM32 BOOTLOADER", choose WinUSB,
then Install Driver. A USB 2 hub helps if the computer has trouble finding the
unit. For the NanoVNA-F V2 it gives you the `update.bin` file and walks you
through copying it. The site is by RaveOfTheWaves, is not part of this project,
and is still in beta.

### 3. Learn it

- The manuals have a picture of every screen:
  [H4](doc/DipStick-User-Manual.pdf),
  [2.8" H](doc/DipStick-Lite-User-Manual.pdf),
  [NanoVNA-F V2](doc/DipStick-FV2-User-Manual.pdf).
- The videos are on [Dude Tested on YouTube](https://www.youtube.com/@DudeTested).
- Quick answers are in the [FAQ](FAQ.md).
- Try it without a NanoVNA: the [interactive demo](https://nanovna-dipstick.com/demo/)
  runs DipStick's own code in your browser, on a simulated H4, 2.8" H or F V2.

### Stuck, or found a problem?

Open [Issues](../../issues) and press the green "New issue" button. A form asks
the questions for you. That part needs a free GitHub account. Please use it
instead of YouTube comments or email: everything stays in one place, nothing
gets forgotten, and others can see what is already reported or planned.

DipStick is free software with no warranty. You install it at your own risk.

## Want to help? You do not need to write code

The project owns an H4, a 2.8" H and a NanoVNA-F V2 with a Rev.D board. Every
other unit is tested only by its owners, which is why those move slower. Ten
minutes with your unit helps more than anything else, and a report that
everything works counts as much as a bug report.

| If you own | This would help | Report it on |
|---|---|---|
| An H4 | Try [DT-2.0 test 10](../../releases/tag/DT-2.0-test10). Or try an SD card formatted exFAT on the [DT-1.17.1 test file](../../releases/tag/DT-1.17.1-test1) | [#147](../../issues/147), [#277](../../issues/277) |
| A 2.8" H | Try [Lite 0.18 test 4](../../releases/tag/lite-0.18-test4) | [#218](../../issues/218) |
| A NanoVNA-F V2 with a Rev.C or C3 board | Tell us your screen ID and run a test file | [#214](../../issues/214), [#240](../../issues/240) |
| A NanoVNA-F V3 | Try [V0.3 test 1](../../releases/tag/fv3-0.3-test1) and go through its checklist | [#296](../../issues/296) |
| An original NanoVNA-F or a DeepVNA 101 | Run [V0.2](../../releases/tag/f-0.2) and say what works. Colors inverted? Run the [check file](../../releases/tag/f-check-1) | [#52](../../issues/52) |
| A LiteVNA 64 | Try [V0.1 test 1](../../releases/tag/litevna64-0.1-test1), after reading its warning about going back to the stock firmware | [#25](../../issues/25) |
| An H4 PLUS | Say you would run a test file when there is one | [#223](../../issues/223) |

How to report a test, in plain steps: [RELEASING.md](RELEASING.md).

Built on [NanoVNA-D](https://github.com/DiSlord/NanoVNA-D) by DiSlord, which is
based on the original [NanoVNA](https://github.com/ttrftech/NanoVNA) by edy555.

## DipStick for the 4" NanoVNA-H4

Turn a NanoVNA-H4 into an easy, handheld antenna analyzer: hold it with the
ports on top, pick a band, read the SWR. Calibration walks you through it with
an arrow pointing at the right connector.

From DT-1.0 every screen is DipStick's own; for the full stock NanoVNA-D
screens, flash stock NanoVNA-D.

**Current version: [DT-1.17](../../releases/tag/DT-1.17)** (tested on real H4s, hardware 4.2, 4.3_MS and 4.4_ZK). Test
builds are on the Releases page as pre-releases; each one's notes say
how far it has been tested, and [RELEASING.md](RELEASING.md) says how to
report that one works. What's new in each version is in
[CHANGELOG-DT.md](CHANGELOG-DT.md).

**Project status:** the H4 file is full, so the next version reworks where the
firmware and the calibrations are stored to make room for new features. Bug
fixes and test reports are welcome. Details: [issue #147](../../issues/147).

**Fixed in DT-1.17:** installing DT-1.16 over the stock firmware erased the
factory calibration ([issue #127](../../issues/127)). If that happened to you
and you kept the backup from the install steps, flash the backup, then
DT-1.17, and the calibration is imported.

**User manual:** [DipStick User Manual (PDF)](doc/DipStick-User-Manual.pdf),
with annotated pictures of every screen.

**Quick answers:** the [FAQ](FAQ.md) covers which unit takes which file, going
back to stock, calibrations, and the questions asked most often.

| Main menu | Calibrate | Antenna Check | Multi-band scan |
|---|---|---|---|
| ![Main menu](doc/dt/main-menu.png) | ![Calibrate](doc/dt/calibrate-open.png) | ![Antenna Check](doc/dt/antenna-check.png) | ![Multi-band scan](doc/dt/multi-band-scan.png) |

| SWR chart | Smith chart | Cable Check | Coax Test |
|---|---|---|---|
| ![SWR chart](doc/dt/chart-swr.png) | ![Smith chart](doc/dt/chart-smith.png) | ![Cable Check](doc/dt/cable-check.png) | ![Coax Test](doc/dt/coax-test.png) |

## DipStick Lite for the 2.8" NanoVNA-H

Got the smaller **2.8" NanoVNA-H** instead of the H4? **DipStick Lite** puts
DipStick's antenna tools on it: Antenna Check, Tune Mode, SWR Chart, Cable
Check, Coax Test and the calibration wizard, in portrait with the ports on top,
in DipStick's smooth fonts.

**Current version: [Lite 0.16](../../releases/tag/lite-0.16).** Four real 2.8" units passed every check on the last test build, and the release files are those same files, byte for byte.
New in 0.16: MENU and BACK are the last key at the bottom right, ADS-B 978 and 1090, long lists say when there is more, the power-on hang is fixed, and Cable Check reads short cables better.

**Two files. Install one or the other:**

| File | Smith chart | SD card support |
|---|---|---|
| `NanoVNA-H_DipStick-Lite-0.16.bin` | No | Yes |
| `NanoVNA-H_DipStick-Lite-0.16-smith.bin` | Yes | No |

The chip has no room for both. SD card support on Lite means the `sd_list`, `sd_read` and `sd_delete` console commands and running a `config.ini` from a card at power-on. Lite's screens never use the card, so unless you use those, the Smith file loses you nothing. If your H has a card slot, take the card out for the Smith file. You can swap between the two files without losing calibrations.

<img src="doc/dt-lite/smith-chart.png" width="240" alt="Smith Chart on DipStick Lite">

**User manual:** [DipStick Lite User Manual (PDF)](doc/DipStick-Lite-User-Manual.pdf).

| Menu | Antenna Check | Tune Mode | SWR Chart | Cable Check | Coax Test | Calibrate |
|---|---|---|---|---|---|---|
| ![Menu](doc/dt-lite/menu.png) | ![Antenna Check](doc/dt-lite/antenna-check.png) | ![Tune Mode](doc/dt-lite/tune.png) | ![SWR Chart](doc/dt-lite/swr-chart.png) | ![Cable Check](doc/dt-lite/cable-check.png) | ![Coax Test](doc/dt-lite/coax-test.png) | ![Calibrate](doc/dt-lite/calibrate.png) |

**Coax Test** (Lite 0.6+ and DT-1.06+): measure a cable with its far
end open, then shorted, and it works out the cable's impedance (Z0), with no
length or VF needed. Enter the real length first and it also works out the
velocity factor. Handy for odd or home-made transmission lines.

- **Install:** new to this? Follow the [step-by-step guide](INSTALL-Lite.md). In short, the same way as on the H4 (below), with `NanoVNA-H_DipStick-Lite-x.y.bin`.
  From the stock firmware, update (DFU) mode is under CONFIG → EXPERT SETTINGS → DFU.
  **On Windows the easiest way is the Windows kit** on the [Lite 0.16 release](../../releases/tag/lite-0.16): unzip it and double-click `install.bat`.
  **Use dfu-util on the H.** Many H units show *NVM size 64 KB* in
  STM32CubeProgrammer even though they have the full 128 KB, and
  STM32CubeProgrammer won't write a file bigger than the size it shows. dfu-util
  doesn't check, and Lite installs and keeps its calibrations on these units
  ([issue #89](../../issues/89)). If STM32CubeProgrammer shows 128 KB you can use
  it instead: back up 128 KB (size `0x20000`). The two dfu-util commands for the H
  are:
  ```
  dfu-util -d 0483:df11 -a 0 -s 0x08000000:131072 -U h-backup.bin
  dfu-util -d 0483:df11 -a 0 -s 0x08000000:leave -D NanoVNA-H_DipStick-Lite-x.y.bin
  ```
  Never flash the H4 file onto an H, or the Lite file onto an H4.
- **Update mode**: Menu → Settings → Firmware (press twice), or hold the jog
  button in while switching on.
- **Calibrations** already saved on your H aren't erased. DipStick Lite uses
  calibration slots 0 (HF ALL, 1.5 to 31 MHz), 1 (VHF/UHF) and 2 (LoRa/33cm);
  calibrate each range you use before trusting a reading.
- **Screen** and **Jog** under Settings turn the picture the other way up or
  reverse the jog, if your H is built differently.
- **Sweep points:** 101 per sweep (Antenna Check, SWR Chart, Cable Check, Coax
  Test, calibration), the same as stock firmware on the H; the H4 version uses
  201. Tune Mode measures one frequency over and over.
- **Features:** DipStick Lite is essentially feature-complete. The H's chip is
  nearly full (about 6 KB of its 96 KB left), so from here Lite gets bug fixes
  and small tweaks. New features go to the H4 version first and come to Lite
  only if they fit. The H4 still has room to grow.

## Other hardware: NanoVNA-F V2 (experimental)

Have a SYSJOINT **NanoVNA-F V2** (4.3" screen, up to 3 GHz)? A port is under way
in [`NANOVNA_F_V2/`](NANOVNA_F_V2/): DipStick as its own firmware for that board,
installed through the unit's own update drive. The current experimental build,
**V0.17**, is a pre-release on the Releases page. There are two files: Rev.D
boards take `NanoVNA-FV2_DipStick-V0.17.bin`, Rev.C boards take
`NanoVNA-FV2-RevC_DipStick-V0.17.bin` (the stock firmware's About screen shows
which you have on its Hardware line). Rename the file to `update.bin` and copy it to the
update drive. F V2 units are built with several different LCD panels: check the
screen ID note in its README before you install. Its README has the full install steps, how to go back to the stock
firmware, and what is known about the hardware.

**User manual:** [DipStick for NanoVNA-F V2 User Manual (PDF)](doc/DipStick-FV2-User-Manual.pdf).

**NanoVNA-F V3:** there is an experimental build for it,
`NanoVNA-FV3_DipStick-V0.2.bin`, as a pre-release. Nobody on the project has a
V3: it was written from what the V3's stock firmware sends to its chips and
checked against that firmware in an emulator. The first build, V0.1, has run on
one real V3 (a Rev.B board with MAX-type synthesizers, screen ID 008000, tested
by anribeson): the screen and touch work, it calibrates, it read known antennas
and a 50 ohm load correctly, and going back to the stock firmware worked.
V0.2 has also run on a Rev.D board with LMX-type synthesizers (tested by DirtyOptics): calibration, Antenna Check, Multi-band Scan and Cable Check worked. If you own a V3 and
are willing to test, read [the V3 section of the port's README](NANOVNA_F_V2/README.md#nanovna-f-v3-experimental-build) first.

The F V2 ships with closed firmware. It most likely should have been open source
from the start: the NanoVNA-F before it ran a FreeRTOS version of edy555's GPL
NanoVNA firmware, and that source [was published](https://github.com/flyoob/NanoVNA-F).
Anyway, now it has open firmware: this port, along with everything we learned
about the board.

## Other hardware: the original NanoVNA-F (experimental)

Have the **original NanoVNA-F** (the 4.3" unit by BH5HNU / Deepelec, also sold as the
**DeepVNA 101**)? It has its own DipStick build, **[V0.2](../../releases/tag/f-0.2)**:
`NanoVNA-F_DipStick-V0.2.bin`. It has the same screens as the F V2 build and covers 50 kHz
to 1.3 GHz. It is **not** for the NanoVNA-F V2 or V3.

Nobody on the project owns one, so it was built from the maker's published source
([flyoob/NanoVNA-F](https://github.com/flyoob/NanoVNA-F), GPL v3) and tested by its owners.
On the first day it ran on six units, hardware 2.3, 3.1 and 3.2: calibration, a 50 ohm
load, and antennas compared against a RigExpert, another NanoVNA and the stock firmware
(tested by bazatheman0, rioent, R1ch1e-Lee, N7SIX, Flying-Pit and dylanmc, issue #52).
Since then one owner has reported hardware 2.2 working as well (viamarit). V0.2 adds the
knob and the battery gauge on hardware 3.2 (the DeepVNA 101 with the knob), and two 3.2
units passed every check of its last test (Mikahertz and N7SIX).
**Not working yet:** hardware 3.1 units whose bootloader says v2.0.1 and asks for `update2.bin`.
They have a different processor and need a port of their own, so check the bootloader version
before installing. **Colors inverted** (a black background with green keys)? Run the
[hardware check file](../../releases/tag/f-check-1) and post a photo of its screen in issue #52.
There is no USB link to PC programs yet.

Install it like the F V2 build: rename the file to `update.bin`, hold the middle key while
switching on, copy it to the drive that appears. Details and how to go back to stock:
[NANOVNA_F/README.md](NANOVNA_F/README.md).

## Other hardware: NanoVNA V2_2 (SAA-2N)

Have a **NanoVNA V2_2** (for example the Zeenko SAA-2N, 4" screen, up to 3 GHz)?
**ukbodypilot** ported DipStick to it, on the open NanoVNA V2 firmware, and his
port now lives in this repository as well, in [`NANOVNA_V2/`](NANOVNA_V2/)
(PR #225). **For now, download it from his page,**
[ukbodypilot/NanoVNA-V2-DipStick](https://github.com/ukbodypilot/NanoVNA-V2-DipStick/releases),
and report its bugs there.

**Official support here is on the way.** The V2 firmware uses a small library,
mculib, that has no license, so nothing built with it can be released from this
repository. DipStick is rewriting those parts as its own GPL code, one piece at
a time, each checked against the original: everything but the DMA sampling is
done ([progress](https://github.com/HamRadioDude/NanoVNA-DipStick/blob/v2-own-libs/NANOVNA_V2/hal/README.md)).
When it is finished, a test file goes out here for ukbodypilot and every SAA-2N
owner to try, with ukbodypilot credited as the port's author.

## Features

- **Portrait, ports on top**, like a handheld analyzer. Big, smooth text
  (Atkinson Hyperlegible) that's easy to read at arm's length.
- **Calibration wizard**: an arrow points at PORT 1, then OPEN, SHORT, LOAD.
  If you attach the wrong part it tells you ("That reads like an OPEN").
  Calibrations are saved by range: HF all bands, VHF/UHF, LoRa/33cm, or one band.
- **Antenna Check**: large SWR at your target frequency with a five-square rating,
  the best SWR and where it is (flagged when the dip is past the sweep edge),
  impedance at the target, 2:1 bandwidth, SWR at both band edges, and a
  **lengthen / shorten** hint. **MODE** (tap it or push the jog) moves the
  target to the CW, digital, SSB, AM or FM part of the band plan for your
  ITU region (Settings → ITU region).
- **Band presets**: 160m to 23cm, LoRa 433/868/915, Airband, MURS, Marine,
  GMRS/FRS and CB. Each shows which saved calibration covers it.
- **Band ▲ / ▼**: the arrow keys either side of BAND in Antenna Check step to
  the next band (30m → 20m, 10m → 6m), no menus.
- **Charts**: SWR, Smith (with the 2:1 circle) and R + jX across the band, with
  a marker you move with the jog or a tap: frequency, SWR, impedance and
  return loss at the marker.
- **Cable Check**: coax length (feet or metres, from the coax type's velocity
  factor: pick a cable from the list, or type your own), loss on the band you're using, a loss table for every band from
  160m to 70cm plus LoRa 868 and 915 (with a LoRa calibration), also per
  100 ft / 100 m, and whether the far end is open or
  shorted, with the distance to a short.
- **Coax Test**: a cable's impedance (Z0), measured with the far end open and
  then shorted (Z0 = square root of Z open x Z short, so no length or VF
  needed). Enter the real length and it also works out the velocity factor;
  USE VF saves it as Cable Check's custom VF. Handy for unmarked coax and
  home-made transmission lines.
- **Multi-band scan**: best SWR and frequency in every band of a group, for
  multiband antennas, each with a rating of up to five squares.
- **Tune Mode**: one frequency, live. Big SWR with a five-square rating, impedance, series L or C, return
  loss, |Z|, phase and Q, and an SWR meter with a best-seen mark, for adjusting a tuner, a whip or
  a matching network. Jog or the - / + keys move the frequency, or press FREQ
  to type one in (e.g. 14.074 MHz).
- **SD card backup** (H4 hardware 4.3 and later): Settings > Back up to SD saves
  every calibration to the card's `DIPSTICK` folder; Restore from SD brings them
  back. With nothing calibrated, DipStick loads them from the card on first start.
- **Saved Results**: SAVE a reading in Antenna Check (the newest 10 are kept),
  then COMPARE draws it under a live sweep of the same band: before and after
  a trim, a storm or a new feedline.
- **Starter calibrations built in** (HF, VHF/UHF, LoRa/33cm), so a freshly
  flashed H4 measures straight away. They are approximate and say STARTER;
  calibrating a range with your own kit replaces its starter. (Before DT-1.03
  they had OPEN and SHORT swapped; see the changelog. Always do your own.)
- **Help pages**: tap a screen title with a **?** for what the screen does.
- **75 Ω reference** (Settings) for TV coax and 75 Ω antennas.
- Powers up on the **last band you used**.
- **Five themes**: DT (black and yellow), Night red, Daylight, Phosphor green,
  Colorblind-safe. Plus brightness, screen orientation, jog direction, touch
  calibration, generator chip and firmware update mode in Settings.
- Warns when nothing is connected, when the response is flat (dummy load or
  lossy coax), and when there is no calibration.
- A small easter egg, hidden on the About screen.

## Install

Hardware: **NanoVNA-H4** (STM32F303, 4" screen). For the 2.8" NanoVNA-H, see
*DipStick Lite* above.

Flashing can't damage an H4: the update (DFU) mode is built into the chip and
can't be erased, so a flash that goes wrong is always recoverable (see
*If it won't start* below). DipStick is a test release and, like any
third-party firmware, you install it **at your own risk**.

**Before you start**

1. Download `NanoVNA-H4_DT-x.y.bin` from [Releases](../../releases). Check its
   SHA-256 against the one on the release page, and make sure it is the **H4**
   file (the NanoVNA-H file gives an H4 a blank screen).
2. Charge the H4 and use a good USB data cable. Don't unplug it while flashing.
   Not sure the cable carries data? Plug the unit in while it is running
   normally and look for a new serial port. Nothing new means a charge-only cable.
   - Windows: a new COM port in Device Manager → Ports.
   - Mac: `ls /dev/cu.usbmodem*`
   - Linux: `ls /dev/ttyACM*`
3. Put the H4 in update (DFU) mode. The screen stays dark.
   - From DipStick: Settings → Firmware update (press twice).
   - From the stock firmware, for a first install: CONFIG → EXPERT SETTINGS →
     DFU → RESET AND ENTER DFU.
   - Or hold the jog button in while switching on.
   - Or, with it plugged in and running, open its serial port in a terminal
     program (for example `screen /dev/cu.usbmodem*` on a Mac) and type
     `reset dfu`, then Enter. This works from stock NanoVNA-D and from DipStick.

**Choose a flashing tool**

| | dfu-util | STM32CubeProgrammer |
|---|---|---|
| Runs on | Linux, Mac, Windows | Windows, Mac, Linux |
| Works on | every H4 | only H4s that show **256 KB** (see step 2) |
| How | three commands | point and click |

Not sure? Use dfu-util: it works on every H4, and you don't need to know
whether yours is a 128 KB or a 256 KB unit.

**dfu-util**

1. Install it:
   - **Linux**: `sudo apt install dfu-util` (Debian, Ubuntu, Raspberry Pi OS),
     `sudo dnf install dfu-util` (Fedora) or `sudo pacman -S dfu-util` (Arch).
   - **Mac**: `brew install dfu-util`.
   - **Windows**: unpack the
     [dfu-util binaries](https://dfu-util.sourceforge.net/releases/dfu-util-0.11-binaries.tar.xz)
     (7-Zip opens `.tar.xz`) and run the commands below in its `win64` folder.
2. With the H4 in update mode, check that dfu-util sees it:
   ```
   dfu-util -l
   ```
   It should list a device `[0483:df11]`. If it doesn't:
   - **Linux**: if it lists the device but can't open it (`LIBUSB_ERROR_ACCESS`
     or a permission error), put `sudo` in front of this command and the two
     below.
   - **Windows**: install the WinUSB driver for "STM32 BOOTLOADER" with
     [Zadig](https://zadig.akeo.ie/), then try again.
   - **Any system**: check the cable carries data and the screen is dark
     (update mode).
3. Back up (firmware, settings and calibrations):
   ```
   dfu-util -d 0483:df11 -a 0 -s 0x08000000:262144 -U h4-backup.bin
   ```
4. Flash:
   ```
   dfu-util -d 0483:df11 -a 0 -s 0x08000000:leave -D NanoVNA-H4_DT-x.y.bin
   ```
   On a Mac, dfu-util can stop at `Transitioning to dfuMANIFEST state` and not
   return. If it shows `File downloaded successfully` and the screen has come
   back on, the flash is done: press Ctrl-C.

**STM32CubeProgrammer** (free from ST)

1. Choose **USB**, then **Connect**.
2. Look at **Target information → NVM size**:
   - **256 KB**: carry on below.
   - **128 KB**: stop here and use dfu-util instead. CubeProgrammer won't write
     DipStick on these (*"Operation exceeds memory limits"*), and may not back
     up your calibrations either. See *128 KB units* below.
3. **Back up**: on the Device memory tab, address `0x08000000`, size `0x40000`
   (256 KB), **Read**, then **Save as** `h4-backup.bin`.
4. **Erasing & Programming**: the `.bin`, start address `0x08000000`,
   **Start Programming**. Leave "Full chip erase" unticked (it wipes your
   calibrations), and never change the **Option bytes** (that can lock the chip).

**After flashing**: switch it off and on. Check Settings → Generator chip
matches your H4's oscillator chip; updates can reset it. Most new units are
MS5351; hardware version **4.4_ZK** (on the back label) is **SWC5351**.

### 128 KB units

The H4's chip comes in a 128 KB and a 256 KB version made from the same silicon;
ST only guarantees the first 128 KB on the cheaper one. Every H4 build, stock
NanoVNA-D included, uses the full 256 KB (settings and calibrations live at the
top of it), so these units already rely on that memory, and they normally work.
STM32CubeProgrammer shows which one you have, and it is the only tool that
cares: dfu-util flashes both the same way, so with dfu-util you don't need to know.
DipStick has been tested on 256 KB units; on a unit that reports 128 KB it is
**at your own risk**. One 128 KB unit has been reported to lose its
calibrations when switched off (issue #34): DipStick checks every save, and
tells you on the Calibrated screen when the flash did not keep it. If yours
does this, please add your hardware version to that issue.

### If it won't start

Hold the jog button in while switching it on: the screen stays dark and the H4
is in update mode. Flash your backup (`h4-backup.bin`, the same way you flash
DipStick), DipStick again, or the H4 file from
[NanoVNA-D releases](https://github.com/DiSlord/NanoVNA-D/releases).

### Do I need to load calibrations?

No: you can measure straight away. What you start with depends on what was
already there:

| Your H4 before installing | What DipStick does on first start | Shown as |
|---|---|---|
| Already running DipStick 0.8 or later | Keeps your calibrations | your ranges |
| Stock firmware that keeps calibrations where NanoVNA-D does (1.2.50 does), or DipStick 0.6, with a calibration saved (most new H4s ship with one) | Imports it once | **IMPORTED** |
| Older stock firmware that keeps them elsewhere (1.1.01 does) | Imports nothing: calibrate each range you use | **STARTER** until you do |
| An SD card with a `DIPSTICK` folder of `.CAL` files in it | Loads them, if nothing else was found | **FROM SD** |
| Any range still without one (HF, VHF/UHF, LoRa/33cm) | Uses the built-in starter for it | **STARTER** |

Bands outside those ranges (23cm) show **NO CAL** until you calibrate them:
that is normal, not a fault. Press **CAL** on the band (or Main menu →
Calibrate) and follow the arrow: OPEN, SHORT, LOAD with the kit that came with
the H4. About a minute per range, and every band in the range is then ready.

STARTER, IMPORTED and FROM SD calibrations come from another unit (or the
factory's full-range one): they work, but are rough. For the best readings, calibrate each range
you use with your own kit and cables. Then **Settings → Back up to SD** keeps a
copy on the card.

Keep your calibrations when flashing: use the `dfu-util` command above as it
is, or don't tick "Full chip erase" in STM32CubeProgrammer.

To go back to stock, flash your backup or the H4 file from
[NanoVNA-D releases](https://github.com/DiSlord/NanoVNA-D/releases).

**What's different from stock in the H4 build:** from DT-1.0 there is no
Classic Mode: the NanoVNA-D graph screens, menus and keypads are not built, and
DipStick draws everything (that freed about 30 KB for the features above).
Sweeps go up to 201 points instead of 401 (plenty for antennas; Multi-band Scan
uses 51 per band, Tune Mode one frequency), and the serial
console on the internal header pins is off. USB is unchanged, so PC programs
like NanoVNA-Saver and NanoVNA-App connect as usual and can still drive full
sweeps. For the stock screens or 401-point lab work, flash stock NanoVNA-D.

## Quick start

1. **Main menu → Calibrate → HF all bands.** Follow the arrow: OPEN, SHORT,
   LOAD on PORT 1 (top right with the ports facing up). About a minute, once.
   (You can skip this at first: the STARTER calibration gives rough readings.)
2. **Antenna Check → BAND → HF → 20m.** Read the big number. The ▲ / ▼ keys
   either side of BAND step to the next band.
3. Turn the jog to move the target frequency, follow the SHORTEN / LENGTHEN
   hint, sweep again.

Calibrate at the point where your antenna connects (the end of your cable or
adapter). Redo it when you change cables or adapters.

## Controls

| | Jog up / down | Jog press | Jog long press |
|---|---|---|---|
| Lists | move selection | open | back |
| Antenna Check | move target frequency | main menu | main menu |
| Tune Mode | move frequency | next step size | main menu |
| Frequency pad | | enter as MHz | back to Tune Mode |
| Charts | move marker | next chart | main menu |
| Cable Check | coax type | measure | main menu |
| Help pages | | back | back |

Hold the jog up or down to keep moving; the longer you hold, the faster it
goes. The soft keys along the bottom and the list rows also work by touch. In
Antenna Check, tap the TARGET row to put the target back at the band center;
on a chart, tap to put the marker there. Tap a title with a **?** for help.
(Holding the jog *in* at power-on enters DFU update mode on the H4.)

## Building

```
git clone https://github.com/HamRadioDude/NanoVNA-DipStick.git
cd NanoVNA-DipStick
make TARGET=F303          # build/H4.bin  (DipStick, NanoVNA-H4)
make TARGET=F072          # build/H.bin   (DipStick Lite, 2.8" NanoVNA-H)
```
Needs `arm-none-eabi-gcc` (tested with 13.2). Run `make clean` between the two
targets.
With the unit in update mode, `make TARGET=F303 flash` (or `TARGET=F072`) writes
the build with dfu-util.

### Source map

| File | What it does |
|---|---|
| `vna_modules/dt_ui.c` | Portrait interface: navigation, jog/touch input, calibration wizard, multi-band scan, Cable Check, help |
| `vna_modules/dt_screens.c` | Draws each screen from a plain data model; themes |
| `vna_modules/dt_gfx.c` | Display list rendered in strips, anti-aliased text |
| `vna_modules/dt_analyzer.c` | SWR dip analysis, cable length / loss, 75 Ω reference, band presets, saved-calibration lookup |
| `vna_modules/dt_plot.c` | What the H4 build keeps of `plot.c` (DipStick draws every screen) |
| `vna_modules/dt_starter.c` | Built-in starter calibrations (generated data) |
| `vna_modules/dt_fonts.c` | Generated font bitmaps (see `tools/dtfont.py`, `vna_modules/FONTS-LICENSE.md`) |
| `vna_modules/dtl_ui.c` | DipStick Lite (NanoVNA-H): every screen, drawn with the stock LCD text and fill functions |
| `tools/sim/dt_sim.c` | PC simulator: runs the real UI and analyzer code against a simulated antenna, cal parts, jog, touch and LCD |

### Testing on a PC

```
cd tools/sim
gcc -O1 -w -I../.. -I../../vna_modules -o dt_sim dt_sim.c ../../vna_modules/dt_screens.c \
    ../../vna_modules/dt_gfx.c ../../vna_modules/dt_fonts.c -lm
mkdir -p out && ./dt_sim
```
It walks every screen and path (calibration with wrong parts, bands, multi-band
scan, charts, a simulated coax for Cable Check, settings, help) and saves
screenshots to `out/`.

DipStick Lite has its own simulator, which also checks that a sweep redraws the
screen in place without blanking it:
```
cd tools/sim
gcc -O1 -w -o dtl_sim dtl_sim.c -lm
mkdir -p out_lite && ./dtl_sim
```

## Thanks, RigExpert

RigExpert wrote a careful review of DipStick:
[A close look at the DipStick firmware](https://rigexpert.com/news/a-poor-mans-rigexpert-a-close-look-at-the-dipstick-firmware-for-nanovna-h4-december-11-2026-%C2%B7-rigexpert-ukraine-dipstick-makes-the-nanovna-h4-much-easier-to-use-but-it-does-not-turn-it-i/).
Thank you. Their main point is right: DipStick changes the screen, not the
instrument. This project is not affiliated with RigExpert.

## Credits and licenses

- Firmware: GPL v3 or later, same as NanoVNA-D. See the source headers.
- NanoVNA-D by DiSlord; original NanoVNA by edy555 (ttrftech).
- Power-on band and CB / 23cm presets: ideas from
  [NanoAnalyzer](https://github.com/pcpackrat/NanoAnalyzer) by pcpackrat.

### Contributors

Thank you to everyone who has tested, reported and built DipStick.

**Code and documents**

- **whelgeson**: the coax list and custom velocity factor in Cable Check
  (PR #8), the dfu-util fix for "Operation exceeds memory limits" (issue #7), and
  Antenna Check MODE targets with ITU region band plans (PR #12).
- **ukbodypilot**: the NanoVNA V2_2 port, the `DT_V2` build option (PR #14) and
  a port's own port picture (PR #21); and the same port brought into its own
  folder here, run on his unit (PR #225).
- **ruchirguitar**: on Lite, HF Overview (PR #43), hold the jog to keep moving
  (PR #41), the Power on setting (PR #42) and the hidden-row tap fix (PR #39);
  and USB screenshots that came out scrambled in portrait (PR #40).
- **raveofthewaves**: the calibration-screen overflow, found by running the
  simulators under sanitizers (PR #38); Lite's test and size tools (PR #58),
  smaller build (PR #59) and faster text drawing (PR #61); `touchcal` and
  `touchtest` over USB (PR #60); the `capture` hang reports (issue #80); and
  the project's housekeeping: current build actions pinned to exact versions,
  the storage tests run under sanitizers, pinned Python tools and the testing
  guide in CONTRIBUTING (PRs #171, #172, #222, #234 to #237).
- **olibob**: the NanoVNA-F V2 build for Rev.C units (PR #47) and the call sign
  on its main menu (PR #55), both run on a Rev.C unit.
- **tanganyika**: the UK 60m allocation for ITU Region 1 (PR #78), the main
  menu's missing Coax Test note (PR #75), and one dfu-util section for every
  system, with Linux steps (PR #81). Under review: 8 KB of memory freed on the
  H4 (PR #224), a 4m band (PR #77) and a Resonance screen (PR #76).
- **Specter242**: the fix for PC programs freezing the H4 (pull request #35),
  the board name that lets NanoVNA-Saver sweep Lite to 1.5 GHz (PR #36), and the
  time limit on waiting for a touch to lift (from pull request #37).
- **pid1**: on Lite, the Settings submenu (PR #98) and list keys that move a
  page at a time (PR #96); finding, tracing and testing the `touch` and
  `release` hang (issue #93); hardware runs of Lite 0.13 and 0.14; and install
  and build fixes in this README (PRs #91, #92).
- **bazatheman0, rioent, R1ch1e-Lee, N7SIX, Flying-Pit, dylanmc**: ran the original
  NanoVNA-F hardware check and the first DipStick build for it on their own units,
  within hours, with photos and comparisons (issue #52).
- **chevybowtie**: ADS-B 978 and 1090 in Antenna Check, in the F V2 build from
  V0.17 (from pull request #104).
- **qetuo**: testing and issue reports (band arrows into uncalibrated bands,
  button outlines on the dark themes, SWR at target as the main reading,
  23cm calibration check) and generator chip research (PR #6).

- **KJ5HST**: a review of the H4 build by reading, simulating and testing on a
  4.4_ZK (issues #120 to #130), and the fixes that came from it, now in the
  DT-1.17 test builds: "This band only" picks a slot that does not overwrite
  another band's calibration and asks before replacing one (PR #140), band
  names in the calibration list, and the factory calibration kept through an
  install. Also the storage layout proposal for a future version (issue #147).
- **romeo-echo-mike**: the automatic build for the NanoVNA-F V2, V3 and
  NanoVNA-F (PR #169), and a series of NanoVNA-F V2 measurement and calibration
  fixes under review (PRs #161 to #205).
- **slagathor34**: NanoVNA-F V2 Rev.D start-up hardening and synthesizer start
  fixes (PRs #153, #154), the Saved Results label overrun (PR #152), and the
  Rev.D brightness, landscape, call sign and USB console work (PR #160), all
  under review.
- **eriksalo**: the experimental port to the Zeenko LiteVNA 64, and its
  maintainer (PR #150, issue #25).
- **chrismyers2000**: a USB serial port and console for the NanoVNA-F V2,
  tested on a Rev.C unit (PR #211, under review).
- **robiaman**: knob and battery reports on a DeepVNA 101 with hardware 3.2,
  and his own improvements for that board (issue #52, PR #241).
- **Sidpatchy**: an experimental build of full DipStick for the 2.8" NanoVNA-H
  (PR #101). **Waffleslop**: an installer script for the H4 (PR #90).
  **thombowles**: a Signal Generator screen for the H4 (PR #114).
  **uzzambutt**: extended charts and themes for Lite (PR #112). All under
  review.

**Testing and reports**

- **NickLD**: found and measured the LoRa/33cm calibration fault on a 2.8" H,
  and confirmed the fix (issue #72).
- **Damien0505**: found and traced the OPEN-step warning on units with a small
  raw signal (issue #45).
- **cbyrdmo**: ran DT-1.14 and DT-1.15 on a real H4 (issue #73).
- **anribeson**: asked for the NanoVNA-F V3 port and was the first to run it on
  a real V3 (issues #50, #53). **DirtyOptics**: the first V0.2 report, on a
  Rev.D unit (issue #53).
- **sorensandvold-spec**, **SergiuEpure** and **M0MBN**: NanoVNA-F V2 screen and
  update reports, and tests on units with other screens and Rev.C boards
  (issues #30, #33, #49).
- **pelakuti**, **timborn** and **Steven80808**: working reports from other
  units (issues #85, #82, #46).
- **K7BUX**: NanoVNA-Saver failing on the H4 (issue #29).
- **dtpoirot-git**: the touch calibration tap fault (issue #19) and macOS
  install reports (issues #16 to #18, #57).
- **Diaz-762**: the battery percentage on Lite (issue #15).
- **Mesh Dealer Dave** (MeshedUpMeshHead): reporting the 128 KB flashing
  problem with a clear log (issue #7).
- **k2ece** and **ensjens**: reporting the upside-down touchscreen (issue #5).
- **Kalib-KN4V**: reporting the upside-down screen on ST7789 NanoVNA-Hs (issue #9).
- **coreymckay4433** (YouTube): the idea for Coax Test (impedance and velocity
  factor of a cable).
- **superLost2**: a DipStick Lite right-edge text-clipping regression check (PR #87).
- **TrashHauler**: round after round of DT-1.17 test builds on an H4 4.4_ZK,
  starting from a stock backup each time, and the band list that named the
  wrong slot (issue #176).
- **alekm**: a full run of the DT-1.17 test 4 checklist on hardware 4.2, and
  the finding that calibrations from older stock firmware are not imported
  (issue #176).
- **Flying-Pit**, **N7SIX**, **Mikahertz**, **fredzo** and **SP6VWN**: the
  battery reading and the knob on the original NanoVNA-F and DeepVNA 101,
  with probe runs, videos and measurements on hardware 3.1 and 3.2
  (issue #52).
- **G4KCM**: ran the two NanoVNA-F V2 Rev.D test files that narrowed down a
  start-up fault (issue #189).
- **AlainTH**: Lite reports on a 2.8" H, including the Smith chart freeze
  (issues #118, #180). **eto07eto-rgb**: the Lite freeze reports (issue #186).
- **BUSHA** and **apirkle**: ran the LiteVNA 64 port on a second and a third
  unit, and apirkle found a way back to the stock firmware that worked
  (PR #150).
- **WhiteElf**: hardware notes on the NanoVNA-F V2 Rev.C3 (issue #214).

Want to help? See [CONTRIBUTING.md](CONTRIBUTING.md).

### Supporters

DipStick is free. Thanks to everyone who supports the channel on
[Buy Me a Coffee](https://buymeacoffee.com/hamradiodude): you keep projects
like this going.

### Licenses and sources

DipStick is free software under the GNU General Public License, version 3 or
later ([LICENSE](LICENSE)), like NanoVNA-D. Every firmware file on the
[releases page](https://github.com/HamRadioDude/NanoVNA-DipStick/releases)
is built from the tagged commit of its release, so the exact source of any
file is always here.

What DipStick builds on, and under which licence:

| Part | Licence | Where |
|---|---|---|
| NanoVNA-D by DiSlord, from the original NanoVNA by edy555 | GPL v3 or later | this repository (copyright headers kept in each file) |
| ChibiOS (H4 and Lite) | GPL v3 (RT) and Apache 2.0 (HAL) | `ChibiOS/` |
| FatFs (SD card) | FatFs licence (BSD style) | `FatFs/` |
| The original NanoVNA-F's radio code, from the maker's public source | GPL v3 or later | `NANOVNA_F/` |
| NanoVNA V2 port (ukbodypilot) | see [NANOVNA_V2/README.md](NANOVNA_V2/README.md#licences-and-credits) | `NANOVNA_V2/` |
| AetherVNA by the AetherSDR project: the hardware layer of the LiteVNA 64 test build | GPL v3 or later | `LITEVNA64/aether/` on the `litevna64-test1` branch |
| Text: Atkinson Hyperlegible by the Braille Institute, Ohm sign from DejaVu Sans | SIL Open Font License 1.1 | `vna_modules/FONTS-LICENSE.md` |

**The Windows kits** also contain two programs that are not part of DipStick,
included unchanged from the official dfu-util 0.11 Windows binaries:
**dfu-util** (GPL v2 or later) and **libusb** 1.0.24 (LGPL v2.1 or later). Each
kit carries both licences. Their source code, in the exact versions included,
is on the [third-party sources](https://github.com/HamRadioDude/NanoVNA-DipStick/releases/tag/third-party-sources)
release.

**The NanoVNA V2 port** builds on mculib, which has no licence yet. Until
that is settled or mculib is replaced, no NanoVNA V2 firmware is released
from this repository. The replacement is under way: see
[the NanoVNA V2_2 section](#other-hardware-nanovna-v2_2-saa-2n).

- Original NanoVNA-D README: [doc/README-NanoVNA-D.md](doc/README-NanoVNA-D.md).

Not affiliated with RigExpert or any analyzer maker. Use at your own risk;
the NanoVNA puts out a very low-power signal and is not for transmitter power.

**Dude Tested** · 73
