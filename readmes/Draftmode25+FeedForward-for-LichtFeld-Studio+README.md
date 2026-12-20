# FeedForward for LichtFeld Studio

**Go from handheld video to a 3D reconstruction in minutes.** FeedForward
estimates where the camera was for each frame, builds a point cloud and
exports a COLMAP-format dataset ready for Gaussian splat training in LichtFeld
Studio. Start with a video or ordered photos.

| Example | Model | Input views | Reconstruction and export |
| --- | --- | ---: | ---: |
| Office library | VGGT-Omega | 72 | 30 seconds |
| City street | LoopMap | 120 | 29 seconds |
| Public park | LoopMap | 240 | 2 minutes 31 seconds |

Measured on an RTX 4070 Ti SUPER. Times include frame preparation,
reconstruction and dataset export. Gaussian splat training is a separate step.
Runtime varies with frame count, settings and GPU. The City street time is
from a repeat run with FeedForward 1.1.0 and a warm kernel cache. The original
downloadable reconstruction took 68 seconds. In a separate five-pass
street test, LoopMap inference dropped from 53.11 seconds in FeedForward 1.0.0
to 20.97 seconds in 1.1.0. See the
[benchmark report](https://github.com/Draftmode25/FeedForward-for-LichtFeld-Studio/releases/download/v1.1.0/LoopMap-1.1.0-tests.md).

**Version 1.2.0**. See the [installation and model setup guide](SETUP.md)
for screenshots, access requests and troubleshooting. [Check system requirements](#system-requirements)
before downloading a model.

## From video to Gaussian splat

Follow the red camera path as the COLMAP point cloud builds up, then fly
through the trained splat in LichtFeld Studio. Each 22-second demo replays
the finished reconstruction in capture order.

### Office library · VGGT-Omega

https://github.com/user-attachments/assets/617540c6-a4ac-4581-a2ce-d7a5ad2ee1e6

### City street · LoopMap

https://github.com/user-attachments/assets/966e4c15-50a1-42d5-8d08-8622f8dded9c

### Public park · LoopMap

https://github.com/user-attachments/assets/3fbdb879-8189-42a5-bda7-996551f5b6b8

## Examples

Select a scene to watch its demo. Download the **LichtFeld project** to open
the trained scene, the **PLY** for a splat viewer or the **COLMAP dataset**
to train from the reconstructed cameras and images.

| Scene | Training views | Source clip | Downloads |
| --- | ---: | --- | --- |
| [Office library](https://draftmode25.github.io/FeedForward-for-LichtFeld-Studio/#office) | 72 | 18 seconds | [LichtFeld](https://github.com/Draftmode25/FeedForward-for-LichtFeld-Studio/releases/download/examples-v1/Office-Library.licht) · [PLY](https://github.com/Draftmode25/FeedForward-for-LichtFeld-Studio/releases/download/examples-v1/Office-Library.ply) · [COLMAP](https://github.com/Draftmode25/FeedForward-for-LichtFeld-Studio/releases/download/examples-v1/Office-Library-with-notices.zip) |
| [City street](https://draftmode25.github.io/FeedForward-for-LichtFeld-Studio/#street) | 120 | 30 seconds | [LichtFeld](https://github.com/Draftmode25/FeedForward-for-LichtFeld-Studio/releases/download/examples-v1/City-Street.licht) · [PLY](https://github.com/Draftmode25/FeedForward-for-LichtFeld-Studio/releases/download/examples-v1/City-Street.ply) · [COLMAP](https://github.com/Draftmode25/FeedForward-for-LichtFeld-Studio/releases/download/examples-v1/City-Street-with-notices.zip) |
| [Public park](https://draftmode25.github.io/FeedForward-for-LichtFeld-Studio/#park) | 240 | 1 minute 54 seconds | [LichtFeld](https://github.com/Draftmode25/FeedForward-for-LichtFeld-Studio/releases/download/examples-v1/Public-Park.licht) · [PLY](https://github.com/Draftmode25/FeedForward-for-LichtFeld-Studio/releases/download/examples-v1/Public-Park.ply) · [COLMAP](https://github.com/Draftmode25/FeedForward-for-LichtFeld-Studio/releases/download/examples-v1/Public-Park-with-notices.zip) |

Original footage and frames © 2026 Joshua Trapani (Draftmode25). No new
footage license or redistribution permission is offered. Office library uses
Meta VGGT-Omega. City street and Public park use Meta LoopMap. The FAIR
terms limit research materials and their results to noncommercial research.
Treat the derived scenes and demos accordingly. Read the notices for
[Office library](https://draftmode25.github.io/FeedForward-for-LichtFeld-Studio/Office-Library/MODEL_USAGE_NOTICE.txt),
[City street](https://draftmode25.github.io/FeedForward-for-LichtFeld-Studio/City-Street/MODEL_USAGE_NOTICE.txt)
and [Public park](https://draftmode25.github.io/FeedForward-for-LichtFeld-Studio/Public-Park/MODEL_USAGE_NOTICE.txt)
before downloading any ZIP, PLY or LichtFeld project. Keep the matching notice
with each asset. Original release files may lack embedded notices.

## Choose a model

| Backend | Good starting use | Balanced frame ceiling | Access |
| --- | --- | ---: | --- |
| [LingBot-Map 1.0](https://github.com/Robbyant/lingbot-map) | Legacy streaming with PyTorch SDPA | 320 | Public, Apache-2.0 |
| [LingBot-Map 2.0](https://github.com/Robbyant/lingbot-map-v2) | Fast causal streaming and longer walks. No GCR or global loop correction | 1,200 | Public, CC BY-NC 4.0 plus component terms |
| [VGGT-Omega](https://github.com/facebookresearch/vggt-omega) | One global pass on a compact set of overlapping views | 64 | Gated, FAIR noncommercial research |
| [LoopMap](https://github.com/facebookresearch/loopmap) | Iterative alignment from the original images with optional CPU offload | 120 | Gated, FAIR noncommercial research |

On first use, **Iterative** selects **LoopMap** and **Feed-forward**
defaults to **VGGT-Omega**. LoopMap always uses its built-in VGGT-Omega
network. Switch to **Feed-forward** to choose among all three models.
FeedForward remembers your model choices across launches.

LoopMap automatically uses [Triton acceleration](SETUP.md#loopmap-acceleration)
when available. The first run can take longer while kernels compile.

With LoopMap access, you can run it without a separate VGGT-Omega
installation or approval. Only the
active model is installed and run.

### Camera coverage

Choose **Low** (1 FPS), **Medium** (3 FPS, default), **Dense** (6 FPS) or
**Custom** (0.1 to 60 FPS) for video. Dense can help during fast turns.
The source frame rate and maximum frame count still limit usable views.
See [coverage and frame limits](SETUP.md#camera-coverage) for examples.

Neural inference can shorten the route from footage to training by predicting
poses and dense depth directly. Indoor walls may have few feature matches.
Prediction can add coverage there, but ambiguous surfaces can still produce
drift, duplicated walls or floaters. Evaluation should include camera motion,
overlap, depth agreement and held-out views. A denser cloud alone tells you
little about accuracy. Scale is relative.

### Skip blurry frames

Turn on **Skip blurry frames** to filter candidate images before reconstruction.
**Min. sharpness score** starts at 50. At that setting, a score of 49 is
skipped and 50 passes the blur check. This is the variance of the grayscale
Laplacian, a measure of edge detail. It can exceed 100 and is not a percentage.

Raise the minimum if blurry images remain. Lower it or disable filtering if
you lose useful views, especially on plain walls. Resolution, texture and
noise affect the score. Compare a short clip from the same camera before
applying a threshold to a long walkthrough.

### Model quality

Start with **Balanced**. **Fast** reduces computation and the frame budget.
**High Quality** increases the budget or model effort where available.
[Compare the backend settings](SETUP.md#model-quality) before increasing
quality on a GPU with limited memory.

Select **Custom (edit advanced settings)** to open **Advanced model settings**
automatically. This keeps your current values. For example, change LoopMap's
maximum passes or VGGT-Omega's inference resolution. Editing those settings
also selects Custom. Choosing a named preset restores its defaults and resets
**Maximum processed frames** to **Automatic**. To set your own ceiling,
choose the preset first, then select **Custom** under **Maximum processed frames**.

## System requirements

For the plugin, use **LichtFeld Studio 0.4.2 or newer** with plugin API 1.x.
The [current Windows build](https://portal.lichtfeld.io/) lists an NVIDIA
RTX 20 series or newer (compute capability 7.5+) and driver 570 or newer.
The model you choose can raise that minimum.

| Reconstruction model | What you need inside LichtFeld |
| --- | --- |
| LoopMap | A working LichtFeld installation. LoopMap can use CUDA or CPU and has no fixed VRAM minimum. |
| LingBot-Map 1.0 and VGGT-Omega | NVIDIA GPU with native BF16 (compute capability 8.0+) and at least 8 GiB VRAM. |
| LingBot-Map 2.0 | Same BF16 and 8 GiB requirements, plus CUDA Toolkit 12.8 and C++ build tools for FlashInfer. |

**For a first project**, aim for 16 GiB VRAM and roughly 20 GiB free disk
space for one backend, plus room for your footage and outputs. Initial setup
needs internet access. Larger scenes can exceed these estimates.

Without an NVIDIA GPU, the [standalone LoopMap worker](docs/DEVELOPMENT.md#standalone-loopmap-worker)
can reconstruct on CPU or compatible AMD, Intel or Apple hardware. This
does not run the editor or train splats. See the [hardware guide](SETUP.md#hardware-and-storage)
for platform limits, experimental devices and setup details.

## Quick install

1. In LichtFeld Studio 0.4.2 or newer, open **Plugin Marketplace** from the
   puzzle-piece icon. Paste the repository
   URL under **GitHub URL or shorthand** and click **Install**.

   ```text
   https://github.com/Draftmode25/FeedForward-for-LichtFeld-Studio
   ```

2. Load **Feed Forward**, select a backend in **Reconstruct**, then choose
   a video or image folder and output parent. Start with **Balanced**.
3. Acknowledge LingBot 2 restrictions in **Setup** before first use.
   For either LingBot model, **Extract, Reconstruct & Load** installs missing
   packages and fetches the public checkpoint automatically. For LoopMap or
   VGGT-Omega, complete **Setup** below first.
4. Inspect the imported COLMAP scene before starting training.

### Gated models

Select the model in **Setup**, read the restrictions and install any missing
dependencies. Click **Sign in to Hugging Face** to display a large one-time
code at the top of **Setup**. Choose **Copy code** if you want to paste it,
then **Open Hugging Face**. Enter the code there and return to LichtFeld.
Setup detects an existing Hub session when a gated download is needed.

Use **Request Access** to review the official terms for
[LoopMap](https://huggingface.co/facebook/loopmap) or
[VGGT-Omega](https://huggingface.co/facebook/VGGT-Omega) and submit your
request on Hugging Face. Each model requires separate approval. The local
reminder only records your understanding. After approval choose **Check
Access**, **Download Model**, then **Choose input for LoopMap** or
**Go to Reconstruct** for VGGT-Omega. No terminal or
manual file transfer is required. See [account, token and offline options](SETUP.md#model-access).

## Documentation

- [Installation and User Guide](SETUP.md) walks through the LichtFeld Plugin
  Marketplace with screenshots and explains how to reconstruct and reopen a dataset.
- [Development Guide](docs/DEVELOPMENT.md) explains the reconstruction pipeline,
  repository layout, and how to test a local checkout.
- [Changelog](CHANGELOG.md) lists the changes in each release.

## Project status and maintenance

I built this independent community plugin and am sharing it for others to try.
I work on it in my spare time and have no regular maintenance or update
schedule. I may revisit it if there is enough interest and I have time.
Compatibility updates and support are best effort.

## Development disclosure

I developed this plugin with substantial assistance from OpenAI Codex. The
plugin is provided as is, without warranty, to the extent permitted by
applicable law. Use it at your own risk and keep backups of important work.
See the [license](LICENSE) for the warranty and liability terms.

## License

Copyright © 2026 Joshua Trapani (Draftmode25). Original FeedForward code is
[GPL-3.0-or-later](LICENSE). You may use it commercially and redistribute
or modify it under the GPL. Earlier versions retain their respective terms.
See [COPYRIGHT](COPYRIGHT). This independent project is not officially
affiliated with LichtFeld Studio, Meta, Robbyant or other upstream developers.

The plugin ZIP excludes the host, model implementations, weights and runtime
libraries. The host is installed independently. Setup obtains the selected backend and its dependencies separately. Their terms do not
change your GPL rights. The GPL grants no additional model or footage rights.

* LingBot-Map 1.0 uses Apache-2.0 for the pinned project and balanced weights,
  subject to component terms. Check your inputs and other rights separately.
* LingBot-Map 2.0 uses CC BY-NC 4.0 for Robbyant's original material.
  The encoder includes FAIR and DINOv3 components. Use it for noncommercial
  research and treat downstream results conservatively. CC does not
  automatically license a reconstruction.
* Meta VGGT-Omega and LoopMap restrict use of the materials **and their
  outputs and results** to noncommercial research. Follow the FAIR Acceptable
  Use Policy and acknowledge the research materials in relevant publications.

Review [third-party terms](THIRD_PARTY_NOTICES.md) and **Setup > Licenses
and notices** before choosing a model. A local acknowledgement cannot
authorize use or replace individual upstream approval. Obtain separate
permissions for uses outside the applicable grants.

## Privacy and accuracy

Read [PRIVACY.md](PRIVACY.md) before signing in or sharing datasets.
New datasets include model-specific information in `MODEL_USAGE_NOTICE.txt`
and `feedforward.json`. Carry it forward when exporting. FeedForward claims
no ownership of your inputs or outputs.

Experimental reconstruction can produce incorrect poses, relative rather
than metric scale, distorted geometry and artifacts. Software can fail and
data can be lost. Back up projects. Do not rely on the results for safety
or precision without independent validation. Model prohibitions apply even
after validation. See GPL sections 15 to 17 and applicable law.
