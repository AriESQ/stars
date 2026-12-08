# Neural Deformable Optimizer

Jingyu Zhou\*, Chenyang Zhou\*, Junjie Cao†, Miles Macklin, Anka He Chen†

\* Equal contribution † Corresponding authors

[Project Page](https://zhoujingyu.com/nedo/) | [Paper](https://zhoujingyu.com/nedo.pdf) | [Video (YouTube)](https://www.youtube.com/watch?v=L8yE6wU7ZVw) | [Video (BiliBili)](https://www.bilibili.com/video/BV1CiCwzBE62)

![teaser of neural deformable optimizer](./assets/teaser.jpg)

This repository provides a simplified implementation of Neural Deformable Optimizer. It covers most features, excluding training, configurable history, etc. The full implementation will be released in a future update.

- **2026-12-06** We released the **simplified** implementation.
- **2026-12-04** We released the [paper](https://zhoujingyu.com/nedo.pdf) and [video](https://www.youtube.com/watch?v=L8yE6wU7ZVw).

## Installation

Requirements: Linux with an NVIDIA GPU (CUDA 12).

```bash
conda env create -f environment.yml
conda activate nedo
```

Optional dependencies for rendering videos:

```bash
python -m pip install pyvista imageio-ffmpeg
```

### Pretrained Checkpoint

The pretrained checkpoint (`checkpoints/2026-12-05.pt`) was trained fully self-supervised for 500,000 steps on 15 single-layer garments and 56 human motion sequences, taking 98 minutes on a single NVIDIA RTX 4090. Additional checkpoints will be released in the future.

### Download Example Data

Download [nedo-examples.zip](https://www.dropbox.com/scl/fo/j3puihucujjhusfx2c032/AGu0QpQhrjpCZPbdRH5TAwk?rlkey=v2drpf47bvf4g9t86a9f67jxh&st=k2y2y1oq&dl=0) and unpack it next to `nedo/`:

```text
path/to/workspace/
├── nedo/
└── nedo-examples/
```

## Inference

```bash
# Climbing stairs with two garments
python infer.py --config examples/configs/two-layers.yaml --weights checkpoints/2026-12-05.pt --output outputs/two-layers
python render.py outputs/two-layers

# Playing basketball with three garments
python infer.py --config examples/configs/basketball.yaml --weights checkpoints/2026-12-05.pt --output outputs/basketball
python render.py outputs/basketball

# Breakdancing with three garments
python infer.py --config examples/configs/breakdancing.yaml --weights checkpoints/2026-12-05.pt --output outputs/breakdancing
python render.py outputs/breakdancing

# Jumping with a sleeveless dress
python infer.py --config examples/configs/jump.yaml --weights checkpoints/2026-12-05.pt --output outputs/jump
python render.py outputs/jump

# Ballet with two garments
python infer.py --config examples/configs/ballet.yaml --weights checkpoints/2026-12-05.pt --output outputs/ballet
python render.py outputs/ballet

# Five cloth sheets on a rotating sphere
python infer.py --config examples/configs/sphere.yaml --weights checkpoints/2026-12-05.pt --output outputs/sphere
python render.py outputs/sphere

# Twisting a cloth mesh
python infer.py --config examples/configs/twist.yaml --weights checkpoints/2026-12-05.pt --output outputs/twist
python render.py outputs/twist

# Folding a T-shirt with a Franka robot
python infer.py --config examples/configs/franka.yaml --weights checkpoints/2026-12-05.pt --output outputs/franka
python render.py outputs/franka

# Rumba with a dress stitched from multiple panels (unseen stitching energy)
python infer.py --config examples/configs/rumba.yaml --weights checkpoints/2026-12-05.pt --output outputs/rumba
python render.py outputs/rumba

# High kick with a multi-layer dress stitched from multiple panels (unseen stitching energy)
python infer.py --config examples/configs/kick.yaml --weights checkpoints/2026-12-05.pt --output outputs/kick
python render.py outputs/kick

# Dropping a squishy ball onto the ground (unseen volumetric elasticity)
python infer.py --config examples/configs/squishy-ball.yaml --weights checkpoints/2026-12-05.pt --output outputs/squishy-ball
python render.py outputs/squishy-ball

# Recovering a volumetric teapot from random vertex positions (unseen volumetric elasticity)
python infer.py --config examples/configs/teapot-random.yaml --weights checkpoints/2026-12-05.pt --output outputs/teapot-random
python render.py outputs/teapot-random

# Recovering a volumetric teapot from a flattened plane (unseen volumetric elasticity)
python infer.py --config examples/configs/teapot-flat.yaml --weights checkpoints/2026-12-05.pt --output outputs/teapot-flat
python render.py outputs/teapot-flat

# Hanging volumetric beam with a 100:1 mass ratio (unseen volumetric elasticity)
python infer.py --config examples/configs/beam-mass-ratio.yaml --weights checkpoints/2026-12-05.pt --output outputs/beam-mass-ratio
python render.py outputs/beam-mass-ratio

# Cantilever volumetric beam with a 100:1 stiffness ratio (unseen volumetric elasticity)
python infer.py --config examples/configs/beam-stiffness-ratio.yaml --weights checkpoints/2026-12-05.pt --output outputs/beam-stiffness-ratio
python render.py outputs/beam-stiffness-ratio
```

## Repository Structure

```text
nedo/
├── checkpoints/        # Pretrained weights
├── examples/           # Scene configs and builders
├── nedo/               # Core library
│   ├── collision/      # Broad-phase, body BVH, and DAT
│   ├── energy/         # Elasticity, contact, and stitches
│   ├── nn/             # Neural network
│   └── solver/         # Solver and CUDA Graph
├── config.yaml         # Default configuration
├── infer.py            # Inference entrypoint
└── render.py           # Rollout renderer
```

## Citation

```bibtex
@misc{zhou2026nedo,
  author = {Zhou, Jingyu and Zhou, Chenyang and Cao, Junjie and Macklin, Miles and Chen, Anka He},
  title = {{Neural Deformable Optimizer}},
  year = {2026},
  url = {https://zhoujingyu.com/nedo.pdf},
}
```

## Acknowledgements

The Divide and Truncate (DAT) implementation in `nedo/collision/` is adapted from [Newton](https://github.com/newton-physics/newton).

The inference examples use assets from [Gaia](https://github.com/AnkaChan/Gaia), [D-LAYERS](https://github.com/ftbabi/D-LAYERS_ICCV2023), [Codim-IPC](https://github.com/ipc-sim/Codim-IPC), [Newton](https://github.com/newton-physics/newton), and [ContourCraft](https://github.com/dolorousrtur/ContourCraft). The pretrained checkpoint was trained on data from [HOOD](https://github.com/dolorousrtur/hood), [ContourCraft](https://github.com/dolorousrtur/ContourCraft), and [VTO-Dataset](https://github.com/isantesteban/vto-dataset).

## License

This repository is licensed under the [Apache License 2.0](LICENSE).
