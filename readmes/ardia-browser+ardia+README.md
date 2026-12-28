<p align="center">
  <img src="apps/site/src/assets/app-icon.png" width="96" height="96" alt="">
</p>

<h1 align="center">Ardia</h1>

<p align="center">
  Room to browse.<br>
  An open-source Chromium browser with a collapsible sidebar, split views and built-in uBlock Origin.
</p>

<p align="center">
  <strong><a href="https://ardia.dev/downloads/">Download Ardia</a></strong> ·
  <a href="https://ardia.dev/arc/">Move from Arc</a> ·
  <a href="https://ardia.dev/cli/">CLI</a> ·
  <a href="https://ardia.dev/benchmarks/">Benchmarks</a> ·
  <a href="https://ardia.dev/release-notes/">Release notes</a> ·
  <a href="https://discord.gg/TdhuXrbcA6">Discord</a>
</p>

![Ardia with pinned tabs in the sidebar and Wikipedia open to The Hay Wain](apps/site/src/assets/shots/window.webp)

## Install

| Platform | Downloads |
| --- | --- |
| macOS 14+ | [Download Ardia 0.2.53](https://github.com/ardia-browser/ardia/releases/download/v0.2.53/Ardia-0.2.53.dmg) (Apple Silicon, 209 MB DMG) · [Intel](https://ardia.dev/downloads/) · [Nightly](https://ardia.dev/nightly) |
| Windows | [x64 and Arm64 installers](https://ardia.dev/downloads/) |
| Linux | [Packages and install commands for x86-64 and Arm64](https://ardia.dev/docs/linux) · [NixOS](nix/README.md) · [Set the default browser](scripts/linux/linux-port.md#default-browser-launch-at-login-and-links-to-other-apps) |
| iPhone | [TestFlight](https://testflight.apple.com/join/yXHasDmr) |
| Android | [APK](https://ardia.dev/downloads/) |

## On desktop

Pin your everyday tabs, keep work and personal profiles separate, and drag a tab onto the page to open up to three panes.
Switch tabs during a video and it floats into the corner. Install extensions from the Chrome Web Store.

<p>
  <img width="49%" src="apps/site/src/assets/shots/split.webp" alt="MDN and Wikipedia open side by side">
  <img width="49%" src="apps/site/src/assets/shots/pip.webp" alt="A video playing over a Wikipedia article in Picture in Picture">
</p>

## Build it yourself

The desktop app uses Rust and GPUI. Builds fetch a matching [ArdiaCore engine](.agents/guides/engine.md). Engine changes build on Engine CI.
Install the [pinned Rust toolchain](rust-toolchain.toml) with rustup, plus Node 24 and pnpm 12.
For a local macOS build, install Xcode 26+ and run these commands from the repository root.

```sh
pnpm install
scripts/build-gpui-macos.sh --out build
open -g -n --env ARDIA_BACKGROUND=1 --env ARDIA_DATA_DIR="$(mktemp -d "$HOME/.ardia.XXXXXX")" build/Ardia.app
```

This starts a hidden instance with a fresh profile. Run `scripts/gpui-checks.sh` for desktop checks and
`pnpm typecheck` and `pnpm test` for the workspace.

[Contributing](CONTRIBUTING.md) · [Desktop UI preview](CONTRIBUTING.md#preview-a-rust-desktop-view) · [iPhone](apps/iphone/AGENTS.md) · [Android](apps/android/README.md) · [Website](apps/site/README.md)

## Sponsors

[Blacksmith](https://www.blacksmith.sh) runs our heaviest CI builds. Thanks to our [monthly donors](https://ardia.dev/#sponsors). [Support Ardia](https://ardia.dev/donate/)

<a href="https://www.greptile.com/?utm_source=oss_badge&utm_medium=readme&utm_campaign=greptile_for_open_source"><img src="https://www.greptile.com/badge.svg" alt="Greptile reviews pull requests"></a>

## License

Ardia ships under [GPLv3](LICENSE). Ardia’s own source files use [Apache 2.0](LICENSE.Apache-2.0).
See [NOTICE](NOTICE) for Chromium, uBlock Origin and other third-party licenses.
