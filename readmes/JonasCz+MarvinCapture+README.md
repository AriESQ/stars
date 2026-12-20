<p align="center"><img src="docs/images/logo.svg" width="128" alt="MarvinCapture logo"></p>

<h1 align="center">MarvinCapture</h1>
<p align="center"><b>An open-source user-space driver & application for DV and analog video capture using Pinnacle MovieBox USB "Marvin" devices (MovieBox 500-USB, 510-USB, 700-USB, 710-USB & MovieBox Classic)</b></p>

## Background

DV video from tape is increasingly hard to capture (ingest) on modern systems, on Windows 10 it still works, but all the existing hardware / driver / software combinations make it quite a buggy and frustrating experience. MacOS 26 has dropped support for FireWire entirely.

This is an attempt to fix that, by writing a new, modern, cross platform integrated driver and user-space capture application, targeting Pinnacle's MovieBox series of USB capture devices which feature a FireWire input for DV, in addition to analog.

These devices implement a lossless DV-to-USB bridge, i.e. the box **does not** perform any kind of compression or conversion. The DV data you get is what was sent by the camera. Performance is very reliable, the devices do not have any data loss or audio desync issues (test methodology below).

These are no longer made, although they are still available on second-hand markets, usually for reasonable prices (30-50€).

Pinnacle's driver internally calls these "Marvin", hence the naming.

## Features

Modern, native GUIs for Windows, Mac & Android, plus a flexible command-line application for Windows, Mac, and Linux, allowing video capture to various file formats, with options mostly focused on high quality archival and preservation.

![screenshot MacOS](docs/images/screenshot-mac.jpg)

**Apps & tools:**
* Native applications for Mac/Windows/Android
* Application for Android, (intended mostly for use with tapeless camcorder setups, does not have all features) ([screenshot](docs/images/MarvinCapture-android-screenshot.avif))
* Command-line interface for Mac/Windows/Linux, exposing all features that the GUI has and designed for automated use, exposing deck controls/capture actions, and timeouts. The GUI can also be launched via command line and given configuration and actions to execute.
* Playout (sending DV out, and analog out on devices with outputs) is not in the app yet: our FPGA images for it run on the hardware, the app support is being added.

**FireWire/DV**:
* DV capture, (dv/avi/mov, lossless and non-lossless options)
* HDV capture, including devices which Pinnacle didn't market as supporting it (ts/m2t/mov/mkv, lossless and non-lossless options)
* Scene-splitting by timecode
* Retry of bad sections: damaged stretches of tape are wound back, read again and merged on the fly
* Deck control, FF, REW, Play, Pause
* Automatic capture, rewind tape, start playback and capture until  recording end, or time limit

**Analog**:
* Composite / S-video capture, to uncompressed AVI or FFV1 + FLAC in MKV. YUY2 video (4:2:2, 8-bit) and 48 kHz stereo PCM, 16-bit.
* Auto-stop (timeout) on no input signal signal.
* Auto-stop after a time limit.

I use it for DV capture on Windows on a daily basis, so that part is well tested, other features, notably analog, are less tested.

## Supported hardware:

| Image | USB PID | internal name | model no | status |
|---|---|---|---|---|
| <a href="docs/images/500-usb.jpg"><img src="docs/images/500-usb.jpg" width="80" alt="500-USB"></a> | `0213` | Marvin-Lite | **500-USB** | supported, tested, DV/HDV/analog in |
| <a href="docs/images/510-usb.jpg"><img src="docs/images/510-usb.jpg" width="80" alt="510-USB"></a> | `0223` | Marvin-510 | **510-USB** | supported, tested, DV/HDV/analog in |
| <a href="docs/images/700-usb.jpg"><img src="docs/images/700-usb.jpg" width="80" alt="700-USB"></a> | `0212` | Marvin-CR | **700-USB** | supported, tested, DV/HDV/analog in |
| <a href="docs/images/710-usb.jpg"><img src="docs/images/710-usb.jpg" width="80" alt="MovieBox Plus 710-USB"></a> | `0224` | Marvin-710 | **710-USB** | untested, but probably works, DV/HDV/analog in |
| <a href="docs/images/moviebox-deluxe.jpg"><img src="docs/images/moviebox-deluxe.jpg" width="80" alt="MovieBox Deluxe"></a> | `0206` | Marvin-classic | **MovieBox Deluxe** | supported, tested, DV/analog in, HDV untested. Note a 3.3v power brick is required, not USB powered. |

These boxes were variously sold as Pinnacle Studio MovieBox USB, Pinnacle Studio MovieBox HD, Pinnacle Studio MovieBox Ultimate, Pinnacle Studio MovieBox Plus, and possibly others, with variations in which combinations of hardware and software were included.

Pinnacle also made some devices which are not supported:

* **MovieBox DV**: Analog to DV converter box, lacking USB. This one has a square shape similar to the 700 and deluxe, in silver.
* **MovieBox USB**, **Dazzle**: Analog to USB, no DV inputs. Also available in a square shape, or triangle with attached USB cable, don't buy any of these for use with this project.

**Hardware details**:

All devices I've looked are exactly the same hardware:
* Video decoder SAA7113H
* Video output DAC ADV7179 (classic, 700, 710).
* Audio ADC/DAC EMP202 (Capture, as well as output on devices that have output)
* FireWire Agere FW323-06 (Classic), LFW3226-001 (500, 700), or LFW-3227-100 (510, 710 - beetle shaped devices). Functionally and interface-wise, these are all the same.
* FPGA Cyclone EP1C3T144
* USB Cypress Fx2lp, CY7C68013

All take the same FPGA image, uploaded on start. MarvinCapture uses its own FPGA images (`fpga/`) and its own FX2 firmware (`fx2fw/`), not Pinnacle's.

Internal Board/PCB photos: [docs/images/internal-board-pcb-photos](docs/images/internal-board-pcb-photos).

More details in [docs/reference/hardware.md](docs/reference/hardware.md). (of interesting note: the device implements a standard OHCI-1394 host controller on an FPGA, it can likely work with any Firewire-100 device and likely isn't limited to DV, although this project focuses on DV video)

## Installation & Usage

**Installers are on the [Releases page](https://github.com/JonasCz/MarvinCapture/releases/latest).** They are not code-signed (I don't want to pay for this), so each OS warns about them first, follow these steps to install anyway.

To check that a downloaded installer was built by this repository's GitHub Actions workflow (releases after 1.1), use the [GitHub CLI](https://cli.github.com): `gh attestation verify <file> --repo JonasCz/MarvinCapture`.

### macOS

Download and run the .pkg installer to install the GUI application and command line tools.

<details>
<summary>Notes for installing unsigned apps on MacOS. (MacOS refusing to install, offering "move to trash", etc.)</summary>
Needs an Apple Silicon Mac and macOS 15 or later. No installers are available for intel, although it should work if you build it yourself.

1. Download `MarvinCapture-<version>-macos-arm64.pkg`.
2. Double-click it. macOS refuses with "Apple could not verify ... is free of malware", because the installer isn't signed or notarised. Click **Done**, then open **System Settings > Privacy & Security**, scroll down to Security, click **Open Anyway** next to the installer's name and enter your password. (Since macOS 15, right-click > Open no longer gets past this.)
   Or in Terminal: `xattr -d com.apple.quarantine ~/Downloads/MarvinCapture-<version>-macos-arm64.pkg`, then double-click it.
3. Click through the installer. The app and the command-line tool are both selected; you can untick either.

This installs:

* `/Applications/MarvinCapture.app`
* `/usr/local/lib/marvincapture/` (`MarvinCaptureCLI`, its libraries, firmware) and the link `/usr/local/bin/MarvinCaptureCLI`, so `MarvinCaptureCLI` works in a new Terminal window.

If macOS says the app "is damaged and can't be opened" or offers to move it to the Trash, run `xattr -cr /Applications/MarvinCapture.app` and open it again. No driver or further device access permission is needed.

To uninstall: if you only installed the app, drag it to the Trash. Otherwise run `sudo /Applications/MarvinCapture.app/Contents/Resources/uninstall.sh` (or `sudo /usr/local/lib/marvincapture/uninstall.sh`), which removes the app and CLI, and the installer's records. Recordings and settings are kept.
</details>

### Windows

Download and run the installer, which will install the GUI, CLI, and associate the libusb driver with the device. The manufacturer's driver or software is not required.

<details>
<summary>Notes for installing unsigned apps ("Windows protected your PC", "Unknown publisher", etc.), and manual driver installation.</summary>

Needs 64-bit Windows 10 or later (Intel/AMD).

1. Download `MarvinCapture-<version>-windows-x86_64-setup.exe` (Windows on Arm: `...-windows-arm64-setup.exe`, built but not yet tested with the device). The browser may say it "isn't commonly downloaded": choose **Keep** (Edge: **...** > **Keep** > **Keep anyway**).
2. Run it. If SmartScreen says "Windows protected your PC", click **More info**, then **Run anyway**.
3. The prompt shows "Unknown publisher": click **Yes**. Admin rights are needed for the driver (Libusb, signed by Microsoft)
4. If Windows 11 **Smart App Control** is on, it may block the installer with no way to continue. It can only be turned off (Windows Security > App & browser control > Smart App Control), and not back on without resetting Windows; building from source is the alternative.

The installer puts the GUI, `MarvinCaptureCLI.exe` and the firmware in `C:\Program Files\MarvinCapture`, adds Start menu entries, and optionally a desktop shortcut and a PATH entry for the CLI.

It also installs the **WinUSB driver** for all five devices (500-USB, 510-USB, 700-USB, 710-USB, MovieBox Deluxe), using [libwdi](https://github.com/pbatard/libwdi) as [Zadig](https://zadig.akeo.ie/) does. Plug the device in before installing if you can; otherwise it should pick up the driver when you plug it in (replug it if it doesn't). The driver is generated on your PC and signed with a throw-away certificate that the installer adds to the trusted stores; no test mode or Secure Boot change is needed. It takes over from Pinnacle's own driver (`MarvinAVS64`), which stays installed. Untick "USB driver" to skip this, e.g. if you set up WinUSB with Zadig yourself ([docs/reference/windows-driver.md](docs/reference/windows-driver.md)).

To uninstall: Settings > Apps > Installed apps > MarvinCapture (or the Start menu entry). This also removes the WinUSB driver packages and certificates it added (untick "Remove the USB driver" to keep them); the device then goes back to Pinnacle's driver if that is installed, after a replug.

To go back to Pinnacle's driver without uninstalling: Device Manager > the device > Update driver > Browse my computer > Let me pick from a list > the Pinnacle entry for your model.
</details>

### Linux

A `.deb` for Ubuntu 22.04+ / Debian 12+ (amd64, arm64); CLI only, there is no Linux GUI. Install it with apt, which also pulls in libusb (`dpkg -i` doesn't):

```
sudo apt install ~/Downloads/marvincapture_<version>_amd64.deb
```

This installs `/usr/bin/MarvinCaptureCLI` (program, core library and firmware are in `/usr/lib/marvincapture/`) and two udev rules: one gives all users access to the capture devices, the other to `/dev/cpu_dma_latency` (see below), so no sudo is needed to capture. Unplug and replug the device after installing.

To uninstall: `sudo apt remove marvincapture`.

### Android:
* Install the APK from the releases section. Note that Android is less well tested as I don't use it myself. It is not in the Play Store because I don't want to pay for it.

## Reliability, performance & correctness

For best performance & reliability, the following are recommended (The GUI and CLI will also warn you about them):

### All systems:

Connect the device directly to a USB root port, not via a hub, to ensure it doesn't have to share bandwidth with other devices. The GUI and CLI will warn you when a potential hub connection is detected. You can also use a utlity like [usbtreeview](https://www.uwe-sieber.de/usbtreeview_e.html) (Windows) to check your USB ports.

### Linux:

Installing the .deb package installs everything that's needed.

<details>
<summary>Manual udev rule installation if building from source.</summary>

Requires a udev rule giving non-root users access to the USB device. The .deb package installs it; when building from source, add it yourself, then unplug and replug the device:

* `echo 'SUBSYSTEM=="usb", ENV{DEVTYPE}=="usb_device", ATTR{idVendor}=="2304", ATTR{idProduct}=="0213|0223|0212|0224|0206", MODE="0666", TAG+="uaccess"' | sudo tee /etc/udev/rules.d/60-marvincapture.rules && sudo udevadm control --reload && sudo udevadm trigger`

Also requires a udev rule allowing the application to disable the CPU C3 deep sleep / idle states. The .deb package installs it; when building from source, add it yourself. If this is not done, the application will warn about it and use a workaround (an active thread to prevent the CPU from entering power saving states, note this causes fan noise and heat):

* `echo 'KERNEL=="cpu_dma_latency", MODE="0666"' | sudo tee /etc/udev/rules.d/99-cpu-dma-latency.rules`
* `sudo udevadm control --reload && sudo udevadm trigger /dev/cpu_dma_latency`
</details>

### MacOS

* Works with no further actions.

### Windows

* Recommended to set power plan to "performance". The GUI will warn you if this is not set.

### Background

In my experience with writing and using this, this is already far more reliable, bug-free, and pleasant to use than all existing pure-firewire based DV capture solutions. No more random deck not detected and reboot required to get it back...

This has also been **extensively tested for correctness**, here meaning not losing data.

This is done with a Test-DVD containing QR codes, one per frame, encoding the frame number, and [Linear Timecode](https://en.wikipedia.org/wiki/Linear_timecode), also encoding the frame number, each frame looks like this:

<a href="docs/images/qr-code-frame.png"><img src="docs/images/qr-code-frame.png" width="180" alt="MovieBox Deluxe"></a>

We can play this DVD in a DVD player, with the output connected to the capture device under test. With this project, over a 60 minute test, both on analog inputs, and on DV (via a camcorder in "AV to DV" mode), we have 0 frames lost (frames missing, that are expected to be there), and 0ms of audio missing (undecodable by [LTCdump](https://github.com/x42/ltc-tools/blob/master/ltcdump.c)), and no audio sync drift of more than 1 frame in either direction.

This capture device is, in my testing so far, the only USB device and software that fully passes this test. (The pinnacle devices lock the sample clock to the incoming video clock, and do not drop or duplicate frames to resample the framerate). 

(Note that this test DVD generation, and testing tool is not part of this repo).

Note that the usual recommendation regarding USB devices still applies: avoid connecting it on a hub where it shares bandwidth with other devices (the UI and CLI will warn if it detects a hub). Although this is much less of an issue with DV than with analog, since the bitrate of DV is 25Mbps, which has plenty of margin with USB2's 480Mbps.

This readme, interface design, testing, and verification are all made by a human. However, reverse engineering of the manufacturer's driver, and this code, was made possible with extensive use of LLMs.

## Contributing

Pull requests are welcome, notes:
* AI-written code is acceptable, however it must have been tested by a human, for correctness and functionality.
* If you add support for new hardware, you must test with that hardware.
* If you add support for new output formats or any other features, you must test them thoroughly.

## Build

```powershell
scripts\build.ps1
```

builds everything (needs MSYS2 UCRT64 and the .NET 10 SDK; see
[docs/building.md](docs/building.md)) into `build\windows-x86_64\dist`:

```
build\windows-x86_64\dist\MarvinCaptureGUI.exe        the GUI
build\windows-x86_64\dist\MarvinCaptureCLI.exe        the command-line program
build\windows-x86_64\dist\marvin-core.dll             the core library
build\windows-x86_64\dist\firmware\                   our FPGA images
```

On macOS, `bash scripts/build.sh` builds everything (needs the Xcode Command
Line Tools and Homebrew's cmake, ninja, nasm, libusb and pkgconf; no Xcode) into
`build/macos-arm64/dist`:

```
build/macos-arm64/dist/MarvinCapture.app              the GUI (core, libusb and firmware inside)
build/macos-arm64/dist/MarvinCaptureCLI               the command-line program
build/macos-arm64/dist/libmarvin-core.dylib           the core library
build/macos-arm64/dist/firmware/                      our FPGA images
```

On Linux, `bash scripts/build.sh` builds the core and `MarvinCaptureCLI` into
`build/linux-x86_64/dist` (there is no Linux GUI yet).

The Android app (`gui/android`) is cross-built on Linux or macOS with
`scripts/build-android.sh` (needs the Android NDK and SDK and a JDK 17; see
[docs/building.md](docs/building.md#android)) into
`build/android/MarvinCapture-<version>-android.apk`.

On Windows the device needs the WinUSB driver: the setup installs it, or see
[docs/windows-driver.md](docs/windows-driver.md). Then either run
`MarvinCaptureGUI.exe`, or from `build\windows-x86_64\dist`:

```powershell
.\MarvinCaptureCLI.exe                                   # help and the device list
.\MarvinCaptureCLI.exe --rew --wait --play --capture out.dv --wait --rew --wait
.\MarvinCaptureCLI.exe -i composite --capture out.avi --wait wallclock=00:01:00   # analog, 60 s
```

The installers are built with `scripts/package-macos.sh` (.pkg), `scripts\package-windows.ps1`
(NSIS setup with the libwdi driver installer) and `scripts/package-linux.sh` (.deb, on
Linux) or `scripts/package-linux-docker.sh` (the .deb in an Ubuntu 22.04 container, from
any host with Docker), into `build/<os>-<arch>/installer`; see
[docs/building.md](docs/building.md#installers). The GitHub Actions workflow builds all of
them (Windows, macOS and Linux, x86_64 and arm64) and the Android APK on demand and can
publish a release; see [docs/ci.md](docs/ci.md).

## Software architecture

```
MarvinCaptureGUI (WinUI 3)  ──┐
MarvinCapture.app (macOS)   ──┼──▶  marvin-core  (marvin-core.dll / libmarvin-core.dylib / .so,
MarvinCaptureCLI            ──┘                   src/api/pin_api.h)
                                       └─ session engine (src/engine), file writers (src/sinks)
                                       └─ hardware layer (src/core) ──▶ libusb ──▶ device
```

## Documentation

**Using it**

| | |
|---|---|
| [docs/usage.md](docs/usage.md) | What this version does, running captures, diagnostics, proving no data was dropped |
| [docs/cli.md](docs/cli.md) | MarvinCaptureCLI: every option |
| [docs/retry.md](docs/retry.md) | Retry of bad sections |
| [docs/windows-driver.md](docs/windows-driver.md) | Windows: the USB driver |
| [gui/windows/README.md](gui/windows/README.md) | The Windows GUI |
| [gui/macos/README.md](gui/macos/README.md) | The macOS GUI |
| [gui/android/README.md](gui/android/README.md) | The Android app |

**Developers** (index: [docs/README.md](docs/README.md))

| | |
|---|---|
| [docs/building.md](docs/building.md) | Build script, output layout, FPGA images, tests, installers, repository layout |
| [docs/ci.md](docs/ci.md) | GitHub Actions build: installers for all platforms, releases |
| [docs/testing-required.md](docs/testing-required.md) | What still needs testing |
| [docs/reference/](docs/reference/) | How the device works: hardware, start-up, deck control, HDV, analog, and pages about the earlier version on Pinnacle's FPGA designs |
| [docs/handoff/](docs/handoff/) | Design notes and work logs: our FX2 firmware and FPGA images |

Note this documentation was written by an LLM, primarily for other LLM usage.

## Licence

**GNU Affero General Public License v3.0** ([LICENSE](LICENSE)). If you run a
modified version of this code as a network service, you must offer its source to
that service's users.

FFmpeg is linked statically under LGPL-2.1+ ([third_party/README.md](third_party/README.md)).

### Firmware

The FPGA images (sources in `fpga/`) and the FX2 firmware (sources in `fx2fw/`) are this
project's own and under the same licence. The images are built with Quartus; the ones the app
ships (listed in `scripts/app-images.sh`) are in git and go into `firmware/` next to the core
library. No Pinnacle bitstream or firmware is included or used.

The vendor driver binaries and installer are **not** included.
