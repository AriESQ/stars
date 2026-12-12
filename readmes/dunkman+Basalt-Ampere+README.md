# Basalt-Ampere (`sm_86`)

**Basalt-Ampere** is the community NVIDIA Ampere (`sm_86` — RTX 3090, RTX 3080, RTX A6000, etc.) fork of [KurrynDev13/Basalt-Ada](https://github.com/KurrynDev13/Basalt-Ada) (`v0.7.2-ada.6`), built on upstream [Basalt](https://github.com/jesdga95/basalt). It is a local 3-tier inference engine (VRAM, system RAM, and NVMe SSD) for large language models: **Qwen3.8-Flash-Next**, **DeepSeek-V4.1-Flash**, **Qwen3.8-27B**, **Qwen4-35B-A3B**, **Qwen3.6-35B-A3B**, **Hy4-flash**, **Inkling 2 Mini**, **ERNIE-5.5-Flash**, **Gemma 4**, and **GLM-5.3-Flash** — all 10 model families build cleanly under `-DCMAKE_CUDA_ARCHITECTURES=86 -DBASALT_MODELS=all`. The built-in server speaks the OpenAI and Anthropic APIs.

Thanks to **Sudoeste** for suggesting publishing standalone `sm_86` as its own fork!

<p align="center"><img src="docs/img/frontend.gif" alt="The Basalt web UI while a reply streams" width="720"></p>

Ampere (`sm_86`) issues and benchmarks: [dunkman/Basalt-Ampere Issues](https://github.com/dunkman/Basalt-Ampere/issues). Ada (`sm_89`) fork: [KurrynDev13/Basalt-Ada](https://github.com/KurrynDev13/Basalt-Ada). Upstream project: [basalt.jgulfo.com](https://basalt.jgulfo.com) and [Discord](https://discord.gg/HMakYWw9G6).

## RTX 3090 (24 GB, `sm_86`) Benchmarks: `llama.cpp` vs. Basalt-Ampere

Measured standalone on a single NVIDIA RTX 3090 (24 GB) running **Qwen4-35B-A3B** (65K context, `--vision dynamic` enabled on Basalt-Ampere; `llama.cpp` ran without mmproj loaded):

| Model Quant | Engine | Decode Avg | Think Decode | Prefill (1K / 23K) | 4-Stream Conc. | Vision | VRAM / RAM |
|---|---|---:|---:|---:|---:|---:|---|
| **UD-IQ3_XXS** | `llama.cpp` (MTP n2) | 151.5 t/s | 171.3 t/s | 4,609 / 4,666 t/s | — | 40/50 | 20.4 GB VRAM |
| **UD-IQ3_XXS** | **Basalt-Ampere (DFlash 2)** | **220.0 t/s (+45%)** | **369.1 t/s (2.15×)** | **5,726 / 6,112 t/s (+31%)** | **291.9 t/s** | **42/50** | **21.9 GB VRAM (100% VRAM)** |
| **UD-Q3_K_XL** | `llama.cpp` (MTP n2) | 153.8 t/s | 189.0 t/s | 4,709 / 3,838 t/s | — | 39/50 | 22.4 GB VRAM |
| **UD-Q3_K_XL** | **Basalt-Ampere (DFlash 2)** | **162.3 t/s (+6%)** | **253.8 t/s (+34%)** | **5,547 / 6,042 t/s (+57%)** | **235.5 t/s** | **42/50** | **23.6 GB VRAM + 0.9 GB RAM** |

- **Peak coding throughput:** `UD-IQ3_XXS` reaches **301 t/s** on coding prompts with DFlash 2 while staying 100% resident in 24 GB VRAM alongside 65K context and dynamic vision.
- **Ampere (`sm_86`) notes & limitations:**
  - Standard GGUF-converted packs (`UD-IQ3_XXS`, `UD-Q3_K_XL`, `UD-Q4_K_M`, `Q8_0`, etc.) and NVFP4 (`fp4_dense` / `moe_fp4` via FP16 MMA) are supported on `sm_86`.
  - Packs relying on hardware FP8 tensor cores (`hc_fp8`, `fp8_a8_gemm`, `prefill fp8`, or `mxfp8`) require Ada/Blackwell (`sm_89+`).
  - For mixed Ada/Blackwell main GPU + Ampere peer tiers, build with `-DCMAKE_CUDA_ARCHITECTURES=89 -DPEER_AMPERE=ON` (also upstream in `KurrynDev13/Basalt-Ada`).
  - The **`ampere-sm86`** branch is the default branch of this repo; **`main`** stays synced to upstream `KurrynDev13/Basalt-Ada`.

## What Basalt-Ada & Basalt-Ampere Add Over Upstream

- **Standalone `sm_86` (Ampere) & native `sm_89` (Ada) CUDA kernels:** `hc_fused` `cp.async` fast paths, NVFP4 FP16-MMA / MMQ prefill, wide `Q8_0`/`Q6_K`/`Q5_K`/`Q4_K` decode, and `Q6_K` AVX2 CPU offload.
- **Hybrid `k8v4` paged KV streaming:** `--kv k8v4 --kv-resident` to fit long context on 8 GB to 24 GB cards.
- **Opt-in Looped-Qwen4-35B-A3B sidecar (`--loop`):** Load external loop adapters cleanly alongside standard Qwen4 packs.
- **Memory trim (`POST /v1/trim` & `TRIM`):** Working-set and conversation trim command plus trim-before-stop grace window at RAM critical on Windows.
- **Legacy pack backfill (`--legacy-pack`):** `tools/convert/convert.py --legacy-pack` and `dflash2/data` compatibility for older packs.

## Requirements

- Linux x86-64 (AVX2 or AVX-512) or Windows 10/11 x64, with an NVIDIA Ampere GPU (`sm_86`, RTX 30-series / RTX A-series) or Ada Lovelace GPU (`sm_89`, RTX 40-series).
- CUDA 13.
- CMake 3.24+ and Ninja, GCC 13+ (Linux) or Visual Studio 2022+ (Windows), Python 3.12+, and enough system RAM for experts that do not fit in VRAM.

## Quick start (Ampere `sm_86`)

```sh
git clone https://github.com/dunkman/Basalt-Ampere && cd Basalt-Ampere
cmake -S . -B build -G Ninja -DCMAKE_BUILD_TYPE=Release -DCMAKE_CUDA_ARCHITECTURES=86 -DBASALT_MODELS=all
cmake --build build                     # bin/basalt, bin/basalt-bench, bin/basalt-probe, bin/basalt-vision
                                        # Windows: from an x64 VS 2022+ Developer prompt ([platforms](docs/platforms.md#building-on-windows))
                                        # -DBASALT_MODELS is required: all, or specific models such as -DBASALT_MODELS=qwen4exp
pip install -r requirements.txt
```

Put the settings in `basalt_config.json`:

```json
{
  "version": 2,
  "models": [{ "model": "models/Qwen4-35B-A3B-UD-Q5_K_XL.basalt", "kv": "k8v4", "kv-resident": true, "drafter": "dflash2", "spec": 8 }],
  "engine": { "resident-experts": true },
  "server": { "port": 8080 }
}
```

```sh
bin/basalt serve --config basalt_config.json
```

The server listens on `127.0.0.1`. Every setting: [configuration](docs/configuration/index.md). More examples: [example configurations](docs/configuration/examples.md).

## Models

| Model | Context | Drafter | Images | Pack | Precision |
|---|---|---|---|---|---|
| [Qwen3.8-Flash-Next](docs/models/qwen38-flash-next.md) | 262K, longer with YaRN | MTP | yes | [Hugging Face](https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt) | [precision](docs/precision/qwen38-flash-next.md) |
| [DeepSeek-V4.1-Flash](docs/models/deepseek41.md) | 1M | DSpark | yes | [Hugging Face](https://huggingface.co/jesdga/DeepSeek-V4.1-Flash-1017-Basalt) ([STQ](docs/models/deepseek41.md#community-stq-packs)) | [precision](docs/precision/deepseek41.md) |
| [Qwen3.8-27B](docs/models/qwen38-27b.md) | 262K | DFlash 2 | yes | [Hugging Face](https://huggingface.co/jesdga/Qwen3.8-27B-Basalt) | [precision](docs/precision/qwen38-27b.md) |
| [Qwen4-35B-A3B](docs/models/qwen4-35b-a3b.md) | 1M | DFlash 2, MTP | yes | [Hugging Face](https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt) | [precision](docs/precision/qwen4-35b-a3b.md) |
| [Qwen3.6-35B-A3B](docs/models/qwen36-35b-a3b.md) | 262K | MTP | yes | [Hugging Face](https://huggingface.co/jesdga/Qwen3.6-35B-A3B-Basalt) | [precision](docs/precision/qwen36-35b-a3b.md) |
| [Hy4-flash](docs/models/hy4-flash.md) | 1M | DFly2 | yes | [Hugging Face](https://huggingface.co/jesdga/Hy4-flash-Basalt) ([hybrids](docs/models/hy4-flash.md#community-hybrid-packs)) | [precision](docs/precision/hy4-flash.md) |
| [Inkling 2 Mini](docs/models/inkling2.md) | 1M | DSpark | yes | [Hugging Face](https://huggingface.co/jesdga/Inkling-2-Mini-Basalt) | [precision](docs/precision/inkling2.md) |
| [ERNIE-5.5-Flash](docs/models/ernie55.md) | 1M | DSpark | no | [Hugging Face](https://huggingface.co/florian862-art/ERNIE-5.5-Flash-Preview-Basalt) | [precision](docs/precision/ernie55.md) |
| [Gemma 4](docs/models/gemma4.md) | 262K | assistant drafter | 26B A4B and 31B | [Hugging Face](https://huggingface.co/jesdga/Gemma-4-Basalt) | [precision](docs/precision/gemma4.md) |
| [GLM-5.3-Flash](docs/models/glm-5-3-flash.md) | the pack's own | next-n, off by default | no | [convert from Unsloth's GGUFs](docs/models/glm-5-3-flash.md#pack) | [precision](docs/models/glm-5-3-flash.md#against-the-bf16-reference) |

Every model reads documents (PDF, text), and its drafter is on by default unless the table says otherwise. All models compared, with each one's context limit, flags, and cards: [models](docs/models/index.md).

## Video

Qwen4-35B-A3B, Qwen3.8-Flash-Next, and Qwen3.8-27B read video; DeepSeek, Hy4-flash, Inkling 2 Mini, ERNIE-5.5-Flash, Gemma 4, and GLM-5.3-Flash do not. A video is named like an image in a chat message, and needs `--vision` and FFmpeg on the machine. See [video](docs/running.md#video).

## Documentation

- **Run:** [running](docs/running.md), [configuration](docs/configuration/index.md), [models and the router](docs/configuration/models.md), [sampling](docs/configuration/sampling.md), [image sources](docs/configuration/image-sources.md), [documents](docs/configuration/documents.md), [diagnostics](docs/configuration/diagnostics.md), [basalt-probe](docs/probe.md), [platforms](docs/platforms.md).
- **Models:** [models](docs/models/index.md), [Flash-Next](docs/models/qwen38-flash-next.md), [DeepSeek](docs/models/deepseek41.md), [Qwen3.8-27B](docs/models/qwen38-27b.md), [Qwen4-35B-A3B](docs/models/qwen4-35b-a3b.md), [Qwen3.6-35B-A3B](docs/models/qwen36-35b-a3b.md), [Hy4-flash](docs/models/hy4-flash.md), [Inkling 2 Mini](docs/models/inkling2.md), [ERNIE-5.5-Flash](docs/models/ernie55.md), [Gemma 4](docs/models/gemma4.md), [the `.basalt` file](docs/model-file.md), [file format changes](docs/basalt-file-changelog.md).
- **Quality:** [precision](docs/precision/index.md), [method](docs/precision/quality-suite.md).
- **Build and develop:** [building](docs/building.md), [adding a model](docs/architecture/adding-a-model.md), [changelog](docs/changelog/index.md), [contributing](CONTRIBUTING.md).

## Credits

- **Upstream:** [Basalt](https://github.com/jesdga95/basalt) by Jesús Gulfo (`jesdga95`) and [contributors](https://github.com/jesdga95/basalt/graphs/contributors).
- **Basalt-Ada contributors:** [KurrynDev13](https://github.com/KurrynDev13), [BenjaminBilbro](https://github.com/BenjaminBilbro), [briancappello](https://github.com/briancappello), [dunkman](https://github.com/dunkman), [akodoreign](https://github.com/akodoreign), [damien1141](https://github.com/damien1141), [chenwenqing550-source](https://github.com/chenwenqing550-source), and [yusrmuttaqien](https://github.com/yusrmuttaqien).
- **Code:** [Strata](https://github.com/Niko1221/Strata) (MIT); [Infernix](https://github.com/Wallawalla47/Infernix) (Ian Ranson and contributors, Apache-2.0); [ggml and llama.cpp](https://github.com/ggml-org/llama.cpp) (MIT); and [NInfer](https://github.com/Neroued/ninfer) (Neroued and contributors, Apache-2.0). Licences: [THIRD_PARTY_LICENSES](THIRD_PARTY_LICENSES).
- **Models:** [Qwen](https://huggingface.co/Qwen), [DeepSeek](https://huggingface.co/deepseek-ai), [Tencent](https://huggingface.co/tencent) (Hy4-flash), Thinking Machines Lab (Inkling 2 Mini), [Baidu](https://huggingface.co/baidu) (ERNIE-5.5-Flash), and [Google](https://huggingface.co/google) (Gemma 4), under the licences on their cards; [Unsloth](https://huggingface.co/unsloth)'s GGUFs; [NVIDIA](https://huggingface.co/nvidia)'s NVFP4 checkpoints; [QUASAR-QAT](https://huggingface.co/QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4)'s NVFP4 27B (Apache-2.0); [z-lab](https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2)'s DFlash 2 drafter.

Support upstream Basalt (`jesdga95`): [GitHub Sponsors](https://github.com/sponsors/jesdga95) · [Ko-fi](https://ko-fi.com/jesdga) · [PayPal](https://paypal.me/jesdga).

## License

MIT, see [LICENSE](LICENSE).
