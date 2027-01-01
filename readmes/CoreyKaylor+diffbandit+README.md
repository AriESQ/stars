<p align="center">
  <img src="docs/assets/logo.png" alt="DiffBandit logo" width="160">
</p>

<h1 align="center">diffbandit</h1>

<p align="center">
  <a href="https://github.com/CoreyKaylor/diffbandit/actions/workflows/ci.yml"><img src="https://github.com/CoreyKaylor/diffbandit/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://github.com/CoreyKaylor/diffbandit/releases"><img src="https://img.shields.io/github/v/release/CoreyKaylor/diffbandit?include_prereleases" alt="Release"></a>
</p>

<p align="center">
  Standalone terminal diff, 3-way merge, and Git / Jujutsu workbench — plus the native Rust core powering <a href="https://github.com/CoreyKaylor/diffbandit.nvim">diffbandit.nvim</a>.
</p>

DiffBandit is a terminal diff viewer and full Git / Jujutsu (`jj`) workbench built around a natural comparison model: the source document keeps its original shape and line numbers, the destination document keeps its own shape and line numbers, and a compact connector gutter draws the relationship between them.

Instead of inserting visual diff noise into either document or stretching rows to force alignment, DiffBandit preserves each side as you normally read it. The middle gutter carries the explanation: additions, deletions, changes, word-level emphasis, scroll-clipped regions, and 3-way merge relationships are routed between documents without distorting either one.

## Features

- **IntelliJ-grade diff engine** (`diffbandit-diff`): zero-dependency pure Rust port of JetBrains IntelliJ IDEA's diff and simple-conflict resolution pipeline (bidirectional Myers LCS, whitespace-agnostic line alignment, boundary sliding, word-level sub-block splitting, and intra-line emphasis).
- **Smooth Kitty Graphics rendering** (`diffbandit-gfx`): anti-aliased cubic-bezier diff ribbons, clickable pixel-resolution overview minimaps, and cubic-bezier commit & branch fork graphs in terminals supporting the Kitty graphics protocol + Unicode placeholders (Ghostty, Kitty, Rex, tmux 3.3+ with passthrough).
- **Full non-Kitty fallback**: automatic capability probing with a first-class Unicode / Powerline cell renderer (`--cells` / `gzk`) drawing directional transition wedges, vertical rails, 2x half-block minimaps, and 4-way box-drawing DAGs everywhere else.
- **Scroll lock**: scrolling one pane glides the other through the diff, holding cleanly at an added or deleted region's origin (`s` toggles scroll lock ON/OFF).
- **Files & staging sidebar (`1:Files`)**: tree and flat-list views (`t`), directory folding (`za`), live fuzzy filtering (`/`), per-file and per-hunk staging (`Space`) with `▎` hunk markers, file actions (`a`), commit/amend modal (`cc` / `Ctrl-A`), and safe snapshot undo (`u`).
- **Commit / Change Graph (`2:Log`)**: full-width DAG with Kitty bezier graph, commit detail & diffstat inspector, live fuzzy filter (`/`), `--all`/HEAD scope (`a`), cherry-pick (`y`), revert (`v`), and safe Soft/Mixed/Hard reset (`X`).
- **Branches & Bookmarks workspace (`3:Br` / `3:Bm`)**: origin (merge-base) detection, ahead/behind divergence vs trunk & upstream, embedded Bezier fork diagram, changed-files inspector, checkout (`Space`), create (`n`), merge (`m`), rebase (`r`), delete (`d`/`D`), and remote fetch/pull/push (`f`/`p`/`P`).
- **Stashes workspace (`4:St`)**: full-width stash table with live fuzzy filter, tracked + untracked (`-u`) file preview, `Enter` diff inspection, apply (`a`), pop (`p`), drop (`d`), and create (`n`/`Z`).
- **Visual Interactive Rebase Planner**: oldest-to-newest visual plan (`i` in Log, `r` in Branches) with color-coded `[pick  ]`/`[reword]`/`[squash]`/`[fixup ]`/`[drop  ]` pills, `╰─▲` fold connectors, inline commit-message editor, live `Before → After` Resulting History preview, `--autostash` toggle (`A`), and guardrails.
- **3-way merge & guided conflict recovery**: dual-ribbon local / result / remote resolver with accept local (`>>`), accept remote (`<<`), accept both (`gb`/`gB`), IntelliJ simple conflict auto-resolution (`gm`), undo/redo (`u`/`Ctrl-R`), save & stage (`w`), and a pinned Guided Conflict Recovery Card (`gc` Continue, `gs` Skip, `ga` Abort).
- **Git Reflog Time Machine (`O` / `diffbandit reflog`)**: visual timeline with color-coded `[RESET   ]`/`[REBASE  ]`/`[AMEND   ]`/`[COMMIT  ]` badges, live `Delta vs current HEAD` inspector, `Enter` diff recovery, non-destructive rescue branch (`b`), cherry-pick (`y`), and Soft/Mixed/Hard restore (`r`).
- **First-class Jujutsu (`jj`) & Mercurial (`hg`) workbenches**: automatic detection in colocated or native `jj` workspaces (shortest-unique-prefix Change ID highlighting, custom revsets, hunk-level squash staging, Operation Log Time Machine) and scoped Mercurial (`.hg`) workspaces (working-copy/revision diffs, file-level commit selection & amend, log/DAG with `graft`/`backout`, branches/bookmarks, and 3-way `hg resolve`).
- **Recursive folder diff & editable `diffbandit edit`**: aligned 3-column tree comparison with streaming byte-level verification (no external `md5sum` subprocesses), status filters (`s`), live fuzzy filter (`/`), drill-down into child diffs (`Enter`/`o`) with `q` return, and editable right-folder mode (`diffbandit edit <L> <R>`, `<<` take left, `u` undo, `g>` keep-only-this-hunk for `jj split` / `jj squash -i`).
- **Binary hex diff & visual image diff**: automatic binary detection with canonical 16-byte side-by-side hex + ASCII dumps, hex byte-offset gutters, and byte-level diff highlighting — plus interactive Kitty Graphics visual image diffing (5 modes, `x` toggles Visual ↔ Hex/XML).
- **Editor & Neovim handoff**: jump straight to `$EDITOR` at the active hunk (`gf`) or hand off the live session to `diffbandit.nvim` for full LSP editing (`E`).
- **Shared C/FFI library (`diffbandit-ffi`)**: exports the diff, word-emphasis, simple-merge, moved-block, structured/lockfile, binary hex, recursive folder compare, unchanged-line fold, unified diff parser, visual image diff, minimap, and DAG graph engines over C ABI (`libdiffbandit_ffi`) so [`diffbandit.nvim`](https://github.com/CoreyKaylor/diffbandit.nvim) can run at native speed with a 100% pure-Lua fallback.

## Demo

Recorded in Ghostty so anti-aliased Kitty Graphics Bezier ribbons, pixel minimaps, commit & branch fork graphs, and visual image diffs show natively (every other terminal automatically uses the Unicode cell renderer).

<h3>Diff view, moved-with-edits blocks, folding & smart lockfiles</h3>

Automatic Dependency Delta View for `Cargo.lock` (`x` toggles raw), violet cross-ribbons for moved-with-edits functions (`gM` aligns side-by-side, highlighting only the tweaked token), and unchanged-line folding (`gzf`).

<img src="docs/demo/ghostty/01-diff-and-moved-blocks.gif" alt="DiffBandit TUI showing Smart Cargo.lock diff, Bezier ribbons, moved-with-edits detection, side-by-side alignment, and unchanged-line folding" width="880">

<h3>Visual image diffing (Kitty Graphics)</h3>

Five interactive comparison modes — Side-by-Side (`1`), Swipe Curtain (`2`, `h`/`l` slide), Onion Skin (`3`), Perceptual Pixel Diff (`4`) with bounding boxes, and Difference `|A−B|` (`5`) — plus `x` to toggle straight into Binary Hex Diff.

<img src="docs/demo/ghostty/02-visual-image-diff.gif" alt="Visual image diffing in Ghostty across side-by-side, swipe curtain, onion skin, perceptual pixel diff, subtract, and hex views" width="880">

<h3>Git workbench: Bezier commit graph, branches & visual interactive rebase</h3>

Full-width cubic-bezier commit DAG (`2:Log`), Branches & Divergence workspace (`B`) with embedded fork diagram, and the Visual Interactive Rebase Planner (`i`) with live `Before → After` history preview.

<img src="docs/demo/ghostty/03-git-workbench-log-branches-rebase.gif" alt="Git Commit Graph, Branches fork diagram, and Visual Interactive Rebase Planner" width="880">

<h3>Three-way merge & simple conflict resolution</h3>

Dual Kitty Bezier ribbons linking `LOCAL | RESULT | REMOTE`: auto-resolve non-overlapping word-level conflicts (`gs`), accept both sides (`gb`), or take local (`>>`) / remote (`<<`) per conflict.

<img src="docs/demo/ghostty/04-three-way-merge.gif" alt="Three-way merge with dual Bezier ribbons, simple conflict resolution, accept both, and accept local" width="880">

<h3>Recursive folder diff, binary hex diff & live whitespace toggle</h3>

Aligned 3-column tree comparison (`diffbandit edit`), status filtering (`s`), drill-down into canonical 16-byte Binary Hex Diff (`00000000` offset gutter + byte-level emphasis), and live whitespace ignore (`gzw`).

<img src="docs/demo/ghostty/05-folder-and-hex-diff.gif" alt="Recursive folder diff, binary hex diff with byte-offset gutter, and live whitespace ignore toggle" width="880">

<h3>Per-hunk staging, commit modal & Git Reflog Time Machine</h3>

Stage individual hunks (`Space` with green `▎` gutter markers), write commits in the floating modal (`cc`), and travel safely through `git reflog` (`O`) with live `Delta vs current HEAD` inspection.

<img src="docs/demo/ghostty/06-staging-commit-and-reflog.gif" alt="Per-hunk staging, commit message modal, and Git Reflog Time Machine" width="880">

## Requirements

- Rust 1.75+ toolchain (`cargo`) to build from source.
- `git` for Git repositories (invoked directly so user hooks, SSH/GPG signing, and credential helpers always work).
- `jj` (optional) for Jujutsu repositories.
- A terminal with Kitty graphics + Unicode placeholder support (Ghostty, Kitty, Rex, or libghostty-based terminals; or tmux 3.3+ with `allow-passthrough on`) for anti-aliased bezier ribbons, pixel minimaps, and the title-bar logo. Every other terminal automatically uses the Unicode cell renderer.

## Rendering

Connectors, minimaps, and commit graphs draw as smooth, anti-aliased pixel graphics in terminals that answer the in-band Kitty graphics probe:

- Ghostty (including automatic sRGB → Display P3 conversion on macOS)
- Kitty
- Rex
- anything based on libghostty

Detection is automatic at startup, including inside tmux 3.3+ with `allow-passthrough on`. Everywhere else — including iTerm2, Terminal.app, and Zellij — DiffBandit automatically renders the same routes with Unicode transition wedges, vertical rails, 2x half-block minimaps, and 4-way box-drawing graphs.

Toggle renderers live at any time with `gzk`, or override via CLI / environment:

```sh
diffbandit --kitty              # force Kitty Graphics bezier ribbons & pixel minimaps
diffbandit --cells              # force Unicode cell renderer
diffbandit --cells --cell-wedges # use Powerline cell-fill diagonal wedges
diffbandit --p3                 # force Display P3 image colorspace
diffbandit --srgb               # force sRGB image colorspace
diffbandit --cell-px 18x36      # override measured cell pixel size
```

Environment variables:

- `DIFFBANDIT_CONNECTOR_RENDERER=auto|kitty|cells`
- `DIFFBANDIT_CELL_WEDGES=1`
- `DIFFBANDIT_THEME=<name|path>` (e.g. `terminal`, `tokyo-night`, `gruvbox-dark`, `light`, `nvim`)
- `DIFFBANDIT_TRANSPARENT=1`
- `DIFFBANDIT_CONFIG=/path/to/config.toml`
- `DIFFBANDIT_VCS=auto|git|jj|hg` (force Git, jj, or Mercurial in a colocated repo)

## Themes, Transparent Background & Configuration

DiffBandit ships with built-in color themes, live terminal palette inheritance, transparent background support, and an optional XDG config file (`~/.config/diffbandit/config.toml`):

```sh
diffbandit --transparent             # inherit your terminal's native background (toggle live with gzt)
diffbandit --theme terminal          # derive colors live from your terminal palette (OSC 10/11/4)
diffbandit --theme terminal --transparent
diffbandit --theme tokyo-night       # use a built-in theme preset
diffbandit --theme nvim              # reuse diffbandit.nvim's cached Neovim colorscheme
diffbandit --list-themes             # list all built-in and custom themes
```

Built-in presets: `dark` (`catppuccin-mocha`), `light`, `terminal`, `nvim`, `catppuccin-latte`, `tokyo-night`, `gruvbox-dark`, `gruvbox-light`, `nord`, `rose-pine`, `kanagawa`, `dracula`, and `one-dark`.

When `--theme terminal` is selected, DiffBandit queries your terminal's live foreground (`OSC 10`), background (`OSC 11`), and 16-color ANSI palette (`OSC 4`) at startup, detects dark vs light automatically, and blends readable diff bands, word emphasis, Kitty Bezier ribbons, commit graph lanes, and syntax highlights to match your terminal theme.

Persist preferences or override individual colors in `~/.config/diffbandit/config.toml` (or place standalone theme files in `~/.config/diffbandit/themes/<name>.toml` with an optional `base = "dark"`):

```toml
renderer = "auto"            # "auto" | "kitty" | "cells"
fold = false
fold_context = 3

[theme]
name = "terminal"            # built-in preset, "terminal", "nvim", or custom theme name/path
transparent = true

[theme.colors]               # optional per-token overrides on top of the selected theme
accent = "#7aa2f7"
bg_selected = "#292e42"

[theme.ribbons]              # optional diff band & Kitty ribbon overrides
add = "#1f4d3a"
delete = "#5e2e3d"
change = "#2a4365"
```

Precedence is `CLI flags` > `DIFFBANDIT_*` environment variables > `config.toml` > defaults.

## Install

### Quick install script (Linux, macOS, Windows)

Linux & macOS (downloads the latest prebuilt binary, verifies `SHA256SUMS.txt`, and installs to `~/.local/bin`):

```sh
curl -fsSL https://raw.githubusercontent.com/CoreyKaylor/diffbandit/main/install.sh | sh
```

Windows (PowerShell):

```powershell
irm https://raw.githubusercontent.com/CoreyKaylor/diffbandit/main/install.ps1 | iex
```

Pass `--git-subcommand` to `install.sh` (or symlink `git-diffbandit`) to enable `git diffbandit`:

```sh
curl -fsSL https://raw.githubusercontent.com/CoreyKaylor/diffbandit/main/install.sh | sh -s -- --git-subcommand
```

### Homebrew (macOS & Linux)

```sh
brew install coreykaylor/tap/diffbandit
```

### Arch Linux

Install a `pacman`-tracked package directly from the repository `PKGBUILD`:

```sh
curl -fsSLO https://raw.githubusercontent.com/CoreyKaylor/diffbandit/main/packaging/aur/diffbandit-bin/PKGBUILD
makepkg -si
```

### Cargo & `cargo-binstall`

```sh
# Fast prebuilt binary install via cargo-binstall (no compile)
cargo binstall diffbandit

# Or compile from crates.io
cargo install diffbandit
```

### Prebuilt archives & `mise`

Tagged releases on [GitHub Releases](https://github.com/CoreyKaylor/diffbandit/releases) ship prebuilt archives with `SHA256SUMS.txt` for:

- `x86_64-unknown-linux-gnu` & `aarch64-unknown-linux-gnu` (`.tar.gz`)
- `aarch64-apple-darwin` & `x86_64-apple-darwin` (`.tar.gz`)
- `x86_64-pc-windows-msvc` (`.zip`)

Each target publishes two archives:
- `diffbandit-<tag>-<target>.{tar.gz,zip}` — full bundle with the `diffbandit` CLI, `libdiffbandit_ffi.{so,dylib,dll}`, and `include/diffbandit.h`.
- `libdiffbandit_ffi-<tag>-<target>.{tar.gz,zip}` — compact native FFI library + C header for [`diffbandit.nvim`](https://github.com/CoreyKaylor/diffbandit.nvim) and external LuaJIT / C consumers.

Works directly with [`mise`](https://mise.jdx.dev/) as well:

```sh
mise use -g github:CoreyKaylor/diffbandit
```

### From source

```sh
# Build the standalone TUI binary and native FFI shared library
cargo build --release

# Install `diffbandit` into ~/.cargo/bin
cargo install --path crates/diffbandit-tui

# Optional: enable `git diffbandit`
ln -sf ~/.cargo/bin/diffbandit ~/.local/bin/git-diffbandit
```

The release build also produces `target/release/libdiffbandit_ffi.{so,dylib,dll}` for consumption by [`diffbandit.nvim`](https://github.com/CoreyKaylor/diffbandit.nvim) and other FFI hosts.

### Shell Completions

Homebrew and Arch Linux packages install Fish, Zsh, and Bash completions automatically. You can also generate native completion scripts (with dynamic Git/Jujutsu/Mercurial revision completion) or a [`usage`](https://usage.jdx.dev/) KDL spec directly from the binary:

```sh
# Fish
diffbandit completions fish > ~/.config/fish/completions/diffbandit.fish

# Zsh (ensure the directory is in your $fpath)
diffbandit completions zsh > "${fpath[1]}/_diffbandit"

# Bash
mkdir -p ~/.local/share/bash-completion/completions
diffbandit completions bash > ~/.local/share/bash-completion/completions/diffbandit
```

#### With [`usage`](https://usage.jdx.dev/) (Fish, Zsh, Bash, PowerShell, Nushell)

```sh
# Fish
usage generate completion fish diffbandit --usage-cmd "diffbandit completions usage" --install

# Zsh / Bash / PowerShell / Nushell
usage generate completion zsh diffbandit --usage-cmd "diffbandit completions usage" --install
usage generate completion bash diffbandit --usage-cmd "diffbandit completions usage" --install
usage generate completion powershell diffbandit --usage-cmd "diffbandit completions usage" --install
usage generate completion nu diffbandit --usage-cmd "diffbandit completions usage" --install
```

## Quick Start & CLI Usage

Arguments mirror `git diff` and `diffbandit.nvim`'s launcher:

```sh
diffbandit                            # working tree changes with sidebar panel
diffbandit --staged                   # staged changes only (--cached alias)
diffbandit compare                    # current branch vs merge-base with trunk
diffbandit compare --direct main      # working tree directly against main
diffbandit show HEAD                  # review a single commit
diffbandit main..feature              # compare two revisions directly
diffbandit main...feature             # compare two revisions via merge-base
diffbandit log                        # open full-width Commit / Change Graph
diffbandit reflog                     # open Git Reflog Time Machine
diffbandit ops                        # open Jujutsu Operation Log Time Machine
diffbandit diff left.rs right.rs      # compare two files or folders directly (no repo needed)
diffbandit folder dir_a dir_b         # recursive folder comparison with drill-down
diffbandit edit left right            # editable file/folder diff (right side editable; jj split)
diffbandit -b                         # ignore whitespace differences (toggle live with gzw)
diffbandit merge path/to/file.rs      # open 3-way merge for a conflicted repo file
diffbandit merge BASE LOCAL REMOTE [OUT] # standalone 3-way merge (git mergetool / jj)
diffbandit pager [--dark|--light]     # ANSI + Kitty ribbon pager (stdin / Lazygit)
diffbandit ext-diff [OPTIONS] ...     # GIT_EXTERNAL_DIFF renderer (Lazygit extDiff)
diffbandit completions <TARGET>       # print shell completions (fish, bash, zsh, usage)
```

### Lazygit Diff Renderer

`diffbandit pager` and `diffbandit ext-diff` reuse the exact same diff, moved-block, structured/lockfile, visual image diff, Kitty Bezier ribbon, and Unicode cell-connector engines as the interactive TUI (and automatically load `diffbandit.nvim`'s cached `pager-theme-<dark|light>.json` colorscheme if present):

```yaml
# ~/.config/lazygit/config.yml (Lazygit v0.64+)
git:
  diffRenderers:
    - type: stdinFilter
      name: diffbandit
      colorArg: never
      command: diffbandit pager --{{colorScheme}} --width={{width}}

    - type: extDiff
      name: diffbandit ext-diff
      command: diffbandit ext-diff --{{colorScheme}} --width={{width}} --context={{diffContext}}
```

### External merge & diff tool

Git:

```sh
git config --global mergetool.diffbandit.cmd 'diffbandit merge "$BASE" "$LOCAL" "$REMOTE" "$MERGED"'
git config --global mergetool.diffbandit.trustExitCode true
git config --global difftool.diffbandit.cmd 'diffbandit diff "$LOCAL" "$REMOTE"'
```

Jujutsu (`~/.config/jj/config.toml`):

```toml
[merge-tools.diffbandit]
program = "diffbandit"
merge-args = ["merge", "$base", "$left", "$right", "$output"]
diff-args = ["diff", "$left", "$right"]
merge-tool-edits-conflict-markers = false

[ui]
merge-editor = "diffbandit"
```

## Workspaces

Switch between full-width workspaces from anywhere using number keys (`1`–`4`) or uppercase mnemonics (`C`, `L`, `B`, `S`, `O`):

- **`1` / `C` — Files & Diff Panel**: live working-tree review with tree/list toggle (`t`), per-file and per-hunk staging (`Space`), commit/amend modal (`cc`), file actions (`a`), and automatic 3-way merge for conflicted files.
- **`2` / `L` — Commit / Change Graph**: Kitty bezier DAG (or Unicode cell DAG), commit detail & diffstat inspector, fuzzy filter (`/`), commit review (`Enter`), interactive rebase (`i`), cherry-pick (`y`), revert (`v`), and safe reset (`X`).
- **`3` / `B` — Branches / Bookmarks**: local and remote branches with merge-base origin, ahead/behind divergence bar, embedded Bezier fork graph, changed files, checkout (`Space`), create (`n`), merge (`m`), rebase (`r`), delete (`d`/`D`), and remote sync (`f`/`p`/`P`).
- **`4` / `S` — Stashes (Git) / Operation Log (Jujutsu)**: full-width Git stashes (apply/pop/drop/diff) or Jujutsu's atomic `jj op log` time machine (`u` undo, `Enter`/`r` restore).
- **`O` — Time Machine**: opens the **Git Reflog Time Machine** in Git repositories (`Enter` diff vs `HEAD`, `b` non-destructive rescue branch, `y` cherry-pick, `r` Soft/Mixed/Hard reset) or the **Operation Log** in Jujutsu repositories.

## Visual Interactive Rebase Planner

Press `i` on any ancestor commit in the Git Commit Graph (or `r` on a branch in the Branches workspace) to open the full-width Interactive Rebase Planner:

- Commits are listed **oldest → newest** with color-coded action pills (`[pick  ]`, `[reword]`, `[squash]`, `[fixup ]`, `[drop  ]`) and `╰─▲` fold connectors.
- Live **Resulting History (`Before → After`)** preview and commit diff inspector update on every keypress.
- Inline floating commit-message editor (`r` / `e`) writes exact messages via non-interactive `GIT_SEQUENCE_EDITOR` + `GIT_EDITOR` scripts.
- Built-in guardrails prevent squashing/fixing up the first active commit and warn when the worktree is dirty (with `A` to toggle `--autostash`).
- If a rebase, cherry-pick, or revert hits conflicts, DiffBandit automatically hands off into **3-Way Merge** with a pinned **Guided Conflict Recovery Card** (`gc` Continue, `gs` Skip, `ga` Abort).

## Jujutsu (`jj`) Workbench

In any Jujutsu workspace (colocated or standalone), DiffBandit switches to the `jj` backend automatically (`DIFFBANDIT_VCS=git` forces Git in a colocated repo).

| DiffBandit | Jujutsu (`jj`) |
|---|---|
| Working tree (`1:Files`) | `@-` → `@` (or `@--` → `@` with stage markers when an undescribed staging change `@-` is active) |
| Stage file / hunk (`Space`) | Auto-inserts an empty staging change under `@` if needed and squashes into `@-` (hunk-level via non-interactive `jj diffedit`) |
| Undo (`u`) | Restores exact pre-action operation (`jj op restore` / `jj undo`) |
| Change Graph (`2:Log`) | Shortest-unique-prefix Change IDs, `@`/`×`/`○`/`◆` glyphs, `[conflict]`/`[divergent]`/`(empty)` badges, `:` custom revsets (`all()`, `mutable()`, `conflicts()`, `trunk()..@`), `n` new/insert/merge, `e` edit (auto-opens 3-way merge on `[conflict]`), `d` describe, `s` squash, `r` rebase (`-b`/`-s`/`-r`), `b` set bookmark, `y` duplicate, `v` revert, `D` abandon |
| Bookmarks (`3:Bm`) | Local & remote bookmarks with divergence vs `trunk()` (falling back to local `main`/`master`), `Space` new change, `e` edit, `m` move/set to `@`/`@-`, `M` merge `@ + bookmark`, `r` rebase, `t` track, `D` forget, `P` push |
| Operation Log (`4:Ops` / `O`) | Full `jj op log` + syntax-colored `jj op show` inspector, `/` filter, `Enter`/`r` restore operation, `u` `jj undo` |

## Default Keys

Press `?` or `g?` in any view for the live keybinding overlay.

### Diff & Global (also work from the Files panel)

| Key | Action |
| --- | --- |
| `j` / `k` | In panel: select file; in diff: move cursor down / up (with scroll lock) |
| `J` / `K` | In panel: scroll previewed diff half a page down / up |
| `Ctrl-d` / `Ctrl-u` | Scroll half a page down / up |
| `]c` / `[c` | Next / previous hunk (or conflict in 3-way merge) |
| `]f` / `[f` | Next / previous changed file |
| `]d` / `[d` | Align both panes to bottom / top of documents |
| `]s` | Snap opposite pane to cursor line |
| `Space` | Toggle stage for active hunk (in diff) or selected file (in panel) |
| `>>` | Apply left hunk to right working-tree file (or accept local in 3-way merge) |
| `<<` | Accept remote in 3-way merge |
| `u` | Undo last DiffBandit action (or `jj undo` in Jujutsu repos) |
| `/` / `n` / `N` | Live fuzzy filter (in panels/workspaces) or incremental search (in diff) |
| `s` | Toggle scroll-lock ON/OFF |
| `gzp` / `gzk` / `gzt` | Toggle sidebar panel / Kitty Graphics vs cell renderer / transparent background |
| `1`–`4` / `C` `L` `B` `S` `O` | Switch workspaces: Files, Log, Branches/Bookmarks, Stashes/Ops, Time Machine |
| `cc` | Open commit message modal (`Ctrl-A` toggles amend) |
| `gf` / `E` | Open file at cursor in `$EDITOR` / hand off live session to `diffbandit.nvim` |
| `R` / `?` / `q` | Refresh / help overlay / quit |

### 3-Way Merge & Conflict Recovery

| Key | Action |
| --- | --- |
| `]c` / `[c` | Next / previous conflict |
| `>>` / `gl` | Accept local (`ours`) into result |
| `<<` / `gr` | Accept remote (`theirs`) into result |
| `gb` / `gB` | Accept both sides (local-then-remote / remote-then-local) |
| `gm` | Auto-resolve all simple non-overlapping word-level conflicts |
| `gx` | Reset active conflict to base |
| `u` / `Ctrl-r` | Undo / redo merge edits |
| `w` | Write resolved result (and stage in Git / snapshot in `jj`) |
| `gc` / `gs` / `ga` | Continue / Skip / Abort active rebase, cherry-pick, revert, or merge |

## Workspace Crates

- **`crates/diffbandit-diff`** — Zero-dependency pure Rust port of IntelliJ IDEA's line/word diff, hunk staging, and 3-way simple conflict resolution engine (`unsafe_code = "deny"`).
- **`crates/diffbandit-gfx`** — Zero-dependency pure Rust cubic-bezier ribbon geometry, 4x-subsampled AA RGBA rasterizer, pixel minimap, DAG layout & bezier graph rasterizer, Display P3 conversion, RFC 1950/1951 zlib + PNG encoder, Kitty Graphics protocol encoder, and Unicode/Powerline cell connector solver (`unsafe_code = "deny"`).
- **`crates/diffbandit-vcs`** — Unified Git and Jujutsu (`jj`) backend with snapshot undo, interactive rebase execution, sequencer conflict recovery, Git reflog, and Jujutsu Operation Log (`unsafe_code = "deny"`).
- **`crates/diffbandit-tui`** (published as `diffbandit`) — Standalone interactive `diffbandit` TUI binary (`unsafe_code = "deny"`).
- **`crates/diffbandit-ffi`** — C ABI shared/static library (`libdiffbandit_ffi`) consumed by `diffbandit.nvim` via LuaJIT FFI (and usable from any C-FFI language).

## Integration with `diffbandit.nvim`

[`diffbandit.nvim`](https://github.com/CoreyKaylor/diffbandit.nvim) automatically detects `libdiffbandit_ffi` when present (via `DIFFBANDIT_NATIVE_LIB` or standard library paths) to accelerate diffing, word emphasis, simple merge resolution, pixel minimaps, and commit/fork graphs — while keeping a 100% pure-Lua fallback whenever the native library is absent (`DIFFBANDIT_NATIVE=0` disables FFI explicitly).

## Testing

```sh
cargo test --workspace
cargo clippy --workspace --all-targets -- -D warnings

# Live Kitty Graphics visual demo (Ghostty, Kitty, Rex, or tmux with allow-passthrough):
cargo run --release -p diffbandit-gfx --example showcase
```

## Acknowledgments

Huge thanks to [JetBrains](https://www.jetbrains.com/) for open-sourcing the diff engine that powers IntelliJ IDEA and the rest of their IDEs ([`intellij-community`](https://github.com/JetBrains/intellij-community), Apache 2.0). DiffBandit's `diffbandit-diff` crate ports that line- and word-level comparison pipeline and simple-conflict resolver cleanly into zero-dependency Rust so block boundaries, boundary sliding, and intra-line emphasis match what the IDE shows.

## License

Licensed under the Apache License, Version 2.0. See [`LICENSE`](LICENSE).
