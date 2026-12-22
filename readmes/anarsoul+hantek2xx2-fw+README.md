# hantek2xx2-fw

An open firmware, in Rust on [embassy](https://embassy.dev), for the Hantek 2C42, 2C72, 2D42 and 2D72 handheld scopes.
It replaces Hantek's application and keeps Hantek's DFU bootloader, so the stock firmware can be put back.

It works as an oscilloscope and as a multimeter, and it can be controlled from a computer over USB.
[UNTESTED.md](UNTESTED.md) lists what was not tried on a device and [PLAN.md](PLAN.md) what is not done.
[docs/](docs/README.md) describes the hardware and the stock firmware.

- [MANUAL.md](MANUAL.md): how to use the scope with this firmware: the keys, the screens and the settings.
- [FLASHING.md](FLASHING.md): how to write the firmware, and how to go back to the stock firmware.
- [SIMULATOR.md](SIMULATOR.md): the virtual scope, this firmware on a computer.
- [docs/scpi.md](docs/scpi.md): the commands of the remote control.

> [!TIP]
> Back up the whole flash of the scope before you write this firmware for the first time, and keep the file.
> With the backup, the stock firmware comes back with its settings.
> See [Flashing](#flashing).

## Disclaimer

Use this firmware at your own risk.
It is not made or supported by Hantek, and it was written from reverse engineering, not from Hantek's documents.
Flashing it, or a fault in it, can damage the scope, make it unusable, erase its calibration or void its warranty.
You are responsible for any damage to the scope or to anything connected to it.
The author accepts no responsibility for any damage or loss.
The firmware is provided without any warranty, as the [license](LICENSE) says.

## Features

Oscilloscope:

- Two channels, 10 mV/div to 10 V/div, DC, AC or GND coupling, a 20 MHz bandwidth limit, and probe attenuation of 1X, 10X, 100X or 1000X.
- Time bases from 5 ns/div to 500 s/div, up to 200 MS/s with one channel and 100 MS/s with two;
  up to 250 MS/s as the stock firmware, or less for a slower grade of the ADC ([Max sample rate](MANUAL.md#settings-list)).
  Scan from 100 ms/div, roll mode and X-Y mode ([Time base](MANUAL.md#time-base)).
- Spectrum (FFT) of one channel, 1024 points, in dBV: Hann, flat top or rectangular window, averaging, max hold, a logarithmic frequency scale, and cursors that find the peaks ([Spectrum](MANUAL.md#spectrum-fft)).
- Edge trigger on either channel, rising or falling, with auto, normal and single sweep ([Trigger](MANUAL.md#trigger)).
- `Auto` finds V/div, the vertical position, the time base and the trigger level for the signals at the inputs.
- Measurements: Vpp, maximum, minimum, mean, RMS, frequency, period, duty cycle, rise time and fall time (10 % to 90 %).
- Cursors for the time and the voltage, and for the frequency and the level in the spectrum.
- Persistence of 1 s, 5 s or infinite.
- Zero calibration, started from the settings list: the 0 V level, the scale of the vertical position and the two halves of the ADC, measured by the scope itself.
  Run it once after installing this firmware.
  The 0 V level is corrected for USB power and for the time bases of 5 us/div and faster, which move it a little.
  Of the factory calibration only the gains are used; it is read and never written.
  A scope whose factory calibration is where an older stock firmware kept it, in the flash of the processor, has it copied at the first start;
  `CAL:FACT` saves such a copy over the remote control, also one with factors of your own.

Multimeter: DC and AC voltage, DC and AC current, resistance, continuity, the diode test and capacitance, with hold, the relative mode, and the minimum and maximum ([Multimeter](MANUAL.md#multimeter)).

Signal generator on a 2D42 or 2D72: square, ramp, sine, trapezoid and arbitrary waveforms.
Load one period of an arbitrary waveform from a computer with `SOUR:ARB:DATA`, and save it in one of four slots that are kept when the scope is off (`SOUR:ARB:SAVE`).
A slot without a saved waveform plays a built-in shape, one of those that the stock firmware had from the factory.
On a 2C42 or 2C72, a square test signal from 0 V to 2 V, with a frequency and a duty cycle that you can set ([Signal generator](MANUAL.md#signal-generator-and-test-signal)).

Remote control over USB with SCPI commands ([Remote control](#remote-control)).
The scope saves its settings when you turn it off with the power key.

It does not talk to the programs made for the stock firmware.

## Screenshots

Taken with `tools/scpi.py --screen` on the virtual device (`cargo sim`).

<table>
  <tr>
    <td width="50%"><img src="screenshots/scope.png" alt="The oscilloscope" width="320"></td>
    <td width="50%"><img src="screenshots/settings.png" alt="The settings list" width="320"></td>
  </tr>
  <tr>
    <td width="50%">The oscilloscope: a PDM stream of a recorded sound on CH1 (<code>--ch1 pdm</code>), persistence of 1 s, rise and fall time</td>
    <td width="50%">The settings list (<code>Menu</code>)</td>
  </tr>
  <tr>
    <td width="50%"><img src="screenshots/multimeter.png" alt="The multimeter" width="320"></td>
    <td width="50%"><img src="screenshots/generator.png" alt="The generator screen" width="320"></td>
  </tr>
  <tr>
    <td width="50%">The multimeter (<code>DMM</code>): DC voltage</td>
    <td width="50%">The generator screen (<code>AWG</code>): a 1 kHz sine</td>
  </tr>
</table>

## Building

Every commit on `main` is built by GitHub Actions (`.github/workflows/build.yml`).
The run's artifact `hantek2xx2-fw-*` has the `.dfu` file, the plain image and the ELF file: open the run under "Actions" on GitHub and download it.
The artifact `hantek2xx2-fw-dejavu-*` has the same files of the firmware with the text in DejaVu Sans (see below).
To build the firmware yourself:

Needs [rustup](https://rustup.rs); it installs the toolchain and the target named in `rust-toolchain.toml` on the first build.

    cargo build --release

The text on the screen is in the fonts of embedded-graphics.
To have it in DejaVu Sans, which is smooth and wider, build with the feature `dejavu`.
The image is then 4.4 KB larger:

    cargo build --release --features dejavu

To read the configuration of the FPGA out of a scope, for a copy of it, build with the feature `fpga-readback` and run `tools/fpga-readback.py --dump FILE`.
It only reads.
See "Reading the configuration back" in [docs/fpga.md](docs/fpga.md).

    cargo build --release --features fpga-readback

To try the firmware on the computer first, see [Running without a scope](#running-without-a-scope).

## Flashing

[FLASHING.md](FLASHING.md) has the details, the use of dfu-util, and how to go back to the stock firmware.
In short:

1. Download the flasher of this project, the `hantek-flash-*` artifact of your system, from a run under "Actions" on GitHub.
   It has `hantek-flash` for the command line and `hantek-flash-gui` with a window, for Linux, Windows and macOS.
2. Let the flasher open the device: on Linux, install the udev rule `flasher/60-hantek2xx2-dfu.rules`;
   on Windows, install the WinUSB driver with [Zadig](https://zadig.akeo.ie).
   See [FLASHING.md](FLASHING.md#with-the-flasher).
3. Put the device in DFU mode: hold `F1` while turning it on.
   The screen stays dark.
4. Back up the whole flash, and keep the file.
   It brings the stock firmware back with its settings:

       hantek-flash backup backup.bin

5. Write the firmware.
   The device then starts it:

       hantek-flash flash hantek2xx2-fw.dfu

   Add `--erase-settings` to start from the default settings and without a zero calibration.
   Run `Zero calibration` again afterwards.

To go back to the stock firmware, write the backup back in DFU mode:

    hantek-flash restore backup.bin

## Remote control

The scope accepts SCPI commands on its USB serial port.
See [docs/scpi.md](docs/scpi.md) for the commands.
`tools/scpi.py` (needs pyserial) sends them from the command line, saves a capture as CSV, saves the screen as a PNG file, saves a copy of the calibration record that is kept in the FPGA, and sends the factory calibration of a backup of the flash for the scope to keep:

    tools/scpi.py '*IDN?'
    tools/scpi.py SING '*OPC?' --csv capture.csv
    tools/scpi.py --screen screen.png
    tools/scpi.py --ufm ufm.bin
    tools/scpi.py --factory-load backup.bin

While the battery charges, the scope can draw up to 1 A from the USB port, more than many ports give.
Such a port can turn itself off, and the scope disconnects;
a hub without its own power supply, such as a hub in a keyboard, can also disconnect the other devices on it.
Connect the scope to a port at the back of the computer or to a hub with its own power supply.

The USB port is not isolated from the inputs: the probe ground is connected to the computer's ground through the cable.

## Running without a scope

The firmware also runs on a computer as a virtual scope, with simulated hardware:
to see what the firmware does before you flash it, to write a program for the remote control, or to test a change.
Download the `hantek2xx2-sim-*` artifact of your system from a run under "Actions" on GitHub, or build and start it in the folder of this repository:

    cargo sim

A window opens with the screen and the keys of the front panel.
The remote control is on the TCP port `127.0.0.1:5025`.
See [SIMULATOR.md](SIMULATOR.md) for the keys, the signals at the inputs and the options.

## Contributing

Reports and changes are welcome.
See [CONTRIBUTING.md](CONTRIBUTING.md) for what a report needs and what to check before you send a change.

## License

The firmware is under GPL-3.0-or-later, see [LICENSE](LICENSE).
The documentation in `docs/` is under CC-BY-SA 4.0, see [docs/LICENSE](docs/LICENSE).
The fonts of the text on the screen, `src/ui/fixed_large_font.rs` and `src/ui/fixed_small_font.rs`, are made from the X11 fonts "misc-fixed" that come with embedded-graphics, which are in the public domain.
The fonts of the feature `dejavu`, `src/ui/name_font.rs` and `src/ui/small_font.rs`, are made from DejaVu Sans and are under its license, see [src/ui/name_font-LICENSE.txt](src/ui/name_font-LICENSE.txt).
