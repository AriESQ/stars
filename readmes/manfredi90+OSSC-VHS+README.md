OSSC VHS firmware
=================

An unofficial secondary firmware for the [Open Source Scan Converter](https://github.com/marqs85/ossc)
that turns the OSSC into a **VHS player companion with a line TBC**: it decodes
the composite or S-Video output of a VCR (PAL and NTSC) in the FPGA, corrects
the timebase errors of the tape line by line, and outputs a **standard, steady
HDMI signal** for HDMI TVs and USB capture cards.

It is derived from the [OSSC CVBS Decoder](https://github.com/manfredi90/OSSC-CVBS)
and is a sibling of the [OSSC Downscaler](https://github.com/manfredi90/OSSC-Downscaler)
and the [OSSC Downscaler HD](https://github.com/manfredi90/OSSC-Downscaler-HD).
All of them run from the OSSC's secondary firmware slot ("Launch 2nd FW"), so
only one can be installed at a time; none touches the official firmware: power
cycling the OSSC always boots the official firmware again.


> **Unofficial, experimental and AI.** This project was made with the help of AI. The code was written together with Claude. It's an unofficial fork of the original OSSC firmware.
> Use at your own risk. I am not responsible for any damage to the OSSC, the VCR or the display.


Thanks
------

This project was only possible because the OSSC project is an incredible project and has confirmed its versatility over the years. Thanks to Markus Hiienkari, all the credit goes to him.


What it does
------------

* **Line TBC.** Every line is re-timed on its own sync and sampled with the
  OSSC's 27MHz crystal: wobbly verticals, skew and line jitter of the tape are
  removed before the picture reaches the TV or the capture card.
* **Frame lock to the tape.** The output follows the tape's own frame rate,
  one output frame per tape frame: no dropped or repeated frames, so audio and
  video stay in sync over long captures.
* **Robust sync.** The line timing comes from the raw sync of the TVP7002.
  Copy protection pulses (Macrovision)
  and missing or spurious syncs do not disturb the picture.
* **Standard HDMI output.** Exact CEA timings (576i / 576p / 480i / 480p) from
  the crystal. The HDMI link is never dropped: stop, play, pause and fast
  forward keep the capture running.
* **VHS colour decoding.** Burst check against colour stripe protection and
  burst dropouts, PAL delay line against Hanover bars, black level measured on
  the picture lines only (no pumping blacks).
* **Border masks** to hide the line ends and the head switching at the bottom
  of the picture.

Tested with PAL VCRs and tapes (prerecorded with copy protection and home
recordings) and with an NTSC VCR through S-Video.


Safety
------

* **The official firmware is never modified.** The image only fits the
  secondary slot (flash 0x80000–0xEFFFF). This firmware's settings live in a
  single sector of its own (0xF0000) and it never reads or writes the official
  profiles, its SD card profiles or the primary image.


Requirements
------------

* OSSC board (tested on rev 1.8) with the official firmware (tested with 1.22)
  as the primary firmware
* A VCR with composite or S-Video output, on the **AV2** RCA jacks:

  | Input | Connection |
  |-------|------------|
  | AV2 Composite | composite video on the AV2 **Y** (green) jack |
  | AV2 S-Video   | S-Video **Y** on the AV2 Y (green) jack, **C** on the AV2 **Pb** (blue) jack (S-Video to 2 RCA adapter required) |

* Audio: the VCR's audio on the OSSC audio input, embedded in the HDMI output
  (Audio options as in the official firmware)
* An HDMI TV or an HDMI capture card


Outputs
-------

| Output | PAL | NTSC | Best for |
|--------|-----|------|----------|
| **View (progress)** (default) | 720x576p 50Hz | 720x480p 60Hz | every TV and capture card; film and video keep all 50 / 60 fields per second (bob) |
| **Archive (interl)** | 720x576i 50Hz | 720x480i 60Hz | TVs with a good deinterlacer; capture cards that record interlaced video as it is |


Installation
------------

1. Copy `ossc_vhs_vX.Y.bin` to a micro SD card.
2. In the **official** firmware, install it with the firmware update function
   of the settings menu. The image carries the secondary-firmware key, so it
   is written to the secondary slot only (it replaces the OSSC CVBS Decoder or
   the OSSC Downscalers if one of them was installed).
3. Start it with **Launch 2nd FW**. The LCD shows `OSSC VHS` and the version.
4. Press button 5 on the remote control for **AV2 Composite** or button 2 for
   **AV2 S-Video**.
5. Choose the **Output** in the **VHS decoder** menu, then save with
   **Settings opt. → Save settings**.

The 1st button on the OSSC switches between AV2 Composite and AV2 S-Video.
To return to the official firmware, power cycle the OSSC.


Menu
----

### VHS decoder

| Item | Values | |
|------|--------|---|
| Output | Archive (interl), View (progress) | see **Outputs**. Default View |
| Color system | Auto, PAL, NTSC, PAL-60, NTSC 4.43, PAL-M, PAL-N | Auto (default) recognizes the system by itself |
| Saturation | 0–200% | default 100% |
| Hue | ±30 deg | |
| Contrast | 50–160% | default 100% |
| NTSC 7.5 IRE | Auto, Off, On | NTSC "setup" removed, so that black is black. Auto (default): on with NTSC, NTSC 4.43 and PAL-M |
| Brightness | ±31 | |
| Sharpness | Off, 1–7 | luma peaking. Default Off |
| Luma notch | On, Off | colour subcarrier removed from the luma (Off: full bandwidth luma, dot crawl). Default On; always off with S-Video |
| PAL delay line | On, Off | chroma of two lines averaged (PAL): no Hanover bars. Default On |
| HDMI range | Full (0-255), Lim. (16-235), Lim. (16-255) | |
| H. position / V. position | ±40 / ±12 | moves the picture |
| Mask left / right | 0–64 px | picture borders shown black (pixels of the 720 wide picture) |
| Mask top / bottom | 0–40 lines | picture borders shown black (lines of a field) |

### VHS advanced

Technical settings: the defaults are right for most VCRs.

| Item | Values | |
|------|--------|---|
| ADC gain | 0–15 | TVP7002 coarse gain, default 2 |
| ADC offset | ±31 | blank level = ADC code 128 + offset, default -31 |
| Burst position | 120–220 | start of the burst gate, default 165 |
| Clamp position | 0–120 | TVP7002 clamp start, default 92 |
| Frame lock step | 1, 2, 4, 8 clocks | largest change of a blanking line's length when the output follows the tape; the firmware uses the smallest step that keeps up (1 clock when enough). Default 8 (a smaller limit can make VCRs running slightly fast resync every few seconds) |
| Line re-timing | On, Off | each line re-timed on its sync. Off only for tests |
| Ref. filter | Auto, Off, On | colour reference averaged over the lines |
| Diagnostics > VHS timing | | `E` output frame lock offset (clocks; `E lost`: lock lost at least once) |
| Diagnostics > VHS events | | `B` black level range over a field, `P` setups since power on, `R` output resyncs since power on |
| Diagnostics > Decoder diag., Sync diag., Xtal timing, Event count. | | as in the OSSC CVBS Decoder |


Known issues and limitations
----------------------------

* **No dropout compensation** yet: dropouts of the tape show as they are.
* Pause, slow motion and search show the VCR's picture as it is (as on a CRT);
  returning to play takes a moment to lock again (the HDMI link stays up).
* SECAM is not supported.
* **Broadcast equipment** (e.g. Blackmagic recorders and converters) expects
  every line and frame to be exactly the same length and is not supported:
  to follow the tape without a frame buffer, the output frame length changes
  slightly from frame to frame. HDMI TVs and consumer capture devices follow
  it without problems.


Building
--------

The firmware is built by GitHub Actions (`.github/workflows/build.yml`) with
Quartus Lite and the RISC-V toolchain (eight fitter seeds in parallel, the best
timing is kept); the output is `ossc_vhs_vX.Y.bin`, with the version taken
from `DS_VERSION` in `software/sys_controller/inc/firmware.h`. See
[README_OSSC.md](README_OSSC.md) for the original OSSC build instructions.

Simulations (Verilator / Icarus Verilog): `sim/cvbs` (decoder, PAL / NTSC test
signals with a VHS timebase model), `sim/scan` (line buffer and frame lock,
VHS model and splices), `sim/fe` (sync measurement and field parity, missing
and spurious vsyncs), `sim/fw` (hsync flywheel).


Credits and license
-------------------

* Based on the [Open Source Scan Converter](https://github.com/marqs85/ossc)
  by Markus Hiienkari and contributors (see [CREDITS](CREDITS)), through the
  [OSSC CVBS Decoder](https://github.com/manfredi90/OSSC-CVBS).
* License: GPLv3, same as the OSSC project (see [LICENSE](LICENSE)).