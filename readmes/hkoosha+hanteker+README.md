### Hanteker
Tools for the Hantek 2xx2 handheld oscilloscopes (2C42, 2C72, 2D42, 2D72),
for Linux, Mac and Windows: scope, multimeter and generator, over USB.

- `hanteker_gui`: the scope on the desktop. See its
  [README](hanteker_gui/README.md) for what it does.
- `hanteker_cli`: a command line tool to set, read and capture.
- `hanteker_lib`: the library both are made with.

### Building

    cargo run --release -p hanteker_gui
    cargo run --release -p hanteker_cli -- --help

It needs Rust 1.96 or newer.

On Linux the device is for root only unless a udev rule says otherwise, for
one in `/etc/udev/rules.d/50-hantek.rules`:

    SUBSYSTEM=="usb", ATTR{idVendor}=="0483", ATTR{idProduct}=="2d42", TAG+="uaccess"

On Windows the device has to be given the WinUSB driver before these tools
can open it, with [Zadig](https://zadig.akeo.ie):

1. Plug the scope in and close Hantek's own program.
2. In Zadig, Options → List All Devices, and pick the device with USB ID
   `0483 2D42`.
3. Choose WinUSB as the driver and press Replace Driver (or Install Driver).
4. Plug the scope in again.

Hantek's own program will likely not find the scope after that. To give the
device its old driver back, uninstall it in the Device Manager with "delete
the driver software for this device" ticked, and plug it in again.

### Tested
With a Hantek 2C72, on Linux, Mac and Windows. The other models answer as
the same USB device and should work as well; the generator, which the 2C72
does not have, is the least tried part.

### Disclaimer
I take no responsibility if this app breaks your oscilloscope! use at your own risk.

### Original Work
This is port of the C application to Rust, available at: https://github.com/lucaoli/Hantek.
The older GUI, made with druid, is at https://github.com/hkoosha/hanteker_gui.

For those who work on the code, and their agents: [AGENTS.md](AGENTS.md).
