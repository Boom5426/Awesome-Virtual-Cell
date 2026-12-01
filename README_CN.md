<h1 align="center">Awesome Virtual Cell</h1>

<p align="center">
  <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome" /></a>
  <a href="https://github.com/Boom5426/Awesome-Virtual-Cell/stargazers"><img src="https://img.shields.io/github/stars/Boom5426/Awesome-Virtual-Cell?style=flat-square&logo=github&label=Stars" /></a>
  <a href="https://github.com/Boom5426/Awesome-Virtual-Cell/commits/main"><img src="https://img.shields.io/github/last-commit/Boom5426/Awesome-Virtual-Cell?style=flat-square&logo=github&label=Updated" /></a>
</p>

<p align="center"><b>面向 AI 虚拟细胞研究的论文、数据集、Benchmark 与社区资源导航。</b></p>

<p align="center">
  Virtual Cells &nbsp;·&nbsp; Foundation Models &nbsp;·&nbsp; Perturbation Modeling &nbsp;·&nbsp; Multimodal &amp; Spatial &nbsp;·&nbsp; Intervention Design
</p>

<p align="center">
  <a href="https://boom5426.github.io/Awesome-Virtual-Cell/"><img src="https://img.shields.io/badge/检索与筛选-浏览目录-0B6E99?style=for-the-badge" alt="检索 Awesome Virtual Cell 目录" /></a>
  <a href="https://boom5426.github.io/Awesome-Virtual-Cell/landscape.html"><img src="https://img.shields.io/badge/研究版图-交互式地图-24B6A6?style=for-the-badge" alt="浏览交互式研究版图" /></a>
</p>

<p align="center">
  <sub>
    <a href="#从这里开始">从这里开始</a> ·
    <a href="README.md#research-papers">完整论文列表</a> ·
    <a href="README.md#datasets">数据集</a> ·
    <a href="README.md#challenges-and-competitions">挑战赛</a> ·
    <a href="#项目范围">项目范围</a> ·
    <a href="#参与贡献">参与贡献</a>
  </sub>
</p>

> [!NOTE]
> 中文版定位为**中文导航入口**。完整论文目录由结构化数据自动生成并持续更新，因此仍以英文主 README 和在线检索目录为唯一完整版本，避免中英文两份长列表不同步。论文标题、期刊名和模型名保留原文。

## 🚀 从这里开始

如果你刚进入 Virtual Cell / AI for Biology 方向，不建议从数百篇论文逐条向下读。可以先按问题选择入口：

先读所在方向的**加粗条目**，再比较其他代表工作。这里是精选阅读入口，不是性能排行榜；发表状态请以完整论文目录为准。

| 目标 | 推荐入口 |
| --- | --- |
| 🧬 **理解 Virtual Cell 的整体问题** | **[Cell perspective](https://doi.org/10.1016/j.cell.2024.11.015)** · [Grow AI Virtual Cells](https://www.nature.com/articles/s41422-025-01101-y) · [Nature perspective](https://www.nature.com/articles/s41586-025-08710-y) |
| 🧫 **预测细胞扰动响应** | **[GEARS](https://www.nature.com/articles/s41587-023-01905-6)** · [STATE](https://doi.org/10.1016/j.cell.2026.07.052) · [PIE](https://doi.org/10.64898/2026.10.02.756297) · [MAP](https://doi.org/10.1038/s42256-026-01286-w) · [CellFlow](https://doi.org/10.1101/2025.04.11.648220) · [GENESIS（预印本）](https://doi.org/10.64898/2026.10.30.763081) |
| 🧠 **细胞基础模型** | **[Geneformer](https://doi.org/10.1038/s41586-023-06139-9)** · [scGPT](https://doi.org/10.1038/s41592-024-02201-0) · [scFoundation](https://doi.org/10.1038/s41592-024-02305-7) · [UCE](https://doi.org/10.1038/s41586-026-10689-z) · [TranscriptFormer](https://doi.org/10.1126/science.aec8514) |
| 🌐 **世界模型与细胞状态转移** | **[A world model of the virtual cell](https://doi.org/10.1016/j.cell.2026.08.042)** · [CellOS](https://doi.org/10.64898/2026.06.18.733163) · [Chreode](https://arxiv.org/abs/2605.28111) · [MitoWorld（预印本）](https://arxiv.org/abs/2611.23953) |
| 🖼️ **多模态与空间组学** | **[Nicheformer](https://doi.org/10.1038/s41592-025-02814-z)** · [VirTues](https://doi.org/10.1038/s41586-026-10884-y) · [DePass](https://doi.org/10.1038/s41556-026-02067-8) · [UniPert-G2CP](https://doi.org/10.1016/j.cell.2026.06.005) · [Hist2Prot](https://doi.org/10.1038/s43018-026-01270-8) |
| 🎯 **干预设计 / 逆向设计** | **[PDGrapher](https://doi.org/10.1038/s41551-025-01481-x)** · [DrugReflector](https://doi.org/10.1126/science.adi8577) · [LabCompass](https://doi.org/10.64898/2026.10.07.756550) · [CellNavi](https://doi.org/10.1038/s41556-025-01755-1) · [PAIRING](https://doi.org/10.1016/j.cels.2025.101405) · [VCDesign](https://github.com/Boom5426/VCDesign-CED/blob/main/paper/VCDesign.pdf) · [ExPert（预印本）](https://doi.org/10.64898/2026.11.02.762549) |
| 📏 **评价与测量分辨率** | **[Systema](https://doi.org/10.1038/s41587-025-02777-8)** · [SCMBench](https://doi.org/10.1038/s41467-026-72570-x) · [PertResolve](https://github.com/Boom5426/PertResolve/blob/main/manuscript/PertResolve_manuscript.pdf) · [Signal, Bounds & Baselines](https://doi.org/10.64898/2026.04.20.719650) · [Principled Evaluation](https://doi.org/10.64898/2026.07.23.740433) · [scFM 基准（预印本）](https://doi.org/10.64898/2026.11.03.763968) |

## 🆕 最新论文（与英文目录自动同步）

本区从 `data/papers.json` 自动生成，按最近一次入库日期显示全部新增论文。**论文、发表状态和代码链接与英文目录使用同一份数据**，不单独维护第二套易过时的长列表。

<!-- GENERATED:RECENT-PAPERS-CN:START -->

**最近入库：2026-12-01 · 40 篇论文**（正式发表 5 篇；预印本 35 篇；已核实代码 21 项）

以下仅按发表状态区分，不代表质量排名。链接直接读取英文目录使用的论文与代码字段。

### 正式发表（5）

| 论文 | 期刊/来源 | 代码与资源 |
| --- | --- | --- |
| [SparseKG-Flow](https://doi.org/10.1002/advs.78922) — SparseKG-Flow: A Virtual Cell Generative Architecture Unifying Structural Causal Models and Knowledge Graph Priors for Single-Cell Drug Perturbation Prediction | Advanced Science 2026 | 代码待公开 |
| [Noise Scaling Law](https://doi.org/10.1038/s42256-026-01332-7) — A measurement noise scaling law for cellular representation learning | Nature Machine Intelligence 2026 | [GitHub](https://github.com/g-kl/noise-scaling) |
| [CellStressDB](https://doi.org/10.1093/nar/gkag1193) — CellStressDB: an AI-powered database of cellular responses to physical stressors | Nucleic Acids Research 2026 | 数据资源（无代码） · [database](https://cellstressdb.omic.tech) |
| [scGPL](https://doi.org/10.1093/bioinformatics/btag830) — Bridging graph and pairwise learning for gene regulatory network inference from scRNA-seq data | Bioinformatics 2026 | [GitHub](https://github.com/talent-hang/scGPL) |
| [Mechanism-grounded RNA velocity](https://doi.org/10.1038/s41592-026-03387-1) — Mechanism-grounded RNA velocity: from kinetic models to deep learning and foundation models | Nature Methods 2026 | 未核实公开代码 |

### 预印本（未经同行评审）（35）

| 论文 | 期刊/来源 | 代码与资源 |
| --- | --- | --- |
| [ReliFlow](https://arxiv.org/abs/2611.23999) — ReliFlow: Reliability-Calibrated Residual Transport for Combinatorial Single-Cell Perturbation Prediction | arXiv 2026 | 未核实公开代码 |
| [GNEval](https://doi.org/10.64898/2026.11.25.769274) — GNEval: A Context-Specific Benchmark for Gene Network Inference with Single-Cell Foundation Models | bioRxiv 2026 | [GitHub](https://github.com/tianxinghu/GNEval-benchmark) |
| [KiPERT](https://doi.org/10.64898/2026.11.19.767987) — KiPERT predicts responses to single- and double-gene perturbations and transfers perturbation effects across cell lines | bioRxiv 2026 | [GitHub](https://github.com/qlyu1/KiPERT) |
| [GAIN](https://doi.org/10.64898/2026.11.20.768136) — Population-level learning of non-additive effects enables accurate and efficient prediction of combinatorial perturbation responses | bioRxiv 2026 | [GitHub](https://github.com/caokai1073/GAIN) · [web app](https://www.combo-gain.com) |
| [CYTAP](https://doi.org/10.64898/2026.11.26.769597) — Task-aligned foundation model representations enable single-cell cytokine response inference | bioRxiv 2026 | [GitHub](https://github.com/CB-postech/CYTAP) · [analysis code](https://github.com/CB-postech/CYTAP-paper) |
| [scFM value dimensions](https://doi.org/10.64898/2026.11.24.768376) — Do single-cell foundation models need 512 dimensions for one number? | bioRxiv 2026 | 代码待公开 · [arXiv](https://arxiv.org/abs/2611.40040) |
| [CMC-VAE](https://doi.org/10.64898/2026.11.22.768440) — Multi-omics causal deep learning reveals regulatory structure while interventions refine perturbation predictions | bioRxiv 2026 | [GitHub](https://github.com/goodarzilab/CrossModalCausal-VAE) |
| [BiPert](https://arxiv.org/abs/2611.31227) — How Far Can Linear Go? BiPert, a Unified Framework for Single-Cell Perturbation Modelling | arXiv 2026 | [GitHub](https://github.com/bach-zouk/BiPert) |
| [RELAY](https://arxiv.org/abs/2611.37414) — Transferring Dense Response Contrasts to Distinguish Unseen Perturbations | arXiv 2026 | 未核实公开代码 |
| [CIRCE](https://doi.org/10.64898/2026.11.19.767979) — Combinatorial perturbation structure enables graded inference of signaling activity by CIRCE | bioRxiv 2026 | 未核实公开代码 |
| [Praxist-RA / VenusCell](https://arxiv.org/abs/2611.37759) — Human-Steered Recursive Improvement in a Month-Long Virtual Cell Research Campaign | arXiv 2026 | [GitHub](https://github.com/sapientinc/praxist) |
| [Right Look, Wrong Destination](https://arxiv.org/abs/2611.39907) — Right Look, Wrong Destination: What Velocity-Field Models of Perturbation Cannot See Yet | arXiv 2026 | [GitHub](https://github.com/bach-zouk/FlowsToWhere) |
| [CASTER](https://doi.org/10.64898/2026.11.15.766815) — Transferring CRISPRi knockdown responses to new cell lines requires screening part of each line | bioRxiv 2026 | 未核实公开代码 |
| [TF-RISE](https://doi.org/10.64898/2026.11.29.770097) — Paired protein and regulatory DNA sequences predict TF perturbation responses shared across cellular contexts | bioRxiv 2026 | [GitHub](https://github.com/3254c/TF-RISE_code) |
| [CytoCoScientist](https://arxiv.org/abs/2611.37495) — CytoCoScientist: Within-Task Recursive Self-Improvement for Autonomous Biological Research | arXiv 2026 | 未核实公开代码 |
| [scLM Annotation Benchmark](https://doi.org/10.64898/2026.11.27.769702) — General-purpose LLMs outperform single-cell language models at cell type annotation when expected types are known | bioRxiv 2026 | [GitHub](https://github.com/BackofenLab/scLM_annotation_benchmark) |
| [interpreTFM](https://doi.org/10.64898/2026.11.16.767062) — interpreTFM: an interpretable framework for decoding transcriptomic foundation models | bioRxiv 2026 | [GitHub](https://github.com/maiziezhoulab/interpreTFM) |
| [DRAFT](https://doi.org/10.64898/2026.11.17.767145) — DRAFT: graph-recurrent learning of dynamic gene regulatory networks along single-cell multi-omics trajectories | bioRxiv 2026 | [GitHub](https://github.com/velten-group/DRAFT) · [DRAFT analysis](https://github.com/velten-group/DRAFT-analysis) |
| [PSD-GRN](https://arxiv.org/abs/2611.40324) — PSD-GRN: Pseudotime-Enhanced Signed Directed Graph Learning for Gene Regulatory Network | arXiv 2026 | [GitHub](https://github.com/zbscott/psd-grn) |
| [IGVF Catalog](https://doi.org/10.64898/2026.11.20.768224) — The IGVF Catalog Knowledge Graph | bioRxiv 2026 | [GitHub](https://github.com/IGVF-DACC/igvf-catalog) · [IGVF Catalog portal](https://catalog.igvf.org/) · [IGVF Catalog MCP server](https://github.com/IGVF-DACC/igvf-catalog-mcp) |
| [ST-FateFlow](https://arxiv.org/abs/2611.22256) — ST-FateFlow: Continuous Gene-Spatial Reconstruction with Differentiation-Potential Learning from Time-Resolved Spatial Transcriptomics | arXiv 2026 | [GitHub](https://github.com/Yuz7/ST-FateFlow) |
| [Elysium](https://arxiv.org/abs/2611.24763) — Elysium: Simulation-Free Unbalanced Schrödinger Bridges | arXiv 2026 | 未核实公开代码 |
| [HORIZON](https://arxiv.org/abs/2611.24764) — Horizontal Flow Matching for Single-Cell Spatiotemporal Dynamics | arXiv 2026 | 未核实公开代码 |
| [Niche-FATE](https://doi.org/10.64898/2026.11.24.768868) — Niche-FATE: niche-aware inference of cell-state transitions from spatiotemporal data | bioRxiv 2026 | [GitHub](https://github.com/jiang-junyao/Niche-FATE) |
| [BioScore](https://arxiv.org/abs/2611.34930) — A gene informed benchmark for BioScoring of pathology foundation models | arXiv 2026 | 代码待公开 |
| [TIGEM](https://arxiv.org/abs/2611.33792) — Spatial Transcriptomics Prediction from Histology via Topology-Informed Graph Attention and Gene-Semantics Conditioning | arXiv 2026 | [GitHub](https://github.com/ZhangLabGT/TIGEM) |
| [RSC](https://doi.org/10.64898/2026.11.24.768840) — A noise-corrected metric for evaluating spatial transcriptomics predicted from histology | bioRxiv 2026 | 未核实公开代码 |
| [MMDA-BCST](https://arxiv.org/abs/2611.39556) — MMDA-BCST: Micro-Scale Searching Multi-Agent Data Augmentation for Biologically Consistent Spatial Transcriptomics Prediction | arXiv 2026 | 未核实公开代码 |
| [Loki2](https://doi.org/10.64898/2026.11.14.766416) — A Biologically Interpretable Single-Cell Pathology Foundation Model for Molecular Decoding of H&E Images | bioRxiv 2026 | 代码待公开 |
| [VirTues-M2](https://arxiv.org/abs/2611.31451) — A multimodal foundation model for tissue proteomics and morphology in cancer | arXiv 2026 | [GitHub](https://github.com/bunnelab/virtues-m2) · [Model weights](https://huggingface.co/bunnelab/virtues-m2) |
| [GenVinci](https://doi.org/10.64898/2026.11.17.767412) — GenVinci reconstructs 3D molecular tissue scenes from histology to map senescence across aging and disease | bioRxiv 2026 | [GitHub](https://github.com/jian-shu-lab/GenVinci) |
| [SCOPE](https://arxiv.org/abs/2611.24104) — SCOPE: Single-Cell Omics Prediction from Histology via RNA-Protein Prior Enhancement | arXiv 2026 | 未核实公开代码 |
| [Carta](https://arxiv.org/abs/2611.36376) — Reconstructing Gene Expression Fields from Histology | arXiv 2026 | 未核实公开代码 |
| [Sudoku](https://arxiv.org/abs/2611.37044) — Sudoku: Understanding Spatial Organization of Tissue by Learning to Generate | arXiv 2026 | 未核实公开代码 |
| [3D Cell Reconstruction](https://doi.org/10.64898/2026.11.09.765489) — Learning spatial cellular state through 3D reconstruction of the cell | bioRxiv 2026 | 未核实公开代码 |

<!-- GENERATED:RECENT-PAPERS-CN:END -->

## 🗺️ 两种最推荐的浏览方式

### 1. 可检索论文目录

**[打开 Search & Filter Catalog ↗](https://boom5426.github.io/Awesome-Virtual-Cell/)**

支持按关键词、年份、研究主题和发表状态筛选。相比在 README 中逐条搜索，更适合快速回答：

- 有哪些 perturbation prediction 工作？
- 哪些论文提供开源代码？
- Foundation model、world model、intervention design 分别有哪些代表工作？
- 某一方向近一年新增了哪些论文？

### 2. 交互式研究版图

**[打开 Interactive Research Landscape ↗](https://boom5426.github.io/Awesome-Virtual-Cell/landscape.html)**

适合先建立领域结构，再进入具体论文。研究主题包括：

- Virtual Cell
- Perturbation Modeling
- Foundation Models
- World Models / JEPA
- Multimodal & Spatial Biology
- Morphology / Cell Painting
- Gene Regulation & Dynamics
- Intervention Design
- Evaluation & Measurement
- Biological AI Agents

## 🔬 完整论文目录

完整、持续更新的论文列表位于：

**[README → Research Papers](README.md#research-papers)**

论文采用多标签组织，一篇工作可以同时属于多个研究主题。标签定义见 [taxonomy](docs/taxonomy.md)。

同时可以直接查看机器可读数据：

- [Structured paper data](data/papers.json) — 论文结构化 JSON
- [Curation record](data/curation/2026-09-26.json) — 标签依据、来源链接与代码关联检查
- [Searchable catalog](https://boom5426.github.io/Awesome-Virtual-Cell/) — 在线搜索与筛选

## 🧬 数据集与 Benchmark

完整数据集资源见：

**[README → Datasets](README.md#datasets)**

Benchmark、挑战赛与社区评测见：

**[README → Challenges and Competitions](README.md#challenges-and-competitions)**

**挑战赛状态（核对日期：2026-11-26）：** 两项 2026 年赛事均已结束提交。[Arc Virtual Cell Challenge 2026](https://arcinstitute.org/news/virtual-cell-challenge-2026-wrap-up) 已于 11 月 19 日公布最终结果：Illumina BioInsight AI Lab（0.4399）、FlowState（0.3348）、X-team（0.3263）分别获前三名。[Virtual Embryo Challenge 2026](https://virtualembryo.ai/challenge/timeline) 已于 11 月 25 日 23:59 AoE 截止提交，正在进行最终评估；预计 12 月 1 日前通知获奖队伍，12 月 12 日在 NeurIPS 正式公布结果。最终排名尚未确认。

当前仓库不仅收集通用单细胞数据，还重点关注与 Virtual Cell 直接相关的：

- 扰动响应数据
- 单细胞与多组学数据
- Cell Painting / morphology 数据
- 空间组学数据
- 跨细胞背景与跨扰动泛化 benchmark
- Virtual Cell Challenge 与相关社区评测

## 🎯 项目范围

这里的 **AIVC** 指 **Artificial Intelligence Virtual Cell**。该概念由 *Cell* perspective [“How to Build the Virtual Cell with Artificial Intelligence: Priorities and Opportunities”](https://doi.org/10.1016/j.cell.2024.11.015) 等工作进一步系统化。

本仓库希望覆盖的是：**真正有助于理解、构建、评价或应用 Virtual Cell 的研究资源**，而不是泛化成一个无限扩张的 biomedical AI 列表。

主要纳入：

- Virtual Cell 相关 perspective、review 与方法论文
- 细胞扰动建模与 perturbation prediction
- 单细胞、多模态和空间 foundation models
- World model、JEPA 与细胞动态建模
- Cell Painting / morphology modeling
- 干预设计、药物或基因 perturbation prioritization
- Evaluation、benchmark 与 measurement
- 与 Virtual Cell 密切相关的 biological AI agents
- 高价值数据集、挑战赛和社区资源

通常不纳入：

- 与细胞建模关系较弱的通用 biomedical AI 工作
- 缺乏可靠来源的二手信息
- 已失效链接或信息无法核验的资源
- 与已有核心条目相比没有明显新增价值的外围工作

## ✅ 收录原则

- **已发表论文**只收 [config/venue_policy.json](config/venue_policy.json) 中列出的期刊和会议：顶级期刊、主要 ML 会议的正会，以及少量扎实的领域期刊。其他期刊的论文不收，CI 会直接拒绝。
- **预印本**只收两类：与已有基线做过对比的新方法，以及新的数据集或基准。综述、观点和立场类文章等正式发表后再收。
- **技术报告**：公司和研究机构的一手报告，发布了模型、数据或代码，或给出定量评测的，作为论文条目收录。宣传已收录论文的博客挂到对应条目上，有实质内容的独立博客放进 Reports and Blogs。
- 使用一手来源。有价值时补充代码、数据集、项目主页或中文解读。
- 条目尽量简洁，方便快速浏览和复用。
- 使用统一的多标签 [taxonomy](docs/taxonomy.md)，标签依据实际任务与证据，而不是只看模型名字。

## 🧰 仓库与数据

这些入口主要面向复用、维护和贡献：

- **[Searchable catalog](https://boom5426.github.io/Awesome-Virtual-Cell/)** — 按关键词、年份、主题和发表状态筛选论文
- **[Structured paper data](data/papers.json)** — Research Papers 的机器可读数据
- **[Architecture](docs/architecture.md)** — 结构化数据、生成页面、验证与自动化的组织方式
- **[Automation](docs/automation.md)** — 文献更新如何提出和验证
- **[CONTRIBUTING.md](CONTRIBUTING.md)** — 投稿与贡献规范

## 🤝 参与贡献

欢迎推荐新的论文、数据集、benchmark、博客或项目。

可以直接提交 **Issue** 或 **Pull Request**。请先阅读 [CONTRIBUTING.md](CONTRIBUTING.md)，并尽量提供：

- 原始论文或官方项目链接
- 代码 / 数据集链接（如有）
- 推荐归类的研究主题
- 为什么该工作对 Virtual Cell 社区有价值

## ⭐ Star History

<p align="center">
  <a href="https://star-history.com/#Boom5426/Awesome-Virtual-Cell&Date">
    <img src="https://api.star-history.com/svg?repos=Boom5426/Awesome-Virtual-Cell&type=Date" alt="Star History Chart" />
  </a>
</p>

---

<p align="center">
  <a href="README.md">English README</a> ·
  <a href="https://boom5426.github.io/Awesome-Virtual-Cell/">在线论文目录</a> ·
  <a href="https://boom5426.github.io/Awesome-Virtual-Cell/landscape.html">研究版图</a>
</p>
