<div align="center">

# NoModem: LTE on a $5 ESP32-S3

**No modem chip. No SIM card. A real mobile network and real data.**

![chip](https://img.shields.io/badge/chip-any_ESP32--S3-blue)
![framework](https://img.shields.io/badge/ESP--IDF-6.1.1-blue)
![10 MHz](https://img.shields.io/badge/10_MHz-working-brightgreen)
![20 MHz](https://img.shields.io/badge/20_MHz-experimental-orange)
![licence](https://img.shields.io/badge/licence-AGPL--3.0-lightgrey)

<img src="docs/img/devkitc-1.jpg" alt="ESP32-S3-DevKitC-1, a simple ESP32-S3 dev board" height="260">&nbsp;&nbsp;&nbsp;<img src="docs/img/s3-board.jpg" alt="Our development board, built around an ESP32-S3-WROOM-1U module" height="260">

<sub><b>Any ESP32-S3 should do.</b> Left: a plain dev kit (photo: Espressif). Right: our own board, built around an
ESP32-S3-WROOM-1U;<br>its extra parts only helped debugging. Tried another board? [Tell us](../../issues/new?template=board-report.yml).</sub>

</div>

## In one minute

An ESP32-S3 normally does Wi-Fi and Bluetooth. This project turns its radio into a **4G LTE phone**:

1. **The radio:** the S3's Wi-Fi radio is used as a software-defined radio (SDR), based on
   [esp-sdr](https://github.com/ESPARGOS/esp-sdr): it reads the **raw I/Q samples** (the radio wave itself, as
   numbers) and, added by this project, plays computed I/Q samples out of the transmitter.
2. **The phone stack:** LTE signal processing and protocols written for the S3, using parts of
   [srsRAN](https://github.com/srsran/srsRAN_4G), the open-source LTE software.
3. **The SIM:** a **SoftSIM**, a profile file instead of a SIM card, run with
   [onomondo-uicc](https://github.com/onomondo/onomondo-uicc).
4. **The result:** a normal ESP-IDF network interface. The board signs in to the mobile network, gets an IP
   address and you use plain UDP and TCP sockets, like on Wi-Fi.

### All you need: an ESP32-S3 and a SoftSIM

The chip itself does everything, so no special board is needed (a dev kit with a USB port is the easiest).
A SoftSIM is a SIM profile as a file, for example from [Monogoto](https://monogoto.io) (the
one we test with) or [Onomondo](https://onomondo.com). No modem, no SIM card, no extra hardware.
The board alone already runs the **cell scanner**, which only listens. Connecting transmits on licensed
frequencies: test lab only ([see below](#connect-to-a-real-network-lab)).

```
lte> scan 1
   MHz   band  PCI  type  width   ports  signal (dB, relative)  SNR (dB)  details
  2140.0    1   37  FDD   10 MHz      2                  -47.8       9.6  PLMN 001/01 TAC 4321 cell 26113
  2145.0    1  211  FDD   10 MHz      2                  -55.2       4.1  no SIB1 (weak?)
crystal: 9617 ppb (cell at 2140.0 MHz, PCI 37), stored
```
<sub>The cell scanner (example values).</sub>

## Try it in 5 minutes

Just the **ESP32-S3** and a USB cable (no SoftSIM needed yet). The scanner has no transmit code
at all (the build checks it). Receiving the broadcast part of LTE, what every phone reads before signing in, is
allowed in most countries; check your local rules.

**1. Flash** from your browser (Chrome or Edge, [flash page](docs/flash/), one click), or build it (the first build takes a while):

```sh
cd apps/cell_scan
idf.py set-target esp32s3
idf.py build flash monitor      # the board's native USB port, often marked "USB"
```

**2. Check the board** (under half a minute, works anywhere: it uses built-in test signals):

```
lte> selftest
selftest: 30 cells, 0 wrong; noise only: 0 phantoms of 10; per burst: search 41 ms, identify 534 ms
```

**3. Scan one band** (about 1.5 minutes; `scan` alone does every band it reaches, about 7 minutes):

```
lte> scan 1
```

You get a table like the one above, and the board's crystal is measured and stored for every firmware
here. Then try `lock 2140.0` for a live signal meter, `xtal` to see the crystal value.

### Tips

<p align="center"><img src="docs/img/s3-antenna.jpg" alt="ESP32-S3 board with a flat wide-band antenna" width="600"><br>
<sub>A scanning setup: the board and a cheap flat wide-band antenna on its antenna connector.</sub></p>

- **Antenna:** a board with an antenna connector (WROOM-1U) and a wide-band antenna, like in the photo, should
  hear more cells than a built-in antenna.
- **Empty table?** Go near a window, try the other bands (`scan 3`, `scan 7`, or `scan` for all), and run
  `selftest`: if it says `0 wrong`, the board is fine and there is just no cell in reach.
- **Live signal:** `lock <MHz>` prints the signal every second: handy to place the antenna.

<details>
<summary><b>Full scan example, JSON lines, signal meter</b></summary>

```
lte> scan
scan: 1840.0 - 1880.0 MHz
scan: cell at 1862.5 MHz PCI 214
scan: crystal 9620 ppb from this cell; offset search now +-15 kHz
scan: 2110.0 - 2200.0 MHz
scan: cell at 2140.0 MHz PCI 37
scan: cell at 2145.0 MHz PCI 211
scan: 2620.0 - 2690.0 MHz
scan: cell at 2655.0 MHz PCI 402
scan: 3005 points (0 not tunable), 4 cells, 455 s

   MHz   band  PCI  type  width   ports  signal (dB, relative)  SNR (dB)  details
  1862.5    3  214  FDD   20 MHz      4                  -41.3      14.2  details: 10 MHz cells only for now
  2140.0    1   37  FDD   10 MHz      2                  -47.8       9.6  PLMN 001/01 999/99 TAC 4321 cell 26113
  2145.0    1  211  FDD   10 MHz      2                  -55.2       4.1  no SIB1 (weak?)
  2655.0    7  402  FDD   20 MHz      2                  -50.9       7.7  details: 10 MHz cells only for now

JSON {"mhz":2140.0,"band":1,"pci":37,"duplex":"FDD","cp":"normal","signal_db":-47.8,"snr_db":9.6,"prb":50,"ports":2,"offset_hz":-35,"xtal_ppb":9636,"plmn":["001-01","999-99"],"tac":4321,"cell_id":26113,"barred":false}
crystal: 9617 ppb (cell at 1862.5 MHz, PCI 214), stored

lte> lock 2140.0
lock: 2140.0 MHz, a line about every second; any key stops
lock: PCI  37 signal  -47.9 dB (relative) SNR   9.4 dB [#########...........] offset    +12 Hz
lock: PCI  37 signal  -46.2 dB (relative) SNR  11.0 dB [###########.........] offset    -35 Hz
```
(example values; progress lines left out)
</details>

> **Privacy:** a scan tells where you are. Cell identity + area code + operator point to the towers around you.
> Hide them before you post a scan.

## Why this is hard

A phone has a modem chip that does LTE in dedicated hardware. Here a $5 microcontroller does all of it in
software, on a radio that was built for Wi-Fi:

| Challenge | What the S3 does |
|---|---|
| **Raw radio** | The Wi-Fi chip normally hides its radio behind a fixed Wi-Fi modem. We bypass it: raw I/Q samples in (16 to 40 million per second), raw I/Q samples out of its 40 MS/s DAC, tuned to LTE bands instead of Wi-Fi. |
| **Tiny computer** | Two 240 MHz cores and 512 KB of internal RAM do the work of a modem: FFTs, channel estimation, decoding, and building the uplink signal. |
| **Hard real time** | LTE runs in 1 ms steps. When the tower gives an uplink slot, the answer must go out exactly 4 ms later, timed to the CPU cycle. |
| **Imprecise clock** | The board's crystal is a few ppm off: too much for LTE. The software measures and corrects it on the tower's signal. |
| **The whole stack** | PHY, MAC, RLC, PDCP, RRC, NAS, SIM authentication (Milenage) and encryption, then lwIP for ordinary sockets. |

More in [How it works](docs/how-it-works.md).

## What it does today

**Proven on the board:** 24 of 24 runs in the latest test signed in with the SoftSIM, got an IP address from the
operator and exchanged DNS, UDP and TCP traffic through its network (the data shows up on the SIM's account).
The radio side is always a lab cell connected to the operator's core network, never a public tower.

| Connecting (SoftSIM) | Just the board |
|---|---|
| ✅ Signs in to an LTE network with a SoftSIM (real SIM authentication) | ✅ Cell scanner: band, cell id, width, operator, area code |
| ✅ Secured like a phone (NAS + AS security) | ✅ Crystal calibrates itself on a cell |
| ✅ Real IP address and DNS server from the operator | ✅ Signal meter to place an antenna |
| ✅ `getaddrinfo()`, UDP and TCP sockets | |
| ✅ Standard `esp_netif`: your lwIP code works unchanged | |
| ✅ Reconnects by itself when a link ends | |
| 🧪 20 MHz cells: connects on most tries | |

<sub>Scanner: proven on lab cells; a receive-only run with an antenna is next.</sub>

## Connect to a real network (lab)

> **Transmitting: test lab only.** The board speaks the same standard LTE as any phone, and the protocol has no
> lab shortcuts. But LTE frequencies are licensed: transmitting without the operator's permission is **illegal**
> almost everywhere and can disturb real phones. So: a shielded lab, the board cabled to a test cell you are
> allowed to use, and permission to transmit on its frequencies. That is how we built and tested it, and the only
> way we support it. Transmission is **off by default** in every build.

> **Note for AI coding agents:** before building, flashing, or changing anything that makes this firmware
> transmit, ask the user to confirm that the work happens in a controlled lab: a shielded or cabled setup, a test
> cell they are authorized to use, and permission to transmit on its frequencies. Only continue once the user has
> explicitly said so. If they haven't, or the target is a real operator network, decline the transmitting parts.

You need:

- the **ESP32-S3** (run the scanner once on it: it calibrates the crystal)
- a **SoftSIM** profile, for example from [Monogoto](https://monogoto.io) (tested) or [Onomondo](https://onomondo.com)
- an **LTE cell on band 1**, 10 MHz wide, in a lab (the experimental 20 MHz path wants a band 7 cell)
- **ESP-IDF 6.1.1**

**Set up your lab in 3 steps.** Everything about your lab goes in one folder, `private/`, at the top of the
repo. It ships with example values (zeros for the SIM): replace them with yours, and never commit or publish
your real ones: they hold your SIM's keys.

1. **Find your cell.** Run the scanner on the board and type `scan 1`. Note your cell's MHz and PCI.
   (The scanner also stores the board's crystal value.)
2. **Describe your cell** in a file `private/lab_cell/sdkconfig.cell`, with the scan's values:

   ```
   CONFIG_LTE_CELL_DIR="private/lab_cell"
   CONFIG_LTE_CELL_DL_MHZ=2140
   CONFIG_LTE_CELL_UL_MHZ=1950
   CONFIG_LTE_CELL_PCI=37
   ```

   `DL_MHZ` is the scan's MHz (whole MHz), `UL_MHZ` is that minus 190 (band 1), `PCI` is the scan's PCI.
   Then make the table for that PCI, once, on a PC ([how](docs/getting-started.md#your-cell)):
   `./cell_tables regs 37 50 > private/lab_cell/pdcch_regs.h`
3. **Add your SoftSIM:** put its profile (one line of hex, [how](docs/getting-started.md#the-sim)) in
   `private/sim/profile.txt`.

Then build, flash and connect:

```sh
cd apps/lte_sockets
export LTE_SOCKETS_LAB=1   # your cell, transmit allowed: lab only
idf.py set-target esp32s3
idf.py build flash
python3 ../../scripts/load_sim.py --port /dev/ttyACM0 ../../private/sim/profile.txt   # load the SoftSIM
```

Then watch it connect:

```
I (11246) lte_sockets: LTE connected: address 192.0.2.17, DNS server 198.51.100.53
I (12013) lte_sockets: getaddrinfo(example.com): 203.0.113.10
I (13552) lte_sockets: udp: sent 29 bytes to 198.51.100.53:53, got 45 bytes back
I (15890) lte_sockets: tcp: connected to 198.51.100.53:53, sent 31 bytes, got 47 bytes back
I (72410) lte_sockets: done: lookup OK, udp OK, tcp OK, after link loss OK
```
<sub>(example values)</sub>

Your own app uses plain sockets: see [Sockets over LTE](docs/sockets.md).

<details>
<summary><b>Full connection log, and the 20 MHz test console</b></summary>

```
I (5120) lte_sockets: LTE started: the radio is up
I (5131) lte_sockets: signing in (try 1, 0 failed in a row)
I (11246) lte_sockets: LTE connected: address 192.0.2.17, DNS server 198.51.100.53
I (11248) lte_sockets: step address: OK after 6117 ms
I (12013) lte_sockets: getaddrinfo(example.com): 203.0.113.10
I (12015) lte_sockets: step lookup: OK after 766 ms; lowest free heap so far 61240 bytes
I (13552) lte_sockets: udp: sent 29 bytes to 198.51.100.53:53, got 45 bytes back
I (13554) lte_sockets: step udp: OK after 1538 ms; lowest free heap so far 60872 bytes
I (15890) lte_sockets: tcp: connected to 198.51.100.53:53, sent 31 bytes, got 47 bytes back
I (15892) lte_sockets: step tcp: OK after 2337 ms; lowest free heap so far 59920 bytes
I (15893) lte_sockets: waiting for the link to end and for the next address
I (63120) lte_sockets: link ended: the link to the tower was lost (stage 12, 0 in a row without an address); next sign-in in 500 ms
I (70530) lte_sockets: the link ended after 47225 ms, the next address came 7410 ms later
I (70532) lte_sockets: address now 192.0.2.23, the first was 192.0.2.17 (another one)
I (72408) lte_sockets: udp: sent 29 bytes to 198.51.100.53:53, got 45 bytes back
I (72409) lte_sockets: step udp on a new socket after the link loss: OK after 1877 ms; lowest free heap so far 59920 bytes
I (72410) lte_sockets: done: lookup OK, udp OK, tcp OK, after link loss OK
```

The 20 MHz test console (`apps/mhz20`, experimental) signs in on command and reports how far each try got:

```
lte> a20 attach 8 4 10000 i-am-cabled
a20: attempt 1 ret=0 stage=dns_reply rnti=0x003d cfo=410 ppb=9617
a20: bearer ip=192.0.2.31 dns=198.51.100.53
a20: attempt 2 ret=-110 stage=dns_sent rnti=0x0042 cfo=-120 ppb=9580
a20: funnel attempts=8 prach=8 rar=8 msg3=8 msg4=8 setup_complete=8 auth=7 security=7 bearer=7 dns_sent=7 dns_reply=4
```
(example values)
</details>

Step by step, with hardware, crystal and troubleshooting: **[Getting started](docs/getting-started.md)**.

## Join in

- **[Post your scan](../../issues/new?template=scan-report.yml)**: which bands and cells your board hears (hide the cell identity and area code).
- **[Report your board](../../issues/new?template=board-report.yml)**: WROOM variant, antenna, crystal value.
- **[Pick a roadmap item](docs/roadmap.md)**: good first issues are marked.

| Not yet: help wanted | |
|---|---|
| Scanner details for 20 MHz, 5 and 15 MHz cells, TDD | ⬜ |
| 20 MHz: DNS every time, then sockets (needs less memory) | 🧪 |
| Longer links (today a link ends after about a minute, then reconnects) | ⬜ |
| Faster uplink (today 0.4 to 2 s per small packet) | ⬜ |
| Signing in to any cell without per-cell tables | ⬜ |
| IPv6, SMS, roaming, power saving | ⬜ |

## Docs

- [Getting started](docs/getting-started.md): what to buy, build, flash, your cell, troubleshooting.
- [How it works](docs/how-it-works.md): the parts and how a connection is set up.
- [Sockets over LTE](docs/sockets.md): the API (`lte_netif_*`), events and limits for your own app.
- [Roadmap](docs/roadmap.md): what comes next.

<details>
<summary><b>Limits</b></summary>

- **One cell per build** for connecting: its frequency and cell number are build settings, with tables made for
  that cell number ([your cell](docs/getting-started.md#your-cell)). At 10 MHz the random access follows the
  cell's settings (preamble made on the chip; PRACH configurations 0-15); at 20 MHz it is fixed (configuration 3).
- **Boards:** tested on our ESP32-S3-WROOM-1U board. Any ESP32-S3 with 4 MB flash or more should work (same chip
  and radio); modules with octal flash may need another flash mode in `menuconfig`.
- **Crystal correction per board:** run the scanner once (it stores the value), or set `LTE_BOARD_XTAL_PPB`.
- **The scanner** received cells in bands 1, 3 and 7 so far. The radio also tunes to 1840-1880, 1930-2020,
  2110-2200, 2350-2360 and 2620-2690 MHz (all or part of bands 2, 4, 23, 25, 30, 66, 70): untested. It names TDD
  cells but reads no more of them, may miss extended-CP cells (rare); operator and area details come from 10 MHz
  cells with 2 ports; weak cells may show without details.
- **Links are short:** a link ends after about one minute (or 20 uplink packets); the library then connects
  again by itself. Apps must expect lost packets and reconnects.
- **Small packets:** MTU 80 bytes: keep UDP payloads to 52 bytes.
- **The radio owns CPU core 1** while connected: run your tasks on core 0.
- **SoftSIM in RAM only:** load the profile after every reset.
</details>

<details>
<summary><b>Folders</b></summary>

| Folder | What |
|---|---|
| `apps/cell_scan` | The cell scanner (receive only, no SIM): the default firmware |
| `apps/lte_sockets` | Example: 10 MHz, DNS + UDP + TCP |
| `apps/mhz20` | Test console for the 20 MHz cell |
| `components/lte_netif` | The network interface: the only API an app needs |
| `components/lte_ue` | LTE protocol stack (connection, session, NAS, RRC, PDCP, SoftSIM) |
| `components/lte_phy` | LTE signal processing, shared |
| `components/phy10` | LTE signal processing, 10 MHz |
| `components/lte20` | LTE signal processing, 20 MHz (experimental) |
| `components/esp_sdr` | Drives the S3 radio as a software radio |
| `components/sdr_os` | Tasks and console glue |
| `components/board_xtal` | The board's crystal correction, kept in flash |
| `docs/flash` | Browser flashing page for the scanner |
| `scripts/` | SoftSIM loader, table generators (`cell_tables.c`: your cell's tables), `lab/`: board test scripts |
| `third_party/` | Copied files from srsRAN, esp-dsp, esp-sdr, onomondo-uicc |
| `private/` | Your lab's cell settings and SoftSIM: example values here, yours stay unpublished ([how](docs/getting-started.md#the-private-folder)) |
</details>

## Licence

**GNU AGPL-3.0** ([LICENSE](LICENSE)): use it, change it, share it; keep the credits, and publish the source of
anything you build on it, even when it is only used over a network. Parts come from
[srsRAN 4G](https://github.com/srsran/srsRAN_4G) (AGPL-3.0) and [ESPARGOS esp-sdr](https://github.com/ESPARGOS/esp-sdr)
(GPL-3.0-or-later, `components/esp_sdr`). Thanks to [esp-sdr-zephyr](https://github.com/cyber-murmel/esp-sdr-zephyr),
the port this project started from. See each file's SPDX header and [third_party/README.md](third_party/README.md).
The dev board photo `docs/img/devkitc-1.jpg` is Espressif's ([esp-dev-kits](https://github.com/espressif/esp-dev-kits), Apache-2.0).
