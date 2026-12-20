# libre213x

[![CI](https://github.com/libre213x/libre213x/actions/workflows/ci.yml/badge.svg)](https://github.com/libre213x/libre213x/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/libre213x/libre213x)](https://github.com/libre213x/libre213x/releases)
[![crates.io](https://img.shields.io/crates/v/ms213xtool)](https://crates.io/crates/ms213xtool)

Free and Open Source firmware and CLI (`ms213xtool`) for MacroSilicon MS213x HDMI capture cards (MS2130, MS2131, MS2130S, MS2131S).

Browser flasher, config, and patcher: https://libre213x.org

> [!WARNING]
> Back up SPI flash before flashing. Flashing is at your own risk and may brick hardware.
> Independent project unaffiliated with MacroSilicon (USB VID `0x345F` kept for compatibility), provided as-is without warranty.

## vs Stock Firmware

- Bit-exact 1080p60 RGB24 on S-series via zero-framebuffer bypass (stock distorts color, adds ringing, and internally downscales 1080p30 RGB24 to 720p).
- Neutral YUY2, NV12, and MJPEG with sharpness off by default.
- Configurable no-signal mode (color bars, black, hold stream, OSD splash, or HUD).
- Live USB controls for config, EDID, audio mixer, and splash with optional flash save, plus 5.1 surround and UAC output on MS2131S.
- Reflash without unplugging, verified backup check before erase, and sector-only writes.

MS2131S 1080p60 RGB input, 2x crops (color bars: top ref, bottom capture):

| Test | HDMI<br>Ref | Stock<br>RGB24 | libre213x<br>RGB24 | Stock<br>YUY2 | libre213x<br>YUY2 |
|:---|:---:|:---:|:---:|:---:|:---:|
| **Color bars**<br><sub>ref / cap</sub> | ![ref](docs/img/bars_ref.png)<br><sub>dE76 0.00</sub> | ![stock rgb](docs/img/bars_stock_rgb.png)<br><sub>dE76 3.32</sub> | ![libre rgb](docs/img/bars_libre_rgb.png)<br><sub>dE76 0.00</sub> | ![stock yuy2](docs/img/bars_stock_yuy2.png)<br><sub>dE76 0.68</sub> | ![libre yuy2](docs/img/bars_libre_yuy2.png)<br><sub>dE76 0.34</sub> |
| **Edge step**<br><sub>40 -> 215</sub> | ![ref](docs/img/edge_ref.png)<br><sub>0.0%</sub> | ![stock rgb](docs/img/edge_stock_rgb.png)<br><sub>+22.9 / -22.3%</sub> | ![libre rgb](docs/img/edge_libre_rgb.png)<br><sub>0.0%</sub> | ![stock yuy2](docs/img/edge_stock_yuy2.png)<br><sub>+22.3 / -22.3%</sub> | ![libre yuy2](docs/img/edge_libre_yuy2.png)<br><sub>0.0%</sub> |
| **1px text**<br><sub>2x zoom</sub> | ![ref](docs/img/text_ref.png)<br><sub>4:4:4</sub> | ![stock rgb](docs/img/text_stock_rgb.png)<br><sub>halo + color</sub> | ![libre rgb](docs/img/text_libre_rgb.png)<br><sub>bit-exact</sub> | ![stock yuy2](docs/img/text_stock_yuy2.png)<br><sub>halo + 4:2:2</sub> | ![libre yuy2](docs/img/text_libre_yuy2.png)<br><sub>clean 4:2:2</sub> |
| **1px R/G**<br><sub>4:4:4 / 4:2:2</sub> | ![ref](docs/img/rg_ref.png)<br><sub>100.0%</sub> | ![stock rgb](docs/img/rg_stock_rgb.png)<br><sub>68.0%</sub> | ![libre rgb](docs/img/rg_libre_rgb.png)<br><sub>100.0%</sub> | ![stock yuy2](docs/img/rg_stock_yuy2.png)<br><sub>0.0%</sub> | ![libre yuy2](docs/img/rg_libre_yuy2.png)<br><sub>0.0%</sub> |

| MS2131S Mode (1080p) | Mean dE76 | Max RGB Err | 1px R/G Mod | Overshoot | Notes |
|---|---:|---:|---:|---:|---|
| HDMI Reference (source) | 0.00 | 0.0 | 100.0% | 0.0% | Original 1080p60 RGB |
| Stock RGB24 60 fps | 3.32 | 29.0 | 68.0% | +22.9% / -22.3% | Color error + edge ringing |
| Stock RGB24 30 fps | 3.32 | 29.0 | 0.0% | +4.0% / -6.3% | Internally downscaled to 720p |
| Stock YUY2/NV12 60 fps | 0.68 | 3.5 | 0.0% | +22.3% / -22.3% | Edge ringing |
| libre213x RGB24 60 fps | 0.00 | 0.0 | 100.0% | 0.0% | Bit-exact bypass |
| libre213x YUY2/NV12 60 fps | 0.34 | 1.9 | 0.0% | 0.0% | Neutral color, 0% ringing |

See [docs/vs-stock.md](docs/vs-stock.md) for root causes and details.

## Build

### Host CLI

- Prebuilt binaries (Linux/macOS/Windows, `x86_64` and `aarch64`): [GitHub Releases](https://github.com/libre213x/libre213x/releases)
- From [crates.io](https://crates.io/crates/ms213xtool) (requires Rust >= 1.85, plus `libudev` headers and `pkg-config` on Linux):

```sh
cargo install ms213xtool
```

- From source:

```sh
cargo build --release
cargo install --path host
```

### Firmware

Dependencies:
- `sdcc` >= 4.6.0
- `meson` >= 1.1
- `ninja`
- `python3`

```sh
meson setup build && meson compile -C build && meson test -C build
```

To build firmware and tests without the Rust CLI:

```sh
meson setup build-fw -Dhost=disabled && meson compile -C build-fw && meson test -C build-fw
```

Built images are written to `build/artifacts/`. See [firmware/README.md](firmware/README.md) for targets and [meson_options.txt](meson_options.txt) for options.

## Usage

Flashing, live config, and offline patching are also available in any [supported browser](https://developer.mozilla.org/en-US/docs/Web/API/WebHID_API#browser_compatibility) at https://libre213x.org.

For the `ms213xtool` CLI on Linux, install the udev rules for non-root access:

```sh
sudo install -Dm644 host/udev/71-libre213x.rules /etc/udev/rules.d/71-libre213x.rules && sudo udevadm control --reload && sudo udevadm trigger
```

Back up SPI flash, optionally patch defaults offline, and flash:

```sh
ms213xtool status -w
ms213xtool flash dump backup.bin --recovery
ms213xtool image inspect build/artifacts/ms2131s.bin
ms213xtool image patch build/artifacts/ms2131s.bin custom.bin -s nosig_mode=hold_stream --edid-preset 1080p60-2ch
ms213xtool flash write --backup backup.bin --reboot custom.bin
```

Live RAM controls on open firmware (persist to flash with `config save`):

```sh
ms213xtool config set nosig_mode hold_stream
ms213xtool tx blank
ms213xtool mixer set capture mix
ms213xtool config save
ms213xtool pattern smpte
ms213xtool reg read xdata 0xFF00 4
```

Recovery from `345f:0001` or Mask ROM:

```sh
ms213xtool flash write --in-recovery --no-backup-check --reboot backup.bin
```

> [!NOTE]
> If the board is unbootable, hold SPI NOR pin 2 (SO) to GND while plugging in USB to enter Mask ROM recovery.

Run `ms213xtool --help` or `ms213xtool <cmd> --help` for all commands and options.

## Docs

- [firmware/README.md](firmware/README.md): firmware targets and custom builds
- [host/README.md](host/README.md): `ms213xtool` CLI
- [tests/hw/README.md](tests/hw/README.md): Linux hardware test suite
- [docs/tested-boards.md](docs/tested-boards.md): board identification, verified hardware, and onboarding guide
- [docs/vs-stock.md](docs/vs-stock.md): stock firmware issues and root causes
- [docs/](docs/): hardware, register, video, audio, EDID, and USB/HID docs

## License

GPL-2.0-only ([COPYING](COPYING)).
