# DeFormer

This is the official release of **DeFormer: Latent-Based Music Source Separation Beyond Four Stems**: code and checkpoints for separating a stereo mixture into 12 instrument-family stems.\
[Project-Page](https://facebookresearch.github.io/DeFormer/) :: [Paper](https://arxiv.org/pdf/2612.27220)

Stems, in output order: `drums, bass, vocals, piano, ac_guitar, e_guitar, wind, pitched_perc, keys,
sitar, sfx, strings`.

## Model checkpoints

Download the checkpoints from Hugging Face: <https://huggingface.co/facebook/DeFormer>.

| Release | Model | Parameters | File |
|---|---|---|---|
| v1.0.0 | DeFormer (paper) | 155.8M | `deformer_paper.pt` |
| v1.0.0 | DeFormer + adversarial fine-tuning (paper) | 155.8M | `deformer_paper_adv.pt` |
| v1.0.0 | DeFormer-S | 46.0M | `deformer_s.pt` |
| v1.0.0 | DeFormer-M | 152.5M | `deformer_m.pt` |

The two paper checkpoints are the models of the paper. The DeFormer-S and DeFormer-M checkpoints use
slightly modified configurations of the paper model (`configs/model/deformer_s.yaml`,
`configs/model/deformer_m.yaml`) and were trained in two stages: supervised pretraining (at most 200k
steps), then adversarial fine-tuning (at most 100k steps), each with early stopping after 20k update
steps without validation SI-SDR improvement.

Every checkpoint is a plain `torch.save` dictionary holding the weights and the model config:
`{"format_version": 1, "config": {...}, "model": state_dict}`. The config holds architecture fields
only. `deformer.load_model` rebuilds the model from it.

### Performance

cSDR in dB (museval, one-second chunks, median per stem). All is the mean over the stems a set can
score; No-VDB leaves out vocals, drums and bass.

**Internal held-out set** (artist-disjoint from training; not released)

| | DeFormer-paper | DeFormer+adv-paper | DeFormer-S | DeFormer-M |
|---|---|---|---|---|
| **All** | **6.56** | **6.96** | **7.36** | **7.88** |
| **No-VDB** | **4.08** | **4.57** | **5.24** | **5.66** |
| Drums | 15.47 | 15.51 | 15.01 | 15.72 |
| Bass | 16.14 | 16.39 | 15.53 | 16.62 |
| Vocals | 10.32 | 10.44 | 10.60 | 11.25 |
| Piano | 5.55 | 6.01 | 6.15 | 6.40 |
| Acoustic guitar | 7.36 | 7.58 | 8.16 | 8.83 |
| Electric guitar | 6.02 | 7.96 | 7.98 | 8.25 |
| Wind | 5.31 | 6.17 | 7.24 | 7.64 |
| Pitched percussion | 0.09 | 0.25 | 2.54 | 2.55 |
| Keys | 4.78 | 4.67 | 5.19 | 5.79 |
| Sitar | 3.17 | 3.72 | 3.68 | 4.35 |
| SFX | 0.45 | 0.44 | 0.94 | 1.23 |
| Strings | 4.00 | 4.32 | 5.27 | 5.88 |

**MoisesDB** (public, test split: `moisesdb_test_windows`; MoisesDB has no sitar, so All is over 11 stems)

| | DeFormer-paper | DeFormer+adv-paper | DeFormer-S | DeFormer-M |
|---|---|---|---|---|
| **All** | **4.40** | **4.62** | **4.93** | **5.29** |
| **No-VDB** | **1.74** | **1.97** | **2.52** | **2.84** |
| Drums | 11.93 | 12.13 | 11.87 | 12.26 |
| Bass | 13.42 | 13.68 | 12.95 | 13.55 |
| Vocals | 9.15 | 9.18 | 9.17 | 9.64 |
| Piano | 2.43 | 2.38 | 2.90 | 3.11 |
| Acoustic guitar | 3.39 | 3.90 | 4.10 | 4.45 |
| Electric guitar | 2.90 | 3.53 | 4.07 | 4.94 |
| Wind | 2.44 | 3.30 | 4.32 | 4.96 |
| Pitched percussion | 0.08 | 0.13 | 0.52 | 0.33 |
| Keys | 1.00 | 0.89 | 1.54 | 1.89 |
| Sitar | – | – | – | – |
| SFX | 0.34 | 0.20 | 0.72 | 0.66 |
| Strings | 1.38 | 1.44 | 2.03 | 2.36 |

Every score was measured on the released checkpoint files with `pixi run evaluate`, in an environment
created with `pixi install --frozen` from the committed `pixi.lock`, on the system listed under
[Evaluation](#evaluation).

## Get started

Install [pixi](https://pixi.sh), then:

```bash
git clone <this repo> && cd DeFormer
pixi install
pixi run setup
```

`pixi install` builds the environment pinned by `pixi.lock`, the one the released checkpoints were
evaluated in: Python 3.12, PyTorch 2.15.0 with CUDA 13.2 and cuDNN 9.26.0, on NVIDIA H100 GPUs.

`pixi run setup` creates `configs/env.yaml` (git-ignored) and lists the paths you still have to
fill in. This file is the only place that holds paths outside the repository; set
`DEFORMER_ENV=/path/to/env.yaml` to keep it elsewhere.

## Data

Training reads manifests (JSON lines, one record per song; see `deformer/data/manifest.py`),
written to `manifest_dir`.

**MoisesDB.** Download it from [music.ai](https://music.ai/research/), then:

```bash
pixi run prepare-moisesdb /path/to/moisesdb.zip
```

This unpacks the archive, writes `moisesdb_{train,val,test}.jsonl` and sets `moisesdb_root` in
`env.yaml`. Stems are mapped to the 12 slots by `assets/moisesdb/moisesdb_k12_map.csv`.

**Your own stems.** Set `data_root` to a directory with one folder per song and one audio file per
stem, named after its slot (`song_001/vocals.wav`, `song_001/e_guitar_lead.flac`, ...), then:

```bash
pixi run prepare-stems            # --splits splits.csv to fix the train/val/test split
```

## Inference

```bash
pixi run separate --ckpt deformer_m.pt song.wav -o separated/
```

```python
from deformer import Separator, load_model, read_audio, write_audio

separator = Separator(load_model("deformer_m.pt", device="cuda"))
wav, sr = read_audio("song.wav")
for name, stem in separator.separate(wav, sr).items():
    write_audio(f"separated/{name}.wav", stem, sr)
```

## Training

```bash
pixi run train deformer_s_pretrain                          # stage 1: supervised pretraining
pixi run train deformer_s_adv                               # stage 2: adversarial fine-tuning
pixi run torchrun --nproc-per-node 8 scripts/train.py deformer_s_pretrain     # multi-GPU
```

The experiments in `configs/experiment/` are examples (they train on MoisesDB); an experiment
picks one config per group in `configs/{model,data,train,eval}/`, and any key can be overridden
on the command line (`train.lr=1e-4`). Re-running an experiment resumes it.
`scripts/slurm/train.sbatch` runs the same command on a Slurm cluster.

Test-set evaluation during training is opt-in and tested on Slurm clusters only: with
`slurm.partition`, `slurm.account` and `slurm.eval_qos` set in `env.yaml`, add `eval.async_eval=true`
and every `eval.every` steps a snapshot is scored by its own Slurm job, without pausing training.
Training refuses to start with it on if `sbatch` is missing or a Slurm value is unset.

## Evaluation

```bash
pixi run evaluate --checkpoint deformer_m.pt --set moisesdb_test_windows --output results.json
```

`moisesdb_test_windows` is the MoisesDB test set used for the table above (shipped in
`assets/moisesdb/`; the audio comes from `moisesdb_root`). The scores above were measured in an
environment created with `pixi install --frozen` from the committed `pixi.lock`, on:

| | |
|---|---|
| GPU | 1x NVIDIA H100 80GB HBM3 (compute capability 9.0), driver 580.196.07 |
| OS | Ubuntu 24.04.3 LTS |
| Python | 3.12.16 |
| PyTorch | 2.15.0+cu132 (CUDA 13.2, cuDNN 9.26.0) |
| pixi | 0.85.0 |

## FAQ

<details>
<summary><b>Training diverges after a few hundred steps (activations explode, then NaN)</b></summary>

<br>

If the loss decreases normally and then suddenly blows up, with activations in the decoder and fusion
layers growing by several orders of magnitude while the weights barely change, check your cuDNN version
before tuning the learning rate, optimizer or loss settings.

We have seen this with a PyTorch build that pairs cuDNN 8.9.3 with CUDA 13.x on NVIDIA H100.

**Workaround:** turn cuDNN off. `DEFORMER_DISABLE_CUDNN=1` does it when `deformer` is imported, so it
covers `pixi run train`, `torchrun` and Slurm jobs:

```bash
DEFORMER_DISABLE_CUDNN=1 pixi run train deformer_s_pretrain
```

or set `torch.backends.cudnn.enabled = False` yourself before building the model.

**Fix:** use a PyTorch build whose cuDNN matches its CUDA version (cuDNN 9.x for CUDA 12.x and 13.x).
Check yours with `pixi run python -c "import torch; print(torch.version.cuda, torch.backends.cudnn.version())"`.

</details>

## Citation

```bibtex
@inproceedings{deformer2027,
  title     = {DeFormer: Latent-Based Music Source Separation Beyond Four Stems},
  author    = {Tal, Or and Adi, Yossi},
  booktitle = {International Conference on Learning Representations (ICLR)},
  year      = {2027},
  url       = {https://arxiv.org/abs/2612.27220}
}
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) and our [Code of Conduct](CODE_OF_CONDUCT.md).

## License

DeFormer is CC-BY-NC 4.0 licensed, as found in the [LICENSE](LICENSE) file.
