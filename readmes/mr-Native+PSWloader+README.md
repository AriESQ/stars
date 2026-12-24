<p align="center">
  <img alt="PSWloader - Native Windows 11 on PS5" src="docs/img/pswloader-banner.svg" width="100%">
</p>

<p align="center"><a href="https://github.com/mr-Native/PSWloader/releases/latest" title="Stable Release"><img src="https://img.shields.io/github/v/release/mr-Native/PSWloader?style=flat-square&color=3A86E0&label=stable" alt=""></a> <a href="https://github.com/mr-Native/PSWloader/releases" title="Beta / Pre-release"><img src="https://img.shields.io/github/v/release/mr-Native/PSWloader?include_prereleases&sort=date&style=flat-square&color=8957E5&label=beta" alt=""></a> <a href="https://github.com/mr-Native/PSWloader/releases" title="Downloads"><img src="https://img.shields.io/github/downloads/mr-Native/PSWloader/total?style=flat-square&color=238636" alt=""></a> <a href="https://github.com/mr-Native/PSWloader/stargazers" title="Stars"><img src="https://img.shields.io/github/stars/mr-Native/PSWloader?style=flat-square&color=D29922" alt=""></a> <a href="https://discord.gg/ZjMVUx9AzB" title="Discord"><img src="https://img.shields.io/badge/Discord-5865F2?style=flat-square&logo=discord&logoColor=white" alt=""></a> <a href="https://x.com/mrNative_" title="X"><img src="https://img.shields.io/badge/%40mrNative__-000000?style=flat-square&logo=x&logoColor=white" alt=""></a> <a href="https://buymeacoffee.com/mrnative" title="Buy Me a Coffee"><img src="https://img.shields.io/badge/Buy_Me_a_Coffee-FFDD00?style=flat-square&logo=buymeacoffee&logoColor=000000" alt=""></a></p>

<p align="center">
  <a href="#installation">Install</a> ·
  <a href="#updating">Update</a> ·
  <a href="#features">Features</a> ·
  <a href="#troubleshooting--reporting-problems">Troubleshooting</a>
</p>

---

PSWloader boots a custom UEFI firmware on the PlayStation 5 so you can run **stock Windows 11 directly on the console's hardware** - no virtual machine, no modified Windows kernel. PatchGuard, Secure Boot, and TPM 2.0 stay turned on, and Windows Test Mode stays off. The PS5-specific parts live inside the UEFI firmware, ACPI tables, and a set of signed Windows drivers.

Tested and maintained on a PS5 Fat running system software **13.60**.

## Compatibility

| Console | System Software | GPU |
| --- | --- | --- |
| **PS5 Fat / Slim** | **10.00 - 13.60** | AMD Oberon (36 CU, optional 40 CU toggle) |
| **PS5 Pro** | **11.00 - 13.60** | AMD Viola (native 60 CU) |

`8.xx - 9.xx` is not supported (no upstream hypervisor support). `3.00 - 7.61` is unverified / experimental and is currently not prioritized.

## Supported PS5 System Software

- **10.00 – 13.60:** Tested and running stable 
- **8.xx – 9.xx:** Not supported - does not work due to missing bypervisor-reborn / upstream support.
- **3.00 – 7.61:** Technically implemented in the payload, but **not officially supported**, previous tests have shown that there are technical challenges that cannot be investigated without physical hardware.

## Features

Everything needed for daily desktop use and gaming comes in one package:

- **Graphics & Display:** DirectX 12 Ultimate (`12_2`), DirectX 11, Vulkan, and OpenGL 4.6 with 6 GB default dedicated VRAM (10.33 GB GPU pool). Includes HDMI 2.1 FRL (`4K@100` / `4K@120` on FLAVA3), high-refresh TMDS (up to 600 MHz), DisplayID 1.3/2.0, HDMI audio, PCVR/VR support (Vulkan ICD, H.264 encoder, ADL), and a lightweight game-only FPS overlay.
- **CPU, Storage & Networking:** All 8 cores / 16 threads with standard Windows power plans (boosting up to ~3.5 GHz), internal M.2 SSD or external USB SSD support, Gigabit Ethernet, on-board Wi-Fi (2.4 GHz / 5 GHz / Wi-Fi 7), and safe USB BOT default with optional Native UASP.
- **Bluetooth & DualSense:** Automatic GameOS-to-Windows pairing sync so your DualSense connects without re-pairing. Customizable RGB lightbar (`Default`, `Static`, `RGB Flow`), accurate battery display, quick disconnect, and desktop navigation.
- **Cooling & Power Controls:** Named multi-profile fan curves that apply across UEFI and Windows, *Performance* and *Efficiency* profiles, and straight restarts from Windows back into Windows without visiting GameOS. Console power button shortcuts: `1×` press = reboot, hold `≥ 2 s` = shutdown, `3×` in 5 s = Blind Display Rescue, `5×` in 5 s = UEFI Boot Manager.
- **PSWloader Dashboard (EN / DE / ES / FR / 简体中文):** Clean modern interface with a live Classic design switch under *Tools*, live hardware & DXGI VRAM readout, 6-pillar Healthcheck & self-healing Troubleshoot v3.0, in-app updates, and optional encrypted diagnostics under **Settings → Support**.
- **Guided Windows Setup:** Simplified WinPE dashboard that stays calm until installation starts, guards against missing target drives, and installs all PS5 drivers automatically before your first desktop sign-in.

## Requirements

- A **PS5 (Fat, Slim, or Pro)** that can run payloads through a Payload Manager
- **Windows 11 Pro, Enterprise (including LTSC 2024), or Education** - Windows 11 Home does **not** support Custom Kernel Signers, so PSWloader's drivers cannot load on Home
- **Installer USB drive (16 GB+):** USB 3.0 or faster recommended (USB 2.0 can work, but installs take much longer and may time out)
- **Second target drive for Windows:** internal **M.2 SSD** or external **USB SSD** (Windows To Go is not supported). An internal M.2 SSD **cannot** be shared with PS5 GameOS **M.2 Extended Storage** games - move those games back to Console Storage or another drive first.
- HDMI display and USB keyboard

## Installation

First, change two settings in **PS5 GameOS**:
- **Settings → System → Power Saving → Features Available in Rest Mode → Supply Power to USB Ports → Always**
- **Settings → System → HDMI → Enable HDMI Device Link → Off**

Then download the files from the [latest release](https://github.com/mr-Native/PSWloader/releases/latest):

1. Write the official Microsoft Windows 11 ISO to your installer USB drive (e.g. with Rufus - uncheck every option in *Customize Windows installation?*).
2. Extract `pswloader-v*-Install-Files.zip` directly to the **root** of that USB drive.
3. Install **PSWloader** from the Payload Manager catalog (**Loaders → PSWloader**), or copy `PSWloader.elf` manually into your Payload Manager folder (needed for betas/pre-releases).
4. Plug in both the installer USB drive and your target drive, then launch **PSWloader.elf**. The console enters Rest Mode - wait until the orange LED stops blinking and stays **solid orange**, then press the PS button to wake it. Waking it too early drops back to GameOS.
5. On the PSWloader screen press `DEL` and choose the Windows USB installer drive. If the drive is formatted as NTFS, the console restarts once automatically.
6. Run Windows Setup as usual. If asked to upgrade, select **No**. On an internal M.2 SSD, leave the two small PlayStation partitions (~33 MB and ~17 MB) alone and install into the unallocated space.
7. Setup restarts come straight back through PSWloader (you can unplug the installer drive after the first restart). If you ever land back in GameOS, run **PSWloader.elf** again.
8. Before first sign-in, Windows sits on **"Just a moment..."** for roughly **5-15 minutes** while drivers and tools finish installing - leave the console powered on. After signing in, accept the restart prompt to activate everything.
9. Optionally press `ESC` at startup to open the UEFI menu, set your Windows drive first under *Boot → Boot order*, or enable **Fast boot**.

## Updating

- **From v1.3 or newer:** Updates run in place - no reinstall needed. Open **PSWloader Dashboard → Updates → Check for updates**, or extract `pswloader-v*-Updater.zip` and run `PSWUpdater-v*.exe` as Administrator. Firmware updates land on the EFI partition automatically; only replace `PSWloader.elf` when a release specifically asks for it.
- **From v1.2 or older:** A clean reinstall is required because `v1.3+` switched to Secure Boot, TPM 2.0, and Custom Kernel Signers. Back up your data first and follow the [Installation](#installation) steps above.

## Troubleshooting & Reporting Problems

If something goes wrong in Windows, open **PSWloader Dashboard → Settings → Support**:

- Keep **Share anonymous diagnostics** on, or click **Send once** (*Share One Time Diagnostics to report Problems*) to upload a single end-to-end encrypted report without turning on background diagnostics.
- Once the server confirms receipt, your random **16-character Diagnostics ID** appears. It contains no personal data and is safe to paste directly into a GitHub issue or Discord ticket. (If the console is offline, **Create manual Support zip** appears automatically on the same page.)
- If Windows never boots or you get a black screen, drop an empty `pswloader.txt` into the root of a FAT32 USB drive, start `PSWloader.elf`, wait 1-2 minutes, and attach the log file to your report.

<details>
<summary><b>Common quick fixes</b></summary>

- **Black screen / No Signal:** Press the console power button **3× within 5 seconds** to run Blind Display Rescue and reset the video output.
- **Drops back to GameOS after launching `PSWloader.elf`:** Make sure you waited until the orange LED stopped blinking and stayed **solid orange** before pressing the PS button.
- **Crash or won't enter Rest Mode:** `kstuff` and `etaHEN` patch the kernel and are incompatible with PSWloader. Remove them from autoload, reboot, and launch `PSWloader.elf` again.
- **Target drive missing in Setup:** Make sure it's plugged in before starting PSWloader and formatted cleanly (Windows can't install onto the installer drive itself).

More details and step-by-step recovery notes are in **[docs/troubleshooting.md](docs/troubleshooting.md)**.

</details>

## Good to Know

- **Kernel Anti-Cheat games:** PSWloader keeps Secure Boot, TPM 2.0, and signed drivers enabled, but anti-cheat systems like Easy Anti-Cheat, BattlEye, and Vanguard only trust drivers signed through Microsoft's paid developer program (EV signing). If you'd like to help cover that step, donations go toward it via [Buy Me a Coffee](https://buymeacoffee.com/mrnative) - though even after signing, additional technical hurdles may remain, so there's no guarantee every anti-cheat game will work.
- **Storage safety:** PSWloader never writes to the PS5's flash, internal Console Storage, or savegames. On an internal M.2 SSD, Windows only sees the space behind GameOS and writes to the GameOS region are blocked. Just remember that **M.2 Extended Storage** games cannot share the SSD with Windows.

## Support

If PSWloader is useful to you, you can support development at **[buymeacoffee.com/mrnative](https://buymeacoffee.com/mrnative)**. If you make a video or guide about it, a link back to this repo and the Buy Me a Coffee page is always appreciated.

**Thanks to our supporters:** [melongasoil](https://instagram.com/melongasoil), nolla58, blackie chan, [Raiyan Hussain](https://buymeacoffee.com/raiyanhuss7), [the_mentoe](https://x.com/the_mentoe), W, Davuuud, Matrixburn & everyone else helping keep this going.

<details>
<summary><b>Building from source</b></summary>

- **Firmware:** EDK2 at `ec82c96152507d64055a8965fe261fb9aaca3279` with `firmware/edk2/*.diff` applied, then `EDK2=/path/to/edk2 firmware/build-vN.sh <version>`. Stage 1: `firmware/build-bootstrap.py`.
- **Payload:** [ps5-linux-loader](https://github.com/ps5-linux/ps5-linux-loader) at `14276a7` plus `pswloader/pswloader-v1.3-from-upstream-14276a7.patch`, built with `ps5-payload-sdk`.
- **Drivers:** `drivers/<name>/build.sh` (`clang` and `lld-link` against the WDK NuGet packages). Release signing keys are private; self-builds need your own CKS and Secure Boot keys.
- **Installer:** `installer/launcher/build.sh` and `installer/tools/make-payload.py`.
- **GPU patch series:** maintained separately at [mr-Native/nagi-ps5-patches](https://github.com/mr-Native/nagi-ps5-patches) (tag `pswloader-v1.4`).

</details>

## Credits

Thanks to **D-Ogi** and the **[NAGi (`amdgpu-wddm`)](https://github.com/D-Ogi/amdgpu-wddm)** project, which serves as the foundation for PSWloader's Windows GPU driver stack. Full hardware-accelerated DirectX 12, DirectX 11, Vulkan, and OpenGL on the PS5 would not have been possible without it.

PSWloader also builds on the work of:

- [PS5 Linux](https://github.com/ps5-linux) and [ps5-linux-loader](https://github.com/ps5-linux/ps5-linux-loader)
- [ps5-hackintosh](https://github.com/rodri0x/ps5-hackintosh) and [ps5-payload-sdk](https://github.com/ps5-payload-dev/sdk)
- [EDK2](https://github.com/tianocore/edk2), [LVGL](https://github.com/lvgl/lvgl), and [LvglPkg](https://github.com/hamitcan99/LvglPkg)
- Linux `amdgpu`, Mesa, DXVK, and vkd3d-proton

*How it was made:* Most of the low-level hardware bring-up and driver work was built with Claude operating an automated lab rig around the console (smart plug with live power monitoring, Fingerbot on the power button, HDMI capture card, remote payload launch, and SSH into Windows). Without a serial port on the PS5, early boot stages signaled progress via power-draw patterns, and every hardware quirk in this repo was measured on real hardware that way.

## License

PolyForm Noncommercial 1.0.0 - see [LICENSE](LICENSE). Exceptions are marked per file (`drivers/ps5gbe`, `drivers/ps5pwr`, `drivers/ps5wifi`, `drivers/ps5btx`, and `firmware/atom-host/kmd-*.h` are GPL-2.0-only; `firmware/ps5-led.h` is GPL-2.0-only or PolyForm Noncommercial; the payload patch is GPL-3.0; the GPU driver keeps `amdgpu-wddm`'s PolyForm Noncommercial license). Third-party components are listed in [THIRD-PARTY.md](THIRD-PARTY.md).

<sub>Windows is a trademark of Microsoft. PlayStation and PS5 are trademarks of Sony Interactive Entertainment. This project is not affiliated with either.</sub>
