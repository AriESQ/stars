![TRELLIS.3 research examples: asset generation, scene generation, part decomposition, editing, and reconstruction](assets/teaser.webp)

# A Unified 3D Generation Model for the Agent Era

[[Project Page]](https://microsoft.github.io/TRELLIS.3/) [[Paper]](https://arxiv.org/abs/2612.49085)

**TRELLIS.3** is a unified 3D generative model that lets creators and agents compose geometric operations at inference time. The same model can generate a whole shape, refine a surface, or update a selected region while preserving the surrounding geometry.

The teaser shows workflows from the technical report. This repository currently provides **shape generation inference code**.

## ✨ Features

### 1. Flexible Image References

Mix and match up to **8 reference images** of the same object: photos, clay renders, close-ups of specific details, or views from different angles. Add a text prompt for extra guidance.

### 2. One Model, No 3D VAE

A single model generates 3D geometry directly, from the overall shape to fine details at up to **2048³** resolution. No separate 3D VAE is needed.

## 🗺️ Roadmap

- [x] Release inference code
- [ ] Release training code

## 🛠️ Installation

### Prerequisites

- Linux, Python 3.12, and a BF16-capable NVIDIA GPU
- CUDA-enabled PyTorch and torchvision, with a matching CUDA toolkit
- A C++ compiler for the bundled [CuMesh extension](extensions/CuMesh) and Mesa EGL for CPU rendering

### Installation Steps

On Ubuntu:

```bash
git clone -b main --single-branch https://github.com/microsoft/TRELLIS.3.git
cd TRELLIS.3
sudo apt-get install build-essential libegl-mesa0 libgl1-mesa-dri
python -m venv .venv
source .venv/bin/activate
python -m pip install -U pip setuptools wheel
# Install the appropriate CUDA builds of torch and torchvision first.
python -m pip install -r requirements.txt
python -m pip install --no-build-isolation ./extensions/CuMesh
```

## 📦 Pretrained Weights

The release of pretrained model weights is subject to approval.

[configs/shape.json](configs/shape.json) describes the network architecture only. It is not a checkpoint. The examples below require a separate checkpoint directory containing the weights and the full inference configuration.

### Auxiliary Models

Qwen3-VL, DINOv3 and RMBG-2.0 are separate
dependencies and are downloaded on first use unless provided locally. Request
access to DINOv3 and RMBG-2.0, then run `hf auth login` in the
same environment. The Bria open weights are for non-commercial use under
their license. The models run locally; no image API is used.

- https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- https://huggingface.co/briaai/RMBG-2.0

For offline matting, set `RMBG_MODEL_PATH` to a trusted local RMBG-2.0
snapshot containing the weights, configuration and model Python files.

## 🚀 Usage

With a compatible checkpoint, set its directory once for both examples:

```bash
export TRELLIS3_CHECKPOINT=/path/to/your/checkpoint
```

### Minimal Example

```python
import os

from trellis3.pipelines import Trellis3ShapeToolkit

pipeline = Trellis3ShapeToolkit.from_checkpoint(os.environ["TRELLIS3_CHECKPOINT"], device="cuda:0")
result = pipeline.generate(
    ["front.png", "side.jpg"], prompt="a ceramic teapot",
    resolution=1024, seed=42, output_dir="outputs/example",
)
mesh = pipeline.extract_mesh(result, output_dir="outputs/example")
del result
pipeline.render_mesh_videos(mesh, output_dir="outputs/example")
```

For text-only generation, omit the image list. For image-only generation, omit `prompt`.

### Web Demo

```bash
python app.py --checkpoint "$TRELLIS3_CHECKPOINT"
```

Open http://127.0.0.1:7860, enter a prompt or upload images, and click **Generate**. Choose 512³, 1024³ (default), or 2048³. **Advanced** exposes the seed, steps per stage, CFG and internal guidance strengths and time intervals, CFG rescale, and timestep shift.

Each request writes `mesh.ply`, MP4s, stills, and `sample_metadata.json` under `outputs/<request-id>/`.

## 🏋️ Training

**TODO:** Release training code.

## ⚖️ License

The code is released under the [MIT License](LICENSE). Third-party components and auxiliary models are subject to their respective licenses.

## 📚 Citation

```bibtex
@article{xiang2026trellis3,
    title={A Unified {3D} Generation Model for the Agent Era},
    author={Xiang, Jianfeng and Xu, Sicheng and Wang, Ruicheng and Lv, Zelong and Dong, Yue and Yang, Jiaolong},
    journal={arXiv preprint arXiv:2612.49085},
    year={2026}
}
```
