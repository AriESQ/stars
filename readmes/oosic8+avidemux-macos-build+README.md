# Avidemux macOS Build

Simple build script for compiling [Avidemux](https://github.com/mean00/avidemux2) from source on macOS Apple Silicon and generating a DMG installer.

The script automatically:

- installs the required Homebrew dependencies;
- checks and links Qt 6 when necessary;
- creates a temporary case-sensitive RAM disk;
- disables quarantine on the temporary RAM disk using `sudo`;
- clones the official Avidemux repository and submodules;
- builds Avidemux for Apple Silicon;
- generates the DMG installer;
- cleans up the RAM disk, including when the build fails.

## Requirements

- Apple Silicon Mac
- macOS
- Xcode
- Homebrew
- Git
- Administrator privileges to remount the temporary RAM disk with `noquarantine`

## Usage

Clone the repository:

```bash
git clone https://github.com/oosic8/avidemux-macos-build.git
cd avidemux-macos-build
```

Run:

```bash
./build_avidemux.sh
```

Run the script as your regular user. It uses `sudo` to remount the temporary RAM disk with `noquarantine` and may prompt for your administrator password.

When the build completes, the generated DMG is copied into the current directory.

## Why a RAM disk?

The Avidemux build requires a case-sensitive filesystem.

As standard macOS installations generally use a case-insensitive filesystem, the script creates a temporary 3 GB case-sensitive HFS+ RAM disk for the build.

The script also mounts this temporary volume with `noquarantine`. This setting applies only to the RAM disk for the duration of the build.

## Credits

Based on the original macOS Apple Silicon build script by [moshegottlieb](https://gist.github.com/moshegottlieb/b21fa414c2f3d5c992c1a1bc9ed5d1e6).

Avidemux is developed by the [Avidemux project](https://github.com/mean00/avidemux2).

## Changes from the original script

- automatic Qt/qmake detection;
- automatic Qt linking when required;
- automatic RAM disk cleanup on errors;
- quarantine disabled on the temporary RAM disk;
- additional build checks and status information.

## License

This repository contains only the build helper script. Avidemux itself is distributed under its own license.
