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

**最近入库：2026-12-22 · 304 篇论文**（正式发表 271 篇；预印本 33 篇；已核实代码 257 项）

以下仅按发表状态区分，不代表质量排名。链接直接读取英文目录使用的论文与代码字段。

### 正式发表（271）

| 论文 | 期刊/来源 | 代码与资源 |
| --- | --- | --- |
| [TRIDENT](https://openaccess.thecvf.com/content/CVPR2026/html/Peng_TRIDENT_A_Trimodal_Cascade_Generative_Framework_for_Drug_and_RNA-Conditioned_CVPR_2026_paper.html) — TRIDENT: A Trimodal Cascade Generative Framework for Drug and RNA-Conditioned Cellular Morphology Synthesis | CVPR 2026 | 未核实公开代码 |
| [SimuSDB](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_Steering_Where_to_Diffuse_Generative_Modeling_of_Phenotypic_Response_Simulation_CVPR_2026_paper.html) — Steering Where to Diffuse: Generative Modeling of Phenotypic Response Simulation with Steered Diffusion Bridge | CVPR 2026 | 未核实公开代码 |
| [CFGen](https://iclr.cc/virtual/2025/poster/31082) — Multi-Modal and Multi-Attribute Generation of Single Cells with CFGen | ICLR 2025 | [GitHub](https://github.com/theislab/CFGen) |
| [InfoAlign](https://iclr.cc/virtual/2025/poster/30563) — Learning Molecular Representation in a Cell | ICLR 2025 | [GitHub](https://github.com/liugangcode/InfoAlign) |
| [Cell-MNN](https://iclr.cc/virtual/2026/poster/10010728) — Learning Explicit Single-Cell Dynamics Using ODE Representations | ICLR 2026 | [GitHub](https://github.com/czi-ai/cell-mnn) |
| [BranchSBM](https://iclr.cc/virtual/2026/poster/10008461) — Branched Schrödinger Bridge Matching | ICLR 2026 | [GitHub](https://github.com/sophtang/BranchSBM) |
| [CHAMMI-75](https://iclr.cc/virtual/2026/poster/10009413) — CHAMMI-75: Pre-training multi-channel models with heterogeneous microscopy images | ICLR 2026 | [GitHub](https://github.com/CaicedoLab/CHAMMI-75) · [dataset](https://huggingface.co/CaicedoLab/MorphEm) |
| [BioBO](https://iclr.cc/virtual/2026/poster/10010875) — BioBO: Biology-informed Bayesian Optimization for Perturbation Design | ICLR 2026 | 代码待公开 |
| [HEIST](https://iclr.cc/virtual/2026/poster/10007693) — HEIST: A Graph Foundation Model for Spatial Transcriptomics and Proteomics Data | ICLR 2026 | [GitHub](https://github.com/Graph-and-Geometric-Learning/HEIST) · [model](https://huggingface.co/HirenMadhu/HEIST) |
| [CellDuality](https://iclr.cc/virtual/2026/poster/10010343) — CellDuality: Unlocking Biological Reasoning in LLMs with Self-Supervised RLVR | ICLR 2026 | 未核实公开代码 |
| [CP-Agent](https://iclr.cc/virtual/2026/poster/10011323) — CP-Agent: Context‑Aware Multimodal Reasoning for Cellular Morphological Profiling under Chemical Perturbations | ICLR 2026 | [GitHub](https://github.com/letitia-zhang/CP-Agent) |
| [SC-Arena](https://iclr.cc/virtual/2026/poster/10011465) — SC-Arena: A Natural Language Benchmark for Single-Cell Reasoning with Knowledge-Augmented Evaluation | ICLR 2026 | [GitHub](https://github.com/SUAT-AIRI/SC-Arena) |
| [Semi-Clipped](https://icml.cc/virtual/2025/poster/43637) — A Cross Modal Knowledge Distillation & Data Augmentation Recipe for Improving Transcriptomics Representations through Morphological Features | ICML 2025 | 未核实公开代码 |
| [scSSL-Bench](https://icml.cc/virtual/2025/poster/44286) — scSSL-Bench: Benchmarking Self-Supervised Learning for Single-Cell Data | ICML 2025 | [GitHub](https://github.com/BoevaLab/scSSL-Bench) |
| [ICFL](https://icml.cc/virtual/2025/poster/44540) — Towards scientific discovery with dictionary learning: Extracting biological concepts from microscopy foundation models | ICML 2025 | 未核实公开代码 |
| [NeuralCPM](https://icml.cc/virtual/2025/poster/46513) — Deep Neural Cellular Potts Models | ICML 2025 | [GitHub](https://github.com/kminartz/NeuralCPM) |
| [CDN](https://icml.cc/virtual/2025/poster/45518) — Identifying biological perturbation targets through causal differential networks | ICML 2025 | [GitHub](https://github.com/rmwu/cdn) |
| [InfoSEM](https://icml.cc/virtual/2025/poster/44742) — InfoSEM: A Deep Generative Model with Informative Priors for Gene Regulatory Network Inference | ICML 2025 | 未核实公开代码 |
| [CELL-Diff](https://icml.cc/virtual/2025/poster/43909) — Bridging Protein Sequences and Microscopy Images with Unified Diffusion Models | ICML 2025 | 未核实公开代码 |
| [SP-Mind](https://icml.cc/virtual/2026/poster/63717) — SP-Mind: An Autonomous Reasoning Agent for Spatial Proteomics Analysis | ICML 2026 | [GitHub](https://github.com/tomtommyyuan/spmind) |
| [LCL](https://icml.cc/virtual/2026/poster/60771) — Leveraging Lineage Barcodes as Natural Augmentations for Contrastive Learning of Cell Fate in scRNA-seq Data | ICML 2026 | 未核实公开代码 |
| [DEG-weighted perturbation metrics](https://icml.cc/virtual/2026/poster/63346) — Needles in the Haystack: Addressing Signal Dilution Improves scRNA-seq Perturbation Response Modeling and Evaluation | ICML 2026 | 未核实公开代码 |
| [Temporal Measurement Interval (position)](https://icml.cc/virtual/2026/poster/67090) — Position: Temporal Measurement Interval Determines Computational and Model Complexity in Single-Cell Perturbation Analysis | ICML 2026 | [GitHub](https://github.com/alireza-jafari/SingleCellPerturbationPrediction-TrackabilityRegimes) |
| [LGP-OT](https://icml.cc/virtual/2026/poster/65964) — Modeling Temporal scRNA-seq Data with Latent Gaussian Process and Optimal Transport | ICML 2026 | [GitHub](https://github.com/YigitBalik/LGP-OT) |
| [PerturbODE](https://icml.cc/virtual/2026/poster/61747) — Interpretable Neural ODEs for Gene Regulatory Network Discovery under Perturbations | ICML 2026 | [GitHub](https://github.com/daklab/PerturbODE) |
| [SPC](https://icml.cc/virtual/2026/poster/61622) — Asymmetric Contrastive Objectives for Efficient Phenotypic Screening | ICML 2026 | 未核实公开代码 |
| [CellBRIDGE](https://icml.cc/virtual/2026/poster/63547) — CellBRIDGE: Learning Cellular Trajectories via Interaction-Aware Alignment | ICML 2026 | [GitHub](https://github.com/nicolashuynh/cellbridge) |
| [scLDM (latent diffusion)](https://icml.cc/virtual/2026/poster/64942) — Scalable Single-Cell Gene Expression Generation with Latent Diffusion Models | ICML 2026 | [GitHub](https://github.com/czi-ai/scldm) |
| [UGRN](https://icml.cc/virtual/2026/poster/62747) — Towards Universal Gene Regulatory Network Inference: Unlocking Generalizable Regulatory Knowledge in Single-cell Foundation Models | ICML 2026 | [GitHub](https://github.com/simpleshinobu/UGRN) |
| [Functional KL for trajectory inference](https://icml.cc/virtual/2026/poster/62827) — Relative Entropy Estimation in Function Space: Theory and Applications to Trajectory Inference | ICML 2026 | [GitHub](https://github.com/eurecom-probai/functional-kl) |
| [scCBGM](https://icml.cc/virtual/2026/poster/62855) — scCBGM: Single-Cell Editing via Concept Bottlenecks | ICML 2026 | [GitHub](https://github.com/almaan/scCBGM) |
| [USB (unbalanced Schrodinger bridge)](https://icml.cc/virtual/2026/poster/64979) — Beyond Continuity: Simulation-free Reconstruction of Discrete Branching Dynamics from Single-cell Snapshots | ICML 2026 | [GitHub](https://github.com/Sirin6/USB) |
| [SPATIA](https://icml.cc/virtual/2026/poster/65986) — SPATIA: Multimodal Generation and Prediction of Spatial Cell Phenotypes | ICML 2026 | [GitHub](https://github.com/mims-harvard/SPATIA) |
| [ScDiVa](https://icml.cc/virtual/2026/poster/63890) — ScDiVa: Masked Discrete Diffusion for Joint Modeling of Single-Cell Identity and Expression | ICML 2026 | [GitHub](https://github.com/wangmingxuan666/ScDiVa) |
| [CytoBridge](https://neurips.cc/virtual/2025/poster/117377) — Modeling Cell Dynamics and Interactions with Unbalanced Mean Field Schrödinger Bridge | NeurIPS 2025 | [GitHub](https://github.com/zhenyiizhang/CytoBridge-NeurIPS) |
| [VGFM](https://neurips.cc/virtual/2025/poster/117260) — Joint Velocity-Growth Flow Matching for Single-Cell Dynamics Modeling | NeurIPS 2025 | [GitHub](https://github.com/DongyiWang-66/VGFM) |
| [SciGym](https://neurips.cc/virtual/2025/poster/121779) — Measuring Scientific Capabilities of Language Models with a Systems Biology Dry Lab | NeurIPS 2025 | [GitHub](https://github.com/h4duan/SciGym) · [dataset](https://huggingface.co/datasets/h4duan/scigym-sbml) |
| [GeneFlow (scRNA-to-histology)](https://neurips.cc/virtual/2025/poster/114997) — GeneFlow: Translation of Single-cell Gene Expression to Histopathological Images via Rectified Flow | NeurIPS 2025 | [GitHub](https://github.com/wangmengbo/GeneFlow) |
| [GISL](https://neurips.cc/virtual/2025/poster/120265) — Gene Regulatory Network Inference in the Presence of Selection Bias and Latent Confounders | NeurIPS 2025 | [GitHub](https://github.com/GongxuLuo/Gene-Regulatory-Network-Inference-in-the-Presence-of-Selection-Bias-and-Latent-Confounders) |
| [scPilot (omics-native reasoning)](https://neurips.cc/virtual/2025/poster/117633) — scPilot: Large Language Model Reasoning Toward Automated Single-Cell Analysis and Discovery | NeurIPS 2025 | [GitHub](https://github.com/maitrix-org/scPilot) |
| [KINDLE](https://neurips.cc/virtual/2025/poster/119666) — KINDLE: Knowledge-Guided Distillation for Prior-Free Gene Regulatory Network Inference | NeurIPS 2025 | 未核实公开代码 |
| [GraphDyNO](https://neurips.cc/virtual/2026/poster/151338) — Discovering biophysical parameters of simulated multicellular systems from image sequences of cell shapes | NeurIPS 2026 | [GitHub](https://github.com/sgrolab/GraphDyNO) |
| [TracingFlow](https://neurips.cc/virtual/2026/poster/152002) — TracingFlow: A Simulation-Free Trajectory Inference Framework Based on Second-Order Dynamics | NeurIPS 2026 | [GitHub](https://github.com/ZerooVector/TracingFlow_Review) |
| [ImmuVis](https://neurips.cc/virtual/2026/poster/152450) — ImmuVis: Hyperconvolutional Foundation Models for Imaging Mass Cytometry | NeurIPS 2026 | [GitHub](https://github.com/szczurek-lab/ImmuVis) |
| [MUST-FM](https://neurips.cc/virtual/2026/poster/156023) — Multiscale Supervised Unbalanced Optimal Transport Flow Matching | NeurIPS 2026 | [GitHub](https://github.com/QiangweiPeng/MUST-FM) |
| [WFR-MFM](https://icml.cc/virtual/2026/poster/60608) — WFR-MFM: One-Step Inference for Dynamic Unbalanced Optimal Transport | ICML 2026 | [GitHub](https://github.com/Pulsatilla1/WFR-MFM) |
| [Baselines for microscopy representation learning](https://icml.cc/virtual/2026/poster/63140) — Deep Learning for BioImaging: What Are We Really Learning? | ICML 2026 | [GitHub](https://github.com/ivsvat/baselines-allyouneed) |
| [ALIGNED](https://iclr.cc/virtual/2026/poster/10010815) — Adaptive Data-Knowledge Alignment in Genetic Perturbation Prediction | ICLR 2026 | [GitHub](https://github.com/yfxiang0112/Aligned) |
| [WFR-FM](https://iclr.cc/virtual/2026/poster/10011800) — WFR-FM: Simulation-Free Dynamic Unbalanced Optimal Transport | ICLR 2026 | [GitHub](https://github.com/QiangweiPeng/WFR-FM) |
| [Curly-FM](https://neurips.cc/virtual/2025/poster/119683) — Curly Flow Matching for Learning Non-gradient Field Dynamics | NeurIPS 2025 | [GitHub](https://github.com/kpetrovicc/curly-flow-matching) |
| [Var-RUOT](https://neurips.cc/virtual/2025/poster/118779) — Variational Regularized Unbalanced Optimal Transport: Single Network, Least Action | NeurIPS 2025 | [GitHub](https://github.com/ZerooVector/VarRUOT) |
| [GIM](https://icml.cc/virtual/2025/poster/45875) — Generative Intervention Models for Causal Perturbation Modeling | ICML 2025 | [GitHub](https://github.com/NoraSchneider/gim) |
| [DeepRUOT](https://iclr.cc/virtual/2025/poster/28822) — Learning stochastic dynamics from snapshots through regularized unbalanced optimal transport | ICLR 2025 | [GitHub](https://github.com/zhenyiizhang/DeepRUOT) |
| [W1OT](https://doi.org/10.1093/bioinformatics/btaf253) — Fast and scalable Wasserstein-1 neural optimal transport solver for single-cell perturbation prediction | Bioinformatics 2025 | [GitHub](https://github.com/poseidonchan/w1ot) |
| [GPO-VAE](https://doi.org/10.1093/bioinformatics/btaf256) — GPO-VAE: modeling explainable gene perturbation responses utilizing GRN-aligned parameter optimization | Bioinformatics 2025 | [GitHub](https://github.com/dmis-lab/GPO-VAE) |
| [ARTEMIS](https://doi.org/10.1093/bioinformatics/btaf218) — ARTEMIS integrates autoencoders and Schrödinger Bridges to predict continuous dynamics of gene expression, cell population, and perturbation from time-series single-cell data | Bioinformatics 2025 | [GitHub](https://github.com/daifengwanglab/ARTEMIS) |
| [PertAdapt](https://doi.org/10.1093/bioinformatics/btag307) — PertAdapt: unlocking single-cell foundation models for genetic perturbation prediction via condition-sensitive adaptation | Bioinformatics 2026 | [GitHub](https://github.com/BaiDing1234/PertAdapt) |
| [scTimeBench](https://doi.org/10.1093/bioinformatics/btag414) — scTimeBench: a streamlined benchmarking platform for single-cell time-series analysis | Bioinformatics 2026 | [GitHub](https://github.com/li-lab-mcgill/scTimeBench) |
| [BAISBench](https://doi.org/10.1093/bioinformatics/btag227) — Benchmarking AI scientists for omics data-driven biological discovery | Bioinformatics 2026 | [GitHub](https://github.com/EperLuo/BAISBench) · [dataset](https://huggingface.co/datasets/EperLuo/BaisBench) |
| [CellStream](https://doi.org/10.1609/aaai.v40i1.37041) — CellStream: Dynamical Optimal Transport Informed Embeddings for Reconstructing Cellular Trajectories from Snapshots Data | AAAI 2026 | [GitHub](https://github.com/PQ-Zhang/CellStream) |
| [VCAgent](https://doi.org/10.1145/3770855.3818989) — VCAgent: A Mutation-Guided Self-Reflective Agent Framework for Virtual Cell Modeling | KDD 2026 | [GitHub](https://github.com/LZYBUPT/VCAgent) |
| [scMMGPT](https://doi.org/10.1145/3770855.3819031) — Language-Enhanced Representation Learning for Single-Cell Transcriptomics | KDD 2026 | [GitHub](https://github.com/segmenttree9/scMMGPT) |
| [CycSeq](https://www.ijcai.org/proceedings/2025/1031) — CycSeq: Leveraging Cyclic Data Generation for Accurate Perturbation Prediction in Single-Cell RNA-Seq | IJCAI 2025 | [GitHub](https://github.com/yczju/cycseq) |
| [GRAPE](https://www.ijcai.org/proceedings/2025/551) — GRAPE: Heterogeneous Graph Representation Learning for Genetic Perturbation with Coding and Non-Coding Biotype | IJCAI 2025 | [GitHub](https://github.com/ChangxiChi/GRAPE) |
| [URFPert](https://www.ijcai.org/proceedings/2026/534) — URFPert: Unrolled Regulatory Flow Networks for Out-of-Distribution Single-Cell Perturbation Prediction | IJCAI 2026 | [GitHub](https://github.com/Jiniretttt/URFPert) |
| [sc2Flow](https://www.ijcai.org/proceedings/2026/757) — sc2Flow: Mitigating Mean Prediction Bias in Single-Cell Perturbation with Dual-Stage Flow Matching | IJCAI 2026 | 未核实公开代码 |
| [PertDCR](https://www.ijcai.org/proceedings/2026/625) — Predicting Context-Aware Transcriptional Responses to Unseen Genetic Perturbation Subject to Interactome Distance Constraints | IJCAI 2026 | 未核实公开代码 |
| [GeST](https://proceedings.mlr.press/v311/hao25a.html) — GeST: Towards Building A Generative Pretrained Transformer for Learning Cellular Spatial Context | MLCB 2025 | 未核实公开代码 |
| [Background-cell confounding evaluation](https://proceedings.mlr.press/v311/gupta25a.html) — Representation Learning Methods for Single-Cell Microscopy are Confounded by Background Cells | MLCB 2025 | 未核实公开代码 |
| [BioMicroscopyProfiler (ICCV 2025)](https://openaccess.thecvf.com/content/ICCV2025/html/Chen_Integrating_Biological_Knowledge_for_Robust_Microscopy_Image_Profiling_on_De_ICCV_2025_paper.html) — Integrating Biological Knowledge for Robust Microscopy Image Profiling on De Novo Cell Lines | ICCV 2025 | [GitHub](https://github.com/The-Real-JerryChen/BioMicroscopyProfiler) |
| [UPFI (unbalanced probability flow inference)](https://neurips.cc/virtual/2025/poster/118423) — Inferring stochastic dynamics with growth from cross-sectional data | NeurIPS 2025 | 未核实公开代码 |
| [HeurekaBench](https://iclr.cc/virtual/2026/poster/10008917) — HeurekaBench: A Benchmarking Framework for AI Co-scientist | ICLR 2026 | [GitHub](https://github.com/mlbio-epfl/HeurekaBench) |
| [Small-model zero-shot perturbation prediction](https://arxiv.org/abs/2612.12026) — A Small-Model Approach to Zero-Shot Perturbation Response Prediction | AAAI 2027 | [GitHub](https://github.com/yusif-mukhtarov/small-model-perturbation) |
| [TarDis](https://doi.org/10.1016/j.cels.2026.101573) — TarDis: Achieving robust and structured disentanglement of multiple covariates | Cell Systems 2026 | [GitHub](https://github.com/theislab/tardis) |
| [CARTA (differentiation maps)](https://doi.org/10.1038/s41592-025-02903-z) — Inferring cell differentiation maps from lineage tracing data | Nature Methods 2025 | [GitHub](https://github.com/raphael-group/CARTA) |
| [BEAR-GRN](https://doi.org/10.1038/s41467-026-77838-w) — BEAR-GRN: Systematic assessment of single-cell multi-omics-based gene regulatory network inference methods | Nature Communications 2026 | [GitHub](https://github.com/UzunLab/BEAR-GRN) |
| [Cell Painting CNN](https://doi.org/10.1038/s41467-024-45999-1) — Learning representations for image-based profiling of perturbations | Nature Communications 2024 | [GitHub](https://github.com/cytomining/DeepProfiler) |
| [CellProphet](https://doi.org/10.1016/j.crmeth.2026.101696) — A virtual-cell engine for dissecting dynamic gene regulatory network and in silico perturbation | Cell Reports Methods 2026 | [GitHub](https://github.com/prsigma/CellProphet) |
| [CellRank 2](https://doi.org/10.1038/s41592-024-02303-9) — CellRank 2: unified fate mapping in multiview single-cell data | Nature Methods 2024 | [GitHub](https://github.com/scverse/cellrank) |
| [CellTRIP](https://doi.org/10.1038/s43588-026-01102-w) — Using multi-agent reinforcement learning to infer virtual cell models representing cell dynamics and interactions with CellTRIP | Nature Computational Science 2026 | [GitHub](https://github.com/Oafish1/CellTRIP) |
| [CIMA](https://doi.org/10.1126/science.adt3130) — Chinese Immune Multi-Omics Atlas | Science 2026 | [GitHub](https://github.com/CIMA-Project/CIMA) |
| [Co-Scientist](https://doi.org/10.1038/s41586-026-10644-y) — Accelerating scientific discovery with Co-Scientist | Nature 2026 | 未核实公开代码 |
| [ENVI](https://doi.org/10.1038/s41587-024-02193-4) — The covariance environment defines cellular niches for spatial inference | Nature Biotechnology 2024 | [GitHub](https://github.com/dpeerlab/ENVI) |
| [ERA](https://doi.org/10.1038/s41586-026-10658-6) — An AI system to help scientists write expert-level empirical software | Nature 2026 | [GitHub](https://github.com/google-research/era) |
| [GITIII](https://doi.org/10.1038/s42256-025-01161-0) — Inferring spatial single-cell-level interactions through interpreting cell state and niche correlations learned by self-supervised graph transformer | Nature Machine Intelligence 2025 | [GitHub](https://github.com/lugia-xiao/GITIII) |
| [HDMA](https://doi.org/10.1038/s41586-026-10326-9) — Multiomics and deep learning dissect regulatory syntax in human development | Nature 2026 | [GitHub](https://github.com/GreenleafLab/HDMA) |
| [iGOF-Perturb-seq](https://doi.org/10.1126/science.adw2156) — Mapping transcription factor functions in astrocytes using in vivo gain-of-function Perturb-seq | Science 2026 | 未核实公开代码 |
| [LINGER](https://doi.org/10.1038/s41587-024-02182-7) — Inferring gene regulatory networks from single-cell multiome data using atlas-scale external data | Nature Biotechnology 2024 | [GitHub](https://github.com/Durenlab/LINGER) |
| [Morpheus](https://doi.org/10.1038/s41551-025-01357-0) — Identifying perturbations that boost T-cell infiltration into tumours via counterfactual learning of their spatial proteomic profiles | Nature Biomedical Engineering 2025 | [GitHub](https://github.com/cellethology/morpheus-spatial) |
| [moscot](https://doi.org/10.1038/s41586-024-08453-2) — Mapping cells through time and space with moscot | Nature 2025 | [GitHub](https://github.com/theislab/moscot) · [reproducibility code](https://github.com/theislab/moscot-framework_reproducibility) |
| [Mouse prenatal time-lapse](https://doi.org/10.1038/s41586-024-07069-w) — A single-cell time-lapse of mouse prenatal development from gastrula to birth | Nature 2024 | [GitHub](https://github.com/ChengxiangQiu/JAX_code) |
| [MrVI](https://doi.org/10.1038/s41592-025-02808-x) — Deep generative modeling of sample-level heterogeneity in single-cell genomics | Nature Methods 2025 | [GitHub](https://github.com/YosefLab/mrvi) |
| [Multi-omics prediction benchmark](https://doi.org/10.1038/s41592-024-02429-w) — Benchmarking algorithms for single-cell multi-omics prediction and integration | Nature Methods 2024 | [GitHub](https://github.com/QuKunLab/MultiomeBenchmarking) |
| [Perturb-Multi](https://doi.org/10.1016/j.cell.2025.05.022) — Perturb-Multimodal: A platform for pooled genetic screens with imaging and sequencing in intact mammalian tissue | Cell 2025 | [GitHub](https://github.com/weallen/InVivoMultimodalPerturbation) · [dataset](https://huggingface.co/datasets/xingjiepan/PerturbMulti) |
| [PerturBase](https://doi.org/10.1093/nar/gkae858) — PerturBase: a comprehensive database for single-cell perturbation data analysis and visualization | Nucleic Acids Research 2024 | [GitHub](https://github.com/bm2-lab/PerturBase) · [database](http://www.perturbase.cn/) |
| [PerturbFate](https://doi.org/10.1038/s41586-026-10367-0) — Mapping convergent regulators of melanoma drug resistance by PerturbFate | Nature 2026 | [GitHub](https://github.com/JunyueCaoLab/PerturbFate) |
| [PINNACLE](https://doi.org/10.1038/s41592-024-02341-3) — Contextual AI models for single-cell protein biology | Nature Methods 2024 | [GitHub](https://github.com/mims-harvard/PINNACLE) |
| [Robin](https://doi.org/10.1038/s41586-026-10652-y) — A multi-agent system for automating scientific discovery | Nature 2026 | [GitHub](https://github.com/Future-House/robin) |
| [Spateo](https://doi.org/10.1016/j.cell.2024.10.011) — Spatiotemporal modeling of molecular holograms | Cell 2024 | [GitHub](https://github.com/aristoteleo/spateo-release) |
| [Spatial ageing clocks](https://doi.org/10.1038/s41586-024-08334-8) — Spatial transcriptomic clocks reveal cell proximity effects in brain ageing | Nature 2024 | [GitHub](https://github.com/sunericd/SpatialAgingClock) |
| [SpatialGlue](https://doi.org/10.1038/s41592-024-02316-4) — Deciphering spatial domains from spatial multi-omics with SpatialGlue | Nature Methods 2024 | [GitHub](https://github.com/JinmiaoChenLab/SpatialGlue) |
| [TF CRISPRa atlas](https://doi.org/10.1038/s41588-025-02284-1) — Comprehensive transcription factor perturbations recapitulate fibroblast transcriptional states | Nature Genetics 2025 | [GitHub](https://github.com/norman-lab-msk/TFs_CRISPRa) |
| [Virtual Biotech](https://doi.org/10.1126/science.aeg6779) — The Virtual Biotech: A multi-agent AI framework for therapeutic discovery and development | Science 2026 | [GitHub](https://github.com/harrisongzhang/TheVirtualBiotech) |
| [weMERFISH atlas](https://doi.org/10.1126/science.adt3439) — Whole-embryo spatial transcriptomics at subcellular resolution from gastrulation to organogenesis | Science 2026 | [GitHub](https://github.com/yinan-wan0/weMERFISH) |
| [MicroVQA](https://openaccess.thecvf.com/content/CVPR2025/html/Burgess_MicroVQA_A_Multimodal_Reasoning_Benchmark_for_Microscopy-Based_Scientific_Research_CVPR_2025_paper.html) — MicroVQA: A Multimodal Reasoning Benchmark for Microscopy-Based Scientific Research | CVPR 2025 | [GitHub](https://github.com/jmhb0/microvqa) · [dataset](https://huggingface.co/datasets/jmhb/microvqa) |
| [MINER](https://openaccess.thecvf.com/content/CVPR2025/html/Rao_Multi-modal_Contrastive_Learning_with_Negative_Sampling_Calibration_for_Phenotypic_Drug_CVPR_2025_paper.html) — Multi-modal Contrastive Learning with Negative Sampling Calibration for Phenotypic Drug Discovery | CVPR 2025 | 未核实公开代码 |
| [PixNet](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_From_Spots_to_Pixels_Dense_Spatial_Gene_Expression_Prediction_from_CVPR_2026_paper.html) — From Spots to Pixels: Dense Spatial Gene Expression Prediction from Histology Images | CVPR 2026 | 未核实公开代码 |
| [C3R](https://openaccess.thecvf.com/content/CVPR2026/html/Marikkar_Building_Robust_Vision_Encoders_for_Cross-Dataset_Evaluation_in_Immunofluorescent_Microscopy_CVPR_2026_paper.html) — Building Robust Vision Encoders for Cross-Dataset Evaluation in Immunofluorescent Microscopy | CVPR 2026 | 未核实公开代码 |
| [BiGMINT](https://openaccess.thecvf.com/content/CVPR2026/html/Pati_BiGMINT_Biologically-guided_Hierarchical_Multimodal_Integration_for_Modeling_Multiple_Compound_Activities_CVPR_2026_paper.html) — BiGMINT: Biologically-guided Hierarchical Multimodal Integration for Modeling Multiple Compound Activities in Drug Discovery | CVPR 2026 | 未核实公开代码 |
| [HINGE](https://openaccess.thecvf.com/content/CVPR2026/html/Fang_Adapting_a_Pre-trained_Single-Cell_Foundation_Model_to_Spatial_Gene_Expression_CVPR_2026_paper.html) — Adapting a Pre-trained Single-Cell Foundation Model to Spatial Gene Expression Generation from Histology Images | CVPR 2026 | [GitHub](https://github.com/donghaifang/HINGE) |
| [MCToGene](https://openaccess.thecvf.com/content/CVPR2026/html/Sun_Predicting_Spatial_Transcriptomics_from_Histology_Images_via_High-Order_Multi-Cell_Interaction_CVPR_2026_paper.html) — Predicting Spatial Transcriptomics from Histology Images via High-Order Multi-Cell Interaction Modeling | CVPR 2026 | 未核实公开代码 |
| [KERNEL](https://openaccess.thecvf.com/content/CVPR2026/html/Lin_Deciphering_Genotype-Phenotype_Mechanisms_from_High-Content_Profiling_via_Knowledge-Guided_Multi-modal_Graph_CVPR_2026_paper.html) — Deciphering Genotype-Phenotype Mechanisms from High-Content Profiling via Knowledge-Guided Multi-modal Graph Learning | CVPR 2026 | 未核实公开代码 |
| [SENA](https://iclr.cc/virtual/2025/poster/31089) — Interpretable Causal Representation Learning for Biological Data in the Pathway Space | ICLR 2025 | [GitHub](https://github.com/ML4BM-Lab/SENA) |
| [Stem](https://iclr.cc/virtual/2025/poster/30320) — Diffusion Generative Modeling for Spatially Resolved Gene Expression Inference from Histology Images | ICLR 2025 | [GitHub](https://github.com/SichenZhu/Stem) |
| [MCD](https://iclr.cc/virtual/2026/poster/10007005) — Controllable diffusion-based generation for multi-channel biological data | ICLR 2026 | [GitHub](https://github.com/tansey-lab/MCD) |
| [CLEF](https://iclr.cc/virtual/2026/poster/10008372) — Controllable Sequence Editing for Biological and Clinical Trajectories | ICLR 2026 | [GitHub](https://github.com/mims-harvard/CLEF) |
| [STAMP (spatial pathology)](https://iclr.cc/virtual/2026/poster/10006892) — Fusing Pixels and Genes: Spatially-Aware Learning in Computational Pathology | ICLR 2026 | [GitHub](https://github.com/Hanminghao/STAMP) |
| [HistoPrism](https://iclr.cc/virtual/2026/poster/10011361) — HistoPrism: Unlocking Functional Pathway Analysis from Pan-Cancer Histology via Gene Expression Prediction | ICLR 2026 | [GitHub](https://github.com/susuhu/HistoPrism) |
| [Count Bridges](https://iclr.cc/virtual/2026/poster/10011529) — Count Bridges enable Modeling and Deconvolving Transcriptomic Data | ICLR 2026 | [GitHub](https://github.com/njwfish/count_bridges) |
| [FlatVI](https://icml.cc/virtual/2025/poster/45983) — Enforcing Latent Euclidean Geometry in Single-Cell VAEs for Manifold Interpolation | ICML 2025 | [GitHub](https://github.com/theislab/FlatVI) |
| [STFlow](https://icml.cc/virtual/2025/poster/45412) — Scalable Generation of Spatial Transcriptomics from Histology Images via Whole-Slide Flow Matching | ICML 2025 | [GitHub](https://github.com/Graph-and-Geometric-Learning/STFlow) |
| [Wasserstein Flow Matching](https://icml.cc/virtual/2025/poster/45541) — Wasserstein Flow Matching: Generative Modeling Over Families of Distributions | ICML 2025 | [GitHub](https://github.com/WassersteinFlowMatching/WassersteinFlowMatching) |
| [sciLaMA](https://icml.cc/virtual/2025/poster/46669) — sciLaMA: A Single-Cell Representation Learning Framework to Leverage Prior Knowledge from Large Language Models | ICML 2025 | [GitHub](https://github.com/microsoft/sciLaMA) |
| [CellTreeQM](https://icml.cc/virtual/2025/poster/45677) — Reconstructing Cell Lineage Trees from Phenotypic Features with Metric Learning | ICML 2025 | [GitHub](https://github.com/kuang-da/CellTreeQM) |
| [Smooth Schrodinger Bridges](https://icml.cc/virtual/2025/poster/45838) — Trajectory Inference with Smooth Schrödinger Bridges | ICML 2025 | [GitHub](https://github.com/WanliHongC/Smooth_SB) |
| [HDTree](https://icml.cc/virtual/2026/poster/61839) — HDTree: Generative Modeling of Cellular Hierarchies for Robust Lineage Inference | ICML 2026 | [GitHub](https://github.com/zangzelin/code_HDTree_icml) |
| [FLAG](https://icml.cc/virtual/2026/poster/60603) — FLAG: Foundation model representation with Latent diffusion Alignment via Graph for spatial gene expression prediction | ICML 2026 | [GitHub](https://github.com/darkflash03/FLAG) |
| [SupGCL](https://icml.cc/virtual/2026/poster/66761) — Supervised Graph Contrastive Learning for Gene Regulatory Networks | ICML 2026 | [GitHub](https://github.com/shobioinfo/SupGCL) |
| [DC-W2S](https://icml.cc/virtual/2026/poster/64611) — DC-W2S: Dual-Consensus Weak-to-Strong Training for Reliable Process Reward Modeling in Biological Reasoning | ICML 2026 | 未核实公开代码 |
| [MMtSBM](https://icml.cc/virtual/2026/poster/64603) — Multi-marginal temporal Schrödinger Bridge Matching from unpaired data | ICML 2026 | [GitHub](https://github.com/tgravier/MMDSBM-pytorch) |
| [scDataset](https://icml.cc/virtual/2026/poster/64430) — scDataset: Scalable Data Loading for Deep Learning on Large-Scale Single-Cell Omics | ICML 2026 | [GitHub](https://github.com/scDataset/scDataset) |
| [3MSBM](https://neurips.cc/virtual/2025/poster/119319) — Momentum Multi-Marginal Schrödinger Bridge Matching | NeurIPS 2025 | [GitHub](https://github.com/panostheo98/3MSBM) |
| [STRank](https://neurips.cc/virtual/2025/poster/117549) — Learning Relative Gene Expression Trends from Pathology Images in Spatial Transcriptomics | NeurIPS 2025 | [GitHub](https://github.com/naivete5656/STRank) |
| [Bi2Former](https://neurips.cc/virtual/2025/poster/115647) — Learning Crossmodal Interaction Patterns via Attributed Bipartite Graphs for Single-Cell Omics | NeurIPS 2025 | [GitHub](https://github.com/wangxiaotang0906/Bi2Former) |
| [scMRDR](https://neurips.cc/virtual/2025/poster/115611) — scMRDR: A scalable and flexible framework for unpaired single-cell multi-omics data integration | NeurIPS 2025 | [GitHub](https://github.com/sjl-sjtu/scMRDR) |
| [mvOU-OTFM](https://neurips.cc/virtual/2025/poster/118530) — Learning non-equilibrium diffusions with Schrödinger bridges: from exactly solvable to simulation-free | NeurIPS 2025 | [GitHub](https://github.com/zsteve/nonequilibriumSBP) |
| [Wasserstein residuals (stitching)](https://neurips.cc/virtual/2026/poster/149651) — Wasserstein residuals: Learning Gradient Flows from Population Dynamics | NeurIPS 2026 | [GitHub](https://github.com/BasisResearch/wasserstein-residuals) |
| [SplineFlow](https://neurips.cc/virtual/2026/poster/152305) — SplineFlow: Flow Matching for Dynamical Systems with B-Spline Interpolants | NeurIPS 2026 | [GitHub](https://github.com/santanurathod/SplineFlow) |
| [scChord](https://icml.cc/virtual/2026/poster/62160) — scChord: A Probabilistic Manifold Rectification Framework for RNA-to-Protein Translation | ICML 2026 | [GitHub](https://github.com/Jave-Zhang/scChord) |
| [WLM (Wasserstein Lagrangian Mechanics)](https://icml.cc/virtual/2026/poster/64523) — A Call to Lagrangian Action: Learning Population Mechanics from Temporal Snapshots | ICML 2026 | [GitHub](https://github.com/guanton/WLM) |
| [FlowCloud](https://icml.cc/virtual/2026/poster/61921) — FlowCloud: Learning Continuous Spatiotemporal Dynamics from Unpaired Sparse Point Cloud Snapshots | ICML 2026 | [GitHub](https://github.com/yinboliu-git/FlowCloud) |
| [PACER](https://icml.cc/virtual/2026/poster/65660) — PACER: Acyclic Causal Discovery from Large-scale Interventional Data | ICML 2026 | [GitHub](https://github.com/mlbio-epfl/PACER) |
| [OTP-FM](https://icml.cc/virtual/2026/poster/62108) — Multimarginal flow matching with optimal transport potentials | ICML 2026 | [GitHub](https://github.com/Bexorg-Inc/OTP-FM) |
| [ALI-CFM](https://iclr.cc/virtual/2026/poster/10011048) — Multi-Marginal Flow Matching with Adversarially Learnt Interpolants | ICLR 2026 | [GitHub](https://github.com/mmacosha/adversarially-learned-interpolants) |
| [MMSFM](https://icml.cc/virtual/2025/poster/44861) — Multi-Marginal Stochastic Flow Matching for High-Dimensional Snapshot Data at Irregular Time Points | ICML 2025 | [GitHub](https://github.com/Shakeri-Lab/MMSFM) |
| [MMFM (time and conditions)](https://iclr.cc/virtual/2025/poster/28730) — Modeling Complex System Dynamics with Flow Matching Across Time and Conditions | ICLR 2025 | 未核实公开代码 |
| [scRegNet](https://doi.org/10.1093/bioinformatics/btaf217) — Prediction of gene regulatory connections with joint single-cell foundation models and graph-based learning | Bioinformatics 2025 | [GitHub](https://github.com/sindhura-cs/scRegNet) |
| [Marlene](https://doi.org/10.1093/bioinformatics/btaf210) — Recovering time-varying networks from single-cell data | Bioinformatics 2025 | [GitHub](https://github.com/euxhenh/Marlene) |
| [FateSens](https://doi.org/10.1093/bioinformatics/btag473) — Sensitivity analysis of cell fate trajectories from single-cell transcriptomics | Bioinformatics 2026 | [GitHub](https://github.com/sashittal-group/FateSens) |
| [spaVelo](https://doi.org/10.1093/bioinformatics/btag270) — A dependency-aware deep generative model for inferring RNA velocity from spatial transcriptomics | Bioinformatics 2026 | [GitHub](https://github.com/1062638515/spaVelo) |
| [ARCADIA](https://doi.org/10.1093/bioinformatics/btag454) — ARCADIA reveals spatially dependent transcriptional programs through integration of scRNA-seq and spatial proteomics | Bioinformatics 2026 | [GitHub](https://github.com/azizilab/ARCADIA_public) |
| [DRIFT (spatial diffusion)](https://doi.org/10.1093/bioinformatics/btag259) — Diffusion-based representation integration for foundation models improves spatial transcriptomics analysis | Bioinformatics 2026 | [GitHub](https://github.com/rsinghlab/DRIFT) |
| [CHMR](https://doi.org/10.1609/aaai.v40i1.37027) — Learning Cell-Aware Hierarchical Multi-Modal Representations for Robust Molecular Modeling | AAAI 2026 | [GitHub](https://github.com/limengran98/CHMR) |
| [CLM-Access](https://doi.org/10.1609/aaai.v40i1.37046) — CLM-Access: A Specialized Foundation Model for High-Dimensional Single-Cell ATAC-Seq Analysis | AAAI 2026 | [GitHub](https://github.com/HIM-AIM/CLM-Access) |
| [PanFoMa](https://doi.org/10.1609/aaai.v40i1.37008) — PanFoMa: A Lightweight Foundation Model and Benchmark for Pan-Cancer | AAAI 2026 | 未核实公开代码 |
| [GATTACA](https://doi.org/10.1609/aaai.v40i2.37055) — The GATTACA Framework: Graph Neural Network-Based Reinforcement Learning for Controlling Biological Networks | AAAI 2026 | [GitHub](https://github.com/andrzejmizera/gattaca) |
| [Gene Incremental Learning](https://doi.org/10.1609/aaai.v40i2.37062) — Gene Incremental Learning for Single-Cell Transcriptomics | AAAI 2026 | [GitHub](https://github.com/simpleshinobu/scbenchmark) |
| [GROVER](https://doi.org/10.1609/aaai.v40i2.37104) — GROVER: Graph-guided Representation of Omics and Vision with Expert Regulation for Adaptive Spatial Multi-omics Fusion | AAAI 2026 | [GitHub](https://github.com/Xubin-s-Lab/GROVER) |
| [OrgaCast](https://doi.org/10.1609/aaai.v40i6.42405) — OrgaCast: A Trustworthy Spatiotemporal Diffusion Model for Fluorescence Organoid Forecasting | AAAI 2026 | [GitHub](https://github.com/gdw00/OrgaCast-Code) |
| [PRAGA](https://doi.org/10.1609/aaai.v39i1.32010) — PRAGA: Prototype-aware Graph Adaptive Aggregation for Spatial Multi-modal Omics Analysis | AAAI 2025 | [GitHub](https://github.com/Xubin-s-Lab/PRAGA) |
| [Simple benchmark for single-cell transcriptomics](https://doi.org/10.1609/aaai.v39i1.32049) — A Simple and Comprehensive Benchmark for Single-Cell Transcriptomics | AAAI 2025 | [GitHub](https://github.com/simpleshinobu/scbenchmark) |
| [Concord (KDD 2026)](https://doi.org/10.1145/3770855.3818842) — Concord: Building Consensus Representations for Single Cells with Collaborative Random Projection | KDD 2026 | [GitHub](https://github.com/Catchxu/Concord) |
| [MetaVelo](https://doi.org/10.1145/3711896.3737000) — Identifying Combinatorial Regulatory Genes for Cell Fate Decision via Reparameterizable Subset Explanations | KDD 2025 | [GitHub](https://github.com/aicb-ZhangLabs/MetaVelo) |
| [GEARS-Spatial](https://doi.org/10.1145/3770855.3818141) — Geometry-First Generative Spatial Single-Cell Reconstruction | KDD 2026 | [GitHub](https://github.com/ehtesam3154/GEARS) |
| [scMultiCRL](https://doi.org/10.1145/3770855.3818884) — Hierarchical Causal Model for Multimodal Single-cell Data Integration and Prediction | KDD 2026 | [GitHub](https://github.com/fdu-wangfeilab/scMultiCRL) |
| [scCotag](https://doi.org/10.1145/3770855.3818921) — scCotag: Prior-Informed Co-Optimal Transport for Robust Single-Cell Multi-Omics Integration | KDD 2026 | [GitHub](https://github.com/YangLi122/scCotag) |
| [EpiAwareNet](https://doi.org/10.1145/3770855.3818945) — Prior-Guided Multi-Omic Transformers for Single-Cell Gene Regulatory Network Inference | KDD 2026 | [GitHub](https://github.com/tianyang-x/EpiAwareNet_pub) |
| [scConCRL](https://www.ijcai.org/proceedings/2025/822) — Conditional Causal Representation Learning for Heterogeneous Single-cell RNA Data Integration and Prediction | IJCAI 2025 | [GitHub](https://github.com/fdu-wangfeilab/scConCRL) |
| [scFeatureLens](https://proceedings.mlr.press/v311/schuster25a.html) — Can sparse autoencoders make sense of gene expression latent variable models? | MLCB 2025 | [GitHub](https://github.com/viktoriaschuster/sc_mechinterp) |
| [STAGED](https://proceedings.mlr.press/v311/rocha25a.html) — STAGED: A Multi-Agent Neural Network for Learning Cellular Interaction Dynamics | MLCB 2025 | 未核实公开代码 |
| [Survey of foundation language models for single-cell biology](https://aclanthology.org/2025.acl-long.26/) — A Survey on Foundation Language Models for Single-cell Biology | ACL 2025 | 未核实公开代码 |
| [GRNFormer](https://aclanthology.org/2025.findings-acl.196/) — GRNFormer: A Biologically-Guided Framework for Integrating Gene Regulatory Networks into RNA Foundation Models | ACL Findings 2025 | 未核实公开代码 |
| [Spatial2Sentence](https://aclanthology.org/2025.findings-acl.685/) — Spatial Coordinates as a Cell Language: A Multi-Sentence Framework for Imaging Mass Cytometry Analysis | ACL Findings 2025 | [GitHub](https://github.com/UNITES-Lab/Spatial2Sentence) |
| [Active timepoint selection](https://icml.cc/virtual/2026/poster/63179) — Active Timepoint Selection for Learning Measure-Valued Trajectories | ICML 2026 | [GitHub](https://github.com/nicolashuynh/active_wass) |
| [Variational causal inference (VCI)](https://iclr.cc/virtual/2025/poster/28343) — Counterfactual Generative Modeling with Variational Causal Inference | ICLR 2025 | [GitHub](https://github.com/yulun-rayn/variational-causal-inference) |
| [HM-OT](https://doi.org/10.1007/978-3-031-90252-9_41) — Learning Latent Trajectories in Developmental Time Series with Hidden-Markov Optimal Transport | RECOMB 2025 | [GitHub](https://github.com/raphael-group/HM-OT) |
| [Steamboat](https://doi.org/10.1007/978-3-031-90252-9_55) — Steamboat: Attention-Based Multiscale Delineation of Cellular Interactions in Tissues | RECOMB 2025 | [GitHub](https://github.com/ma-compbio-lab/Steamboat) |
| [PoE-VAE](https://doi.org/10.1007/978-3-031-90252-9_36) — Integration and Querying of Multimodal Single-Cell Data with PoE-VAE | RECOMB 2025 | 未核实公开代码 |
| [CycleGRN](https://recomb.org/recomb2026/accepted_papers.html) — CycleGRN: Inferring Gene Regulatory Networks from Cyclic Flow Dynamics in Single-Cell RNA-seq | RECOMB 2026 | [GitHub](https://github.com/WenjunZHAOwO/CycleGRN) |
| [GeoAdvAE](https://recomb.org/recomb2026/accepted_papers.html) — Integrating morphology and gene expression in unpaired single-cell data using GeoAdvAE | RECOMB 2026 | [GitHub](https://github.com/turbodu222/GeoAdVAE) |
| [LineageMap](https://recomb.org/recomb2026/accepted_papers.html) — Integrative Inference of Spatially Informed Cell Lineage Trees using LineageMap | RECOMB 2026 | [GitHub](https://github.com/ZhangLabGT/LineageMap) |
| [Cilantro-sl](https://recomb.org/recomb2026/accepted_papers.html) — Uncertainty-aware synthetic lethality prediction with pretrained foundation models | RECOMB 2026 | 未核实公开代码 |
| [AAV in vivo Perturb-seq](https://doi.org/10.1016/j.cell.2024.04.050) — Massively parallel in vivo Perturb-seq reveals cell-type-specific transcriptional networks in cortical development | Cell 2024 | [GitHub](https://github.com/jinlabneurogenomics/aavperturbseq) |
| [Activated Cell Painting](https://doi.org/10.1038/s41467-026-76252-6) — Cell Painting in activated cells illuminates phenotypic dark space and drug mechanisms of action | Nature Communications 2026 | [GitHub](https://github.com/LokeyLab/HistDiff_standalone) · [quality-control code](https://doi.org/10.5281/zenodo.19410518) |
| [Anomaly profiling](https://doi.org/10.1016/j.cels.2025.101429) — Anomaly detection for high-content image-based phenotypic cell profiling | Cell Systems 2025 | [GitHub](https://github.com/zaritskylab/AnomalyDetectionScreening) |
| [APOLLO](https://doi.org/10.1038/s43588-025-00948-w) — Partially shared multi-modal embedding learns holistic representation of cell state | Nature Computational Science 2026 | [GitHub](https://github.com/uhlerlab/APOLLO) |
| [AutoBA](https://doi.org/10.1002/advs.202407094) — An AI Agent for Fully Automated Multi‐Omic Analyses | Advanced Science 2024 | [GitHub](https://github.com/JoshuaChou2018/AutoBA) |
| [BioLLM](https://doi.org/10.1016/j.patter.2025.101326) — BioLLM: A standardized framework for integrating and benchmarking single-cell foundation models | Patterns 2025 | [GitHub](https://github.com/BGIResearch/BioLLM) |
| [BioMaster](https://doi.org/10.1016/j.patter.2026.101611) — BioMaster: Multi-agent system for automated bioinformatics analysis workflow | Patterns 2026 | [GitHub](https://github.com/ai4nucleome/BioMaster) |
| [BioMedAgent](https://doi.org/10.1038/s41551-026-01634-6) — Empowering AI data scientists using a multi-agent LLM framework with self-evolving capabilities for autonomous, tool-aware biomedical data analyses | Nature Biomedical Engineering 2026 | [GitHub](https://github.com/BOBQWERA/BioMedAgent) |
| [Brieflow](https://doi.org/10.1038/s41467-026-73643-7) — Brieflow: an integrated computational pipeline for high-throughput analysis of optical pooled screening data | Nature Communications 2026 | [GitHub](https://github.com/cheeseman-lab/brieflow) |
| [Cardiopedia-Ligand](https://doi.org/10.1016/j.stem.2026.07.004) — Cardiopedia-Ligand: A ligand-receptor perturbation atlas of human cardiac organoid function and transcriptional state | Cell Stem Cell 2026 | 未核实公开代码 |
| [Cell Painting Gallery](https://doi.org/10.1038/s41592-024-02399-z) — Cell Painting Gallery: an open resource for image-based profiling | Nature Methods 2024 | [GitHub](https://github.com/broadinstitute/cellpainting-gallery) |
| [CellAgentChat](https://doi.org/10.1101/gr.279771.124) — Harnessing agent-based frameworks in CellAgentChat to unravel cell–cell interactions from single-cell and spatial transcriptomics | Genome Research 2025 | [GitHub](https://github.com/mcgilldinglab/CellAgentChat) |
| [CellNEST](https://doi.org/10.1038/s41592-025-02721-3) — CellNEST reveals cell–cell relay networks using attention mechanisms on spatial transcriptomics | Nature Methods 2025 | [GitHub](https://github.com/schwartzlab-methods/CellNEST) |
| [Cisformer](https://doi.org/10.1186/s13059-025-03823-z) — Cisformer: a scalable cross-modality generation framework for decoding transcriptional regulation at single-cell resolution | Genome Biology 2025 | [GitHub](https://github.com/wanglabtongji/Cisformer) |
| [CREsted](https://doi.org/10.1038/s41592-026-03057-2) — CREsted: modeling genomic and synthetic cell-type-specific enhancers across tissues and species | Nature Methods 2026 | [GitHub](https://github.com/aertslab/CREsted) |
| [Cytoland](https://doi.org/10.1038/s42256-025-01046-2) — Robust virtual staining of landmark organelles with Cytoland | Nature Machine Intelligence 2025 | [GitHub](https://github.com/Biohub/VisCy) |
| [CytoSummaryNet](https://doi.org/10.1371/journal.pcbi.1012547) — Capturing cell heterogeneity in representations of cell populations for image-based profiling using contrastive learning | PLOS Computational Biology 2024 | [GitHub](https://github.com/carpenter-singh-lab/2024_vanDijk_PLoS_CytoSummaryNet) |
| [Deep-Phase](https://doi.org/10.1016/j.cell.2026.05.010) — Deep learning of functional perturbations from condensate morphology | Cell 2026 | [GitHub](https://github.com/SoftLivingMatter/Deep-Phase) |
| [DeepDive](https://doi.org/10.1016/j.patter.2026.101589) — Disentangling covariate effects on single-cell-resolved epigenomes with DeepDive | Patterns 2026 | [GitHub](https://github.com/madsen-lab/DeepDive) |
| [DeST-OT](https://doi.org/10.1016/j.cels.2024.12.001) — DeST-OT: Alignment of spatiotemporal transcriptomics data | Cell Systems 2025 | [GitHub](https://github.com/raphael-group/DeST_OT) |
| [DGAT](https://doi.org/10.1038/s41467-026-73114-z) — DGAT: a dual-graph attention network for inferring spatial protein landscapes from transcriptomics | Nature Communications 2026 | [GitHub](https://github.com/osmanbeyoglulab/DGAT) |
| [EpiBERT](https://doi.org/10.1016/j.xgen.2025.100762) — A multi-modal transformer for cell type-agnostic regulatory predictions | Cell Genomics 2025 | [GitHub](https://github.com/naumanjaved/EpiBERT) |
| [EpiGePT](https://doi.org/10.1186/s13059-024-03449-7) — EpiGePT: a pretrained transformer-based language model for context-specific human epigenomics | Genome Biology 2024 | [GitHub](https://github.com/ZjGaothu/EpiGePT) |
| [FineST](https://doi.org/10.1038/s41467-026-70528-7) — FineST: contrastive learning integrates histology and spatial transcriptomics for nuclei-resolved ligand-receptor analysis | Nature Communications 2026 | [GitHub](https://github.com/StatBiomed/FineST) |
| [FlowSig](https://doi.org/10.1038/s41592-024-02380-w) — Inferring pattern-driving intercellular flows from single-cell and spatial transcriptomics | Nature Methods 2024 | [GitHub](https://github.com/axelalmet/flowsig) |
| [FmH2ST](https://doi.org/10.1093/nar/gkaf865) — FmH2ST: foundation model-based spatial transcriptomics generation from histological images | Nucleic Acids Research 2025 | [GitHub](https://github.com/Lrh-Evo/FmH2ST) · [project page](https://www.sdu-idea.cn/codes.php?name=FmH2ST) |
| [Generative cell dynamics review](https://doi.org/10.1038/s42003-026-09758-w) — Generative models of cell dynamics: from Neural ODEs to flow matching | Communications Biology 2026 | 未核实公开代码 |
| [GenOT](https://doi.org/10.1186/s13059-026-04166-z) — GenOT: generative optimal transport enables spatiotemporal interpolation and generation in cross-platform spatial transcriptomics | Genome Biology 2026 | [GitHub](https://github.com/wrab12/GenOT) |
| [H&E-to-ST benchmark](https://doi.org/10.1038/s41467-025-56618-y) — Benchmarking the translational potential of spatial gene expression prediction from histology | Nature Communications 2025 | [GitHub](https://github.com/SydneyBioX/HEtoSGEBench) |
| [HESpotEx](https://doi.org/10.1038/s43588-026-00992-0) — HESpotEx: a dual-stream deep learning framework for spot-level gene expression prediction from histological images | Nature Computational Science 2026 | [GitHub](https://github.com/wwYinYin/HESpotEx) |
| [HistoPlexer](https://doi.org/10.1038/s42256-025-01074-y) — Histopathology-based protein multiplex generation using deep learning | Nature Machine Intelligence 2025 | [GitHub](https://github.com/ratschlab/HistoPlexer) |
| [Human-scATAC-Corpus](https://doi.org/10.1093/nar/gkaf1216) — Human-scATAC-Corpus: a comprehensive database of scATAC-seq data | Nucleic Acids Research 2025 | [GitHub](https://github.com/xy-chen16/Human-scATAC-Corpus) · [database](https://health.tsinghua.edu.cn/human-scatac-corpus/) |
| [Image-based profiling review](https://doi.org/10.1038/s44320-026-00197-7) — Progress and new challenges in image-based profiling | Molecular Systems Biology 2026 | 未核实公开代码 |
| [iStar](https://doi.org/10.1038/s41587-023-02019-9) — Inferring super-resolution tissue architecture by integrating spatial transcriptomics with histology | Nature Biotechnology 2024 | [GitHub](https://github.com/daviddaiweizhang/istar) |
| [LIANA+](https://doi.org/10.1038/s41556-024-01469-w) — LIANA+ provides an all-in-one framework for cell–cell communication inference | Nature Cell Biology 2024 | [GitHub](https://github.com/scverse/liana) |
| [LLM gene-set evaluation](https://doi.org/10.1038/s41592-024-02525-x) — Evaluation of large language models for discovery of gene set function | Nature Methods 2024 | [GitHub](https://github.com/idekerlab/llm_evaluation_for_gene_set_interpretation) |
| [MICON](https://doi.org/10.1371/journal.pcbi.1014483) — Integrating chemical structures as treatments improves representations of microscopy images for morphological profiling | PLOS Computational Biology 2026 | [GitHub](https://github.com/microsoft/MICON) |
| [MIDAS](https://doi.org/10.1038/s41587-023-02040-y) — Mosaic integration and knowledge transfer of single-cell multimodal data with MIDAS | Nature Biotechnology 2024 | [GitHub](https://github.com/labomics/midas) |
| [MIGA](https://doi.org/10.1002/advs.202404845) — Cross‐Modal Graph Contrastive Learning with Cellular Images | Advanced Science 2024 | [GitHub](https://github.com/prokia/MIGA) |
| [MISO](https://doi.org/10.1038/s41592-024-02574-2) — Resolving tissue complexity by multimodal spatial omics modeling with MISO | Nature Methods 2025 | [GitHub](https://github.com/kpcoleman/miso) |
| [MorphoMIL](https://doi.org/10.1016/j.cels.2025.101229) — Geometric deep learning and multiple-instance learning for 3D cell-shape profiling | Cell Systems 2025 | 未核实公开代码 |
| [MultiGATE](https://doi.org/10.1038/s41467-025-63418-x) — MultiGATE: integrative analysis and regulatory inference in spatial multi-omics data via graph representation learning | Nature Communications 2025 | [GitHub](https://github.com/cuhklinlab/MultiGATE) |
| [Multimodal integration benchmark](https://doi.org/10.1038/s41592-025-02737-9) — Benchmarking single-cell multi-modal data integrations | Nature Methods 2025 | [GitHub](https://github.com/bm2-lab/SCMMI_Benchmark) |
| [Multiome Perturb-seq](https://doi.org/10.1016/j.cels.2024.12.002) — Multiome Perturb-seq unlocks scalable discovery of integrated perturbation effects on the transcriptome and epigenome | Cell Systems 2024 | [代码](https://doi.org/10.5281/zenodo.14217682) |
| [MultiPerturb-seq](https://doi.org/10.1038/s41587-024-02475-x) — Pooled CRISPR screens with joint single-nucleus chromatin accessibility and transcriptome profiling | Nature Biotechnology 2024 | 未核实公开代码 |
| [MultiSP](https://doi.org/10.1016/j.xgen.2026.101141) — MultiSP deciphers tissue structure and multicellular communication from spatial multi-omics data | Cell Genomics 2026 | [GitHub](https://github.com/jinworks/MultiSP) |
| [NicheTrans](https://doi.org/10.1038/s41592-026-03153-3) — NicheTrans: spatial-aware cross-omics translation | Nature Methods 2026 | [GitHub](https://github.com/YSTLab/NicheTrans) |
| [NiCo](https://doi.org/10.1038/s41467-024-54973-w) — NiCo identifies extrinsic drivers of cell state modulation by niche covariation analysis | Nature Communications 2024 | [GitHub](https://github.com/ankitbioinfo/nico_tutorial) · [code archive](https://doi.org/10.5281/zenodo.13902981) |
| [NuSPIRe](https://doi.org/10.1186/s13059-026-03987-2) — Self-supervised pretraining with NuSPIRe unlocks nuclear morphology-driven insights in spatial omics | Genome Biology 2026 | [GitHub](https://github.com/lee99118/NuSPIRe) |
| [NvwaCE](https://doi.org/10.1016/j.cell.2025.06.020) — Modeling the vertebrate regulatory sequence landscape by UUATAC-seq and deep learning | Cell 2025 | [GitHub](https://github.com/ehcilc23/UUATAC) |
| [Organoid secretome dictionary](https://doi.org/10.1038/s41467-025-68247-6) — Dictionary of human intestinal organoid responses to secreted niche factors at single cell resolution | Nature Communications 2026 | [GitHub](https://github.com/Genentech/secretome_dictionary) |
| [Paper2Agent](https://doi.org/10.1038/s41586-026-11044-y) — Reimagining research papers as interactive and reliable AI agents | Nature 2026 | [GitHub](https://github.com/jmiao24/Paper2Agent) |
| [Path2Space](https://doi.org/10.1016/j.cell.2026.04.023) — AI-predicted spatial transcriptomics unlocks breast cancer biomarkers from pathology | Cell 2026 | [GitHub](https://github.com/eldadshulman/path2space-companion) |
| [Perturb-DBiT](https://doi.org/10.1038/s41587-026-03127-y) — Large-scale, spatially resolved panoramic CRISPR screening in native tissue environments using Perturb-DBiT | Nature Biotechnology 2026 | [GitHub](https://github.com/abaysoy/Perturb_DBiT) |
| [Perturb-multiome](https://doi.org/10.1126/science.ads7951) — Transcription factor networks disproportionately enrich for heritability of blood cell phenotypes | Science 2025 | [GitHub](https://github.com/sankaranlab/perturb_multiome) |
| [PerturbAtlas](https://doi.org/10.1093/nar/gkae851) — PerturbAtlas: a comprehensive atlas of public genetic perturbation bulk RNA-seq datasets | Nucleic Acids Research 2024 | [GitHub](https://github.com/ygidtu/perturb_processing) · [database](https://perturbatlas.kratoss.site) |
| [PerturbDB](https://doi.org/10.1093/nar/gkae777) — PerturbDB for unraveling gene functions and regulatory networks | Nucleic Acids Research 2024 | [GitHub](https://github.com/sysyangb/PerturbDB) |
| [Point-cloud 3D structures](https://doi.org/10.1038/s41592-025-02729-9) — Interpretable representation learning for 3D multi-piece intracellular structures using point clouds | Nature Methods 2025 | [GitHub](https://github.com/AllenCell/benchmarking_representations) |
| [Protein imputation benchmark](https://doi.org/10.1186/s13059-025-03514-9) — Benchmarking single-cell cross-omics imputation methods for surface protein expression | Genome Biology 2025 | 未核实公开代码 |
| [Pycytominer](https://doi.org/10.1038/s41592-025-02611-8) — Reproducible image-based profiling with Pycytominer | Nature Methods 2025 | [GitHub](https://github.com/cytomining/pycytominer) |
| [Regulators to programs to traits](https://doi.org/10.1038/s41586-025-09866-3) — Causal modelling of gene effects from regulators to programs to traits | Nature 2025 | [代码](https://doi.org/10.5281/zenodo.14751877) |
| [ROSIE](https://doi.org/10.1038/s41467-025-62346-0) — ROSIE: AI generation of multiplex immunofluorescence staining from histopathology images | Nature Communications 2025 | [代码](https://gitlab.com/enable-medicine-public/rosie) |
| [scButterfly](https://doi.org/10.1038/s41467-024-47418-x) — scButterfly: a versatile single-cell cross-modality translation method via dual-aligned variational autoencoders | Nature Communications 2024 | [GitHub](https://github.com/BioX-NKU/scButterfly) |
| [scCross](https://doi.org/10.1186/s13059-024-03338-z) — scCross: a deep generative model for unifying single-cell multi-omics with seamless integration, cross-modal generation, and in silico exploration | Genome Biology 2024 | [GitHub](https://github.com/mcgilldinglab/scCross) |
| [scE2G](https://doi.org/10.1038/s41588-026-02695-8) — Mapping enhancer–gene regulatory interactions from single-cell data | Nature Genetics 2026 | [GitHub](https://github.com/EngreitzLab/scE2G) |
| [sCellST](https://doi.org/10.1038/s41467-025-67965-1) — sCellST predicts single-cell gene expression from H& E images | Nature Communications 2026 | [GitHub](https://github.com/sysbio-curie/sCellST) |
| [scMagnify](https://doi.org/10.1038/s41467-026-78441-9) — Decomposing multi-scale dynamic regulation from single-cell multiomics with scMagnify | Nature Communications 2026 | [GitHub](https://github.com/LiHongCSBLab/scMagnify) |
| [scmFormer](https://doi.org/10.1002/advs.202307835) — scmFormer Integrates Large‐Scale Single‐Cell Proteomics and Transcriptomics Data by Multi‐Task Transformer | Advanced Science 2024 | [GitHub](https://github.com/zhanglab-wbgcas/scmFormer) |
| [scMultiSim](https://doi.org/10.1038/s41592-025-02651-0) — scMultiSim: simulation of single-cell multi-omics and spatial data guided by gene regulatory networks and cell–cell interactions | Nature Methods 2025 | [GitHub](https://github.com/ZhangLabGT/scMultiSim) |
| [scNODE](https://doi.org/10.1093/bioinformatics/btae393) — scNODE : generative model for temporal single cell transcriptomic data prediction | Bioinformatics 2024 | [GitHub](https://github.com/rsinghlab/scNODE) |
| [scPEFT](https://doi.org/10.1038/s42256-025-01170-z) — Harnessing the power of single-cell large language models with parameter-efficient fine-tuning using scPEFT | Nature Machine Intelligence 2025 | [GitHub](https://github.com/coffee19850519/scPEFT_reproduction) · [related code](https://github.com/SELECT-FROM/scPEFT) |
| [SecAct](https://doi.org/10.1038/s41592-026-03172-0) — Inference of secreted protein signaling activities in intercellular communication | Nature Methods 2026 | [GitHub](https://github.com/data2intelligence/SecAct) |
| [seq2PRINT](https://doi.org/10.1038/s41586-024-08443-4) — Multiscale footprints reveal the organization of cis-regulatory elements | Nature 2025 | [GitHub](https://github.com/buenrostrolab/scPrinter) |
| [SIMVI](https://doi.org/10.1038/s41467-025-58089-7) — SIMVI disentangles intrinsic and spatial-induced cellular states in spatial omics data | Nature Communications 2025 | [GitHub](https://github.com/KlugerLab/SIMVI) |
| [SOCS](https://doi.org/10.1038/s41467-026-74927-8) — Accurate trajectory inference in time-series spatial transcriptomics with structurally-constrained optimal transport | Nature Communications 2026 | [GitHub](https://github.com/algo-bio-lab/SOCS) |
| [Spacia](https://doi.org/10.1038/s41592-024-02408-1) — Mapping cellular interactions from spatially resolved transcriptomics data | Nature Methods 2024 | [GitHub](https://github.com/yunguan-wang/Spacia) |
| [Spatial CCI benchmark](https://doi.org/10.1186/s13059-026-04063-5) — Benchmarking tools for deciphering cellular crosstalk in spatially-resolved transcriptomics | Genome Biology 2026 | 未核实公开代码 |
| [SpatialEx](https://doi.org/10.1038/s41592-025-02926-6) — High-parameter spatial multi-omics through histology-anchored integration | Nature Methods 2025 | [GitHub](https://github.com/KEAML-JLU/SpatialEx) |
| [spaVAE](https://doi.org/10.1038/s41592-024-02257-y) — Dependency-aware deep generative models for multitasking analysis of spatial omics data | Nature Methods 2024 | [GitHub](https://github.com/ttgump/spaVAE) |
| [SPIDER](https://doi.org/10.1016/j.cels.2024.08.006) — Imputing abundance of over 2,500 surface proteins from single-cell transcriptomes with context-agnostic zero-shot deep ensembles | Cell Systems 2024 | [GitHub](https://github.com/Bin-Chen-Lab/spider) |
| [STADiffuser](https://doi.org/10.1038/s41467-026-76829-1) — STADiffuser: high-fidelity simulation and full-view 3D modeling of spatial transcriptomics | Nature Communications 2026 | [GitHub](https://github.com/zhanglabtools/STADiffuser) |
| [STimage-1K4M](https://proceedings.neurips.cc/paper_files/paper/2024/hash/3ef2b740cb22dcce67c20989cb3d3fce-Abstract-Datasets_and_Benchmarks_Track.html) — STimage-1K4M: A histopathology image-gene expression dataset for spatial transcriptomics | NeurIPS 2024 | [GitHub](https://github.com/JiawenChenn/STimage-1K4M) · [dataset](https://huggingface.co/datasets/jiawennnn/STimage-1K4M) |
| [stPainter](https://doi.org/10.1038/s41467-026-76552-x) — Enhancing pan-cancer spatial transcriptomics at single-cell resolution with stPainter | Nature Communications 2026 | [GitHub](https://github.com/yyh030806/stPainter) |
| [SWITCH](https://doi.org/10.1038/s43588-025-00891-w) — Integrative deep learning of spatial multi-omics with SWITCH | Nature Computational Science 2025 | [GitHub](https://github.com/zzli123/SWITCH) |
| [TopoVelo](https://doi.org/10.1038/s41587-025-02688-8) — Topological velocity inference from spatial transcriptomic data | Nature Biotechnology 2025 | [GitHub](https://github.com/welch-lab/TopoVelo) |
| [TRIPLEX](https://openaccess.thecvf.com/content/CVPR2024/html/Chung_Accurate_Spatial_Gene_Expression_Prediction_by_Integrating_Multi-Resolution_Features_CVPR_2024_paper.html) — Accurate Spatial Gene Expression Prediction by Integrating Multi-Resolution Features | CVPR 2024 | [GitHub](https://github.com/NEXGEM/TRIPLEX) |
| [Worm Perturb-Seq](https://doi.org/10.1038/s41467-025-60154-0) — Worm Perturb-Seq: massively parallel whole-animal RNAi and RNA-seq | Nature Communications 2025 | [GitHub](https://github.com/XuhangLi/WPS) |
| [XChrom](https://doi.org/10.1002/advs.78456) — XChrom: A Cross‐Cell Chromatin Accessibility Prediction Model Integrating Genomic Sequence and Cellular Context | Advanced Science 2026 | [GitHub](https://github.com/Miaoyuanyuan777/XChrom) |
| [Zebrahub](https://doi.org/10.1016/j.cell.2024.09.047) — A multimodal zebrafish developmental atlas reveals the state-transition dynamics of late-vertebrate pluripotent axial progenitors | Cell 2024 | [GitHub](https://github.com/czbiohub-sf/zebrahub_analysis) |

### 预印本（未经同行评审）（33）

| 论文 | 期刊/来源 | 代码与资源 |
| --- | --- | --- |
| [4D-CARDIOSPACE](https://doi.org/10.64898/2026.12.10.773117) — 4D Spatiotemporal Multiomic Analyses Reveal Morphogenetic Mechanisms Forming the Early Mammalian Heart | bioRxiv 2026 | 未核实公开代码 |
| [Devo](https://doi.org/10.64898/2026.12.13.773672) — Devo: A spatiotemporal world model of cell state across development and disease | bioRxiv 2026 | [GitHub](https://github.com/siyuh/Devo) · [Arc Institute post](https://arcinstitute.org/news/devo) · [reproduction pipelines](https://github.com/zhoujt1994/devo_paper) |
| [HiGPA](https://doi.org/10.64898/2026.12.07.771289) — A genome-scale siRNA perturbation atlas mapped by HiMAP-seq | bioRxiv 2026 | [GitHub](https://github.com/Wang-lab302/HiGPA) |
| [OPS multimodal atlas](https://doi.org/10.64898/2026.06.01.728087) — A multimodal perturbation atlas defines the phenotypic resolution of cellular morphology | bioRxiv 2026 | [GitHub](https://github.com/czbiohub-sf/ops-paper-analysis) |
| [PertFormer](https://doi.org/10.1101/2024.12.19.629561) — Multimodal foundation model predicts zero-shot functional perturbations and cell fate dynamics | bioRxiv 2024 | [GitHub](https://github.com/alibaba/damo-pertformer) |
| [ReconEval](https://doi.org/10.64898/2026.06.15.731445) — Benchmarking gene expression reconstruction from single-cell latent representations | bioRxiv 2026 | [GitHub](https://github.com/theislab/ReconEval) |
| [SpatialProp](https://doi.org/10.64898/2025.11.30.691355) — SpatialProp: tissue perturbation modeling with spatially resolved single-cell transcriptomics | bioRxiv 2025 | [GitHub](https://github.com/abuendia/spatial-prop) |
| [X-Cell](https://doi.org/10.64898/2026.03.18.712807) — X-Cell: Scaling Causal Perturbation Prediction Across Diverse Cellular Contexts via Diffusion Language Models | bioRxiv 2026 | [GitHub](https://github.com/Xaira-Therapeutics/X-Cell) · [project](https://xaira-therapeutics.github.io/X-Cell) |
| [SPORE](https://arxiv.org/abs/2612.34783) — SPORE: Semantic-Aware Global Post-Training for Reusable Single-Cell Representations | arXiv 2026 | [GitHub](https://github.com/ZhuLab-Fudan/SPORE) |
| [SpatialBench](https://arxiv.org/abs/2512.21907) — SpatialBench: Can Agents Analyze Real-World Spatial Biology Data? | arXiv 2025 | [GitHub](https://github.com/latchbio/spatialbench) |
| [AIDO.Tissue](https://doi.org/10.1101/2025.07.04.663102) — AIDO.Tissue: Spatial Cell-Guided Pretraining for Scalable Spatial Transcriptomics Foundation Model | bioRxiv 2025 | [GitHub](https://github.com/genbio-ai/ModelGenerator) |
| [Autism CRISPRi atlas](https://doi.org/10.64898/2026.09.02.748925) — Systematic CRISPRi perturbation of 1,408 autism risk genes maps multilevel transcriptional convergence in human cortical neurons | bioRxiv 2026 | 未核实公开代码 |
| [BioML-bench](https://doi.org/10.1101/2025.09.01.673319) — BioML-bench: Evaluation of AI Agents for End-to-End Biomedical ML | bioRxiv 2025 | [GitHub](https://github.com/science-machine/biomlbench) |
| [CompBioBench](https://doi.org/10.64898/2026.04.06.716850) — Agentic systems are adept at solving well-scoped, verifiable problems in computational biology | bioRxiv 2026 | [GitHub](https://github.com/Genentech/compbiobench-runner) · [dataset](https://huggingface.co/collections/Genentech/compbiobench-v1) |
| [DynaCLR](https://arxiv.org/abs/2410.11281) — DynaCLR: Contrastive Learning of Cellular Dynamics with Temporal Regularization | arXiv 2024 | [GitHub](https://github.com/Biohub/VisCy) |
| [EpiFoundation](https://doi.org/10.1101/2025.02.05.636688) — EpiFoundation: A Foundation Model for Single-Cell ATAC-seq via Peak-to-Gene Alignment | bioRxiv 2025 | [GitHub](https://github.com/UCSC-VLAA/EpiFoundation) |
| [H2O](https://doi.org/10.64898/2026.04.21.717342) — H2O: A Foundation Model Bridging Histopathology to Spatial Multi-Omics Profiling | bioRxiv 2026 | [GitHub](https://github.com/TencentAILabHealthcare/H2O) |
| [M3A](https://doi.org/10.64898/2026.06.04.729919) — Evaluating agentic AI for biological discovery in autonomous and copilot settings | bioRxiv 2026 | [GitHub](https://github.com/vanallenlab/agentic-ai-codebase) |
| [MERFISH pooled screen](https://doi.org/10.64898/2026.10.06.756924) — MERFISH-based pooled genetic screening reveals cell non-autonomous phenotypes in intact tissue | bioRxiv 2026 | 未核实公开代码 |
| [MorphCell](https://doi.org/10.64898/2026.09.17.752374) — MorphCell learns interpretable shape representations of 3D cellular morphology | bioRxiv 2026 | [GitHub](https://github.com/Visytudz/MorphCell) |
| [Navigo](https://doi.org/10.64898/2026.06.18.733286) — Generative Modeling of Mouse Embryogenesis for Fate and Disease Prediction | bioRxiv 2026 | [GitHub](https://github.com/aristoteleo/Navigo-release) |
| [ORBIS](https://doi.org/10.64898/2026.11.05.764656) — Generative 3D Spatial Reconstruction of Cellular Organization from Single-Cell Expression | bioRxiv 2026 | [GitHub](https://github.com/ehtesam3154/ORBIS) |
| [Perturb-Tags](https://doi.org/10.64898/2026.11.12.766149) — Spatial multi-omic profiling of non-autonomous transcriptomic and epigenomic responses to genetic perturbation | bioRxiv 2026 | 未核实公开代码 |
| [RADF](https://doi.org/10.64898/2026.08.20.745474) — RADF: Reference-Anchored Dynamic Flow for Spatial Perturbation Profile Completion | bioRxiv 2026 | 代码待公开 |
| [RxRx3-core](https://arxiv.org/abs/2503.20158) — RxRx3-core: Benchmarking drug-target interactions in High-Content Microscopy | arXiv 2025 | [GitHub](https://github.com/recursionpharma/EFAAR_benchmarking) · [dataset](https://huggingface.co/datasets/recursionpharma/rxrx3-core) |
| [scGenePT](https://doi.org/10.1101/2024.10.23.619972) — scGenePT: Is language all you need for modeling single-cell perturbations? | bioRxiv 2024 | [GitHub](https://github.com/czi-ai/scGenePT) |
| [SpatialDataAgent-DB](https://doi.org/10.64898/2026.05.27.727615) — An agent-built, verified atlas of public spatial transcriptomics shows that breadth across studies drives transfer and reproducibility | bioRxiv 2026 | [GitHub](https://github.com/Biogod2020/spatial-data-agent-db) |
| [SpatialFusion](https://doi.org/10.64898/2026.03.16.712056) — SpatialFusion: A lightweight multimodal foundation model for pathway-informed spatial niche mapping | bioRxiv 2026 | [GitHub](https://github.com/uhlerlab/spatialfusion) |
| [STODE](https://doi.org/10.1101/2025.11.24.690134) — STODE: A Deep Generative Framework for Continuous Spatiotemporal Dynamics in Spatial Transcriptomics | bioRxiv 2025 | [GitHub](https://github.com/LzrRacer/STODE) |
| [TissueCraftAI](https://doi.org/10.64898/2025.12.11.693669) — Query-driven generative AI synthesizes multi-modal spatial omics from histology | bioRxiv 2025 | 未核实公开代码 |
| [TissueNarrator](https://doi.org/10.1101/2025.11.24.690325) — TissueNarrator: Generative Modeling of Spatial Transcriptomics with Large Language Models | bioRxiv 2025 | [GitHub](https://github.com/ma-compbio-lab/TissueNarrator) |
| [TMEformer](https://doi.org/10.64898/2026.05.17.725770) — Mapping Tumor-Microenvironment dependencies with TMEformer: A spatial foundation framework enabling in silico perturbation | bioRxiv 2026 | [GitHub](https://github.com/lishensuo/tmeformer) |
| [VIPerturb-seq](https://doi.org/10.64898/2026.02.12.705613) — Genome-wide single-cell perturbation screens with VIPerturb-seq | bioRxiv 2026 | 未核实公开代码 |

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

**挑战赛状态（核对日期：2026-12-22）：** 两项 2026 年赛事均已结束并公布最终结果。[Arc Virtual Cell Challenge 2026](https://arcinstitute.org/news/virtual-cell-challenge-2026-wrap-up) 已于 11 月 19 日公布最终结果：Illumina BioInsight AI Lab（0.4399）、FlowState（0.3348）、X-team（0.3263）分别获前三名。[Virtual Embryo Challenge 2026](https://virtualembryo.ai/challenge/timeline) 已于 12 月 12 日在 NeurIPS 公布[最终名单](https://virtualembryo.ai/challenge/leaderboard)：Human Team 赛道第一名为 Bat（219.67），第二名为 ratec（218.72）和 The Null Hypothesis（214.11）；Agent Team 赛道第一名为 JLShen（215.47），第二名为 ChickenAssassin（207.92）和 idle_gpu（204.92）。主办方在审核中排除了大量关联账号的提交，因此提交分数的原始排序不等于最终名次。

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


---

## MITNC-1.0 许可范围

本仓库中由 Bo Li（GitHub: `Boom5426`）创作、且由其拥有相应版权并有权授权的原创内容，适用 [MITNC-1.0](LICENSE)。此许可不覆盖上游或第三方代码、论文、数据集、图表、图片、社区贡献及共同作者拥有的内容；这些材料继续遵循各自适用的许可和版权声明。
