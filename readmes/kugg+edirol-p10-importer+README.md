# Edirol P-10 pad importer

Convert movies and assign them to pads on an Edirol P-10 from a modern Mac. The tool uses Python 3.10+ with no Python packages to install. FFmpeg is needed to convert source video; AVIs that pass the P-10 header check can be imported byte for byte without it.

```sh
git clone https://github.com/kugg/edirol-p10-importer.git
cd edirol-p10-importer
brew install ffmpeg   # if FFmpeg is not already on your PATH
```

## Use on an existing card

Format the SD card in the P-10, mount it on your computer, and point the importer at it and your source videos:

```sh
python3 p10_import.py tui "/Volumes/P10" "/path/to/videos"
```

The target can also be the card's `DCIM/000EDROL` directory or a flat copy containing `P10_PAD.SYS`. Pass video files (such as MP4, MOV, or AVI), directories of videos, or omit the source to use the current directory.

- **Tab** switches between pads and clips; **↑/↓** selects a row.
- **[ / ]** changes bank; **A–F** jumps to that letter's first bank.
- **Enter** stages the selected clip on the selected empty pad and advances to the next empty one. **u** undoes the last staged import.
- **r** stages a replacement on the selected occupied pad. The pad is marked `[replace]` until you save.
- **w** converts clips as needed and saves the staged imports; **q** quits, discarding anything still staged.

The importer gives new clips names such as `P10_0182.AVI`. A clip already in the card's media directory under a valid uppercase `P10_####.AVI` name can be assigned in place. A replacement gets a fresh movie record with the default playback settings. The previous media file stays on the card.

Before every save, the importer backs up the old database files in `.p10-backups/` at the target root. To undo a save, restore that backup's `P10_PAD.SYS` to the media directory. Newly copied AVIs will still be on the card, unassigned.

On the P-10, hold **BANK A** and tap **pad 1** to select bank A1, then release **BANK A** and tap the pad you assigned.

### Conversion settings

The built-in preset makes 640×480, 4:3 Motion JPEG AVI (`MJPG`, full-range 4:2:2) with 44.1 kHz, 16-bit stereo PCM when the source has audio. It takes the first video and first audio stream. Conversion defaults to PAL (25 fps). Append `--video-format ntsc` for 29.97 fps. That option sets the rate for conversions; use `--force-convert` if you also want to re-encode AVIs that already pass the header check. AVIs with malformed headers are rejected before staging.

Still-image conversion, the original converter's quality presets and optional deinterlacing, and editing individual pad playback settings aren't implemented.

### Inspect or import from the command line

```sh
# List assignments on a card (read-only).
python3 p10_import.py inspect "/Volumes/P10"
python3 p10_import.py inspect "/Volumes/P10" --json

# Preview one assignment. Omit --dry-run to convert and write it.
python3 p10_import.py import "/Volumes/P10" "/path/to/clip.mp4" --at A1:10 --dry-run

# Preview replacing A1:10 with a different clip.
python3 p10_import.py import "/Volumes/P10" "/path/to/new-clip.mp4" --at A1:10 --replace --dry-run
```

`--at A1:10` selects pad 10 on bank A1. Normally it must be empty, and additional clips go to the next empty pads. Without `--at`, the first clip goes to the first empty pad. `--replace` requires `--at` and assigns all supplied clips to consecutive pads in bank order, including occupied pads. The range cannot wrap past F12:12. A dry run shows which assignments would be replaced without running FFmpeg or writing to the card. `inspect --all` includes empty pads in its output.

## Rebuild on a scratch copy

```sh
mkdir -p "$HOME/p10-test-card"
python3 p10_import.py init "$HOME/p10-test-card" --system-template "/path/to/backup/P10_SYS.SYS"
python3 p10_import.py import "$HOME/p10-test-card" "/path/to/clip.mp4" --at A1:01
python3 p10_import.py inspect "$HOME/p10-test-card"
```

Use the `P10_SYS.SYS` from your own working card or backup. This creates `DCIM/000EDROL/P10_PAD.SYS` and `P10_SYS.SYS`, then assigns the clip to A1:01. `init` only creates missing files and does not format the card. Add `--pad-template /path/to/backup/P10_PAD.SYS` to restore saved assignments instead of starting blank. You need the original media files alongside a restored pad file to play its existing assignments.

For a device test, use a spare SD card formatted in the P-10, import one known-playing clip to an empty pad, eject the card in macOS, and play that pad on the sampler. Match the sampler's PAL/NTSC setting to the clip. The conversion and database writes have been verified on macOS.

## On-disk format

The active media directory is `DCIM/000EDROL`, as checked by Roland's Image Converter Lite. [The P-10 owner's manual](https://static.roland.com/assets/media/pdf/p10_manual_e2.pdf) describes the pad layout, card files, and media formats.

### `P10_PAD.SYS`

The observed file is **1,178,496 bytes**: 864 consecutive **0x554-byte (1,364-byte)** records, with no separate header. Order is A1:01 through A1:12, A2:01 through A2:12, and so on through F12:12. For example, B1:01 begins at `0x2ff40`. Empty records in the sample are entirely zero.

Movie fields used by the importer (integers are little-endian):

| Record offset | Size | Meaning or value for a fresh movie assignment |
| --- | ---: | --- |
| `0x00` | 4 | Type `1` for movie |
| `0x08` | 16 | NUL-padded ASCII basename, e.g. `P10_0181.AVI` |
| `0x1c` | 4 | Start frame, initialized to `0` |
| `0x20` | 4 | End-frame value; set from the AVI video frame count for an untrimmed clip |
| `0x3c` | 4 | Observed movie default `0x0400` |
| `0x40` | 4 | Observed movie default `1` |

The writer preserves every byte of untouched records, including still-image, slideshow, and unrecognized pad types. It only creates movie assignments. Media header checks accept 640×480 MJPG at 25 or 29.97 fps.

### `P10_SYS.SYS`

This is the sampler's settings backup. The observed layout is **146 bytes** and has `AA 55` at offset `0x18`. It does not contain the pad-to-file mappings. The importer preserves it during normal imports; `init --system-template` restores it byte for byte from a known-good backup. Keep a copy with your converted media so future rebuilds can reuse your settings.

## Tests

`python3 -m unittest -v test_p10_convert` checks dry runs, PAL and NTSC conversions, pad replacement, and rollback on a failed conversion using temporary card directories and generated clips.
