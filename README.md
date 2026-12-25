# Valley-K Small: first-passage times of random walks on lattices

**English** · [中文](#中文)

**Why can arrival times have two peaks?** Let a random walker loose on a lattice and count the steps until it first reaches a target: that number is its first-passage time. If there are two routes of very different length, such as a one-way shortcut that a few walkers find and a long way round that the others take, the arrivals come in two waves. The distribution of first-passage times can then have an early peak, a valley and a late peak instead of a single hump.

The reports here work out when that happens, first on rings and then on two-dimensional lattices, with one or two targets and for two walkers that meet. They also ask when an apparent second peak is only an artefact.

**Read them online: <https://zhouyi-xiaoxiao.github.io/valley-k-small/>** (English and Chinese). All 19 written reports are there with formulas and PDFs, and with figures in all but one. Three of the PDFs are in English only. They are working research reports and have not been peer reviewed.

## Start with these three

| Report | What it shows | Read |
| --- | --- | --- |
| **1. The mechanism on a ring**<br>`ring_lazy_jump` | On a ring of 100 sites, one directed shortcut that ends next to the target is enough for two peaks, as long as it is neither too weak nor too strong. | [web](https://zhouyi-xiaoxiao.github.io/valley-k-small/reports/ring_lazy_jump/) · [PDF](https://zhouyi-xiaoxiao.github.io/valley-k-small/artifacts/ring_lazy_jump/manuscript/ring_lazy_jump_en.pdf) |
| **2. Which routes make each peak**<br>`ring_lazy_jump_ext_rev2` | 200,000 simulated walkers per case, sorted by route. At shortcut strength 0.01, everyone who arrives around the early peak used the shortcut; around the late peak, 85% or 93% never did, depending on the step rule. | [web](https://zhouyi-xiaoxiao.github.io/valley-k-small/reports/ring_lazy_jump_ext_rev2/) · [PDF](https://zhouyi-xiaoxiao.github.io/valley-k-small/artifacts/ring_lazy_jump_ext_rev2/manuscript/ring_lazy_jump_ext_rev2_en.pdf) |
| **3. Two dimensions**<br>`grid2d_bimodality` | On a 60 × 60 lattice that wraps round from left to right, walkers with a drift give two peaks in three layouts, each with a fast and a slow route to one target. In a fourth layout, closed by reflecting walls and with the fast corridor away from the edge, most walkers leave the corridor and the early peak shrinks to a shoulder. | [web](https://zhouyi-xiaoxiao.github.io/valley-k-small/reports/grid2d_bimodality/) · [PDF](https://zhouyi-xiaoxiao.github.io/valley-k-small/artifacts/grid2d_bimodality/manuscript/grid2d_bimodality_en.pdf) |

## Re-run one of them

On macOS, with Python 3.12 (the repository checks also run on Linux):

```bash
git clone https://github.com/zhouyi-xiaoxiao/valley-k-small
cd valley-k-small
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

This recomputes one case from the first two reports: a ring of 100 sites, a walker that stays put a third of the time and otherwise steps one or two sites either way (`--K 4`), and a weak shortcut (`--beta 0.01`).

```bash
python3 scripts/reportctl.py run --report ring_lazy_jump -- \
  python3 code/jumpover_bimodality_pipeline.py analyze \
  --N 100 --K 4 --beta 0.01 --out-prefix "$PWD/.local/demo/ring"
```

It needs about 20 seconds of processor time and writes to `.local/demo/`, not into the report. `ring.f_t.pdf` shows the distribution, with peaks at steps 32 and 495 and the valley at step 84. `ring.summary.json` holds the same three numbers and the routes of 200,000 simulated walkers: around the early peak all of them used the shortcut, around the late peak about 7% did.

`python3 scripts/reportctl.py list` prints every report id, and each report folder has a `README.md` of its own. Some of the older reports have not been re-run since the repository was reorganised in March 2026, so their commands may need fixing first. Rebuilding a PDF also needs a TeX installation with `latexmk`:

```bash
python3 scripts/reportctl.py build --report ring_lazy_jump --lang en
```

## What is where

| Path | Contents |
| --- | --- |
| [`research/reports/`](research/reports/) | One folder per report: `code/`, `notes/`, `manuscript/`, `artifacts/`. 19 are written, 8 are in progress. |
| [`research/docs/`](research/docs/) | Overview of the reports and the research log (in Chinese) |
| [`research/archives/`](research/archives/) | Archived reports, and records of earlier reorganisations |
| [`packages/vkcore/`](packages/vkcore/) | The Python code the reports share |
| [`platform/`](platform/) | Source of the website, and the tools behind the command line |
| [`scripts/`](scripts/) | `reportctl.py`, the command-line entry point, with [a list of its commands](scripts/README.md) |
| [`tests/`](tests/) | Tests for the models, the tools and the repository layout |

To check a working copy, without rebuilding any PDFs:

```bash
pip install pytest jsonschema pyyaml
python3 scripts/reportctl.py doctor
```

[AGENTS.md](AGENTS.md) has the working rules for contributors, including AI agents.

## Citation and related work

GitHub's "Cite this repository" button reads [CITATION.cff](CITATION.cff). In BibTeX:

```bibtex
@software{zhouyi_valley_k_small,
  author = {Zhouyi, Xiaoxiao},
  title = {Valley K-small random-walk first-passage and encounter research platform},
  year = {2026},
  url = {https://github.com/zhouyi-xiaoxiao/valley-k-small}
}
```

- [delayed-first-passage-peak](https://github.com/zhouyi-xiaoxiao/delayed-first-passage-peak): how geometry makes a delayed peak disappear under localized absorption
- [prescribed-reaction-time-modes](https://github.com/zhouyi-xiaoxiao/prescribed-reaction-time-modes): placing and losing reaction-time peaks under a fixed catalyst budget
- [master-dissertation](https://github.com/zhouyi-xiaoxiao/master-dissertation): exact means and modes for lazy random walks on reflecting lattices
- Author: [Xiaoxiao Zhouyi](https://zhouyixiaoxiao.com/)

---

## 中文

**到达时间为什么会有两个峰？** 让一个游走者在格点上随机走，数它第一次碰到目标用了多少步，这个数叫首达时间。如果去目标有两条长短差很多的路，比如一条只有少数游走者碰得上的单向捷径，和其他人要绕的远路，到达就会分成两拨。这时首达时间的分布可以不只有一个峰，而是先有早峰，再有谷，然后是晚峰。

这里的报告计算这种情况什么时候出现：先在环上，再到二维格点；有一个目标的、两个目标的，也有两个游走者相遇的。报告也检查看上去的第二个峰什么时候只是假象。

**在线阅读：<https://zhouyi-xiaoxiao.github.io/valley-k-small/cn/>**（中英双语）。19 份已成文的报告都在上面，有公式和 PDF，除一份纯推导外都有图。其中三份的 PDF 只有英文。它们是研究工作报告，没有经过同行评审。

### 先看这三份

| 报告 | 说明了什么 | 阅读 |
| --- | --- | --- |
| **1. 环上的机制**<br>`ring_lazy_jump` | 在 100 个格点的环上，加一条终点紧挨目标的有向捷径，就能出现两个峰，前提是捷径不能太弱也不能太强。 | [网页](https://zhouyi-xiaoxiao.github.io/valley-k-small/cn/reports/ring_lazy_jump/) · [PDF](https://zhouyi-xiaoxiao.github.io/valley-k-small/artifacts/ring_lazy_jump/manuscript/ring_lazy_jump_cn.pdf) |
| **2. 每个峰由哪些路径构成**<br>`ring_lazy_jump_ext_rev2` | 每种情况模拟 20 万个游走者，再按路径分类。捷径强度 0.01 时，早峰附近到达的全都走过捷径；晚峰附近到达的，按步长规则不同，有 85% 或 93% 从没走过。 | [网页](https://zhouyi-xiaoxiao.github.io/valley-k-small/cn/reports/ring_lazy_jump_ext_rev2/) · [PDF](https://zhouyi-xiaoxiao.github.io/valley-k-small/artifacts/ring_lazy_jump_ext_rev2/manuscript/ring_lazy_jump_ext_rev2_cn.pdf) |
| **3. 二维格点**<br>`grid2d_bimodality` | 前三种布局的 60 × 60 格点在左右方向首尾相接，游走者带漂移，各有一快一慢两条路通往同一个目标，都给出两个峰。第四种布局四周都是反射墙，快走廊又不靠边，大多数游走者半路离开走廊，早峰缩成了一个肩。 | [网页](https://zhouyi-xiaoxiao.github.io/valley-k-small/cn/reports/grid2d_bimodality/) · [PDF](https://zhouyi-xiaoxiao.github.io/valley-k-small/artifacts/grid2d_bimodality/manuscript/grid2d_bimodality_cn.pdf) |

### 重跑一份

macOS，Python 3.12（仓库的自动检查也在 Linux 上跑）：

```bash
git clone https://github.com/zhouyi-xiaoxiao/valley-k-small
cd valley-k-small
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

下面这条命令重算前两份报告里的一个例子：100 个格点的环，每步有三分之一的概率停在原地，否则向左或向右走 1 格或 2 格（`--K 4`），捷径很弱（`--beta 0.01`）。

```bash
python3 scripts/reportctl.py run --report ring_lazy_jump -- \
  python3 code/jumpover_bimodality_pipeline.py analyze \
  --N 100 --K 4 --beta 0.01 --out-prefix "$PWD/.local/demo/ring"
```

大约用 20 秒处理器时间，结果写到 `.local/demo/`，不会改动报告里的文件。`ring.f_t.pdf` 是分布曲线，两个峰在第 32 步和第 495 步，谷在第 84 步。`ring.summary.json` 里有同样的三个数，还有 20 万个模拟游走者走的路径：早峰附近全都走过捷径，晚峰附近约 7% 走过。

`python3 scripts/reportctl.py list` 列出全部报告编号，每个报告目录里都有自己的 `README.md`。有些较早的报告在 2026 年 3 月仓库整理之后没有重跑过，里面的命令可能要先修。重新生成 PDF 还需要装有 `latexmk` 的 TeX：

```bash
python3 scripts/reportctl.py build --report ring_lazy_jump --lang cn
```

### 目录

| 路径 | 内容 |
| --- | --- |
| [`research/reports/`](research/reports/) | 每份报告一个目录：`code/`、`notes/`、`manuscript/`、`artifacts/`。19 份已成文，8 份在做 |
| [`research/docs/`](research/docs/) | [报告总览](research/docs/RESEARCH_SUMMARY.md)和研究日志 |
| [`research/archives/`](research/archives/) | 归档的旧报告，和早先整理仓库的记录 |
| [`packages/vkcore/`](packages/vkcore/) | 各报告共用的 Python 代码 |
| [`platform/`](platform/) | 网站源码和命令行背后的工具 |
| [`scripts/`](scripts/) | 命令行入口 `reportctl.py`，[命令列表](scripts/README.md) |
| [`tests/`](tests/) | 模型、工具和目录结构的测试 |

检查手头这份仓库，不重建 PDF：

```bash
pip install pytest jsonschema pyyaml
python3 scripts/reportctl.py doctor
```

参与修改前先看 [AGENTS.md](AGENTS.md)，里面是给贡献者和 AI 代理的规则。引用信息在 [CITATION.cff](CITATION.cff)。
