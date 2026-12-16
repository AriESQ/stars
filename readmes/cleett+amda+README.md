# AMDA

**Run unmodified NVIDIA CUDA binaries on AMD GPUs — with zero ROCm, zero `nvcc`, and zero external Rust crates.**

## What It Is

AMDA is a clean-room, `std`-only Rust GPU runtime and compiler that drops into unmodified CUDA/cuBLAS/cuBLASLt/NCCL/NVML binaries via `LD_LIBRARY_PATH` and talks directly to the Linux kernel (`/dev/kfd` + 64-byte HSA AQL queues + xGMI/PCIe P2P).

- **No 10–25 GB `/opt/rocm` stack:** The standalone core runtime is **`12.25 MiB`** (`amda-core-linux-x86_64.tar.gz`) or **`7.02 MiB`** as a Debian/Ubuntu `.deb` package, with `42` pre-compiled multi-SKU AMDGPU HSACO modules embedded cleanly inside.
- **No recompilation needed:** Existing CUDA `sm_61`–`sm_90` fatbins (`llama.cpp`, custom `.cu`/PTX binaries) work via `libcuda.so.1`, `libcudart.so.12`/`.13`, `libcublas.so.12`/`.13`, `libcublasLt.so.12`/`.13`, `libnccl.so.2`, and `libnvidia-ml.so.1` shims.
- **No NVIDIA EULA / `nvcc` lock-in for source builds:** `amda cc` / [`scripts/amda-nvcc`](scripts/amda-nvcc) compiles `.cu` files directly to AMDGPU ELF64 using upstream Clang.
- **Built-in native speed:** Pure-Rust Tier 0 native ISA JIT (`54–134 µs` cold compile), pre-baked single-doorbell AQL graphs (`~4.8 µs`), CDNA3 assembly `SIA3` GEMMs, INT8-MFMA `MMQ`, whole-layer LLM graph fusion, and direct 8-rank xGMI4 collectives.

---

## Performance Summary

Measured head-to-head on identical silicon against **Stock ROCm 10.2** (`ggml-hip`, `hipBLASLt`, `RCCL`). AMDA runs unmodified CUDA `sm_61` binaries with zero `/opt/rocm` userspace libraries.

| Workload | Hardware | AMDA | Stock ROCm 10.2 | Speedup / Parity | Report |
| --- | --- | ---: | ---: | ---: | --- |
| **8× `AllReduce` `4 KiB` / `256 KiB`** (`f16`) | 8× MI300X OAM | **`18.97` / `26.11 µs`** | `180.1` / `184.6 µs` | **`7.1× – 9.5×` faster** | [`m9`](docs/hardware_reports/gfx942-20261216-m9-hotaisle.md) |
| **8× Fused TP Decode (`4096×512` `f16`)** | 8× MI300X OAM | **`32.64 µs`** (`fused-pipe`) | `196.20 µs` (`hip-graph`) | **`6.0×` faster** | [`m9`](docs/hardware_reports/gfx942-20261216-m9-hotaisle.md) |
| **8× `AllReduce` `128 MiB` (`f32`)** | 8× MI300X OAM | **`275.95 GB/s`** | `269.19 GB/s` | **`1.03×` xGMI parity** | [`m9`](docs/hardware_reports/gfx942-20261216-m9-hotaisle.md) |
| **`Qwen2.5-0.5B Q4_0`** (`tg128` / `pp128`) | MI300X (DevCloud) | **`1,007.3` / `20,214 tok/s`** | `788.3` / `16,111 tok/s` | **`1.28×` / `1.25×` faster** | [`m88`](docs/hardware_reports/gfx942-20261215-m88.md) |
| **`Qwen2.5-7B Q4_0`** (`pp512` / `tg64`) | MI300X (DevCloud) | **`14,970` / `337.3 tok/s`** | `12,586` / `302.3 tok/s` | **`1.19×` / `1.12×` faster** | [`m88`](docs/hardware_reports/gfx942-20261215-m88.md) |
| **`Qwen3.8-27B Q4_0` 1-GPU** (`pp512` / `tg128`) | MI300X (DevCloud) | **`3,092.0` / `99.95 tok/s`** | `3,017.4` / `91.65 tok/s` | **`1.02×` / `1.09×` faster** (`BIT_EXACT`) | [`BENCHMARKS.md`](docs/BENCHMARKS.md) |
| **`Qwen3.8-27B UD-Q4_K_M` 1-GPU** (`pp512` / `tg128`) | MI300X (DevCloud) | **`2,861.5`** / `86.73 tok/s` | `2,852.6` / `93.19 tok/s` | **`1.00×`** / `0.93×` (`BIT_EXACT`) | [`BENCHMARKS.md`](docs/BENCHMARKS.md) |
| **`Qwen3.8-27B Q4_0` 8× DP** (`tg64` sum) | 8× MI300X OAM | **`724.6 tok/s`** (`19,809` pp) | `728.4 tok/s` (`23,309` pp) | **`99.5%`** decode parity | [`m9`](docs/hardware_reports/gfx942-20261216-m9-hotaisle.md) |
| **`Qwen4-35B-A3B Q8_0` 1-GPU** (`pp512` / `tg128`) | MI300X (DevCloud) | `5,163.1` / `98.95 tok/s` | `6,352.2` / `116.12 tok/s` | `0.81×` / `0.85×` (`0` faults) | [`BENCHMARKS.md`](docs/BENCHMARKS.md) |
| **`Qwen4-35B-A3B Q8_0` 8× DP** (`444.2B` params) | 8× MI300X OAM | **`770.9 tok/s`** (`31,339` pp) | — (`129.5` 1-GPU) | `0` failures (`25/25` soak) | [`m9`](docs/hardware_reports/gfx942-20261216-m9-hotaisle.md) |
| **`4096³` BF16 / FP8 GEMM** | MI325X | **`834.1` / `1,488.5 TF/s`** | `828.8` / `1,499.1 TF/s` | **`1.01×` / `0.99×`** | [`m87`](docs/hardware_reports/gfx942-20261215-m87.md) |
| **8× Node FP8 GEMM (`200` iters)** | 8× MI300X OAM | **`10.133 PFLOP/s`** | — | `1.27–1.31 PF/s per GPU` | [`m9`](docs/hardware_reports/gfx942-20261216-m9-hotaisle.md) |
| **GQA FlashAttention-2 (`28Q/4KV`)** | MI325X / MI300X | **`264.9` / `260.7 TF/s`** | — | `0` accuracy failures | [`BENCHMARKS.md`](docs/BENCHMARKS.md) |

---

## Tested & Verified Hardware

No GPU allowlists — AMDA targets datacenter CDNA, consumer RDNA, and unified-memory APUs, though **only CDNA3 (`gfx942`: MI300X / MI325X) is currently verified running on live `/dev/kfd` hardware**:

| GPU Family | Targets | Verification Level | Key Results |
| --- | --- | --- | --- |
| **8× AMD Instinct MI300X OAM** (`gfx942`, `1.536 TiB` HBM3, `56` xGMI links) | `gfx942` | **Live `/dev/kfd` bare metal** ([Hot Aisle](https://hotaisle.xyz)) | `10.13 PF/s` FP8, `18.97 µs` 4 KiB AllReduce, `724.6 tok/s` 8× 27B Q4_0 (`delta=0` `dmesg` faults) |
| **1× AMD Instinct MI300X VF** (`gfx942`, `192 GiB` HBM3) | `gfx942` | **Live `/dev/kfd` cloud VM** (AMD DevCloud) | Beats ROCm `1.28×` on 0.5B decode, `1.19×` on 7B prefill, `248.2 TF/s` `1024³` FP16 |
| **1× AMD Instinct MI325X** (`gfx942`, `256 GiB` HBM3E) | `gfx942` | **Live `/dev/kfd` cloud VM** (AMD DevCloud) | `834.1 TF/s` `4096³` BF16 (`1.01×` ROCm), `1,488.5 TF/s` FP8, `264.9 TF/s` GQA FA2 |
| **CDNA1/2/4 & RDNA2/3/3.5/4** (`MI100`, `MI250X`, `RX 7900 XTX`, `Radeon 780M`, `128 GB Strix Halo`, `RX 9070 XT`) | `gfx908`, `gfx90a`, `gfx950`, `gfx1030`, `gfx1100`–`1103`, `gfx1150`–`1151`, `gfx1200`–`1201` | **Not verified running on live hardware** (offline only: embedded AOT + `MockBackend` + `isa_verify`) | Offline compilation and `0`-spill `v_wmma` / `v_mfma` ISA checks only — live `/dev/kfd` execution is untested / WIP (see [Hardware Guide](docs/HARDWARE_TESTING.md)) |

> **Have one of the untested GPUs or APUs above?** Contributors with CDNA1/2/4, RDNA2/3/3.5/4, or unified-memory APU hardware are very welcome to test and contribute — run `./scripts/hardware_report.sh` and share your results or fixes via a GitHub issue or pull request (see [Hardware Guide](docs/HARDWARE_TESTING.md) and [CONTRIBUTING.md](CONTRIBUTING.md)).

---

## Verified Running End-to-End

- **Unmodified `llama.cpp` (`sm_61` CUDA builds):** `Qwen2.5-0.5B/7B`, `Qwen3.8-27B` (`Q4_0`, `UD-Q4_K_M`, `Q8_0`), `Qwen4-35B-A3B` (`Q8_0`), and 8-GPU layer-split `DeepSeek-V4.1-Flash-1214` verified with `BIT_EXACT_MATCH` greedy parity on dense 27B models and zero OOMs up to **32K context (`pp32768`)**.
- **8× GPU Collective & TP Benchmarks (`c_m9_nccl_bench`):** Full sweep across `f16`/`bf16`/`f32`, `AllReduce`, `AllGather`, `ReduceScatter`, and fused TP decode layer graphs (`SUMMARY: failures=0`).
- **Zero-`nvcc` `.cu` Compilation (`amda-nvcc`):** `strace`-verified `0` external `/usr/bin/nvcc` calls on multi-kernel C++17 `.cu` builds with relocatable object linking.
- **Extended Stress Soaks (`c_m9_stress`):** Up to `15` thread-churn rounds + `5,000` concurrent 8-GPU collective/graph replays alongside full-node 8× DP LLM benchmarks (`0` failures, `delta=0` new kernel/KFD faults in `dmesg`).

---

## How to Run It

### Option 1: Install Linux Package (Recommended, Zero ROCm)

Download from [GitHub Releases](https://github.com/cleett/amda/releases):

- **Debian / Ubuntu (`.deb`):**
  ```bash
  curl -LO https://github.com/cleett/amda/releases/download/261216.42/amda_261216.42_amd64.deb
  sudo apt install ./amda_261216.42_amd64.deb
  ```
- **Any Linux `x86_64` distro (one-liner with SHA-256 verification):**
  ```bash
  curl -fsSL https://raw.githubusercontent.com/cleett/amda/main/scripts/install.sh | bash
  ```
- **Manual tarball:**
  ```bash
  tar -xzf amda-core-linux-x86_64.tar.gz -C /opt/amda
  ```

Then check your GPUs and run any unmodified CUDA binary using `amda-run` (which sets `LD_LIBRARY_PATH=/opt/amda/lib` and `AMDA_BACKEND=kfd` cleanly per command without touching system library paths):

```bash
# Check GPU topology, xGMI peer links, and embedded AOT status
amda doctor

# Run any unmodified CUDA binary (e.g., llama.cpp built for sm_61/CUDA 12/13.5)
amda-run ./llama-bench -m Qwen3.8-27B-Q4_0.gguf -p 1024 -n 64 -ngl 99
```

*Tip for dual-socket servers (`2× Xeon` / `2× EPYC`):* Pin multi-GPU processes to each GPU's local NUMA socket (`numactl --cpunodebind=$NUMA --membind=$NUMA`) to avoid cross-socket launch jitter (`724.6–729.5 tok/s` aggregate across 8× MI300X).

### Option 2: Compile `.cu` Without `nvcc`

Requires upstream Clang (`clang++` 18–22):

```bash
# Single binary targeting PTX-free AMDGPU ELF64
amda cc examples/c_m5_clang_kernel.cu -o /tmp/c_m5_clang_kernel
amda-run /tmp/c_m5_clang_kernel

# Or use CMake directly
cmake -B build -DCMAKE_CUDA_COMPILER="$(which amda-nvcc)"
```

### Option 3: Build & Test From Source

Works on Linux (real `/dev/kfd` or `MockBackend`) and macOS (`MockBackend` virtual GPU):

```bash
# Workspace tests, Linux cross-check, and Clippy (0 external crates, 0 warnings)
RUSTFLAGS="-D warnings" cargo test --workspace
RUSTFLAGS="-D warnings" cargo check --workspace --target x86_64-unknown-linux-gnu
cargo clippy --workspace --all-targets -- -D warnings

# Inspect hardware or run MockBackend benchmarks without an AMD GPU
cargo run -p amda-cli -- doctor
AMDA_MOCK_DEVICES=8 AMDA_MOCK_ARCH=gfx942 cargo run -p amda-cli -- doctor
cargo run --release -p amda-cli -- bench --iters 50 --target gfx1100

# Build release libraries and install drop-in symlinks (libcuda.so.1, libcudart.so.12/13, libcublas*, libnccl.so.2, libnvidia-ml.so.1)
cargo build --release --workspace
./scripts/install_dropin_shims.sh target/release dist/lib
```

---

## Architecture & Docs

9 `std`-only crates — [`amda-elf`](crates/amda-elf), [`amda-compiler`](crates/amda-compiler), [`amda-hal`](crates/amda-hal), [`amda-runtime`](crates/amda-runtime), [`amda-cuda`](crates/amda-cuda), [`amda-cublas`](crates/amda-cublas), [`amda-nccl`](crates/amda-nccl), [`amda-nvml`](crates/amda-nvml), and [`amda-cli`](crates/amda-cli):

- [Architecture](docs/ARCHITECTURE.md) — 5-layer stack, Tier 0/1 JIT, cross-kernel IR fusion, and KFD AQL rings
- [Roadmap](docs/ROADMAP.md) — Completed milestones `M0–M9` and quantitative exit gates
- [Benchmarks](docs/BENCHMARKS.md) — Reproducible Tier 0/1, AQL Graph, `cublasLt`, `MMQ`, and `llama.cpp` data
- [M9 8× MI300X Report](docs/hardware_reports/gfx942-20261216-m9-hotaisle.md) — Full bare-metal 8-GPU xGMI4 & LLM verification report
- [Comparison](docs/COMPARISON.md) · [Open Core](docs/OPEN_CORE.md) · [Hardware Guide](docs/HARDWARE_TESTING.md)

---

## Special Thanks

<a href="https://hotaisle.xyz">
  <img src="https://console.hotaisle.app/favicon.svg" alt="Hot Aisle" width="56" />
</a>

Special thanks to **[Hot Aisle](https://hotaisle.xyz)** ([hotaisle.xyz](https://hotaisle.xyz)) for providing bare-metal **8× AMD Instinct MI300X OAM** (`ENC1-CLS01-SVR14`) compute credits used to build, stress-test, and benchmark AMDA's direct xGMI4 collectives, fused TP decode graphs, and 8-GPU LLM serving.

---

## License & Trademarks

Open-core crates are licensed under [Apache-2.0](LICENSE) (see [NOTICE](NOTICE) and [CONTRIBUTING.md](CONTRIBUTING.md)).

AMDA is an independent open-source project and is not affiliated with, sponsored by, or endorsed by NVIDIA Corporation or Advanced Micro Devices, Inc. `CUDA`, `cuBLAS`, `NVML`, and `nvcc` are trademarks or registered trademarks of NVIDIA Corporation; `AMD`, `Radeon`, `Instinct`, and `ROCm` are trademarks or registered trademarks of Advanced Micro Devices, Inc.
