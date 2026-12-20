<p align="center">
  <img src="assets/banner.png" alt="Jacobi" width="100%">
</p>

<p align="center">
  <a href="https://cactus-compute.github.io/jacobi/">
    <img src="https://img.shields.io/badge/Documentation-2563eb?style=for-the-badge&logo=readthedocs&logoColor=white" alt="Documentation">
  </a>
  <a href="https://henryndubuaku.github.io/intelligent-systems-compendium/">
    <img src="https://img.shields.io/badge/Learn_ML_With_Jacobi-111111?style=for-the-badge&logo=bookstack&logoColor=white" alt="Learn ML With Jacobi">
  </a>
  <a href="https://henryndubuaku.fyi/">
    <img src="https://img.shields.io/badge/About_Author-4b5563?style=for-the-badge&logo=aboutdotme&logoColor=white" alt="About Author">
  </a>
</p>

# Jacobi

A machine learning framework for Rust compiled via [XLA/PJRT](https://openxla.org/xla) to CPUs, GPUs (CUDA, ROCm), and TPUs, with native AMX/SME2 and Metal acceleration on Apple Silicon.
Jacobi feels like PyTorch, compiles like JAX, and integrates with the ML ecosystem (Hugging Face, ONNX, Safetensors, NumPy, Candle).

This repository has transitioned from the Cactus inference engine to full machine learning training in Rust, open-sourcing **Jacobi** from our internal training pipeline.
Built directly on Rust and XLA/PJRT for production-scale training and inference, the prior git history is preserved for existing Cactus Engine users.

## Benchmarks

- `1-1024-1024-1` tanh network for 200 full-batch steps on 2,048 points of `sin(x)` in `f32`.
- Median of 5 runs after 1 warm-up with identical initial weights and matching convergence (`0.3586 -> 0.0133`). 

| Framework | Nvidia B300 | Nvidia B300 CPU | Nvidia B200 | Nvidia B200 CPU | Apple M5 Max GPU | Apple M5 Max CPU |
| --- | --- | --- | --- | --- | --- | --- |
| **Jacobi 0.1.0 (jit + for_loop)** | **0.0139s** | **2.98s** | **0.0171s** | **2.66s** | **0.14s** | **1.13s** |
| **JAX 0.12.1 (jax.jit + fori_loop)** | 0.0147s | 3.31s | 0.0175s | 2.67s | - | 1.22s |
| **PyTorch (eager)** | 0.0856s | 24.29s | 0.1042s | 2.73s | 0.31s | 2.23s |
| **PyTorch (`torch.compile`)** | - | - | - | - | 0.31s | 2.30s |
| **MLX 0.32.5** | - | - | - | - | 0.15s | 3.86s |

## Production Training

See [docs/examples/benchmark.md](docs/examples/benchmark.md) for the full benchmark setup, methodology, and reproducible commands.

| Model | Hardware | Parallelism | Mode | Precision | Batch | Peak RAM | Throughput | Cost / 1T |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Gemma-4-E4B (7.4B)** | 1x B200 180GB | Single GPU | Forward/Prefill (4k) | FP8 | 16 | 22 GB | 154,127 tok/s | $9k |
| | | | Train (Fwd+Bwd+Update) | FP8 | 8 | 155 GB | 35,021 tok/s | $40k |
| | | | Rollout/Decode (4k -> 1k) | FP8 | 512 | 20 GB | 30,999 tok/s | $45k |
| **Inkling-2-Mini (26B)** | 8x H200 141GB | Expert Parallel | Forward/Prefill (4k) | FP8 | 192 | 210 GB | 356,044 tok/s | $22k |
| | | | Train (Fwd+Bwd+Update) | FP8 | 192 | 1,015 GB | 105,420 tok/s | $74k |
| | | | Rollout/Decode (4k -> 1k) | FP8 | 2,048 | 150 GB | 63,084 tok/s | $123k |
| **DeepSeek-V4-Flash (283B)** | 16x H200 141GB | Data + Expert Parallel | Forward/Prefill (4k) | FP8 | 64 | 744 GB | 217,234 tok/s | $72k |
| | | | Train (Rank-32 EfficientAdamW) | FP8 | 80 | 2,115 GB | 52,966 tok/s | $294k |
| | | | Rollout/Decode (4k -> 1k) | FP8 | 2,048 | 797 GB | 42,924 tok/s | $362k |

## EfficientAdamW vs Full AdamW

Jacobi ships (`EfficientAdamW`) for memory- and communication-bound training (such as 100B+ MoE models over multi-node RDMA), cuts optimizer state by ~99% and compresses DP AllReduce traffic. 
It works well when HBM capacity or inter-node gradient sync is the bottleneck, but on smaller models or compute-bound dense runs where full `AdamW` already fits in memory, 
projection overhead slows steps down and low-rank updates can lag full-rank `AdamW` over long horizons.

| Model & Hardware | Optimizer | State / GPU | Peak HBM / GPU | Throughput | 15-Step CE Loss (PleIAs/SYNTH) |
| --- | --- | --- | --- | --- | --- |
| DeepSeek-V4-Flash 16L (106B, 16x H200 DP=2 x EP=8, batch 64) | Full AdamW | 62.56 GB | 120.00 GB | 57,865 tok/s | 12.59 -> 8.15 |
| DeepSeek-V4-Flash 16L (106B, 16x H200 DP=2 x EP=8, batch 64) | Rank-32 EfficientAdamW (gap=50, scale=2.5) | **0.60 GB** (99.0% saved) | **58.88 GB** | **140,018 tok/s** (2.42x) | **12.59 -> 7.76** |
| DeepSeek-V4-Flash 43L (283B, 16x H200) | Full AdamW (EP=16, batch 16 min) | >141 GB | OOM | OOM | - |
| DeepSeek-V4-Flash 43L (283B, 16x H200 DP=2 x EP=8, batch 80) | Rank-32 EfficientAdamW (gap=50, scale=2.5) | **1.59 GB** (99.0% saved) | **132.19 GB** | **52,966 tok/s** | **12.57 -> 10.62** |

## Quick Start

```sh
cargo add jacobi
```

```rust
use jacobi::prelude::*;

#[module]
struct Mlp {
    l1: Linear,
    l2: Linear,
}

impl Mlp {
    fn forward(&self, x: &Tensor) -> Tensor {
        self.l2.forward(&self.l1.forward(x).tanh())
    }
}

let step = jit(move |(mut m, mut o): (Mlp, AdamW<Mlp>)| {
    let (loss, grads) = value_and_grad(
        |p| nn::mse_loss(&p.forward(&x), &y),
        &m,
    );
    o.step(&mut m, &grads);
    (m, o, loss)
});
```

## Citation

If you use Jacobi in your research or production workloads, use freely, but please cite as follows and give proper credit.

```bibtex
@software{ndubuaku2026jacobi,
  author  = {Ndubuaku, Henry},
  title   = {Jacobi: A Machine Learning Framework for Rust Compiled via XLA and PJRT},
  year    = {2026},
  url     = {https://github.com/cactus-compute/jacobi}
}
```

Read the [documentation](https://cactus-compute.github.io/jacobi/), browse the [examples](https://cactus-compute.github.io/jacobi/examples/), or point AI assistants and coding agents at [llms.txt](https://cactus-compute.github.io/jacobi/llms.txt) and [llms-full.txt](https://cactus-compute.github.io/jacobi/llms-full.txt).
