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

**最近入库：2026-12-09 · 118 篇论文**（正式发表 85 篇；预印本 33 篇；已核实代码 74 项）

以下仅按发表状态区分，不代表质量排名。链接直接读取英文目录使用的论文与代码字段。

### 正式发表（85）

| 论文 | 期刊/来源 | 代码与资源 |
| --- | --- | --- |
| [MetaChat](https://doi.org/10.1038/s44320-026-00259-w) — Screening spatial metabolic communication of cells from spatial multi-omics with MetaChat | Molecular Systems Biology 2026 | [GitHub](https://github.com/SonghaoLuo/MetaChat) |
| [mirCCC](https://doi.org/10.1371/journal.pcbi.1014494) — mirCCC: Repression-aware graph learning for miRNA-mediated cell-cell communication inference | PLOS Computational Biology 2026 | [GitHub](https://github.com/yfchen801/mirCCC) |
| [XenoComm](https://doi.org/10.1186/s13059-026-04381-8) — Identifying cross-species communication with XenoComm | Genome Biology 2026 | [GitHub](https://github.com/bwalker1/xenocomm) |
| [DOGMA](https://arxiv.org/abs/2602.01839) — DOGMA: Weaving Structural Information into Data-centric Single-cell Transcriptomics Analysis | AAAI 2027 | [GitHub](https://github.com/starrynight517/DOGMA) |
| [GeneFlow](https://openreview.net/forum?id=w1eSNwUusO) — More Genes, Faster Inference: Efficient Large-Panel Spatial Transcriptomics Prediction from Histology | KDD 2027 | [GitHub](https://github.com/ZZhangsm/GeneFlow) · [models](https://huggingface.co/curlszhang/GeneFlow) |
| [HoloTea](https://arxiv.org/abs/2511.14613) — 3D-Guided Scalable Flow Matching for Generating Volumetric Tissue Spatial Transcriptomics from Serial Histology | MLCB 2026 | [GitHub](https://github.com/Lotfollahi-lab/HoloTea) |
| [IDER](https://neurips.cc/virtual/2026/poster/151825) — Preserving DEG Rankings for Gene Discovery in Histology-Based Spatial Gene Expression Prediction | NeurIPS 2026 | [GitHub](https://github.com/Shiku-Kaito/IDER) · [project](https://shiku-kaito.github.io/IDER-project-page/) |
| [tNTK](https://neurips.cc/virtual/2026/poster/151935) — Active Learning of Conditional Generative Models via the Transport Neural Tangent Kernel | NeurIPS 2026 | [GitHub](https://github.com/biologicalML/transport_ntk) |
| [EntangledSBM](https://neurips.cc/virtual/2026/poster/150910) — Entangled Schrödinger Bridge Matching | NeurIPS 2026 | [GitHub](https://github.com/sophtang/EntangledSBM) · [project](https://sophtang.github.io/entangledsbm/) |
| [M2M Transformers](https://neurips.cc/virtual/2026/poster/153179) — Measure-to-measure Regression with Transformers | NeurIPS 2026 | [GitHub](https://github.com/Matthew-Vandergrift/m2m-transformers) |
| [Cross-panel cytometry pretraining](https://neurips.cc/virtual/2026/poster/153804) — Does Cross-Panel Pretraining Transfer Under Marker Heterogeneity? A Large-Scale Empirical Study in Clinical Flow Cytometry | NeurIPS 2026 | [代码](https://doi.org/10.5281/zenodo.23787478) |
| [STEP](https://doi.org/10.1038/s41588-026-02846-x) — Mapping whole-tissue spatial multi-omics at single-cell resolution with STEP | Nature Genetics 2026 | [GitHub](https://github.com/childishHU/STEP) · [software archive (Zenodo)](https://doi.org/10.5281/zenodo.23182583) |
| [PAST](https://doi.org/10.1016/j.cels.2026.101786) — Single-cell morpho-molecular foundation modeling from histopathology with PAST | Cell Systems 2026 | [GitHub](https://github.com/Changchun-Yang/past_sc) |
| [scDORI](https://doi.org/10.1038/s41586-026-11177-0) — Decoding the regulatory programs governing glioblastoma plasticity | Nature 2026 | [GitHub](https://github.com/bioFAM/scDORI) |
| [CORAL](https://doi.org/10.1038/s41588-026-02821-6) — Multiscale multimodal integration of spatial omics through a deep generative model with CORAL | Nature Genetics 2026 | [GitHub](https://github.com/zou-group/CORAL) |
| [TCRi](https://doi.org/10.1038/s41588-026-02781-x) — An information-theoretic framework for inferring T cell dynamics from single-cell RNA and T cell receptor sequencing | Nature Genetics 2026 | [GitHub](https://github.com/nceglia/tcri) |
| [Dynamo protocol](https://doi.org/10.1038/s41596-026-01458-3) — Predictive modeling of single-cell transcriptomic dynamics with Dynamo | Nature Protocols 2026 | [GitHub](https://github.com/aristoteleo/dynamo-release) |
| [MultiChat](https://doi.org/10.1038/s41556-026-02127-z) — MultiChat infers spatially resolved cell–cell communication from multiomics data | Nature Cell Biology 2026 | 未核实公开代码 |
| [scPMMI](https://doi.org/10.1038/s41467-026-78933-8) — Building a pre-trained model for single-cell multi-omics analysis beyond highly variable feature selection | Nature Communications 2026 | [GitHub](https://github.com/23AIBox/scPMMI) |
| [velotest](https://doi.org/10.1038/s41467-026-78669-5) — velotest: statistical assessment of RNA velocity embeddings reveals quality differences for reliable trajectory visualizations | Nature Communications 2026 | 未核实公开代码 |
| [ASTER](https://doi.org/10.1038/s41467-026-80099-2) — Scalable continuous functional tensor modeling of spatial transcriptomics with ASTER | Nature Communications 2026 | 未核实公开代码 |
| [scMomer](https://doi.org/10.1038/s41467-026-78811-3) — scMomer: a pretraining framework for inferring robust cellular representations from single-cell transcriptomes | Nature Communications 2026 | [GitHub](https://github.com/nobody927/scMomer) |
| [Gastric cancer Perturb-seq](https://doi.org/10.1038/s41467-026-79125-0) — Single-cell pharmacogenomic landscapes of epigenetic therapy revealed by gastric cancer Perturb-seq | Nature Communications 2026 | 未核实公开代码 |
| [HuBMAP Data Portal](https://doi.org/10.1038/s41467-026-77835-z) — HuBMAP Data Portal: a resource for multimodal spatial and single-cell data of healthy human tissues | Nature Communications 2026 | [GitHub](https://github.com/hubmapconsortium/portal-ui) · [data portal](https://portal.hubmapconsortium.org/) |
| [VAETracer](https://doi.org/10.1038/s41467-026-78962-3) — VAETracer: mutation-guided lineage reconstruction and generational state inference from scRNA-seq | Nature Communications 2026 | [GitHub](https://github.com/Kaiyu-W/VAETracer) |
| [Developmental landscape potency](https://doi.org/10.1073/pnas.2604964123) — Measuring developmental information encoded by a dynamical landscape | PNAS 2026 | 未核实公开代码 |
| [Drug-persistence continuum model](https://doi.org/10.1073/pnas.2617783123) — Modeling a continuum of drug-induced persistence during targeted cancer therapy | PNAS 2026 | 未核实公开代码 |
| [scSLIDE](https://doi.org/10.1016/j.cell.2026.10.018) — Reconstructing developmental and disease progression with sample-level embeddings | Cell 2026 | [GitHub](https://github.com/satijalab/seurat) |
| [PROFET](https://doi.org/10.1016/j.cels.2026.101710) — PROFET predicts continuous gene expression dynamics from scRNA-seq data to elucidate heterogeneity of cancer treatment responses | Cell Systems 2026 | [GitHub](https://github.com/HyeminGu/PROFET) |
| [ViVAE](https://doi.org/10.1016/j.cels.2026.101760) — Interpretable models for scRNA-seq data embedding with multi-scale structure preservation | Cell Systems 2026 | [GitHub](https://github.com/saeyslab/ViVAE) · [ViScore](https://github.com/saeyslab/ViScore) |
| [Cell Potency Methods Review](https://doi.org/10.1016/j.cels.2026.101762) — Categorization and analysis of 16 computational methods for estimating cell potency from single-cell RNA-seq data | Cell Systems 2026 | 数据资源（无代码） · [analysis code and data](https://doi.org/10.5281/zenodo.22785227) |
| [multiVIB](https://doi.org/10.1016/j.crmeth.2026.101664) — multiVIB: A unified probabilistic contrastive learning framework for atlas-scale integration of single-cell multi-omics data | Cell Reports Methods 2026 | 未核实公开代码 |
| [scstruc](https://doi.org/10.1016/j.crmeth.2026.101580) — Causal assessment of Bayesian gene regulatory networks from single-cell transcriptomics | Cell Reports Methods 2026 | [GitHub](https://github.com/noriakis/scstruc) |
| [HSPC scCRISPR Screen](https://doi.org/10.1016/j.stem.2026.09.005) — Single-cell CRISPR screen maps epigenetic regulators of lineage specification and malignancies in human HSPCs | Cell Stem Cell 2026 | 未核实公开代码 |
| [CellPatch](https://doi.org/10.1186/s13059-026-04329-y) — CellPatch: a flexible and efficient framework for single-cell foundation models empowered by heuristic gene patching | Genome Biology 2026 | [GitHub](https://github.com/HanwenZhu98/CellPatch) |
| [ALIAS](https://doi.org/10.1186/s13059-026-04353-y) — Adding layers of information to scRNA-seq data using pre-trained language models | Genome Biology 2026 | [GitHub](https://github.com/MariaKrissmer/alias) |
| [pLLM Homology Mapping](https://doi.org/10.1101/gr.281566.125) — Protein large language model–assisted one-to-one gene homology mapping in cross-species single-cell transcriptome integration | Genome Research 2026 | 未核实公开代码 |
| [scPhyloGRN](https://doi.org/10.1093/bioinformatics/btag807) — scPhyloGRN: gene regulatory network inference guided by lineage topology in single-cell developmental data | Bioinformatics 2026 | [GitHub](https://github.com/Maria0852/scPhyloGRN) · [software archive](https://doi.org/10.5281/zenodo.22793831) |
| [scPriorDiff](https://doi.org/10.1093/bioinformatics/btag865) — scPriorDiff: Bridging Single-Cell Modalities through Biological Network Prior-Guided Latent Diffusion | Bioinformatics 2026 | 未核实公开代码 |
| [ProReT](https://doi.org/10.1093/bioinformatics/btag866) — ProReT: Context-dependent transcriptional program spaces for interpretable transcriptomic drug repurposing | Bioinformatics 2026 | [GitHub](https://github.com/jiazhiren201988/ProReT) |
| [SAVI](https://doi.org/10.1093/bioinformatics/btag867) — Learning spatially varying gene-enhancer interactions from spatial multi-modal data with SAVI | Bioinformatics 2026 | [GitHub](https://github.com/Shuyang12138/SAVI) |
| [scSAGA](https://doi.org/10.1093/bioinformatics/btag883) — scSAGA: Single-cell Sampled Gromov Wasserstein Alignment for Scalable and Memory-efficient Integration of Multi-modal Single Cell Data | Bioinformatics 2026 | [GitHub](https://github.com/AluruLab/scSAGA) · [software archive](https://doi.org/10.5281/zenodo.22903413) |
| [DIGEX-Curve](https://doi.org/10.1093/bioinformatics/btag897) — DIGEX-Curve: Predicting Drug-Induced Gene Expression Profiles through Continuous Dose-Response Curve Modelling | Bioinformatics 2026 | [GitHub](https://github.com/GIST-CSBL/DIGEX-Curve) |
| [TRACE](https://doi.org/10.1093/bioinformatics/btag907) — TRACE: Topology-Aware Reconstruction through Hierarchical Composition and Expression-Scale Decoupling for Spatial Gene Expression Prediction | Bioinformatics 2026 | [GitHub](https://github.com/ShineHealing/TRACE) |
| [TL-iGeneCombo](https://doi.org/10.1093/bioinformatics/btag760) — TL-iGeneCombo: transfer learning for individual sample specific gene combination effect prediction and selection in cancer cells | Bioinformatics 2026 | [GitHub](https://github.com/BirkanGokbag/TL-iGeneCombo) |
| [E. coli WCM KO Benchmark](https://doi.org/10.1093/bib/bbag344) — Single-gene knockout analysis in an Escherichia coli whole-cell model reveals medium, temperature, and generational effects on growth | Briefings in Bioinformatics 2026 | 未核实公开代码 |
| [scDRP](https://doi.org/10.1093/bib/bbag482) — scDRP: disentangled representation learning for predicting single-cell responses to perturbations and estimating individual treatment effects | Briefings in Bioinformatics 2026 | [GitHub](https://github.com/sjl-sjtu/scDRP) |
| [MitoLODE](https://doi.org/10.1093/bib/bbag536) — MitoLODE: a virtual mitochondrion framework with knowledge graph priors for trajectory modeling and mechanistic perturbation analysis | Briefings in Bioinformatics 2026 | [GitHub](https://github.com/wenhanSong101/MitoLODE) |
| [bionSBM](https://doi.org/10.1093/bib/bbag608) — Integration of single-cell multi-omic data with graph-based topic modelling | Briefings in Bioinformatics 2026 | [GitHub](https://github.com/gmalagol10/bionsbm) |
| [GLAlign](https://doi.org/10.1093/bib/bbag633) — GLAlign integrates single-cell multi-omics data via global manifold and local marker gene alignment | Briefings in Bioinformatics 2026 | [GitHub](https://github.com/Bateer-Bio/GLAlign) |
| [FEV Agentic Bioinformatics](https://doi.org/10.1093/bib/bbag650) — Evaluating agentic bioinformatics through functionality, evidence, and validation | Briefings in Bioinformatics 2026 | [GitHub](https://github.com/HySonLab/BioAgent-FEV) |
| [GRaSP](https://doi.org/10.1093/bib/bbag661) — GRaSP: multi-relation gene regulatory network inference from single-cell multi-omics without experimental edge supervision | Briefings in Bioinformatics 2026 | [GitHub](https://github.com/EdwardCurry/GRaSP) · [software archive](https://doi.org/10.5281/zenodo.20353444) |
| [ivcbench](https://doi.org/10.1093/bib/bbag664) — Toward immune virtual cells: an immune-aware benchmark of perturbation-prediction generalization | Briefings in Bioinformatics 2026 | [GitHub](https://github.com/Chan-Hee/ivcbench) · [software archive](https://doi.org/10.5281/zenodo.20756042) |
| [NIRD](https://doi.org/10.1093/bib/bbag673) — Inferring large networks with matrix factorization to capture nonlinear dependencies among genes using sparse single-cell profiles | Briefings in Bioinformatics 2026 | [GitHub](https://github.com/reggenlab/NIRD) |
| [PRM Downstream Utility](https://doi.org/10.1093/bib/bbag676) — Downstream drug response prediction reveals biological utility of perturbation response models | Briefings in Bioinformatics 2026 | [GitHub](https://github.com/NiekBrouwer98/drug-response-prediction-with-PRMs-paper) |
| [TRAFIKK](https://doi.org/10.1371/journal.pcbi.1014307) — TRAFIKK: Systematic prediction and mechanistic interpretation of anticancer drug synergies | PLOS Computational Biology 2026 | [GitHub](https://github.com/druglogics/trafikk) |
| [MorPhiC Data Resource](https://doi.org/10.1093/nar/gkag1238) — The molecular phenotypes of null alleles in cells (MorPhiC) data resource | Nucleic Acids Research 2026 | 数据资源（无代码） · [data portal](https://morphic.bio/data) |
| [BayesCNet](https://doi.org/10.1093/nar/gkag1310) — BayesCNet: Bayesian inference for cell type–specific regulatory networks from single-cell multiome data | Nucleic Acids Research 2026 | [GitHub](https://github.com/lichen-lab/BayesCNet) |
| [SNACKKSS](https://doi.org/10.1093/nar/gkag1188) — Transcriptomic data and biomedical literature synergize in finding pharmacologic gene regulators | Nucleic Acids Research 2026 | [GitHub](https://github.com/coledeisseroth/SNACKKSS) |
| [iGPSC-DB](https://doi.org/10.1093/nar/gkag1079) — iGPSC-DB: a comprehensive database for an inferred single-cell genetic perturbation atlas | Nucleic Acids Research 2026 | 数据资源（无代码） · [database](https://bio-bigdata.hrbmu.edu.cn/iGPSC-DB) |
| [SpatialMuSC](https://doi.org/10.1093/bioinformatics/btag851) — SpatialMuSC: Spatial Graph-Conditioned Diffusion Refinement for Robust Spatial Multi-Omics Integration | Bioinformatics 2026 | [GitHub](https://github.com/CSUBioGroup/SpatialMuSC) |
| [SPAMO](https://doi.org/10.1093/bioinformatics/btag871) — SPAMO: Spatial Multi-Omics Integration via Dual-Graph Encoding and Neighborhood-Constrained Cross-Modal Fusion | Bioinformatics 2026 | [GitHub](https://github.com/ai4nucleome/SPAMO) · [software archive](https://doi.org/10.5281/zenodo.23411574) |
| [SpaMEDM](https://doi.org/10.1093/bib/bbag520) — Identifying multi-omics spatial domains via masked autoencoder and diffusion-based latent regularization with SpaMEDM | Briefings in Bioinformatics 2026 | [GitHub](https://github.com/Zhouc02/SpaMEDM) |
| [CroSP](https://doi.org/10.1093/bioinformatics/btag829) — Deep learning-based enhancing spatial biological context parsing | Bioinformatics 2026 | [GitHub](https://github.com/Biowust/CroSP) · [software archive](https://doi.org/10.5281/zenodo.22675113) |
| [Virtual Yeast](https://doi.org/10.1038/s41586-026-10574-9) — Towards the construction of a virtual yeast | Nature 2026 | 未核实公开代码 |
| [Mechanistic Virtual Immune Cells](https://doi.org/10.1038/s41587-026-03139-8) — Toward mechanistic virtual immune cells | Nature Biotechnology 2026 | 未核实公开代码 |
| [CellPert](https://doi.org/10.1016/j.patter.2026.101726) — CellPert: Graph-based variational learning with biological priors for cross-dataset perturbation prediction | Patterns 2026 | 未核实公开代码 |
| [scGeneLens](https://doi.org/10.1016/j.patter.2026.101716) — Interpretable attention probing reveals model-specific perceptions of cell states in single-cell foundation models | Patterns 2026 | [GitHub](https://github.com/waliwaliwaa/scGeneLens) |
| [Method of the Year 2026](https://doi.org/10.1038/s41592-026-03414-1) — Method of the Year 2026: genome-scale cell perturbation | Nature Methods 2026 | 未核实公开代码 |
| [3D MPS Perturbation](https://doi.org/10.1038/s41592-026-03334-0) — Widening the range of causal perturbation with human 3D microphysiological systems | Nature Methods 2026 | 未核实公开代码 |
| [Dynamic Cell Perturbations](https://doi.org/10.1038/s41592-026-03339-9) — Dynamic cell perturbations at the flick of a switch | Nature Methods 2026 | 未核实公开代码 |
| [Causal Data Worlds](https://doi.org/10.1038/s41592-026-03356-8) — Virtual cells need causal data worlds to explore | Nature Methods 2026 | 未核实公开代码 |
| [Simulating the Cell](https://doi.org/10.1038/s41592-026-03359-5) — Simulating the cell: from prediction to planning | Nature Methods 2026 | 未核实公开代码 |
| [Cell Circuit Breakers](https://doi.org/10.1038/s41592-026-03367-5) — Flipping the cell’s circuit breakers | Nature Methods 2026 | 未核实公开代码 |
| [High-Content CRISPR Screening](https://doi.org/10.1038/s41592-026-03371-9) — Causality at scale with high-content CRISPR screening | Nature Methods 2026 | 未核实公开代码 |
| [Three Axes for Functional Genomics](https://doi.org/10.1038/s41592-026-03374-6) — Three axes for functional genomics | Nature Methods 2026 | 未核实公开代码 |
| [LUNA](https://doi.org/10.1038/s41592-026-03332-2) — Tissue reconstruction with generative AI | Nature Methods 2026 | [GitHub](https://github.com/mlbio-epfl/LUNA) |
| [DIRAC](https://doi.org/10.1038/s41592-026-03282-9) — Integration and annotation of spatial multi-omic data with DIRAC | Nature Methods 2026 | [GitHub](https://github.com/boxiangliulab/DIRAC) |
| [GeneSPOT](https://doi.org/10.1038/s41592-026-03308-2) — Deciphering the gene-centric spatial dynamics across tissue and time with GeneSPOT | Nature Methods 2026 | [GitHub](https://github.com/qizou97/GeneSPOT) |
| [CCC Methods Review](https://doi.org/10.1038/s41592-026-03287-4) — Computational methods for cell–cell communication via single cells | Nature Methods 2026 | 未核实公开代码 |
| [openDVP](https://doi.org/10.1038/s41592-026-03262-z) — OpenDVP: an experimental and computational framework for community-empowered deep visual proteomics | Nature Methods 2026 | [GitHub](https://github.com/CosciaLab/openDVP) · [documentation](https://coscialab.github.io/openDVP/) |
| [STED-FM](https://doi.org/10.1038/s41592-026-03358-6) — A self-supervised foundation model for robust and generalizable representation learning in STED microscopy | Nature Methods 2026 | [GitHub](https://github.com/FLClab/STED-FM) |
| [CopilotJ](https://doi.org/10.1038/s41592-026-03290-9) — CopilotJ: a conversational multi-agent system for intelligent and efficient bioimage analysis | Nature Methods 2026 | [GitHub](https://github.com/neurogeom/CopilotJ) |
| [Biological Foundation Models](https://doi.org/10.1038/s41592-026-03269-6) — Biological foundation models | Nature Methods 2026 | 未核实公开代码 |
| [AI Agents for Biology](https://doi.org/10.1038/s41592-026-03418-x) — AI agents for biology | Nature Methods 2026 | 未核实公开代码 |

### 预印本（未经同行评审）（33）

| 论文 | 期刊/来源 | 代码与资源 |
| --- | --- | --- |
| [CellFluent](https://arxiv.org/abs/2612.05394) — CellFluent: Unifying Cell Image Understanding and Generation | arXiv 2026 | 未核实公开代码 |
| [fatescore](https://arxiv.org/abs/2611.36326) — Does Agreement with Clonal Fate Measure Inferred Cell Dynamics? | arXiv 2026 | [GitHub](https://github.com/xuanruihuang/fatescore) |
| [ESFM](https://arxiv.org/abs/2611.36810) — ESFM: Reconstructing Unbalanced Dynamics via Reduction and Extended-Space Flow Matching | arXiv 2026 | 未核实公开代码 |
| [Tessera](https://arxiv.org/abs/2610.28579) — Spatially Informed and Direction Sensitive Representation Learning for Spatial Transcriptomics | arXiv 2026 | 未核实公开代码 |
| [Pathology FMs for single-cell ST](https://arxiv.org/abs/2611.13649) — Predicting Single-Cell Spatial Gene Expression from H&E using Pathology Foundation Models | arXiv 2026 | 未核实公开代码 · [project](https://he2sc-st.github.io/) |
| [Phenotype-surrogate encoder audit](https://arxiv.org/abs/2610.07997) — Can phenotypic activity be predicted without experimental readouts? | arXiv 2026 | [GitHub](https://github.com/cctelio/predicting-phenotypic-activity) |
| [Evidence-grounded agent evaluation](https://arxiv.org/abs/2610.04915) — Are We Measuring Scientific Intelligence? Rethinking the Evaluation of AI Scientists | arXiv 2026 | 未核实公开代码 |
| [SpatialCell-JEPA](https://arxiv.org/abs/2612.06501) — SpatialCell-JEPA: do pathology foundation-model cell embeddings already encode neighborhood context? | arXiv 2026 | [GitHub](https://github.com/hwanglab/SpatialCell-JEPA) |
| [MSC Response Benchmark](https://doi.org/10.64898/2026.12.04.771302) — Measured responses outperform an in-context single-cell foundation model in primary human cells | bioRxiv 2026 | 未核实公开代码 |
| [RNA Velocity Metric Study](https://doi.org/10.64898/2026.12.04.771427) — What cross-boundary direction and intra-cluster coherence actually measure in RNA velocity benchmarks | bioRxiv 2026 | 未核实公开代码 |
| [KQE-FM](https://arxiv.org/abs/2612.08567) — KQE-FM: a training-free quantum foundation model for reproducible single-cell discovery | arXiv 2026 | [GitHub](https://github.com/hank08819/QFM) · [underlying package (scKQE-2)](https://github.com/hank08819/scKQE-2) |
| [XChroma](https://doi.org/10.64898/2026.12.04.771483) — High-resolution prediction and in silico mutagenesis of 3D genome structure in unseen cell types | bioRxiv 2026 | [GitHub](https://github.com/ahansenlab/XChroma) · [web server](https://xchroma.ai) |
| [SpatialCausal](https://arxiv.org/abs/2612.11625) — Disentangling the causal roles of cell state and abundance in spatial omics | arXiv 2026 | [GitHub](https://github.com/AsiaeeLab/spatialcausal) |
| [Zo-1](https://arxiv.org/abs/2612.04139) — Retrieval, not pretraining: Zo-1 sets the state of the art in single-cell perturbation prediction | arXiv 2026 | 未核实公开代码 |
| [SCAPE](https://doi.org/10.64898/2026.11.30.769898) — Sampling-Calibrated Adjustment of Perturbation Effects harmonizes Perturb-Seq datasets and improves Virtual Cell models | bioRxiv 2026 | [GitHub](https://github.com/turbine-ai/SCAPE-public) |
| [COMET](https://doi.org/10.64898/2026.11.30.770306) — COMET: Inferring Cell-State Transitions and Gene Regulatory Networks from Unpaired Single-Cell Multiomics | bioRxiv 2026 | [GitHub](https://github.com/azizilab/COMET) |
| [HeteroST](https://arxiv.org/abs/2612.07070) — Uncertainty-Aware Heterogeneous Graph Learning for Spatial Transcriptomics Prediction from Histology | arXiv 2026 | 未核实公开代码 |
| [AlphaGemini](https://doi.org/10.64898/2026.12.02.770952) — Advancing gene regulatory network inference with a lightweight genomic foundation model | bioRxiv 2026 | [GitHub](https://github.com/regulatory-genomics/s2fgrn) |
| [TusoAI](https://doi.org/10.64898/2026.12.01.770660) — Towards automated development of computational biology methods | bioRxiv 2026 | [GitHub](https://github.com/Alistair-Turcan/TusoAI) · [TusoAI-developed methods](https://github.com/Alistair-Turcan/TusoAI-Paper) · [earlier version (arXiv)](https://arxiv.org/abs/2509.23986) |
| [Cross-Study Perturbation Transfer](https://doi.org/10.64898/2026.12.03.771076) — Measurement allocation and limits of transfer in cross-study single-cell perturbation prediction | bioRxiv 2026 | 未核实公开代码 |
| [Synthetic Single-Cell Proteomics](https://doi.org/10.64898/2026.12.02.770530) — A Generative Model for Synthesizing Single-Cell Proteomic Datasets for Dynamic Modeling of Cell Signaling Pathways | bioRxiv 2026 | [GitHub](https://github.com/cristiano-campos/scProteomics-GenerativeModel_app) |
| [CrispyDrug](https://arxiv.org/abs/2612.06605) — CrispyDrug: A Causal Framework for Learning Shared Representations of Genetic and Chemical Perturbations | arXiv 2026 | 未核实公开代码 |
| [TFuncDB / FuncMap](https://doi.org/10.64898/2026.12.02.770971) — Predicting T Cell Function Beyond the Transcriptome | bioRxiv 2026 | [GitHub](https://github.com/zou-group/TFuncDB) |
| [perturb-impute](https://doi.org/10.64898/2026.12.01.770668) — Imputing transcriptome-wide CRISPR perturbation responses from small gene panels | bioRxiv 2026 | [GitHub](https://github.com/huulocmedvnu/perturb-impute) |
| [Image-Formation Batch Correction](https://doi.org/10.64898/2026.11.30.770129) — Batch-effect correction for foundation-model cell profiling with an image formation model | bioRxiv 2026 | 未核实公开代码 |
| [PerturbAlign](https://arxiv.org/abs/2612.01864) — PerturbAlign: Adaptive Multi-Reference Learning for Cell Perturbation Response Prediction with LLMs | arXiv 2026 | 未核实公开代码 |
| [RNA-ATAC Pairing Sensitivity](https://doi.org/10.64898/2026.11.24.768982) — Single-cell RNA-seq pairing with ATAC-seq in computational multiomic analysis shapes inferred gene regulatory networks and longitudinal AML interpretation | bioRxiv 2026 | [GitHub](https://github.com/czbw/RNA-profile-selection-and-reuse-in-pseudo-multiome-construction-influence-downstream-GRN-inference) |
| [Structure-Search Inflation](https://doi.org/10.64898/2026.11.28.769847) — Structure search inflates the apparent performance of interpretable gene regulatory models on genetic perturbation data | bioRxiv 2026 | 未核实公开代码 |
| [CellGemma ground-truth audit](https://doi.org/10.64898/2026.12.04.771352) — How the ground truth is defined decides the verdict on a cell-perturbation foundation model | bioRxiv 2026 | 未核实公开代码 |
| [Sequence-to-function benchmark](https://doi.org/10.64898/2026.12.02.770709) — Benchmarking sequence-to-function models across regulatory genomics tasks and biological contexts | bioRxiv 2026 | 未核实公开代码 |
| [E2GScore](https://doi.org/10.64898/2026.11.24.769033) — Benchmarking sequence-to-function models and mapping enhancer-gene interactions with E2GScore | bioRxiv 2026 | [GitHub](https://github.com/cthe4801/e2gscore) · [E2GMap](https://e2gscore.com) |
| [CellGemma](https://doi.org/10.64898/2026.12.02.770332) — Predicting Transcriptional Responses to Diverse Perturbations with CellGemma | bioRxiv 2026 | [代码](https://huggingface.co/google/cellgemma-e4b) · [technical report](https://storage.googleapis.com/deepmind-media/gemma/cellgemma-report.pdf) · [announcement blog](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/) · [project](https://deepmind.google/models/gemma/cellgemma/) · [inference notebook](https://github.com/google-gemma/docs/blob/main/docs/notebooks/cellgemma-inference.ipynb) |
| [VCC 2026 Metrics](https://doi.org/10.64898/2026.11.17.767214) — Model evaluation metrics of Virtual Cell Challenge 2026 | bioRxiv 2026 | [GitHub](https://github.com/ArcInstitute/cell-eval2) · [challenge](https://virtualcellchallenge.org/) · [metric specification](https://github.com/ArcInstitute/cell-eval2/blob/main/docs/vcc2026_metrics/vcc2026-metrics.pdf) |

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


---

## MITNC-1.0 许可范围

本仓库中由 Bo Li（GitHub: `Boom5426`）创作、且由其拥有相应版权并有权授权的原创内容，适用 [MITNC-1.0](LICENSE)。此许可不覆盖上游或第三方代码、论文、数据集、图表、图片、社区贡献及共同作者拥有的内容；这些材料继续遵循各自适用的许可和版权声明。
