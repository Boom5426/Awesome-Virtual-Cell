<h1 align="center">Awesome Virtual Cell</h1>


<p align="center">
  <a href="README_CN.md"><img src="https://img.shields.io/badge/%E8%AF%AD%E8%A8%80-%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-1BA39C?style=flat-square&amp;logo=googletranslate&amp;logoColor=white" alt="语言：简体中文"></a>
  <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome" /></a>
  <a href="https://github.com/Boom5426/Awesome-Virtual-Cell/stargazers"><img src="https://img.shields.io/github/stars/Boom5426/Awesome-Virtual-Cell?style=flat-square&logo=github&label=Stars" /></a>
  <a href="https://github.com/Boom5426/Awesome-Virtual-Cell/commits/main"><img src="https://img.shields.io/github/last-commit/Boom5426/Awesome-Virtual-Cell?style=flat-square&logo=github&label=Updated" /></a>
</p>

<p align="center"><b>Papers, datasets, benchmarks, and community resources for AI-powered virtual cell research.</b></p>

<p align="center">
  Virtual Cells &nbsp;·&nbsp; Foundation Models &nbsp;·&nbsp; Perturbation Modeling &nbsp;·&nbsp; Multimodal &amp; Spatial &nbsp;·&nbsp; Intervention Design
</p>

<p align="center">
  <a href="https://boom5426.github.io/Awesome-Virtual-Cell/"><img src="https://img.shields.io/badge/Search%20%26%20Filter-Browse%20Catalog-0B6E99?style=for-the-badge" alt="Search and filter the Awesome Virtual Cell catalog" /></a>
  <a href="https://boom5426.github.io/Awesome-Virtual-Cell/landscape.html"><img src="https://img.shields.io/badge/Research%20Landscape-Interactive%20Map-24B6A6?style=for-the-badge" alt="Explore the interactive research landscape" /></a>
</p>

<p align="center">
  <sub>
    <a href="#start-here">Start Here</a> ·
    <a href="#news">Latest Updates</a> ·
    <a href="#research-papers">Papers</a> ·
    <a href="#datasets">Datasets</a> ·
    <a href="#challenges-and-competitions">Challenges</a>
  </sub>
</p>

<a id="start-here"></a>
## 🚀 Start Here

New to virtual cell research? Pick a track instead of reading the full list from top to bottom.

Start with the **bold entry** in your track, then compare the other examples. These are selective reading suggestions, not a leaderboard; see the full catalog for publication status.

| Goal | Recommended entry points |
| --- | --- |
| 🧬 **Understand the field** | **[Cell perspective](https://doi.org/10.1016/j.cell.2024.11.015)** · [Grow AI Virtual Cells](https://www.nature.com/articles/s41422-025-01101-y) · [Nature perspective](https://www.nature.com/articles/s41586-025-08710-y) |
| 🧫 **Predict perturbations** | **[GEARS](https://www.nature.com/articles/s41587-023-01905-6)** · [STATE](https://doi.org/10.1016/j.cell.2026.07.052) · [PIE](https://doi.org/10.64898/2026.10.02.756297) · [MAP](https://doi.org/10.1038/s42256-026-01286-w) · [CellFlow](https://doi.org/10.1101/2025.04.11.648220) · [GENESIS (preprint)](https://doi.org/10.64898/2026.10.30.763081) |
| 🧠 **Cellular foundation models** | **[Geneformer](https://doi.org/10.1038/s41586-023-06139-9)** · [scGPT](https://doi.org/10.1038/s41592-024-02201-0) · [scFoundation](https://doi.org/10.1038/s41592-024-02305-7) · [UCE](https://doi.org/10.1038/s41586-026-10689-z) · [TranscriptFormer](https://doi.org/10.1126/science.aec8514) |
| 🌐 **World models & cell-state transitions** | **[A world model of the virtual cell](https://doi.org/10.1016/j.cell.2026.08.042)** · [CellOS](https://doi.org/10.64898/2026.06.18.733163) · [Chreode](https://arxiv.org/abs/2605.28111) · [MitoWorld (preprint)](https://arxiv.org/abs/2611.23953) |
| 🖼️ **Multimodal & spatial** | **[Nicheformer](https://doi.org/10.1038/s41592-025-02814-z)** · [VirTues](https://doi.org/10.1038/s41586-026-10884-y) · [DePass](https://doi.org/10.1038/s41556-026-02067-8) · [UniPert-G2CP](https://doi.org/10.1016/j.cell.2026.06.005) · [Hist2Prot](https://doi.org/10.1038/s43018-026-01270-8) |
| 🎯 **Intervention design** | **[PDGrapher](https://doi.org/10.1038/s41551-025-01481-x)** · [DrugReflector](https://doi.org/10.1126/science.adi8577) · [LabCompass](https://doi.org/10.64898/2026.10.07.756550) · [CellNavi](https://doi.org/10.1038/s41556-025-01755-1) · [PAIRING](https://doi.org/10.1016/j.cels.2025.101405) · [VCDesign](https://github.com/Boom5426/VCDesign-CED) · [ExPert (preprint)](https://doi.org/10.64898/2026.11.02.762549) |
| 📏 **Evaluation & measurement** | **[Systema](https://doi.org/10.1038/s41587-025-02777-8)** · [SCMBench](https://doi.org/10.1038/s41467-026-72570-x) · [PertResolve](https://github.com/Boom5426/PertResolve) · [Signal, Bounds & Baselines](https://doi.org/10.64898/2026.04.20.719650) · [Principled Evaluation](https://doi.org/10.64898/2026.07.23.740433) · [scFM baselines (preprint)](https://doi.org/10.64898/2026.11.03.763968) |

<a id="news"></a>
## 📰 Latest Updates

Deadlines for the live competitions first, then a dated log of what changed in this list. Competition entries move into the log once they close.

<!-- GENERATED:LIVE-CHALLENGES:START -->

**Live challenges**: none open right now.

<!-- GENERATED:LIVE-CHALLENGES:END -->

**Updates** (latest three; [full update log](docs/updates.md))

| Date | What changed |
| --- | --- |
| `2026-12-22` | 304 curated papers missed by earlier rounds (130 journal, 141 conference, 33 preprints); final Virtual Embryo Challenge results recorded |
| `2026-12-21` | Vitiligo Initiative CellGemma and EmbeddingGemma primary human skin audits added to Related Resources (community PR) |
| `2026-12-13` | Added SAVE (ICLR 2026) with official code, PyPI package, project page, and demo (community PR) |

<a id="research-papers"></a>
## 🔬 Research Papers

Browse the full research collection below; each paper may carry multiple independently assigned tags.

<!-- GENERATED:RESEARCH-PAPERS:START -->

**1041 papers** · [2027 (3)](#2027) · [2026 (740)](#2026) · [2025 (231)](#2025) · [2024 (67)](#2024)

Papers can have multiple topics. [Search and combine topics](https://boom5426.github.io/Awesome-Virtual-Cell/) · [Tag definitions](docs/taxonomy.md)

<a id="2027"></a>
### 🗓️ 2027 — 3 papers

- **[Small-model zero-shot perturbation prediction]** `[Perturbation]` `[Evaluation & Measurement]` A Small-Model Approach to Zero-Shot Perturbation Response Prediction (**AAAI 2027**) [[paper](https://arxiv.org/abs/2612.12026)] [[preprint](https://arxiv.org/abs/2612.12026)] [[code](https://github.com/yusif-mukhtarov/small-model-perturbation)] ![GitHub stars](https://img.shields.io/github/stars/yusif-mukhtarov/small-model-perturbation.svg?logo=github&label=Stars)

- **[DOGMA]** `[Representation Learning]` `[Tool]` DOGMA: Weaving Structural Information into Data-centric Single-cell Transcriptomics Analysis (**AAAI 2027**) [[paper](https://arxiv.org/abs/2602.01839)] [[code](https://github.com/starrynight517/DOGMA)] ![GitHub stars](https://img.shields.io/github/stars/starrynight517/DOGMA.svg?logo=github&label=Stars)

- **[GeneFlow]** `[Spatial]` `[Morphology]` `[Multimodal]` More Genes, Faster Inference: Efficient Large-Panel Spatial Transcriptomics Prediction from Histology (**KDD 2027**) [[paper](https://openreview.net/forum?id=w1eSNwUusO)] [[preprint](https://arxiv.org/abs/2611.17899)] [[code](https://github.com/ZZhangsm/GeneFlow)] ![GitHub stars](https://img.shields.io/github/stars/ZZhangsm/GeneFlow.svg?logo=github&label=Stars) [[models](https://huggingface.co/curlszhang/GeneFlow)]

<a id="2026"></a>
### 🗓️ 2026 — 740 papers

- **[TRIDENT]** `[Perturbation]` `[Morphology]` `[Multimodal]` `[Virtual Cell]` `[Dataset]` TRIDENT: A Trimodal Cascade Generative Framework for Drug and RNA-Conditioned Cellular Morphology Synthesis (**CVPR 2026**) [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Peng_TRIDENT_A_Trimodal_Cascade_Generative_Framework_for_Drug_and_RNA-Conditioned_CVPR_2026_paper.html)] [[preprint](https://arxiv.org/abs/2511.18287)]

- **[SimuSDB]** `[Perturbation]` `[Morphology]` Steering Where to Diffuse: Generative Modeling of Phenotypic Response Simulation with Steered Diffusion Bridge (**CVPR 2026**) [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_Steering_Where_to_Diffuse_Generative_Modeling_of_Phenotypic_Response_Simulation_CVPR_2026_paper.html)]

- **[Cell-MNN]** `[Dynamics]` `[Gene Regulation]` Learning Explicit Single-Cell Dynamics Using ODE Representations (**ICLR 2026**) [[paper](https://iclr.cc/virtual/2026/poster/10010728)] [[preprint](https://arxiv.org/abs/2510.02903)] [[code](https://github.com/czi-ai/cell-mnn)] ![GitHub stars](https://img.shields.io/github/stars/czi-ai/cell-mnn.svg?logo=github&label=Stars)

- **[BranchSBM]** `[Dynamics]` `[Perturbation]` Branched Schrödinger Bridge Matching (**ICLR 2026**) [[paper](https://iclr.cc/virtual/2026/poster/10008461)] [[preprint](https://arxiv.org/abs/2506.09007)] [[code](https://github.com/sophtang/BranchSBM)] ![GitHub stars](https://img.shields.io/github/stars/sophtang/BranchSBM.svg?logo=github&label=Stars)

- **[CHAMMI-75]** `[Dataset]` `[Morphology]` `[Foundation Model]` `[Benchmark]` CHAMMI-75: Pre-training multi-channel models with heterogeneous microscopy images (**ICLR 2026**) [[paper](https://iclr.cc/virtual/2026/poster/10009413)] [[preprint](https://arxiv.org/abs/2512.20833)] [[code](https://github.com/CaicedoLab/CHAMMI-75)] ![GitHub stars](https://img.shields.io/github/stars/CaicedoLab/CHAMMI-75.svg?logo=github&label=Stars) [[dataset](https://huggingface.co/CaicedoLab/MorphEm)]

- **[BioBO]** `[Intervention Design]` `[Perturbation]` BioBO: Biology-informed Bayesian Optimization for Perturbation Design (**ICLR 2026**) [[paper](https://iclr.cc/virtual/2026/poster/10010875)] [[preprint](https://arxiv.org/abs/2509.19988)]

- **[HEIST]** `[Foundation Model]` `[Spatial]` `[Protein]` `[Gene Regulation]` HEIST: A Graph Foundation Model for Spatial Transcriptomics and Proteomics Data (**ICLR 2026**) [[paper](https://iclr.cc/virtual/2026/poster/10007693)] [[preprint](https://arxiv.org/abs/2506.11152)] [[code](https://github.com/Graph-and-Geometric-Learning/HEIST)] ![GitHub stars](https://img.shields.io/github/stars/Graph-and-Geometric-Learning/HEIST.svg?logo=github&label=Stars) [[model](https://huggingface.co/HirenMadhu/HEIST)]

- **[CellDuality]** `[Perturbation]` `[Agent]` CellDuality: Unlocking Biological Reasoning in LLMs with Self-Supervised RLVR (**ICLR 2026**) [[paper](https://iclr.cc/virtual/2026/poster/10010343)]

- **[CP-Agent]** `[Agent]` `[Morphology]` `[Perturbation]` `[Multimodal]` CP-Agent: Context‑Aware Multimodal Reasoning for Cellular Morphological Profiling under Chemical Perturbations (**ICLR 2026**) [[paper](https://iclr.cc/virtual/2026/poster/10011323)] [[preprint](https://arxiv.org/abs/2606.03435)] [[code](https://github.com/letitia-zhang/CP-Agent)] ![GitHub stars](https://img.shields.io/github/stars/letitia-zhang/CP-Agent.svg?logo=github&label=Stars)

- **[SC-Arena]** `[Benchmark]` `[Virtual Cell]` `[Perturbation]` `[Evaluation & Measurement]` SC-Arena: A Natural Language Benchmark for Single-Cell Reasoning with Knowledge-Augmented Evaluation (**ICLR 2026**) [[paper](https://iclr.cc/virtual/2026/poster/10011465)] [[preprint](https://arxiv.org/abs/2602.23199)] [[code](https://github.com/SUAT-AIRI/SC-Arena)] ![GitHub stars](https://img.shields.io/github/stars/SUAT-AIRI/SC-Arena.svg?logo=github&label=Stars)

- **[SP-Mind]** `[Agent]` `[Protein]` `[Spatial]` `[Benchmark]` SP-Mind: An Autonomous Reasoning Agent for Spatial Proteomics Analysis (**ICML 2026**) [[paper](https://icml.cc/virtual/2026/poster/63717)] [[preprint](https://arxiv.org/abs/2606.24235)] [[code](https://github.com/tomtommyyuan/spmind)] ![GitHub stars](https://img.shields.io/github/stars/tomtommyyuan/spmind.svg?logo=github&label=Stars)

- **[LCL]** `[Dynamics]` `[Representation Learning]` Leveraging Lineage Barcodes as Natural Augmentations for Contrastive Learning of Cell Fate in scRNA-seq Data (**ICML 2026**) [[paper](https://icml.cc/virtual/2026/poster/60771)]

- **[DEG-weighted perturbation metrics]** `[Perturbation]` `[Evaluation & Measurement]` Needles in the Haystack: Addressing Signal Dilution Improves scRNA-seq Perturbation Response Modeling and Evaluation (**ICML 2026**) [[paper](https://icml.cc/virtual/2026/poster/63346)]

- **[Temporal Measurement Interval (position)]** `[Perturbation]` `[Dynamics]` `[Review]` `[Evaluation & Measurement]` Position: Temporal Measurement Interval Determines Computational and Model Complexity in Single-Cell Perturbation Analysis (**ICML 2026**) [[paper](https://icml.cc/virtual/2026/poster/67090)] [[code](https://github.com/alireza-jafari/SingleCellPerturbationPrediction-TrackabilityRegimes)] ![GitHub stars](https://img.shields.io/github/stars/alireza-jafari/SingleCellPerturbationPrediction-TrackabilityRegimes.svg?logo=github&label=Stars)

- **[LGP-OT]** `[Dynamics]` `[Perturbation]` Modeling Temporal scRNA-seq Data with Latent Gaussian Process and Optimal Transport (**ICML 2026**) [[paper](https://icml.cc/virtual/2026/poster/65964)] [[preprint](https://arxiv.org/abs/2605.20989)] [[code](https://github.com/YigitBalik/LGP-OT)] ![GitHub stars](https://img.shields.io/github/stars/YigitBalik/LGP-OT.svg?logo=github&label=Stars)

- **[PerturbODE]** `[Perturbation]` `[Gene Regulation]` `[Dynamics]` Interpretable Neural ODEs for Gene Regulatory Network Discovery under Perturbations (**ICML 2026**) [[paper](https://icml.cc/virtual/2026/poster/61747)] [[preprint](https://arxiv.org/abs/2501.02409)] [[code](https://github.com/daklab/PerturbODE)] ![GitHub stars](https://img.shields.io/github/stars/daklab/PerturbODE.svg?logo=github&label=Stars)

- **[SPC]** `[Morphology]` `[Perturbation]` `[Representation Learning]` Asymmetric Contrastive Objectives for Efficient Phenotypic Screening (**ICML 2026**) [[paper](https://icml.cc/virtual/2026/poster/61622)]

- **[CellBRIDGE]** `[Dynamics]` `[Perturbation]` CellBRIDGE: Learning Cellular Trajectories via Interaction-Aware Alignment (**ICML 2026**) [[paper](https://icml.cc/virtual/2026/poster/63547)] [[preprint](https://arxiv.org/abs/2605.30635)] [[code](https://github.com/nicolashuynh/cellbridge)] ![GitHub stars](https://img.shields.io/github/stars/nicolashuynh/cellbridge.svg?logo=github&label=Stars)

- **[scLDM (latent diffusion)]** `[Virtual Cell]` `[Perturbation]` `[Representation Learning]` Scalable Single-Cell Gene Expression Generation with Latent Diffusion Models (**ICML 2026**) [[paper](https://icml.cc/virtual/2026/poster/64942)] [[preprint](https://arxiv.org/abs/2511.02986)] [[code](https://github.com/czi-ai/scldm)] ![GitHub stars](https://img.shields.io/github/stars/czi-ai/scldm.svg?logo=github&label=Stars)

- **[UGRN]** `[Gene Regulation]` `[Foundation Model]` `[Benchmark]` `[Evaluation & Measurement]` Towards Universal Gene Regulatory Network Inference: Unlocking Generalizable Regulatory Knowledge in Single-cell Foundation Models (**ICML 2026**) [[paper](https://icml.cc/virtual/2026/poster/62747)] [[preprint](https://arxiv.org/abs/2605.08128)] [[code](https://github.com/simpleshinobu/UGRN)] ![GitHub stars](https://img.shields.io/github/stars/simpleshinobu/UGRN.svg?logo=github&label=Stars)

- **[Functional KL for trajectory inference]** `[Dynamics]` `[Evaluation & Measurement]` Relative Entropy Estimation in Function Space: Theory and Applications to Trajectory Inference (**ICML 2026**) [[paper](https://icml.cc/virtual/2026/poster/62827)] [[preprint](https://arxiv.org/abs/2604.20775)] [[code](https://github.com/eurecom-probai/functional-kl)] ![GitHub stars](https://img.shields.io/github/stars/eurecom-probai/functional-kl.svg?logo=github&label=Stars)

- **[scCBGM]** `[Perturbation]` `[Representation Learning]` scCBGM: Single-Cell Editing via Concept Bottlenecks (**ICML 2026**) [[paper](https://icml.cc/virtual/2026/poster/62855)] [[preprint](https://arxiv.org/abs/2606.07760)] [[code](https://github.com/almaan/scCBGM)] ![GitHub stars](https://img.shields.io/github/stars/almaan/scCBGM.svg?logo=github&label=Stars)

- **[USB (unbalanced Schrodinger bridge)]** `[Dynamics]` Beyond Continuity: Simulation-free Reconstruction of Discrete Branching Dynamics from Single-cell Snapshots (**ICML 2026**) [[paper](https://icml.cc/virtual/2026/poster/64979)] [[preprint](https://arxiv.org/abs/2605.00545)] [[code](https://github.com/Sirin6/USB)] ![GitHub stars](https://img.shields.io/github/stars/Sirin6/USB.svg?logo=github&label=Stars)

- **[SPATIA]** `[Spatial]` `[Morphology]` `[Multimodal]` `[Foundation Model]` `[Dataset]` SPATIA: Multimodal Generation and Prediction of Spatial Cell Phenotypes (**ICML 2026**) [[paper](https://icml.cc/virtual/2026/poster/65986)] [[preprint](https://arxiv.org/abs/2507.04704)] [[code](https://github.com/mims-harvard/SPATIA)] ![GitHub stars](https://img.shields.io/github/stars/mims-harvard/SPATIA.svg?logo=github&label=Stars)

- **[ScDiVa]** `[Foundation Model]` `[Perturbation]` `[Representation Learning]` ScDiVa: Masked Discrete Diffusion for Joint Modeling of Single-Cell Identity and Expression (**ICML 2026**) [[paper](https://icml.cc/virtual/2026/poster/63890)] [[preprint](https://arxiv.org/abs/2602.03477)] [[code](https://github.com/wangmingxuan666/ScDiVa)] ![GitHub stars](https://img.shields.io/github/stars/wangmingxuan666/ScDiVa.svg?logo=github&label=Stars)

- **[GraphDyNO]** `[Dynamics]` `[Morphology]` Discovering biophysical parameters of simulated multicellular systems from image sequences of cell shapes (**NeurIPS 2026**) [[paper](https://neurips.cc/virtual/2026/poster/151338)] [[code](https://github.com/sgrolab/GraphDyNO)] ![GitHub stars](https://img.shields.io/github/stars/sgrolab/GraphDyNO.svg?logo=github&label=Stars)

- **[TracingFlow]** `[Dynamics]` TracingFlow: A Simulation-Free Trajectory Inference Framework Based on Second-Order Dynamics (**NeurIPS 2026**) [[paper](https://neurips.cc/virtual/2026/poster/152002)] [[preprint](https://arxiv.org/abs/2608.21070)] [[code](https://github.com/ZerooVector/TracingFlow_Review)] ![GitHub stars](https://img.shields.io/github/stars/ZerooVector/TracingFlow_Review.svg?logo=github&label=Stars)

- **[ImmuVis]** `[Foundation Model]` `[Protein]` `[Spatial]` `[Morphology]` `[Dataset]` ImmuVis: Hyperconvolutional Foundation Models for Imaging Mass Cytometry (**NeurIPS 2026**) [[paper](https://neurips.cc/virtual/2026/poster/152450)] [[preprint](https://arxiv.org/abs/2602.04585)] [[code](https://github.com/szczurek-lab/ImmuVis)] ![GitHub stars](https://img.shields.io/github/stars/szczurek-lab/ImmuVis.svg?logo=github&label=Stars)

- **[MUST-FM]** `[Dynamics]` Multiscale Supervised Unbalanced Optimal Transport Flow Matching (**NeurIPS 2026**) [[paper](https://neurips.cc/virtual/2026/poster/156023)] [[preprint](https://arxiv.org/abs/2605.16529)] [[code](https://github.com/QiangweiPeng/MUST-FM)] ![GitHub stars](https://img.shields.io/github/stars/QiangweiPeng/MUST-FM.svg?logo=github&label=Stars)

- **[WFR-MFM]** `[Dynamics]` `[Perturbation]` WFR-MFM: One-Step Inference for Dynamic Unbalanced Optimal Transport (**ICML 2026**) [[paper](https://icml.cc/virtual/2026/poster/60608)] [[preprint](https://arxiv.org/abs/2601.20606)] [[code](https://github.com/Pulsatilla1/WFR-MFM)] ![GitHub stars](https://img.shields.io/github/stars/Pulsatilla1/WFR-MFM.svg?logo=github&label=Stars)

- **[Baselines for microscopy representation learning]** `[Morphology]` `[Evaluation & Measurement]` `[Benchmark]` Deep Learning for BioImaging: What Are We Really Learning? (**ICML 2026**) [[paper](https://icml.cc/virtual/2026/poster/63140)] [[preprint](https://arxiv.org/abs/2603.13377)] [[code](https://github.com/ivsvat/baselines-allyouneed)] ![GitHub stars](https://img.shields.io/github/stars/ivsvat/baselines-allyouneed.svg?logo=github&label=Stars)

- **[ALIGNED]** `[Perturbation]` `[Gene Regulation]` Adaptive Data-Knowledge Alignment in Genetic Perturbation Prediction (**ICLR 2026**) [[paper](https://iclr.cc/virtual/2026/poster/10010815)] [[preprint](https://arxiv.org/abs/2510.00512)] [[code](https://github.com/yfxiang0112/Aligned)] ![GitHub stars](https://img.shields.io/github/stars/yfxiang0112/Aligned.svg?logo=github&label=Stars)

- **[WFR-FM]** `[Dynamics]` WFR-FM: Simulation-Free Dynamic Unbalanced Optimal Transport (**ICLR 2026**) [[paper](https://iclr.cc/virtual/2026/poster/10011800)] [[preprint](https://arxiv.org/abs/2601.06810)] [[code](https://github.com/QiangweiPeng/WFR-FM)] ![GitHub stars](https://img.shields.io/github/stars/QiangweiPeng/WFR-FM.svg?logo=github&label=Stars)

- **[PertAdapt]** `[Perturbation]` `[Foundation Model]` PertAdapt: unlocking single-cell foundation models for genetic perturbation prediction via condition-sensitive adaptation (**Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bioinformatics/btag307)] [[preprint](https://doi.org/10.1101/2025.11.21.689655)] [[code](https://github.com/BaiDing1234/PertAdapt)] ![GitHub stars](https://img.shields.io/github/stars/BaiDing1234/PertAdapt.svg?logo=github&label=Stars)

- **[scTimeBench]** `[Benchmark]` `[Dynamics]` `[Evaluation & Measurement]` `[Tool]` scTimeBench: a streamlined benchmarking platform for single-cell time-series analysis (**Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bioinformatics/btag414)] [[preprint](https://doi.org/10.64898/2026.03.16.712069)] [[code](https://github.com/li-lab-mcgill/scTimeBench)] ![GitHub stars](https://img.shields.io/github/stars/li-lab-mcgill/scTimeBench.svg?logo=github&label=Stars)

- **[BAISBench]** `[Agent]` `[Benchmark]` Benchmarking AI scientists for omics data-driven biological discovery (**Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bioinformatics/btag227)] [[preprint](https://arxiv.org/abs/2505.08341)] [[code](https://github.com/EperLuo/BAISBench)] ![GitHub stars](https://img.shields.io/github/stars/EperLuo/BAISBench.svg?logo=github&label=Stars) [[dataset](https://huggingface.co/datasets/EperLuo/BaisBench)]

- **[CellStream]** `[Dynamics]` `[Representation Learning]` CellStream: Dynamical Optimal Transport Informed Embeddings for Reconstructing Cellular Trajectories from Snapshots Data (**AAAI 2026**) [[paper](https://doi.org/10.1609/aaai.v40i1.37041)] [[preprint](https://arxiv.org/abs/2511.13786)] [[code](https://github.com/PQ-Zhang/CellStream)] ![GitHub stars](https://img.shields.io/github/stars/PQ-Zhang/CellStream.svg?logo=github&label=Stars)

- **[VCAgent]** `[Agent]` `[Virtual Cell]` `[Perturbation]` VCAgent: A Mutation-Guided Self-Reflective Agent Framework for Virtual Cell Modeling (**KDD 2026**) [[paper](https://doi.org/10.1145/3770855.3818989)] [[code](https://github.com/LZYBUPT/VCAgent)] ![GitHub stars](https://img.shields.io/github/stars/LZYBUPT/VCAgent.svg?logo=github&label=Stars)

- **[scMMGPT]** `[Foundation Model]` `[Multimodal]` `[Perturbation]` `[Representation Learning]` Language-Enhanced Representation Learning for Single-Cell Transcriptomics (**KDD 2026**) [[paper](https://doi.org/10.1145/3770855.3819031)] [[preprint](https://arxiv.org/abs/2503.09427)] [[code](https://github.com/segmenttree9/scMMGPT)] ![GitHub stars](https://img.shields.io/github/stars/segmenttree9/scMMGPT.svg?logo=github&label=Stars)

- **[URFPert]** `[Perturbation]` `[Gene Regulation]` URFPert: Unrolled Regulatory Flow Networks for Out-of-Distribution Single-Cell Perturbation Prediction (**IJCAI 2026**) [[paper](https://www.ijcai.org/proceedings/2026/534)] [[code](https://github.com/Jiniretttt/URFPert)] ![GitHub stars](https://img.shields.io/github/stars/Jiniretttt/URFPert.svg?logo=github&label=Stars)

- **[sc2Flow]** `[Perturbation]` sc2Flow: Mitigating Mean Prediction Bias in Single-Cell Perturbation with Dual-Stage Flow Matching (**IJCAI 2026**) [[paper](https://www.ijcai.org/proceedings/2026/757)]

- **[PertDCR]** `[Perturbation]` Predicting Context-Aware Transcriptional Responses to Unseen Genetic Perturbation Subject to Interactome Distance Constraints (**IJCAI 2026**) [[paper](https://www.ijcai.org/proceedings/2026/625)]

- **[HeurekaBench]** `[Agent]` `[Benchmark]` HeurekaBench: A Benchmarking Framework for AI Co-scientist (**ICLR 2026**) [[paper](https://iclr.cc/virtual/2026/poster/10008917)] [[preprint](https://arxiv.org/abs/2601.01678)] [[code](https://github.com/mlbio-epfl/HeurekaBench)] ![GitHub stars](https://img.shields.io/github/stars/mlbio-epfl/HeurekaBench.svg?logo=github&label=Stars)

- **[TarDis]** `[Representation Learning]` `[Perturbation]` TarDis: Achieving robust and structured disentanglement of multiple covariates (**Cell Systems 2026**) [[paper](https://doi.org/10.1016/j.cels.2026.101573)] [[preprint](https://doi.org/10.1101/2024.06.20.599903)] [[code](https://github.com/theislab/tardis)] ![GitHub stars](https://img.shields.io/github/stars/theislab/tardis.svg?logo=github&label=Stars)

- **[BEAR-GRN]** `[Gene Regulation]` `[Benchmark]` `[Evaluation & Measurement]` `[Multimodal]` BEAR-GRN: Systematic assessment of single-cell multi-omics-based gene regulatory network inference methods (**Nature Communications 2026**) [[paper](https://doi.org/10.1038/s41467-026-77838-w)] [[code](https://github.com/UzunLab/BEAR-GRN)] ![GitHub stars](https://img.shields.io/github/stars/UzunLab/BEAR-GRN.svg?logo=github&label=Stars)

- **[CellProphet]** `[Gene Regulation]` `[Perturbation]` `[Dynamics]` `[Virtual Cell]` A virtual-cell engine for dissecting dynamic gene regulatory network and in silico perturbation (**Cell Reports Methods 2026**) [[paper](https://doi.org/10.1016/j.crmeth.2026.101696)] [[code (project)](https://github.com/prsigma/CellProphet)] ![GitHub stars](https://img.shields.io/github/stars/prsigma/CellProphet.svg?logo=github&label=Stars)

- **[CellTRIP]** `[Virtual Cell]` `[World Model]` `[Dynamics]` `[Spatial]` Using multi-agent reinforcement learning to infer virtual cell models representing cell dynamics and interactions with CellTRIP (**Nature Computational Science 2026**) [[paper](https://doi.org/10.1038/s43588-026-01102-w)] [[preprint](https://doi.org/10.1101/2025.11.21.689815)] [[code (project)](https://github.com/Oafish1/CellTRIP)] ![GitHub stars](https://img.shields.io/github/stars/Oafish1/CellTRIP.svg?logo=github&label=Stars)

- **[CIMA]** `[Dataset]` `[Gene Regulation]` `[Foundation Model]` Chinese Immune Multi-Omics Atlas (**Science 2026**) [[paper](https://doi.org/10.1126/science.adt3130)] [[code](https://github.com/CIMA-Project/CIMA)] ![GitHub stars](https://img.shields.io/github/stars/CIMA-Project/CIMA.svg?logo=github&label=Stars)

- **[Co-Scientist]** `[Agent]` `[Related]` Accelerating scientific discovery with Co-Scientist (**Nature 2026**) [[paper](https://doi.org/10.1038/s41586-026-10644-y)]

- **[ERA]** `[Agent]` `[Related]` An AI system to help scientists write expert-level empirical software (**Nature 2026**) [[paper](https://doi.org/10.1038/s41586-026-10658-6)] [[preprint](https://doi.org/10.21203/rs.3.rs-7610233/v1)] [[code](https://github.com/google-research/era)] ![GitHub stars](https://img.shields.io/github/stars/google-research/era.svg?logo=github&label=Stars)

- **[HDMA]** `[Dataset]` `[Gene Regulation]` `[Multimodal]` Multiomics and deep learning dissect regulatory syntax in human development (**Nature 2026**) [[paper](https://doi.org/10.1038/s41586-026-10326-9)] [[code](https://github.com/GreenleafLab/HDMA)] ![GitHub stars](https://img.shields.io/github/stars/GreenleafLab/HDMA.svg?logo=github&label=Stars)

- **[iGOF-Perturb-seq]** `[Perturbation]` `[Dataset]` Mapping transcription factor functions in astrocytes using in vivo gain-of-function Perturb-seq (**Science 2026**) [[paper](https://doi.org/10.1126/science.adw2156)]

- **[PerturbFate]** `[Perturbation]` `[Dataset]` `[Multimodal]` `[Dynamics]` Mapping convergent regulators of melanoma drug resistance by PerturbFate (**Nature 2026**) [[paper](https://doi.org/10.1038/s41586-026-10367-0)] [[code](https://github.com/JunyueCaoLab/PerturbFate)] ![GitHub stars](https://img.shields.io/github/stars/JunyueCaoLab/PerturbFate.svg?logo=github&label=Stars)

- **[Robin]** `[Agent]` `[Related]` A multi-agent system for automating scientific discovery (**Nature 2026**) [[paper](https://doi.org/10.1038/s41586-026-10652-y)] [[code](https://github.com/Future-House/robin)] ![GitHub stars](https://img.shields.io/github/stars/Future-House/robin.svg?logo=github&label=Stars)

- **[Virtual Biotech]** `[Agent]` `[Related]` The Virtual Biotech: A multi-agent AI framework for therapeutic discovery and development (**Science 2026**) [[paper](https://doi.org/10.1126/science.aeg6779)] [[code (project)](https://github.com/harrisongzhang/TheVirtualBiotech)] ![GitHub stars](https://img.shields.io/github/stars/harrisongzhang/TheVirtualBiotech.svg?logo=github&label=Stars)

- **[weMERFISH atlas]** `[Spatial]` `[Dataset]` `[Dynamics]` Whole-embryo spatial transcriptomics at subcellular resolution from gastrulation to organogenesis (**Science 2026**) [[paper](https://doi.org/10.1126/science.adt3439)] [[preprint](https://doi.org/10.1101/2024.08.27.609868)] [[code (project)](https://github.com/yinan-wan0/weMERFISH)] ![GitHub stars](https://img.shields.io/github/stars/yinan-wan0/weMERFISH.svg?logo=github&label=Stars)

- **[PixNet]** `[Spatial]` `[Morphology]` `[Multimodal]` From Spots to Pixels: Dense Spatial Gene Expression Prediction from Histology Images (**CVPR 2026**) [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_From_Spots_to_Pixels_Dense_Spatial_Gene_Expression_Prediction_from_CVPR_2026_paper.html)] [[preprint](https://arxiv.org/abs/2503.01347)]

- **[C3R]** `[Morphology]` `[Representation Learning]` Building Robust Vision Encoders for Cross-Dataset Evaluation in Immunofluorescent Microscopy (**CVPR 2026**) [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Marikkar_Building_Robust_Vision_Encoders_for_Cross-Dataset_Evaluation_in_Immunofluorescent_Microscopy_CVPR_2026_paper.html)] [[preprint](https://arxiv.org/abs/2505.18745)]

- **[BiGMINT]** `[Morphology]` `[Protein]` `[Multimodal]` BiGMINT: Biologically-guided Hierarchical Multimodal Integration for Modeling Multiple Compound Activities in Drug Discovery (**CVPR 2026**) [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Pati_BiGMINT_Biologically-guided_Hierarchical_Multimodal_Integration_for_Modeling_Multiple_Compound_Activities_CVPR_2026_paper.html)]

- **[HINGE]** `[Spatial]` `[Morphology]` `[Foundation Model]` `[Multimodal]` Adapting a Pre-trained Single-Cell Foundation Model to Spatial Gene Expression Generation from Histology Images (**CVPR 2026**) [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Fang_Adapting_a_Pre-trained_Single-Cell_Foundation_Model_to_Spatial_Gene_Expression_CVPR_2026_paper.html)] [[preprint](https://arxiv.org/abs/2603.19766)] [[code](https://github.com/donghaifang/HINGE)] ![GitHub stars](https://img.shields.io/github/stars/donghaifang/HINGE.svg?logo=github&label=Stars)

- **[MCToGene]** `[Spatial]` `[Morphology]` `[Multimodal]` Predicting Spatial Transcriptomics from Histology Images via High-Order Multi-Cell Interaction Modeling (**CVPR 2026**) [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Sun_Predicting_Spatial_Transcriptomics_from_Histology_Images_via_High-Order_Multi-Cell_Interaction_CVPR_2026_paper.html)]

- **[KERNEL]** `[Morphology]` `[Gene Regulation]` `[Multimodal]` `[Perturbation]` Deciphering Genotype-Phenotype Mechanisms from High-Content Profiling via Knowledge-Guided Multi-modal Graph Learning (**CVPR 2026**) [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Lin_Deciphering_Genotype-Phenotype_Mechanisms_from_High-Content_Profiling_via_Knowledge-Guided_Multi-modal_Graph_CVPR_2026_paper.html)]

- **[MCD]** `[Spatial]` `[Protein]` `[Multimodal]` Controllable diffusion-based generation for multi-channel biological data (**ICLR 2026**) [[paper](https://iclr.cc/virtual/2026/poster/10007005)] [[preprint](https://arxiv.org/abs/2507.02902)] [[code](https://github.com/tansey-lab/MCD)] ![GitHub stars](https://img.shields.io/github/stars/tansey-lab/MCD.svg?logo=github&label=Stars)

- **[CLEF]** `[Dynamics]` `[Perturbation]` Controllable Sequence Editing for Biological and Clinical Trajectories (**ICLR 2026**) [[paper](https://iclr.cc/virtual/2026/poster/10008372)] [[preprint](https://arxiv.org/abs/2502.03569)] [[code](https://github.com/mims-harvard/CLEF)] ![GitHub stars](https://img.shields.io/github/stars/mims-harvard/CLEF.svg?logo=github&label=Stars)

- **[STAMP (spatial pathology)]** `[Spatial]` `[Morphology]` `[Multimodal]` `[Foundation Model]` `[Dataset]` Fusing Pixels and Genes: Spatially-Aware Learning in Computational Pathology (**ICLR 2026**) [[paper](https://iclr.cc/virtual/2026/poster/10006892)] [[preprint](https://arxiv.org/abs/2602.13944)] [[code](https://github.com/Hanminghao/STAMP)] ![GitHub stars](https://img.shields.io/github/stars/Hanminghao/STAMP.svg?logo=github&label=Stars)

- **[HistoPrism]** `[Spatial]` `[Morphology]` `[Multimodal]` `[Benchmark]` HistoPrism: Unlocking Functional Pathway Analysis from Pan-Cancer Histology via Gene Expression Prediction (**ICLR 2026**) [[paper](https://iclr.cc/virtual/2026/poster/10011361)] [[preprint](https://arxiv.org/abs/2601.21560)] [[code](https://github.com/susuhu/HistoPrism)] ![GitHub stars](https://img.shields.io/github/stars/susuhu/HistoPrism.svg?logo=github&label=Stars)

- **[Count Bridges]** `[Spatial]` Count Bridges enable Modeling and Deconvolving Transcriptomic Data (**ICLR 2026**) [[paper](https://iclr.cc/virtual/2026/poster/10011529)] [[preprint](https://arxiv.org/abs/2603.04730)] [[code](https://github.com/njwfish/count_bridges)] ![GitHub stars](https://img.shields.io/github/stars/njwfish/count_bridges.svg?logo=github&label=Stars)

- **[HDTree]** `[Dynamics]` `[Representation Learning]` HDTree: Generative Modeling of Cellular Hierarchies for Robust Lineage Inference (**ICML 2026**) [[paper](https://icml.cc/virtual/2026/poster/61839)] [[preprint](https://arxiv.org/abs/2506.23287)] [[code](https://github.com/zangzelin/code_HDTree_icml)] ![GitHub stars](https://img.shields.io/github/stars/zangzelin/code_HDTree_icml.svg?logo=github&label=Stars)

- **[FLAG]** `[Spatial]` `[Morphology]` `[Foundation Model]` `[Evaluation & Measurement]` FLAG: Foundation model representation with Latent diffusion Alignment via Graph for spatial gene expression prediction (**ICML 2026**) [[paper](https://icml.cc/virtual/2026/poster/60603)] [[preprint](https://arxiv.org/abs/2605.18055)] [[code](https://github.com/darkflash03/FLAG)] ![GitHub stars](https://img.shields.io/github/stars/darkflash03/FLAG.svg?logo=github&label=Stars)

- **[SupGCL]** `[Gene Regulation]` `[Perturbation]` `[Representation Learning]` Supervised Graph Contrastive Learning for Gene Regulatory Networks (**ICML 2026**) [[paper](https://icml.cc/virtual/2026/poster/66761)] [[preprint](https://arxiv.org/abs/2505.17786)] [[code](https://github.com/shobioinfo/SupGCL)] ![GitHub stars](https://img.shields.io/github/stars/shobioinfo/SupGCL.svg?logo=github&label=Stars)

- **[DC-W2S]** `[Perturbation]` `[Evaluation & Measurement]` DC-W2S: Dual-Consensus Weak-to-Strong Training for Reliable Process Reward Modeling in Biological Reasoning (**ICML 2026**) [[paper](https://icml.cc/virtual/2026/poster/64611)] [[preprint](https://arxiv.org/abs/2603.08095)]

- **[MMtSBM]** `[Dynamics]` Multi-marginal temporal Schrödinger Bridge Matching from unpaired data (**ICML 2026**) [[paper](https://icml.cc/virtual/2026/poster/64603)] [[preprint](https://arxiv.org/abs/2510.01894)] [[code](https://github.com/tgravier/MMDSBM-pytorch)] ![GitHub stars](https://img.shields.io/github/stars/tgravier/MMDSBM-pytorch.svg?logo=github&label=Stars)

- **[scDataset]** `[Tool]` scDataset: Scalable Data Loading for Deep Learning on Large-Scale Single-Cell Omics (**ICML 2026**) [[paper](https://icml.cc/virtual/2026/poster/64430)] [[preprint](https://arxiv.org/abs/2506.01883)] [[code](https://github.com/scDataset/scDataset)] ![GitHub stars](https://img.shields.io/github/stars/scDataset/scDataset.svg?logo=github&label=Stars)

- **[Wasserstein residuals (stitching)]** `[Dynamics]` Wasserstein residuals: Learning Gradient Flows from Population Dynamics (**NeurIPS 2026**) [[paper](https://neurips.cc/virtual/2026/poster/149651)] [[preprint](https://arxiv.org/abs/2607.04738)] [[code](https://github.com/BasisResearch/wasserstein-residuals)] ![GitHub stars](https://img.shields.io/github/stars/BasisResearch/wasserstein-residuals.svg?logo=github&label=Stars)

- **[SplineFlow]** `[Dynamics]` SplineFlow: Flow Matching for Dynamical Systems with B-Spline Interpolants (**NeurIPS 2026**) [[paper](https://neurips.cc/virtual/2026/poster/152305)] [[preprint](https://arxiv.org/abs/2601.23072)] [[code](https://github.com/santanurathod/SplineFlow)] ![GitHub stars](https://img.shields.io/github/stars/santanurathod/SplineFlow.svg?logo=github&label=Stars)

- **[scChord]** `[Protein]` `[Multimodal]` scChord: A Probabilistic Manifold Rectification Framework for RNA-to-Protein Translation (**ICML 2026**) [[paper](https://icml.cc/virtual/2026/poster/62160)] [[code](https://github.com/Jave-Zhang/scChord)] ![GitHub stars](https://img.shields.io/github/stars/Jave-Zhang/scChord.svg?logo=github&label=Stars)

- **[WLM (Wasserstein Lagrangian Mechanics)]** `[Dynamics]` A Call to Lagrangian Action: Learning Population Mechanics from Temporal Snapshots (**ICML 2026**) [[paper](https://icml.cc/virtual/2026/poster/64523)] [[preprint](https://arxiv.org/abs/2605.08550)] [[code](https://github.com/guanton/WLM)] ![GitHub stars](https://img.shields.io/github/stars/guanton/WLM.svg?logo=github&label=Stars)

- **[FlowCloud]** `[Spatial]` `[Dynamics]` FlowCloud: Learning Continuous Spatiotemporal Dynamics from Unpaired Sparse Point Cloud Snapshots (**ICML 2026**) [[paper](https://icml.cc/virtual/2026/poster/61921)] [[code](https://github.com/yinboliu-git/FlowCloud)] ![GitHub stars](https://img.shields.io/github/stars/yinboliu-git/FlowCloud.svg?logo=github&label=Stars)

- **[PACER]** `[Gene Regulation]` `[Perturbation]` PACER: Acyclic Causal Discovery from Large-scale Interventional Data (**ICML 2026**) [[paper](https://icml.cc/virtual/2026/poster/65660)] [[preprint](https://arxiv.org/abs/2605.15353)] [[code](https://github.com/mlbio-epfl/PACER)] ![GitHub stars](https://img.shields.io/github/stars/mlbio-epfl/PACER.svg?logo=github&label=Stars)

- **[OTP-FM]** `[Dynamics]` Multimarginal flow matching with optimal transport potentials (**ICML 2026**) [[paper](https://icml.cc/virtual/2026/poster/62108)] [[preprint](https://arxiv.org/abs/2606.05327)] [[code](https://github.com/Bexorg-Inc/OTP-FM)] ![GitHub stars](https://img.shields.io/github/stars/Bexorg-Inc/OTP-FM.svg?logo=github&label=Stars)

- **[ALI-CFM]** `[Dynamics]` `[Spatial]` Multi-Marginal Flow Matching with Adversarially Learnt Interpolants (**ICLR 2026**) [[paper](https://iclr.cc/virtual/2026/poster/10011048)] [[preprint](https://arxiv.org/abs/2510.01159)] [[code](https://github.com/mmacosha/adversarially-learned-interpolants)] ![GitHub stars](https://img.shields.io/github/stars/mmacosha/adversarially-learned-interpolants.svg?logo=github&label=Stars)

- **[FateSens]** `[Dynamics]` `[Gene Regulation]` Sensitivity analysis of cell fate trajectories from single-cell transcriptomics (**Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bioinformatics/btag473)] [[code](https://github.com/sashittal-group/FateSens)] ![GitHub stars](https://img.shields.io/github/stars/sashittal-group/FateSens.svg?logo=github&label=Stars)

- **[spaVelo]** `[Spatial]` `[Dynamics]` A dependency-aware deep generative model for inferring RNA velocity from spatial transcriptomics (**Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bioinformatics/btag270)] [[code](https://github.com/1062638515/spaVelo)] ![GitHub stars](https://img.shields.io/github/stars/1062638515/spaVelo.svg?logo=github&label=Stars)

- **[ARCADIA]** `[Spatial]` `[Protein]` `[Multimodal]` ARCADIA reveals spatially dependent transcriptional programs through integration of scRNA-seq and spatial proteomics (**Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bioinformatics/btag454)] [[preprint](https://doi.org/10.1101/2025.11.20.689521)] [[code](https://github.com/azizilab/ARCADIA_public)] ![GitHub stars](https://img.shields.io/github/stars/azizilab/ARCADIA_public.svg?logo=github&label=Stars)

- **[DRIFT (spatial diffusion)]** `[Spatial]` `[Foundation Model]` `[Representation Learning]` Diffusion-based representation integration for foundation models improves spatial transcriptomics analysis (**Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bioinformatics/btag259)] [[preprint](https://doi.org/10.1101/2025.11.20.689624)] [[code](https://github.com/rsinghlab/DRIFT)] ![GitHub stars](https://img.shields.io/github/stars/rsinghlab/DRIFT.svg?logo=github&label=Stars)

- **[CHMR]** `[Perturbation]` `[Morphology]` `[Multimodal]` `[Representation Learning]` Learning Cell-Aware Hierarchical Multi-Modal Representations for Robust Molecular Modeling (**AAAI 2026**) [[paper](https://doi.org/10.1609/aaai.v40i1.37027)] [[preprint](https://arxiv.org/abs/2511.21120)] [[code](https://github.com/limengran98/CHMR)] ![GitHub stars](https://img.shields.io/github/stars/limengran98/CHMR.svg?logo=github&label=Stars)

- **[CLM-Access]** `[Foundation Model]` `[Representation Learning]` CLM-Access: A Specialized Foundation Model for High-Dimensional Single-Cell ATAC-Seq Analysis (**AAAI 2026**) [[paper](https://doi.org/10.1609/aaai.v40i1.37046)] [[preprint](https://doi.org/10.1101/2025.08.10.669570)] [[code](https://github.com/HIM-AIM/CLM-Access)] ![GitHub stars](https://img.shields.io/github/stars/HIM-AIM/CLM-Access.svg?logo=github&label=Stars)

- **[PanFoMa]** `[Foundation Model]` `[Representation Learning]` `[Benchmark]` `[Dataset]` PanFoMa: A Lightweight Foundation Model and Benchmark for Pan-Cancer (**AAAI 2026**) [[paper](https://doi.org/10.1609/aaai.v40i1.37008)] [[preprint](https://arxiv.org/abs/2512.03111)]

- **[GATTACA]** `[Intervention Design]` `[Gene Regulation]` `[Dynamics]` The GATTACA Framework: Graph Neural Network-Based Reinforcement Learning for Controlling Biological Networks (**AAAI 2026**) [[paper](https://doi.org/10.1609/aaai.v40i2.37055)] [[preprint](https://arxiv.org/abs/2505.02712)] [[code](https://github.com/andrzejmizera/gattaca)] ![GitHub stars](https://img.shields.io/github/stars/andrzejmizera/gattaca.svg?logo=github&label=Stars)

- **[Gene Incremental Learning]** `[Foundation Model]` `[Benchmark]` `[Representation Learning]` Gene Incremental Learning for Single-Cell Transcriptomics (**AAAI 2026**) [[paper](https://doi.org/10.1609/aaai.v40i2.37062)] [[preprint](https://arxiv.org/abs/2511.13762)] [[code](https://github.com/simpleshinobu/scbenchmark)] ![GitHub stars](https://img.shields.io/github/stars/simpleshinobu/scbenchmark.svg?logo=github&label=Stars)

- **[GROVER]** `[Spatial]` `[Multimodal]` `[Morphology]` `[Representation Learning]` GROVER: Graph-guided Representation of Omics and Vision with Expert Regulation for Adaptive Spatial Multi-omics Fusion (**AAAI 2026**) [[paper](https://doi.org/10.1609/aaai.v40i2.37104)] [[preprint](https://arxiv.org/abs/2511.11730)] [[code](https://github.com/Xubin-s-Lab/GROVER)] ![GitHub stars](https://img.shields.io/github/stars/Xubin-s-Lab/GROVER.svg?logo=github&label=Stars)

- **[OrgaCast]** `[Dynamics]` `[Morphology]` `[World Model]` OrgaCast: A Trustworthy Spatiotemporal Diffusion Model for Fluorescence Organoid Forecasting (**AAAI 2026**) [[paper](https://doi.org/10.1609/aaai.v40i6.42405)] [[code](https://github.com/gdw00/OrgaCast-Code)] ![GitHub stars](https://img.shields.io/github/stars/gdw00/OrgaCast-Code.svg?logo=github&label=Stars)

- **[Concord (KDD 2026)]** `[Foundation Model]` `[Representation Learning]` Concord: Building Consensus Representations for Single Cells with Collaborative Random Projection (**KDD 2026**) [[paper](https://doi.org/10.1145/3770855.3818842)] [[code](https://github.com/Catchxu/Concord)] ![GitHub stars](https://img.shields.io/github/stars/Catchxu/Concord.svg?logo=github&label=Stars)

- **[GEARS-Spatial]** `[Spatial]` Geometry-First Generative Spatial Single-Cell Reconstruction (**KDD 2026**) [[paper](https://doi.org/10.1145/3770855.3818141)] [[preprint](https://arxiv.org/abs/2605.28200)] [[code](https://github.com/ehtesam3154/GEARS)] ![GitHub stars](https://img.shields.io/github/stars/ehtesam3154/GEARS.svg?logo=github&label=Stars)

- **[scMultiCRL]** `[Multimodal]` `[Representation Learning]` Hierarchical Causal Model for Multimodal Single-cell Data Integration and Prediction (**KDD 2026**) [[paper](https://doi.org/10.1145/3770855.3818884)] [[code](https://github.com/fdu-wangfeilab/scMultiCRL)] ![GitHub stars](https://img.shields.io/github/stars/fdu-wangfeilab/scMultiCRL.svg?logo=github&label=Stars)

- **[scCotag]** `[Multimodal]` `[Representation Learning]` `[Gene Regulation]` scCotag: Prior-Informed Co-Optimal Transport for Robust Single-Cell Multi-Omics Integration (**KDD 2026**) [[paper](https://doi.org/10.1145/3770855.3818921)] [[preprint](https://doi.org/10.64898/2025.12.11.693589)] [[code](https://github.com/YangLi122/scCotag)] ![GitHub stars](https://img.shields.io/github/stars/YangLi122/scCotag.svg?logo=github&label=Stars)

- **[EpiAwareNet]** `[Gene Regulation]` `[Multimodal]` Prior-Guided Multi-Omic Transformers for Single-Cell Gene Regulatory Network Inference (**KDD 2026**) [[paper](https://doi.org/10.1145/3770855.3818945)] [[preprint](https://arxiv.org/abs/2606.00685)] [[code](https://github.com/tianyang-x/EpiAwareNet_pub)] ![GitHub stars](https://img.shields.io/github/stars/tianyang-x/EpiAwareNet_pub.svg?logo=github&label=Stars)

- **[Active timepoint selection]** `[Dynamics]` `[Intervention Design]` Active Timepoint Selection for Learning Measure-Valued Trajectories (**ICML 2026**) [[paper](https://icml.cc/virtual/2026/poster/63179)] [[preprint](https://arxiv.org/abs/2605.30625)] [[code](https://github.com/nicolashuynh/active_wass)] ![GitHub stars](https://img.shields.io/github/stars/nicolashuynh/active_wass.svg?logo=github&label=Stars)

- **[CycleGRN]** `[Gene Regulation]` `[Dynamics]` CycleGRN: Inferring Gene Regulatory Networks from Cyclic Flow Dynamics in Single-Cell RNA-seq (**RECOMB 2026**) [[paper](https://recomb.org/recomb2026/accepted_papers.html)] [[preprint](https://doi.org/10.1101/2025.11.12.688126)] [[code](https://github.com/WenjunZHAOwO/CycleGRN)] ![GitHub stars](https://img.shields.io/github/stars/WenjunZHAOwO/CycleGRN.svg?logo=github&label=Stars)

- **[GeoAdvAE]** `[Morphology]` `[Multimodal]` `[Representation Learning]` Integrating morphology and gene expression in unpaired single-cell data using GeoAdvAE (**RECOMB 2026**) [[paper](https://recomb.org/recomb2026/accepted_papers.html)] [[preprint](https://doi.org/10.1101/2025.11.19.689368)] [[code](https://github.com/turbodu222/GeoAdVAE)] ![GitHub stars](https://img.shields.io/github/stars/turbodu222/GeoAdVAE.svg?logo=github&label=Stars)

- **[LineageMap]** `[Dynamics]` `[Spatial]` `[Multimodal]` Integrative Inference of Spatially Informed Cell Lineage Trees using LineageMap (**RECOMB 2026**) [[paper](https://recomb.org/recomb2026/accepted_papers.html)] [[preprint](https://doi.org/10.64898/2026.01.19.700383)] [[code](https://github.com/ZhangLabGT/LineageMap)] ![GitHub stars](https://img.shields.io/github/stars/ZhangLabGT/LineageMap.svg?logo=github&label=Stars)

- **[Cilantro-sl]** `[Perturbation]` `[Foundation Model]` Uncertainty-aware synthetic lethality prediction with pretrained foundation models (**RECOMB 2026**) [[paper](https://recomb.org/recomb2026/accepted_papers.html)] [[preprint](https://doi.org/10.64898/2026.02.25.708096)]

- **[Activated Cell Painting]** `[Dataset]` `[Morphology]` `[Perturbation]` Cell Painting in activated cells illuminates phenotypic dark space and drug mechanisms of action (**Nature Communications 2026**) [[paper](https://doi.org/10.1038/s41467-026-76252-6)] [[code](https://github.com/LokeyLab/HistDiff_standalone)] ![GitHub stars](https://img.shields.io/github/stars/LokeyLab/HistDiff_standalone.svg?logo=github&label=Stars) [[quality-control code](https://doi.org/10.5281/zenodo.19410518)]

- **[APOLLO]** `[Multimodal]` `[Representation Learning]` `[Morphology]` Partially shared multi-modal embedding learns holistic representation of cell state (**Nature Computational Science 2026**) [[paper](https://doi.org/10.1038/s43588-025-00948-w)] [[code](https://github.com/uhlerlab/APOLLO)] ![GitHub stars](https://img.shields.io/github/stars/uhlerlab/APOLLO.svg?logo=github&label=Stars)

- **[BioMaster]** `[Agent]` `[Tool]` BioMaster: Multi-agent system for automated bioinformatics analysis workflow (**Patterns 2026**) [[paper](https://doi.org/10.1016/j.patter.2026.101611)] [[code](https://github.com/ai4nucleome/BioMaster)] ![GitHub stars](https://img.shields.io/github/stars/ai4nucleome/BioMaster.svg?logo=github&label=Stars)

- **[BioMedAgent]** `[Agent]` `[Benchmark]` Empowering AI data scientists using a multi-agent LLM framework with self-evolving capabilities for autonomous, tool-aware biomedical data analyses (**Nature Biomedical Engineering 2026**) [[paper](https://doi.org/10.1038/s41551-026-01634-6)] [[code](https://github.com/BOBQWERA/BioMedAgent)] ![GitHub stars](https://img.shields.io/github/stars/BOBQWERA/BioMedAgent.svg?logo=github&label=Stars)

- **[Brieflow]** `[Morphology]` `[Perturbation]` `[Tool]` Brieflow: an integrated computational pipeline for high-throughput analysis of optical pooled screening data (**Nature Communications 2026**) [[paper](https://doi.org/10.1038/s41467-026-73643-7)] [[code](https://github.com/cheeseman-lab/brieflow)] ![GitHub stars](https://img.shields.io/github/stars/cheeseman-lab/brieflow.svg?logo=github&label=Stars)

- **[Cardiopedia-Ligand]** `[Dataset]` `[Perturbation]` Cardiopedia-Ligand: A ligand-receptor perturbation atlas of human cardiac organoid function and transcriptional state (**Cell Stem Cell 2026**) [[paper](https://doi.org/10.1016/j.stem.2026.07.004)]

- **[CREsted]** `[Gene Regulation]` `[Tool]` CREsted: modeling genomic and synthetic cell-type-specific enhancers across tissues and species (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03057-2)] [[code](https://github.com/aertslab/CREsted)] ![GitHub stars](https://img.shields.io/github/stars/aertslab/CREsted.svg?logo=github&label=Stars)

- **[Deep-Phase]** `[Morphology]` `[Perturbation]` Deep learning of functional perturbations from condensate morphology (**Cell 2026**) [[paper](https://doi.org/10.1016/j.cell.2026.05.010)] [[code (project)](https://github.com/SoftLivingMatter/Deep-Phase)] ![GitHub stars](https://img.shields.io/github/stars/SoftLivingMatter/Deep-Phase.svg?logo=github&label=Stars)

- **[DeepDive]** `[Representation Learning]` `[Perturbation]` Disentangling covariate effects on single-cell-resolved epigenomes with DeepDive (**Patterns 2026**) [[paper](https://doi.org/10.1016/j.patter.2026.101589)] [[code](https://github.com/madsen-lab/DeepDive)] ![GitHub stars](https://img.shields.io/github/stars/madsen-lab/DeepDive.svg?logo=github&label=Stars)

- **[DGAT]** `[Spatial]` `[Protein]` `[Multimodal]` DGAT: a dual-graph attention network for inferring spatial protein landscapes from transcriptomics (**Nature Communications 2026**) [[paper](https://doi.org/10.1038/s41467-026-73114-z)] [[code](https://github.com/osmanbeyoglulab/DGAT)] ![GitHub stars](https://img.shields.io/github/stars/osmanbeyoglulab/DGAT.svg?logo=github&label=Stars)

- **[FineST]** `[Spatial]` `[Morphology]` `[Multimodal]` FineST: contrastive learning integrates histology and spatial transcriptomics for nuclei-resolved ligand-receptor analysis (**Nature Communications 2026**) [[paper](https://doi.org/10.1038/s41467-026-70528-7)] [[code](https://github.com/StatBiomed/FineST)] ![GitHub stars](https://img.shields.io/github/stars/StatBiomed/FineST.svg?logo=github&label=Stars)

- **[Generative cell dynamics review]** `[Review]` `[Dynamics]` Generative models of cell dynamics: from Neural ODEs to flow matching (**Communications Biology 2026**) [[paper](https://doi.org/10.1038/s42003-026-09758-w)]

- **[GenOT]** `[Spatial]` `[Dynamics]` GenOT: generative optimal transport enables spatiotemporal interpolation and generation in cross-platform spatial transcriptomics (**Genome Biology 2026**) [[paper](https://doi.org/10.1186/s13059-026-04166-z)] [[code](https://github.com/wrab12/GenOT)] ![GitHub stars](https://img.shields.io/github/stars/wrab12/GenOT.svg?logo=github&label=Stars)

- **[HESpotEx]** `[Spatial]` `[Morphology]` `[Multimodal]` HESpotEx: a dual-stream deep learning framework for spot-level gene expression prediction from histological images (**Nature Computational Science 2026**) [[paper](https://doi.org/10.1038/s43588-026-00992-0)] [[code (project)](https://github.com/wwYinYin/HESpotEx)] ![GitHub stars](https://img.shields.io/github/stars/wwYinYin/HESpotEx.svg?logo=github&label=Stars)

- **[Image-based profiling review]** `[Review]` `[Morphology]` Progress and new challenges in image-based profiling (**Molecular Systems Biology 2026**) [[paper](https://doi.org/10.1038/s44320-026-00197-7)]

- **[MICON]** `[Morphology]` `[Multimodal]` `[Perturbation]` `[Representation Learning]` Integrating chemical structures as treatments improves representations of microscopy images for morphological profiling (**PLOS Computational Biology 2026**) [[paper](https://doi.org/10.1371/journal.pcbi.1014483)] [[code](https://github.com/microsoft/MICON)] ![GitHub stars](https://img.shields.io/github/stars/microsoft/MICON.svg?logo=github&label=Stars)

- **[MultiSP]** `[Spatial]` `[Multimodal]` `[Representation Learning]` MultiSP deciphers tissue structure and multicellular communication from spatial multi-omics data (**Cell Genomics 2026**) [[paper](https://doi.org/10.1016/j.xgen.2026.101141)] [[code](https://github.com/jinworks/MultiSP)] ![GitHub stars](https://img.shields.io/github/stars/jinworks/MultiSP.svg?logo=github&label=Stars)

- **[NicheTrans]** `[Spatial]` `[Multimodal]` `[Representation Learning]` NicheTrans: spatial-aware cross-omics translation (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03153-3)] [[code](https://github.com/YSTLab/NicheTrans)] ![GitHub stars](https://img.shields.io/github/stars/YSTLab/NicheTrans.svg?logo=github&label=Stars)

- **[NuSPIRe]** `[Morphology]` `[Spatial]` `[Foundation Model]` Self-supervised pretraining with NuSPIRe unlocks nuclear morphology-driven insights in spatial omics (**Genome Biology 2026**) [[paper](https://doi.org/10.1186/s13059-026-03987-2)] [[code (project)](https://github.com/lee99118/NuSPIRe)] ![GitHub stars](https://img.shields.io/github/stars/lee99118/NuSPIRe.svg?logo=github&label=Stars)

- **[Organoid secretome dictionary]** `[Dataset]` `[Perturbation]` Dictionary of human intestinal organoid responses to secreted niche factors at single cell resolution (**Nature Communications 2026**) [[paper](https://doi.org/10.1038/s41467-025-68247-6)] [[code](https://github.com/Genentech/secretome_dictionary)] ![GitHub stars](https://img.shields.io/github/stars/Genentech/secretome_dictionary.svg?logo=github&label=Stars)

- **[Paper2Agent]** `[Agent]` `[Tool]` `[Related]` Reimagining research papers as interactive and reliable AI agents (**Nature 2026**) [[paper](https://doi.org/10.1038/s41586-026-11044-y)] [[code](https://github.com/jmiao24/Paper2Agent)] ![GitHub stars](https://img.shields.io/github/stars/jmiao24/Paper2Agent.svg?logo=github&label=Stars)

- **[Path2Space]** `[Spatial]` `[Morphology]` `[Multimodal]` AI-predicted spatial transcriptomics unlocks breast cancer biomarkers from pathology (**Cell 2026**) [[paper](https://doi.org/10.1016/j.cell.2026.04.023)] [[code](https://github.com/eldadshulman/path2space-companion)] ![GitHub stars](https://img.shields.io/github/stars/eldadshulman/path2space-companion.svg?logo=github&label=Stars)

- **[Perturb-DBiT]** `[Spatial]` `[Perturbation]` `[Dataset]` Large-scale, spatially resolved panoramic CRISPR screening in native tissue environments using Perturb-DBiT (**Nature Biotechnology 2026**) [[paper](https://doi.org/10.1038/s41587-026-03127-y)] [[preprint](https://doi.org/10.21203/rs.3.rs-6481967/v1)] [[code (project)](https://github.com/abaysoy/Perturb_DBiT)] ![GitHub stars](https://img.shields.io/github/stars/abaysoy/Perturb_DBiT.svg?logo=github&label=Stars)

- **[scE2G]** `[Gene Regulation]` `[Multimodal]` Mapping enhancer–gene regulatory interactions from single-cell data (**Nature Genetics 2026**) [[paper](https://doi.org/10.1038/s41588-026-02695-8)] [[code](https://github.com/EngreitzLab/scE2G)] ![GitHub stars](https://img.shields.io/github/stars/EngreitzLab/scE2G.svg?logo=github&label=Stars)

- **[sCellST]** `[Spatial]` `[Morphology]` sCellST predicts single-cell gene expression from H& E images (**Nature Communications 2026**) [[paper](https://doi.org/10.1038/s41467-025-67965-1)] [[code](https://github.com/sysbio-curie/sCellST)] ![GitHub stars](https://img.shields.io/github/stars/sysbio-curie/sCellST.svg?logo=github&label=Stars)

- **[scMagnify]** `[Gene Regulation]` `[Dynamics]` `[Multimodal]` Decomposing multi-scale dynamic regulation from single-cell multiomics with scMagnify (**Nature Communications 2026**) [[paper](https://doi.org/10.1038/s41467-026-78441-9)] [[code](https://github.com/LiHongCSBLab/scMagnify)] ![GitHub stars](https://img.shields.io/github/stars/LiHongCSBLab/scMagnify.svg?logo=github&label=Stars)

- **[SecAct]** `[Spatial]` `[Protein]` `[Tool]` Inference of secreted protein signaling activities in intercellular communication (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03172-0)] [[code](https://github.com/data2intelligence/SecAct)] ![GitHub stars](https://img.shields.io/github/stars/data2intelligence/SecAct.svg?logo=github&label=Stars)

- **[SOCS]** `[Spatial]` `[Dynamics]` Accurate trajectory inference in time-series spatial transcriptomics with structurally-constrained optimal transport (**Nature Communications 2026**) [[paper](https://doi.org/10.1038/s41467-026-74927-8)] [[code](https://github.com/algo-bio-lab/SOCS)] ![GitHub stars](https://img.shields.io/github/stars/algo-bio-lab/SOCS.svg?logo=github&label=Stars)

- **[Spatial CCI benchmark]** `[Spatial]` `[Benchmark]` `[Evaluation & Measurement]` Benchmarking tools for deciphering cellular crosstalk in spatially-resolved transcriptomics (**Genome Biology 2026**) [[paper](https://doi.org/10.1186/s13059-026-04063-5)]

- **[STADiffuser]** `[Spatial]` `[Representation Learning]` `[Tool]` STADiffuser: high-fidelity simulation and full-view 3D modeling of spatial transcriptomics (**Nature Communications 2026**) [[paper](https://doi.org/10.1038/s41467-026-76829-1)] [[code](https://github.com/zhanglabtools/STADiffuser)] ![GitHub stars](https://img.shields.io/github/stars/zhanglabtools/STADiffuser.svg?logo=github&label=Stars)

- **[stPainter]** `[Spatial]` `[Representation Learning]` Enhancing pan-cancer spatial transcriptomics at single-cell resolution with stPainter (**Nature Communications 2026**) [[paper](https://doi.org/10.1038/s41467-026-76552-x)] [[code](https://github.com/yyh030806/stPainter)] ![GitHub stars](https://img.shields.io/github/stars/yyh030806/stPainter.svg?logo=github&label=Stars)

- **[XChrom]** `[Gene Regulation]` `[Multimodal]` XChrom: A Cross‐Cell Chromatin Accessibility Prediction Model Integrating Genomic Sequence and Cellular Context (**Advanced Science 2026**) [[paper](https://doi.org/10.1002/advs.78456)] [[code](https://github.com/Miaoyuanyuan777/XChrom)] ![GitHub stars](https://img.shields.io/github/stars/Miaoyuanyuan777/XChrom.svg?logo=github&label=Stars)

- **[4D-CARDIOSPACE]** `[Spatial]` `[Dataset]` `[Multimodal]` `[Dynamics]` 4D Spatiotemporal Multiomic Analyses Reveal Morphogenetic Mechanisms Forming the Early Mammalian Heart (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.12.10.773117)]

- **[Devo]** `[World Model]` `[Dynamics]` `[Perturbation]` `[Virtual Cell]` Devo: A spatiotemporal world model of cell state across development and disease (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.12.13.773672)] [[code](https://github.com/siyuh/Devo)] ![GitHub stars](https://img.shields.io/github/stars/siyuh/Devo.svg?logo=github&label=Stars) [[Arc Institute post](https://arcinstitute.org/news/devo)] [[reproduction pipelines](https://github.com/zhoujt1994/devo_paper)]

- **[HiGPA]** `[Dataset]` `[Perturbation]` `[Gene Regulation]` A genome-scale siRNA perturbation atlas mapped by HiMAP-seq (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.12.07.771289)] [[code (project)](https://github.com/Wang-lab302/HiGPA)] ![GitHub stars](https://img.shields.io/github/stars/Wang-lab302/HiGPA.svg?logo=github&label=Stars)

- **[OPS multimodal atlas]** `[Morphology]` `[Perturbation]` `[Dataset]` `[Multimodal]` A multimodal perturbation atlas defines the phenotypic resolution of cellular morphology (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.06.01.728087)] [[code](https://github.com/czbiohub-sf/ops-paper-analysis)] ![GitHub stars](https://img.shields.io/github/stars/czbiohub-sf/ops-paper-analysis.svg?logo=github&label=Stars)

- **[ReconEval]** `[Benchmark]` `[Evaluation & Measurement]` `[Representation Learning]` `[Perturbation]` `[Foundation Model]` Benchmarking gene expression reconstruction from single-cell latent representations (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.06.15.731445)] [[code](https://github.com/theislab/ReconEval)] ![GitHub stars](https://img.shields.io/github/stars/theislab/ReconEval.svg?logo=github&label=Stars)

- **[X-Cell]** `[Perturbation]` `[Foundation Model]` `[Dataset]` X-Cell: Scaling Causal Perturbation Prediction Across Diverse Cellular Contexts via Diffusion Language Models (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.03.18.712807)] [[code](https://github.com/Xaira-Therapeutics/X-Cell)] ![GitHub stars](https://img.shields.io/github/stars/Xaira-Therapeutics/X-Cell.svg?logo=github&label=Stars) [[project](https://xaira-therapeutics.github.io/X-Cell)]

- **[SPORE]** `[Foundation Model]` `[Representation Learning]` SPORE: Semantic-Aware Global Post-Training for Reusable Single-Cell Representations (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2612.34783)] [[code](https://github.com/ZhuLab-Fudan/SPORE)] ![GitHub stars](https://img.shields.io/github/stars/ZhuLab-Fudan/SPORE.svg?logo=github&label=Stars)

- **[Autism CRISPRi atlas]** `[Dataset]` `[Perturbation]` Systematic CRISPRi perturbation of 1,408 autism risk genes maps multilevel transcriptional convergence in human cortical neurons (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.09.02.748925)]

- **[CompBioBench]** `[Agent]` `[Benchmark]` `[Evaluation & Measurement]` Agentic systems are adept at solving well-scoped, verifiable problems in computational biology (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.04.06.716850)] [[code (project)](https://github.com/Genentech/compbiobench-runner)] ![GitHub stars](https://img.shields.io/github/stars/Genentech/compbiobench-runner.svg?logo=github&label=Stars) [[dataset](https://huggingface.co/collections/Genentech/compbiobench-v1)]

- **[H2O]** `[Spatial]` `[Morphology]` `[Foundation Model]` `[Multimodal]` H2O: A Foundation Model Bridging Histopathology to Spatial Multi-Omics Profiling (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.04.21.717342)] [[code (project)](https://github.com/TencentAILabHealthcare/H2O)] ![GitHub stars](https://img.shields.io/github/stars/TencentAILabHealthcare/H2O.svg?logo=github&label=Stars)

- **[M3A]** `[Agent]` `[Evaluation & Measurement]` `[Multimodal]` Evaluating agentic AI for biological discovery in autonomous and copilot settings (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.06.04.729919)] [[code](https://github.com/vanallenlab/agentic-ai-codebase)] ![GitHub stars](https://img.shields.io/github/stars/vanallenlab/agentic-ai-codebase.svg?logo=github&label=Stars)

- **[MERFISH pooled screen]** `[Spatial]` `[Perturbation]` `[Dataset]` `[Morphology]` MERFISH-based pooled genetic screening reveals cell non-autonomous phenotypes in intact tissue (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.10.06.756924)]

- **[MorphCell]** `[Morphology]` `[Representation Learning]` `[Foundation Model]` MorphCell learns interpretable shape representations of 3D cellular morphology (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.09.17.752374)] [[code](https://github.com/Visytudz/MorphCell)] ![GitHub stars](https://img.shields.io/github/stars/Visytudz/MorphCell.svg?logo=github&label=Stars)

- **[Navigo]** `[Dynamics]` `[Perturbation]` `[World Model]` Generative Modeling of Mouse Embryogenesis for Fate and Disease Prediction (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.06.18.733286)] [[code](https://github.com/aristoteleo/Navigo-release)] ![GitHub stars](https://img.shields.io/github/stars/aristoteleo/Navigo-release.svg?logo=github&label=Stars)

- **[ORBIS]** `[Spatial]` Generative 3D Spatial Reconstruction of Cellular Organization from Single-Cell Expression (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.11.05.764656)] [[code](https://github.com/ehtesam3154/ORBIS)] ![GitHub stars](https://img.shields.io/github/stars/ehtesam3154/ORBIS.svg?logo=github&label=Stars)

- **[Perturb-Tags]** `[Spatial]` `[Perturbation]` `[Dataset]` `[Multimodal]` Spatial multi-omic profiling of non-autonomous transcriptomic and epigenomic responses to genetic perturbation (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.11.12.766149)]

- **[RADF]** `[Spatial]` `[Perturbation]` RADF: Reference-Anchored Dynamic Flow for Spatial Perturbation Profile Completion (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.08.20.745474)]

- **[SpatialDataAgent-DB]** `[Spatial]` `[Dataset]` `[Agent]` `[Morphology]` An agent-built, verified atlas of public spatial transcriptomics shows that breadth across studies drives transfer and reproducibility (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.05.27.727615)] [[code](https://github.com/Biogod2020/spatial-data-agent-db)] ![GitHub stars](https://img.shields.io/github/stars/Biogod2020/spatial-data-agent-db.svg?logo=github&label=Stars)

- **[SpatialFusion]** `[Spatial]` `[Morphology]` `[Foundation Model]` `[Multimodal]` SpatialFusion: A lightweight multimodal foundation model for pathway-informed spatial niche mapping (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.03.16.712056)] [[code](https://github.com/uhlerlab/spatialfusion)] ![GitHub stars](https://img.shields.io/github/stars/uhlerlab/spatialfusion.svg?logo=github&label=Stars)

- **[TMEformer]** `[Spatial]` `[Foundation Model]` `[Perturbation]` Mapping Tumor-Microenvironment dependencies with TMEformer: A spatial foundation framework enabling in silico perturbation (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.05.17.725770)] [[code (project)](https://github.com/lishensuo/tmeformer)] ![GitHub stars](https://img.shields.io/github/stars/lishensuo/tmeformer.svg?logo=github&label=Stars)

- **[VIPerturb-seq]** `[Perturbation]` `[Dataset]` Genome-wide single-cell perturbation screens with VIPerturb-seq (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.02.12.705613)]

- **[SAVE]** `[Perturbation]` `[Representation Learning]` `[Tool]` SAVE: A Generalizable Framework for Multi-Condition Single-Cell Generation with Gene Block Attention (**ICLR 2026**) [[paper](https://openreview.net/forum?id=l7QEoK4uDP)] [[preprint](https://arxiv.org/abs/2604.16776)] [[code](https://github.com/fdu-wangfeilab/sc-save)] ![GitHub stars](https://img.shields.io/github/stars/fdu-wangfeilab/sc-save.svg?logo=github&label=Stars) [[project](https://save.argonx.dev)] [[PyPI](https://pypi.org/project/sc-save/)] [[demo](https://huggingface.co/spaces/ArGoN1/sc-save-demo)]

- **[MetaChat]** `[Spatial]` `[Multimodal]` `[Tool]` Screening spatial metabolic communication of cells from spatial multi-omics with MetaChat (**Molecular Systems Biology 2026**) [[paper](https://doi.org/10.1038/s44320-026-00259-w)] [[code (project)](https://github.com/SonghaoLuo/MetaChat)] ![GitHub stars](https://img.shields.io/github/stars/SonghaoLuo/MetaChat.svg?logo=github&label=Stars)

- **[mirCCC]** `[Gene Regulation]` `[Representation Learning]` mirCCC: Repression-aware graph learning for miRNA-mediated cell-cell communication inference (**PLOS Computational Biology 2026**) [[paper](https://doi.org/10.1371/journal.pcbi.1014494)] [[code (project)](https://github.com/yfchen801/mirCCC)] ![GitHub stars](https://img.shields.io/github/stars/yfchen801/mirCCC.svg?logo=github&label=Stars)

- **[XenoComm]** `[Gene Regulation]` Identifying cross-species communication with XenoComm (**Genome Biology 2026**) [[paper](https://doi.org/10.1186/s13059-026-04381-8)] [[code (project)](https://github.com/bwalker1/xenocomm)] ![GitHub stars](https://img.shields.io/github/stars/bwalker1/xenocomm.svg?logo=github&label=Stars)

- **[HoloTea]** `[Spatial]` `[Morphology]` `[Multimodal]` 3D-Guided Scalable Flow Matching for Generating Volumetric Tissue Spatial Transcriptomics from Serial Histology (**MLCB 2026**) [[paper](https://arxiv.org/abs/2511.14613)] [[code](https://github.com/Lotfollahi-lab/HoloTea)] ![GitHub stars](https://img.shields.io/github/stars/Lotfollahi-lab/HoloTea.svg?logo=github&label=Stars)

- **[IDER]** `[Spatial]` `[Morphology]` `[Multimodal]` `[Evaluation & Measurement]` Preserving DEG Rankings for Gene Discovery in Histology-Based Spatial Gene Expression Prediction (**NeurIPS 2026**) [[paper](https://neurips.cc/virtual/2026/poster/151825)] [[preprint](https://arxiv.org/abs/2609.33928)] [[code](https://github.com/Shiku-Kaito/IDER)] ![GitHub stars](https://img.shields.io/github/stars/Shiku-Kaito/IDER.svg?logo=github&label=Stars) [[project](https://shiku-kaito.github.io/IDER-project-page/)]

- **[tNTK]** `[Perturbation]` `[Intervention Design]` Active Learning of Conditional Generative Models via the Transport Neural Tangent Kernel (**NeurIPS 2026**) [[paper](https://neurips.cc/virtual/2026/poster/151935)] [[preprint](https://arxiv.org/abs/2610.35652)] [[code](https://github.com/biologicalML/transport_ntk)] ![GitHub stars](https://img.shields.io/github/stars/biologicalML/transport_ntk.svg?logo=github&label=Stars)

- **[EntangledSBM]** `[Perturbation]` `[Dynamics]` Entangled Schrödinger Bridge Matching (**NeurIPS 2026**) [[paper](https://neurips.cc/virtual/2026/poster/150910)] [[preprint](https://arxiv.org/abs/2511.07406)] [[code](https://github.com/sophtang/EntangledSBM)] ![GitHub stars](https://img.shields.io/github/stars/sophtang/EntangledSBM.svg?logo=github&label=Stars) [[project](https://sophtang.github.io/entangledsbm/)]

- **[M2M Transformers]** `[Perturbation]` Measure-to-measure Regression with Transformers (**NeurIPS 2026**) [[paper](https://neurips.cc/virtual/2026/poster/153179)] [[preprint](https://arxiv.org/abs/2605.28075)] [[code](https://github.com/Matthew-Vandergrift/m2m-transformers)] ![GitHub stars](https://img.shields.io/github/stars/Matthew-Vandergrift/m2m-transformers.svg?logo=github&label=Stars)

- **[Cross-panel cytometry pretraining]** `[Foundation Model]` `[Protein]` `[Representation Learning]` `[Evaluation & Measurement]` Does Cross-Panel Pretraining Transfer Under Marker Heterogeneity? A Large-Scale Empirical Study in Clinical Flow Cytometry (**NeurIPS 2026**) [[paper](https://neurips.cc/virtual/2026/poster/153804)] [[preprint](https://arxiv.org/abs/2612.01058)] [[code](https://doi.org/10.5281/zenodo.23787478)]

- **[CellFluent]** `[Morphology]` `[Perturbation]` `[Multimodal]` CellFluent: Unifying Cell Image Understanding and Generation (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2612.05394)]

- **[fatescore]** `[Dynamics]` `[Evaluation & Measurement]` `[Benchmark]` Does Agreement with Clonal Fate Measure Inferred Cell Dynamics? (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2611.36326)] [[code](https://github.com/xuanruihuang/fatescore)] ![GitHub stars](https://img.shields.io/github/stars/xuanruihuang/fatescore.svg?logo=github&label=Stars)

- **[ESFM]** `[Dynamics]` ESFM: Reconstructing Unbalanced Dynamics via Reduction and Extended-Space Flow Matching (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2611.36810)]

- **[Tessera]** `[Spatial]` `[Representation Learning]` Spatially Informed and Direction Sensitive Representation Learning for Spatial Transcriptomics (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2610.28579)]

- **[Pathology FMs for single-cell ST]** `[Spatial]` `[Morphology]` `[Multimodal]` `[Foundation Model]` Predicting Single-Cell Spatial Gene Expression from H&E using Pathology Foundation Models (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2611.13649)] [[project](https://he2sc-st.github.io/)]

- **[Phenotype-surrogate encoder audit]** `[Morphology]` `[Perturbation]` `[Evaluation & Measurement]` Can phenotypic activity be predicted without experimental readouts? (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2610.07997)] [[code](https://github.com/cctelio/predicting-phenotypic-activity)] ![GitHub stars](https://img.shields.io/github/stars/cctelio/predicting-phenotypic-activity.svg?logo=github&label=Stars)

- **[Evidence-grounded agent evaluation]** `[Agent]` `[Evaluation & Measurement]` Are We Measuring Scientific Intelligence? Rethinking the Evaluation of AI Scientists (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2610.04915)]

- **[SpatialCell-JEPA]** `[Morphology]` `[Spatial]` `[JEPA]` `[Foundation Model]` `[Evaluation & Measurement]` SpatialCell-JEPA: do pathology foundation-model cell embeddings already encode neighborhood context? (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2612.06501)] [[code](https://github.com/hwanglab/SpatialCell-JEPA)] ![GitHub stars](https://img.shields.io/github/stars/hwanglab/SpatialCell-JEPA.svg?logo=github&label=Stars)

- **[MSC Response Benchmark]** `[Evaluation & Measurement]` `[Foundation Model]` `[Benchmark]` `[Perturbation]` Measured responses outperform an in-context single-cell foundation model in primary human cells (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.12.04.771302)]

- **[RNA Velocity Metric Study]** `[Evaluation & Measurement]` `[Dynamics]` What cross-boundary direction and intra-cluster coherence actually measure in RNA velocity benchmarks (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.12.04.771427)]

- **[KQE-FM]** `[Foundation Model]` `[Representation Learning]` `[Evaluation & Measurement]` KQE-FM: a training-free quantum foundation model for reproducible single-cell discovery (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2612.08567)] [[code](https://github.com/hank08819/QFM)] ![GitHub stars](https://img.shields.io/github/stars/hank08819/QFM.svg?logo=github&label=Stars) [[underlying package (scKQE-2)](https://github.com/hank08819/scKQE-2)]

- **[XChroma]** `[Gene Regulation]` `[Perturbation]` High-resolution prediction and in silico mutagenesis of 3D genome structure in unseen cell types (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.12.04.771483)] [[code](https://github.com/ahansenlab/XChroma)] ![GitHub stars](https://img.shields.io/github/stars/ahansenlab/XChroma.svg?logo=github&label=Stars) [[web server](https://xchroma.ai)]

- **[SpatialCausal]** `[Spatial]` `[Evaluation & Measurement]` `[Tool]` Disentangling the causal roles of cell state and abundance in spatial omics (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2612.11625)] [[code](https://github.com/AsiaeeLab/spatialcausal)] ![GitHub stars](https://img.shields.io/github/stars/AsiaeeLab/spatialcausal.svg?logo=github&label=Stars)

- **[Zo-1]** `[Perturbation]` Retrieval, not pretraining: Zo-1 sets the state of the art in single-cell perturbation prediction (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2612.04139)]

- **[SCAPE]** `[Perturbation]` `[Evaluation & Measurement]` `[Virtual Cell]` Sampling-Calibrated Adjustment of Perturbation Effects harmonizes Perturb-Seq datasets and improves Virtual Cell models (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.11.30.769898)] [[code (project)](https://github.com/turbine-ai/SCAPE-public)] ![GitHub stars](https://img.shields.io/github/stars/turbine-ai/SCAPE-public.svg?logo=github&label=Stars)

- **[COMET]** `[Dynamics]` `[Gene Regulation]` `[Multimodal]` COMET: Inferring Cell-State Transitions and Gene Regulatory Networks from Unpaired Single-Cell Multiomics (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.11.30.770306)] [[code (project)](https://github.com/azizilab/COMET)] ![GitHub stars](https://img.shields.io/github/stars/azizilab/COMET.svg?logo=github&label=Stars)

- **[HeteroST]** `[Spatial]` `[Morphology]` `[Multimodal]` `[Protein]` Uncertainty-Aware Heterogeneous Graph Learning for Spatial Transcriptomics Prediction from Histology (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2612.07070)]

- **[AlphaGemini]** `[Benchmark]` `[Foundation Model]` `[Gene Regulation]` `[Tool]` Advancing gene regulatory network inference with a lightweight genomic foundation model (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.12.02.770952)] [[code (project)](https://github.com/regulatory-genomics/s2fgrn)] ![GitHub stars](https://img.shields.io/github/stars/regulatory-genomics/s2fgrn.svg?logo=github&label=Stars)

- **[TusoAI]** `[Agent]` `[Perturbation]` `[Spatial]` `[Gene Regulation]` Towards automated development of computational biology methods (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.12.01.770660)] [[code (project)](https://github.com/Alistair-Turcan/TusoAI)] ![GitHub stars](https://img.shields.io/github/stars/Alistair-Turcan/TusoAI.svg?logo=github&label=Stars) [[TusoAI-developed methods](https://github.com/Alistair-Turcan/TusoAI-Paper)] [[earlier version (arXiv)](https://arxiv.org/abs/2509.23986)]

- **[STEP]** `[Spatial]` `[Multimodal]` `[Morphology]` `[Protein]` `[Tool]` Mapping whole-tissue spatial multi-omics at single-cell resolution with STEP (**Nature Genetics 2026**) [[paper](https://doi.org/10.1038/s41588-026-02846-x)] [[code](https://github.com/childishHU/STEP)] ![GitHub stars](https://img.shields.io/github/stars/childishHU/STEP.svg?logo=github&label=Stars) [[software archive (Zenodo)](https://doi.org/10.5281/zenodo.23182583)]

- **[Cross-Study Perturbation Transfer]** `[Perturbation]` `[Evaluation & Measurement]` `[Benchmark]` Measurement allocation and limits of transfer in cross-study single-cell perturbation prediction (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.12.03.771076)]

- **[Synthetic Single-Cell Proteomics]** `[Dynamics]` `[Protein]` `[Benchmark]` `[Dataset]` `[Tool]` `[Perturbation]` A Generative Model for Synthesizing Single-Cell Proteomic Datasets for Dynamic Modeling of Cell Signaling Pathways (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.12.02.770530)] [[code](https://github.com/cristiano-campos/scProteomics-GenerativeModel_app)] ![GitHub stars](https://img.shields.io/github/stars/cristiano-campos/scProteomics-GenerativeModel_app.svg?logo=github&label=Stars)

- **[CrispyDrug]** `[Perturbation]` `[Representation Learning]` CrispyDrug: A Causal Framework for Learning Shared Representations of Genetic and Chemical Perturbations (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2612.06605)]

- **[TFuncDB / FuncMap]** `[Perturbation]` `[Dataset]` `[Agent]` Predicting T Cell Function Beyond the Transcriptome (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.12.02.770971)] [[code](https://github.com/zou-group/TFuncDB)] ![GitHub stars](https://img.shields.io/github/stars/zou-group/TFuncDB.svg?logo=github&label=Stars)

- **[perturb-impute]** `[Perturbation]` `[Evaluation & Measurement]` Imputing transcriptome-wide CRISPR perturbation responses from small gene panels (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.12.01.770668)] [[code](https://github.com/huulocmedvnu/perturb-impute)] ![GitHub stars](https://img.shields.io/github/stars/huulocmedvnu/perturb-impute.svg?logo=github&label=Stars)

- **[PAST]** `[Foundation Model]` `[Morphology]` `[Spatial]` `[Multimodal]` `[Representation Learning]` Single-cell morpho-molecular foundation modeling from histopathology with PAST (**Cell Systems 2026**) [[paper](https://doi.org/10.1016/j.cels.2026.101786)] [[preprint](https://arxiv.org/abs/2507.06418)] [[code](https://github.com/Changchun-Yang/past_sc)] ![GitHub stars](https://img.shields.io/github/stars/Changchun-Yang/past_sc.svg?logo=github&label=Stars)

- **[Image-Formation Batch Correction]** `[Morphology]` `[Foundation Model]` `[Evaluation & Measurement]` `[Perturbation]` Batch-effect correction for foundation-model cell profiling with an image formation model (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.11.30.770129)]

- **[PerturbAlign]** `[Perturbation]` PerturbAlign: Adaptive Multi-Reference Learning for Cell Perturbation Response Prediction with LLMs (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2612.01864)]

- **[RNA-ATAC Pairing Sensitivity]** `[Evaluation & Measurement]` `[Gene Regulation]` `[Multimodal]` Single-cell RNA-seq pairing with ATAC-seq in computational multiomic analysis shapes inferred gene regulatory networks and longitudinal AML interpretation (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.11.24.768982)] [[code (project)](https://github.com/czbw/RNA-profile-selection-and-reuse-in-pseudo-multiome-construction-influence-downstream-GRN-inference)] ![GitHub stars](https://img.shields.io/github/stars/czbw/RNA-profile-selection-and-reuse-in-pseudo-multiome-construction-influence-downstream-GRN-inference.svg?logo=github&label=Stars)

- **[Structure-Search Inflation]** `[Evaluation & Measurement]` `[Perturbation]` `[Gene Regulation]` Structure search inflates the apparent performance of interpretable gene regulatory models on genetic perturbation data (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.11.28.769847)]

- **[CellGemma ground-truth audit]** `[Evaluation & Measurement]` `[Perturbation]` `[Foundation Model]` How the ground truth is defined decides the verdict on a cell-perturbation foundation model (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.12.04.771352)]

- **[Sequence-to-function benchmark]** `[Benchmark]` `[Gene Regulation]` `[Evaluation & Measurement]` `[Related]` Benchmarking sequence-to-function models across regulatory genomics tasks and biological contexts (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.12.02.770709)]

- **[scDORI]** `[Gene Regulation]` `[Multimodal]` `[Dynamics]` `[Perturbation]` Decoding the regulatory programs governing glioblastoma plasticity (**Nature 2026**) [[paper](https://doi.org/10.1038/s41586-026-11177-0)] [[preprint](https://doi.org/10.1101/2025.05.13.653733)] [[code](https://github.com/bioFAM/scDORI)] ![GitHub stars](https://img.shields.io/github/stars/bioFAM/scDORI.svg?logo=github&label=Stars)

- **[CORAL]** `[Spatial]` `[Multimodal]` `[Protein]` `[Representation Learning]` Multiscale multimodal integration of spatial omics through a deep generative model with CORAL (**Nature Genetics 2026**) [[paper](https://doi.org/10.1038/s41588-026-02821-6)] [[preprint](https://doi.org/10.1101/2025.02.01.636038)] [[code](https://github.com/zou-group/CORAL)] ![GitHub stars](https://img.shields.io/github/stars/zou-group/CORAL.svg?logo=github&label=Stars)

- **[TCRi]** `[Dynamics]` `[Multimodal]` An information-theoretic framework for inferring T cell dynamics from single-cell RNA and T cell receptor sequencing (**Nature Genetics 2026**) [[paper](https://doi.org/10.1038/s41588-026-02781-x)] [[preprint](https://doi.org/10.1101/2022.10.01.510457)] [[code](https://github.com/nceglia/tcri)] ![GitHub stars](https://img.shields.io/github/stars/nceglia/tcri.svg?logo=github&label=Stars)

- **[Dynamo protocol]** `[Dynamics]` `[Gene Regulation]` `[Perturbation]` `[Intervention Design]` `[Tool]` Predictive modeling of single-cell transcriptomic dynamics with Dynamo (**Nature Protocols 2026**) [[paper](https://doi.org/10.1038/s41596-026-01458-3)] [[code](https://github.com/aristoteleo/dynamo-release)] ![GitHub stars](https://img.shields.io/github/stars/aristoteleo/dynamo-release.svg?logo=github&label=Stars)

- **[MultiChat]** `[Spatial]` `[Multimodal]` `[Gene Regulation]` MultiChat infers spatially resolved cell–cell communication from multiomics data (**Nature Cell Biology 2026**) [[paper](https://doi.org/10.1038/s41556-026-02127-z)]

- **[scPMMI]** `[Foundation Model]` `[Multimodal]` `[Representation Learning]` Building a pre-trained model for single-cell multi-omics analysis beyond highly variable feature selection (**Nature Communications 2026**) [[paper](https://doi.org/10.1038/s41467-026-78933-8)] [[code](https://github.com/23AIBox/scPMMI)] ![GitHub stars](https://img.shields.io/github/stars/23AIBox/scPMMI.svg?logo=github&label=Stars)

- **[velotest]** `[Evaluation & Measurement]` `[Dynamics]` `[Tool]` velotest: statistical assessment of RNA velocity embeddings reveals quality differences for reliable trajectory visualizations (**Nature Communications 2026**) [[paper](https://doi.org/10.1038/s41467-026-78669-5)] [[preprint](https://doi.org/10.1101/2025.10.26.683064)]

- **[ASTER]** `[Spatial]` `[Representation Learning]` Scalable continuous functional tensor modeling of spatial transcriptomics with ASTER (**Nature Communications 2026**) [[paper](https://doi.org/10.1038/s41467-026-80099-2)]

- **[scMomer]** `[Foundation Model]` `[Multimodal]` `[Representation Learning]` `[Perturbation]` scMomer: a pretraining framework for inferring robust cellular representations from single-cell transcriptomes (**Nature Communications 2026**) [[paper](https://doi.org/10.1038/s41467-026-78811-3)] [[preprint](https://doi.org/10.1101/2025.08.04.668374)] [[code](https://github.com/nobody927/scMomer)] ![GitHub stars](https://img.shields.io/github/stars/nobody927/scMomer.svg?logo=github&label=Stars)

- **[Gastric cancer Perturb-seq]** `[Dataset]` `[Perturbation]` Single-cell pharmacogenomic landscapes of epigenetic therapy revealed by gastric cancer Perturb-seq (**Nature Communications 2026**) [[paper](https://doi.org/10.1038/s41467-026-79125-0)] [[preprint](https://doi.org/10.1101/2025.04.16.649236)]

- **[HuBMAP Data Portal]** `[Dataset]` `[Spatial]` `[Tool]` HuBMAP Data Portal: a resource for multimodal spatial and single-cell data of healthy human tissues (**Nature Communications 2026**) [[paper](https://doi.org/10.1038/s41467-026-77835-z)] [[code (project)](https://github.com/hubmapconsortium/portal-ui)] ![GitHub stars](https://img.shields.io/github/stars/hubmapconsortium/portal-ui.svg?logo=github&label=Stars) [[data portal](https://portal.hubmapconsortium.org/)]

- **[VAETracer]** `[Dynamics]` VAETracer: mutation-guided lineage reconstruction and generational state inference from scRNA-seq (**Nature Communications 2026**) [[paper](https://doi.org/10.1038/s41467-026-78962-3)] [[preprint](https://doi.org/10.64898/2026.01.19.700238)] [[code](https://github.com/Kaiyu-W/VAETracer)] ![GitHub stars](https://img.shields.io/github/stars/Kaiyu-W/VAETracer.svg?logo=github&label=Stars)

- **[Developmental landscape potency]** `[Dynamics]` `[Related]` Measuring developmental information encoded by a dynamical landscape (**PNAS 2026**) [[paper](https://doi.org/10.1073/pnas.2604964123)]

- **[Drug-persistence continuum model]** `[Dynamics]` `[Perturbation]` `[Intervention Design]` `[Related]` Modeling a continuum of drug-induced persistence during targeted cancer therapy (**PNAS 2026**) [[paper](https://doi.org/10.1073/pnas.2617783123)]

- **[scSLIDE]** `[Representation Learning]` `[Dynamics]` `[Tool]` Reconstructing developmental and disease progression with sample-level embeddings (**Cell 2026**) [[paper](https://doi.org/10.1016/j.cell.2026.10.018)] [[preprint](https://doi.org/10.64898/2025.12.10.693462)] [[code](https://github.com/satijalab/seurat)] ![GitHub stars](https://img.shields.io/github/stars/satijalab/seurat.svg?logo=github&label=Stars)

- **[PROFET]** `[Dynamics]` `[Perturbation]` PROFET predicts continuous gene expression dynamics from scRNA-seq data to elucidate heterogeneity of cancer treatment responses (**Cell Systems 2026**) [[paper](https://doi.org/10.1016/j.cels.2026.101710)] [[preprint](https://doi.org/10.1101/2025.06.27.662030)] [[code](https://github.com/HyeminGu/PROFET)] ![GitHub stars](https://img.shields.io/github/stars/HyeminGu/PROFET.svg?logo=github&label=Stars)

- **[ViVAE]** `[Representation Learning]` `[Evaluation & Measurement]` `[Tool]` Interpretable models for scRNA-seq data embedding with multi-scale structure preservation (**Cell Systems 2026**) [[paper](https://doi.org/10.1016/j.cels.2026.101760)] [[preprint](https://doi.org/10.1101/2023.11.23.568428)] [[code](https://github.com/saeyslab/ViVAE)] ![GitHub stars](https://img.shields.io/github/stars/saeyslab/ViVAE.svg?logo=github&label=Stars) [[ViScore](https://github.com/saeyslab/ViScore)]

- **[Cell Potency Methods Review]** `[Review]` `[Dynamics]` Categorization and analysis of 16 computational methods for estimating cell potency from single-cell RNA-seq data (**Cell Systems 2026**) [[paper](https://doi.org/10.1016/j.cels.2026.101762)] [[analysis code and data](https://doi.org/10.5281/zenodo.22785227)]

- **[multiVIB]** `[Multimodal]` `[Representation Learning]` multiVIB: A unified probabilistic contrastive learning framework for atlas-scale integration of single-cell multi-omics data (**Cell Reports Methods 2026**) [[paper](https://doi.org/10.1016/j.crmeth.2026.101664)] [[preprint](https://doi.org/10.1101/2025.11.29.691308)]

- **[scstruc]** `[Gene Regulation]` `[Evaluation & Measurement]` `[Tool]` Causal assessment of Bayesian gene regulatory networks from single-cell transcriptomics (**Cell Reports Methods 2026**) [[paper](https://doi.org/10.1016/j.crmeth.2026.101580)] [[code](https://github.com/noriakis/scstruc)] ![GitHub stars](https://img.shields.io/github/stars/noriakis/scstruc.svg?logo=github&label=Stars)

- **[HSPC scCRISPR Screen]** `[Perturbation]` `[Dataset]` `[Gene Regulation]` Single-cell CRISPR screen maps epigenetic regulators of lineage specification and malignancies in human HSPCs (**Cell Stem Cell 2026**) [[paper](https://doi.org/10.1016/j.stem.2026.09.005)]

- **[CellPatch]** `[Foundation Model]` `[Representation Learning]` CellPatch: a flexible and efficient framework for single-cell foundation models empowered by heuristic gene patching (**Genome Biology 2026**) [[paper](https://doi.org/10.1186/s13059-026-04329-y)] [[preprint](https://doi.org/10.21203/rs.3.rs-7138411/v1)] [[code (project)](https://github.com/HanwenZhu98/CellPatch)] ![GitHub stars](https://img.shields.io/github/stars/HanwenZhu98/CellPatch.svg?logo=github&label=Stars)

- **[ALIAS]** `[Representation Learning]` `[Multimodal]` Adding layers of information to scRNA-seq data using pre-trained language models (**Genome Biology 2026**) [[paper](https://doi.org/10.1186/s13059-026-04353-y)] [[preprint](https://doi.org/10.1101/2025.08.23.671699)] [[code](https://github.com/MariaKrissmer/alias)] ![GitHub stars](https://img.shields.io/github/stars/MariaKrissmer/alias.svg?logo=github&label=Stars)

- **[pLLM Homology Mapping]** `[Representation Learning]` `[Benchmark]` Protein large language model–assisted one-to-one gene homology mapping in cross-species single-cell transcriptome integration (**Genome Research 2026**) [[paper](https://doi.org/10.1101/gr.281566.125)] [[preprint](https://doi.org/10.1101/2025.10.17.683009)]

- **[scPhyloGRN]** `[Gene Regulation]` `[Dynamics]` scPhyloGRN: gene regulatory network inference guided by lineage topology in single-cell developmental data (**Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bioinformatics/btag807)] [[code](https://github.com/Maria0852/scPhyloGRN)] ![GitHub stars](https://img.shields.io/github/stars/Maria0852/scPhyloGRN.svg?logo=github&label=Stars) [[software archive](https://doi.org/10.5281/zenodo.22793831)]

- **[scPriorDiff]** `[Multimodal]` `[Representation Learning]` scPriorDiff: Bridging Single-Cell Modalities through Biological Network Prior-Guided Latent Diffusion (**Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bioinformatics/btag865)]

- **[ProReT]** `[Perturbation]` `[Intervention Design]` `[Representation Learning]` ProReT: Context-dependent transcriptional program spaces for interpretable transcriptomic drug repurposing (**Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bioinformatics/btag866)] [[code](https://github.com/jiazhiren201988/ProReT)] ![GitHub stars](https://img.shields.io/github/stars/jiazhiren201988/ProReT.svg?logo=github&label=Stars)

- **[SAVI]** `[Gene Regulation]` `[Spatial]` `[Multimodal]` `[Dynamics]` Learning spatially varying gene-enhancer interactions from spatial multi-modal data with SAVI (**Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bioinformatics/btag867)] [[code](https://github.com/Shuyang12138/SAVI)] ![GitHub stars](https://img.shields.io/github/stars/Shuyang12138/SAVI.svg?logo=github&label=Stars)

- **[scSAGA]** `[Multimodal]` `[Representation Learning]` scSAGA: Single-cell Sampled Gromov Wasserstein Alignment for Scalable and Memory-efficient Integration of Multi-modal Single Cell Data (**Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bioinformatics/btag883)] [[preprint](https://doi.org/10.64898/2026.03.26.714573)] [[code](https://github.com/AluruLab/scSAGA)] ![GitHub stars](https://img.shields.io/github/stars/AluruLab/scSAGA.svg?logo=github&label=Stars) [[software archive](https://doi.org/10.5281/zenodo.22903413)]

- **[DIGEX-Curve]** `[Perturbation]` DIGEX-Curve: Predicting Drug-Induced Gene Expression Profiles through Continuous Dose-Response Curve Modelling (**Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bioinformatics/btag897)] [[code](https://github.com/GIST-CSBL/DIGEX-Curve)] ![GitHub stars](https://img.shields.io/github/stars/GIST-CSBL/DIGEX-Curve.svg?logo=github&label=Stars)

- **[TRACE]** `[Spatial]` `[Morphology]` `[Multimodal]` TRACE: Topology-Aware Reconstruction through Hierarchical Composition and Expression-Scale Decoupling for Spatial Gene Expression Prediction (**Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bioinformatics/btag907)] [[code](https://github.com/ShineHealing/TRACE)] ![GitHub stars](https://img.shields.io/github/stars/ShineHealing/TRACE.svg?logo=github&label=Stars)

- **[TL-iGeneCombo]** `[Perturbation]` `[Intervention Design]` TL-iGeneCombo: transfer learning for individual sample specific gene combination effect prediction and selection in cancer cells (**Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bioinformatics/btag760)] [[code](https://github.com/BirkanGokbag/TL-iGeneCombo)] ![GitHub stars](https://img.shields.io/github/stars/BirkanGokbag/TL-iGeneCombo.svg?logo=github&label=Stars)

- **[E. coli WCM KO Benchmark]** `[Perturbation]` `[Evaluation & Measurement]` Single-gene knockout analysis in an Escherichia coli whole-cell model reveals medium, temperature, and generational effects on growth (**Briefings in Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bib/bbag344)]

- **[scDRP]** `[Perturbation]` `[Representation Learning]` scDRP: disentangled representation learning for predicting single-cell responses to perturbations and estimating individual treatment effects (**Briefings in Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bib/bbag482)] [[preprint](https://doi.org/10.1101/2025.11.21.689783)] [[code](https://github.com/sjl-sjtu/scDRP)] ![GitHub stars](https://img.shields.io/github/stars/sjl-sjtu/scDRP.svg?logo=github&label=Stars)

- **[MitoLODE]** `[Dynamics]` `[Perturbation]` `[Intervention Design]` `[Virtual Cell]` MitoLODE: a virtual mitochondrion framework with knowledge graph priors for trajectory modeling and mechanistic perturbation analysis (**Briefings in Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bib/bbag536)] [[code](https://github.com/wenhanSong101/MitoLODE)] ![GitHub stars](https://img.shields.io/github/stars/wenhanSong101/MitoLODE.svg?logo=github&label=Stars)

- **[bionSBM]** `[Multimodal]` `[Representation Learning]` Integration of single-cell multi-omic data with graph-based topic modelling (**Briefings in Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bib/bbag608)] [[preprint](https://doi.org/10.64898/2026.02.25.707947)] [[code](https://github.com/gmalagol10/bionsbm)] ![GitHub stars](https://img.shields.io/github/stars/gmalagol10/bionsbm.svg?logo=github&label=Stars)

- **[GLAlign]** `[Multimodal]` `[Representation Learning]` GLAlign integrates single-cell multi-omics data via global manifold and local marker gene alignment (**Briefings in Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bib/bbag633)] [[code](https://github.com/Bateer-Bio/GLAlign)] ![GitHub stars](https://img.shields.io/github/stars/Bateer-Bio/GLAlign.svg?logo=github&label=Stars)

- **[FEV Agentic Bioinformatics]** `[Review]` `[Agent]` `[Evaluation & Measurement]` Evaluating agentic bioinformatics through functionality, evidence, and validation (**Briefings in Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bib/bbag650)] [[code](https://github.com/HySonLab/BioAgent-FEV)] ![GitHub stars](https://img.shields.io/github/stars/HySonLab/BioAgent-FEV.svg?logo=github&label=Stars)

- **[GRaSP]** `[Gene Regulation]` `[Multimodal]` GRaSP: multi-relation gene regulatory network inference from single-cell multi-omics without experimental edge supervision (**Briefings in Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bib/bbag661)] [[code](https://github.com/EdwardCurry/GRaSP)] ![GitHub stars](https://img.shields.io/github/stars/EdwardCurry/GRaSP.svg?logo=github&label=Stars) [[software archive](https://doi.org/10.5281/zenodo.20353444)]

- **[ivcbench]** `[Virtual Cell]` `[Benchmark]` `[Perturbation]` `[Evaluation & Measurement]` Toward immune virtual cells: an immune-aware benchmark of perturbation-prediction generalization (**Briefings in Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bib/bbag664)] [[code](https://github.com/Chan-Hee/ivcbench)] ![GitHub stars](https://img.shields.io/github/stars/Chan-Hee/ivcbench.svg?logo=github&label=Stars) [[software archive](https://doi.org/10.5281/zenodo.20756042)]

- **[NIRD]** `[Gene Regulation]` `[Dynamics]` Inferring large networks with matrix factorization to capture nonlinear dependencies among genes using sparse single-cell profiles (**Briefings in Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bib/bbag673)] [[code](https://github.com/reggenlab/NIRD)] ![GitHub stars](https://img.shields.io/github/stars/reggenlab/NIRD.svg?logo=github&label=Stars)

- **[PRM Downstream Utility]** `[Perturbation]` `[Evaluation & Measurement]` Downstream drug response prediction reveals biological utility of perturbation response models (**Briefings in Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bib/bbag676)] [[code](https://github.com/NiekBrouwer98/drug-response-prediction-with-PRMs-paper)] ![GitHub stars](https://img.shields.io/github/stars/NiekBrouwer98/drug-response-prediction-with-PRMs-paper.svg?logo=github&label=Stars)

- **[TRAFIKK]** `[Perturbation]` TRAFIKK: Systematic prediction and mechanistic interpretation of anticancer drug synergies (**PLOS Computational Biology 2026**) [[paper](https://doi.org/10.1371/journal.pcbi.1014307)] [[preprint](https://doi.org/10.64898/2026.05.08.723755)] [[code](https://github.com/druglogics/trafikk)] ![GitHub stars](https://img.shields.io/github/stars/druglogics/trafikk.svg?logo=github&label=Stars)

- **[MorPhiC Data Resource]** `[Dataset]` `[Perturbation]` The molecular phenotypes of null alleles in cells (MorPhiC) data resource (**Nucleic Acids Research 2026**) [[paper](https://doi.org/10.1093/nar/gkag1238)] [[data portal](https://morphic.bio/data)]

- **[BayesCNet]** `[Gene Regulation]` `[Multimodal]` BayesCNet: Bayesian inference for cell type–specific regulatory networks from single-cell multiome data (**Nucleic Acids Research 2026**) [[paper](https://doi.org/10.1093/nar/gkag1310)] [[preprint](https://doi.org/10.1101/2025.09.11.675686)] [[code](https://github.com/lichen-lab/BayesCNet)] ![GitHub stars](https://img.shields.io/github/stars/lichen-lab/BayesCNet.svg?logo=github&label=Stars)

- **[SNACKKSS]** `[Perturbation]` `[Dataset]` `[Intervention Design]` Transcriptomic data and biomedical literature synergize in finding pharmacologic gene regulators (**Nucleic Acids Research 2026**) [[paper](https://doi.org/10.1093/nar/gkag1188)] [[preprint](https://doi.org/10.64898/2026.03.13.708862)] [[code](https://github.com/coledeisseroth/SNACKKSS)] ![GitHub stars](https://img.shields.io/github/stars/coledeisseroth/SNACKKSS.svg?logo=github&label=Stars)

- **[iGPSC-DB]** `[Dataset]` `[Perturbation]` iGPSC-DB: a comprehensive database for an inferred single-cell genetic perturbation atlas (**Nucleic Acids Research 2026**) [[paper](https://doi.org/10.1093/nar/gkag1079)] [[database](https://bio-bigdata.hrbmu.edu.cn/iGPSC-DB)]

- **[SpatialMuSC]** `[Spatial]` `[Multimodal]` `[Representation Learning]` SpatialMuSC: Spatial Graph-Conditioned Diffusion Refinement for Robust Spatial Multi-Omics Integration (**Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bioinformatics/btag851)] [[code](https://github.com/CSUBioGroup/SpatialMuSC)] ![GitHub stars](https://img.shields.io/github/stars/CSUBioGroup/SpatialMuSC.svg?logo=github&label=Stars)

- **[SPAMO]** `[Spatial]` `[Multimodal]` `[Representation Learning]` SPAMO: Spatial Multi-Omics Integration via Dual-Graph Encoding and Neighborhood-Constrained Cross-Modal Fusion (**Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bioinformatics/btag871)] [[code](https://github.com/ai4nucleome/SPAMO)] ![GitHub stars](https://img.shields.io/github/stars/ai4nucleome/SPAMO.svg?logo=github&label=Stars) [[software archive](https://doi.org/10.5281/zenodo.23411574)]

- **[SpaMEDM]** `[Spatial]` `[Multimodal]` `[Representation Learning]` Identifying multi-omics spatial domains via masked autoencoder and diffusion-based latent regularization with SpaMEDM (**Briefings in Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bib/bbag520)] [[code](https://github.com/Zhouc02/SpaMEDM)] ![GitHub stars](https://img.shields.io/github/stars/Zhouc02/SpaMEDM.svg?logo=github&label=Stars)

- **[CroSP]** `[Spatial]` `[Morphology]` `[Multimodal]` `[Representation Learning]` Deep learning-based enhancing spatial biological context parsing (**Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bioinformatics/btag829)] [[code](https://github.com/Biowust/CroSP)] ![GitHub stars](https://img.shields.io/github/stars/Biowust/CroSP.svg?logo=github&label=Stars) [[software archive](https://doi.org/10.5281/zenodo.22675113)]

- **[E2GScore]** `[Benchmark]` `[Gene Regulation]` `[Evaluation & Measurement]` `[Dataset]` Benchmarking sequence-to-function models and mapping enhancer-gene interactions with E2GScore (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.11.24.769033)] [[code](https://github.com/cthe4801/e2gscore)] ![GitHub stars](https://img.shields.io/github/stars/cthe4801/e2gscore.svg?logo=github&label=Stars) [[E2GMap](https://e2gscore.com)]

- **[Virtual Yeast]** `[Review]` `[Virtual Cell]` `[Agent]` `[Multimodal]` Towards the construction of a virtual yeast (**Nature 2026**) [[paper](https://doi.org/10.1038/s41586-026-10574-9)]

- **[Mechanistic Virtual Immune Cells]** `[Review]` `[Virtual Cell]` Toward mechanistic virtual immune cells (**Nature Biotechnology 2026**) [[paper](https://doi.org/10.1038/s41587-026-03139-8)]

- **[CellPert]** `[Perturbation]` `[Representation Learning]` CellPert: Graph-based variational learning with biological priors for cross-dataset perturbation prediction (**Patterns 2026**) [[paper](https://doi.org/10.1016/j.patter.2026.101726)]

- **[scGeneLens]** `[Foundation Model]` `[Evaluation & Measurement]` Interpretable attention probing reveals model-specific perceptions of cell states in single-cell foundation models (**Patterns 2026**) [[paper](https://doi.org/10.1016/j.patter.2026.101716)] [[code](https://github.com/waliwaliwaa/scGeneLens)] ![GitHub stars](https://img.shields.io/github/stars/waliwaliwaa/scGeneLens.svg?logo=github&label=Stars)

- **[Method of the Year 2026]** `[Review]` `[Perturbation]` Method of the Year 2026: genome-scale cell perturbation (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03414-1)]

- **[3D MPS Perturbation]** `[Review]` `[Perturbation]` Widening the range of causal perturbation with human 3D microphysiological systems (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03334-0)]

- **[Dynamic Cell Perturbations]** `[Review]` `[Perturbation]` `[Dynamics]` Dynamic cell perturbations at the flick of a switch (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03339-9)]

- **[Causal Data Worlds]** `[Review]` `[Virtual Cell]` `[Perturbation]` Virtual cells need causal data worlds to explore (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03356-8)]

- **[Simulating the Cell]** `[Review]` `[Virtual Cell]` `[World Model]` `[Perturbation]` `[Intervention Design]` Simulating the cell: from prediction to planning (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03359-5)]

- **[Cell Circuit Breakers]** `[Review]` `[Perturbation]` Flipping the cell’s circuit breakers (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03367-5)]

- **[High-Content CRISPR Screening]** `[Review]` `[Perturbation]` Causality at scale with high-content CRISPR screening (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03371-9)]

- **[Three Axes for Functional Genomics]** `[Review]` `[Perturbation]` Three axes for functional genomics (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03374-6)]

- **[LUNA]** `[Spatial]` Tissue reconstruction with generative AI (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03332-2)] [[preprint](https://doi.org/10.1101/2025.02.13.638045)] [[code](https://github.com/mlbio-epfl/LUNA)] ![GitHub stars](https://img.shields.io/github/stars/mlbio-epfl/LUNA.svg?logo=github&label=Stars)

- **[DIRAC]** `[Spatial]` `[Multimodal]` `[Representation Learning]` Integration and annotation of spatial multi-omic data with DIRAC (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03282-9)] [[code](https://github.com/boxiangliulab/DIRAC)] ![GitHub stars](https://img.shields.io/github/stars/boxiangliulab/DIRAC.svg?logo=github&label=Stars)

- **[GeneSPOT]** `[Spatial]` `[Dynamics]` `[Multimodal]` Deciphering the gene-centric spatial dynamics across tissue and time with GeneSPOT (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03308-2)] [[preprint](https://doi.org/10.64898/2026.09.24.753111)] [[code](https://github.com/qizou97/GeneSPOT)] ![GitHub stars](https://img.shields.io/github/stars/qizou97/GeneSPOT.svg?logo=github&label=Stars)

- **[CCC Methods Review]** `[Review]` `[Spatial]` Computational methods for cell–cell communication via single cells (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03287-4)]

- **[openDVP]** `[Tool]` `[Spatial]` `[Protein]` `[Morphology]` `[Multimodal]` OpenDVP: an experimental and computational framework for community-empowered deep visual proteomics (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03262-z)] [[preprint](https://doi.org/10.1101/2025.07.13.662099)] [[code](https://github.com/CosciaLab/openDVP)] ![GitHub stars](https://img.shields.io/github/stars/CosciaLab/openDVP.svg?logo=github&label=Stars) [[documentation](https://coscialab.github.io/openDVP/)]

- **[STED-FM]** `[Foundation Model]` `[Morphology]` `[Representation Learning]` A self-supervised foundation model for robust and generalizable representation learning in STED microscopy (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03358-6)] [[preprint](https://doi.org/10.1101/2025.06.06.656993)] [[code](https://github.com/FLClab/STED-FM)] ![GitHub stars](https://img.shields.io/github/stars/FLClab/STED-FM.svg?logo=github&label=Stars)

- **[CopilotJ]** `[Agent]` `[Morphology]` `[Tool]` CopilotJ: a conversational multi-agent system for intelligent and efficient bioimage analysis (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03290-9)] [[code (project)](https://github.com/neurogeom/CopilotJ)] ![GitHub stars](https://img.shields.io/github/stars/neurogeom/CopilotJ.svg?logo=github&label=Stars)

- **[Biological Foundation Models]** `[Review]` `[Foundation Model]` `[Related]` Biological foundation models (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03269-6)]

- **[AI Agents for Biology]** `[Review]` `[Agent]` `[Related]` AI agents for biology (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03418-x)]

- **[CellGemma]** `[Perturbation]` `[Foundation Model]` `[Intervention Design]` Predicting Transcriptional Responses to Diverse Perturbations with CellGemma (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.12.02.770332)] [[code](https://huggingface.co/google/cellgemma-e4b)] [[technical report](https://storage.googleapis.com/deepmind-media/gemma/cellgemma-report.pdf)] [[announcement blog](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/)] [[project](https://deepmind.google/models/gemma/cellgemma/)] [[inference notebook](https://github.com/google-gemma/docs/blob/main/docs/notebooks/cellgemma-inference.ipynb)]

- **[VCC 2026 Metrics]** `[Benchmark]` `[Evaluation & Measurement]` `[Perturbation]` Model evaluation metrics of Virtual Cell Challenge 2026 (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.11.17.767214)] [[code](https://github.com/ArcInstitute/cell-eval2)] ![GitHub stars](https://img.shields.io/github/stars/ArcInstitute/cell-eval2.svg?logo=github&label=Stars) [[challenge](https://virtualcellchallenge.org/)] [[metric specification](https://github.com/ArcInstitute/cell-eval2/blob/main/docs/vcc2026_metrics/vcc2026-metrics.pdf)]

- **[SparseKG-Flow]** `[Perturbation]` `[Virtual Cell]` SparseKG-Flow: A Virtual Cell Generative Architecture Unifying Structural Causal Models and Knowledge Graph Priors for Single-Cell Drug Perturbation Prediction (**Advanced Science 2026**) [[paper](https://doi.org/10.1002/advs.78922)]

- **[Noise Scaling Law]** `[Representation Learning]` `[Evaluation & Measurement]` `[Benchmark]` A measurement noise scaling law for cellular representation learning (**Nature Machine Intelligence 2026**) [[paper](https://doi.org/10.1038/s42256-026-01332-7)] [[preprint](https://arxiv.org/abs/2503.02726)] [[code](https://github.com/g-kl/noise-scaling)] ![GitHub stars](https://img.shields.io/github/stars/g-kl/noise-scaling.svg?logo=github&label=Stars) [[News & Views](https://doi.org/10.1038/s42256-026-01351-4)]

- **[CellStressDB]** `[Dataset]` `[Perturbation]` `[Tool]` CellStressDB: an AI-powered database of cellular responses to physical stressors (**Nucleic Acids Research 2026**) [[paper](https://doi.org/10.1093/nar/gkag1193)] [[database](https://cellstressdb.omic.tech)]

- **[scGPL]** `[Gene Regulation]` Bridging graph and pairwise learning for gene regulatory network inference from scRNA-seq data (**Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bioinformatics/btag830)] [[code](https://github.com/talent-hang/scGPL)] ![GitHub stars](https://img.shields.io/github/stars/talent-hang/scGPL.svg?logo=github&label=Stars)

- **[Mechanism-grounded RNA velocity]** `[Review]` `[Dynamics]` `[Gene Regulation]` Mechanism-grounded RNA velocity: from kinetic models to deep learning and foundation models (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03387-1)]

- **[ReliFlow]** `[Perturbation]` ReliFlow: Reliability-Calibrated Residual Transport for Combinatorial Single-Cell Perturbation Prediction (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2611.23999)]

- **[GNEval]** `[Benchmark]` `[Foundation Model]` `[Gene Regulation]` `[Evaluation & Measurement]` GNEval: A Context-Specific Benchmark for Gene Network Inference with Single-Cell Foundation Models (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.11.25.769274)] [[code (project)](https://github.com/tianxinghu/GNEval-benchmark)] ![GitHub stars](https://img.shields.io/github/stars/tianxinghu/GNEval-benchmark.svg?logo=github&label=Stars)

- **[KiPERT]** `[Perturbation]` KiPERT predicts responses to single- and double-gene perturbations and transfers perturbation effects across cell lines (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.11.19.767987)] [[code](https://github.com/qlyu1/KiPERT)] ![GitHub stars](https://img.shields.io/github/stars/qlyu1/KiPERT.svg?logo=github&label=Stars)

- **[GAIN]** `[Perturbation]` Population-level learning of non-additive effects enables accurate and efficient prediction of combinatorial perturbation responses (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.11.20.768136)] [[code](https://github.com/caokai1073/GAIN)] ![GitHub stars](https://img.shields.io/github/stars/caokai1073/GAIN.svg?logo=github&label=Stars) [[web app](https://www.combo-gain.com)]

- **[CYTAP]** `[Perturbation]` `[Foundation Model]` Task-aligned foundation model representations enable single-cell cytokine response inference (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.11.26.769597)] [[code](https://github.com/CB-postech/CYTAP)] ![GitHub stars](https://img.shields.io/github/stars/CB-postech/CYTAP.svg?logo=github&label=Stars) [[analysis code](https://github.com/CB-postech/CYTAP-paper)]

- **[scFM value dimensions]** `[Foundation Model]` `[Evaluation & Measurement]` `[Representation Learning]` Do single-cell foundation models need 512 dimensions for one number? (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.11.24.768376)] [[arXiv](https://arxiv.org/abs/2611.40040)]

- **[CMC-VAE]** `[Gene Regulation]` `[Multimodal]` `[Protein]` `[Perturbation]` Multi-omics causal deep learning reveals regulatory structure while interventions refine perturbation predictions (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.11.22.768440)] [[code](https://github.com/goodarzilab/CrossModalCausal-VAE)] ![GitHub stars](https://img.shields.io/github/stars/goodarzilab/CrossModalCausal-VAE.svg?logo=github&label=Stars)

- **[BiPert]** `[Perturbation]` `[Evaluation & Measurement]` How Far Can Linear Go? BiPert, a Unified Framework for Single-Cell Perturbation Modelling (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2611.31227)] [[code](https://github.com/bach-zouk/BiPert)] ![GitHub stars](https://img.shields.io/github/stars/bach-zouk/BiPert.svg?logo=github&label=Stars)

- **[RELAY]** `[Perturbation]` `[Evaluation & Measurement]` Transferring Dense Response Contrasts to Distinguish Unseen Perturbations (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2611.37414)]

- **[CIRCE]** `[Perturbation]` Combinatorial perturbation structure enables graded inference of signaling activity by CIRCE (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.11.19.767979)]

- **[Praxist-RA / VenusCell]** `[Agent]` `[Virtual Cell]` `[Perturbation]` Human-Steered Recursive Improvement in a Month-Long Virtual Cell Research Campaign (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2611.37759)] [[code](https://github.com/sapientinc/praxist)] ![GitHub stars](https://img.shields.io/github/stars/sapientinc/praxist.svg?logo=github&label=Stars)

- **[Right Look, Wrong Destination]** `[Perturbation]` `[Evaluation & Measurement]` `[Benchmark]` Right Look, Wrong Destination: What Velocity-Field Models of Perturbation Cannot See Yet (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2611.39907)] [[code](https://github.com/bach-zouk/FlowsToWhere)] ![GitHub stars](https://img.shields.io/github/stars/bach-zouk/FlowsToWhere.svg?logo=github&label=Stars)

- **[CASTER]** `[Perturbation]` `[Evaluation & Measurement]` Transferring CRISPRi knockdown responses to new cell lines requires screening part of each line (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.11.15.766815)]

- **[TF-RISE]** `[Perturbation]` `[Gene Regulation]` Paired protein and regulatory DNA sequences predict TF perturbation responses shared across cellular contexts (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.11.29.770097)] [[code](https://github.com/3254c/TF-RISE_code)] ![GitHub stars](https://img.shields.io/github/stars/3254c/TF-RISE_code.svg?logo=github&label=Stars)

- **[CytoCoScientist]** `[Agent]` `[Related]` CytoCoScientist: Within-Task Recursive Self-Improvement for Autonomous Biological Research (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2611.37495)]

- **[scLM Annotation Benchmark]** `[Benchmark]` `[Foundation Model]` `[Evaluation & Measurement]` General-purpose LLMs outperform single-cell language models at cell type annotation when expected types are known (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.11.27.769702)] [[code](https://github.com/BackofenLab/scLM_annotation_benchmark)] ![GitHub stars](https://img.shields.io/github/stars/BackofenLab/scLM_annotation_benchmark.svg?logo=github&label=Stars)

- **[interpreTFM]** `[Foundation Model]` `[Spatial]` `[Evaluation & Measurement]` `[Tool]` interpreTFM: an interpretable framework for decoding transcriptomic foundation models (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.11.16.767062)] [[code](https://github.com/maiziezhoulab/interpreTFM)] ![GitHub stars](https://img.shields.io/github/stars/maiziezhoulab/interpreTFM.svg?logo=github&label=Stars)

- **[DRAFT]** `[Gene Regulation]` `[Dynamics]` `[Multimodal]` DRAFT: graph-recurrent learning of dynamic gene regulatory networks along single-cell multi-omics trajectories (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.11.17.767145)] [[code](https://github.com/velten-group/DRAFT)] ![GitHub stars](https://img.shields.io/github/stars/velten-group/DRAFT.svg?logo=github&label=Stars) [[DRAFT analysis](https://github.com/velten-group/DRAFT-analysis)]

- **[PSD-GRN]** `[Gene Regulation]` `[Dynamics]` PSD-GRN: Pseudotime-Enhanced Signed Directed Graph Learning for Gene Regulatory Network (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2611.40324)] [[code](https://github.com/zbscott/psd-grn)] ![GitHub stars](https://img.shields.io/github/stars/zbscott/psd-grn.svg?logo=github&label=Stars)

- **[IGVF Catalog]** `[Dataset]` `[Gene Regulation]` `[Perturbation]` `[Related]` The IGVF Catalog Knowledge Graph (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.11.20.768224)] [[code (project)](https://github.com/IGVF-DACC/igvf-catalog)] ![GitHub stars](https://img.shields.io/github/stars/IGVF-DACC/igvf-catalog.svg?logo=github&label=Stars) [[IGVF Catalog portal](https://catalog.igvf.org/)] [[IGVF Catalog MCP server](https://github.com/IGVF-DACC/igvf-catalog-mcp)]

- **[ST-FateFlow]** `[Spatial]` `[Dynamics]` ST-FateFlow: Continuous Gene-Spatial Reconstruction with Differentiation-Potential Learning from Time-Resolved Spatial Transcriptomics (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2611.22256)] [[code (project)](https://github.com/Yuz7/ST-FateFlow)] ![GitHub stars](https://img.shields.io/github/stars/Yuz7/ST-FateFlow.svg?logo=github&label=Stars)

- **[Elysium]** `[Dynamics]` `[Perturbation]` Elysium: Simulation-Free Unbalanced Schrödinger Bridges (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2611.24763)]

- **[HORIZON]** `[Spatial]` `[Dynamics]` Horizontal Flow Matching for Single-Cell Spatiotemporal Dynamics (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2611.24764)]

- **[Niche-FATE]** `[Spatial]` `[Dynamics]` Niche-FATE: niche-aware inference of cell-state transitions from spatiotemporal data (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.11.24.768868)] [[code](https://github.com/jiang-junyao/Niche-FATE)] ![GitHub stars](https://img.shields.io/github/stars/jiang-junyao/Niche-FATE.svg?logo=github&label=Stars)

- **[BioScore]** `[Benchmark]` `[Evaluation & Measurement]` `[Foundation Model]` `[Morphology]` `[Spatial]` A gene informed benchmark for BioScoring of pathology foundation models (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2611.34930)]

- **[TIGEM]** `[Spatial]` `[Morphology]` `[Multimodal]` `[Evaluation & Measurement]` Spatial Transcriptomics Prediction from Histology via Topology-Informed Graph Attention and Gene-Semantics Conditioning (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2611.33792)] [[code](https://github.com/ZhangLabGT/TIGEM)] ![GitHub stars](https://img.shields.io/github/stars/ZhangLabGT/TIGEM.svg?logo=github&label=Stars)

- **[RSC]** `[Evaluation & Measurement]` `[Benchmark]` `[Spatial]` `[Morphology]` A noise-corrected metric for evaluating spatial transcriptomics predicted from histology (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.11.24.768840)]

- **[MMDA-BCST]** `[Spatial]` `[Morphology]` `[Multimodal]` `[Agent]` MMDA-BCST: Micro-Scale Searching Multi-Agent Data Augmentation for Biologically Consistent Spatial Transcriptomics Prediction (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2611.39556)]

- **[Loki2]** `[Foundation Model]` `[Morphology]` `[Spatial]` `[Multimodal]` `[Dataset]` A Biologically Interpretable Single-Cell Pathology Foundation Model for Molecular Decoding of H&E Images (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.11.14.766416)]

- **[VirTues-M2]** `[Foundation Model]` `[Multimodal]` `[Spatial]` `[Protein]` `[Morphology]` A multimodal foundation model for tissue proteomics and morphology in cancer (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2611.31451)] [[code](https://github.com/bunnelab/virtues-m2)] ![GitHub stars](https://img.shields.io/github/stars/bunnelab/virtues-m2.svg?logo=github&label=Stars) [[Model weights](https://huggingface.co/bunnelab/virtues-m2)]

- **[GenVinci]** `[Foundation Model]` `[Spatial]` `[Morphology]` `[Multimodal]` `[Dataset]` GenVinci reconstructs 3D molecular tissue scenes from histology to map senescence across aging and disease (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.11.17.767412)] [[code](https://github.com/jian-shu-lab/GenVinci)] ![GitHub stars](https://img.shields.io/github/stars/jian-shu-lab/GenVinci.svg?logo=github&label=Stars)

- **[SCOPE]** `[Spatial]` `[Morphology]` `[Protein]` `[Multimodal]` SCOPE: Single-Cell Omics Prediction from Histology via RNA-Protein Prior Enhancement (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2611.24104)]

- **[Carta]** `[Spatial]` `[Morphology]` `[Multimodal]` Reconstructing Gene Expression Fields from Histology (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2611.36376)]

- **[Sudoku]** `[Foundation Model]` `[Spatial]` `[Representation Learning]` `[Virtual Cell]` Sudoku: Understanding Spatial Organization of Tissue by Learning to Generate (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2611.37044)]

- **[3D Cell Reconstruction]** `[Spatial]` `[Representation Learning]` `[Morphology]` Learning spatial cellular state through 3D reconstruction of the cell (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.11.09.765489)]

- **[CoMM / SIS]** `[Foundation Model]` `[Multimodal]` `[Spatial]` `[Evaluation & Measurement]` Multimodal cell foundation models require synergistic integration beyond alignment (**Nature Machine Intelligence 2026**) [[paper](https://doi.org/10.1038/s42256-026-01328-3)] [[code](https://github.com/microsoft/cell_synergy)] ![GitHub stars](https://img.shields.io/github/stars/microsoft/cell_synergy.svg?logo=github&label=Stars)

- **[Superb-seq]** `[Perturbation]` `[Multimodal]` `[Gene Regulation]` Joint single-cell capture of Cas9 edits and transcriptomes reveals on- and off-target effects on gene expression (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03319-z)] [[code](https://github.com/BradBalderson/Sheriff)] ![GitHub stars](https://img.shields.io/github/stars/BradBalderson/Sheriff.svg?logo=github&label=Stars) [[Superb-seq analysis](https://github.com/BradBalderson/superb_analysis)]

- **[Space-map]** `[Spatial]` `[Tool]` `[Representation Learning]` Space-map: 3D single-cell atlas reconstruction from serial sections (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03310-8)] [[code](https://github.com/czhu/space-map)] ![GitHub stars](https://img.shields.io/github/stars/czhu/space-map.svg?logo=github&label=Stars)

- **[PANGEA]** `[Dataset]` `[Representation Learning]` PANGEA: an integrated cell atlas across diverse biological contexts enables systematic profiling of multicellular responses in human diseases (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03295-4)] [[code](https://github.com/srkim727/pangeapy)] ![GitHub stars](https://img.shields.io/github/stars/srkim727/pangeapy.svg?logo=github&label=Stars)

- **[Hist2Prot]** `[Morphology]` `[Protein]` `[Spatial]` `[Multimodal]` The deep learning framework Hist2Prot infers single-cell spatial proteomics from histology to predict biomarkers and clinical outcomes (**Nature Cancer 2026**) [[paper](https://doi.org/10.1038/s43018-026-01270-8)] [[code](https://github.com/Jsf826/Hist2Prot)] ![GitHub stars](https://img.shields.io/github/stars/Jsf826/Hist2Prot.svg?logo=github&label=Stars)

- **[PIANO]** `[Multimodal]` `[Representation Learning]` `[Foundation Model]` PIANO enables generative modeling of gene expression and scales multi-omics integration to 100 million cells (**Cell Reports Methods 2026**) [[paper](https://doi.org/10.1016/j.crmeth.2026.101661)] [[code](https://github.com/NingWang1729/piano)] ![GitHub stars](https://img.shields.io/github/stars/NingWang1729/piano.svg?logo=github&label=Stars)

- **[Morphological SSL comparison]** `[Morphology]` `[Perturbation]` `[Foundation Model]` `[Benchmark]` `[Evaluation & Measurement]` Advancing morphological profiling with self-supervised learning through comparative insights into representation learning of cellular perturbations (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03270-z)] [[code](https://github.com/johnsonandjohnson/DeepCellMorpho)] ![GitHub stars](https://img.shields.io/github/stars/johnsonandjohnson/DeepCellMorpho.svg?logo=github&label=Stars)

- **[Cas12a DDR screens]** `[Perturbation]` `[Dataset]` `[Gene Regulation]` Cas12a-based combinatorial knockout screens define the genetic architecture of the DNA damage response (**Nature Biotechnology 2026**) [[paper](https://doi.org/10.1038/s41587-026-03339-2)]

- **[EpiPack]** `[Tool]` `[Representation Learning]` `[Evaluation & Measurement]` EpiPack: A computational framework for reference mapping and out-of-reference detection for single-cell ATAC-seq data with heterogeneous peak features (**Nature Communications 2026**) [[paper](https://doi.org/10.1038/s41467-026-78924-9)] [[code](https://github.com/ZhangLabGT/EpiPack)] ![GitHub stars](https://img.shields.io/github/stars/ZhangLabGT/EpiPack.svg?logo=github&label=Stars)

- **[Deep Lineage]** `[Dynamics]` `[Representation Learning]` Deep Lineage: Single-cell lineage tracing and fate inference using deep learning (**Cell Systems 2026**) [[paper](https://doi.org/10.1016/j.cels.2026.101759)] [[code](https://github.com/garyhlai/deep-lineage)] ![GitHub stars](https://img.shields.io/github/stars/garyhlai/deep-lineage.svg?logo=github&label=Stars)

- **[GENESIS]** `[Perturbation]` `[Evaluation & Measurement]` Single-cell perturbation prediction near experimental reproducibility with GENESIS (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.10.30.763081)] [[code](https://github.com/rickconci/GENESIS)] ![GitHub stars](https://img.shields.io/github/stars/rickconci/GENESIS.svg?logo=github&label=Stars)

- **[ExPert]** `[Intervention Design]` `[Perturbation]` `[Gene Regulation]` ExPert infers causal perturbations from cell states across biological and clinical contexts (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.11.02.762549)] [[code](https://github.com/GoyalLab/ExPert)] ![GitHub stars](https://img.shields.io/github/stars/GoyalLab/ExPert.svg?logo=github&label=Stars)

- **[MitoWorld]** `[World Model]` `[Virtual Cell]` `[Dynamics]` `[Morphology]` `[Perturbation]` MitoWorld: A Stochastic World Model of the Single-Cell Cycle under Genetic Perturbation (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2611.23953)]

- **[S1Pert]** `[Perturbation]` `[Gene Regulation]` `[Evaluation & Measurement]` S1Pert: Scalable Target-Specific Gene Response Prediction with System-One Intelligence (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2611.17705)] [[code](https://github.com/liujiawen-jpg/S1Pert)] ![GitHub stars](https://img.shields.io/github/stars/liujiawen-jpg/S1Pert.svg?logo=github&label=Stars)

- **[CellCanon]** `[Agent]` `[World Model]` `[Virtual Cell]` `[Perturbation]` `[Evaluation & Measurement]` CellCanon: An Agentic Cellular World Model for Prediction, Explanation, and Observation-Driven Updating (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2611.05890)] [[code](https://github.com/ZhaokangLiang123/CellCanon)] ![GitHub stars](https://img.shields.io/github/stars/ZhaokangLiang123/CellCanon.svg?logo=github&label=Stars)

- **[scAnyOmics]** `[Virtual Cell]` `[Foundation Model]` `[Multimodal]` `[Protein]` `[Representation Learning]` scAnyOmics: Foundation-Model Distillation for Any-to-Any Completion of Multi-omics Virtual Cells (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2610.41399)]

- **[LingoCell]** `[Foundation Model]` `[Multimodal]` `[Spatial]` `[Perturbation]` LingoCell interprets gene perturbations through natural language and tissue niches (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.11.08.765157)] [[project (code on request)](https://lingocell.com/resources.html)]

- **[scDisentangle]** `[Perturbation]` `[Representation Learning]` scDisentangle: sequential disentanglement for single-cell perturbation response prediction (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.11.04.764292)]

- **[Graph-guided Flow Matching]** `[Perturbation]` `[Gene Regulation]` Graph-guided flow matching enables biologically informed prediction at single-cell resolution (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.11.12.766125)] [[code](https://github.com/TRON-Bioinformatics/GFM)] ![GitHub stars](https://img.shields.io/github/stars/TRON-Bioinformatics/GFM.svg?logo=github&label=Stars)

- **[scFM baseline benchmark Nov]** `[Benchmark]` `[Foundation Model]` `[Perturbation]` `[Gene Regulation]` `[Evaluation & Measurement]` Where single-cell foundation models help: a benchmark of annotation, perturbation and regulatory inference against simple baselines (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.11.03.763968)]

- **[GRAFT]** `[Perturbation]` `[Intervention Design]` `[Multimodal]` Cross-modal transfer enables zero-shot prediction of drug responses across cell types (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.10.27.762107)]

- **[EMBER]** `[Representation Learning]` `[Perturbation]` `[Gene Regulation]` EMBER: Contextualized gene representations enable compositional prediction across cellular perturbations (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.10.28.762655)] [[code](https://github.com/ma-compbio-lab/EMBER)] ![GitHub stars](https://img.shields.io/github/stars/ma-compbio-lab/EMBER.svg?logo=github&label=Stars) [[EMBER dataset](https://huggingface.co/datasets/NickDST/EMBER-data)]

- **[Unified Perturbational Modeling]** `[Virtual Cell]` `[Perturbation]` `[Evaluation & Measurement]` How Much Can AI Virtual Cells Gain from Unified Perturbational Modeling? (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.10.25.761625)] [[code](https://github.com/youlab2025/UPM)] ![GitHub stars](https://img.shields.io/github/stars/youlab2025/UPM.svg?logo=github&label=Stars)

- **[Dynamic-state Disentangled Perturbation]** `[Perturbation]` `[Dynamics]` `[Representation Learning]` Disentangled generative modeling of single-cell perturbation responses across dynamic cellular states (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.11.07.765083)]

- **[BLOOM Virtual Embryo]** `[Virtual Cell]` `[Dynamics]` `[Perturbation]` BLOOM: Biologically Informed Flow Matching for Transcriptomic Virtual Embryo Modeling (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.10.26.761895)]

- **[Causal Mediator Dynamics]** `[Gene Regulation]` `[Perturbation]` `[Dynamics]` Inferring gene regulatory networks from single-cell perturbation data by optimizing causal reach of latent mediator dynamics (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.11.05.764481)] [[code](https://github.com/welch-lab/causalode)] ![GitHub stars](https://img.shields.io/github/stars/welch-lab/causalode.svg?logo=github&label=Stars)

- **[Predicted-NN-distance]** `[Perturbation]` `[Foundation Model]` `[Evaluation & Measurement]` A low-rank decoder bottleneck bounds reliability in foundation-model perturbation prediction (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=DjV66HdJ1r)] [[preprint](https://arxiv.org/abs/2611.05849)]

- **[NOVA]** `[Morphology]` `[Perturbation]` `[Representation Learning]` Biological Graph Priors Enable Representation Learning for Cellular Microscopy (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=dgCUPMyqg5)]

- **[PT-RAG]** `[Perturbation]` Differentiable Retrieval-Augmented Generation for Predicting Cellular Responses to Gene Perturbation (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=UbCFFQ9TmZ)] [[preprint](https://arxiv.org/abs/2603.07233)] [[code](https://github.com/difra100/PT-RAG_NIPS)] ![GitHub stars](https://img.shields.io/github/stars/difra100/PT-RAG_NIPS.svg?logo=github&label=Stars)

- **[DynaCell]** `[Morphology]` `[Benchmark]` `[Dataset]` `[Perturbation]` `[Evaluation & Measurement]` DynaCell: an Evaluation Framework for Dynamic 3D Virtual Staining of Live Cells (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=Uc0kjRCFXo)] [[preprint](https://arxiv.org/abs/2611.02324)]

- **[SPEAR]** `[Perturbation]` Spectral Adaptive Repositioning for Flow-Based Single-Cell Perturbation Modeling (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=VsHXKYG0Sq)]

- **[scOntoFM]** `[Foundation Model]` `[Representation Learning]` Learning Biological Hierarchies in Single-Cell Foundation Models (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=bbkLH5srxD)] [[preprint](https://arxiv.org/abs/2611.10838)]

- **[Regulator Tokens]** `[Spatial]` `[Morphology]` `[Multimodal]` `[Gene Regulation]` Pathway-Aligned Regulator Tokens for Interpretable Spatial Gene Expression Prediction from Histology (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=9gb3vNBdFP)]

- **[scIFLF]** `[Spatial]` `[Dynamics]` `[Gene Regulation]` Identifiable Feedback-Controlled Latent Flow for Unpaired Single-cell Spatio-Temporal Dynamics (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=06mL3T4arr)]

- **[TraceSim]** `[Dynamics]` `[Benchmark]` TraceSim: A Generative Simulator and Benchmark for Joint scRNA-seq and Lineage Tracing (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=KQzlJvrFVl)]

- **[PACE]** `[Dynamics]` PACE: Geometry-Aware Bridge Transport for Single-Cell Trajectory Inference (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=2PQtt7QLHJ)] [[preprint](https://arxiv.org/abs/2605.18587)] [[code](https://github.com/AI4Science-WestlakeU/PACE)] ![GitHub stars](https://img.shields.io/github/stars/AI4Science-WestlakeU/PACE.svg?logo=github&label=Stars)

- **[TopoScape]** `[Spatial]` `[Morphology]` `[Multimodal]` Layout Before Pixels: Topology-Anchored Transcriptome-to-Histology Generation (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=V7ybz9CSNM)]

- **[GRNAgent]** `[Agent]` `[Gene Regulation]` `[Multimodal]` GRNAgent: A Multimodal Graph Reasoning Agent for Gene Regulatory Network Inference (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=nlaQh30azU)]

- **[AI in Single-Cell Genomics]** `[Review]` `[Foundation Model]` `[Virtual Cell]` `[Perturbation]` `[Gene Regulation]` `[Multimodal]` Emerging frontiers for AI in single-cell genomics (**Molecular Cell 2026**) [[paper](https://doi.org/10.1016/j.molcel.2026.09.014)]

- **[bento-sc]** `[Foundation Model]` `[Evaluation & Measurement]` `[Benchmark]` A systematic assessment of single-cell language model configurations (**NAR Genomics and Bioinformatics 2026**) [[paper](https://doi.org/10.1093/nargab/lqag095)] [[preprint](https://doi.org/10.1101/2025.04.02.646825)] [[code](https://github.com/gdewael/bento-sc)] ![GitHub stars](https://img.shields.io/github/stars/gdewael/bento-sc.svg?logo=github&label=Stars)

- **[BulkFormer]** `[Foundation Model]` `[Representation Learning]` `[Related]` BulkFormer: A large-scale foundation model for bulk transcriptomes (**Cell Systems 2026**) [[paper](https://doi.org/10.1016/j.cels.2026.101657)] [[preprint](https://doi.org/10.1101/2025.06.11.659222)] [[code](https://github.com/KangBoming/BulkFormer)] ![GitHub stars](https://img.shields.io/github/stars/KangBoming/BulkFormer.svg?logo=github&label=Stars)

- **[CardamomOT]** `[Gene Regulation]` `[Dynamics]` `[Perturbation]` CardamomOT: A mechanistic optimal transport-based framework for gene regulatory network inference, trajectory reconstruction and generative modeling (**PLOS Computational Biology 2026**) [[paper](https://doi.org/10.1371/journal.pcbi.1014838)] [[preprint](https://doi.org/10.64898/2026.03.31.715390)] [[code](https://github.com/eliasventre/CardamomOT)] ![GitHub stars](https://img.shields.io/github/stars/eliasventre/CardamomOT.svg?logo=github&label=Stars) [[documentation](https://cardamomot.readthedocs.io/en/latest/)]

- **[CauTrigger]** `[Perturbation]` `[Gene Regulation]` `[Intervention Design]` CauTrigger: deciphering biological system state transitions by hierarchical causal decomposition (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03274-9)] [[code](https://github.com/ChengmingZhang-CAS/CauTrigger)] ![GitHub stars](https://img.shields.io/github/stars/ChengmingZhang-CAS/CauTrigger.svg?logo=github&label=Stars)

- **[CCCvelo]** `[Dynamics]` `[Spatial]` `[Gene Regulation]` Decoding cell state transitions driven by dynamic cell–cell communication in spatial transcriptomics (**Nature Computational Science 2026**) [[paper](https://doi.org/10.1038/s43588-025-00934-2)] [[code](https://github.com/SunXQlab/CCCvelo)] ![GitHub stars](https://img.shields.io/github/stars/SunXQlab/CCCvelo.svg?logo=github&label=Stars) [[reproducibility](https://github.com/SunXQlab/CCCvelo-analysis)]

- **[3D Spheroid Cell Painting]** `[Morphology]` `[Perturbation]` `[Dataset]` High-content morphological profiling by Cell Painting in 3D spheroids (**Nature Communications 2026**) [[paper](https://doi.org/10.1038/s41467-026-78596-5)] [[preprint](https://doi.org/10.1101/2025.02.05.636642)] [[code](https://github.com/pharmbio/colopaint3D)] ![GitHub stars](https://img.shields.io/github/stars/pharmbio/colopaint3D.svg?logo=github&label=Stars) [[dataset](https://www.ebi.ac.uk/biostudies/bioimages/studies/S-BIAD2254)]

- **[Combinatorial TF Screening]** `[Perturbation]` `[Intervention Design]` Pooled combinatorial screening identifies transcription factor sets that drive hematopoietic progenitor-like cell fate (**Cell Systems 2026**) [[paper](https://doi.org/10.1016/j.cels.2026.101644)]

- **[Counting Cells Baseline]** `[Evaluation & Measurement]` `[Morphology]` `[Benchmark]` `[Perturbation]` Counting cells can accurately predict small-molecule bioactivity benchmarks (**Nature Communications 2026**) [[paper](https://doi.org/10.1038/s41467-026-68725-5)] [[preprint](https://doi.org/10.1101/2025.04.27.650853)] [[code](https://github.com/srijitseal/The_Seal_Files)] ![GitHub stars](https://img.shields.io/github/stars/srijitseal/The_Seal_Files.svg?logo=github&label=Stars) [[data](https://doi.org/10.5281/zenodo.17168185)]

- **[CoxFormer]** `[Representation Learning]` `[Spatial]` `[Multimodal]` CoxFormer enables spatial omics inference with multimodal generative modeling (**Nature Communications 2026**) [[paper](https://doi.org/10.1038/s41467-026-76404-8)] [[preprint](https://doi.org/10.21203/rs.3.rs-9062650/v1)] [[code](https://github.com/yyyancy/CoxFormer)] ![GitHub stars](https://img.shields.io/github/stars/yyyancy/CoxFormer.svg?logo=github&label=Stars) [[documentation](https://coxformer.readthedocs.io/en/latest/)]

- **[D-SPIN]** `[Gene Regulation]` `[Perturbation]` D-SPIN constructs regulatory network models from scRNA-seq that reveal organizing principles of perturbation response (**Cell 2026**) [[paper](https://doi.org/10.1016/j.cell.2026.04.028)] [[preprint](https://doi.org/10.1101/2023.04.19.537364)] [[code](https://github.com/JialongJiang/DSPIN)] ![GitHub stars](https://img.shields.io/github/stars/JialongJiang/DSPIN.svg?logo=github&label=Stars) [[data](https://doi.org/10.22002/2cjss-wgh69)]

- **[DiffusionOT]** `[Dynamics]` `[Perturbation]` `[Gene Regulation]` Learning stochastic dynamics and cell-fate landscapes from single-cell snapshots via optimal transport (**Science Advances 2026**) [[paper](https://doi.org/10.1126/sciadv.aeb4205)] [[code](https://github.com/liujuntan/DiffusionOT)] ![GitHub stars](https://img.shields.io/github/stars/liujuntan/DiffusionOT.svg?logo=github&label=Stars)

- **[DynaVelo]** `[Dynamics]` `[Perturbation]` `[Gene Regulation]` `[Multimodal]` `[Intervention Design]` Deep dynamical models of single-cell multiomic velocities predict loss-of-function and rescue perturbations in B cells (**Nature Biotechnology 2026**) [[paper](https://doi.org/10.1038/s41587-026-03348-1)] [[preprint](https://doi.org/10.1101/2025.04.24.650458)] [[code](https://github.com/karbalayghareh/DynaVelo)] ![GitHub stars](https://img.shields.io/github/stars/karbalayghareh/DynaVelo.svg?logo=github&label=Stars) [[data](https://doi.org/10.6084/m9.figshare.29169602)]

- **[ELISA]** `[Agent]` `[Multimodal]` ELISA (Embedding-Linked Interactive Single-cell Agent): an interpretable hybrid generative Artificial Intelligence agent for expression-grounded discovery in single-cell genomics (**Briefings in Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bib/bbag501)] [[preprint](https://arxiv.org/abs/2603.11872)] [[code](https://github.com/omaruno/ELISA-An-AI-Agent-for-Expression-Grounded-Discovery-in-Single-Cell-Genomics)] ![GitHub stars](https://img.shields.io/github/stars/omaruno/ELISA-An-AI-Agent-for-Expression-Grounded-Discovery-in-Single-Cell-Genomics.svg?logo=github&label=Stars)

- **[GLM-Prior]** `[Gene Regulation]` `[Foundation Model]` `[Multimodal]` GLM-Prior: a genomic language model for transferable sequence-derived priors in gene regulatory network inference (**Nature Communications 2026**) [[paper](https://doi.org/10.1038/s41467-026-77381-8)] [[preprint](https://doi.org/10.1101/2025.06.29.662198)] [[code](https://github.com/cskokgibbs/GLM-Prior)] ![GitHub stars](https://img.shields.io/github/stars/cskokgibbs/GLM-Prior.svg?logo=github&label=Stars) [[models](https://huggingface.co/collections/cskokgibbs/glm-prior)]

- **[GRNvelo]** `[Dynamics]` `[Gene Regulation]` `[Perturbation]` Multiscale learning of gene network-driven phenotypic dynamics of single cells (**Molecular Systems Biology 2026**) [[paper](https://doi.org/10.1038/s44320-026-00220-x)] [[code](https://github.com/SunXQlab/GRNvelo)] ![GitHub stars](https://img.shields.io/github/stars/SunXQlab/GRNvelo.svg?logo=github&label=Stars)

- **[LCD]** `[Perturbation]` `[Gene Regulation]` Latent causal diffusions for single-cell perturbation modeling (**PNAS 2026**) [[paper](https://doi.org/10.1073/pnas.2602630123)] [[preprint](https://arxiv.org/abs/2601.15341)] [[code](https://github.com/larslorch/lcd-clipr)] ![GitHub stars](https://img.shields.io/github/stars/larslorch/lcd-clipr.svg?logo=github&label=Stars)

- **[PaSCient]** `[Representation Learning]` Learning multi-cellular representations of single-cell transcriptomics data enables characterization of patient-level disease states (**Cell Systems 2026**) [[paper](https://doi.org/10.1016/j.cels.2026.101570)] [[preprint](https://doi.org/10.1101/2024.11.18.624166)]

- **[RNA Fingerprinting]** `[Perturbation]` `[Representation Learning]` Mapping transcriptional responses to cellular perturbations with RNA fingerprinting (**Cell 2026**) [[paper](https://doi.org/10.1016/j.cell.2026.09.017)] [[preprint](https://doi.org/10.1101/2025.09.19.676866)] [[code](https://github.com/satijalab/rna-fingerprinting)] ![GitHub stars](https://img.shields.io/github/stars/satijalab/rna-fingerprinting.svg?logo=github&label=Stars) [[data](https://doi.org/10.5281/zenodo.17127744)]

- **[scDiffusion-X]** `[Multimodal]` `[Representation Learning]` `[Gene Regulation]` `[Perturbation]` A multi-modal diffusion model with dual-cross-attention for multi-omics data generation and translation (**Nature Communications 2026**) [[paper](https://doi.org/10.1038/s41467-026-71744-x)] [[preprint](https://doi.org/10.1101/2025.02.27.640020)] [[code](https://github.com/EperLuo/scDiffusion-X)] ![GitHub stars](https://img.shields.io/github/stars/EperLuo/scDiffusion-X.svg?logo=github&label=Stars) [[models](https://figshare.com/articles/dataset/scDiffusion-X/28582061)]

- **[scE2TM]** `[Representation Learning]` `[Perturbation]` scE2TM improves single-cell embedding interpretability and reveals cellular perturbation signatures (**Nature Communications 2026**) [[paper](https://doi.org/10.1038/s41467-026-76825-5)] [[preprint](https://arxiv.org/abs/2507.08355)] [[code](https://github.com/li-lab-mcgill/scE2TM)] ![GitHub stars](https://img.shields.io/github/stars/li-lab-mcgill/scE2TM.svg?logo=github&label=Stars)

- **[SCIGMA]** `[Spatial]` `[Multimodal]` `[Representation Learning]` `[Protein]` `[Tool]` Scalable, generalizable and uncertainty-aware integration of spatial multiomics across diverse modalities and platforms with SCIGMA (**Nature Genetics 2026**) [[paper](https://doi.org/10.1038/s41588-026-02706-8)] [[preprint](https://doi.org/10.64898/2026.04.19.718223)] [[code](https://github.com/YMa-lab/SCIGMA)] ![GitHub stars](https://img.shields.io/github/stars/YMa-lab/SCIGMA.svg?logo=github&label=Stars) [[documentation](https://scigma-tutorial.readthedocs.io/en/latest/)] [[reproducibility](https://github.com/YMa-lab/SCIGMA_analyses)]

- **[Single-Cell Agent Benchmark]** `[Agent]` `[Benchmark]` Benchmarking LLM-based agents for single-cell omics analysis (**Genome Biology 2026**) [[paper](https://doi.org/10.1186/s13059-026-03998-z)] [[preprint](https://arxiv.org/abs/2508.13201)] [[code](https://github.com/lyyang01/bioagent-benchmark)] ![GitHub stars](https://img.shields.io/github/stars/lyyang01/bioagent-benchmark.svg?logo=github&label=Stars) [[dataset](https://doi.org/10.5281/zenodo.17291196)]

- **[SPARCS]** `[Morphology]` `[Perturbation]` `[Tool]` `[Protein]` `[Multimodal]` SPARCS enables scalable recovery of complex image-based phenotypes for genetic screening (**Cell 2026**) [[paper](https://doi.org/10.1016/j.cell.2026.09.021)] [[preprint](https://doi.org/10.1101/2023.06.01.542416)] [[code](https://github.com/MannLabs/SPARCSpy)] ![GitHub stars](https://img.shields.io/github/stars/MannLabs/SPARCSpy.svg?logo=github&label=Stars) [[image-processing code](https://github.com/MannLabs/SPARCStools)]

- **[TFActProfiler]** `[Gene Regulation]` `[Perturbation]` `[Dataset]` A transcription factor regulatory atlas for activity inference and perturbation prediction (**Nucleic Acids Research 2026**) [[paper](https://doi.org/10.1093/nar/gkag897)] [[preprint](https://doi.org/10.1101/2025.10.05.680506)] [[code](https://github.com/HikaruSugimoto/tfactprofiler)] ![GitHub stars](https://img.shields.io/github/stars/HikaruSugimoto/tfactprofiler.svg?logo=github&label=Stars) [[project](https://tfact.wpgsa.org/)] [[dataset](https://zenodo.org/records/20779282)]

- **[Whole-Cell Digital Twin]** `[Virtual Cell]` `[Morphology]` `[Dynamics]` `[Perturbation]` Whole-cell particle-based digital twin simulations from 4D lattice light-sheet microscopy data (**Cell 2026**) [[paper](https://doi.org/10.1016/j.cell.2026.06.010)] [[preprint](https://doi.org/10.1101/2025.04.09.647865)]

- **[ATLAS]** `[Multimodal]` `[Dynamics]` `[Representation Learning]` ATLAS: Adaptive Temporal Learning for Single-Cell Multi-Omics Alignment and Dynamics (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=TEIXzoW2jj)]

- **[Bigger Isn't Better]** `[Review]` `[Foundation Model]` Bigger Isn’t Better: Why the Indiscriminate Scaling of Foundation Models Can’t Solve Biology (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=1SNf7AVj6d)]

- **[Bulk Causal Recoverability]** `[Gene Regulation]` `[Evaluation & Measurement]` On the Recoverability of Causal Relations from Bulk Gene Expression Data (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=pKBv1h4LAZ)] [[preprint](https://arxiv.org/abs/2606.00568)]

- **[Cellina]** `[Spatial]` `[Perturbation]` `[Representation Learning]` Querying Counterfactuals on Tissue Graphs with Supervised Disentanglement (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=YYY27OR76u)] [[preprint](https://arxiv.org/abs/2606.08493)] [[code](https://github.com/PMBio/cellina)] ![GitHub stars](https://img.shields.io/github/stars/PMBio/cellina.svg?logo=github&label=Stars) [[documentation](https://cellina.readthedocs.io)] [[reproducibility](https://github.com/PMBio/cellina-reproducibility)]

- **[ChanSFormer]** `[Morphology]` `[Representation Learning]` ChanSFormer: A Channel Agnostic Vision Transformer for Multi-Channel Cell Painting Images (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=ov9pIIpqw4)] [[preprint](https://arxiv.org/abs/2611.06015)]

- **[Chem-PerturBridge]** `[Dataset]` `[Perturbation]` `[Benchmark]` `[Evaluation & Measurement]` Chem-PerturBridge: a harmonized compendium of small molecule perturbation transcriptomic effects (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=UFv9oyIlVq)] [[preprint](https://arxiv.org/abs/2605.31522)] [[code](https://github.com/theislab/Chem-PerturBridge)] ![GitHub stars](https://img.shields.io/github/stars/theislab/Chem-PerturBridge.svg?logo=github&label=Stars) [[dataset](https://huggingface.co/datasets/theislab/chem-perturbridge)] [[analysis code](https://github.com/theislab/Chem-PerturBridge_analysis)] [[LPM model code](https://github.com/theislab/chem-perturbridge_lpm)] [[OP3 signatures code](https://github.com/theislab/op3_signatures)]

- **[Cross-Cell-Line Controls]** `[Perturbation]` `[Evaluation & Measurement]` `[Benchmark]` `[Foundation Model]` Cross-Cell-Line Perturbation Prediction Needs Controls (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=lnpzb1HvwX)]

- **[CytoWave]** `[Perturbation]` `[Foundation Model]` CytoWave: Perturbation-Centric Pretraining for Single-Cell Response Prediction (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=sx5qHeS9ux)] [[preprint](https://arxiv.org/abs/2611.02311)]

- **[DragH2ST]** `[Spatial]` `[Morphology]` `[Multimodal]` `[Gene Regulation]` Dynamic Regulatory Graph Learning for Histology-to-Spatial Transcriptomics (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=gJdp2KTAFJ)]

- **[EVA-RNA]** `[Foundation Model]` `[Representation Learning]` When Transcriptomic Foundation Models Scale: Domain-Focused Pretraining for Drug Development in Immunology and Inflammation (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=oTXdmO0QFD)] [[models](https://huggingface.co/ScientaLab/eva-rna)]

- **[Flow Matching in ST]** `[Spatial]` `[Morphology]` `[Multimodal]` When Does Flow Matching Help Deterministic Multimodal Prediction: A Spatial Transcriptomics Study (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=goLFZzz8Fi)] [[code](https://anonymous.4open.science/r/Understanding-When-Flow-Matching-Helps-Deterministic-Multimodal-Prediction-B426/)]

- **[HoloGene]** `[Spatial]` HoloGene: Learning to Lift Sliced Spatial Transcriptomics to Holistic 3D Gene Fields (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=UPzmDuUKQ3)] [[preprint](https://arxiv.org/abs/2611.20368)]

- **[LeCellModel]** `[Representation Learning]` `[JEPA]` LeCellModel: Interpretable Density Estimation over the Gene Expression Manifold (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=LiIO6ykiB6)] [[preprint](https://arxiv.org/abs/2611.30955)]

- **[MapPFN]** `[Perturbation]` `[Foundation Model]` MapPFN: Learning Causal Perturbation Maps in Context (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=skdhOj5NkC)] [[preprint](https://arxiv.org/abs/2601.21092)] [[code](https://github.com/marvinsxtr/MapPFN)] ![GitHub stars](https://img.shields.io/github/stars/marvinsxtr/MapPFN.svg?logo=github&label=Stars) [[project](https://marvinsxtr.github.io/MapPFN)] [[models](https://huggingface.co/marvinsxtr/MapPFN)] [[dataset](https://huggingface.co/datasets/marvinsxtr/MapPFN)]

- **[MorphGen]** `[Morphology]` `[Perturbation]` MorphGen: Controllable Cell-Image Generation with Biological Representation Alignment (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=SLQ96uBfLV)] [[preprint](https://arxiv.org/abs/2510.01298)] [[code](https://github.com/czi-ai/MorphGen)] ![GitHub stars](https://img.shields.io/github/stars/czi-ai/MorphGen.svg?logo=github&label=Stars)

- **[MorphoHELM]** `[Benchmark]` `[Morphology]` `[Evaluation & Measurement]` `[Representation Learning]` MorphoHELM: A Comprehensive Benchmark for Evaluating Representations for Microscopy-Based Morphology Assays (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=Lw6zDn55qc)] [[preprint](https://arxiv.org/abs/2605.15383)] [[code](https://github.com/microsoft/MorphoHELM)] ![GitHub stars](https://img.shields.io/github/stars/microsoft/MorphoHELM.svg?logo=github&label=Stars)

- **[MUSS]** `[Gene Regulation]` `[Multimodal]` `[Representation Learning]` MUSS: A Multi-scale and Sequence-based Model for Single-cell Gene Regulation (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=jamWXjBXkt)]

- **[OrgBench / OrgFM]** `[Morphology]` `[Benchmark]` `[Foundation Model]` `[Representation Learning]` Adapting Vision Transformers to Organoid Imaging (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=gtWsD9XmKl)]

- **[PhenoAIR]** `[Morphology]` `[Agent]` `[Perturbation]` From Retrieval to Reasoning: Agentic Mechanism Prediction from Cell Painting Profiles (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=40FqRHHc3L)] [[preprint](https://arxiv.org/abs/2609.36406)] [[code](https://github.com/The-Real-JerryChen/PhenoAIR_NeurIPS26)] ![GitHub stars](https://img.shields.io/github/stars/The-Real-JerryChen/PhenoAIR_NeurIPS26.svg?logo=github&label=Stars) [[dataset](https://huggingface.co/datasets/Jerrychen229/PhenoAIR_MOA)]

- **[Plausibility Is Not Prediction]** `[Evaluation & Measurement]` `[Perturbation]` `[Agent]` `[Virtual Cell]` Plausibility Is Not Prediction: Contrastive Evidence for LLM-Based Cellular Perturbation Reasoning (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=TK0wNbf8IH)] [[preprint](https://arxiv.org/abs/2606.01042)]

- **[scDecomp]** `[Multimodal]` `[Representation Learning]` Decomposed Representations Mitigate the Alignment–Specificity Trade-off in Multi-Omics (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=tY6lfTLggZ)]

- **[scPertCRL]** `[Perturbation]` Causally Structured Differential Network Modeling for Single-Cell Perturbation Prediction (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=v30gAQvUAX)]

- **[scShapeBench]** `[Benchmark]` `[Dataset]` `[Evaluation & Measurement]` scShapeBench: Discovering geometry from high dimensional scRNAseq data (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=eE5wOtNka2)] [[preprint](https://arxiv.org/abs/2605.12662)] [[dataset](https://huggingface.co/datasets/scShape-Benchmark/scShapeBench)]

- **[scTrilemma]** `[Representation Learning]` scTrilemma: Balancing Identity, Invariance, and Fidelity in Single-Cell Representation Learning (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=V8h1VhYtud)] [[preprint](https://arxiv.org/abs/2609.38840)] [[code](https://github.com/yunhak0/scTrilemma)] ![GitHub stars](https://img.shields.io/github/stars/yunhak0/scTrilemma.svg?logo=github&label=Stars)

- **[scWavelet]** `[Multimodal]` `[Representation Learning]` Multi-Scale Representation Learning for Single-Cell Multi-Omics (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=g8gHNmVwmS)]

- **[sMMC-22M]** `[Dataset]` `[Benchmark]` `[Spatial]` `[Morphology]` `[Multimodal]` `[Foundation Model]` sMMC-22M: A Context-Aware Dataset and Benchmark for Single-Cell Spatial Transcriptomics (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=Hk85ZGSGbQ)]

- **[spora]** `[Dataset]` `[Spatial]` `[Protein]` `[Multimodal]` `[Benchmark]` `[Tool]` `[Foundation Model]` spora: A Unified Multimodal Dataset and Platform for Spatial Proteomics (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=3pB5d76pyz)] [[preprint](https://arxiv.org/abs/2610.24002)] [[code](https://github.com/bunnelab/spora-bench)] ![GitHub stars](https://img.shields.io/github/stars/bunnelab/spora-bench.svg?logo=github&label=Stars) [[dataset](https://spora.bioimagearchive.org/)] [[documentation](https://spora.epfl.ch/docs/)] [[spora-io code](https://github.com/bunnelab/spora-io)]

- **[Vermeer]** `[Protein]` `[Morphology]` `[Multimodal]` Vermeer: Autoregressive generative modeling of microscopy predicts protein localization (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=02iC73NJ6H)] [[preprint](https://doi.org/10.64898/2026.06.01.729395)] [[code](https://github.com/microsoft/vermeer)] ![GitHub stars](https://img.shields.io/github/stars/microsoft/vermeer.svg?logo=github&label=Stars)

- **[ALHENA]** `[Morphology]` `[Spatial]` `[Foundation Model]` `[Multimodal]` `[Representation Learning]` `[Tool]` ALHENA, an H&E encoder distilled from transcriptomic foundation models for multi-scale slide analysis (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.10.20.760439)] [[code](https://github.com/prism-oncology/ALHENA)] ![GitHub stars](https://img.shields.io/github/stars/prism-oncology/ALHENA.svg?logo=github&label=Stars) [[models](https://huggingface.co/prism-oncology/ALHENA)] [[project](https://prism-oncology.github.io/ALHENA/)]

- **[AmbiModBench]** `[Benchmark]` `[Perturbation]` `[Evaluation & Measurement]` AmbiModBench: Benchmarking Gene Perturbation Prediction Beyond Shared Responses (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2609.32527)] [[code](https://anonymous.4open.science/r/ambimod-4D5B/)] [[dataset](https://huggingface.co/datasets/wozhen/ambimod)]

- **[AssayLoop]** `[Benchmark]` `[Intervention Design]` `[Perturbation]` Biology-in-the-loop: Amortized Adaptive Hit Discovery in CRISPR Screens (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2609.11877)] [[code](https://github.com/genentech/assayloop)] ![GitHub stars](https://img.shields.io/github/stars/genentech/assayloop.svg?logo=github&label=Stars) [[project](https://genentech.github.io/AssayLoop)] [[models & data](https://huggingface.co/collections/Genentech/assaybench)]

- **[ATAC-to-RNA Benchmark]** `[Benchmark]` `[Multimodal]` `[Evaluation & Measurement]` An autoencoder outperforms two transformers on prediction of gene expression from chromatin accessibility (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2610.28853)] [[code](https://doi.org/10.6084/m9.figshare.34617930)]

- **[BatchBench]** `[Benchmark]` `[Morphology]` `[Evaluation & Measurement]` BatchBench: Benchmarking AI Robustness to Batch Effects and Domain Shift in Biomedical Images - A JUMP Cell Painting Leaderboard (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2610.30104)] [[code](https://github.com/ml-jku/batchbench-baselines)] ![GitHub stars](https://img.shields.io/github/stars/ml-jku/batchbench-baselines.svg?logo=github&label=Stars) [[leaderboard](https://huggingface.co/spaces/ai-lab-jku/jumpcp-challenge)] [[dataset](https://huggingface.co/datasets/ai-lab-jku/jumpcp-challenge-datasets)]

- **[BioBench]** `[Benchmark]` `[Evaluation & Measurement]` `[Representation Learning]` Beyond Accuracy: Benchmarking the Reproducibility and Robustness of Single-Cell Embeddings (**Research Square 2026**) [[preprint](https://doi.org/10.21203/rs.3.rs-11109782/v1)]

- **[Biological Input Use]** `[Evaluation & Measurement]` `[Multimodal]` `[Foundation Model]` `[Agent]` When Do Biological Reasoning Models Use Their Biological Inputs? (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2610.00898)] [[code](https://github.com/mims-harvard/bio-mirage)] ![GitHub stars](https://img.shields.io/github/stars/mims-harvard/bio-mirage.svg?logo=github&label=Stars) [[project](https://zitniklab.hms.harvard.edu/biomirage)]

- **[BioMod]** `[Foundation Model]` `[Representation Learning]` `[Perturbation]` BioMod: Biological Module Tokenization for Single-Cell Foundation Modeling (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.10.12.758490)]

- **[Bison]** `[Perturbation]` `[Benchmark]` Bison: Cross-Dataset Learning for Unseen-Compound Perturbation Prediction (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2609.32467)]

- **[Bolero]** `[Gene Regulation]` `[Multimodal]` `[Foundation Model]` `[Perturbation]` Predicting cell-state-specific gene regulation from DNA across species (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.10.19.760026)]

- **[Brieflow-auto]** `[Agent]` `[Morphology]` `[Perturbation]` `[Tool]` Harness-Driven Agentic Operation of Optical Pooled Screen Analysis (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2610.22617)] [[code](https://github.com/cheeseman-lab/brieflow-auto)] ![GitHub stars](https://img.shields.io/github/stars/cheeseman-lab/brieflow-auto.svg?logo=github&label=Stars) [[Brieflow pipeline](https://github.com/cheeseman-lab/brieflow)]

- **[Calibrated Benchmarking Audit]** `[Evaluation & Measurement]` `[Perturbation]` `[Benchmark]` Auditing Confidence-Calibrated Benchmarking of Single-Cell Perturbation Models (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.10.12.758706)]

- **[CEE]** `[Evaluation & Measurement]` `[Intervention Design]` `[Perturbation]` `[Benchmark]` Cause-excluded Effect Evaluation: a framework for the faithful assessment of genetic perturbation target identification (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.10.03.752923)]

- **[CellAudit]** `[Evaluation & Measurement]` `[Agent]` `[Perturbation]` `[Virtual Cell]` Discover, Falsify, Revise: Auditing Input-Use Claims from Source Code to Predictive Contribution in Agent-Discovered Cell Models (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2609.27234)] [[code](https://github.com/limengran98/CellAudit)] ![GitHub stars](https://img.shields.io/github/stars/limengran98/CellAudit.svg?logo=github&label=Stars) [[project](https://limengran98.github.io/CellAudit/)]

- **[CellChain]** `[Benchmark]` `[Perturbation]` `[Evaluation & Measurement]` `[Agent]` CellChain: Benchmarking Cross-Scale Evidence Use for Perturbation Reasoning (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2610.16346)]

- **[CellMAPP]** `[Morphology]` `[Perturbation]` `[Protein]` `[Tool]` Archetype analysis of multiplexed antibody imaging reveals interpretable morphological programs in optical pooled screens (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.10.07.757470)] [[code](https://github.com/Genentech/CHART)] ![GitHub stars](https://img.shields.io/github/stars/Genentech/CHART.svg?logo=github&label=Stars)

- **[CellNet]** `[Foundation Model]` `[Representation Learning]` Panoramic modelling of single-cell transcriptomes at scale with CellNet (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2610.21943)] [[code](https://github.com/daydayup-xq/CellNet)] ![GitHub stars](https://img.shields.io/github/stars/daydayup-xq/CellNet.svg?logo=github&label=Stars) [[project](https://cellnet.top/)]

- **[CELLO]** `[Spatial]` `[Morphology]` `[Multimodal]` Towards Scalable Context-Aware Single-Cell Spatial Transcriptomics Prediction from Histology Images (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=ZvH7ZrvJgK)] [[preprint](https://arxiv.org/abs/2609.36429)] [[code](https://github.com/zjgao02/CELLO)] ![GitHub stars](https://img.shields.io/github/stars/zjgao02/CELLO.svg?logo=github&label=Stars) [[models](https://huggingface.co/gaozijun/CELLO)] [[dataset](https://huggingface.co/datasets/gaozijun/cello_data)]

- **[CellScribe]** `[Foundation Model]` `[Multimodal]` `[Representation Learning]` From Closed-Set Annotation to In-Context Discovery: Biologically Grounded LLMs for Cellular Profiling (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.10.07.757352)]

- **[Centered Cross-Context Transfer]** `[Perturbation]` Centered cross-context perturbation transfer on the public 2025 Virtual Cell Challenge benchmark (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.10.20.760514)]

- **[ChromaPert]** `[Perturbation]` `[Multimodal]` `[Gene Regulation]` Beyond the Transcriptome: Chromatin-Informed Prediction of Cell-State-Dependent Perturbation Responses (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2610.09054)]

- **[CloneOT]** `[Perturbation]` `[Dynamics]` CloneOT: predicting clone-specific perturbation responses with lineage-supervised neural inverse optimal transport (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2610.16093)] [[code](https://github.com/poseidonchan/CloneOT)] ![GitHub stars](https://img.shields.io/github/stars/poseidonchan/CloneOT.svg?logo=github&label=Stars) [[documentation](https://poseidonchan.github.io/CloneOT/)]

- **[Concept Directions]** `[Foundation Model]` `[Representation Learning]` `[Related]` Representing biological concepts as directions in foundation model embeddings (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.10.10.758204)]

- **[COSMIC]** `[Morphology]` `[Multimodal]` `[Foundation Model]` `[Spatial]` Generative modeling reveals the connection between nuclear morphology and gene expression (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.01.22.700673)] [[code](https://github.com/mlbio-epfl/COSMIC)] ![GitHub stars](https://img.shields.io/github/stars/mlbio-epfl/COSMIC.svg?logo=github&label=Stars)

- **[CP-BG-Bench]** `[Benchmark]` `[Morphology]` `[Evaluation & Measurement]` `[Representation Learning]` Same Encoder, Different Winner: A Paired-View Framework for Cell Painting Encoder Evaluation (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2609.12761)]

- **[CRISPR Escape Dilution]** `[Evaluation & Measurement]` `[Perturbation]` Escaping cells dilute CRISPR screen responses unequally across cell types (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2610.35508)] [[code](https://github.com/xuanruihuang/which-cells-are-measured)] ![GitHub stars](https://img.shields.io/github/stars/xuanruihuang/which-cells-are-measured.svg?logo=github&label=Stars) [[software archive](https://doi.org/10.5281/zenodo.23480448)]

- **[CUBE]** `[Morphology]` `[Spatial]` `[Protein]` `[Multimodal]` `[Representation Learning]` CUBE: Multimodal Representation Learning Reveals Biological Structure Across Histomorphology, Spatial Protein Phenotypes, and Transcriptome-Associated Signals (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.09.14.751379)]

- **[DE Evaluation Pitfall]** `[Evaluation & Measurement]` `[Perturbation]` `[Benchmark]` A Pitfall in the Evaluation of Gene Perturbation Models (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2610.26267)]

- **[DeepMAST]** `[Agent]` `[Spatial]` `[Tool]` An evidence-governed agent harness for spatial transcriptomics prioritizes ICAM-1 as a target in lung fibrosis (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.10.22.760550)]

- **[DELPHAI]** `[Perturbation]` DELPHAI predicts heterogeneous perturbation responses with learned single-cell fitness (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.07.01.735965)]

- **[FM Perturbation Utility]** `[Foundation Model]` `[Perturbation]` `[Evaluation & Measurement]` `[Benchmark]` `[Representation Learning]` Foundation Models Improve Perturbation Response Prediction (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.02.18.706454)] [[code](https://github.com/genbio-ai/foundation-models-perturbation)] ![GitHub stars](https://img.shields.io/github/stars/genbio-ai/foundation-models-perturbation.svg?logo=github&label=Stars)

- **[GEM-GPT]** `[Intervention Design]` `[Perturbation]` `[Multimodal]` `[Foundation Model]` GEM-GPT Enables Personalized Cell Type-Resolved Therapeutic Design for Systems Pharmacology (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.07.17.739269)]

- **[GEMOT]** `[World Model]` `[Agent]` `[Dynamics]` `[Related]` GEMOT: Towards Mechanistic World Models for Biology (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.09.26.754619)]

- **[GENIE]** `[Agent]` `[Morphology]` `[Tool]` GENIE: a multi-agent system for closed-loop autonomous microscopy (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.10.12.758370)]

- **[GENOAR]** `[Dataset]` `[Agent]` `[Tool]` GENOAR: Global Engine for Navigating the Omnicell space via Agent-based Research (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.10.15.759380)]

- **[GeoSinkhorn Flow]** `[Perturbation]` `[Dynamics]` `[Protein]` GeoSinkhorn Flow: Geometry-Aware Flow Matching for Perturbation-Conditioned Dynamics in Single cell Data Phenoscapes (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.10.16.759724)]

- **[hallsim]** `[Virtual Cell]` `[Dynamics]` `[Perturbation]` `[Tool]` An AI-ready compositional framework for mechanistic aging research and in silico intervention testing (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.09.22.753641)] [[code](https://github.com/BabaJaguska/HallSim)] ![GitHub stars](https://img.shields.io/github/stars/BabaJaguska/HallSim.svg?logo=github&label=Stars)

- **[H&E-to-ST Error Structure]** `[Evaluation & Measurement]` `[Spatial]` `[Morphology]` `[Multimodal]` Is H&E Image-to-Spatial Transcriptomics Simpler Than It Looks? (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2609.32857)]

- **[HistAgent]** `[Agent]` `[Foundation Model]` `[Spatial]` `[Morphology]` `[Multimodal]` HistAgent: an evidence-grounded agent for spatial molecular reasoning from routine histology (**Research Square 2026**) [[preprint](https://doi.org/10.21203/rs.3.rs-10677502/v1)] [[code (project)](https://github.com/zipging/HistAgent)] ![GitHub stars](https://img.shields.io/github/stars/zipging/HistAgent.svg?logo=github&label=Stars) [[models](https://huggingface.co/wli13/HistAgent)]

- **[Immune World Model]** `[World Model]` `[Agent]` `[Perturbation]` `[Intervention Design]` An immune world model for multiscale forecasting and therapeutic hypothesis generation (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2609.14709)]

- **[InverseBench]** `[Intervention Design]` `[Benchmark]` `[Evaluation & Measurement]` `[Perturbation]` Information contracts determine what inverse perturbation benchmarks measure (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.10.19.760271)]

- **[Mechanisms Matter]** `[Perturbation]` `[Evaluation & Measurement]` `[Benchmark]` Mechanisms Matter: Transportability of Cellular Perturbation Effects (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.05.08.723625)] [[code](https://github.com/microsoft/mechanisms_matter)] ![GitHub stars](https://img.shields.io/github/stars/microsoft/mechanisms_matter.svg?logo=github&label=Stars)

- **[MILK]** `[Tool]` `[Representation Learning]` Global tree encoding of atlas-scale single-cell genomics (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.08.31.747971)]

- **[MRFlow]** `[Virtual Cell]` `[Perturbation]` MRFlow: Mechanism-Structured Residual Flow Matching for Virtual Cell Perturbation Prediction (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2610.13966)]

- **[OmicsBench]** `[Agent]` `[Benchmark]` `[Evaluation & Measurement]` OmicsBench: a long-horizon multi-turn benchmark of AI agents on research-study-scale bioinformatics (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2610.21074)] [[code](https://huggingface.co/datasets/gideonshaked/OmicsBench)] [[data](https://huggingface.co/datasets/gideonshaked/OmicsBench-grader-databases)]

- **[OmniVCBench]** `[Virtual Cell]` `[Benchmark]` `[Agent]` `[Multimodal]` `[Evaluation & Measurement]` OmniVCBench: Benchmarking Evidence-Grounded Multimodal Reasoning Towards AI Virtual Cells (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2609.37773)] [[code](https://anonymous.4open.science/r/OmniVCBench)]

- **[P2P]** `[Perturbation]` `[Virtual Cell]` P2P: Cross-View Population Denoising for Unpaired Single-Cell Perturbation Response Prediction (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2609.34391)]

- **[EL-PERTURB]** `[Benchmark]` `[Perturbation]` `[Evaluation & Measurement]` Genetic Perturbation Prediction Models Fail Out-of-Distribution: A Rigorous Benchmark and Systematic Evaluation (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.10.16.759604)] [[code (project)](https://github.com/ElucidataInc/EL-PERTURB)] ![GitHub stars](https://img.shields.io/github/stars/ElucidataInc/EL-PERTURB.svg?logo=github&label=Stars)

- **[Perturbation-Strength Averaging]** `[Evaluation & Measurement]` `[Perturbation]` Averaging in gene perturbation benchmarks hides perturbation-strength variation: Consequences for model evaluation (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.10.20.760537)]

- **[PerturbBridge (image)]** `[Perturbation]` `[Morphology]` `[Virtual Cell]` PerturbBridge: Direct Phenotypic Supervision for Cellular Perturbation Generation (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2610.17066)] [[code](https://github.com/yeung-lab/PerturbBridge)] ![GitHub stars](https://img.shields.io/github/stars/yeung-lab/PerturbBridge.svg?logo=github&label=Stars)

- **[PerturbEnergy]** `[Perturbation]` `[Representation Learning]` Learning Perturbation-Specific Representations through Conditional Energy Prior for Cellular Response Prediction (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2610.18456)] [[code](https://github.com/BlueWhaleLab/PerturbEnergy)] ![GitHub stars](https://img.shields.io/github/stars/BlueWhaleLab/PerturbEnergy.svg?logo=github&label=Stars)

- **[PETRO]** `[Perturbation]` `[Evaluation & Measurement]` `[Tool]` PETRO enables robust estimation of on-target perturbation effects in Perturb-seq (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.10.15.759256)] [[code (project)](https://github.com/zsun263/PETRO)] ![GitHub stars](https://img.shields.io/github/stars/zsun263/PETRO.svg?logo=github&label=Stars)

- **[Pooled-Screen Pseudoreplication]** `[Evaluation & Measurement]` `[Perturbation]` Shared clones make random cell halves look reproducible in pooled screens (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2610.32962)] [[code](https://github.com/xuanruihuang/random-halves-not-replicates)] ![GitHub stars](https://img.shields.io/github/stars/xuanruihuang/random-halves-not-replicates.svg?logo=github&label=Stars) [[software archive](https://doi.org/10.5281/zenodo.23476349)]

- **[PRAXIS-VirtualCell]** `[Virtual Cell]` `[Agent]` `[Tool]` `[Perturbation]` PRAXIS-VirtualCell: A Programmable and Trustworthy Framework for Agentic Virtual Cell Experiments (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2609.29221)]

- **[Reliability Transfer]** `[Foundation Model]` `[Evaluation & Measurement]` `[Perturbation]` Prediction transfer does not imply reliability transfer in single-cell foundation models (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.10.21.760716)]

- **[RevPert]** `[Intervention Design]` `[Perturbation]` RevPert: predicting candidate drivers of transcriptomic state transitions via gallery-native reverse perturbation (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.08.19.745674)]

- **[scDrug Response Benchmark]** `[Benchmark]` `[Perturbation]` `[Evaluation & Measurement]` Predicting Pre-treatment Resistance or Post-treatment Effect? A Systematic Benchmarking of Single-Cell Drug Response Models (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.04.10.717709)]

- **[SC-islet Digital Model]** `[Intervention Design]` `[Gene Regulation]` `[Dynamics]` `[Multimodal]` `[Perturbation]` Predictive control of human pancreatic cell fate using a digital model of in vitro differentiation (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.04.27.721124)]

- **[scACORN]** `[Agent]` `[Foundation Model]` `[Multimodal]` scACORN: Context-engineered agent orchestration of specialized small language models for single-cell transcriptomic interpretation (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.09.10.750801)]

- **[scDEFT]** `[Perturbation]` scDEFT: A deep learning framework for drug-effect prediction and counterfactual reasoning (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2609.10831)]

- **[scFM Confidence Reliability]** `[Foundation Model]` `[Evaluation & Measurement]` Cross-domain confidence reliability and remappability of frozen single-cell representations (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.08.31.748446)]

- **[scFM Layer Probes]** `[Foundation Model]` `[Evaluation & Measurement]` `[Benchmark]` `[Perturbation]` `[Representation Learning]` Beyond the Final Layer: Evaluating Single-Cell Foundation Model Representations for Molecular Prediction (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.10.05.756880)]

- **[scFM Long-Tail Benchmark]** `[Benchmark]` `[Foundation Model]` `[Evaluation & Measurement]` Rethinking Class Imbalance for Single-Cell Foundation Models: A Systematic Benchmark Across Architectures and Long-Tail Loss Functions (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2609.23325)] [[code](https://github.com/jz890/sc-imbalance)] ![GitHub stars](https://img.shields.io/github/stars/jz890/sc-imbalance.svg?logo=github&label=Stars)

- **[scFM Low-Data Benchmark]** `[Foundation Model]` `[Benchmark]` `[Evaluation & Measurement]` `[Representation Learning]` Benchmarking single-cell foundation models reveals an advantage in the low-data regime for cell-type and disease-state prediction (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.10.12.758421)]

- **[SHERLOCK]** `[Perturbation]` `[Representation Learning]` SHERLOCK: Structured representation learning and causal inference of downstream perturbation effects (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.09.25.754573)] [[code](https://github.com/azizilab/SHERLOCK)] ![GitHub stars](https://img.shields.io/github/stars/azizilab/SHERLOCK.svg?logo=github&label=Stars)

- **[Signature Recontextualization]** `[Perturbation]` `[Benchmark]` `[Evaluation & Measurement]` `[Tool]` A benchmarking framework for perturbational signature recontextualization across biological contexts (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.08.14.744937)] [[code (project)](https://github.com/montilab/sigrecon)] ![GitHub stars](https://img.shields.io/github/stars/montilab/sigrecon.svg?logo=github&label=Stars)

- **[Single-Cell Split Leakage]** `[Evaluation & Measurement]` `[Benchmark]` `[Tool]` Cell-level random splits leak group-owned answers in single-cell benchmarks (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.09.09.750484)]

- **[Slide-Level Batch Structure]** `[Evaluation & Measurement]` `[Spatial]` `[Foundation Model]` `[Morphology]` `[Multimodal]` `[Representation Learning]` Slide-level batch structure limits histology-guided supervision of transcriptomic foundation models (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.09.30.755585)] [[code](https://github.com/ratschlab/vision-guided-transcriptomics-fm-2026)] ![GitHub stars](https://img.shields.io/github/stars/ratschlab/vision-guided-transcriptomics-fm-2026.svg?logo=github&label=Stars) [[models](https://huggingface.co/umcconnell/vgtfm)]

- **[spaGFM]** `[Foundation Model]` `[Spatial]` `[Representation Learning]` `[Perturbation]` spaGFM is a scalable graph foundation model for spatial transcriptomics analyses (**Research Square 2026**) [[preprint](https://doi.org/10.21203/rs.3.rs-11012643/v1)] [[code](https://github.com/yzhong36/spaGFM)] ![GitHub stars](https://img.shields.io/github/stars/yzhong36/spaGFM.svg?logo=github&label=Stars) [[reproducibility](https://github.com/yzhong36/spaGFM_reproducibility)]

- **[SpatialOmicsLab]** `[Agent]` `[Spatial]` `[Tool]` SpatialOmicsLab: an integrated research environment for AI co-scientists in spatial transcriptomics (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.10.01.756049)] [[code](https://github.com/jiangyi01/SpatialOmicsLab)] ![GitHub stars](https://img.shields.io/github/stars/jiangyi01/SpatialOmicsLab.svg?logo=github&label=Stars)

- **[SafeDelta]** `[Evaluation & Measurement]` `[Perturbation]` A split-control criterion for few-shot adaptation in single-cell perturbation prediction (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.10.05.756906)] [[code](https://github.com/yyb2020/safedelta)] ![GitHub stars](https://img.shields.io/github/stars/yyb2020/safedelta.svg?logo=github&label=Stars)

- **[Beyond the Global Trend]** `[Evaluation & Measurement]` `[Perturbation]` Transcriptional perturbation effects remain structured beyond the leading global trend (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.10.05.756839)] [[code](https://github.com/liuqiyuanhhh/perturbation-structure)] ![GitHub stars](https://img.shields.io/github/stars/liuqiyuanhhh/perturbation-structure.svg?logo=github&label=Stars) [[data](https://doi.org/10.25442/hku.34002315)]

- **[SubcellPert]** `[Benchmark]` `[Perturbation]` `[Spatial]` `[Evaluation & Measurement]` `[Virtual Cell]` SubcellPert: Benchmarking Subcellular Perturbation Prediction (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.10.11.758305)] [[code](https://github.com/king159/SubcellPert)] ![GitHub stars](https://img.shields.io/github/stars/king159/SubcellPert.svg?logo=github&label=Stars) [[dataset](https://huggingface.co/datasets/king159/SubcellPert)] [[project](https://personal-page.wjh.app/SubcellPert/)]

- **[SVC]** `[Spatial]` `[Representation Learning]` `[Perturbation]` SVC: A Vision Transformer-based Spatially and Virtually Embedded Cell Model for Deciphering Subcellular Spatial Transcriptomic Heterogeneity (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.10.07.757371)] [[code](https://github.com/aster-ww/SVC)] ![GitHub stars](https://img.shields.io/github/stars/aster-ww/SVC.svg?logo=github&label=Stars) [[documentation](https://svc.readthedocs.io)] [[reproducibility](https://github.com/aster-ww/SVC-reproducibility)]

- **[SynGeneFlow]** `[Perturbation]` Synergy-Aware Residual Flow Matching for Single-Cell Perturbation Prediction (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2610.25021)]

- **[Tahoe-100M Response Axes]** `[Evaluation & Measurement]` `[Perturbation]` Two largely independent axes of drug transcriptional response in Tahoe-100M (**Research Square 2026**) [[preprint](https://doi.org/10.21203/rs.3.rs-10448056/v2)] [[code](https://doi.org/10.5281/zenodo.21449974)]

- **[TDEP]** `[Perturbation]` TDEP: Predicting Target Perturbation Response from Drug-Induced Transcriptomes (**Research Square 2026**) [[preprint](https://doi.org/10.21203/rs.3.rs-10699182/v1)]

- **[TempoBridge]** `[Perturbation]` `[Dynamics]` TempoBridge: Source-Conditioned Flow Matching with Optimal Transport Couplings for Single-Cell Population Transitions (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2610.04945)]

- **[Training Scale Re-evaluation]** `[Foundation Model]` `[Evaluation & Measurement]` `[Representation Learning]` Re-evaluating the benefit of training scale in cell foundation models (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.06.04.730272)]

- **[UOT-IOT]** `[Dynamics]` Identifiable inverse optimal transport for single-cell state transitions (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.10.01.756056)]

- **[VCLMU]** `[Virtual Cell]` `[World Model]` `[Perturbation]` VCLMU: Mechanism-Centric Virtual Cell World Modeling for Perturbation Response (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2610.04475)]

- **[Virtual ST Gene Representations]** `[Spatial]` `[Evaluation & Measurement]` `[Morphology]` `[Foundation Model]` `[Representation Learning]` `[Multimodal]` Pretrained gene representations transfer mean expression more broadly than spatial patterns in virtual spatial transcriptomics (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.09.15.751768)] [[code](https://github.com/tjchen020524/SpatioS2E)] ![GitHub stars](https://img.shields.io/github/stars/tjchen020524/SpatioS2E.svg?logo=github&label=Stars)

- **[Virtual-ST Uncertainty]** `[Evaluation & Measurement]` `[Benchmark]` `[Spatial]` `[Morphology]` Probabilistic uncertainty in virtual spatial transcriptomics from histology is largely redundant with the predicted mean (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.10.23.760875)] [[code](https://github.com/ratschlab/uncertainty-vst-2026)] ![GitHub stars](https://img.shields.io/github/stars/ratschlab/uncertainty-vst-2026.svg?logo=github&label=Stars)

- **[scPerturbBench (Sci Adv)]** `[Benchmark]` `[Perturbation]` `[Evaluation & Measurement]` A systematic comparison of single-cell perturbation response prediction models (**Science Advances 2026**) [[paper](https://doi.org/10.1126/sciadv.aed3414)] [[preprint](https://doi.org/10.1101/2024.12.23.630036)] [[code](https://github.com/TianGzlab/scPerturbBench)] ![GitHub stars](https://img.shields.io/github/stars/TianGzlab/scPerturbBench.svg?logo=github&label=Stars)

- **[PrePR-CT]** `[Perturbation]` Predicting and interpreting cell-type-specific drug responses in the small-data regime using inductive priors (**Nature Machine Intelligence 2026**) [[paper](https://www.nature.com/articles/s42256-026-01202-2)] [[preprint](https://doi.org/10.1101/2024.07.24.604816)] [[code](https://github.com/reem12345/Cell-Type-Specific-Graphs)] ![GitHub stars](https://img.shields.io/github/stars/reem12345/Cell-Type-Specific-Graphs.svg?logo=github&label=Stars)

- **[scPILOT]** `[Perturbation]` Predicting Single-Cell Perturbation Responses Across Biological Contexts With a Deep Generative Model Integrating Optimal Transport (**Advanced Science 2026**) [[paper](https://doi.org/10.1002/advs.77461)] [[code](https://github.com/yongzhuangliulab/scPILOT)] ![GitHub stars](https://img.shields.io/github/stars/yongzhuangliulab/scPILOT.svg?logo=github&label=Stars)

- **[PRIM]** `[Perturbation]` Incorporating valuable prior knowledge to improve deep learning prediction of genetic perturbation responses (**Genome Research 2026**) [[paper](https://doi.org/10.1101/gr.281523.125)]

- **[scDEBART]** `[Foundation Model]` `[Perturbation]` scDEBART: Predicting in silico Single-Cell Perturbation Responses via Large-Scale Differential Expression Learning (**ICML 2026**) [[paper](https://icml.cc/virtual/2026/poster/61521)]

- **[AdaPert]** `[Perturbation]` Learning Adaptive Perturbation-Conditioned Contexts for Robust Transcriptional Response Prediction (**ICML 2026**) [[paper](https://icml.cc/virtual/2026/poster/63076)] [[preprint](https://arxiv.org/abs/2602.18885)]

- **[CURE]** `[Intervention Design]` `[Perturbation]` `[Multimodal]` Reading the Cell, Designing the Cure: Perturbation-Conditioned Molecular Diffusion for Function-Oriented Drug Design (**ICML 2026**) [[paper](https://icml.cc/virtual/2026/poster/66023)] [[code](https://github.com/EdwardCurry/CURE_TBDD)] ![GitHub stars](https://img.shields.io/github/stars/EdwardCurry/CURE_TBDD.svg?logo=github&label=Stars)

- **[AROMA]** `[Virtual Cell]` `[Perturbation]` `[Multimodal]` AROMA: Augmented Reasoning Over a Multimodal Architecture for Virtual Cell Genetic Perturbation Modeling (**ACL Findings 2026**) [[preprint](https://arxiv.org/abs/2604.20263)] [[code](https://github.com/blazerye/AROMA)] ![GitHub stars](https://img.shields.io/github/stars/blazerye/AROMA.svg?logo=github&label=Stars)

- **[MultiFlow]** `[Perturbation]` `[Multimodal]` MultiFlow: coupled flow matching for predicting single-cell multiomic perturbation responses in unseen cellular contexts (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.08.20.746112)] [[code (project)](https://github.com/liuq-lab/MultiFlow)] ![GitHub stars](https://img.shields.io/github/stars/liuq-lab/MultiFlow.svg?logo=github&label=Stars)

- **[DRIFT]** `[Perturbation]` `[Representation Learning]` DRIFT: Disentangled Responsive-Invariant Flow Transport for Single-Cell Perturbation Prediction (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2609.35106)]

- **[scEGFlow]** `[Perturbation]` `[Morphology]` Generalizable single-cell perturbation response prediction using energy-guided flow matching (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2610.02232)]

- **[CIFM]** `[Virtual Cell]` `[Spatial]` `[Foundation Model]` `[Perturbation]` `[Intervention Design]` A Generative Virtual Tissue Model Enables Computational Design of Therapeutic Perturbation Strategies (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.08.12.743536)]

- **[PRiMeFlow]** `[Perturbation]` PRiMeFlow: Capturing Complex Expression Heterogeneity in Perturbation Response Modelling (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2604.13986)]

- **[scDrugPerturb-Bench]** `[Benchmark]` `[Evaluation & Measurement]` `[Perturbation]` A mechanism-annotated benchmark reveals limited fidelity to drug-response signatures in single-cell perturbation models (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.08.19.745729)]

- **[Intervention Geometry]** `[Evaluation & Measurement]` `[Perturbation]` `[Virtual Cell]` Virtual-cell models compress unseen intervention geometry through a target-specific generalization bottleneck (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.08.21.746243)]

- **[Calibrated Metrics]** `[Evaluation & Measurement]` `[Benchmark]` `[Perturbation]` Deep learning perturbation models can outperform baselines on calibrated metrics (**Nature Biotechnology 2026**) [[paper](https://www.nature.com/articles/s41587-026-03307-w)]

- **[Schmidt Center T-cell Challenge]** `[Benchmark]` `[Perturbation]` `[Intervention Design]` A community machine learning challenge to predict the effects of gene perturbations on T cell differentiation for cancer immunotherapy (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.05.21.726863)] [[challenge](https://www.ericandwendyschmidtcenter.org/cancer-immunotherapy-grand-data-science-challenge)]

- **[AlphaGenome]** `[Foundation Model]` `[Gene Regulation]` `[Multimodal]` `[Related]` Advancing regulatory variant effect prediction with AlphaGenome (**Nature 2026**) [[paper](https://www.nature.com/articles/s41586-025-10014-0)] [[preprint](https://doi.org/10.1101/2025.06.25.661532)] [[code (project)](https://github.com/google-deepmind/alphagenome_research)] ![GitHub stars](https://img.shields.io/github/stars/google-deepmind/alphagenome_research.svg?logo=github&label=Stars)

- **[ChromBERT]** `[Foundation Model]` `[Gene Regulation]` `[Representation Learning]` ChromBERT: A foundation model for learning interpretable representations for context-specific transcriptional regulatory networks (**Cell Genomics 2026**) [[paper](https://doi.org/10.1016/j.xgen.2025.101130)] [[preprint](https://doi.org/10.1101/2025.03.29.646077)] [[code](https://github.com/TongjiZhanglab/ChromBERT)] ![GitHub stars](https://img.shields.io/github/stars/TongjiZhanglab/ChromBERT.svg?logo=github&label=Stars)

- **[MaxToki]** `[Foundation Model]` `[Dynamics]` `[Perturbation]` `[Intervention Design]` Temporal AI model predicts drivers of cell state trajectories across human aging (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.03.30.715396)] [[code](https://github.com/NVIDIA/maxToki)] ![GitHub stars](https://img.shields.io/github/stars/NVIDIA/maxToki.svg?logo=github&label=Stars)

- **[CellMSA]** `[Foundation Model]` `[Representation Learning]` CellMSA: Context Modeling for Single-Cell Representation Learning (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=aqtv1iusCF)] [[preprint](https://arxiv.org/abs/2609.38908)] [[code](https://github.com/PharMolix/CellMSA)] ![GitHub stars](https://img.shields.io/github/stars/PharMolix/CellMSA.svg?logo=github&label=Stars)

- **[scELMo]** `[Foundation Model]` `[Representation Learning]` `[Multimodal]` Embeddings from language models are good learners for single-cell data analysis (**Patterns 2026**) [[paper](https://doi.org/10.1016/j.patter.2025.101431)] [[preprint](https://doi.org/10.1101/2023.12.07.569910)] [[code](https://github.com/HelloWorldLTY/scELMo)] ![GitHub stars](https://img.shields.io/github/stars/HelloWorldLTY/scELMo.svg?logo=github&label=Stars)

- **[SQUALL]** `[Foundation Model]` `[Spatial]` `[Multimodal]` `[Morphology]` A multimodal foundation model to integrate histology with spatial molecular programs (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.06.01.729028)]

- **[OmicsFM]** `[Foundation Model]` `[Protein]` `[Representation Learning]` OmicsFM brings proteomics into the foundation model era (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.08.25.747021)]

- **[Cross-Modal Proteomics Pretraining]** `[Foundation Model]` `[Protein]` `[Multimodal]` `[Representation Learning]` Single-cell foundation models benefit from cross-modal training: adding proteomics data beats parameter scaling (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.08.14.744845)]

- **[BioMicroscopyProfiler]** `[Morphology]` `[Multimodal]` `[Representation Learning]` `[Perturbation]` Intervention-Aware Multiscale Representation Learning from Imaging Phenomics and Perturbation Transcriptomics (**CVPR 2026**) [[paper](https://openaccess.thecvf.com/content/CVPR2026/html/Chen_Intervention-Aware_Multiscale_Representation_Learning_from_Imaging_Phenomics_and_Perturbation_Transcriptomics_CVPR_2026_paper.html)] [[preprint](https://arxiv.org/abs/2604.22832)] [[code (project)](https://github.com/The-Real-JerryChen/BioMicroscopyProfiler)] ![GitHub stars](https://img.shields.io/github/stars/The-Real-JerryChen/BioMicroscopyProfiler.svg?logo=github&label=Stars)

- **[TxFM]** `[Foundation Model]` `[Representation Learning]` `[Evaluation & Measurement]` Effective Biological Representation Learning by Masking Gene Expression (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=N5JfcgHkY9)] [[preprint](https://arxiv.org/abs/2605.31562)] [[code](https://github.com/recursionpharma/opentxfm)] ![GitHub stars](https://img.shields.io/github/stars/recursionpharma/opentxfm.svg?logo=github&label=Stars)

- **[AssayBench]** `[Agent]` `[Benchmark]` `[Virtual Cell]` `[Evaluation & Measurement]` AssayBench: An Assay-Level Virtual Cell Benchmark for LLMs and Agents (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=L6NiXA9cBN)] [[preprint](https://arxiv.org/abs/2605.10876)] [[code](https://github.com/Genentech/AssayBench)] ![GitHub stars](https://img.shields.io/github/stars/Genentech/AssayBench.svg?logo=github&label=Stars) [[dataset](https://huggingface.co/datasets/Genentech/assaybench)]

- **[iPSC CRISPRi Atlas]** `[Dataset]` `[Perturbation]` `[Gene Regulation]` A genome-scale CRISPRi perturbation atlas of human induced pluripotent stem cells (**Nature Biotechnology 2026**) [[paper](https://www.nature.com/articles/s41587-026-03199-w)] [[preprint](https://doi.org/10.1101/2024.11.03.621734)] [[code](https://github.com/y-doctor/KOLF2.1J_Perturbation_Cell_Atlas)] ![GitHub stars](https://img.shields.io/github/stars/y-doctor/KOLF2.1J_Perturbation_Cell_Atlas.svg?logo=github&label=Stars) [[dataset](https://doi.org/10.25452/figshare.plus.27261219)]

- **[In Vivo Brain Perturb-seq]** `[Dataset]` `[Perturbation]` Genome-scale functional mapping of the mammalian whole brain with in vivo Perturb-seq (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.03.16.711480)]

- **[SPAC-seq]** `[Dataset]` `[Spatial]` `[Perturbation]` Uncovering spatially resolved functional genomics with CRISPR screen sequencing (**Cell 2026**) [[paper](https://doi.org/10.1016/j.cell.2026.04.049)]

- **[4D Minimal Cell]** `[Virtual Cell]` `[Dynamics]` Bringing the genetically minimal cell to life on a computer in 4D (**Cell 2026**) [[paper](https://doi.org/10.1016/j.cell.2026.02.009)]

- **[CellAgent]** `[Agent]` `[Tool]` CellAgent: LLM-Driven Multi-Agent Framework for Natural Language-Based Single-Cell Analysis (**ICLR 2026**) [[paper](https://openreview.net/forum?id=BsA2GNkJhz)] [[preprint](https://doi.org/10.1101/2024.05.13.593861)]

- **[LabCompass]** `[Intervention Design]` `[Perturbation]` `[Tool]` Generative inverse design steers human hematopoietic cell fate in vitro (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.10.07.756550)] [[code](https://github.com/theislab/LabCompass)] ![GitHub stars](https://img.shields.io/github/stars/theislab/LabCompass.svg?logo=github&label=Stars) [[reproducibility](https://github.com/theislab/LabCompass-reproducibility)] [[data & checkpoints](https://huggingface.co/datasets/theislab/LabCompass)]

- **[PIE]** `[Perturbation]` `[Multimodal]` PIE: Generalizing perturbation effects across unseen perturbations, contexts and datasets (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.10.02.756297)] [[code](https://github.com/ArcInstitute/pie)] ![GitHub stars](https://img.shields.io/github/stars/ArcInstitute/pie.svg?logo=github&label=Stars) [[data & knowledge sources](https://huggingface.co/collections/arcinstitute/pie)]

- **[Recoverable Resolution]** `[Evaluation & Measurement]` `[Benchmark]` `[Perturbation]` `[Virtual Cell]` The recoverable resolution of cellular perturbation-response prediction (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.09.30.755756)] [[code](https://github.com/yongqih/cgc-counterfactual-resolution)] ![GitHub stars](https://img.shields.io/github/stars/yongqih/cgc-counterfactual-resolution.svg?logo=github&label=Stars) [[source data](https://doi.org/10.5281/zenodo.22664304)]

- **[Pop-Corn]** `[Perturbation]` `[Spatial]` `[Intervention Design]` Pop-Corn: Predicting Perturbation Phenotype Effects Across Single-Cell and Spatial Contexts (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.09.25.754560)]

- **[NexuST]** `[Foundation Model]` `[Spatial]` `[Representation Learning]` NexuST: A Hierarchical Foundation Model for Spatial Transcriptomics (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.09.22.753590)]

- **[EpiZoo]** `[Foundation Model]` `[Gene Regulation]` `[Multimodal]` `[Representation Learning]` EpiZoo: a DNA sequence-aware foundation model for cross-species single-cell epigenomics (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.09.24.754017)]

- **[PerturbBridge]** `[Perturbation]` `[Dynamics]` `[Representation Learning]` PerturbBridge: Conditional Latent Schrödinger Bridge for Single-Cell Perturbation Response Prediction (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.09.24.754259)]

- **[BioPert]** `[Perturbation]` `[Representation Learning]` A biological-response compound representation allows chemical perturbation prediction across cell lines (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.09.28.755146)]

- **[SPECTRA]** `[Perturbation]` `[Gene Regulation]` SPECTRA: predicting cellular perturbation responses with Graph Learning over Gene Regulatory Networks (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.09.21.752624)]

- **[ISP³ Platform]** `[Tool]` `[Foundation Model]` `[Perturbation]` `[Intervention Design]` `[Dynamics]` ISP³ Platform powered by Geneformer: Framework for Cross-Species, Sequential, and Multi-Gene In Silico Perturbation Screens with Application to iPS Cell State Transitions (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.09.17.752497)]

- **[Aging scFM Benchmark]** `[Benchmark]` `[Foundation Model]` `[Evaluation & Measurement]` `[Related]` Benchmarking single-cell foundation models for aging biology (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.09.21.753191)]

- **[CellRFT]** `[Perturbation]` `[Evaluation & Measurement]` CellRFT: Reinforcement Fine-Tuning for Single-Cell Perturbation Modeling (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2609.19970)]

- **[PopPert]** `[Perturbation]` PopPert: Population-level Joint-Distribution Modeling for Single-Cell Perturbation Prediction (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2609.01357)] [[code](https://github.com/whd1125/PopPert)] ![GitHub stars](https://img.shields.io/github/stars/whd1125/PopPert.svg?logo=github&label=Stars)

- **[STP-BENCH]** `[Benchmark]` `[Spatial]` `[Morphology]` `[Evaluation & Measurement]` STP-BENCH: A Unified Systematic Benchmark for Virtual Spatial Transcriptomics from Histopathology Images (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2609.05956)] [[code](https://github.com/NEXGEM/STP-Bench)] ![GitHub stars](https://img.shields.io/github/stars/NEXGEM/STP-Bench.svg?logo=github&label=Stars)

- **[RAGCell]** `[Foundation Model]` `[Multimodal]` `[Representation Learning]` RAGCell: Retrieval-Augmented Generation as Supervision for Versatile Single-cell Analysis (**Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bioinformatics/btag732)] [[preprint](https://arxiv.org/abs/2609.14147)]

- **[stFormer]** `[Foundation Model]` `[Spatial]` `[Gene Regulation]` `[Representation Learning]` stFormer integrates spatial ligand signaling into a foundation model for spatial transcriptomics (**Cell Reports Methods 2026**) [[paper](https://doi.org/10.1016/j.crmeth.2026.101612)]

- **[scLDM]** `[Perturbation]` `[Dynamics]` scLDM: a conditional diffusion framework for single-cell perturbation prediction (**Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bioinformatics/btag727)] [[code](https://github.com/samrogers1233/scLDM)] ![GitHub stars](https://img.shields.io/github/stars/samrogers1233/scLDM.svg?logo=github&label=Stars)

- **[CSGDA]** `[Perturbation]` `[Representation Learning]` CSGDA: A Cell State-Guided Graph Domain Adaptation Network for Single-Cell Drug Response Prediction (**Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bioinformatics/btag726)] [[preprint](https://doi.org/10.64898/2026.07.02.735966)]

- **[DePass]** `[Tool]` `[Spatial]` `[Multimodal]` `[Representation Learning]` The dual-enhanced graph learning framework DePass allows paired data integration in single-cell and spatial multiomics (**Nature Cell Biology 2026**) [[paper](https://doi.org/10.1038/s41556-026-02067-8)] [[code](https://github.com/zhanglabNKU/DePass)] ![GitHub stars](https://img.shields.io/github/stars/zhanglabNKU/DePass.svg?logo=github&label=Stars) [[documentation](https://depass.readthedocs.io/en/latest/)]

- **[IRIS]** `[Perturbation]` `[Dynamics]` `[Intervention Design]` `[Dataset]` Reconstructing signaling histories of single cells via perturbation screens and transfer learning (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03213-8)] [[dataset](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE289836)]

- **[MAP]** `[Perturbation]` `[Foundation Model]` `[Multimodal]` `[Representation Learning]` A knowledge-driven framework for predicting single-cell responses for unprofiled drugs (**Nature Machine Intelligence 2026**) [[paper](https://doi.org/10.1038/s42256-026-01286-w)] [[preprint](https://doi.org/10.64898/2026.02.25.708091)] [[code](https://github.com/MAGIC-AI4Med/MAP)] ![GitHub stars](https://img.shields.io/github/stars/MAGIC-AI4Med/MAP.svg?logo=github&label=Stars) [[dataset](https://huggingface.co/datasets/RainGate/MAP-KG)]

- **[SCMBench]** `[Benchmark]` `[Foundation Model]` `[Multimodal]` `[Evaluation & Measurement]` SCMBench: benchmarking domain-specific and foundation models for single-cell multi-omics data integration (**Nature Communications 2026**) [[paper](https://doi.org/10.1038/s41467-026-72570-x)] [[code](https://github.com/ml4bio/SCMBench)] ![GitHub stars](https://img.shields.io/github/stars/ml4bio/SCMBench.svg?logo=github&label=Stars)

- **[GeneformerV2]** `[Foundation Model]` `[Representation Learning]` `[Gene Regulation]` `[Perturbation]` `[Tool]` Scaling and quantization of large-scale foundation model enables resource-efficient predictions in network biology (**Nature Computational Science 2026**) [[paper](https://doi.org/10.1038/s43588-026-00972-4)] [[code](https://huggingface.co/ctheodoris/Geneformer)] [[dataset](https://huggingface.co/datasets/theodoris-lab/Genecorpus-104M)] [[documentation](https://geneformer.readthedocs.io/)]

- **[XPert]** `[Perturbation]` `[Dynamics]` `[Gene Regulation]` Modelling drug-induced cellular perturbation responses with a biologically informed dual-branch transformer (**Nature Machine Intelligence 2026**) [[paper](https://doi.org/10.1038/s42256-025-01165-w)] [[code](https://github.com/GSanShui/XPert)] ![GitHub stars](https://img.shields.io/github/stars/GSanShui/XPert.svg?logo=github&label=Stars) [[dataset](https://doi.org/10.6084/m9.figshare.28955141)]

- **[scDMC]** `[Foundation Model]` `[Representation Learning]` `[Gene Regulation]` scDMC: Unlocking biological insight from single-cell data with an interpretable dual-stream foundation model (**Genome Biology 2026**) [[paper](https://doi.org/10.1186/s13059-026-04193-w)]

- **[CellVQ]** `[Foundation Model]` `[Representation Learning]` CellVQ: Illuminating cell states by a comprehensive and interpretable single cell foundation model (**Nature Communications 2026**) [[paper](https://doi.org/10.1038/s41467-026-70071-5)]

- **[SpatialFormer]** `[Foundation Model]` `[Spatial]` `[Multimodal]` `[Representation Learning]` SpatialFormer: universal spatial representation learning from subcellular molecular to multicellular landscapes (**Nature Computational Science 2026**) [[paper](https://doi.org/10.1038/s43588-026-01016-7)]

- **[VirTues]** `[Virtual Cell]` `[Foundation Model]` `[Spatial]` `[Protein]` `[Representation Learning]` The Virtual Tissues foundation model resolves spatial proteomics across scales (**Nature 2026**) [[paper](https://doi.org/10.1038/s41586-026-10884-y)]

- **[HEX]** `[Spatial]` `[Morphology]` `[Protein]` `[Multimodal]` AI-enabled virtual spatial proteomics from histopathology for interpretable biomarker discovery in lung cancer (**Nature Medicine 2026**) [[paper](https://doi.org/10.1038/s41591-025-04060-4)]

- **[spEMO]** `[Foundation Model]` `[Spatial]` `[Morphology]` `[Multimodal]` `[Representation Learning]` Leveraging Multi-Modal Foundation Models for Analyzing Spatial Multi-Omic and Histopathology Data (**Nature Biomedical Engineering 2026**) [[paper](https://doi.org/10.1038/s41551-025-01602-6)]

- **[Scaling Is Much Pain]** `[Foundation Model]` `[Benchmark]` `[Evaluation & Measurement]` Scaling up training dataset size for transcriptomic AI models is much pain with little gain (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03119-5)]

- **[Biomedical FM Benchmark]** `[Foundation Model]` `[Benchmark]` `[Evaluation & Measurement]` `[Related]` Benchmarking biomedical foundation models (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03182-y)]

- **[scTranslation]** `[Benchmark]` `[Multimodal]` `[Evaluation & Measurement]` scTranslation: A Comprehensive Benchmark for Single-Cell Multi-Omics Modality Translation (**KDD 2026**) [[paper](https://doi.org/10.1145/3770855.3817464)]

- **[Interpretation, Extrapolation & Perturbation]** `[Review]` `[Foundation Model]` `[Perturbation]` `[Gene Regulation]` Interpretation, extrapolation and perturbation of single cells (**Nature Reviews Genetics 2026**) [[paper](https://doi.org/10.1038/s41576-025-00920-4)]

- **[AI Digital Organism]** `[Review]` `[Virtual Cell]` `[World Model]` `[Related]` How to build an AI-driven digital organism (**Nature Medicine 2026**) [[paper](https://doi.org/10.1038/s41591-026-04595-0)]

- **[World Models for Biomedicine]** `[World Model]` `[Review]` `[Related]` World models for biomedicine (**Cell 2026**) [[paper](https://www.cell.com/cell/fulltext/S0092-8674(26)01005-6)]

- **[Fifteen Challenges]** `[Review]` `[Virtual Cell]` `[Related]` Fifteen challenges for generative AI applications to cell biology (**Cell 2026**) [[paper](https://www.cell.com/cell/fulltext/S0092-8674(26)00802-0)]

- **[Compositional Foundation Models]** `[Review]` `[Foundation Model]` `[Multimodal]` From modality-specific to compositional foundation models for cell biology (**Cell Systems 2026**) [[paper](https://www.cell.com/cell-systems/fulltext/S2405-4712(26)00016-5)]

- **[Nuisance Robustness]** `[Foundation Model]` `[Benchmark]` `[Evaluation & Measurement]` Robustness to nuisance perturbations enables unsupervised evaluation of single-cell foundation models (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.08.22.746357)]

- **[Scaling Recipes]** `[Foundation Model]` `[Benchmark]` `[Evaluation & Measurement]` Scaling recipes for single-cell RNA sequencing foundation models: when do scaling laws hold? (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.08.31.747783)]

- **[Accessible scFM Deployment]** `[Foundation Model]` `[Evaluation & Measurement]` `[Tool]` Accessible and reproducible deployment reveals the practical boundaries of single-cell foundation models (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.01.06.698060)]

- **[Parameter-Free Representations]** `[Foundation Model]` `[Benchmark]` `[Evaluation & Measurement]` `[Representation Learning]` `[Related]` Parameter-free representations outperform single-cell foundation models on downstream benchmarks (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2602.16696)]

- **[PertResolve]** `[Evaluation & Measurement]` `[Benchmark]` `[Perturbation]` `[Virtual Cell]` `[Tool]` Measurement resolution constrains fine-grained perturbation prediction (**Manuscript 2026**) [[preprint](https://github.com/Boom5426/PertResolve/blob/main/manuscript/PertResolve_manuscript.pdf)] [[code](https://github.com/Boom5426/PertResolve)] ![GitHub stars](https://img.shields.io/github/stars/Boom5426/PertResolve.svg?logo=github&label=Stars) [[project](https://boom5426.github.io/PertResolve/)] [[dataset](https://huggingface.co/datasets/Boom5426/PertResolve_Bench)]

- **[Signal, Bounds & Baselines]** `[Evaluation & Measurement]` `[Benchmark]` `[Perturbation]` `[Virtual Cell]` Signal, Bounds, and Baselines: Principles for Evaluating Virtual Cell Perturbation Models (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.04.20.719650)] [[code](https://github.com/michavol/sbb-perturbation-benchmark)] ![GitHub stars](https://img.shields.io/github/stars/michavol/sbb-perturbation-benchmark.svg?logo=github&label=Stars)

- **[Metric Failure Modes]** `[Evaluation & Measurement]` `[Benchmark]` `[Perturbation]` `[Virtual Cell]` Evaluating Single-Cell Perturbation Response Models Is Far from Straightforward (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.02.14.705879)]

- **[VCBench (In-the-Wild)]** `[Benchmark]` `[Evaluation & Measurement]` `[Perturbation]` `[Virtual Cell]` Benchmarking virtual cell models for in-the-wild perturbation response (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2604.27646)] [[code](https://github.com/maoxinjie/VCBench)] ![GitHub stars](https://img.shields.io/github/stars/maoxinjie/VCBench.svg?logo=github&label=Stars) [[project](https://maoxinjie.github.io/VCBench-demo/)]

- **[VCDesign]** `[Intervention Design]` `[Perturbation]` `[Virtual Cell]` VCDesign: Finite-Budget Intervention Design for Virtual Cells (**Manuscript 2026**) [[preprint](https://github.com/Boom5426/VCDesign-CED/blob/main/paper/VCDesign.pdf)] [[code](https://github.com/Boom5426/VCDesign-CED)] ![GitHub stars](https://img.shields.io/github/stars/Boom5426/VCDesign-CED.svg?logo=github&label=Stars) [[project](https://boom5426.github.io/VCDesign-CED/)] [[dataset](https://huggingface.co/datasets/Boom5426/VCDesign)]

- **[NUDGE]** `[Intervention Design]` `[Gene Regulation]` `[Dynamics]` `[Related]` Uncovering minimal control of cell fate by natural dynamics (**PNAS 2026**) [[paper](https://doi.org/10.1073/pnas.2604777123)] [[code](https://github.com/chopper6/NUDGE)] ![GitHub stars](https://img.shields.io/github/stars/chopper6/NUDGE.svg?logo=github&label=Stars)

- **[Speciesformer]** `[Virtual Cell]` `[Foundation Model]` `[Multimodal]` `[Perturbation]` `[Representation Learning]` Speciesformer learns conserved cellular states for cross-species generative virtual cell modeling (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.09.22.752128)]

- **[DeepSCENIC]** `[Gene Regulation]` `[Multimodal]` `[Perturbation]` DeepSCENIC: transfer learning from sequence-to-function models enables causal gene regulatory network inference (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.09.18.752607)] [[code](https://github.com/aertslab/deepSCENIC)] ![GitHub stars](https://img.shields.io/github/stars/aertslab/deepSCENIC.svg?logo=github&label=Stars)

- **[scKITE]** `[Foundation Model]` `[Representation Learning]` Towards a knowledge-enhanced single-cell foundation model (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2609.14970)] [[code](https://github.com/BaoJiee/scKITE)] ![GitHub stars](https://img.shields.io/github/stars/BaoJiee/scKITE.svg?logo=github&label=Stars)

- **[PHAROS]** `[Perturbation]` `[Intervention Design]` `[Virtual Cell]` PHAROS: turning single-cell perturbation models into target-directed drug-combination screens (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.09.08.749477)] [[code](https://github.com/jbezney61/PHAROS)] ![GitHub stars](https://img.shields.io/github/stars/jbezney61/PHAROS.svg?logo=github&label=Stars) [[reproduce](https://github.com/jbezney61/PHAROS_reproduce)]

- **[ProteinTalks]** `[Virtual Cell]` `[Foundation Model]` `[Perturbation]` `[Protein]` `[Dynamics]` `[Intervention Design]` An operational perturbation proteomics-based virtual cell model (**Nature 2026**) [[paper](https://doi.org/10.1038/s41586-026-11001-9)] [[preprint](https://doi.org/10.1101/2025.02.07.637070)] [[code](https://github.com/guomics-lab/PTV-1/tree/main/ProteinTalks)] ![GitHub stars](https://img.shields.io/github/stars/guomics-lab/PTV-1.svg?logo=github&label=Stars) [[中文解读](https://mp.weixin.qq.com/s/iAmR6EhV7KYfneRktRaEfw)] [[ask deepwiki](https://deepwiki.com/guomics-lab/PTV-1)]

- **[Virtual Cell Challenge 2026]** `[Benchmark]` `[Perturbation]` Virtual Cell Challenge 2026: Benchmarking zero-shot generalization across cellular contexts (**Cell 2026**) [[paper](https://doi.org/10.1016/j.cell.2026.08.004)] [[challenge](https://virtualcellchallenge.org/)] [[results](https://arcinstitute.org/news/virtual-cell-challenge-2026-wrap-up)] [[evaluation code (cell-eval2)](https://github.com/ArcInstitute/cell-eval2)]

- **[LucaCell]** `[Foundation Model]` `[Representation Learning]` `[Multimodal]` LucaCell: a sequence-centric foundation model for cross-species single-cell analysis (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.09.08.750024)] [[code](https://github.com/LucaOne/LucaCell)] ![GitHub stars](https://img.shields.io/github/stars/LucaOne/LucaCell.svg?logo=github&label=Stars)

- **[AnnFlux]** `[Perturbation]` `[Dynamics]` AnnFlux: object-conditioned neural stochastic differential equations for single-cell perturbation dynamics (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.09.01.748703)]

- **[scRep]** `[Foundation Model]` `[Representation Learning]` scRep: A Latent-Space Self-Distilled Foundation Model for Single-Cell Representation Learning (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.08.31.747784)]

- **[Cell-o1]** `[Agent]` `[Benchmark]` Cell-o1: Training LLMs to Solve Single-Cell Reasoning Puzzles with Reinforcement Learning (**Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bioinformatics/btag208)] [[preprint](https://arxiv.org/abs/2506.02911)] [[code](https://github.com/ncbi-nlp/cell-o1)] ![GitHub stars](https://img.shields.io/github/stars/ncbi-nlp/cell-o1.svg?logo=github&label=Stars) [[hugging face](https://huggingface.co/ncbi/Cell-o1/)] [[ask deepwiki](https://deepwiki.com/ncbi-nlp/cell-o1)]

- **[RegVelo]** `[Dynamics]` `[Gene Regulation]` `[Perturbation]` `[Multimodal]` RegVelo: Gene-Regulatory-Informed Dynamics of Single Cells (**Cell 2026**) [[paper](https://doi.org/10.1016/j.cell.2026.04.022)] [[preprint](https://doi.org/10.1101/2024.12.11.627935)] [[code](https://github.com/theislab/regvelo)] ![GitHub stars](https://img.shields.io/github/stars/theislab/regvelo.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/theislab/regvelo)]

- **[TranscriptFormer]** `[Foundation Model]` `[Representation Learning]` TranscriptFormer: A Generative Cell Atlas across 1.5 Billion Years of Evolution (**Science 2026**) [[paper](https://doi.org/10.1126/science.aec8514)] [[preprint](https://doi.org/10.1101/2025.04.25.650731)] [[code](https://github.com/czi-ai/transcriptformer)] ![GitHub stars](https://img.shields.io/github/stars/czi-ai/transcriptformer.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/czi-ai/transcriptformer)]

- **[CellAtria]** `[Agent]` `[Tool]` An Agentic AI Framework for Ingestion and Standardization of Single-Cell RNA-Seq Data Analysis (**npj Artificial Intelligence 2026**) [[paper](https://doi.org/10.1038/s44387-025-00064-0)] [[preprint](https://doi.org/10.1101/2025.07.31.667880)] [[code](https://github.com/AstraZeneca/cellatria)] ![GitHub stars](https://img.shields.io/github/stars/AstraZeneca/cellatria.svg?logo=github&label=Stars) [[中文解读](https://mp.weixin.qq.com/s/F7SeT3NJEbjpbRBOIZihKw)] [[ask deepwiki](https://deepwiki.com/AstraZeneca/cellatria)]

- **[CellVoyager]** `[Agent]` `[Benchmark]` CellVoyager: AI CompBio Agent Generates New Insights by Autonomously Analyzing Biological Data (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03029-6)] [[preprint](https://doi.org/10.1101/2025.06.03.657517)] [[code](https://github.com/zou-group/CellVoyager)] ![GitHub stars](https://img.shields.io/github/stars/zou-group/CellVoyager.svg?logo=github&label=Stars) [[中文解读](https://mp.weixin.qq.com/s/BSWKav3U6MBxdf3ePAxzOg)] [[ask deepwiki](https://deepwiki.com/zou-group/CellVoyager)]

- **[Biomni]** `[Agent]` `[Related]` Autonomous Biomedical Research with an Artificial Intelligence Agent (**Science 2026**) [[paper](https://doi.org/10.1126/science.adz4351)] [[preprint](https://doi.org/10.1101/2025.05.30.656746)] [[code](https://github.com/snap-stanford/biomni)] ![GitHub stars](https://img.shields.io/github/stars/snap-stanford/biomni.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/snap-stanford/Biomni)]

- **[STATE]** `[Perturbation]` `[Foundation Model]` `[Benchmark]` Predicting cellular responses to perturbation across diverse contexts with State (**Cell 2026**) [[paper](https://doi.org/10.1016/j.cell.2026.07.052)] [[preprint](https://www.biorxiv.org/content/10.1101/2025.06.26.661135v2)] [[code](https://github.com/ArcInstitute/state)] ![GitHub stars](https://img.shields.io/github/stars/ArcInstitute/state.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/ArcInstitute/state)]

- **[UniPert-G2CP]** `[Perturbation]` `[Multimodal]` UniPert-G2CP Bridges Genetic and Chemical Screens from Molecular Representation to Phenotype Modeling (**Cell 2026**) [[paper](https://doi.org/10.1016/j.cell.2026.06.005)] [[preprint](https://doi.org/10.1101/2025.02.02.635055)] [[code](https://github.com/TencentAILabHealthcare/UniPert)] ![GitHub stars](https://img.shields.io/github/stars/TencentAILabHealthcare/UniPert.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/TencentAILabHealthcare/UniPert)]

- **[Cell Shapes]** `[Morphology]` `[Protein]` `[Perturbation]` Cell shapes decode molecular phenotypes in image-based spatial proteomics (**Cell Systems 2026**) [[paper](https://doi.org/10.1016/j.cels.2026.101589)] [[preprint](https://doi.org/10.1101/2025.05.13.653868)] [[code](https://github.com/CellProfiling/2D_shapespace)] ![GitHub stars](https://img.shields.io/github/stars/CellProfiling/2D_shapespace.svg?logo=github&label=Stars)

- **[scLong]** `[Foundation Model]` `[Representation Learning]` `[Perturbation]` `[Gene Regulation]` scLong: A Billion-Parameter Foundation Model for Capturing Long-Range Gene Context in Single-Cell Transcriptomics (**Nature Communications 2026**) [[paper](https://doi.org/10.1038/s41467-026-69102-y)] [[preprint](https://doi.org/10.1101/2024.11.09.622759)] [[code](https://github.com/BaiDing1234/scLong)] ![GitHub stars](https://img.shields.io/github/stars/BaiDing1234/scLong.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/BaiDing1234/scLong)]

- **[UCE]** `[Foundation Model]` `[Representation Learning]` Universal Cell Embedding Provides a Foundation Model for Cell Biology (**Nature 2026**) [[paper](https://doi.org/10.1038/s41586-026-10689-z)] [[preprint](https://www.biorxiv.org/content/10.1101/2023.11.28.568918v2)] [[code](https://github.com/snap-stanford/UCE)] ![GitHub stars](https://img.shields.io/github/stars/snap-stanford/UCE.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/snap-stanford/UCE)]

- **[CellOS]** `[Virtual Cell]` `[World Model]` `[JEPA]` `[Foundation Model]` `[Representation Learning]` `[Multimodal]` `[Perturbation]` CellOS: Learning a World Model of Cellular State through Joint Embedding Prediction (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.06.18.733163)]

- **[Chreode]** `[World Model]` `[Foundation Model]` `[Dynamics]` `[Perturbation]` Chreode: A Cell World Model for One-Step Temporal Dynamics and Perturbation Prediction (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2605.28111)] [[code](https://github.com/MufanQiu/Chreode)] ![GitHub stars](https://img.shields.io/github/stars/MufanQiu/Chreode.svg?logo=github&label=Stars)

- **[VCWM]** `[Virtual Cell]` `[World Model]` `[Review]` A world model of the virtual cell (**Cell 2026**) [[paper](https://doi.org/10.1016/j.cell.2026.08.042)] [[technical report](https://genbio.ai/research/virtual-cell-may-3.pdf)]

- **[World Model Gaps]** `[World Model]` `[Virtual Cell]` `[Benchmark]` `[Evaluation & Measurement]` What Makes a Virtual Cell a World Model? Three Gaps, Three Experiments, and a Roadmap (**Research Square 2026**) [[preprint](https://doi.org/10.21203/rs.3.rs-10404367/v1)]

- **[Biomedical World Models]** `[World Model]` `[Review]` `[Related]` Towards World Models in Biomedical Research (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2606.05925)]

- **[CENO]** `[World Model]` `[Foundation Model]` `[Gene Regulation]` `[Intervention Design]` `[Related]` CENO: A Genome-Scale World Model for Evolutionary Sequence Interpretation and Programmable Regulatory Design (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.07.28.741284)] [[code](https://github.com/CladeTeam/CENO)] ![GitHub stars](https://img.shields.io/github/stars/CladeTeam/CENO.svg?logo=github&label=Stars)

- **[Cell-JEPA]** `[JEPA]` `[Foundation Model]` `[Representation Learning]` `[Perturbation]` Cell-JEPA: Latent Representation Learning for Single-Cell Transcriptomics (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2602.02093)]

- **[SpatialJEPA]** `[JEPA]` `[Spatial]` `[Multimodal]` `[Representation Learning]` SpatialJEPA: JEPA-Inspired Graph-Context Distillation for Spatially Aware Multiomics Integration (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.07.21.739810)] [[code](https://github.com/li-lab-mcgill/SpatialJEPA)] ![GitHub stars](https://img.shields.io/github/stars/li-lab-mcgill/SpatialJEPA.svg?logo=github&label=Stars)

- **[BioM-JEPA]** `[JEPA]` `[Foundation Model]` `[Representation Learning]` `[Perturbation]` BioM-JEPA: Joint-Embedding Prediction of Graph-Connected Gene Blocks in Single Cells (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2608.05928)]

- **[CellWorld]** `[JEPA]` `[Foundation Model]` `[Spatial]` `[Representation Learning]` CellWorld: From Gene-Level Reconstruction to Latent Cell Prediction in Spatial Transcriptomics Foundation Models (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2608.06659)] [[code](https://github.com/UoM-HealthAI/CellWorld)] ![GitHub stars](https://img.shields.io/github/stars/UoM-HealthAI/CellWorld.svg?logo=github&label=Stars)

- **[TERRA]** `[JEPA]` `[Foundation Model]` `[Spatial]` `[Perturbation]` `[Representation Learning]` Multi-Scale Modeling of Human Tissues from Spatial Transcriptomics with TERRA (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.07.29.741565)] [[code](https://github.com/Lotfollahi-lab/terra)] ![GitHub stars](https://img.shields.io/github/stars/Lotfollahi-lab/terra.svg?logo=github&label=Stars)

- **[Context Not Scale]** `[Virtual Cell]` `[Review]` `[Perturbation]` Position: Virtual Cells Need Context, Not Just Scale (**ICML 2026**) [[paper](https://openreview.net/forum?id=OI0AaBpeDK)] [[related implementation](https://github.com/Biohub/scldm_cd4)]

- **[scDifformer]** `[Virtual Cell]` `[Foundation Model]` `[Representation Learning]` `[Perturbation]` scDifformer: diffusion-based post-training for virtual cell modeling across large-scale single-cell data (**Nucleic Acids Research 2026**) [[paper](https://doi.org/10.1093/nar/gkag706)] [[code](https://huggingface.co/allenxiao/scDIFFormer)] [[project](https://github.com/yaoqiqi17732/scDifformer)]

- **[OCellus]** `[Virtual Cell]` `[Foundation Model]` `[Multimodal]` `[Spatial]` `[Perturbation]` OCellus: A Language-Model Framework for Single-Cell, Spatial, and Perturbation Biology with Natural-Language Reasoning (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.07.08.737248)]

- **[CellQ / PACE]** `[Virtual Cell]` `[Agent]` `[Intervention Design]` `[Perturbation]` Virtual-cell verification enables self-auditing AI discovery for immune rejuvenation (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.08.04.742916)]

- **[VCHarness]** `[Agent]` `[Virtual Cell]` Harnessing AI to Build Virtual Cells (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.04.11.717183)] [[code](https://github.com/genbio-ai/VCHarness)] ![GitHub stars](https://img.shields.io/github/stars/genbio-ai/VCHarness.svg?logo=github&label=Stars)

- **[VCR-Agent]** `[Agent]` `[Virtual Cell]` `[Perturbation]` `[Gene Regulation]` Towards Autonomous Mechanistic Reasoning in Virtual Cells (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2604.11661)] [[code](https://github.com/valence-labs/VCR-Agent)] ![GitHub stars](https://img.shields.io/github/stars/valence-labs/VCR-Agent.svg?logo=github&label=Stars)

- **[SpaCellAgent]** `[Agent]` `[Dynamics]` `[Spatial]` `[Tool]` SpaCellAgent: A Self-Evolving LLM-Based Multi-Agent Framework for Trajectory Analysis (**KDD 2026**) [[paper](https://doi.org/10.1145/3770855.3818914)] [[preprint](https://arxiv.org/abs/2607.07467)] [[code](https://github.com/LittleXH-shw/SpaCellAgent)] ![GitHub stars](https://img.shields.io/github/stars/LittleXH-shw/SpaCellAgent.svg?logo=github&label=Stars)

- **[CellConsensus]** `[Agent]` `[Tool]` `[Dataset]` CellConsensus: An agent-curated atlas for automatic cell typing (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.08.07.743503)] [[code](https://github.com/tansey-lab/cellconsensus)] ![GitHub stars](https://img.shields.io/github/stars/tansey-lab/cellconsensus.svg?logo=github&label=Stars)

- **[Literature-Authored Embeddings]** `[Agent]` `[Representation Learning]` Coding agents author interpretable single-cell embedding models from the literature (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.07.07.737048)] [[code](https://github.com/NiklasBrunn/blueprint-embedding)] ![GitHub stars](https://img.shields.io/github/stars/NiklasBrunn/blueprint-embedding.svg?logo=github&label=Stars)

- **[LLM4Cell]** `[Benchmark]` `[Agent]` `[Review]` LLM4Cell: Taxonomy and Evaluation of LLM and Agentic Models for Single-Cell Biology (**ACL 2026**) [[paper](https://aclanthology.org/2026.acl-long.1942/)]

- **[scBench-Long]** `[Benchmark]` `[Agent]` `[Multimodal]` scBench-Long: Verifiable Benchmarking of Long-Horizon Single-Cell Biology (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2606.26563)] [[code](https://github.com/latchbio/scbench-long)] ![GitHub stars](https://img.shields.io/github/stars/latchbio/scbench-long.svg?logo=github&label=Stars)

- **[Score Distributions]** `[Benchmark]` `[Perturbation]` `[Evaluation & Measurement]` Score Distributions, Not Cells: Evaluating Single-Cell Perturbations Under Class Overlap (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2607.04595)]

- **[Projection Basis]** `[Benchmark]` `[Perturbation]` `[Representation Learning]` `[Evaluation & Measurement]` The projection basis determines the information ceiling for perturbation prediction (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.07.07.737004)]

- **[Harmonised FM Benchmark]** `[Benchmark]` `[Foundation Model]` `[Spatial]` `[Perturbation]` Harmonised benchmarking of foundation models for single-cell and spatial transcriptomics reveals context-dependent generalisation (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2607.17227)] [[code](https://github.com/iced-soda/FM-benchmark)] ![GitHub stars](https://img.shields.io/github/stars/iced-soda/FM-benchmark.svg?logo=github&label=Stars)

- **[scContam]** `[Benchmark]` `[Foundation Model]` `[Evaluation & Measurement]` Auditing pretraining contamination in single-cell foundation model benchmarks (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2607.20572)] [[code](https://github.com/sarwanpasha/scContam)] ![GitHub stars](https://img.shields.io/github/stars/sarwanpasha/scContam.svg?logo=github&label=Stars)

- **[PertReason]** `[Benchmark]` `[Perturbation]` `[Agent]` `[Gene Regulation]` PertReason: A Knowledge-Grounded Benchmark and Framework for Cell-State–Conditioned Mechanistic Reasoning of Perturbation Effects (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=nDBq0FPB7Y)] [[preprint](https://arxiv.org/abs/2607.18777)] [[dataset](https://github.com/dongkwan-kim/PertReasonQA)]

- **[DE Classification]** `[Benchmark]` `[Perturbation]` `[Evaluation & Measurement]` Beyond Expression Prediction: Benchmarking Differential Expression Classification in Single-Cell Perturbation Models (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.07.20.739620)]

- **[Principled Evaluation]** `[Benchmark]` `[Perturbation]` `[Evaluation & Measurement]` Towards Principled Evaluation of Single-Cell Perturbation Prediction Models (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.07.23.740433)] [[code](https://github.com/Virtual-Cell-Research-Community/scPertEval)] ![GitHub stars](https://img.shields.io/github/stars/Virtual-Cell-Research-Community/scPertEval.svg?logo=github&label=Stars)

- **[Response Magnitude]** `[Benchmark]` `[Perturbation]` `[Foundation Model]` `[Evaluation & Measurement]` Response Magnitude as a Dominant Signal for Held-Out CRISPRi Perturbation Effect Prediction (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2608.00152)]

- **[SAFFRON]** `[Benchmark]` `[Foundation Model]` `[Spatial]` Evaluating the ability of spatial transcriptomics foundation models to learn multi-scale spatial variation (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.08.01.742217)] [[code](https://github.com/chitra-lab/SAFFRON)] ![GitHub stars](https://img.shields.io/github/stars/chitra-lab/SAFFRON.svg?logo=github&label=Stars)

- **[Confound Diagnostics]** `[Benchmark]` `[Foundation Model]` `[Perturbation]` `[Tool]` `[Evaluation & Measurement]` A confound-diagnostic toolkit for in silico perturbation with single-cell foundation models (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.08.04.732812)] [[code](https://github.com/willow0077/isp-confound-toolkit)] ![GitHub stars](https://img.shields.io/github/stars/willow0077/isp-confound-toolkit.svg?logo=github&label=Stars)

- **[Reliable Perturbations]** `[Benchmark]` `[Perturbation]` `[Evaluation & Measurement]` Reliable single-cell perturbations explain and improve model performance (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.08.11.744177)]

- **[Cell Line Bottleneck]** `[Benchmark]` `[Perturbation]` `[Evaluation & Measurement]` Cancer Cell Line Heterogeneity Imposes a Primary Bottleneck for Virtual Perturbation Screening at Scale (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.08.10.743942)] [[code](https://github.com/wkr112344/VirtualCellWorkbench)] ![GitHub stars](https://img.shields.io/github/stars/wkr112344/VirtualCellWorkbench.svg?logo=github&label=Stars)

- **[ST Agent Benchmark]** `[Benchmark]` `[Agent]` `[Spatial]` Mind the alignment gap: a spatial transcriptomics benchmark for scientific coding agents (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.07.05.736638)]

- **[CRISPRko vs CRISPRi]** `[Benchmark]` `[Dataset]` `[Perturbation]` Direct comparison of CRISPR knockout and interference with Perturb-seq (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.07.04.736492)] [[code](https://github.com/ldrepano/head-to-head-CRISPRko-CRISPRi-Perturbseq)] ![GitHub stars](https://img.shields.io/github/stars/ldrepano/head-to-head-CRISPRko-CRISPRi-Perturbseq.svg?logo=github&label=Stars)

- **[JUMP-lite]** `[Benchmark]` `[Morphology]` `[Dataset]` `[Tool]` JUMP-lite: Compact, reproducible benchmarking of cell representations (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2608.07632)] [[code](https://github.com/afermg/JUMP_lite)] ![GitHub stars](https://img.shields.io/github/stars/afermg/JUMP_lite.svg?logo=github&label=Stars)

- **[scVision]** `[Foundation Model]` `[Representation Learning]` A vision foundation model for single-cell biology via spatial gene cartography (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2607.14163)] [[project](https://islamlab.org/scvision)]

- **[SATScG]** `[Foundation Model]` `[Representation Learning]` Scaling an Autoregressive Transformer for Single-Cell Generation (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2608.02961)] [[code](https://github.com/haw-ai-i/SATScG)] ![GitHub stars](https://img.shields.io/github/stars/haw-ai-i/SATScG.svg?logo=github&label=Stars)

- **[Gene Intelligence]** `[Foundation Model]` `[Representation Learning]` `[Benchmark]` Raw-count embeddings improve single-cell foundation models (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.06.29.735389)] [[code](https://github.com/beleggia-lab/geneintelligence)] ![GitHub stars](https://img.shields.io/github/stars/beleggia-lab/geneintelligence.svg?logo=github&label=Stars)

- **[Task-Adapted FM]** `[Foundation Model]` `[Perturbation]` `[Representation Learning]` Task-adapted biological foundation models uncover perturbation-centric representations (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.06.30.735584)] [[code](https://github.com/sbnb-irb/LINCS_scGPT_embeddings)] ![GitHub stars](https://img.shields.io/github/stars/sbnb-irb/LINCS_scGPT_embeddings.svg?logo=github&label=Stars)

- **[Species-Native Tokens]** `[Foundation Model]` `[Representation Learning]` Single-cell foundation modeling with species-native protein tokens links regenerative competence across frog and mouse (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.07.27.740807)] [[code](https://github.com/hucang0/uce-competence-ruler)] ![GitHub stars](https://img.shields.io/github/stars/hucang0/uce-competence-ruler.svg?logo=github&label=Stars)

- **[Complementary Views]** `[Foundation Model]` `[Representation Learning]` `[Gene Regulation]` Beyond Gene Reconstruction: Learning Cell Representations through Complementary Transcriptomic Views (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2608.00985)]

- **[Tabula]** `[Foundation Model]` `[Gene Regulation]` `[Intervention Design]` Predictive single cell foundation model for gene regulation and aging with privacy-preserving tabular learning (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2607.19400)] [[code](https://github.com/aristoteleo/tabula)] ![GitHub stars](https://img.shields.io/github/stars/aristoteleo/tabula.svg?logo=github&label=Stars)

- **[AdaGeneBudget]** `[Foundation Model]` `[Tool]` `[Representation Learning]` AdaGeneBudget: Cell-Adaptive Gene-Token Allocation for Efficient Single-Cell Foundation Models (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.08.06.743174)]

- **[CellTosg2Sequence]** `[Foundation Model]` `[Multimodal]` `[Representation Learning]` CellTosg2Sequence: A Unified Text-Omics-Signaling-Graph Large Language Model for Single-Cell Analysis (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.06.16.732397)]

- **[Stable-Shift]** `[Perturbation]` Stable-Shift: Predicting Transcriptional Responses of Unseen Gene Perturbations Using Graph Neural Networks with Biological Priors (**ACM BCB 2026**) [[paper](https://doi.org/10.1145/3807503.3820871)] [[preprint](https://arxiv.org/abs/2606.24940)] [[code](https://github.com/Sajib-006/PerturbGraph)] ![GitHub stars](https://img.shields.io/github/stars/Sajib-006/PerturbGraph.svg?logo=github&label=Stars)

- **[PertOmni]** `[Perturbation]` `[Multimodal]` `[Morphology]` `[Representation Learning]` Learning Perturbation Effects Through Contrastive Alignment of Multimodal Biological Embeddings (**Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bioinformatics/btag915)] [[preprint](https://doi.org/10.64898/2026.06.23.734145)] [[code](https://github.com/VivLon/PertOmni_codes)] ![GitHub stars](https://img.shields.io/github/stars/VivLon/PertOmni_codes.svg?logo=github&label=Stars)

- **[scCycleMol]** `[Perturbation]` Modeling Cell-Cycle-Aware Single-Cell Drug Perturbation Responses (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2606.30695)]

- **[U-Pert]** `[Perturbation]` `[Dynamics]` `[Intervention Design]` Unbalanced Perturbation Dynamics For Cell Fate Design (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.06.30.735555)] [[code](https://github.com/QiangweiPeng/UPT)] ![GitHub stars](https://img.shields.io/github/stars/QiangweiPeng/UPT.svg?logo=github&label=Stars)

- **[GeneSpeak-FP]** `[Perturbation]` `[Intervention Design]` GeneSpeak-FP: Target and Compound Retrieval from Observed Cell-Level Perturbation Signatures (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2607.17671)]

- **[PerturbPFN]** `[Perturbation]` `[Foundation Model]` `[Gene Regulation]` PerturbPFN: Probing the Limits of Synthetic Priors in Drug Perturbation Modelling (**ICML 2026**) [[paper](https://arxiv.org/abs/2607.23447)]

- **[Response Decomposition]** `[Perturbation]` `[Benchmark]` Perturbation response decomposition enables biologically aligned generalization to unseen perturbations and cellular contexts (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.07.24.740459)] [[code](https://github.com/xinyizhanglab/perturbation-decomposition)] ![GitHub stars](https://img.shields.io/github/stars/xinyizhanglab/perturbation-decomposition.svg?logo=github&label=Stars)

- **[Cytokine Atlas]** `[Perturbation]` `[Gene Regulation]` `[Dataset]` A human cytokine response atlas to reconstruct underlying gene regulatory networks (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.07.27.740961)] [[code](https://github.com/poconnel3/CytoCarto)] ![GitHub stars](https://img.shields.io/github/stars/poconnel3/CytoCarto.svg?logo=github&label=Stars) [[project](https://cytocarto.vercel.app)] [[dataset](https://zenodo.org/records/21497681)]

- **[PerturbMap]** `[Perturbation]` PerturbMap: Cross-Context Transfer of Single-Cell Perturbation Responses (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2607.28090)]

- **[LGR]** `[Perturbation]` `[Agent]` LLM-Guided Retrieval for Prediction of Molecular Perturbation Responses (**ICLR 2026**) [[paper](https://arxiv.org/abs/2608.01734)]

- **[MEGA-ODE]** `[Perturbation]` `[Dynamics]` `[Gene Regulation]` `[Intervention Design]` MEGA-ODE: Learning Biologically Structured and Navigable Continuous Perturbation Dynamics from Sparse Omics (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.08.05.742921)] [[code](https://github.com/Candlelight-XYJ/MEGA-ODE)] ![GitHub stars](https://img.shields.io/github/stars/Candlelight-XYJ/MEGA-ODE.svg?logo=github&label=Stars)

- **[TranScouter]** `[Perturbation]` `[Benchmark]` A structured study of cross-condition prediction of transcriptional responses to gene perturbations (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.07.30.741892)] [[code](https://github.com/PancakeZoy/TranScouter)] ![GitHub stars](https://img.shields.io/github/stars/PancakeZoy/TranScouter.svg?logo=github&label=Stars)

- **[COMPASS]** `[Perturbation]` COMPASS: Component-Wise Inference of Shared and Gene-Specific Perturbation Response (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.08.03.742643)] [[code](https://github.com/rohitsinghlab/compass)] ![GitHub stars](https://img.shields.io/github/stars/rohitsinghlab/compass.svg?logo=github&label=Stars)

- **[SLIM]** `[Perturbation]` SLIM: A small linear model with STRING embeddings for single-cell genetic perturbation prediction (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.08.07.743481)] [[code](https://github.com/RasmussenLab/SLIM)] ![GitHub stars](https://img.shields.io/github/stars/RasmussenLab/SLIM.svg?logo=github&label=Stars)

- **[GeneGeoFlow]** `[Perturbation]` Control-Anchored Residual Flow Matching Conditioned on Gene Geometry for Virtual Cell Perturbation Modeling (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2608.06824)]

- **[PerturbLDM]** `[Perturbation]` PerturbLDM: conditional latent diffusion for modelling single-cell perturbation responses (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.08.07.743610)] [[code](https://github.com/davidroad/PerturbLDM)] ![GitHub stars](https://img.shields.io/github/stars/davidroad/PerturbLDM.svg?logo=github&label=Stars)

- **[Coladan]** `[Spatial]` `[Morphology]` `[Multimodal]` `[Perturbation]` `[Dataset]` Trimodal, uncertainty-guided whole-slide framework for genome-scale spatial expression and image-only virtual perturbation in cancer cohorts (**Genome Medicine 2026**) [[paper](https://doi.org/10.1186/s13073-026-01713-y)] [[code](https://github.com/99wzj/Coladan)] ![GitHub stars](https://img.shields.io/github/stars/99wzj/Coladan.svg?logo=github&label=Stars)

- **[Spaceland]** `[Spatial]` `[Morphology]` `[Multimodal]` Spaceland: Histology-Guided Reconstruction of High-Resolution Whole-Organ 3D Molecular Atlases from Sparse Spatial Transcriptomics (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.07.23.739686)]

- **[TissueFormer (Pathology)]** `[Spatial]` `[Morphology]` `[Multimodal]` `[Foundation Model]` Multi-Modal Foundation Model with Whole-Slide Attention Enables Transferrable Digital Pathology at Single-Cell Resolution (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.07.31.741265)] [[code](https://github.com/uhlerlab/TissueFormer)] ![GitHub stars](https://img.shields.io/github/stars/uhlerlab/TissueFormer.svg?logo=github&label=Stars)

- **[VOICE]** `[Spatial]` `[Morphology]` `[Multimodal]` `[Foundation Model]` VOICE: A Vision-Omics Foundation Model Integrating Direct and Retrieval-Based Prediction of In-situ Single-Cell Gene Expression (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2608.08366)] [[code](https://github.com/Luosanj/VOICE_HE_ST_Pred)] ![GitHub stars](https://img.shields.io/github/stars/Luosanj/VOICE_HE_ST_Pred.svg?logo=github&label=Stars)

- **[VISTA]** `[Spatial]` `[Morphology]` `[Multimodal]` Virtual spatial transcriptomics from histopathology enables prognostic and therapeutic response prediction in cancer (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.08.04.742671)] [[code](https://github.com/23AIBox/VISTA)] ![GitHub stars](https://img.shields.io/github/stars/23AIBox/VISTA.svg?logo=github&label=Stars)

- **[SQUINT]** `[Spatial]` `[Representation Learning]` Learning Discrete Cell and Niche Codes from Spatial Transcriptomics Using Dual Residual Vector Quantization (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.08.07.743490)] [[code (project)](https://github.com/Lotfollahi-lab/squint)] ![GitHub stars](https://img.shields.io/github/stars/Lotfollahi-lab/squint.svg?logo=github&label=Stars)

- **[MAE-3D]** `[Morphology]` `[Multimodal]` `[Representation Learning]` `[Benchmark]` 3D Masked Autoencoders are Robust Learners of Volumetric and Multimodal Cellular Representations for Microscopy (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2606.23964)] [[code](https://github.com/marrlab/mae3d-opencell)] ![GitHub stars](https://img.shields.io/github/stars/marrlab/mae3d-opencell.svg?logo=github&label=Stars)

- **[Cell Painting RAG Audit]** `[Morphology]` `[Agent]` `[Benchmark]` Auditing Retrieval-Augmented LLM Hypotheses for Longitudinal Cell Painting Morphology (**ACM BCB 2026**) [[paper](https://doi.org/10.1145/3807503.3819448)] [[preprint](https://arxiv.org/abs/2607.19415)]

- **[Spatium]** `[Protein]` `[Spatial]` `[Foundation Model]` `[Representation Learning]` Spatium: A Protein Language Foundation Model for Spatial Proteomics (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.07.23.740264)] [[code](https://github.com/ploughhh/Spatium)] ![GitHub stars](https://img.shields.io/github/stars/ploughhh/Spatium.svg?logo=github&label=Stars)

- **[PerturbMatch]** `[Perturbation]` `[Tool]` Joint analysis of multiply perturbed cells improves statistical power and cost efficiency in Perturb-seq (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.07.10.737863)] [[code](https://github.com/Genentech/perturbmatch)] ![GitHub stars](https://img.shields.io/github/stars/Genentech/perturbmatch.svg?logo=github&label=Stars)

- **[scRepresenter]** `[Representation Learning]` `[Tool]` `[Benchmark]` `[Foundation Model]` scRepresenter: a workflow for computing, integrating and benchmarking cellular representations in single-cell transcriptomics (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.07.15.738660)] [[code](https://github.com/GuilhermePocas/scRepresenter)] ![GitHub stars](https://img.shields.io/github/stars/GuilhermePocas/scRepresenter.svg?logo=github&label=Stars)

- **[CELLens]** `[Virtual Cell]` `[Gene Regulation]` `[Tool]` Human-Guided Causal Knowledge Injection for Virtual Cells (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2608.08430)] [[code](https://github.com/hnu-vis/CELLens)] ![GitHub stars](https://img.shields.io/github/stars/hnu-vis/CELLens.svg?logo=github&label=Stars)

- **[Tabular FM Perturbation]** `[Benchmark]` `[Perturbation]` `[Foundation Model]` Tabular Foundation Models Are Competitive Cellular Perturbation Predictors Across Biological Scales (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.06.28.735106)] [[code](https://github.com/royerlab/tfm-perturbation)] ![GitHub stars](https://img.shields.io/github/stars/royerlab/tfm-perturbation.svg?logo=github&label=Stars)

- **[CellFM-Datasets]** `[Foundation Model]` `[Spatial]` `[Tool]` Cellfm-datasets: A Unified Data Infrastructure for Single-Cell and Spatial Transcriptomics Foundation Model Pretraining (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.06.11.731508)]

- **[OCOO-T]** `[Virtual Cell]` `[Perturbation]` OCOO-T : A Simple and Scalable Virtual Cell Model for Transcriptional Perturbation Response Prediction (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2606.12838)]

- **[Glitch Genes]** `[Benchmark]` `[Foundation Model]` `[Representation Learning]` Do Geometric Outliers Identify Important Genes in Single-Cell Foundation Models? (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.06.22.733850)]

- **[VCBench]** `[Virtual Cell]` `[Benchmark]` `[Foundation Model]` VCBench: A Multi-Dimensional Benchmark for Single-Cell Foundation Models (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.06.18.733146)] [[code](https://github.com/AppliedScientific/VCBench)] ![GitHub stars](https://img.shields.io/github/stars/AppliedScientific/VCBench.svg?logo=github&label=Stars)

- **[Design Space]** `[Perturbation]` `[Benchmark]` `[Representation Learning]` Elucidating the Design Space of Generative Models for Single-Cell Perturbation Prediction (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.06.15.732063)] [[code](https://github.com/sanjukta7/sc-evae)] ![GitHub stars](https://img.shields.io/github/stars/sanjukta7/sc-evae.svg?logo=github&label=Stars)

- **[PertDiffBench]** `[Perturbation]` `[Benchmark]` PertDiffBench: Benchmarking Diffusion Models for Single-Cell Perturbation Response Prediction (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.06.13.732013)] [[code (project)](https://github.com/ZijunSong/PertDiffBench)] ![GitHub stars](https://img.shields.io/github/stars/ZijunSong/PertDiffBench.svg?logo=github&label=Stars)

- **[Zero-Shot Benchmark]** `[Benchmark]` `[Foundation Model]` `[Representation Learning]` Context-dependent utility and robustness of pretrained single-cell foundation model representations across analytical tasks (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.06.18.733285)] [[code](https://github.com/ShellyCoder/scFMBench)] ![GitHub stars](https://img.shields.io/github/stars/ShellyCoder/scFMBench.svg?logo=github&label=Stars)

- **[DeepSpot-M]** `[Spatial]` `[Morphology]` `[Multimodal]` `[Foundation Model]` DeepSpot-M: a multimodal foundation model for transcriptome-wide virtual spatial transcriptomics from histology (**medRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.06.19.26356060)] [[code](https://github.com/ratschlab/DeepSpotM)] ![GitHub stars](https://img.shields.io/github/stars/ratschlab/DeepSpotM.svg?logo=github&label=Stars)

- **[V3Cell]** `[Virtual Cell]` `[Morphology]` `[Perturbation]` `[Dynamics]` V3Cell: A Vision-Guided Virtual 3D Cell Framework for Phenotypic Modeling and Perturbation Prediction (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.06.23.734130)] [[code](https://github.com/Laineyoulu/V3Cell)] ![GitHub stars](https://img.shields.io/github/stars/Laineyoulu/V3Cell.svg?logo=github&label=Stars)

- **[Cross-Context DrugPert]** `[Perturbation]` `[Multimodal]` Enhancing Cross-Context Generalization in Drug Perturbation Prediction with a Multimodal Conditional Diffusion Framework (**Bioinformatics 2026**) [[paper](https://doi.org/10.1093/bioinformatics/btag482)] [[code](https://github.com/Panda-myj/PertDiff)] ![GitHub stars](https://img.shields.io/github/stars/Panda-myj/PertDiff.svg?logo=github&label=Stars)

- **[SciCore-Omics]** `[Foundation Model]` `[Spatial]` `[Morphology]` `[Multimodal]` SciCore-Omics: a tri-modal foundation model unifying histology, spatial transcriptomics and language for spatial biology (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.05.30.728937)] [[code](https://github.com/OpenBMB/Scicore-Omics)] ![GitHub stars](https://img.shields.io/github/stars/OpenBMB/Scicore-Omics.svg?logo=github&label=Stars)

- **[HoloCell]** `[Virtual Cell]` `[Foundation Model]` `[Multimodal]` `[Protein]` HoloCell: A Generative Foundation Model for Holistic Cellular Modeling (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.06.07.730684)] [[project (code pending)](https://github.com/bjzgcai/HoloCell)]

- **[FM Roadmap]** `[Foundation Model]` `[Spatial]` `[Review]` A User’s Roadmap to Foundation Models on Single-Cell and Spatial-Omics – Cell Type and Lineage applications (**National Science Review 2026**) [[paper](https://doi.org/10.1093/nsr/nwag371)]

- **[PerturbCellRL]** `[Perturbation]` PerturbCellRL: Verifier-Guided Reinforcement Learning for Single-Cell Perturbation Prediction (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2606.27752)]

- **[KG-Reasoning LLM]** `[Perturbation]` `[Agent]` Knowledge Graphs and Reasoning LLMs for Finding Simple Yet Effective Transcriptomic Perturbation Predictors (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2606.08816)]

- **[Cross-Modal Transfer]** `[Foundation Model]` `[Multimodal]` `[Spatial]` Single-Cell Cross-Modal Transfer by Adversarial Fine-Tuning of Foundation Models (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2606.07676)]

- **[BRIDGE]** `[Foundation Model]` `[Morphology]` `[Spatial]` `[Multimodal]` BRIDGE: A Multi-organ Histo-ST Foundation Model Enables Virtual Spatial Transcriptomics for Enhanced Few-shot Cancer Diagnosis (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.05.05.722971)] [[code](https://github.com/tracy666/BRIDGE)] ![GitHub stars](https://img.shields.io/github/stars/tracy666/BRIDGE.svg?logo=github&label=Stars)

- **[Morphodynamics-Expr]** `[Morphology]` `[Dynamics]` `[Multimodal]` Single-cell morphodynamical trajectories enable prediction of gene expression accompanying cell state change (**Cell Systems 2026**) [[paper](https://doi.org/10.1016/j.cels.2026.101567)] [[code](https://github.com/cancer-dynamics/MMIST_Copperman_2026)] ![GitHub stars](https://img.shields.io/github/stars/cancer-dynamics/MMIST_Copperman_2026.svg?logo=github&label=Stars) [[implementation package](https://github.com/cancer-dynamics/celltraj)]

- **[Morph-Transcriptomic GenModel]** `[Perturbation]` `[Morphology]` `[Multimodal]` A generative framework for predicting cellular morphological and transcriptomic perturbation responses (**Cell Reports Methods 2026**) [[paper](https://doi.org/10.1016/j.crmeth.2026.101459)] [[code](https://github.com/prsigma/MultiVCDiff)] ![GitHub stars](https://img.shields.io/github/stars/prsigma/MultiVCDiff.svg?logo=github&label=Stars)

- **[DoFormer]** `[Perturbation]` `[Gene Regulation]` `[Multimodal]` DoFormer: Causal Transformer for Gene Perturbation (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.05.02.722054)]

- **[RegFormer]** `[Foundation Model]` `[Gene Regulation]` `[Representation Learning]` RegFormer: a single-cell foundation model powered by gene regulatory hierarchies (**Nature Communications 2026**) [[paper](https://doi.org/10.1038/s41467-026-72198-x)] [[code](https://github.com/BGIResearch/RegFormer)] ![GitHub stars](https://img.shields.io/github/stars/BGIResearch/RegFormer.svg?logo=github&label=Stars)

- **[Spurious Correlation]** `[Benchmark]` `[Perturbation]` `[Evaluation & Measurement]` Spurious correlation inflates performance in single-cell perturbation prediction (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.05.07.723486)] [[code](https://github.com/phillipnicol/systema)] ![GitHub stars](https://img.shields.io/github/stars/phillipnicol/systema.svg?logo=github&label=Stars)

- **[scArchon]** `[Benchmark]` `[Perturbation]` `[Tool]` scArchon: a scalable benchmarking framework for assessing single-cell perturbation models (**Genome Biology 2026**) [[paper](https://doi.org/10.1186/s13059-026-04104-z)] [[code](https://github.com/hdsu-bioquant/scArchon)] ![GitHub stars](https://img.shields.io/github/stars/hdsu-bioquant/scArchon.svg?logo=github&label=Stars)

- **[Chemical Pert DL]** `[Benchmark]` `[Perturbation]` `[Evaluation & Measurement]` Deep learning models for chemical perturbation prediction do not yet utilise drug molecular features (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.05.13.724458)]

- **[Cycle-Consistent GenModel]** `[Spatial]` `[Multimodal]` `[Protein]` `[Representation Learning]` Cycle-consistent deep generative modeling unifies cellular states across unpaired spatial and single-cell modalities (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.05.25.727736)] [[code](https://github.com/tansey-lab/multitme)] ![GitHub stars](https://img.shields.io/github/stars/tansey-lab/multitme.svg?logo=github&label=Stars)

- **[StateXDiff]** `[Perturbation]` `[Multimodal]` StateXDiff: Cell State-Contextualized Multimodal Diffusion for Single-Cell Perturbation Prediction (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2605.16104)]

- **[DeSCOPE]** `[Perturbation]` `[Multimodal]` Decoding Single-Cell Omics of Perturbation Responses Using DeSCOPE (**bioRxiv 2026**) [[preprint](https://www.biorxiv.org/content/10.64898/2026.04.13.718147v1)] [[code](https://github.com/wanglabtongji/DeSCOPE)] ![GitHub stars](https://img.shields.io/github/stars/wanglabtongji/DeSCOPE.svg?logo=github&label=Stars)

- **[Dataset Size & Diversity]** `[Foundation Model]` `[Benchmark]` Evaluating the role of pretraining dataset size and diversity on single-cell foundation model performance (**Nature Methods 2026**) [[paper](https://www.nature.com/articles/s41592-026-03120-y)] [[code](https://github.com/microsoft/scFM-dataselection)] ![GitHub stars](https://img.shields.io/github/stars/microsoft/scFM-dataselection.svg?logo=github&label=Stars)

- **[Lingshu-Cell]** `[Virtual Cell]` `[World Model]` `[Foundation Model]` `[Perturbation]` Lingshu-Cell: A generative cellular world model for transcriptome modeling toward virtual cells (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2603.25240)] [[code](https://github.com/alibaba-damo-academy/Lingshu-Cell)] ![GitHub stars](https://img.shields.io/github/stars/alibaba-damo-academy/Lingshu-Cell.svg?logo=github&label=Stars) [[homepage](https://github.com/alibaba-damo-academy/lingshu-cell-homepage)]

- **[SCALE]** `[Perturbation]` SCALE: Scalable Conditional Atlas-Level Endpoint transport for virtual cell perturbation prediction (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2603.17380)]

- **[Conditional Monge Gap]** `[Perturbation]` Conditional Monge Gap enables generalizable single-cell perturbation modelling (**Nature Machine Intelligence 2026**) [[paper](https://www.nature.com/articles/s42256-026-01242-8)] [[code](https://github.com/AI4SCR/conditional-monge-gap)] ![GitHub stars](https://img.shields.io/github/stars/AI4SCR/conditional-monge-gap.svg?logo=github&label=Stars)

- **[ProtiCelli]** `[Virtual Cell]` `[Protein]` `[Morphology]` Generative machine learning unlocks the first proteome-wide image of human cells (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.03.31.715748)] [[code](https://github.com/CellProfiling/ProtiCelli)] ![GitHub stars](https://img.shields.io/github/stars/CellProfiling/ProtiCelli.svg?logo=github&label=Stars)

- **[AetherCell]** `[Virtual Cell]` `[Foundation Model]` `[Perturbation]` `[Intervention Design]` AetherCell: A generative engine for virtual cell perturbation and in vivo drug discovery (**bioRxiv 2026**) [[preprint](https://www.biorxiv.org/content/10.64898/2026.03.13.710968v1)] [[code](https://github.com/Wenyuan-AI4science/AetherCell)] ![GitHub stars](https://img.shields.io/github/stars/Wenyuan-AI4science/AetherCell.svg?logo=github&label=Stars)

- **[AlphaCell]** `[Virtual Cell]` `[World Model]` `[Perturbation]` `[Dynamics]` Towards building a World Model to simulate perturbation-induced cellular dynamics by AlphaCell (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.03.02.709176)]

- **[VCWorld]** `[Virtual Cell]` `[World Model]` `[Foundation Model]` `[Perturbation]` VCWorld: A Biological World Model for Virtual Cell Simulation (**ICLR 2026**) [[paper](https://openreview.net/forum?id=hhq89Hs7T3)] [[code](https://github.com/GENTEL-lab/VCWorld)] ![GitHub stars](https://img.shields.io/github/stars/GENTEL-lab/VCWorld.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/GENTEL-lab/VCWorld)]

- **[Spatial Perturb-seq]** `[Perturbation]` `[Spatial]` `[Dataset]` Spatial perturb-seq: single-cell functional genomics within intact tissue architecture (**Nature Communications 2026**) [[paper](https://www.nature.com/articles/s41467-026-69677-6)] [[code](https://github.com/kimberle9/spatialperturbseq)] ![GitHub stars](https://img.shields.io/github/stars/kimberle9/spatialperturbseq.svg?logo=github&label=Stars)

- **[Celcomen]** `[Perturbation]` `[Spatial]` `[Gene Regulation]` Celcomen: spatial causal disentanglement for single-cell and tissue perturbation modeling (**Nature Communications 2026**) [[paper](https://www.nature.com/articles/s41467-026-69856-5)] [[code](https://github.com/Teichlab/celcomen)] ![GitHub stars](https://img.shields.io/github/stars/Teichlab/celcomen.svg?logo=github&label=Stars)

- **[stVCR]** `[Spatial]` `[Dynamics]` stVCR: spatiotemporal dynamics of single cells (**Nature Methods 2026**) [[paper](https://www.nature.com/articles/s41592-026-03010-3)] [[code](https://github.com/QiangweiPeng/stVCR)] ![GitHub stars](https://img.shields.io/github/stars/QiangweiPeng/stVCR.svg?logo=github&label=Stars)

- **[CONCORD]** `[Representation Learning]` Revealing a coherent cell-state landscape across single-cell datasets with CONCORD (**Nature Biotechnology 2026**) [[paper](https://www.nature.com/articles/s41587-025-02950-z)] [[code](https://github.com/Gartner-Lab/Concord)] ![GitHub stars](https://img.shields.io/github/stars/Gartner-Lab/Concord.svg?logo=github&label=Stars)

- **[AI Scientist]** `[Agent]` `[Related]` Towards end-to-end automation of AI research (**Nature 2026**) [[paper](https://www.nature.com/articles/s41586-026-10265-5)] [[code](https://github.com/SakanaAI/AI-Scientist)] ![GitHub stars](https://img.shields.io/github/stars/SakanaAI/AI-Scientist.svg?logo=github&label=Stars) [[template-free code](https://github.com/SakanaAI/AI-Scientist-v2)]

- **[Conformation Description Language]** `[Protein]` `[Multimodal]` `[Related]` Bridging three-dimensional molecular structures and artificial intelligence with a conformation description language (**Nature Machine Intelligence 2026**) [[paper](https://doi.org/10.1038/s42256-026-01250-8)] [[code](https://github.com/jiachengxiong/ConfSeq)] ![GitHub stars](https://img.shields.io/github/stars/jiachengxiong/ConfSeq.svg?logo=github&label=Stars)

- **[CRISPRi Map]** `[Perturbation]` `[Gene Regulation]` `[Dataset]` A genome-scale single-cell CRISPRi map of trans gene regulation across human pluripotent stem cell lines (**Cell Genomics 2026**) [[paper](https://doi.org/10.1016/j.xgen.2025.101076)] [[code](https://github.com/claudiafeng123/crispri_scrnaseq_hipsci)] ![GitHub stars](https://img.shields.io/github/stars/claudiafeng123/crispri_scrnaseq_hipsci.svg?logo=github&label=Stars) [[publisher](https://www.cell.com/cell-genomics/fulltext/S2666-979X(25)00332-5?_returnURL=https%3A%2F%2Flinkinghub.elsevier.com%2Fretrieve%2Fpii%2FS2666979X25003325%3Fshowall%3Dtrue)]

- **[TxPert]** `[Perturbation]` TxPert: using multiple knowledge graphs for prediction of transcriptomic perturbation effects (**Nature Biotechnology 2026**) [[paper](https://www.nature.com/articles/s41587-026-03113-4)] [[code](https://github.com/valence-labs/TxPert)] ![GitHub stars](https://img.shields.io/github/stars/valence-labs/TxPert.svg?logo=github&label=Stars)

- **[Therapeutic Design]** `[Perturbation]` `[Intervention Design]` Deep-learning-based de novo discovery and design of therapeutics that reverse disease-associated transcriptional phenotypes (**Cell 2026**) [[paper](https://doi.org/10.1016/j.cell.2026.02.016)] [[code](https://github.com/Bin-Chen-Lab/GPS)] ![GitHub stars](https://img.shields.io/github/stars/Bin-Chen-Lab/GPS.svg?logo=github&label=Stars)

- **[X-Pert]** `[Perturbation]` `[Multimodal]` Unified Multimodal Learning Enables Generalized Cellular Response Prediction to Diverse Perturbations (**bioRxiv 2026**) [[preprint](https://www.biorxiv.org/content/10.1101/2025.11.13.688367v2)] [[code](https://github.com/Chen-Li-17/X-Pert)] ![GitHub stars](https://img.shields.io/github/stars/Chen-Li-17/X-Pert.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/Chen-Li-17/X-Pert)]

- **[MVCBench]** `[Benchmark]` `[Perturbation]` `[Multimodal]` `[Morphology]` MVCBench: A Multimodal Benchmark for Drug-induced Virtual Cell Phenotypes (**Nature Communications 2026**) [[paper](https://doi.org/10.1038/s41467-026-80303-3)] [[preprint](https://www.biorxiv.org/content/10.64898/2026.04.22.720110v1)] [[code](https://github.com/QSong-github/MVCBench)] ![GitHub stars](https://img.shields.io/github/stars/QSong-github/MVCBench.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/QSong-github/MVCBench)]

- **[HarmonyCell]** `[Agent]` `[Perturbation]` `[Tool]` HarmonyCell: Automating Single-Cell Perturbation Modeling under Semantic and Distribution Shifts (**bioRxiv 2026**) [[preprint](https://arxiv.org/abs/2603.01396)]

- **[scDFM]** `[Perturbation]` scDFM: Distributional Flow Matching Model for Robust Single-Cell Perturbation Prediction (**ICLR 2026**) [[paper](https://openreview.net/forum?id=QSGanMEcUV)] [[code](https://github.com/AI4Science-WestlakeU/scDFM)] ![GitHub stars](https://img.shields.io/github/stars/AI4Science-WestlakeU/scDFM.svg?logo=github&label=Stars)

- **[Doloris]** `[Perturbation]` Doloris: Dual Conditional Diffusion Implicit Bridges with Sparsity Masking Strategy for Unpaired Single-Cell Perturbation Estimation (**ICLR 2026**) [[paper](https://openreview.net/forum?id=rvpDHfoTd2)] [[code](https://github.com/ChangxiChi/Doloris)] ![GitHub stars](https://img.shields.io/github/stars/ChangxiChi/Doloris.svg?logo=github&label=Stars)

- **[Departures]** `[Perturbation]` Departures: Distributional Transport for Single-Cell Perturbation Prediction with Neural Schrödinger Bridges (**AAAI 2026**) [[paper](https://ojs.aaai.org/index.php/AAAI/article/view/39190)] [[preprint](https://arxiv.org/abs/2511.13124)] [[code](https://github.com/ChangxiChi/Departures)] ![GitHub stars](https://img.shields.io/github/stars/ChangxiChi/Departures.svg?logo=github&label=Stars)

- **[PETRI]** `[Foundation Model]` `[Multimodal]` `[Representation Learning]` PETRI: Learning Unified Cell Embeddings from Unpaired Modalities via Early-Fusion Joint Reconstruction (**ICLR 2026**) [[paper](https://openreview.net/forum?id=Vu8YXDooG5)]

- **[STRAND]** `[Perturbation]` `[Gene Regulation]` STRAND: Sequence-Conditioned Transport for Single-Cell Perturbations (**NeurIPS 2026**) [[paper](https://openreview.net/forum?id=Sxea2QV2oZ)] [[preprint](https://arxiv.org/abs/2602.10156)]

- **[PerturbDiff]** `[Perturbation]` PerturbDiff: Functional Diffusion for Single-Cell Perturbation Modeling (**ICML 2026**) [[paper](https://openreview.net/forum?id=yBAqonxCdp)] [[preprint](https://arxiv.org/abs/2602.19685)] [[code](https://github.com/DeepGraphLearning/PerturbDiff)] ![GitHub stars](https://img.shields.io/github/stars/DeepGraphLearning/PerturbDiff.svg?logo=github&label=Stars) [[project](https://katarinayuan.github.io/PerturbDiff-ProjectPage/)]

- **[scBIG]** `[Perturbation]` `[Representation Learning]` `[Gene Regulation]` Beyond Independent Genes: Learning Module-Inductive Representations for Single-Cell Gene Perturbation Prediction (**ICML 2026**) [[paper](https://openreview.net/forum?id=onuLk72nRw)] [[preprint](https://arxiv.org/abs/2602.04901)] [[code](https://github.com/ttruan2426-dot/scBIG)] ![GitHub stars](https://img.shields.io/github/stars/ttruan2426-dot/scBIG.svg?logo=github&label=Stars)

- **[CellxPert]** `[Foundation Model]` `[Perturbation]` `[Multimodal]` `[Spatial]` `[Protein]` CellxPert: Inference-Time MCMC Steering of a Multi-Omics Single-Cell Foundation Model for In-Silico Perturbation (**ICLR 2026**) [[paper](https://arxiv.org/abs/2605.00930)]

- **[Perturbation Representation]** `[Perturbation]` `[Representation Learning]` `[Benchmark]` `[Evaluation & Measurement]` What Makes a Representation Good for Single-Cell Perturbation Prediction? (**ICML 2026**) [[paper](https://openreview.net/forum?id=5cLRC1hrTP)] [[preprint](https://arxiv.org/abs/2605.19343)] [[code](https://github.com/week3ndzZ/PerturbedVAE)] ![GitHub stars](https://img.shields.io/github/stars/week3ndzZ/PerturbedVAE.svg?logo=github&label=Stars)

- **[CisTransCell]** `[Perturbation]` `[Gene Regulation]` `[Multimodal]` CisTransCell: Single-Cell Perturbation Prediction via Gene Function, Regulatory Control, and Cellular Context (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2606.13713)]

- **[Latent Causal Processes]** `[Perturbation]` `[Dynamics]` `[Gene Regulation]` Learning Latent Dynamical Causal Processes for Single-Cell Perturbation Prediction (**KDD 2026**) [[paper](https://doi.org/10.1145/3770855.3818868)] [[preprint](https://arxiv.org/abs/2605.25581)] [[code](https://github.com/week3ndzZ/CITEVAE)] ![GitHub stars](https://img.shields.io/github/stars/week3ndzZ/CITEVAE.svg?logo=github&label=Stars)

- **[msInfer]** `[Protein]` `[Multimodal]` `[Tool]` Large-scale proteome inference from unpaired single-cell transcriptomic and proteomic data by msInfer (**Research Square 2026**) [[preprint](https://doi.org/10.21203/rs.3.rs-9068677/v1)] [[code](https://github.com/YuzhiSun/msInfer)] ![GitHub stars](https://img.shields.io/github/stars/YuzhiSun/msInfer.svg?logo=github&label=Stars)

- **[Stack]** `[Foundation Model]` `[Representation Learning]` `[Perturbation]` Stack: In-Context Learning of Single-Cell Biology (**bioRxiv 2026**) [[preprint](https://www.biorxiv.org/content/10.64898/2026.01.09.698608v1)] [[code](https://github.com/ArcInstitute/stack)] ![GitHub stars](https://img.shields.io/github/stars/ArcInstitute/stack.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/ArcInstitute/stack)]

- **[BioWorldModel]** `[World Model]` `[Dynamics]` `[Related]` BioWorldModel: a single architecture predicts phenotype from genotype across four kingdoms of life (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.03.27.714912)]

- **[Gene Importance]** `[Foundation Model]` `[Gene Regulation]` `[Tool]` Scoring gene importance by interpreting single-cell foundation models (**Nature Biotechnology 2026**) [[paper](https://doi.org/10.1038/s41587-026-03112-5)] [[code](https://github.com/Genentech/SIGnature)] ![GitHub stars](https://img.shields.io/github/stars/Genentech/SIGnature.svg?logo=github&label=Stars)

- **[Hi-C FM]** `[Foundation Model]` `[Gene Regulation]` `[Multimodal]` A generalizable Hi-C foundation model for chromatin architecture, single-cell and multiomics analysis across species (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03097-8)] [[code](https://github.com/Noble-Lab/HiCFoundation)] ![GitHub stars](https://img.shields.io/github/stars/Noble-Lab/HiCFoundation.svg?logo=github&label=Stars)

- **[Virtual Spatial Tumor]** `[Morphology]` `[Spatial]` `[Protein]` `[Multimodal]` Cellular architecture and neighborhood-informed virtual spatial tumor profiling from histopathology (**Cell 2026**) [[paper](https://doi.org/10.1016/j.cell.2026.05.031)] [[code](https://github.com/lilab-stanford/CANVAS)] ![GitHub stars](https://img.shields.io/github/stars/lilab-stanford/CANVAS.svg?logo=github&label=Stars)

- **[SynCell]** `[Virtual Cell]` `[Review]` `[Related]` A framework for building a synthetic cell from the SynCell Asia Initiative (**Nature Biotechnology 2026**) [[paper](https://doi.org/10.1038/s41587-026-03153-w)]

- **[3D Genome FM]** `[Foundation Model]` `[Gene Regulation]` `[Review]` A foundation model to help understand the regulatory implications of 3D genome organization (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03098-7)]

- **[CytoSignal]** `[Spatial]` `[Dynamics]` `[Gene Regulation]` `[Tool]` CytoSignal detects locations and dynamics of ligand–receptor signaling at cellular resolution from spatial transcriptomic data (**Nature Genetics 2026**) [[paper](https://doi.org/10.1038/s41588-026-02624-9)] [[code](https://github.com/welch-lab/cytosignal)] ![GitHub stars](https://img.shields.io/github/stars/welch-lab/cytosignal.svg?logo=github&label=Stars)

- **[graphene-seq]** `[Spatial]` `[Multimodal]` `[Dynamics]` `[Dataset]` In situ graphene-seq: spatial transcriptomics and chronic electrophysiological characterization of tissue microenvironments (**Nature Communications 2026**) [[paper](https://doi.org/10.1038/s41467-026-73883-7)] [[code](https://github.com/LiuLab-Bioelectronics-Harvard/Graphene_seq)] ![GitHub stars](https://img.shields.io/github/stars/LiuLab-Bioelectronics-Harvard/Graphene_seq.svg?logo=github&label=Stars)

- **[Deep Molecular Profiling]** `[Spatial]` `[Multimodal]` `[Review]` Deep molecular profiling in three dimensions (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03149-z)]

- **[SpaMosaic]** `[Spatial]` `[Multimodal]` `[Protein]` `[Representation Learning]` Mosaic integration of spatial multi-omics with SpaMosaic (**Nature Genetics 2026**) [[paper](https://doi.org/10.1038/s41588-026-02573-3)] [[code](https://github.com/JinmiaoChenLab/SpaMosaic)] ![GitHub stars](https://img.shields.io/github/stars/JinmiaoChenLab/SpaMosaic.svg?logo=github&label=Stars)

- **[veloAgent]** `[Dynamics]` `[Spatial]` `[Intervention Design]` Dissecting and steering cell dynamics using spatially-informed RNA velocity with veloAgent (**Molecular Systems Biology 2026**) [[paper](https://doi.org/10.1038/s44320-026-00213-w)] [[code](https://github.com/mcgilldinglab/veloAgent)] ![GitHub stars](https://img.shields.io/github/stars/mcgilldinglab/veloAgent.svg?logo=github&label=Stars)

- **[Morphodynamics]** `[Morphology]` `[Dynamics]` Single-cell morphodynamics predict cell fate decisions during mucociliary epithelial differentiation (**Molecular Systems Biology 2026**) [[paper](https://doi.org/10.1038/s44320-026-00212-x)] [[code](https://github.com/Sedzinski-Lab/trackomics/tree/v1_paper)] ![GitHub stars](https://img.shields.io/github/stars/Sedzinski-Lab/trackomics.svg?logo=github&label=Stars) [[image-processing code](https://github.com/kapoorlab/CopenhagenWorkflow)]

- **[Single Cell Notebooks]** `[Tool]` `[Spatial]` The Single Cell Notebooks for inclusive and accessible training in single-cell and spatial omics (**Nature Genetics 2026**) [[paper](https://doi.org/10.1038/s41588-026-02584-0)] [[code](https://github.com/integrativebioinformatics/scNotebooks)] ![GitHub stars](https://img.shields.io/github/stars/integrativebioinformatics/scNotebooks.svg?logo=github&label=Stars)

- **[CAPTAIN]** `[Foundation Model]` `[Multimodal]` `[Protein]` `[Representation Learning]` CAPTAIN: a multimodal foundation model pretrained on co-assayed single-cell RNA and protein (**Nature Communications 2026**) [[paper](https://doi.org/10.1038/s41467-026-72882-y)] [[preprint](https://doi.org/10.1101/2025.07.07.663366)] [[code](https://github.com/iamjiboya/CAPTAIN)] ![GitHub stars](https://img.shields.io/github/stars/iamjiboya/CAPTAIN.svg?logo=github&label=Stars)

- **[scpFormer]** `[Foundation Model]` `[Protein]` `[Representation Learning]` scpFormer: A Foundation Model for Unified Representation and Integration of the Single-Cell Proteomics (**arXiv 2026**) [[preprint](https://arxiv.org/abs/2604.20003)] [[code](https://github.com/qfchou/scpFormer)] ![GitHub stars](https://img.shields.io/github/stars/qfchou/scpFormer.svg?logo=github&label=Stars)

- **[MultiPert]** `[Perturbation]` `[Multimodal]` `[Protein]` MultiPert: An adversarial alignment and dual attention framework for single-cell multi-omics perturbation prediction (**PLOS Computational Biology 2026**) [[paper](https://doi.org/10.1371/journal.pcbi.1014054)] [[code](https://github.com/MengyuanZhaoo/MultiPert)] ![GitHub stars](https://img.shields.io/github/stars/MengyuanZhaoo/MultiPert.svg?logo=github&label=Stars)

- **[UniCure]** `[Foundation Model]` `[Perturbation]` `[Multimodal]` `[Intervention Design]` UniCure: A multi-modal model for predicting personalized cancer therapy response (**Cancer Cell 2026**) [[paper](https://doi.org/10.1016/j.ccell.2026.07.010)] [[preprint](https://www.biorxiv.org/content/10.1101/2025.06.14.658531v1)] [[code](https://github.com/ZexiChen502/UniCure)] ![GitHub stars](https://img.shields.io/github/stars/ZexiChen502/UniCure.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/ZexiChen502/UniCure)]

<a id="2025"></a>
### 🗓️ 2025 — 231 papers

- **[CFGen]** `[Multimodal]` `[Representation Learning]` `[Virtual Cell]` Multi-Modal and Multi-Attribute Generation of Single Cells with CFGen (**ICLR 2025**) [[paper](https://iclr.cc/virtual/2025/poster/31082)] [[preprint](https://arxiv.org/abs/2407.11734)] [[code](https://github.com/theislab/CFGen)] ![GitHub stars](https://img.shields.io/github/stars/theislab/CFGen.svg?logo=github&label=Stars)

- **[InfoAlign]** `[Perturbation]` `[Morphology]` `[Multimodal]` `[Representation Learning]` Learning Molecular Representation in a Cell (**ICLR 2025**) [[paper](https://iclr.cc/virtual/2025/poster/30563)] [[preprint](https://arxiv.org/abs/2406.12056)] [[code](https://github.com/liugangcode/InfoAlign)] ![GitHub stars](https://img.shields.io/github/stars/liugangcode/InfoAlign.svg?logo=github&label=Stars)

- **[Semi-Clipped]** `[Perturbation]` `[Morphology]` `[Multimodal]` `[Representation Learning]` A Cross Modal Knowledge Distillation & Data Augmentation Recipe for Improving Transcriptomics Representations through Morphological Features (**ICML 2025**) [[paper](https://icml.cc/virtual/2025/poster/43637)] [[preprint](https://arxiv.org/abs/2505.21317)]

- **[scSSL-Bench]** `[Benchmark]` `[Representation Learning]` `[Multimodal]` scSSL-Bench: Benchmarking Self-Supervised Learning for Single-Cell Data (**ICML 2025**) [[paper](https://icml.cc/virtual/2025/poster/44286)] [[preprint](https://arxiv.org/abs/2506.10031)] [[code](https://github.com/BoevaLab/scSSL-Bench)] ![GitHub stars](https://img.shields.io/github/stars/BoevaLab/scSSL-Bench.svg?logo=github&label=Stars)

- **[ICFL]** `[Morphology]` `[Foundation Model]` `[Perturbation]` Towards scientific discovery with dictionary learning: Extracting biological concepts from microscopy foundation models (**ICML 2025**) [[paper](https://icml.cc/virtual/2025/poster/44540)] [[preprint](https://arxiv.org/abs/2412.16247)]

- **[NeuralCPM]** `[Dynamics]` `[Virtual Cell]` Deep Neural Cellular Potts Models (**ICML 2025**) [[paper](https://icml.cc/virtual/2025/poster/46513)] [[preprint](https://arxiv.org/abs/2502.02129)] [[code](https://github.com/kminartz/NeuralCPM)] ![GitHub stars](https://img.shields.io/github/stars/kminartz/NeuralCPM.svg?logo=github&label=Stars)

- **[CDN]** `[Perturbation]` `[Gene Regulation]` Identifying biological perturbation targets through causal differential networks (**ICML 2025**) [[paper](https://icml.cc/virtual/2025/poster/45518)] [[preprint](https://arxiv.org/abs/2410.03380)] [[code](https://github.com/rmwu/cdn)] ![GitHub stars](https://img.shields.io/github/stars/rmwu/cdn.svg?logo=github&label=Stars)

- **[InfoSEM]** `[Gene Regulation]` `[Benchmark]` InfoSEM: A Deep Generative Model with Informative Priors for Gene Regulatory Network Inference (**ICML 2025**) [[paper](https://icml.cc/virtual/2025/poster/44742)] [[preprint](https://arxiv.org/abs/2503.04483)]

- **[CELL-Diff]** `[Morphology]` `[Protein]` `[Multimodal]` Bridging Protein Sequences and Microscopy Images with Unified Diffusion Models (**ICML 2025**) [[paper](https://icml.cc/virtual/2025/poster/43909)]

- **[CytoBridge]** `[Dynamics]` Modeling Cell Dynamics and Interactions with Unbalanced Mean Field Schrödinger Bridge (**NeurIPS 2025**) [[paper](https://neurips.cc/virtual/2025/poster/117377)] [[preprint](https://arxiv.org/abs/2505.11197)] [[code](https://github.com/zhenyiizhang/CytoBridge-NeurIPS)] ![GitHub stars](https://img.shields.io/github/stars/zhenyiizhang/CytoBridge-NeurIPS.svg?logo=github&label=Stars)

- **[VGFM]** `[Dynamics]` Joint Velocity-Growth Flow Matching for Single-Cell Dynamics Modeling (**NeurIPS 2025**) [[paper](https://neurips.cc/virtual/2025/poster/117260)] [[preprint](https://arxiv.org/abs/2505.13413)] [[code](https://github.com/DongyiWang-66/VGFM)] ![GitHub stars](https://img.shields.io/github/stars/DongyiWang-66/VGFM.svg?logo=github&label=Stars)

- **[SciGym]** `[Agent]` `[Benchmark]` `[Evaluation & Measurement]` Measuring Scientific Capabilities of Language Models with a Systems Biology Dry Lab (**NeurIPS 2025**) [[paper](https://neurips.cc/virtual/2025/poster/121779)] [[preprint](https://arxiv.org/abs/2507.02083)] [[code](https://github.com/h4duan/SciGym)] ![GitHub stars](https://img.shields.io/github/stars/h4duan/SciGym.svg?logo=github&label=Stars) [[dataset](https://huggingface.co/datasets/h4duan/scigym-sbml)]

- **[GeneFlow (scRNA-to-histology)]** `[Morphology]` `[Spatial]` `[Multimodal]` `[Perturbation]` GeneFlow: Translation of Single-cell Gene Expression to Histopathological Images via Rectified Flow (**NeurIPS 2025**) [[paper](https://neurips.cc/virtual/2025/poster/114997)] [[preprint](https://arxiv.org/abs/2511.00119)] [[code](https://github.com/wangmengbo/GeneFlow)] ![GitHub stars](https://img.shields.io/github/stars/wangmengbo/GeneFlow.svg?logo=github&label=Stars)

- **[GISL]** `[Gene Regulation]` `[Perturbation]` Gene Regulatory Network Inference in the Presence of Selection Bias and Latent Confounders (**NeurIPS 2025**) [[paper](https://neurips.cc/virtual/2025/poster/120265)] [[preprint](https://arxiv.org/abs/2501.10124)] [[code](https://github.com/GongxuLuo/Gene-Regulatory-Network-Inference-in-the-Presence-of-Selection-Bias-and-Latent-Confounders)] ![GitHub stars](https://img.shields.io/github/stars/GongxuLuo/Gene-Regulatory-Network-Inference-in-the-Presence-of-Selection-Bias-and-Latent-Confounders.svg?logo=github&label=Stars)

- **[scPilot (omics-native reasoning)]** `[Agent]` `[Benchmark]` scPilot: Large Language Model Reasoning Toward Automated Single-Cell Analysis and Discovery (**NeurIPS 2025**) [[paper](https://neurips.cc/virtual/2025/poster/117633)] [[preprint](https://arxiv.org/abs/2602.11609)] [[code](https://github.com/maitrix-org/scPilot)] ![GitHub stars](https://img.shields.io/github/stars/maitrix-org/scPilot.svg?logo=github&label=Stars)

- **[KINDLE]** `[Gene Regulation]` `[Dynamics]` KINDLE: Knowledge-Guided Distillation for Prior-Free Gene Regulatory Network Inference (**NeurIPS 2025**) [[paper](https://neurips.cc/virtual/2025/poster/119666)] [[preprint](https://arxiv.org/abs/2505.09664)]

- **[Curly-FM]** `[Dynamics]` Curly Flow Matching for Learning Non-gradient Field Dynamics (**NeurIPS 2025**) [[paper](https://neurips.cc/virtual/2025/poster/119683)] [[preprint](https://arxiv.org/abs/2510.26645)] [[code](https://github.com/kpetrovicc/curly-flow-matching)] ![GitHub stars](https://img.shields.io/github/stars/kpetrovicc/curly-flow-matching.svg?logo=github&label=Stars)

- **[Var-RUOT]** `[Dynamics]` Variational Regularized Unbalanced Optimal Transport: Single Network, Least Action (**NeurIPS 2025**) [[paper](https://neurips.cc/virtual/2025/poster/118779)] [[preprint](https://arxiv.org/abs/2505.11823)] [[code](https://github.com/ZerooVector/VarRUOT)] ![GitHub stars](https://img.shields.io/github/stars/ZerooVector/VarRUOT.svg?logo=github&label=Stars)

- **[GIM]** `[Perturbation]` `[Gene Regulation]` Generative Intervention Models for Causal Perturbation Modeling (**ICML 2025**) [[paper](https://icml.cc/virtual/2025/poster/45875)] [[preprint](https://arxiv.org/abs/2411.14003)] [[code](https://github.com/NoraSchneider/gim)] ![GitHub stars](https://img.shields.io/github/stars/NoraSchneider/gim.svg?logo=github&label=Stars)

- **[DeepRUOT]** `[Dynamics]` Learning stochastic dynamics from snapshots through regularized unbalanced optimal transport (**ICLR 2025**) [[paper](https://iclr.cc/virtual/2025/poster/28822)] [[preprint](https://arxiv.org/abs/2410.00844)] [[code](https://github.com/zhenyiizhang/DeepRUOT)] ![GitHub stars](https://img.shields.io/github/stars/zhenyiizhang/DeepRUOT.svg?logo=github&label=Stars)

- **[W1OT]** `[Perturbation]` Fast and scalable Wasserstein-1 neural optimal transport solver for single-cell perturbation prediction (**Bioinformatics 2025**) [[paper](https://doi.org/10.1093/bioinformatics/btaf253)] [[preprint](https://arxiv.org/abs/2411.00614)] [[code](https://github.com/poseidonchan/w1ot)] ![GitHub stars](https://img.shields.io/github/stars/poseidonchan/w1ot.svg?logo=github&label=Stars)

- **[GPO-VAE]** `[Perturbation]` `[Gene Regulation]` GPO-VAE: modeling explainable gene perturbation responses utilizing GRN-aligned parameter optimization (**Bioinformatics 2025**) [[paper](https://doi.org/10.1093/bioinformatics/btaf256)] [[preprint](https://arxiv.org/abs/2501.18973)] [[code](https://github.com/dmis-lab/GPO-VAE)] ![GitHub stars](https://img.shields.io/github/stars/dmis-lab/GPO-VAE.svg?logo=github&label=Stars)

- **[ARTEMIS]** `[Dynamics]` `[Perturbation]` ARTEMIS integrates autoencoders and Schrödinger Bridges to predict continuous dynamics of gene expression, cell population, and perturbation from time-series single-cell data (**Bioinformatics 2025**) [[paper](https://doi.org/10.1093/bioinformatics/btaf218)] [[code](https://github.com/daifengwanglab/ARTEMIS)] ![GitHub stars](https://img.shields.io/github/stars/daifengwanglab/ARTEMIS.svg?logo=github&label=Stars)

- **[CycSeq]** `[Perturbation]` CycSeq: Leveraging Cyclic Data Generation for Accurate Perturbation Prediction in Single-Cell RNA-Seq (**IJCAI 2025**) [[paper](https://www.ijcai.org/proceedings/2025/1031)] [[code](https://github.com/yczju/cycseq)] ![GitHub stars](https://img.shields.io/github/stars/yczju/cycseq.svg?logo=github&label=Stars)

- **[GRAPE]** `[Perturbation]` `[Gene Regulation]` `[Multimodal]` GRAPE: Heterogeneous Graph Representation Learning for Genetic Perturbation with Coding and Non-Coding Biotype (**IJCAI 2025**) [[paper](https://www.ijcai.org/proceedings/2025/551)] [[preprint](https://arxiv.org/abs/2505.03853)] [[code](https://github.com/ChangxiChi/GRAPE)] ![GitHub stars](https://img.shields.io/github/stars/ChangxiChi/GRAPE.svg?logo=github&label=Stars)

- **[GeST]** `[Spatial]` `[Foundation Model]` `[Perturbation]` `[Representation Learning]` GeST: Towards Building A Generative Pretrained Transformer for Learning Cellular Spatial Context (**MLCB 2025**) [[paper](https://proceedings.mlr.press/v311/hao25a.html)] [[preprint](https://doi.org/10.1101/2025.04.09.648072)]

- **[Background-cell confounding evaluation]** `[Morphology]` `[Evaluation & Measurement]` `[Representation Learning]` Representation Learning Methods for Single-Cell Microscopy are Confounded by Background Cells (**MLCB 2025**) [[paper](https://proceedings.mlr.press/v311/gupta25a.html)] [[preprint](https://doi.org/10.1101/2025.06.26.661577)]

- **[BioMicroscopyProfiler (ICCV 2025)]** `[Morphology]` `[Perturbation]` `[Multimodal]` `[Representation Learning]` Integrating Biological Knowledge for Robust Microscopy Image Profiling on De Novo Cell Lines (**ICCV 2025**) [[paper](https://openaccess.thecvf.com/content/ICCV2025/html/Chen_Integrating_Biological_Knowledge_for_Robust_Microscopy_Image_Profiling_on_De_ICCV_2025_paper.html)] [[preprint](https://arxiv.org/abs/2507.10737)] [[code](https://github.com/The-Real-JerryChen/BioMicroscopyProfiler)] ![GitHub stars](https://img.shields.io/github/stars/The-Real-JerryChen/BioMicroscopyProfiler.svg?logo=github&label=Stars)

- **[UPFI (unbalanced probability flow inference)]** `[Dynamics]` Inferring stochastic dynamics with growth from cross-sectional data (**NeurIPS 2025**) [[paper](https://neurips.cc/virtual/2025/poster/118423)] [[preprint](https://arxiv.org/abs/2505.13197)]

- **[CARTA (differentiation maps)]** `[Dynamics]` Inferring cell differentiation maps from lineage tracing data (**Nature Methods 2025**) [[paper](https://doi.org/10.1038/s41592-025-02903-z)] [[preprint](https://doi.org/10.1101/2024.09.09.611835)] [[code](https://github.com/raphael-group/CARTA)] ![GitHub stars](https://img.shields.io/github/stars/raphael-group/CARTA.svg?logo=github&label=Stars)

- **[GITIII]** `[Spatial]` `[Representation Learning]` Inferring spatial single-cell-level interactions through interpreting cell state and niche correlations learned by self-supervised graph transformer (**Nature Machine Intelligence 2025**) [[paper](https://doi.org/10.1038/s42256-025-01161-0)] [[preprint](https://doi.org/10.1101/2024.08.21.608964)] [[code (project)](https://github.com/lugia-xiao/GITIII)] ![GitHub stars](https://img.shields.io/github/stars/lugia-xiao/GITIII.svg?logo=github&label=Stars)

- **[Morpheus]** `[Spatial]` `[Protein]` `[Intervention Design]` `[Perturbation]` Identifying perturbations that boost T-cell infiltration into tumours via counterfactual learning of their spatial proteomic profiles (**Nature Biomedical Engineering 2025**) [[paper](https://doi.org/10.1038/s41551-025-01357-0)] [[preprint](https://doi.org/10.1101/2023.10.12.562107)] [[code](https://github.com/cellethology/morpheus-spatial)] ![GitHub stars](https://img.shields.io/github/stars/cellethology/morpheus-spatial.svg?logo=github&label=Stars)

- **[moscot]** `[Spatial]` `[Dynamics]` `[Multimodal]` `[Tool]` Mapping cells through time and space with moscot (**Nature 2025**) [[paper](https://doi.org/10.1038/s41586-024-08453-2)] [[code](https://github.com/theislab/moscot)] ![GitHub stars](https://img.shields.io/github/stars/theislab/moscot.svg?logo=github&label=Stars) [[reproducibility code](https://github.com/theislab/moscot-framework_reproducibility)]

- **[MrVI]** `[Representation Learning]` Deep generative modeling of sample-level heterogeneity in single-cell genomics (**Nature Methods 2025**) [[paper](https://doi.org/10.1038/s41592-025-02808-x)] [[code](https://github.com/YosefLab/mrvi)] ![GitHub stars](https://img.shields.io/github/stars/YosefLab/mrvi.svg?logo=github&label=Stars)

- **[Perturb-Multi]** `[Morphology]` `[Perturbation]` `[Spatial]` `[Dataset]` `[Multimodal]` Perturb-Multimodal: A platform for pooled genetic screens with imaging and sequencing in intact mammalian tissue (**Cell 2025**) [[paper](https://doi.org/10.1016/j.cell.2025.05.022)] [[code](https://github.com/weallen/InVivoMultimodalPerturbation)] ![GitHub stars](https://img.shields.io/github/stars/weallen/InVivoMultimodalPerturbation.svg?logo=github&label=Stars) [[dataset](https://huggingface.co/datasets/xingjiepan/PerturbMulti)]

- **[TF CRISPRa atlas]** `[Perturbation]` `[Dataset]` Comprehensive transcription factor perturbations recapitulate fibroblast transcriptional states (**Nature Genetics 2025**) [[paper](https://doi.org/10.1038/s41588-025-02284-1)] [[preprint](https://doi.org/10.1101/2024.07.31.606073)] [[code](https://github.com/norman-lab-msk/TFs_CRISPRa)] ![GitHub stars](https://img.shields.io/github/stars/norman-lab-msk/TFs_CRISPRa.svg?logo=github&label=Stars)

- **[MicroVQA]** `[Benchmark]` `[Morphology]` `[Agent]` MicroVQA: A Multimodal Reasoning Benchmark for Microscopy-Based Scientific Research (**CVPR 2025**) [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Burgess_MicroVQA_A_Multimodal_Reasoning_Benchmark_for_Microscopy-Based_Scientific_Research_CVPR_2025_paper.html)] [[preprint](https://arxiv.org/abs/2503.13399)] [[code](https://github.com/jmhb0/microvqa)] ![GitHub stars](https://img.shields.io/github/stars/jmhb0/microvqa.svg?logo=github&label=Stars) [[dataset](https://huggingface.co/datasets/jmhb/microvqa)]

- **[MINER]** `[Morphology]` `[Multimodal]` `[Representation Learning]` Multi-modal Contrastive Learning with Negative Sampling Calibration for Phenotypic Drug Discovery (**CVPR 2025**) [[paper](https://openaccess.thecvf.com/content/CVPR2025/html/Rao_Multi-modal_Contrastive_Learning_with_Negative_Sampling_Calibration_for_Phenotypic_Drug_CVPR_2025_paper.html)]

- **[SENA]** `[Perturbation]` `[Representation Learning]` Interpretable Causal Representation Learning for Biological Data in the Pathway Space (**ICLR 2025**) [[paper](https://iclr.cc/virtual/2025/poster/31089)] [[preprint](https://arxiv.org/abs/2506.12439)] [[code](https://github.com/ML4BM-Lab/SENA)] ![GitHub stars](https://img.shields.io/github/stars/ML4BM-Lab/SENA.svg?logo=github&label=Stars)

- **[Stem]** `[Spatial]` `[Morphology]` `[Multimodal]` Diffusion Generative Modeling for Spatially Resolved Gene Expression Inference from Histology Images (**ICLR 2025**) [[paper](https://iclr.cc/virtual/2025/poster/30320)] [[preprint](https://arxiv.org/abs/2501.15598)] [[code](https://github.com/SichenZhu/Stem)] ![GitHub stars](https://img.shields.io/github/stars/SichenZhu/Stem.svg?logo=github&label=Stars)

- **[FlatVI]** `[Dynamics]` `[Representation Learning]` Enforcing Latent Euclidean Geometry in Single-Cell VAEs for Manifold Interpolation (**ICML 2025**) [[paper](https://icml.cc/virtual/2025/poster/45983)] [[preprint](https://arxiv.org/abs/2507.11789)] [[code](https://github.com/theislab/FlatVI)] ![GitHub stars](https://img.shields.io/github/stars/theislab/FlatVI.svg?logo=github&label=Stars)

- **[STFlow]** `[Spatial]` `[Morphology]` `[Multimodal]` Scalable Generation of Spatial Transcriptomics from Histology Images via Whole-Slide Flow Matching (**ICML 2025**) [[paper](https://icml.cc/virtual/2025/poster/45412)] [[preprint](https://arxiv.org/abs/2506.05361)] [[code](https://github.com/Graph-and-Geometric-Learning/STFlow)] ![GitHub stars](https://img.shields.io/github/stars/Graph-and-Geometric-Learning/STFlow.svg?logo=github&label=Stars)

- **[Wasserstein Flow Matching]** `[Spatial]` Wasserstein Flow Matching: Generative Modeling Over Families of Distributions (**ICML 2025**) [[paper](https://icml.cc/virtual/2025/poster/45541)] [[preprint](https://arxiv.org/abs/2411.00698)] [[code](https://github.com/WassersteinFlowMatching/WassersteinFlowMatching)] ![GitHub stars](https://img.shields.io/github/stars/WassersteinFlowMatching/WassersteinFlowMatching.svg?logo=github&label=Stars)

- **[sciLaMA]** `[Representation Learning]` `[Multimodal]` sciLaMA: A Single-Cell Representation Learning Framework to Leverage Prior Knowledge from Large Language Models (**ICML 2025**) [[paper](https://icml.cc/virtual/2025/poster/46669)] [[code](https://github.com/microsoft/sciLaMA)] ![GitHub stars](https://img.shields.io/github/stars/microsoft/sciLaMA.svg?logo=github&label=Stars)

- **[CellTreeQM]** `[Dynamics]` `[Benchmark]` Reconstructing Cell Lineage Trees from Phenotypic Features with Metric Learning (**ICML 2025**) [[paper](https://icml.cc/virtual/2025/poster/45677)] [[preprint](https://arxiv.org/abs/2503.13925)] [[code](https://github.com/kuang-da/CellTreeQM)] ![GitHub stars](https://img.shields.io/github/stars/kuang-da/CellTreeQM.svg?logo=github&label=Stars)

- **[Smooth Schrodinger Bridges]** `[Dynamics]` Trajectory Inference with Smooth Schrödinger Bridges (**ICML 2025**) [[paper](https://icml.cc/virtual/2025/poster/45838)] [[preprint](https://arxiv.org/abs/2503.00530)] [[code](https://github.com/WanliHongC/Smooth_SB)] ![GitHub stars](https://img.shields.io/github/stars/WanliHongC/Smooth_SB.svg?logo=github&label=Stars)

- **[3MSBM]** `[Dynamics]` Momentum Multi-Marginal Schrödinger Bridge Matching (**NeurIPS 2025**) [[paper](https://neurips.cc/virtual/2025/poster/119319)] [[preprint](https://arxiv.org/abs/2506.10168)] [[code](https://github.com/panostheo98/3MSBM)] ![GitHub stars](https://img.shields.io/github/stars/panostheo98/3MSBM.svg?logo=github&label=Stars)

- **[STRank]** `[Spatial]` `[Morphology]` `[Multimodal]` Learning Relative Gene Expression Trends from Pathology Images in Spatial Transcriptomics (**NeurIPS 2025**) [[paper](https://neurips.cc/virtual/2025/poster/117549)] [[preprint](https://arxiv.org/abs/2512.06612)] [[code](https://github.com/naivete5656/STRank)] ![GitHub stars](https://img.shields.io/github/stars/naivete5656/STRank.svg?logo=github&label=Stars)

- **[Bi2Former]** `[Multimodal]` `[Gene Regulation]` Learning Crossmodal Interaction Patterns via Attributed Bipartite Graphs for Single-Cell Omics (**NeurIPS 2025**) [[paper](https://neurips.cc/virtual/2025/poster/115647)] [[code](https://github.com/wangxiaotang0906/Bi2Former)] ![GitHub stars](https://img.shields.io/github/stars/wangxiaotang0906/Bi2Former.svg?logo=github&label=Stars)

- **[scMRDR]** `[Multimodal]` `[Representation Learning]` scMRDR: A scalable and flexible framework for unpaired single-cell multi-omics data integration (**NeurIPS 2025**) [[paper](https://neurips.cc/virtual/2025/poster/115611)] [[preprint](https://arxiv.org/abs/2510.24987)] [[code](https://github.com/sjl-sjtu/scMRDR)] ![GitHub stars](https://img.shields.io/github/stars/sjl-sjtu/scMRDR.svg?logo=github&label=Stars)

- **[mvOU-OTFM]** `[Dynamics]` Learning non-equilibrium diffusions with Schrödinger bridges: from exactly solvable to simulation-free (**NeurIPS 2025**) [[paper](https://neurips.cc/virtual/2025/poster/118530)] [[preprint](https://arxiv.org/abs/2505.16644)] [[code](https://github.com/zsteve/nonequilibriumSBP)] ![GitHub stars](https://img.shields.io/github/stars/zsteve/nonequilibriumSBP.svg?logo=github&label=Stars)

- **[MMSFM]** `[Dynamics]` `[Perturbation]` Multi-Marginal Stochastic Flow Matching for High-Dimensional Snapshot Data at Irregular Time Points (**ICML 2025**) [[paper](https://icml.cc/virtual/2025/poster/44861)] [[preprint](https://arxiv.org/abs/2508.04351)] [[code](https://github.com/Shakeri-Lab/MMSFM)] ![GitHub stars](https://img.shields.io/github/stars/Shakeri-Lab/MMSFM.svg?logo=github&label=Stars)

- **[MMFM (time and conditions)]** `[Dynamics]` `[Perturbation]` Modeling Complex System Dynamics with Flow Matching Across Time and Conditions (**ICLR 2025**) [[paper](https://iclr.cc/virtual/2025/poster/28730)]

- **[scRegNet]** `[Gene Regulation]` `[Foundation Model]` Prediction of gene regulatory connections with joint single-cell foundation models and graph-based learning (**Bioinformatics 2025**) [[paper](https://doi.org/10.1093/bioinformatics/btaf217)] [[code](https://github.com/sindhura-cs/scRegNet)] ![GitHub stars](https://img.shields.io/github/stars/sindhura-cs/scRegNet.svg?logo=github&label=Stars)

- **[Marlene]** `[Gene Regulation]` `[Dynamics]` Recovering time-varying networks from single-cell data (**Bioinformatics 2025**) [[paper](https://doi.org/10.1093/bioinformatics/btaf210)] [[preprint](https://arxiv.org/abs/2410.01853)] [[code](https://github.com/euxhenh/Marlene)] ![GitHub stars](https://img.shields.io/github/stars/euxhenh/Marlene.svg?logo=github&label=Stars)

- **[PRAGA]** `[Spatial]` `[Multimodal]` `[Representation Learning]` PRAGA: Prototype-aware Graph Adaptive Aggregation for Spatial Multi-modal Omics Analysis (**AAAI 2025**) [[paper](https://doi.org/10.1609/aaai.v39i1.32010)] [[preprint](https://arxiv.org/abs/2409.12728)] [[code](https://github.com/Xubin-s-Lab/PRAGA)] ![GitHub stars](https://img.shields.io/github/stars/Xubin-s-Lab/PRAGA.svg?logo=github&label=Stars)

- **[Simple benchmark for single-cell transcriptomics]** `[Benchmark]` `[Evaluation & Measurement]` `[Representation Learning]` A Simple and Comprehensive Benchmark for Single-Cell Transcriptomics (**AAAI 2025**) [[paper](https://doi.org/10.1609/aaai.v39i1.32049)] [[code](https://github.com/simpleshinobu/scbenchmark)] ![GitHub stars](https://img.shields.io/github/stars/simpleshinobu/scbenchmark.svg?logo=github&label=Stars)

- **[MetaVelo]** `[Dynamics]` `[Gene Regulation]` `[Intervention Design]` Identifying Combinatorial Regulatory Genes for Cell Fate Decision via Reparameterizable Subset Explanations (**KDD 2025**) [[paper](https://doi.org/10.1145/3711896.3737000)] [[code](https://github.com/aicb-ZhangLabs/MetaVelo)] ![GitHub stars](https://img.shields.io/github/stars/aicb-ZhangLabs/MetaVelo.svg?logo=github&label=Stars)

- **[scConCRL]** `[Gene Regulation]` `[Representation Learning]` Conditional Causal Representation Learning for Heterogeneous Single-cell RNA Data Integration and Prediction (**IJCAI 2025**) [[paper](https://www.ijcai.org/proceedings/2025/822)] [[code](https://github.com/fdu-wangfeilab/scConCRL)] ![GitHub stars](https://img.shields.io/github/stars/fdu-wangfeilab/scConCRL.svg?logo=github&label=Stars)

- **[scFeatureLens]** `[Representation Learning]` `[Evaluation & Measurement]` `[Foundation Model]` Can sparse autoencoders make sense of gene expression latent variable models? (**MLCB 2025**) [[paper](https://proceedings.mlr.press/v311/schuster25a.html)] [[preprint](https://arxiv.org/abs/2410.11468)] [[code](https://github.com/viktoriaschuster/sc_mechinterp)] ![GitHub stars](https://img.shields.io/github/stars/viktoriaschuster/sc_mechinterp.svg?logo=github&label=Stars)

- **[STAGED]** `[Spatial]` `[Dynamics]` `[Gene Regulation]` STAGED: A Multi-Agent Neural Network for Learning Cellular Interaction Dynamics (**MLCB 2025**) [[paper](https://proceedings.mlr.press/v311/rocha25a.html)] [[preprint](https://arxiv.org/abs/2507.11660)]

- **[Survey of foundation language models for single-cell biology]** `[Foundation Model]` `[Review]` A Survey on Foundation Language Models for Single-cell Biology (**ACL 2025**) [[paper](https://aclanthology.org/2025.acl-long.26/)]

- **[GRNFormer]** `[Foundation Model]` `[Gene Regulation]` `[Perturbation]` `[Multimodal]` GRNFormer: A Biologically-Guided Framework for Integrating Gene Regulatory Networks into RNA Foundation Models (**ACL Findings 2025**) [[paper](https://aclanthology.org/2025.findings-acl.196/)] [[preprint](https://arxiv.org/abs/2503.01682)]

- **[Spatial2Sentence]** `[Spatial]` `[Protein]` `[Foundation Model]` `[Multimodal]` Spatial Coordinates as a Cell Language: A Multi-Sentence Framework for Imaging Mass Cytometry Analysis (**ACL Findings 2025**) [[paper](https://aclanthology.org/2025.findings-acl.685/)] [[preprint](https://arxiv.org/abs/2506.01918)] [[code](https://github.com/UNITES-Lab/Spatial2Sentence)] ![GitHub stars](https://img.shields.io/github/stars/UNITES-Lab/Spatial2Sentence.svg?logo=github&label=Stars)

- **[Variational causal inference (VCI)]** `[Perturbation]` Counterfactual Generative Modeling with Variational Causal Inference (**ICLR 2025**) [[paper](https://iclr.cc/virtual/2025/poster/28343)] [[preprint](https://arxiv.org/abs/2410.12730)] [[code](https://github.com/yulun-rayn/variational-causal-inference)] ![GitHub stars](https://img.shields.io/github/stars/yulun-rayn/variational-causal-inference.svg?logo=github&label=Stars)

- **[HM-OT]** `[Dynamics]` `[Spatial]` Learning Latent Trajectories in Developmental Time Series with Hidden-Markov Optimal Transport (**RECOMB 2025**) [[paper](https://doi.org/10.1007/978-3-031-90252-9_41)] [[preprint](https://doi.org/10.1101/2025.02.14.638351)] [[code](https://github.com/raphael-group/HM-OT)] ![GitHub stars](https://img.shields.io/github/stars/raphael-group/HM-OT.svg?logo=github&label=Stars)

- **[Steamboat]** `[Spatial]` `[Representation Learning]` Steamboat: Attention-Based Multiscale Delineation of Cellular Interactions in Tissues (**RECOMB 2025**) [[paper](https://doi.org/10.1007/978-3-031-90252-9_55)] [[preprint](https://doi.org/10.1101/2025.04.06.647437)] [[code](https://github.com/ma-compbio-lab/Steamboat)] ![GitHub stars](https://img.shields.io/github/stars/ma-compbio-lab/Steamboat.svg?logo=github&label=Stars)

- **[PoE-VAE]** `[Multimodal]` `[Representation Learning]` `[Protein]` Integration and Querying of Multimodal Single-Cell Data with PoE-VAE (**RECOMB 2025**) [[paper](https://doi.org/10.1007/978-3-031-90252-9_36)] [[preprint](https://doi.org/10.1101/2022.03.16.484643)]

- **[Anomaly profiling]** `[Morphology]` `[Representation Learning]` Anomaly detection for high-content image-based phenotypic cell profiling (**Cell Systems 2025**) [[paper](https://doi.org/10.1016/j.cels.2025.101429)] [[code](https://github.com/zaritskylab/AnomalyDetectionScreening)] ![GitHub stars](https://img.shields.io/github/stars/zaritskylab/AnomalyDetectionScreening.svg?logo=github&label=Stars)

- **[BioLLM]** `[Foundation Model]` `[Benchmark]` `[Tool]` `[Evaluation & Measurement]` BioLLM: A standardized framework for integrating and benchmarking single-cell foundation models (**Patterns 2025**) [[paper](https://doi.org/10.1016/j.patter.2025.101326)] [[preprint](https://doi.org/10.1101/2024.11.22.624786)] [[code](https://github.com/BGIResearch/BioLLM)] ![GitHub stars](https://img.shields.io/github/stars/BGIResearch/BioLLM.svg?logo=github&label=Stars)

- **[CellAgentChat]** `[Spatial]` `[Dynamics]` `[Tool]` Harnessing agent-based frameworks in CellAgentChat to unravel cell–cell interactions from single-cell and spatial transcriptomics (**Genome Research 2025**) [[paper](https://doi.org/10.1101/gr.279771.124)] [[preprint](https://doi.org/10.1101/2023.08.23.554489)] [[code](https://github.com/mcgilldinglab/CellAgentChat)] ![GitHub stars](https://img.shields.io/github/stars/mcgilldinglab/CellAgentChat.svg?logo=github&label=Stars)

- **[CellNEST]** `[Spatial]` CellNEST reveals cell–cell relay networks using attention mechanisms on spatial transcriptomics (**Nature Methods 2025**) [[paper](https://doi.org/10.1038/s41592-025-02721-3)] [[preprint](https://doi.org/10.1101/2024.03.19.585796)] [[code](https://github.com/schwartzlab-methods/CellNEST)] ![GitHub stars](https://img.shields.io/github/stars/schwartzlab-methods/CellNEST.svg?logo=github&label=Stars)

- **[Cisformer]** `[Multimodal]` `[Gene Regulation]` Cisformer: a scalable cross-modality generation framework for decoding transcriptional regulation at single-cell resolution (**Genome Biology 2025**) [[paper](https://doi.org/10.1186/s13059-025-03823-z)] [[code](https://github.com/wanglabtongji/Cisformer)] ![GitHub stars](https://img.shields.io/github/stars/wanglabtongji/Cisformer.svg?logo=github&label=Stars)

- **[Cytoland]** `[Morphology]` `[Foundation Model]` `[Tool]` Robust virtual staining of landmark organelles with Cytoland (**Nature Machine Intelligence 2025**) [[paper](https://doi.org/10.1038/s42256-025-01046-2)] [[code (project)](https://github.com/Biohub/VisCy)] ![GitHub stars](https://img.shields.io/github/stars/Biohub/VisCy.svg?logo=github&label=Stars)

- **[DeST-OT]** `[Spatial]` `[Dynamics]` DeST-OT: Alignment of spatiotemporal transcriptomics data (**Cell Systems 2025**) [[paper](https://doi.org/10.1016/j.cels.2024.12.001)] [[preprint](https://doi.org/10.1101/2024.03.05.583575)] [[code](https://github.com/raphael-group/DeST_OT)] ![GitHub stars](https://img.shields.io/github/stars/raphael-group/DeST_OT.svg?logo=github&label=Stars)

- **[EpiBERT]** `[Foundation Model]` `[Gene Regulation]` `[Multimodal]` A multi-modal transformer for cell type-agnostic regulatory predictions (**Cell Genomics 2025**) [[paper](https://doi.org/10.1016/j.xgen.2025.100762)] [[code](https://github.com/naumanjaved/EpiBERT)] ![GitHub stars](https://img.shields.io/github/stars/naumanjaved/EpiBERT.svg?logo=github&label=Stars)

- **[FmH2ST]** `[Spatial]` `[Morphology]` `[Foundation Model]` FmH2ST: foundation model-based spatial transcriptomics generation from histological images (**Nucleic Acids Research 2025**) [[paper](https://doi.org/10.1093/nar/gkaf865)] [[code (project)](https://github.com/Lrh-Evo/FmH2ST)] ![GitHub stars](https://img.shields.io/github/stars/Lrh-Evo/FmH2ST.svg?logo=github&label=Stars) [[project page](https://www.sdu-idea.cn/codes.php?name=FmH2ST)]

- **[H&E-to-ST benchmark]** `[Spatial]` `[Morphology]` `[Benchmark]` `[Evaluation & Measurement]` Benchmarking the translational potential of spatial gene expression prediction from histology (**Nature Communications 2025**) [[paper](https://doi.org/10.1038/s41467-025-56618-y)] [[code](https://github.com/SydneyBioX/HEtoSGEBench)] ![GitHub stars](https://img.shields.io/github/stars/SydneyBioX/HEtoSGEBench.svg?logo=github&label=Stars)

- **[HistoPlexer]** `[Spatial]` `[Morphology]` `[Protein]` Histopathology-based protein multiplex generation using deep learning (**Nature Machine Intelligence 2025**) [[paper](https://doi.org/10.1038/s42256-025-01074-y)] [[code](https://github.com/ratschlab/HistoPlexer)] ![GitHub stars](https://img.shields.io/github/stars/ratschlab/HistoPlexer.svg?logo=github&label=Stars)

- **[Human-scATAC-Corpus]** `[Dataset]` Human-scATAC-Corpus: a comprehensive database of scATAC-seq data (**Nucleic Acids Research 2025**) [[paper](https://doi.org/10.1093/nar/gkaf1216)] [[code](https://github.com/xy-chen16/Human-scATAC-Corpus)] ![GitHub stars](https://img.shields.io/github/stars/xy-chen16/Human-scATAC-Corpus.svg?logo=github&label=Stars) [[database](https://health.tsinghua.edu.cn/human-scatac-corpus/)]

- **[MISO]** `[Spatial]` `[Multimodal]` `[Morphology]` Resolving tissue complexity by multimodal spatial omics modeling with MISO (**Nature Methods 2025**) [[paper](https://doi.org/10.1038/s41592-024-02574-2)] [[code](https://github.com/kpcoleman/miso)] ![GitHub stars](https://img.shields.io/github/stars/kpcoleman/miso.svg?logo=github&label=Stars)

- **[MorphoMIL]** `[Morphology]` `[Perturbation]` `[Representation Learning]` Geometric deep learning and multiple-instance learning for 3D cell-shape profiling (**Cell Systems 2025**) [[paper](https://doi.org/10.1016/j.cels.2025.101229)]

- **[MultiGATE]** `[Spatial]` `[Multimodal]` `[Gene Regulation]` MultiGATE: integrative analysis and regulatory inference in spatial multi-omics data via graph representation learning (**Nature Communications 2025**) [[paper](https://doi.org/10.1038/s41467-025-63418-x)] [[code](https://github.com/cuhklinlab/MultiGATE)] ![GitHub stars](https://img.shields.io/github/stars/cuhklinlab/MultiGATE.svg?logo=github&label=Stars)

- **[Multimodal integration benchmark]** `[Multimodal]` `[Benchmark]` `[Evaluation & Measurement]` `[Spatial]` Benchmarking single-cell multi-modal data integrations (**Nature Methods 2025**) [[paper](https://doi.org/10.1038/s41592-025-02737-9)] [[preprint](https://doi.org/10.1101/2025.04.01.646578)] [[code](https://github.com/bm2-lab/SCMMI_Benchmark)] ![GitHub stars](https://img.shields.io/github/stars/bm2-lab/SCMMI_Benchmark.svg?logo=github&label=Stars)

- **[NvwaCE]** `[Gene Regulation]` `[Dataset]` Modeling the vertebrate regulatory sequence landscape by UUATAC-seq and deep learning (**Cell 2025**) [[paper](https://doi.org/10.1016/j.cell.2025.06.020)] [[code](https://github.com/ehcilc23/UUATAC)] ![GitHub stars](https://img.shields.io/github/stars/ehcilc23/UUATAC.svg?logo=github&label=Stars)

- **[Perturb-multiome]** `[Perturbation]` `[Dataset]` `[Gene Regulation]` `[Multimodal]` Transcription factor networks disproportionately enrich for heritability of blood cell phenotypes (**Science 2025**) [[paper](https://doi.org/10.1126/science.ads7951)] [[preprint](https://doi.org/10.1101/2024.09.09.611392)] [[code](https://github.com/sankaranlab/perturb_multiome)] ![GitHub stars](https://img.shields.io/github/stars/sankaranlab/perturb_multiome.svg?logo=github&label=Stars)

- **[Point-cloud 3D structures]** `[Morphology]` `[Representation Learning]` Interpretable representation learning for 3D multi-piece intracellular structures using point clouds (**Nature Methods 2025**) [[paper](https://doi.org/10.1038/s41592-025-02729-9)] [[preprint](https://doi.org/10.1101/2024.07.25.605164)] [[code](https://github.com/AllenCell/benchmarking_representations)] ![GitHub stars](https://img.shields.io/github/stars/AllenCell/benchmarking_representations.svg?logo=github&label=Stars)

- **[Protein imputation benchmark]** `[Protein]` `[Benchmark]` `[Evaluation & Measurement]` `[Multimodal]` Benchmarking single-cell cross-omics imputation methods for surface protein expression (**Genome Biology 2025**) [[paper](https://doi.org/10.1186/s13059-025-03514-9)]

- **[Pycytominer]** `[Morphology]` `[Tool]` Reproducible image-based profiling with Pycytominer (**Nature Methods 2025**) [[paper](https://doi.org/10.1038/s41592-025-02611-8)] [[code (project)](https://github.com/cytomining/pycytominer)] ![GitHub stars](https://img.shields.io/github/stars/cytomining/pycytominer.svg?logo=github&label=Stars)

- **[Regulators to programs to traits]** `[Perturbation]` `[Gene Regulation]` Causal modelling of gene effects from regulators to programs to traits (**Nature 2025**) [[paper](https://doi.org/10.1038/s41586-025-09866-3)] [[code](https://doi.org/10.5281/zenodo.14751877)]

- **[ROSIE]** `[Spatial]` `[Morphology]` `[Protein]` ROSIE: AI generation of multiplex immunofluorescence staining from histopathology images (**Nature Communications 2025**) [[paper](https://doi.org/10.1038/s41467-025-62346-0)] [[preprint](https://doi.org/10.1101/2024.11.10.622859)] [[code](https://gitlab.com/enable-medicine-public/rosie)]

- **[scMultiSim]** `[Multimodal]` `[Gene Regulation]` `[Spatial]` `[Tool]` scMultiSim: simulation of single-cell multi-omics and spatial data guided by gene regulatory networks and cell–cell interactions (**Nature Methods 2025**) [[paper](https://doi.org/10.1038/s41592-025-02651-0)] [[preprint](https://doi.org/10.21203/rs.3.rs-3301625/v1)] [[code (project)](https://github.com/ZhangLabGT/scMultiSim)] ![GitHub stars](https://img.shields.io/github/stars/ZhangLabGT/scMultiSim.svg?logo=github&label=Stars)

- **[scPEFT]** `[Foundation Model]` Harnessing the power of single-cell large language models with parameter-efficient fine-tuning using scPEFT (**Nature Machine Intelligence 2025**) [[paper](https://doi.org/10.1038/s42256-025-01170-z)] [[preprint](https://doi.org/10.1101/2025.04.21.649754)] [[code](https://github.com/coffee19850519/scPEFT_reproduction)] ![GitHub stars](https://img.shields.io/github/stars/coffee19850519/scPEFT_reproduction.svg?logo=github&label=Stars) [[related code](https://github.com/SELECT-FROM/scPEFT)]

- **[seq2PRINT]** `[Gene Regulation]` `[Tool]` Multiscale footprints reveal the organization of cis-regulatory elements (**Nature 2025**) [[paper](https://doi.org/10.1038/s41586-024-08443-4)] [[code](https://github.com/buenrostrolab/scPrinter)] ![GitHub stars](https://img.shields.io/github/stars/buenrostrolab/scPrinter.svg?logo=github&label=Stars)

- **[SIMVI]** `[Spatial]` `[Representation Learning]` SIMVI disentangles intrinsic and spatial-induced cellular states in spatial omics data (**Nature Communications 2025**) [[paper](https://doi.org/10.1038/s41467-025-58089-7)] [[code](https://github.com/KlugerLab/SIMVI)] ![GitHub stars](https://img.shields.io/github/stars/KlugerLab/SIMVI.svg?logo=github&label=Stars)

- **[SpatialEx]** `[Spatial]` `[Morphology]` `[Multimodal]` `[Foundation Model]` High-parameter spatial multi-omics through histology-anchored integration (**Nature Methods 2025**) [[paper](https://doi.org/10.1038/s41592-025-02926-6)] [[preprint](https://doi.org/10.1101/2025.02.23.639721)] [[code](https://github.com/KEAML-JLU/SpatialEx)] ![GitHub stars](https://img.shields.io/github/stars/KEAML-JLU/SpatialEx.svg?logo=github&label=Stars)

- **[SWITCH]** `[Spatial]` `[Multimodal]` `[Representation Learning]` Integrative deep learning of spatial multi-omics with SWITCH (**Nature Computational Science 2025**) [[paper](https://doi.org/10.1038/s43588-025-00891-w)] [[code](https://github.com/zzli123/SWITCH)] ![GitHub stars](https://img.shields.io/github/stars/zzli123/SWITCH.svg?logo=github&label=Stars)

- **[TopoVelo]** `[Spatial]` `[Dynamics]` Topological velocity inference from spatial transcriptomic data (**Nature Biotechnology 2025**) [[paper](https://doi.org/10.1038/s41587-025-02688-8)] [[preprint](https://doi.org/10.1101/2024.02.12.579941)] [[code (project)](https://github.com/welch-lab/TopoVelo)] ![GitHub stars](https://img.shields.io/github/stars/welch-lab/TopoVelo.svg?logo=github&label=Stars)

- **[Worm Perturb-Seq]** `[Perturbation]` `[Dataset]` `[Tool]` Worm Perturb-Seq: massively parallel whole-animal RNAi and RNA-seq (**Nature Communications 2025**) [[paper](https://doi.org/10.1038/s41467-025-60154-0)] [[preprint](https://doi.org/10.1101/2025.02.02.636107)] [[code](https://github.com/XuhangLi/WPS)] ![GitHub stars](https://img.shields.io/github/stars/XuhangLi/WPS.svg?logo=github&label=Stars)

- **[SpatialProp]** `[Spatial]` `[Perturbation]` `[Benchmark]` SpatialProp: tissue perturbation modeling with spatially resolved single-cell transcriptomics (**bioRxiv 2025**) [[preprint](https://doi.org/10.64898/2025.11.30.691355)] [[code](https://github.com/abuendia/spatial-prop)] ![GitHub stars](https://img.shields.io/github/stars/abuendia/spatial-prop.svg?logo=github&label=Stars)

- **[SpatialBench]** `[Agent]` `[Benchmark]` `[Spatial]` SpatialBench: Can Agents Analyze Real-World Spatial Biology Data? (**arXiv 2025**) [[preprint](https://arxiv.org/abs/2512.21907)] [[code](https://github.com/latchbio/spatialbench)] ![GitHub stars](https://img.shields.io/github/stars/latchbio/spatialbench.svg?logo=github&label=Stars)

- **[AIDO.Tissue]** `[Spatial]` `[Foundation Model]` AIDO.Tissue: Spatial Cell-Guided Pretraining for Scalable Spatial Transcriptomics Foundation Model (**bioRxiv 2025**) [[preprint](https://doi.org/10.1101/2025.07.04.663102)] [[code (project)](https://github.com/genbio-ai/ModelGenerator)] ![GitHub stars](https://img.shields.io/github/stars/genbio-ai/ModelGenerator.svg?logo=github&label=Stars)

- **[BioML-bench]** `[Agent]` `[Benchmark]` `[Evaluation & Measurement]` BioML-bench: Evaluation of AI Agents for End-to-End Biomedical ML (**bioRxiv 2025**) [[preprint](https://doi.org/10.1101/2025.09.01.673319)] [[code](https://github.com/science-machine/biomlbench)] ![GitHub stars](https://img.shields.io/github/stars/science-machine/biomlbench.svg?logo=github&label=Stars)

- **[EpiFoundation]** `[Foundation Model]` `[Representation Learning]` EpiFoundation: A Foundation Model for Single-Cell ATAC-seq via Peak-to-Gene Alignment (**bioRxiv 2025**) [[preprint](https://doi.org/10.1101/2025.02.05.636688)] [[code](https://github.com/UCSC-VLAA/EpiFoundation)] ![GitHub stars](https://img.shields.io/github/stars/UCSC-VLAA/EpiFoundation.svg?logo=github&label=Stars)

- **[RxRx3-core]** `[Morphology]` `[Perturbation]` `[Dataset]` `[Benchmark]` RxRx3-core: Benchmarking drug-target interactions in High-Content Microscopy (**arXiv 2025**) [[preprint](https://arxiv.org/abs/2503.20158)] [[code](https://github.com/recursionpharma/EFAAR_benchmarking)] ![GitHub stars](https://img.shields.io/github/stars/recursionpharma/EFAAR_benchmarking.svg?logo=github&label=Stars) [[dataset](https://huggingface.co/datasets/recursionpharma/rxrx3-core)]

- **[STODE]** `[Spatial]` `[Dynamics]` STODE: A Deep Generative Framework for Continuous Spatiotemporal Dynamics in Spatial Transcriptomics (**bioRxiv 2025**) [[preprint](https://doi.org/10.1101/2025.11.24.690134)] [[code](https://github.com/LzrRacer/STODE)] ![GitHub stars](https://img.shields.io/github/stars/LzrRacer/STODE.svg?logo=github&label=Stars)

- **[TissueCraftAI]** `[Spatial]` `[Morphology]` `[Multimodal]` Query-driven generative AI synthesizes multi-modal spatial omics from histology (**bioRxiv 2025**) [[preprint](https://doi.org/10.64898/2025.12.11.693669)]

- **[TissueNarrator]** `[Spatial]` `[Foundation Model]` `[Perturbation]` TissueNarrator: Generative Modeling of Spatial Transcriptomics with Large Language Models (**bioRxiv 2025**) [[preprint](https://doi.org/10.1101/2025.11.24.690325)] [[code](https://github.com/ma-compbio-lab/TissueNarrator)] ![GitHub stars](https://img.shields.io/github/stars/ma-compbio-lab/TissueNarrator.svg?logo=github&label=Stars)

- **[CASSIA]** `[Agent]` `[Tool]` CASSIA: a multi-agent large language model for automated and interpretable cell annotation (**Nature Communications 2025**) [[paper](https://doi.org/10.1038/s41467-025-67084-x)] [[preprint](https://doi.org/10.1101/2024.12.04.626476)] [[code](https://github.com/ElliotXie/CASSIA)] ![GitHub stars](https://img.shields.io/github/stars/ElliotXie/CASSIA.svg?logo=github&label=Stars)

- **[CP-POSH]** `[Morphology]` `[Perturbation]` `[Representation Learning]` A pooled Cell Painting CRISPR screening platform enables de novo inference of gene function by self-supervised deep learning (**Nature Communications 2025**) [[paper](https://doi.org/10.1038/s41467-025-66778-6)] [[preprint](https://doi.org/10.1101/2023.08.13.553051)] [[code](https://github.com/insitro/cp-posh)] ![GitHub stars](https://img.shields.io/github/stars/insitro/cp-posh.svg?logo=github&label=Stars) [[models](https://huggingface.co/insitro/cp-posh)] [[data](https://doi.org/10.5281/zenodo.17470307)]

- **[inspre]** `[Gene Regulation]` `[Perturbation]` Large-scale causal discovery using interventional data sheds light on gene network structure in k562 cells (**Nature Communications 2025**) [[paper](https://doi.org/10.1038/s41467-025-64353-7)] [[preprint](https://doi.org/10.1101/2023.10.13.562293)] [[code](https://github.com/brielin/inspre)] ![GitHub stars](https://img.shields.io/github/stars/brielin/inspre.svg?logo=github&label=Stars) [[data](https://doi.org/10.5281/zenodo.14501665)]

- **[MorphoGenie]** `[Morphology]` `[Representation Learning]` Generalizable morphological profiling of cells by interpretable unsupervised learning (**Nature Communications 2025**) [[paper](https://doi.org/10.1038/s41467-025-66267-w)] [[preprint](https://doi.org/10.1101/2024.09.24.614684)] [[code](https://github.com/rashmisrm/MorphoGenie)] ![GitHub stars](https://img.shields.io/github/stars/rashmisrm/MorphoGenie.svg?logo=github&label=Stars)

- **[scFM Biology Insights]** `[Foundation Model]` `[Benchmark]` `[Evaluation & Measurement]` Biology-driven insights into the power of single-cell foundation models (**Genome Biology 2025**) [[paper](https://doi.org/10.1186/s13059-025-03781-6)] [[code](https://github.com/wujialu/scFM-Bench)] ![GitHub stars](https://img.shields.io/github/stars/wujialu/scFM-Bench.svg?logo=github&label=Stars)

- **[scKGBERT]** `[Foundation Model]` `[Representation Learning]` scKGBERT: a knowledge-enhanced foundation model for single-cell transcriptomics (**Genome Biology 2025**) [[paper](https://doi.org/10.1186/s13059-025-03862-6)] [[preprint](https://doi.org/10.1101/2024.07.09.602633)] [[models](https://huggingface.co/catly/scKGBERT)] [[dataset](https://huggingface.co/datasets/catly/scKGBERT-41M)]

- **[SIDISH]** `[Perturbation]` `[Intervention Design]` `[Spatial]` SIDISH integrates single-cell and bulk transcriptomics to identify high-risk cells and guide precision therapeutics through in silico perturbation (**Nature Communications 2025**) [[paper](https://doi.org/10.1038/s41467-025-66162-4)] [[preprint](https://doi.org/10.21203/rs.3.rs-5921999/v1)] [[code](https://github.com/mcgilldinglab/SIDISH)] ![GitHub stars](https://img.shields.io/github/stars/mcgilldinglab/SIDISH.svg?logo=github&label=Stars)

- **[STORIES]** `[Spatial]` `[Dynamics]` STORIES: learning cell fate landscapes from spatial transcriptomics using optimal transport (**Nature Methods 2025**) [[paper](https://doi.org/10.1038/s41592-025-02855-4)] [[preprint](https://doi.org/10.1101/2024.07.26.605241)] [[code](https://github.com/cantinilab/stories)] ![GitHub stars](https://img.shields.io/github/stars/cantinilab/stories.svg?logo=github&label=Stars) [[reproducibility](https://github.com/cantinilab/stories_reproducibility)]

- **[CONCERT]** `[Spatial]` `[Perturbation]` `[Dynamics]` Generative modeling of spatially resolved perturbation responses with CONCERT (**bioRxiv 2025**) [[preprint](https://doi.org/10.1101/2025.11.08.686890)] [[code](https://github.com/mims-harvard/CONCERT)] ![GitHub stars](https://img.shields.io/github/stars/mims-harvard/CONCERT.svg?logo=github&label=Stars) [[project](https://zitniklab.hms.harvard.edu/projects/CONCERT/)]

- **[CIPHER]** `[Perturbation]` `[Gene Regulation]` `[Intervention Design]` Co-fluctuations of genes in single cells predict transcriptome-wide outcomes to perturbations (**bioRxiv 2025**) [[preprint](https://doi.org/10.1101/2025.06.27.661814)] [[code](https://github.com/GoyalLab/CIPHER)] ![GitHub stars](https://img.shields.io/github/stars/GoyalLab/CIPHER.svg?logo=github&label=Stars) [[project](https://goyallab.github.io/CIPHERWebsite/)] [[data](https://doi.org/10.5281/zenodo.21729034)] [[data](https://doi.org/10.5281/zenodo.21728754)]

- **[NetDes]** `[Gene Regulation]` `[Dynamics]` Building dynamical models of multi-step state transitions from single cell gene expression trajectories (**bioRxiv 2025**) [[preprint](https://doi.org/10.64898/2025.12.08.693064)] [[code](https://github.com/lusystemsbio/NetDes)] ![GitHub stars](https://img.shields.io/github/stars/lusystemsbio/NetDes.svg?logo=github&label=Stars) [[reproducibility](https://github.com/lusystemsbio/NetDesAnalysis)]

- **[scConcept]** `[Foundation Model]` `[Representation Learning]` `[Spatial]` scConcept: Contrastive pretraining for technology-agnostic single-cell representations beyond reconstruction (**bioRxiv 2025**) [[preprint](https://doi.org/10.1101/2025.10.14.682419)] [[code](https://github.com/theislab/scConcept)] ![GitHub stars](https://img.shields.io/github/stars/theislab/scConcept.svg?logo=github&label=Stars) [[documentation](https://scconcept.readthedocs.io)]

- **[scFM Cancer Outcomes]** `[Foundation Model]` `[Benchmark]` `[Evaluation & Measurement]` `[Representation Learning]` `[Agent]` Empirical Evaluation of Single-Cell Foundation Models for Predicting Cancer Outcomes (**bioRxiv 2025**) [[preprint](https://doi.org/10.1101/2025.10.31.685892)] [[code](https://github.com/marakeby/scfm-benchscope)] ![GitHub stars](https://img.shields.io/github/stars/marakeby/scfm-benchscope.svg?logo=github&label=Stars)

- **[scFME]** `[Benchmark]` `[Foundation Model]` `[Perturbation]` `[Evaluation & Measurement]` Single Cell Foundation Models Evaluation (scFME) for In-Silico Perturbation (**bioRxiv 2025**) [[preprint](https://doi.org/10.1101/2025.09.22.677811)]

- **[PEREGGRN]** `[Benchmark]` `[Perturbation]` `[Gene Regulation]` `[Evaluation & Measurement]` A comparison of computational methods for expression forecasting (**Genome Biology 2025**) [[paper](https://doi.org/10.1186/s13059-025-03840-y)] [[preprint](https://doi.org/10.1101/2023.07.28.551039)] [[code](https://github.com/ekernf01/perturbation_benchmarking)] ![GitHub stars](https://img.shields.io/github/stars/ekernf01/perturbation_benchmarking.svg?logo=github&label=Stars)

- **[PertEval-scFM]** `[Benchmark]` `[Foundation Model]` `[Perturbation]` `[Evaluation & Measurement]` PertEval-scFM: Benchmarking Single-Cell Foundation Models for Perturbation Effect Prediction (**ICML 2025**) [[paper](https://proceedings.mlr.press/v267/wenteler25a.html)] [[preprint](https://doi.org/10.1101/2024.10.02.616248)] [[code](https://github.com/aaronwtr/PertEval)] ![GitHub stars](https://img.shields.io/github/stars/aaronwtr/PertEval.svg?logo=github&label=Stars)

- **[BioDiscoveryAgent]** `[Agent]` `[Intervention Design]` `[Perturbation]` BioDiscoveryAgent: An AI Agent for Designing Genetic Perturbation Experiments (**ICLR 2025**) [[paper](https://proceedings.iclr.cc/paper_files/paper/2025/hash/4252dc94531833029000f85dc5fac792-Abstract-Conference.html)] [[preprint](https://arxiv.org/abs/2405.17631)] [[code](https://github.com/snap-stanford/BioDiscoveryAgent)] ![GitHub stars](https://img.shields.io/github/stars/snap-stanford/BioDiscoveryAgent.svg?logo=github&label=Stars)

- **[PerturbQA]** `[Benchmark]` `[Perturbation]` `[Agent]` Contextualizing biological perturbation experiments through language (**ICLR 2025**) [[paper](https://proceedings.iclr.cc/paper_files/paper/2025/file/b6e67ae290635d0874c4cb43ba2a2cfb-Paper-Conference.pdf)] [[preprint](https://arxiv.org/abs/2502.21290)] [[code](https://github.com/Genentech/PerturbQA)] ![GitHub stars](https://img.shields.io/github/stars/Genentech/PerturbQA.svg?logo=github&label=Stars)

- **[dbDiffusion]** `[Perturbation]` Predicting the unseen: A diffusion-based debiasing framework for transcriptional response prediction at single-cell resolution (**PNAS 2025**) [[paper](https://doi.org/10.1073/pnas.2525268122)] [[code](https://github.com/ergan-shang/dbDiffusion)] ![GitHub stars](https://img.shields.io/github/stars/ergan-shang/dbDiffusion.svg?logo=github&label=Stars)

- **[scCausalVI]** `[Perturbation]` `[Representation Learning]` scCausalVI disentangles single-cell perturbation responses with causality-aware generative model (**Cell Systems 2025**) [[paper](https://doi.org/10.1016/j.cels.2025.101443)] [[preprint](https://doi.org/10.1101/2025.02.02.636136)] [[code](https://github.com/ShaokunAn/scCausalVI)] ![GitHub stars](https://img.shields.io/github/stars/ShaokunAn/scCausalVI.svg?logo=github&label=Stars)

- **[CellCap]** `[Perturbation]` `[Representation Learning]` Explainable modeling of single-cell perturbation data using attention and sparse dictionary learning (**Cell Systems 2025**) [[paper](https://doi.org/10.1016/j.cels.2025.101245)] [[preprint](https://doi.org/10.1101/2024.03.14.585078)] [[code (project)](https://github.com/broadinstitute/CellCap)] ![GitHub stars](https://img.shields.io/github/stars/broadinstitute/CellCap.svg?logo=github&label=Stars)

- **[Meta Flow Matching]** `[Perturbation]` `[Dynamics]` Meta Flow Matching: Integrating Vector Fields on the Wasserstein Manifold (**ICLR 2025**) [[paper](https://proceedings.iclr.cc/paper_files/paper/2025/file/ebdb990471f653dffb425eff03c7c980-Paper-Conference.pdf)] [[preprint](https://arxiv.org/abs/2408.14608)] [[code](https://github.com/lazaratan/meta-flow-matching)] ![GitHub stars](https://img.shields.io/github/stars/lazaratan/meta-flow-matching.svg?logo=github&label=Stars)

- **[scFM Zero-Shot Evaluation]** `[Benchmark]` `[Evaluation & Measurement]` `[Foundation Model]` `[Representation Learning]` Zero-shot evaluation reveals limitations of single-cell foundation models (**Genome Biology 2025**) [[paper](https://doi.org/10.1186/s13059-025-03574-x)] [[preprint](https://doi.org/10.1101/2023.10.16.561085)] [[code](https://github.com/microsoft/zero-shot-scfoundation)] ![GitHub stars](https://img.shields.io/github/stars/microsoft/zero-shot-scfoundation.svg?logo=github&label=Stars)

- **[Novae]** `[Foundation Model]` `[Spatial]` `[Representation Learning]` Novae: a graph-based foundation model for spatial transcriptomics data (**Nature Methods 2025**) [[paper](https://www.nature.com/articles/s41592-025-02899-6)] [[preprint](https://doi.org/10.1101/2024.09.09.612009)] [[code](https://github.com/prism-oncology/novae)] ![GitHub stars](https://img.shields.io/github/stars/prism-oncology/novae.svg?logo=github&label=Stars)

- **[scooby]** `[Foundation Model]` `[Gene Regulation]` `[Multimodal]` scooby: modeling multimodal genomic profiles from DNA sequence at single-cell resolution (**Nature Methods 2025**) [[paper](https://www.nature.com/articles/s41592-025-02854-5)] [[preprint](https://doi.org/10.1101/2024.09.19.613754)] [[code (project)](https://github.com/gagneurlab/scooby)] ![GitHub stars](https://img.shields.io/github/stars/gagneurlab/scooby.svg?logo=github&label=Stars)

- **[ViTally Consistent]** `[Foundation Model]` `[Morphology]` `[Representation Learning]` ViTally Consistent: Scaling Biological Representation Learning for Cell Microscopy (**ICML 2025**) [[paper](https://proceedings.mlr.press/v267/kenyon-dean25a.html)] [[preprint](https://arxiv.org/abs/2411.02572)] [[code (project)](https://github.com/recursionpharma/maes_microscopy)] ![GitHub stars](https://img.shields.io/github/stars/recursionpharma/maes_microscopy.svg?logo=github&label=Stars)

- **[Cell-DINO]** `[Foundation Model]` `[Morphology]` `[Representation Learning]` Cell-DINO: Self-supervised image-based embeddings for cell fluorescent microscopy (**PLOS Computational Biology 2025**) [[paper](https://doi.org/10.1371/journal.pcbi.1013828)] [[code](https://github.com/facebookresearch/dinov2)] ![GitHub stars](https://img.shields.io/github/stars/facebookresearch/dinov2.svg?logo=github&label=Stars) [[Cell-DINO docs](https://github.com/facebookresearch/dinov2/blob/main/docs/README_CELL_DINO.md)]

- **[ChromFound]** `[Foundation Model]` `[Gene Regulation]` `[Representation Learning]` ChromFound: Towards A Universal Foundation Model for Single-Cell Chromatin Accessibility Data (**NeurIPS 2025**) [[paper](https://papers.nips.cc/paper_files/paper/2025/hash/6f4c216895c2c424ee328fcdde9cc314-Abstract-Conference.html)] [[preprint](https://arxiv.org/abs/2505.12638)] [[code](https://github.com/SAIS-LifeScience/ChromFound)] ![GitHub stars](https://img.shields.io/github/stars/SAIS-LifeScience/ChromFound.svg?logo=github&label=Stars)

- **[GHIST]** `[Spatial]` `[Morphology]` `[Multimodal]` Spatial gene expression at single-cell resolution from histology using deep learning with GHIST (**Nature Methods 2025**) [[paper](https://www.nature.com/articles/s41592-025-02795-z)] [[preprint](https://doi.org/10.1101/2024.07.02.601790)] [[code](https://github.com/SydneyBioX/GHIST)] ![GitHub stars](https://img.shields.io/github/stars/SydneyBioX/GHIST.svg?logo=github&label=Stars)

- **[GigaTIME]** `[Spatial]` `[Protein]` `[Morphology]` `[Multimodal]` Multimodal AI generates virtual population for tumor microenvironment modeling (**Cell 2025**) [[paper](https://doi.org/10.1016/j.cell.2025.11.016)] [[code](https://github.com/prov-gigatime/GigaTIME)] ![GitHub stars](https://img.shields.io/github/stars/prov-gigatime/GigaTIME.svg?logo=github&label=Stars)

- **[PUPS]** `[Protein]` `[Morphology]` `[Multimodal]` Prediction of protein subcellular localization in single cells (**Nature Methods 2025**) [[paper](https://www.nature.com/articles/s41592-025-02696-1)] [[preprint](https://doi.org/10.1101/2024.07.25.605178)] [[code (project)](https://github.com/uhlerlab/PUPS)] ![GitHub stars](https://img.shields.io/github/stars/uhlerlab/PUPS.svg?logo=github&label=Stars)

- **[KRONOS]** `[Foundation Model]` `[Spatial]` `[Protein]` `[Representation Learning]` A Foundation Model for Spatial Proteomics (**arXiv 2025**) [[preprint](https://arxiv.org/abs/2506.03373)] [[code](https://github.com/mahmoodlab/KRONOS)] ![GitHub stars](https://img.shields.io/github/stars/mahmoodlab/KRONOS.svg?logo=github&label=Stars)

- **[PerTurboAgent]** `[Agent]` `[Perturbation]` `[Intervention Design]` PerTurboAgent: An LLM-based Agent for Designing Iterative Perturb-Seq Experiments (**MLCB 2025**) [[paper](https://proceedings.mlr.press/v311/hao25b.html)] [[preprint](https://doi.org/10.1101/2025.05.25.656020)]

- **[CellVerse]** `[Agent]` `[Benchmark]` `[Evaluation & Measurement]` CellVerse: Do Large Language Models Really Understand Cell Biology? (**NeurIPS 2025**) [[paper](https://neurips.cc/virtual/2025/poster/121757)] [[preprint](https://arxiv.org/abs/2505.07865)]

- **[Virtual Lab]** `[Agent]` `[Protein]` `[Related]` The Virtual Lab of AI agents designs new SARS-CoV-2 nanobodies (**Nature 2025**) [[paper](https://www.nature.com/articles/s41586-025-09442-9)] [[preprint](https://doi.org/10.1101/2024.11.11.623004)] [[code](https://github.com/zou-group/virtual-lab)] ![GitHub stars](https://img.shields.io/github/stars/zou-group/virtual-lab.svg?logo=github&label=Stars)

- **[LLMs Meet Virtual Cell]** `[Review]` `[Agent]` `[Virtual Cell]` Large Language Models Meet Virtual Cell: A Survey (**arXiv 2025**) [[preprint](https://arxiv.org/abs/2510.07706)]

- **[Human Cytokine Dictionary]** `[Dataset]` `[Perturbation]` A single-cell cytokine dictionary of human peripheral blood (**bioRxiv 2025**) [[preprint](https://doi.org/10.64898/2025.12.12.693897)] [[Parse 10M PBMC dataset](https://www.parsebiosciences.com/datasets/10-million-human-pbmcs-in-a-single-experiment/)]

- **[Open Problems]** `[Benchmark]` `[Evaluation & Measurement]` `[Tool]` Defining and benchmarking open problems in single-cell analysis (**Nature Biotechnology 2025**) [[paper](https://www.nature.com/articles/s41587-025-02694-w)] [[code (project)](https://github.com/openproblems-bio/openproblems)] ![GitHub stars](https://img.shields.io/github/stars/openproblems-bio/openproblems.svg?logo=github&label=Stars) [[platform](https://openproblems.bio/)]

- **[CRISP]** `[Foundation Model]` `[Perturbation]` Predicting drug responses of unseen cell types through transfer learning with foundation models (**Nature Computational Science 2025**) [[paper](https://doi.org/10.1038/s43588-025-00887-6)] [[code](https://github.com/ml4bio/CRISP)] ![GitHub stars](https://img.shields.io/github/stars/ml4bio/CRISP.svg?logo=github&label=Stars)

- **[PDGrapher]** `[Perturbation]` `[Intervention Design]` `[Gene Regulation]` `[Representation Learning]` Combinatorial prediction of therapeutic perturbations using causally inspired neural networks (**Nature Biomedical Engineering 2025**) [[paper](https://doi.org/10.1038/s41551-025-01481-x)] [[preprint](https://www.biorxiv.org/content/10.1101/2024.01.03.573985v5)] [[code](https://github.com/mims-harvard/PDGrapher)] ![GitHub stars](https://img.shields.io/github/stars/mims-harvard/PDGrapher.svg?logo=github&label=Stars) [[project](https://zitniklab.hms.harvard.edu/projects/PDGrapher/)]

- **[PAIRING]** `[Perturbation]` `[Intervention Design]` `[Representation Learning]` Identifying an optimal perturbation to induce a desired cell state by generative deep learning (**Cell Systems 2025**) [[paper](https://doi.org/10.1016/j.cels.2025.101405)] [[code](https://doi.org/10.5281/zenodo.15848686)]

- **[ARC]** `[Intervention Design]` `[Gene Regulation]` `[Dynamics]` `[Related]` Reverse control of biological networks to restore phenotype landscapes (**Science Advances 2025**) [[paper](https://doi.org/10.1126/sciadv.adw3995)] [[code](https://github.com/Insoo-Jung/Phenotype-Landscape-Reversion)] ![GitHub stars](https://img.shields.io/github/stars/Insoo-Jung/Phenotype-Landscape-Reversion.svg?logo=github&label=Stars) [[software archive](https://doi.org/10.5281/zenodo.15532673)]

- **[PerturbNet]** `[Perturbation]` `[Intervention Design]` `[Representation Learning]` PerturbNet predicts single-cell responses to unseen chemical and genetic perturbations (**Molecular Systems Biology 2025**) [[paper](https://doi.org/10.1038/s44320-025-00131-3)] [[preprint](https://doi.org/10.1101/2022.07.20.500854)] [[code](https://github.com/welch-lab/PerturbNet)] ![GitHub stars](https://img.shields.io/github/stars/welch-lab/PerturbNet.svg?logo=github&label=Stars)

- **[GeneJEPA]** `[JEPA]` `[World Model]` `[Foundation Model]` `[Representation Learning]` `[Perturbation]` GeneJEPA: A Predictive World Model of the Transcriptome (**bioRxiv 2025**) [[preprint](https://doi.org/10.1101/2025.10.14.682378)] [[code](https://github.com/BiostateAI/GeneJEPA)] ![GitHub stars](https://img.shields.io/github/stars/BiostateAI/GeneJEPA.svg?logo=github&label=Stars)

- **[STELLA]** `[Agent]` `[Multimodal]` `[Related]` STELLA: Self-Evolving LLM Agent for Biomedical Research (**bioRxiv 2025**) [[preprint](https://doi.org/10.1101/2025.07.01.662467)] [[code](https://github.com/zaixizhang/STELLA)] ![GitHub stars](https://img.shields.io/github/stars/zaixizhang/STELLA.svg?logo=github&label=Stars)

- **[scPRINT-2]** `[Foundation Model]` `[Representation Learning]` `[Perturbation]` `[Gene Regulation]` `[Benchmark]` scPRINT-2: Towards the Next Generation of Cell Foundation Models and Benchmarks (**bioRxiv 2025**) [[preprint](https://doi.org/10.64898/2025.12.11.693702)] [[code](https://github.com/cantinilab/scPRINT-2)] ![GitHub stars](https://img.shields.io/github/stars/cantinilab/scPRINT-2.svg?logo=github&label=Stars)

- **[Pertpy]** `[Perturbation]` `[Tool]` Pertpy: an End-to-end Framework for Perturbation Analysis (**Nature Methods 2025**) [[paper](https://www.nature.com/articles/s41592-025-02909-7)] [[code](https://github.com/scverse/pertpy)] ![GitHub stars](https://img.shields.io/github/stars/scverse/pertpy.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/scverse/pertpy)]

- **[scPerturBench (Nat Methods)]** `[Benchmark]` `[Perturbation]` `[Foundation Model]` Benchmarking Algorithms for Generalizable Single-Cell Perturbation Response Prediction (**Nature Methods 2025**) [[paper](https://www.nature.com/articles/s41592-025-02980-0)] [[code](https://github.com/bm2-lab/scPerturBench/)] ![GitHub stars](https://img.shields.io/github/stars/bm2-lab/scPerturBench.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/bm2-lab/scPerturBench)]

- **[DeepSpot2Cell]** `[Spatial]` `[Morphology]` `[Multimodal]` DeepSpot2Cell: Predicting Virtual Single-Cell Spatial Transcriptomics from H&E images using Spot-Level Supervision (**NeurIPS 2025**) [[paper](https://openreview.net/forum?id=ofCkwXQKaz)] [[code](https://github.com/ratschlab/DeepSpot2Cell)] ![GitHub stars](https://img.shields.io/github/stars/ratschlab/DeepSpot2Cell.svg?logo=github&label=Stars)

- **[Scouter]** `[Perturbation]` Scouter predicts transcriptional responses to genetic perturbations with large language model embeddings (**Nature Computational Science 2025**) [[paper](https://www.nature.com/articles/s43588-025-00912-8)] [[code](https://github.com/PancakeZoy/scouter)] ![GitHub stars](https://img.shields.io/github/stars/PancakeZoy/scouter.svg?logo=github&label=Stars) [[reproduce](https://github.com/PancakeZoy/scouter_misc)]

- **[GPerturb]** `[Perturbation]` GPerturb: Gaussian process modelling of single-cell perturbation data (**Nature Communications 2025**) [[paper](https://www.nature.com/articles/s41467-025-61165-7)] [[code](https://github.com/hwxing3259/GPerturb)] ![GitHub stars](https://img.shields.io/github/stars/hwxing3259/GPerturb.svg?logo=github&label=Stars)

- **[Squidiff]** `[Perturbation]` `[Dynamics]` Squidiff: Predicting Cellular Development and Responses to Perturbations using a Diffusion Model (**Nature Methods 2025**) [[paper](https://www.nature.com/articles/s41592-025-02877-y)] [[code](https://github.com/siyuh/Squidiff)] ![GitHub stars](https://img.shields.io/github/stars/siyuh/Squidiff.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/siyuh/Squidiff)]

- **[Nicheformer]** `[Foundation Model]` `[Spatial]` `[Representation Learning]` Nicheformer: A Foundation Model for Single-Cell and Spatial Omics (**Nature Methods 2025**) [[paper](https://doi.org/10.1038/s41592-025-02814-z)] [[code](https://github.com/theislab/nicheformer)] ![GitHub stars](https://img.shields.io/github/stars/theislab/nicheformer.svg?logo=github&label=Stars) [[中文解读](https://mp.weixin.qq.com/s/dCOncaXH2O1ArVxYiI4tjA)] [[ask deepwiki](https://deepwiki.com/theislab/nicheformer)]

- **[NicheCompass]** `[Spatial]` `[Gene Regulation]` `[Representation Learning]` Quantitative characterization of cell niches in spatially resolved omics data (**Nature Genetics 2025**) [[paper](https://www.nature.com/articles/s41588-025-02120-6)] [[code](https://github.com/Lotfollahi-lab/nichecompass)] ![GitHub stars](https://img.shields.io/github/stars/Lotfollahi-lab/nichecompass.svg?logo=github&label=Stars)

- **[STAMP]** `[Dataset]` `[Multimodal]` `[Protein]` `[Morphology]` STAMP: Single-cell transcriptomics analysis and multimodal profiling through imaging (**Cell 2025**) [[paper](https://doi.org/10.1016/j.cell.2025.05.027)] [[code](https://github.com/Single-Cell-Genomics-Group-CNAG-CRG/STAMP)] ![GitHub stars](https://img.shields.io/github/stars/Single-Cell-Genomics-Group-CNAG-CRG/STAMP.svg?logo=github&label=Stars)

- **[Perturb-FISH]** `[Perturbation]` `[Spatial]` `[Dataset]` Simultaneous CRISPR screening and spatial transcriptomics reveal intracellular, intercellular, and functional transcriptional circuits (**Cell 2025**) [[paper](https://doi.org/10.1016/j.cell.2025.02.012)] [[code](https://github.com/lbinan/Perturb-FISH)] ![GitHub stars](https://img.shields.io/github/stars/lbinan/Perturb-FISH.svg?logo=github&label=Stars)

- **[ADLF]** `[Perturbation]` `[Intervention Design]` Active Learning Framework Leveraging Transcriptomics Identifies Modulators of Disease Phenotypes (**Science 2025**) [[paper](https://doi.org/10.1126/science.adi8577)] [[code](https://github.com/Cellarity/drugreflector)] ![GitHub stars](https://img.shields.io/github/stars/Cellarity/drugreflector.svg?logo=github&label=Stars) [[software archive](https://doi.org/10.5281/zenodo.16921928)]

- **[Tahoe-x1]** `[Foundation Model]` `[Perturbation]` `[Representation Learning]` Tahoe-x1: Scaling Perturbation-Trained Single-Cell Foundation Models to 3 Billion Parameters (**bioRxiv 2025**) [[preprint](https://doi.org/10.1101/2025.10.23.683759)] [[code](https://github.com/tahoebio/tahoe-x1)] ![GitHub stars](https://img.shields.io/github/stars/tahoebio/tahoe-x1.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/tahoebio/tahoe-x1)] [[hugging face files](https://huggingface.co/tahoebio/Tahoe-x1/tree/main)]

- **[LPM]** `[Foundation Model]` `[Perturbation]` `[Multimodal]` In Silico Biological Discovery with Large Perturbation Models (**Nature Computational Science 2025**) [[paper](https://doi.org/10.1038/s43588-025-00870-1)] [[code](https://github.com/perturblib/perturblib)] ![GitHub stars](https://img.shields.io/github/stars/perturblib/perturblib.svg?logo=github&label=Stars) [[中文解读](https://mp.weixin.qq.com/s/i_UllqEDVwPQnw-X7dR2BQ)] [[ask deepwiki](https://deepwiki.com/perturblib/perturblib)]

- **[CellNavi]** `[Perturbation]` `[Intervention Design]` `[Gene Regulation]` CellNavi Predicts Genes Directing Cellular Transitions by Learning a Gene Graph-Enhanced Cell State Manifold (**Nature Cell Biology 2025**) [[paper](https://doi.org/10.1038/s41556-025-01755-1)] [[code](https://github.com/DLS5-Omics/CellNavi)] ![GitHub stars](https://img.shields.io/github/stars/DLS5-Omics/CellNavi.svg?logo=github&label=Stars) [[中文解读](https://mp.weixin.qq.com/s/RqLpybJxpHz-8epY7IXA3w)] [[ask deepwiki](https://deepwiki.com/DLS5-Omics/CellNavi)]

- **[EpiAgent]** `[Foundation Model]` `[Representation Learning]` `[Gene Regulation]` EpiAgent: Foundation Model for Single-Cell Epigenomics (**Nature Methods 2025**) [[paper](https://doi.org/10.1038/s41592-025-02822-z)] [[code](https://github.com/xy-chen16/EpiAgent)] ![GitHub stars](https://img.shields.io/github/stars/xy-chen16/EpiAgent.svg?logo=github&label=Stars) [[中文解读](https://mp.weixin.qq.com/s/Zuguvzdvx6YOIPT8O889NQ)] [[ask deepwiki](https://deepwiki.com/xy-chen16/EpiAgent)]

- **[CellWhisperer]** `[Foundation Model]` `[Multimodal]` `[Representation Learning]` `[Tool]` Multimodal learning enables chat-based exploration of single-cell data (**Nature Biotechnology 2025**) [[paper](https://www.nature.com/articles/s41587-025-02857-9)] [[code](https://github.com/epigen/CellWhisperer)] ![GitHub stars](https://img.shields.io/github/stars/epigen/CellWhisperer.svg?logo=github&label=Stars)

- **[CRISPR-GPT]** `[Agent]` `[Perturbation]` `[Intervention Design]` `[Tool]` CRISPR-GPT for Agentic Automation of Gene-Editing Experiments (**Nature Biomedical Engineering 2025**) [[paper](https://doi.org/10.1038/s41551-025-01463-z)] [[code](https://github.com/cong-lab/crispr-gpt-pub)] ![GitHub stars](https://img.shields.io/github/stars/cong-lab/crispr-gpt-pub.svg?logo=github&label=Stars) [[中文解读](https://mp.weixin.qq.com/s/KuKndV469cvTczi9CePcqQ)] [[ask deepwiki](https://deepwiki.com/cong-lab/crispr-gpt-pub)]

- **[Systema]** `[Benchmark]` `[Perturbation]` `[Evaluation & Measurement]` Systema: A Framework for Evaluating Genetic Perturbation Response Prediction Beyond Systematic Variation (**Nature Biotechnology 2025**) [[paper](https://doi.org/10.1038/s41587-025-02777-8)] [[code](https://github.com/mlbio-epfl/systema)] ![GitHub stars](https://img.shields.io/github/stars/mlbio-epfl/systema.svg?logo=github&label=Stars) [[中文解读](https://mp.weixin.qq.com/s/QIhPbz034nwCPRBvd0P_tQ)] [[ask deepwiki](https://deepwiki.com/mlbio-epfl/systema)]

- **[IMPA]** `[Perturbation]` `[Morphology]` Predicting cell morphological responses to perturbations using generative modeling (**Nature Communications 2025**) [[paper](https://www.nature.com/articles/s41467-024-55707-8)] [[code](https://github.com/theislab/IMPA)] ![GitHub stars](https://img.shields.io/github/stars/theislab/IMPA.svg?logo=github&label=Stars)

- **[PhenoProfiler]** `[Morphology]` `[Representation Learning]` PhenoProfiler: advancing phenotypic learning for image-based drug discovery (**Nature Communications 2025**) [[paper](https://www.nature.com/articles/s41467-025-67479-w)] [[code](https://github.com/QSong-github/PhenoProfiler)] ![GitHub stars](https://img.shields.io/github/stars/QSong-github/PhenoProfiler.svg?logo=github&label=Stars) [[webserver](https://phenoprofiler.org/)] [[ask deepwiki](https://deepwiki.com/QSong-github/PhenoProfiler)]

- **[PERISCOPE]** `[Morphology]` `[Perturbation]` `[Dataset]` A genome-wide atlas of human cell morphology (**Nature Methods 2025**) [[paper](https://www.nature.com/articles/s41592-024-02537-7)] [[code](https://github.com/broadinstitute/2022_PERISCOPE)] ![GitHub stars](https://img.shields.io/github/stars/broadinstitute/2022_PERISCOPE.svg?logo=github&label=Stars) [[dataset](https://registry.opendata.aws/cellpainting-gallery/)]

- **[Morph Map]** `[Morphology]` `[Perturbation]` `[Dataset]` Morphological map of under- and overexpression of genes in human cells (**Nature Methods 2025**) [[paper](https://www.nature.com/articles/s41592-025-02753-9)] [[code](https://github.com/jump-cellpainting/2025_Chandrasekaran_NatureMethods_Morphmap)] ![GitHub stars](https://img.shields.io/github/stars/jump-cellpainting/2025_Chandrasekaran_NatureMethods_Morphmap.svg?logo=github&label=Stars) [[dataset](https://github.com/jump-cellpainting/2025_Chandrasekaran_NatureMethods_Morphmap/blob/main/README.md)]

- **[MorphDiff]** `[Perturbation]` `[Morphology]` `[Multimodal]` Prediction of Cellular Morphology Changes under Perturbations with a Transcriptome-Guided Diffusion Model (**Nature Communications 2025**) [[paper](https://www.nature.com/articles/s41467-025-63478-z)] [[code](https://github.com/biomap-research/MorphDiff)] ![GitHub stars](https://img.shields.io/github/stars/biomap-research/MorphDiff.svg?logo=github&label=Stars) [[中文解读](https://mp.weixin.qq.com/s/f_4Q0DEuy3K4sy_jsYhabQ)] [[ask deepwiki](https://deepwiki.com/biomap-research/MorphDiff)]

- **[rBio-1]** `[Agent]` `[World Model]` `[Perturbation]` rBio1-Training Scientific Reasoning LLMs with Biological World Models as Soft Verifiers (**bioRxiv 2025**) [[preprint](https://doi.org/10.1101/2025.08.18.670981)] [[code](https://github.com/czi-ai/rbio)] ![GitHub stars](https://img.shields.io/github/stars/czi-ai/rbio.svg?logo=github&label=Stars) [[中文解读](https://mp.weixin.qq.com/s/QPS1L1MRQr9-F8u8fZsNWw)] [[ask deepwiki](https://deepwiki.com/czi-ai/rbio)]

- **[Scvi-hub]** `[Tool]` `[Dataset]` Scvi-hub: An Actionable Repository for Model-Driven Single-Cell Analysis (**Nature Methods 2025**) [[paper](https://doi.org/10.1038/s41592-025-02799-9)] [[code](https://github.com/YosefLab/scvi-hub-reproducibility)] ![GitHub stars](https://img.shields.io/github/stars/YosefLab/scvi-hub-reproducibility.svg?logo=github&label=Stars) [[中文解读](https://mp.weixin.qq.com/s/VzGqZAUmpC4z4rq_laK8KQ)] [[ask deepwiki](https://deepwiki.com/YosefLab/scvi-hub-reproducibility)]

- **[GraphVelo]** `[Dynamics]` `[Multimodal]` `[Gene Regulation]` GraphVelo Allows for Accurate Inference of Multimodal Velocities and Molecular Mechanisms for Single Cells (**Nature Communications 2025**) [[paper](https://www.nature.com/articles/s41467-025-62784-w)] [[code](https://github.com/xing-lab-pitt/GraphVelo)] ![GitHub stars](https://img.shields.io/github/stars/xing-lab-pitt/GraphVelo.svg?logo=github&label=Stars) [[中文解读](https://mp.weixin.qq.com/s/zhZOzhhPiYYBYwfAipM_-Q)] [[ask deepwiki](https://deepwiki.com/xing-lab-pitt/GraphVelo)]

- **[Stereo-Cell]** `[Spatial]` `[Dataset]` `[Multimodal]` Stereo-Cell: Spatial Enhanced-Resolution Single-Cell Sequencing with High-Density DNA Nanoball-Patterned Arrays (**Science 2025**) [[paper](https://doi.org/10.1126/science.adr0475)] [[code](https://github.com/haoshijie13/Stereo-cell-paper-code)] ![GitHub stars](https://img.shields.io/github/stars/haoshijie13/Stereo-cell-paper-code.svg?logo=github&label=Stars) [[中文解读](https://mp.weixin.qq.com/s/vlzSO2QTsAm3QIIdpp4wXQ)] [[ask deepwiki](https://deepwiki.com/haoshijie13/Stereo-cell-paper-code)]

- **[SToFM]** `[Spatial]` `[Foundation Model]` `[Representation Learning]` SToFM: A Multi-scale Foundation Model for Spatial Transcriptomics (**ICML 2025**) [[paper](https://openreview.net/forum?id=PQx66EJUu0)] [[code](https://github.com/PharMolix/SToFM)] ![GitHub stars](https://img.shields.io/github/stars/PharMolix/SToFM.svg?logo=github&label=Stars) [[中文解读](https://mp.weixin.qq.com/s/BevOy589OoJ6qnKt_wG3sg)] [[ask deepwiki](https://deepwiki.com/PharMolix/SToFM)]

- **[NicheFlow]** `[Spatial]` `[Dynamics]` Modeling Microenvironment Trajectories on Spatial Transcriptomics with NicheFlow (**NeurIPS 2025**) [[paper](https://openreview.net/forum?id=5ofJyjgrth)] [[code](https://github.com/kristiyansakalyan/nicheflow)] ![GitHub stars](https://img.shields.io/github/stars/kristiyansakalyan/nicheflow.svg?logo=github&label=Stars)

- **[scGPT-spatial]** `[Foundation Model]` `[Spatial]` `[Representation Learning]` scGPT-spatial: Continual Pretraining of Single-Cell Foundation Model for Spatial Transcriptomics (**bioRxiv 2025**) [[preprint](https://doi.org/10.1101/2025.02.05.636714)] [[code](https://github.com/bowang-lab/scGPT-spatial)] ![GitHub stars](https://img.shields.io/github/stars/bowang-lab/scGPT-spatial.svg?logo=github&label=Stars)

- **[SpatialAgent]** `[Agent]` `[Spatial]` `[Multimodal]` `[Tool]` SpatialAgent: An Autonomous AI Agent for Spatial Biology (**bioRxiv 2025**) [[preprint](https://doi.org/10.1101/2025.04.03.646459)] [[code](https://github.com/Genentech/SpatialAgent)] ![GitHub stars](https://img.shields.io/github/stars/Genentech/SpatialAgent.svg?logo=github&label=Stars) [[中文解读](https://mp.weixin.qq.com/s/uoJ3RGxR2fa5Wy3gUcjeLQ)] [[ask deepwiki](https://deepwiki.com/Genentech/SpatialAgent)]

- **[CellFlux]** `[Perturbation]` `[Morphology]` CellFlux: Simulating Cellular Morphology Changes via Flow Matching (**ICML 2025**) [[paper](https://openreview.net/forum?id=3NLNmdheIi)] [[code](https://github.com/yuhui-zh15/CellFlux)] ![GitHub stars](https://img.shields.io/github/stars/yuhui-zh15/CellFlux.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/yuhui-zh15/CellFlux)]

- **[CellCLIP]** `[Morphology]` `[Perturbation]` `[Multimodal]` `[Representation Learning]` CellCLIP: Learning Perturbation Effects in Cell Painting via Text-Guided Contrastive Learning (**NeurIPS 2025**) [[paper](https://papers.nips.cc/paper_files/paper/2025/hash/b4689a8e6ac04c0919f7162365f1248d-Abstract-Conference.html)] [[code](https://github.com/suinleelab/CellCLIP)] ![GitHub stars](https://img.shields.io/github/stars/suinleelab/CellCLIP.svg?logo=github&label=Stars)

- **[CELTIC]** `[Morphology]` `[Protein]` Cell context-dependent in silico organelle localization in label-free microscopy images (**Nature Methods 2025**) [[paper](https://www.nature.com/articles/s41592-025-02960-4)] [[code](https://github.com/zaritskylab/CELTIC)] ![GitHub stars](https://img.shields.io/github/stars/zaritskylab/CELTIC.svg?logo=github&label=Stars)

- **[MorphoDiff]** `[Perturbation]` `[Morphology]` MorphoDiff: Cellular Morphology Painting with Diffusion Models (**ICLR 2025**) [[paper](https://openreview.net/forum?id=PstM8YfhvI)] [[preprint](https://doi.org/10.1101/2024.12.19.629451)] [[code](https://github.com/bowang-lab/MorphoDiff)] ![GitHub stars](https://img.shields.io/github/stars/bowang-lab/MorphoDiff.svg?logo=github&label=Stars)

- **[PRESCRIBE]** `[Perturbation]` PRESCRIBE: Predicting Single-Cell Responses with Bayesian Estimation (**NeurIPS 2025**) [[paper](https://openreview.net/forum?id=A5O41ntKjk)] [[code](https://github.com/Bonniebeibei/PRESCRIBE)] ![GitHub stars](https://img.shields.io/github/stars/Bonniebeibei/PRESCRIBE.svg?logo=github&label=Stars)

- **[GDE]** `[Representation Learning]` `[Morphology]` `[Related]` Generative Distribution Embeddings: Lifting Autoencoders to the Space of Distributions for Multiscale Representation Learning (**NeurIPS 2025**) [[paper](https://openreview.net/forum?id=ERQRSnqLRb)] [[preprint](https://arxiv.org/abs/2505.18150)] [[code](https://github.com/njwfish/DistributionEmbeddings)] ![GitHub stars](https://img.shields.io/github/stars/njwfish/DistributionEmbeddings.svg?logo=github&label=Stars)

- **[CellPB]** `[Benchmark]` `[Perturbation]` Benchmarking AI Models for in Silico Gene Perturbation of Cells (**bioRxiv 2025**) [[preprint](https://doi.org/10.1101/2024.12.20.629581)] [[code](https://github.com/Chen-Li-17/CellPB)] ![GitHub stars](https://img.shields.io/github/stars/Chen-Li-17/CellPB.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/Chen-Li-17/CellPB)]

- **[PerturBench]** `[Benchmark]` `[Perturbation]` `[Tool]` Benchmarking Machine Learning Models for Cellular Perturbation Analysis (**NeurIPS 2025**) [[paper](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8aee537279a66ced96319dfca3c00002-Abstract-Datasets_and_Benchmarks_Track.html)] [[code](https://github.com/altoslabs/perturbench)] ![GitHub stars](https://img.shields.io/github/stars/altoslabs/perturbench.svg?logo=github&label=Stars)

- **[CellForge]** `[Agent]` `[Virtual Cell]` `[Perturbation]` AI Scientists for Building Virtual-Cell Models (**arXiv 2025**) [[preprint](https://arxiv.org/abs/2508.02276)] [[code](https://github.com/gersteinlab/CellForge)] ![GitHub stars](https://img.shields.io/github/stars/gersteinlab/CellForge.svg?logo=github&label=Stars) [[中文解读](https://mp.weixin.qq.com/s/kX43st2-SYRgxP57_xOoWw)] [[ask deepwiki](https://deepwiki.com/gersteinlab/CellForge)] [[Research Square](https://doi.org/10.21203/rs.3.rs-10954762/v1)]

- **[Cradle-VAE]** `[Perturbation]` `[Representation Learning]` Cradle-VAE: Enhancing Single-Cell Gene Perturbation Modeling with Counterfactual Reasoning-based Artifact Disentanglement (**AAAI 2025**) [[paper](https://ojs.aaai.org/index.php/AAAI/article/view/33695)] [[code](https://github.com/dmis-lab/CRADLE-VAE)] ![GitHub stars](https://img.shields.io/github/stars/dmis-lab/CRADLE-VAE.svg?logo=github&label=Stars)

- **[XTransferCDR]** `[Perturbation]` `[Representation Learning]` Learning Cross-Domain Representations for Transferable Drug Perturbations on Single-Cell Transcriptional Responses (**AAAI 2025**) [[paper](https://ojs.aaai.org/index.php/AAAI/article/view/34073)] [[code](https://github.com/hliulab/XTransferCDR)] ![GitHub stars](https://img.shields.io/github/stars/hliulab/XTransferCDR.svg?logo=github&label=Stars)

- **[Linear Perturbation Baselines]** `[Benchmark]` `[Perturbation]` `[Foundation Model]` `[Evaluation & Measurement]` Deep-Learning-Based Gene Perturbation Effect Prediction Does Not Yet Outperform Simple Linear Baselines (**Nature Methods 2025**) [[paper](https://doi.org/10.1038/s41592-025-02772-6)] [[code](https://github.com/const-ae/linear_perturbation_prediction-Paper)] ![GitHub stars](https://img.shields.io/github/stars/const-ae/linear_perturbation_prediction-Paper.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/const-ae/linear_perturbation_prediction-Paper)]

- **[Drifting Islands]** `[Benchmark]` `[Representation Learning]` `[Evaluation & Measurement]` Limitations of Cell Embedding Metrics Assessed Using Drifting Islands (**Nature Biotechnology 2025**) [[paper](https://doi.org/10.1038/s41587-025-02702-z)] [[code](https://github.com/Genentech/Islander)] ![GitHub stars](https://img.shields.io/github/stars/Genentech/Islander.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/Genentech/Islander)]

- **[GeneAgent]** `[Agent]` `[Gene Regulation]` `[Tool]` GeneAgent: Self-Verification Language Agent for Gene-Set Analysis Using Domain Databases (**Nature Methods 2025**) [[paper](https://doi.org/10.1038/s41592-025-02748-6)] [[code](https://github.com/ncbi-nlp/GeneAgent)] ![GitHub stars](https://img.shields.io/github/stars/ncbi-nlp/GeneAgent.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/ncbi-nlp/GeneAgent)]

- **[Cell Behavior Grammar]** `[Virtual Cell]` `[Review]` `[Tool]` `[Dynamics]` Human Interpretable Grammar Encodes Multicellular Systems Biology Models to Democratize Virtual Cell Laboratories (**Cell 2025**) [[paper](https://doi.org/10.1016/j.cell.2025.06.048)] [[code](https://github.com/physicell-models/grammar_samples)] ![GitHub stars](https://img.shields.io/github/stars/physicell-models/grammar_samples.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/PhysiCell-Models/grammar_samples)]

- **[GREmLN]** `[Foundation Model]` `[Gene Regulation]` `[Representation Learning]` GREmLN: A Cellular Graph Structure Aware Transcriptomics Foundation Model (**bioRxiv 2025**) [[preprint](https://doi.org/10.1101/2025.07.03.663009)] [[code](https://github.com/czi-ai/GREmLN)] ![GitHub stars](https://img.shields.io/github/stars/czi-ai/GREmLN.svg?logo=github&label=Stars) [[中文解读](https://mp.weixin.qq.com/s/YlgiFnb-6MmhAcE5qZAwKA)] [[ask deepwiki](https://deepwiki.com/czi-ai/GREmLN)]

- **[CausCell]** `[Perturbation]` `[Representation Learning]` `[Dynamics]` Causal Disentanglement for Single-Cell Representations and Controllable Counterfactual Generation (**Nature Communications 2025**) [[paper](https://doi.org/10.1038/s41467-025-62008-1)] [[code](https://github.com/bm2-lab/CausCell)] ![GitHub stars](https://img.shields.io/github/stars/bm2-lab/CausCell.svg?logo=github&label=Stars) [[中文解读](https://mp.weixin.qq.com/s/N8nG9g3ur99zbcXhHC2xAQ)] [[ask deepwiki](https://deepwiki.com/bm2-lab/CausCell)]

- **[CLIP^n]** `[Morphology]` `[Perturbation]` `[Representation Learning]` Transitive Prediction of Small-Molecule Function through Alignment of High-Content Screening Resources (**Nature Biotechnology 2025**) [[paper](https://doi.org/10.1038/s41587-025-02729-2)] [[code](https://github.com/AltschulerWu-Lab/CLIPn)] ![GitHub stars](https://img.shields.io/github/stars/AltschulerWu-Lab/CLIPn.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/AltschulerWu-Lab/CLIPn)]

- **[DrugPT]** `[Perturbation]` `[Multimodal]` DrugPT: A Flexible Framework for Integrating Gene and Chemical Representations in Perturbation Modeling (**bioRxiv 2025**) [[preprint](https://doi.org/10.1101/2025.07.25.665130)]

- **[OmniPert]** `[Foundation Model]` `[Perturbation]` OmniPert: A Deep Learning Foundation Model for Predicting Responses to Genetic and Chemical Perturbations in Single Cancer Cells (**bioRxiv 2025**) [[preprint](https://doi.org/10.1101/2025.07.02.662744)]

- **[UNAGI]** `[Dynamics]` `[Perturbation]` `[Intervention Design]` A Deep Generative Model for Deciphering Cellular Dynamics and in Silico Drug Discovery in Complex Diseases (**Nature Biomedical Engineering 2025**) [[paper](https://doi.org/10.1038/s41551-025-01423-7)] [[code](https://github.com/mcgilldinglab/UNAGI)] ![GitHub stars](https://img.shields.io/github/stars/mcgilldinglab/UNAGI.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/mcgilldinglab/UNAGI)]

- **[OmiCLIP]** `[Foundation Model]` `[Spatial]` `[Morphology]` `[Multimodal]` A Visual-Omics Foundation Model to Bridge Histopathology with Spatial Transcriptomics (**Nature Methods 2025**) [[paper](https://doi.org/10.1038/s41592-025-02707-1)] [[code](https://github.com/GuangyuWangLab2021/Loki)] ![GitHub stars](https://img.shields.io/github/stars/GuangyuWangLab2021/Loki.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/GuangyuWangLab2021/Loki)]

- **[OCTO-vc]** `[Virtual Cell]` `[Spatial]` `[Perturbation]` `[Morphology]` OCTO-vc: Virtual Cells in Real Tissue (**Noetik Technical Report 2025**) [[technical report](https://www.noetik.ai/octo-vc)] [[online demonstration](https://celleporter.noetik.ai/)]

- **[Cell-GraphCompass]** `[Foundation Model]` `[Gene Regulation]` `[Representation Learning]` Cell-GraphCompass: Modeling Single Cells with Graph Structure Foundation Model (**National Science Review 2025**) [[paper](https://doi.org/10.1093/nsr/nwaf255)] [[code](https://github.com/epang-ucas/Cell-Graph-Compass)] ![GitHub stars](https://img.shields.io/github/stars/epang-ucas/Cell-Graph-Compass.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/epang-ucas/Cell-Graph-Compass)]

- **[scPRINT]** `[Foundation Model]` `[Gene Regulation]` `[Representation Learning]` scPRINT: Pre-training on 50 Million Cells Allows Robust Gene Network Predictions (**Nature Communications 2025**) [[paper](https://doi.org/10.1038/s41467-025-58699-1)] [[code](https://github.com/cantinilab/scPRINT)] ![GitHub stars](https://img.shields.io/github/stars/cantinilab/scPRINT.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/cantinilab/scPRINT)]

- **[CellFM]** `[Foundation Model]` `[Representation Learning]` `[Perturbation]` `[Gene Regulation]` CellFM: A Large-Scale Foundation Model Pre-trained on Transcriptomics of 100 Million Human Cells (**Nature Communications 2025**) [[paper](https://doi.org/10.1038/s41467-025-59926-5)] [[code](https://github.com/biomed-AI/CellFM)] ![GitHub stars](https://img.shields.io/github/stars/biomed-AI/CellFM.svg?logo=github&label=Stars) [[中文解读](https://mp.weixin.qq.com/s/bZLJIiiGh8nhRC8923hOzw)] [[ask deepwiki](https://deepwiki.com/biomed-AI/CellFM)]

- **[C2S-Scale]** `[Foundation Model]` `[Multimodal]` `[Representation Learning]` `[Perturbation]` C2S-Scale: Scaling Large Language Models for Next-Generation Single-Cell Analysis (**bioRxiv 2025**) [[preprint](https://doi.org/10.1101/2025.04.14.648850)] [[code](https://github.com/vandijklab/cell2sentence)] ![GitHub stars](https://img.shields.io/github/stars/vandijklab/cell2sentence.svg?logo=github&label=Stars) [[中文解读](https://mp.weixin.qq.com/s/QTBpfyoNExkPN1fbqb6ggg)] [[ask deepwiki](https://deepwiki.com/vandijklab/cell2sentence)]

- **[scNET]** `[Representation Learning]` `[Gene Regulation]` scNET: Learning Context-Specific Gene and Cell Embeddings by Integrating Single-Cell Gene Expression Data with Protein-Protein Interactions (**Nature Methods 2025**) [[paper](https://doi.org/10.1038/s41592-025-02627-0)] [[code](https://github.com/madilabcode/scNET)] ![GitHub stars](https://img.shields.io/github/stars/madilabcode/scNET.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/madilabcode/scNET)]

- **[ProCyon]** `[Foundation Model]` `[Protein]` `[Multimodal]` ProCyon: A multimodal foundation model for protein phenotypes (**bioRxiv 2025**) [[preprint](https://doi.org/10.1101/2024.12.10.627665)] [[code](https://github.com/mims-harvard/ProCyon)] ![GitHub stars](https://img.shields.io/github/stars/mims-harvard/ProCyon.svg?logo=github&label=Stars) [[project](https://zitniklab.hms.harvard.edu/ProCyon/)]

- **[SubCell]** `[Foundation Model]` `[Morphology]` `[Protein]` `[Representation Learning]` SubCell: Proteome-aware vision foundation models for microscopy capture single-cell biology (**bioRxiv 2025**) [[preprint](https://doi.org/10.1101/2024.12.06.627299)] [[code](https://github.com/CellProfiling/subcell-embed)] ![GitHub stars](https://img.shields.io/github/stars/CellProfiling/subcell-embed.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/CellProfiling/subcell-embed)]

- **[Token-Mol 1.0]** `[Related]` `[Multimodal]` Token-Mol 1.0: Tokenized Drug Design with Large Language Models (**Nature Communications 2025**) [[paper](https://doi.org/10.1038/s41467-025-59628-y)] [[code](https://github.com/jkwang93/Token-Mol)] ![GitHub stars](https://img.shields.io/github/stars/jkwang93/Token-Mol.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/jkwang93/Token-Mol)]

- **[Predictive Immunotherapy]** `[Virtual Cell]` `[Review]` `[Intervention Design]` Virtual Cells for Predictive Immunotherapy (**Nature Biotechnology 2025**) [[paper](https://www.nature.com/articles/s41587-025-02583-2)]

- **[Predict, Explain, Discover]** `[Virtual Cell]` `[Review]` `[Perturbation]` `[Intervention Design]` Virtual Cells: Predict, Explain, Discover (**arXiv 2025**) [[preprint](https://arxiv.org/abs/2505.14613)]

- **[scTranslator]** `[Foundation Model]` `[Protein]` `[Multimodal]` `[Perturbation]` A pre-trained large generative model for translating single-cell transcriptomes to proteomes (**Nature Biomedical Engineering 2025**) [[paper](https://doi.org/10.1038/s41551-025-01528-z)] [[preprint](https://doi.org/10.1101/2023.07.04.547619)] [[code](https://github.com/TencentAILabHealthcare/scTranslator)] ![GitHub stars](https://img.shields.io/github/stars/TencentAILabHealthcare/scTranslator.svg?logo=github&label=Stars)

- **[MTIProteinImputation]** `[Protein]` `[Spatial]` `[Morphology]` Imputing single-cell protein abundance in multiplex tissue imaging (**Nature Communications 2025**) [[paper](https://doi.org/10.1038/s41467-025-59788-x)] [[code](https://github.com/goeckslab/MTIProteinImputation)] ![GitHub stars](https://img.shields.io/github/stars/goeckslab/MTIProteinImputation.svg?logo=github&label=Stars)

- **[Cell Maps]** `[Virtual Cell]` `[Multimodal]` `[Protein]` `[Morphology]` `[Dataset]` Multimodal cell maps as a foundation for structural and functional genomics (**Nature 2025**) [[paper](https://doi.org/10.1038/s41586-025-08878-3)] [[code](https://github.com/idekerlab/cellmaps_pipeline)] ![GitHub stars](https://img.shields.io/github/stars/idekerlab/cellmaps_pipeline.svg?logo=github&label=Stars) [[project](https://musicmaps.ai/u2os-cellmap/)]

- **[CellFlow]** `[Perturbation]` `[Multimodal]` CellFlow Enables Generative Single-Cell Phenotype Modeling with Flow Matching (**bioRxiv 2025**) [[preprint](https://doi.org/10.1101/2025.04.11.648220)] [[code](https://github.com/theislab/CellFlow)] ![GitHub stars](https://img.shields.io/github/stars/theislab/CellFlow.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/theislab/CellFlow)]

- **[Prophet]** `[Foundation Model]` `[Perturbation]` `[Multimodal]` Scalable and universal prediction of cellular phenotypes enables in silico experiments (**bioRxiv 2025**) [[preprint](https://doi.org/10.1101/2024.08.12.607533)] [[code](https://github.com/theislab/prophet)] ![GitHub stars](https://img.shields.io/github/stars/theislab/prophet.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/theislab/prophet)]

- **[Ovarian Co-Culture Features]** `[Morphology]` `[Perturbation]` `[Benchmark]` Evaluating Feature Extraction in Ovarian Cancer Cell Line Co-Cultures Using Deep Neural Networks (**Communications Biology 2025**) [[paper](https://www.nature.com/articles/s42003-025-07766-w)] [[code](https://github.com/Functional-Precision-Medicine-Lab/Evaluating-Feature-Extraction-in-Ovarian-Cancer-Cell-Line-Co-Cultures-Using-Deep-Neural-Networks)] ![GitHub stars](https://img.shields.io/github/stars/Functional-Precision-Medicine-Lab/Evaluating-Feature-Extraction-in-Ovarian-Cancer-Cell-Line-Co-Cultures-Using-Deep-Neural-Networks.svg?logo=github&label=Stars)

- **[Grow AI Virtual Cells]** `[Virtual Cell]` `[Review]` Grow AI Virtual Cells: Three Data Pillars and Closed-Loop Learning (**Cell Research 2025**) [[paper](https://www.nature.com/articles/s41422-025-01101-y)] [[中文解读](https://mp.weixin.qq.com/s/kPQmgzAbySrw3rp-B6JGfw)]

- **[PS]** `[Perturbation]` `[Tool]` Decoding Heterogeneous Single-Cell Perturbation Responses (**Nature Cell Biology 2025**) [[paper](https://doi.org/10.1038/s41556-025-01626-9)] [[code](https://github.com/davidliwei/PS)] ![GitHub stars](https://img.shields.io/github/stars/davidliwei/PS.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/davidliwei/PS)]

- **[Mixscale]** `[Perturbation]` `[Gene Regulation]` `[Multimodal]` `[Dataset]` Systematic Reconstruction of Molecular Pathway Signatures Using Scalable Single-Cell Perturbation Screens (**Nature Cell Biology 2025**) [[paper](https://doi.org/10.1038/s41556-025-01622-z)] [[code](https://github.com/satijalab/Mixscale)] ![GitHub stars](https://img.shields.io/github/stars/satijalab/Mixscale.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/satijalab/Mixscale)]

- **[scDrugMap]** `[Benchmark]` `[Foundation Model]` `[Perturbation]` `[Tool]` scDrugMap: benchmarking large foundation models for drug response prediction (**Nature Communications 2025**) [[paper](https://www.nature.com/articles/s41467-025-67481-2)] [[code](https://github.com/QSong-github/scDrugMap)] ![GitHub stars](https://img.shields.io/github/stars/QSong-github/scDrugMap.svg?logo=github&label=Stars)

- **[VCC Commentary]** `[Virtual Cell]` `[Benchmark]` `[Perturbation]` `[Review]` Virtual Cell Challenge: Toward a Turing Test for the Virtual Cell (**Cell 2025**) [[paper](https://www.cell.com/cell/fulltext/S0092-8674(25)00675-0)] [[homepage](https://virtualcellchallenge.org/)] [[beginner's guidance](https://fleetwood.dev/posts/virtual-cell-challenge)]

- **[CZI Evaluation]** `[Benchmark]` `[Virtual Cell]` `[Review]` `[Evaluation & Measurement]` Benchmarking and Evaluation of AI Models in Biology: Outcomes and Recommendations from the CZI Virtual Cells Workshop (**arXiv 2025**) [[preprint](https://arxiv.org/abs/2507.10502)] [[中文解读](https://mp.weixin.qq.com/s/5iGqIUMq1IoHEm0Ssl84-w)]

- **[GET]** `[Foundation Model]` `[Gene Regulation]` `[Multimodal]` A Foundation Model of Transcription across Human Cell Types (**Nature 2025**) [[paper](https://doi.org/10.1038/s41586-024-08391-z)] [[code](https://github.com/GET-Foundation/get_model)] ![GitHub stars](https://img.shields.io/github/stars/GET-Foundation/get_model.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/GET-Foundation/get_model)]

<a id="2024"></a>
### 🗓️ 2024 — 67 papers

- **[Cell Painting CNN]** `[Morphology]` `[Perturbation]` `[Representation Learning]` Learning representations for image-based profiling of perturbations (**Nature Communications 2024**) [[paper](https://doi.org/10.1038/s41467-024-45999-1)] [[preprint](https://doi.org/10.1101/2022.08.12.503783)] [[code](https://github.com/cytomining/DeepProfiler)] ![GitHub stars](https://img.shields.io/github/stars/cytomining/DeepProfiler.svg?logo=github&label=Stars)

- **[CellRank 2]** `[Dynamics]` `[Multimodal]` `[Tool]` CellRank 2: unified fate mapping in multiview single-cell data (**Nature Methods 2024**) [[paper](https://doi.org/10.1038/s41592-024-02303-9)] [[code](https://github.com/scverse/cellrank)] ![GitHub stars](https://img.shields.io/github/stars/scverse/cellrank.svg?logo=github&label=Stars)

- **[ENVI]** `[Spatial]` `[Representation Learning]` `[Multimodal]` The covariance environment defines cellular niches for spatial inference (**Nature Biotechnology 2024**) [[paper](https://doi.org/10.1038/s41587-024-02193-4)] [[preprint](https://doi.org/10.1101/2023.04.18.537375)] [[code](https://github.com/dpeerlab/ENVI)] ![GitHub stars](https://img.shields.io/github/stars/dpeerlab/ENVI.svg?logo=github&label=Stars)

- **[LINGER]** `[Gene Regulation]` `[Multimodal]` Inferring gene regulatory networks from single-cell multiome data using atlas-scale external data (**Nature Biotechnology 2024**) [[paper](https://doi.org/10.1038/s41587-024-02182-7)] [[preprint](https://doi.org/10.21203/rs.3.rs-3236310/v1)] [[code](https://github.com/Durenlab/LINGER)] ![GitHub stars](https://img.shields.io/github/stars/Durenlab/LINGER.svg?logo=github&label=Stars)

- **[Mouse prenatal time-lapse]** `[Dataset]` `[Dynamics]` A single-cell time-lapse of mouse prenatal development from gastrula to birth (**Nature 2024**) [[paper](https://doi.org/10.1038/s41586-024-07069-w)] [[preprint](https://doi.org/10.1101/2023.04.05.535726)] [[code](https://github.com/ChengxiangQiu/JAX_code)] ![GitHub stars](https://img.shields.io/github/stars/ChengxiangQiu/JAX_code.svg?logo=github&label=Stars)

- **[Multi-omics prediction benchmark]** `[Multimodal]` `[Benchmark]` `[Evaluation & Measurement]` Benchmarking algorithms for single-cell multi-omics prediction and integration (**Nature Methods 2024**) [[paper](https://doi.org/10.1038/s41592-024-02429-w)] [[code](https://github.com/QuKunLab/MultiomeBenchmarking)] ![GitHub stars](https://img.shields.io/github/stars/QuKunLab/MultiomeBenchmarking.svg?logo=github&label=Stars)

- **[PerturBase]** `[Dataset]` `[Perturbation]` PerturBase: a comprehensive database for single-cell perturbation data analysis and visualization (**Nucleic Acids Research 2024**) [[paper](https://doi.org/10.1093/nar/gkae858)] [[preprint](https://doi.org/10.1101/2024.02.03.578767)] [[code](https://github.com/bm2-lab/PerturBase)] ![GitHub stars](https://img.shields.io/github/stars/bm2-lab/PerturBase.svg?logo=github&label=Stars) [[database](http://www.perturbase.cn/)]

- **[PINNACLE]** `[Protein]` `[Foundation Model]` `[Multimodal]` Contextual AI models for single-cell protein biology (**Nature Methods 2024**) [[paper](https://doi.org/10.1038/s41592-024-02341-3)] [[preprint](https://doi.org/10.1101/2023.07.18.549602)] [[code](https://github.com/mims-harvard/PINNACLE)] ![GitHub stars](https://img.shields.io/github/stars/mims-harvard/PINNACLE.svg?logo=github&label=Stars)

- **[Spateo]** `[Spatial]` `[Dynamics]` `[Tool]` Spatiotemporal modeling of molecular holograms (**Cell 2024**) [[paper](https://doi.org/10.1016/j.cell.2024.10.011)] [[code](https://github.com/aristoteleo/spateo-release)] ![GitHub stars](https://img.shields.io/github/stars/aristoteleo/spateo-release.svg?logo=github&label=Stars)

- **[Spatial ageing clocks]** `[Spatial]` `[Dataset]` `[Dynamics]` Spatial transcriptomic clocks reveal cell proximity effects in brain ageing (**Nature 2024**) [[paper](https://doi.org/10.1038/s41586-024-08334-8)] [[code](https://github.com/sunericd/SpatialAgingClock)] ![GitHub stars](https://img.shields.io/github/stars/sunericd/SpatialAgingClock.svg?logo=github&label=Stars)

- **[SpatialGlue]** `[Spatial]` `[Multimodal]` `[Representation Learning]` Deciphering spatial domains from spatial multi-omics with SpatialGlue (**Nature Methods 2024**) [[paper](https://doi.org/10.1038/s41592-024-02316-4)] [[preprint](https://doi.org/10.21203/rs.3.rs-2921471/v1)] [[code](https://github.com/JinmiaoChenLab/SpatialGlue)] ![GitHub stars](https://img.shields.io/github/stars/JinmiaoChenLab/SpatialGlue.svg?logo=github&label=Stars)

- **[AAV in vivo Perturb-seq]** `[Perturbation]` `[Dataset]` Massively parallel in vivo Perturb-seq reveals cell-type-specific transcriptional networks in cortical development (**Cell 2024**) [[paper](https://doi.org/10.1016/j.cell.2024.04.050)] [[code (project)](https://github.com/jinlabneurogenomics/aavperturbseq)] ![GitHub stars](https://img.shields.io/github/stars/jinlabneurogenomics/aavperturbseq.svg?logo=github&label=Stars)

- **[AutoBA]** `[Agent]` `[Tool]` An AI Agent for Fully Automated Multi‐Omic Analyses (**Advanced Science 2024**) [[paper](https://doi.org/10.1002/advs.202407094)] [[preprint](https://doi.org/10.1101/2023.09.08.556814)] [[code](https://github.com/JoshuaChou2018/AutoBA)] ![GitHub stars](https://img.shields.io/github/stars/JoshuaChou2018/AutoBA.svg?logo=github&label=Stars)

- **[Cell Painting Gallery]** `[Dataset]` `[Morphology]` Cell Painting Gallery: an open resource for image-based profiling (**Nature Methods 2024**) [[paper](https://doi.org/10.1038/s41592-024-02399-z)] [[code](https://github.com/broadinstitute/cellpainting-gallery)] ![GitHub stars](https://img.shields.io/github/stars/broadinstitute/cellpainting-gallery.svg?logo=github&label=Stars)

- **[CytoSummaryNet]** `[Morphology]` `[Representation Learning]` Capturing cell heterogeneity in representations of cell populations for image-based profiling using contrastive learning (**PLOS Computational Biology 2024**) [[paper](https://doi.org/10.1371/journal.pcbi.1012547)] [[preprint](https://doi.org/10.1101/2023.11.14.567038)] [[code](https://github.com/carpenter-singh-lab/2024_vanDijk_PLoS_CytoSummaryNet)] ![GitHub stars](https://img.shields.io/github/stars/carpenter-singh-lab/2024_vanDijk_PLoS_CytoSummaryNet.svg?logo=github&label=Stars)

- **[EpiGePT]** `[Foundation Model]` `[Gene Regulation]` EpiGePT: a pretrained transformer-based language model for context-specific human epigenomics (**Genome Biology 2024**) [[paper](https://doi.org/10.1186/s13059-024-03449-7)] [[code](https://github.com/ZjGaothu/EpiGePT)] ![GitHub stars](https://img.shields.io/github/stars/ZjGaothu/EpiGePT.svg?logo=github&label=Stars)

- **[FlowSig]** `[Spatial]` `[Gene Regulation]` Inferring pattern-driving intercellular flows from single-cell and spatial transcriptomics (**Nature Methods 2024**) [[paper](https://doi.org/10.1038/s41592-024-02380-w)] [[code](https://github.com/axelalmet/flowsig)] ![GitHub stars](https://img.shields.io/github/stars/axelalmet/flowsig.svg?logo=github&label=Stars)

- **[iStar]** `[Spatial]` `[Morphology]` Inferring super-resolution tissue architecture by integrating spatial transcriptomics with histology (**Nature Biotechnology 2024**) [[paper](https://doi.org/10.1038/s41587-023-02019-9)] [[code](https://github.com/daviddaiweizhang/istar)] ![GitHub stars](https://img.shields.io/github/stars/daviddaiweizhang/istar.svg?logo=github&label=Stars)

- **[LIANA+]** `[Spatial]` `[Tool]` `[Multimodal]` LIANA+ provides an all-in-one framework for cell–cell communication inference (**Nature Cell Biology 2024**) [[paper](https://doi.org/10.1038/s41556-024-01469-w)] [[code](https://github.com/scverse/liana)] ![GitHub stars](https://img.shields.io/github/stars/scverse/liana.svg?logo=github&label=Stars)

- **[LLM gene-set evaluation]** `[Evaluation & Measurement]` `[Related]` `[Gene Regulation]` Evaluation of large language models for discovery of gene set function (**Nature Methods 2024**) [[paper](https://doi.org/10.1038/s41592-024-02525-x)] [[preprint](https://doi.org/10.21203/rs.3.rs-3270331/v1)] [[code](https://github.com/idekerlab/llm_evaluation_for_gene_set_interpretation)] ![GitHub stars](https://img.shields.io/github/stars/idekerlab/llm_evaluation_for_gene_set_interpretation.svg?logo=github&label=Stars)

- **[MIDAS]** `[Multimodal]` `[Representation Learning]` Mosaic integration and knowledge transfer of single-cell multimodal data with MIDAS (**Nature Biotechnology 2024**) [[paper](https://doi.org/10.1038/s41587-023-02040-y)] [[code](https://github.com/labomics/midas)] ![GitHub stars](https://img.shields.io/github/stars/labomics/midas.svg?logo=github&label=Stars)

- **[MIGA]** `[Morphology]` `[Multimodal]` `[Perturbation]` Cross‐Modal Graph Contrastive Learning with Cellular Images (**Advanced Science 2024**) [[paper](https://doi.org/10.1002/advs.202404845)] [[preprint](https://doi.org/10.1101/2022.06.05.494905)] [[code](https://github.com/prokia/MIGA)] ![GitHub stars](https://img.shields.io/github/stars/prokia/MIGA.svg?logo=github&label=Stars)

- **[Multiome Perturb-seq]** `[Perturbation]` `[Dataset]` `[Multimodal]` `[Gene Regulation]` Multiome Perturb-seq unlocks scalable discovery of integrated perturbation effects on the transcriptome and epigenome (**Cell Systems 2024**) [[paper](https://doi.org/10.1016/j.cels.2024.12.002)] [[preprint](https://doi.org/10.1101/2024.07.26.605307)] [[code](https://doi.org/10.5281/zenodo.14217682)]

- **[MultiPerturb-seq]** `[Perturbation]` `[Dataset]` `[Multimodal]` `[Gene Regulation]` Pooled CRISPR screens with joint single-nucleus chromatin accessibility and transcriptome profiling (**Nature Biotechnology 2024**) [[paper](https://doi.org/10.1038/s41587-024-02475-x)]

- **[NiCo]** `[Spatial]` NiCo identifies extrinsic drivers of cell state modulation by niche covariation analysis (**Nature Communications 2024**) [[paper](https://doi.org/10.1038/s41467-024-54973-w)] [[preprint](https://doi.org/10.1101/2024.09.08.611848)] [[code](https://github.com/ankitbioinfo/nico_tutorial)] ![GitHub stars](https://img.shields.io/github/stars/ankitbioinfo/nico_tutorial.svg?logo=github&label=Stars) [[code archive](https://doi.org/10.5281/zenodo.13902981)]

- **[PerturbAtlas]** `[Dataset]` `[Perturbation]` PerturbAtlas: a comprehensive atlas of public genetic perturbation bulk RNA-seq datasets (**Nucleic Acids Research 2024**) [[paper](https://doi.org/10.1093/nar/gkae851)] [[preprint](https://doi.org/10.1101/2024.07.28.605482)] [[code](https://github.com/ygidtu/perturb_processing)] ![GitHub stars](https://img.shields.io/github/stars/ygidtu/perturb_processing.svg?logo=github&label=Stars) [[database](https://perturbatlas.kratoss.site)]

- **[PerturbDB]** `[Dataset]` `[Perturbation]` PerturbDB for unraveling gene functions and regulatory networks (**Nucleic Acids Research 2024**) [[paper](https://doi.org/10.1093/nar/gkae777)] [[code](https://github.com/sysyangb/PerturbDB)] ![GitHub stars](https://img.shields.io/github/stars/sysyangb/PerturbDB.svg?logo=github&label=Stars)

- **[scButterfly]** `[Multimodal]` `[Representation Learning]` scButterfly: a versatile single-cell cross-modality translation method via dual-aligned variational autoencoders (**Nature Communications 2024**) [[paper](https://doi.org/10.1038/s41467-024-47418-x)] [[code](https://github.com/BioX-NKU/scButterfly)] ![GitHub stars](https://img.shields.io/github/stars/BioX-NKU/scButterfly.svg?logo=github&label=Stars)

- **[scCross]** `[Multimodal]` `[Perturbation]` scCross: a deep generative model for unifying single-cell multi-omics with seamless integration, cross-modal generation, and in silico exploration (**Genome Biology 2024**) [[paper](https://doi.org/10.1186/s13059-024-03338-z)] [[code](https://github.com/mcgilldinglab/scCross)] ![GitHub stars](https://img.shields.io/github/stars/mcgilldinglab/scCross.svg?logo=github&label=Stars)

- **[scmFormer]** `[Multimodal]` `[Protein]` scmFormer Integrates Large‐Scale Single‐Cell Proteomics and Transcriptomics Data by Multi‐Task Transformer (**Advanced Science 2024**) [[paper](https://doi.org/10.1002/advs.202307835)] [[code (project)](https://github.com/zhanglab-wbgcas/scmFormer)] ![GitHub stars](https://img.shields.io/github/stars/zhanglab-wbgcas/scmFormer.svg?logo=github&label=Stars)

- **[scNODE]** `[Dynamics]` scNODE : generative model for temporal single cell transcriptomic data prediction (**Bioinformatics 2024**) [[paper](https://doi.org/10.1093/bioinformatics/btae393)] [[preprint](https://doi.org/10.1101/2023.11.22.568346)] [[code](https://github.com/rsinghlab/scNODE)] ![GitHub stars](https://img.shields.io/github/stars/rsinghlab/scNODE.svg?logo=github&label=Stars)

- **[Spacia]** `[Spatial]` Mapping cellular interactions from spatially resolved transcriptomics data (**Nature Methods 2024**) [[paper](https://doi.org/10.1038/s41592-024-02408-1)] [[preprint](https://doi.org/10.1101/2023.09.18.558298)] [[code (project)](https://github.com/yunguan-wang/Spacia)] ![GitHub stars](https://img.shields.io/github/stars/yunguan-wang/Spacia.svg?logo=github&label=Stars)

- **[spaVAE]** `[Spatial]` `[Representation Learning]` `[Multimodal]` Dependency-aware deep generative models for multitasking analysis of spatial omics data (**Nature Methods 2024**) [[paper](https://doi.org/10.1038/s41592-024-02257-y)] [[code (project)](https://github.com/ttgump/spaVAE)] ![GitHub stars](https://img.shields.io/github/stars/ttgump/spaVAE.svg?logo=github&label=Stars)

- **[SPIDER]** `[Protein]` `[Multimodal]` Imputing abundance of over 2,500 surface proteins from single-cell transcriptomes with context-agnostic zero-shot deep ensembles (**Cell Systems 2024**) [[paper](https://doi.org/10.1016/j.cels.2024.08.006)] [[code](https://github.com/Bin-Chen-Lab/spider)] ![GitHub stars](https://img.shields.io/github/stars/Bin-Chen-Lab/spider.svg?logo=github&label=Stars)

- **[STimage-1K4M]** `[Spatial]` `[Morphology]` `[Dataset]` STimage-1K4M: A histopathology image-gene expression dataset for spatial transcriptomics (**NeurIPS 2024**) [[paper](https://proceedings.neurips.cc/paper_files/paper/2024/hash/3ef2b740cb22dcce67c20989cb3d3fce-Abstract-Datasets_and_Benchmarks_Track.html)] [[preprint](https://arxiv.org/abs/2406.06393)] [[code](https://github.com/JiawenChenn/STimage-1K4M)] ![GitHub stars](https://img.shields.io/github/stars/JiawenChenn/STimage-1K4M.svg?logo=github&label=Stars) [[dataset](https://huggingface.co/datasets/jiawennnn/STimage-1K4M)]

- **[TRIPLEX]** `[Spatial]` `[Morphology]` Accurate Spatial Gene Expression Prediction by Integrating Multi-Resolution Features (**CVPR 2024**) [[paper](https://openaccess.thecvf.com/content/CVPR2024/html/Chung_Accurate_Spatial_Gene_Expression_Prediction_by_Integrating_Multi-Resolution_Features_CVPR_2024_paper.html)] [[preprint](https://arxiv.org/abs/2403.07592)] [[code](https://github.com/NEXGEM/TRIPLEX)] ![GitHub stars](https://img.shields.io/github/stars/NEXGEM/TRIPLEX.svg?logo=github&label=Stars)

- **[Zebrahub]** `[Dataset]` `[Dynamics]` `[Spatial]` A multimodal zebrafish developmental atlas reveals the state-transition dynamics of late-vertebrate pluripotent axial progenitors (**Cell 2024**) [[paper](https://doi.org/10.1016/j.cell.2024.09.047)] [[code](https://github.com/czbiohub-sf/zebrahub_analysis)] ![GitHub stars](https://img.shields.io/github/stars/czbiohub-sf/zebrahub_analysis.svg?logo=github&label=Stars)

- **[PertFormer]** `[Foundation Model]` `[Perturbation]` `[Multimodal]` Multimodal foundation model predicts zero-shot functional perturbations and cell fate dynamics (**bioRxiv 2024**) [[preprint](https://doi.org/10.1101/2024.12.19.629561)] [[code](https://github.com/alibaba/damo-pertformer)] ![GitHub stars](https://img.shields.io/github/stars/alibaba/damo-pertformer.svg?logo=github&label=Stars)

- **[DynaCLR]** `[Morphology]` `[Dynamics]` `[Representation Learning]` DynaCLR: Contrastive Learning of Cellular Dynamics with Temporal Regularization (**arXiv 2024**) [[preprint](https://arxiv.org/abs/2410.11281)] [[code](https://github.com/Biohub/VisCy)] ![GitHub stars](https://img.shields.io/github/stars/Biohub/VisCy.svg?logo=github&label=Stars)

- **[scGenePT]** `[Perturbation]` `[Foundation Model]` `[Multimodal]` scGenePT: Is language all you need for modeling single-cell perturbations? (**bioRxiv 2024**) [[preprint](https://doi.org/10.1101/2024.10.23.619972)] [[code](https://github.com/czi-ai/scGenePT)] ![GitHub stars](https://img.shields.io/github/stars/czi-ai/scGenePT.svg?logo=github&label=Stars)

- **[OP3 Benchmark]** `[Benchmark]` `[Dataset]` `[Perturbation]` A benchmark for prediction of transcriptomic responses to chemical perturbations across cell types (**NeurIPS 2024**) [[paper](https://proceedings.neurips.cc/paper_files/paper/2024/hash/24c4d51f3ef48dd2dbab78243ecb26a1-Abstract-Datasets_and_Benchmarks_Track.html)] [[code (project)](https://github.com/openproblems-bio/task_perturbation_prediction)] ![GitHub stars](https://img.shields.io/github/stars/openproblems-bio/task_perturbation_prediction.svg?logo=github&label=Stars) [[NeurIPS 2023 competition](https://openproblems.bio/events/2023-08_neurips/)]

- **[biolord]** `[Perturbation]` `[Representation Learning]` Disentanglement of single-cell data with biolord (**Nature Biotechnology 2024**) [[paper](https://doi.org/10.1038/s41587-023-02079-x)] [[preprint](https://doi.org/10.1101/2023.03.05.531195)] [[code](https://github.com/nitzanlab/biolord)] ![GitHub stars](https://img.shields.io/github/stars/nitzanlab/biolord.svg?logo=github&label=Stars)

- **[scBERT Deeper Evaluation]** `[Evaluation & Measurement]` `[Foundation Model]` `[Benchmark]` Deeper evaluation of a single-cell foundation model (**Nature Machine Intelligence 2024**) [[paper](https://www.nature.com/articles/s42256-024-00949-w)] [[preprint](https://doi.org/10.1101/2023.10.19.563100)] [[code](https://github.com/clinicalml/sc-foundation-eval)] ![GitHub stars](https://img.shields.io/github/stars/clinicalml/sc-foundation-eval.svg?logo=github&label=Stars)

- **[Phenom-1]** `[Foundation Model]` `[Morphology]` `[Representation Learning]` `[Perturbation]` Masked Autoencoders for Microscopy are Scalable Learners of Cellular Biology (**CVPR 2024**) [[paper](https://doi.org/10.1109/CVPR52733.2024.01117)] [[preprint](https://arxiv.org/abs/2404.10242)] [[code](https://github.com/recursionpharma/maes_microscopy)] ![GitHub stars](https://img.shields.io/github/stars/recursionpharma/maes_microscopy.svg?logo=github&label=Stars)

- **[MolPhenix]** `[Morphology]` `[Multimodal]` `[Representation Learning]` `[Perturbation]` How Molecules Impact Cells: Unlocking Contrastive PhenoMolecular Retrieval (**NeurIPS 2024**) [[paper](https://doi.org/10.52202/079017-3513)] [[preprint](https://arxiv.org/abs/2409.08302)]

- **[scCello]** `[Foundation Model]` `[Representation Learning]` Cell-ontology guided transcriptome foundation model (**NeurIPS 2024**) [[paper](https://doi.org/10.52202/079017-0204)] [[preprint](https://arxiv.org/abs/2408.12373)] [[code](https://github.com/DeepGraphLearning/scCello)] ![GitHub stars](https://img.shields.io/github/stars/DeepGraphLearning/scCello.svg?logo=github&label=Stars)

- **[AIDO.Cell]** `[Foundation Model]` `[Representation Learning]` Scaling Dense Representations for Single Cell with Transcriptome-Scale Context (**bioRxiv 2024**) [[preprint](https://doi.org/10.1101/2024.11.28.625303)] [[code](https://github.com/genbio-ai/AIDO)] ![GitHub stars](https://img.shields.io/github/stars/genbio-ai/AIDO.svg?logo=github&label=Stars)

- **[scMulan]** `[Foundation Model]` `[Representation Learning]` scMulan: A Multitask Generative Pre-Trained Language Model for Single-Cell Analysis (**RECOMB 2024**) [[paper](https://doi.org/10.1007/978-1-0716-3989-4_57)] [[preprint](https://doi.org/10.1101/2024.01.25.577152)] [[code](https://github.com/SuperBianC/scMulan)] ![GitHub stars](https://img.shields.io/github/stars/SuperBianC/scMulan.svg?logo=github&label=Stars)

- **[GPTCelltype]** `[Agent]` `[Evaluation & Measurement]` Assessing GPT-4 for cell type annotation in single-cell RNA-seq analysis (**Nature Methods 2024**) [[paper](https://www.nature.com/articles/s41592-024-02235-4)] [[preprint](https://doi.org/10.1101/2023.04.16.537094)] [[code](https://github.com/Winnie09/GPTCelltype)] ![GitHub stars](https://img.shields.io/github/stars/Winnie09/GPTCelltype.svg?logo=github&label=Stars)

- **[Zero-Shot Perturbation]** `[Foundation Model]` `[Perturbation]` Efficient Fine-Tuning of Single-Cell Foundation Models Enables Zero-Shot Molecular Perturbation Prediction (**arXiv 2024**) [[preprint](https://arxiv.org/abs/2412.13478)]

- **[TranSiGen]** `[Perturbation]` `[Representation Learning]` `[Intervention Design]` Deep Representation Learning of Chemical-Induced Transcriptional Profile for Phenotype-Based Drug Discovery (**Nature Communications 2024**) [[paper](https://www.nature.com/articles/s41467-024-49620-3)] [[code](https://github.com/myzhengSIMM/TranSiGen)] ![GitHub stars](https://img.shields.io/github/stars/myzhengSIMM/TranSiGen.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/myzhengSIMM/TranSiGen)]

- **[PRnet]** `[Perturbation]` `[Intervention Design]` Predicting transcriptional responses to novel chemical perturbations using deep generative model for drug discovery (**Nature Communications 2024**) [[paper](https://www.nature.com/articles/s41467-024-53457-1)] [[code](https://github.com/Perturbation-Response-Prediction/PRnet)] ![GitHub stars](https://img.shields.io/github/stars/Perturbation-Response-Prediction/PRnet.svg?logo=github&label=Stars)

- **[GenePT]** `[Foundation Model]` `[Representation Learning]` Simple and Effective Embedding Model for Single-Cell Biology Built from ChatGPT (**Nature Biomedical Engineering 2024**) [[paper](https://doi.org/10.1038/s41551-024-01284-6)] [[code](https://github.com/yiqunchen/GenePT)] ![GitHub stars](https://img.shields.io/github/stars/yiqunchen/GenePT.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/yiqunchen/GenePT)]

- **[SCimilarity]** `[Foundation Model]` `[Representation Learning]` `[Tool]` A Cell Atlas Foundation Model for Scalable Search of Similar Human Cells (**Nature 2024**) [[paper](https://doi.org/10.1038/s41586-024-08411-y)] [[code](https://github.com/Genentech/scimilarity)] ![GitHub stars](https://img.shields.io/github/stars/Genentech/scimilarity.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/Genentech/scimilarity)]

- **[scFoundation]** `[Foundation Model]` `[Representation Learning]` `[Perturbation]` `[Gene Regulation]` Large-Scale Foundation Model on Single-Cell Transcriptomics (**Nature Methods 2024**) [[paper](https://doi.org/10.1038/s41592-024-02305-7)] [[code](https://github.com/biomap-research/scFoundation)] ![GitHub stars](https://img.shields.io/github/stars/biomap-research/scFoundation.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/biomap-research/scFoundation)]

- **[scGPT]** `[Foundation Model]` `[Representation Learning]` `[Multimodal]` `[Perturbation]` `[Gene Regulation]` scGPT: Toward Building a Foundation Model for Single-Cell Multi-Omics Using Generative AI (**Nature Methods 2024**) [[paper](https://doi.org/10.1038/s41592-024-02201-0)] [[code](https://github.com/bowang-lab/scGPT)] ![GitHub stars](https://img.shields.io/github/stars/bowang-lab/scGPT.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/bowang-lab/scGPT)]

- **[TamGen]** `[Related]` `[Multimodal]` TamGen: Drug Design with Target-Aware Molecule Generation through a Chemical Language Model (**Nature Communications 2024**) [[paper](https://doi.org/10.1038/s41467-024-53632-4)] [[code](https://github.com/microsoft/TamGen)] ![GitHub stars](https://img.shields.io/github/stars/microsoft/TamGen.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/SigmaGenX/TamGen)] [[publication code archive](https://github.com/SigmaGenX/TamGen)]

- **[GeneCompass]** `[Foundation Model]` `[Representation Learning]` `[Gene Regulation]` `[Perturbation]` GeneCompass: Deciphering Universal Gene Regulatory Mechanisms with a Knowledge-Informed Cross-Species Foundation Model (**Cell Research 2024**) [[paper](https://doi.org/10.1038/s41422-024-01034-y)] [[code](https://github.com/xCompass-AI/GeneCompass)] ![GitHub stars](https://img.shields.io/github/stars/xCompass-AI/GeneCompass.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/xCompass-AI/GeneCompass)]

- **[scTab]** `[Foundation Model]` `[Representation Learning]` scTab: Scaling Cross-Tissue Single-Cell Annotation Models (**Nature Communications 2024**) [[paper](https://doi.org/10.1038/s41467-024-51059-5)] [[code](https://github.com/theislab/scTab)] ![GitHub stars](https://img.shields.io/github/stars/theislab/scTab.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/theislab/scTab)]

- **[SATURN]** `[Foundation Model]` `[Representation Learning]` Toward Universal Cell Embeddings: Integrating Single-Cell RNA-Seq Datasets across Species with SATURN (**Nature Methods 2024**) [[paper](https://doi.org/10.1038/s41592-024-02191-z)] [[code](https://github.com/snap-stanford/saturn)] ![GitHub stars](https://img.shields.io/github/stars/snap-stanford/saturn.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/snap-stanford/saturn)]

- **[Cell2Sentence]** `[Foundation Model]` `[Multimodal]` `[Representation Learning]` Cell2Sentence: Teaching Large Language Models the Language of Biology (**ICML 2024**) [[paper](https://icml.cc/virtual/2024/poster/34580)] [[code](https://github.com/vandijklab/cell2sentence)] ![GitHub stars](https://img.shields.io/github/stars/vandijklab/cell2sentence.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/vandijklab/cell2sentence)]

- **[LangCell]** `[Foundation Model]` `[Multimodal]` `[Representation Learning]` LangCell: Language-Cell Pre-training for Cell Identity Understanding (**ICML 2024**) [[paper](https://icml.cc/virtual/2024/poster/34495)] [[code](https://github.com/PharMolix/LangCell)] ![GitHub stars](https://img.shields.io/github/stars/PharMolix/LangCell.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/PharMolix/LangCell)]

- **[CellPLM]** `[Foundation Model]` `[Representation Learning]` `[Spatial]` CellPLM: Pre-training of Cell Language Model beyond Single Cells (**ICLR 2024**) [[paper](https://openreview.net/forum?id=BKXvPDekud)] [[code](https://github.com/OmicsML/CellPLM)] ![GitHub stars](https://img.shields.io/github/stars/OmicsML/CellPLM.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/OmicsML/CellPLM)]

- **[scPROTEIN]** `[Protein]` `[Representation Learning]` scPROTEIN: A Versatile Deep Graph Contrastive Learning Framework for Single-Cell Proteomics Embedding (**Nature Methods 2024**) [[paper](https://doi.org/10.1038/s41592-024-02214-9)] [[code](https://github.com/TencentAILabHealthcare/scPROTEIN)] ![GitHub stars](https://img.shields.io/github/stars/TencentAILabHealthcare/scPROTEIN.svg?logo=github&label=Stars)

- **[scLinear]** `[Protein]` `[Multimodal]` scLinear Predicts Protein Abundance at Single-Cell Resolution (**Communications Biology 2024**) [[paper](https://doi.org/10.1038/s42003-024-05958-4)] [[code](https://github.com/DanHanh/scLinear)] ![GitHub stars](https://img.shields.io/github/stars/DanHanh/scLinear.svg?logo=github&label=Stars)

- **[Perturbation Proteomics]** `[Protein]` `[Perturbation]` `[Review]` AI-Empowered Perturbation Proteomics for Complex Biological Systems (**Cell Genomics 2024**) [[paper](https://doi.org/10.1016/j.xgen.2024.100691)]

- **[Stanford PhD Thesis]** `[Virtual Cell]` `[Perturbation]` `[Intervention Design]` `[Review]` Engineering Cells Using Artificial Intelligence (**Stanford University PhD Thesis 2024**) [[paper](https://stacks.stanford.edu/file/jw766pz3938/PhD_Thesis_Roohani_Yusuf_2024-augmented.pdf)] [[GitHub Homepage](https://github.com/yhr91)] [[Arc profile](https://arcinstitute.org/news/yusuf-roohani-virtual-cell-architecture)]

<!-- GENERATED:RESEARCH-PAPERS:END -->

<a id="contents"></a>
## 🧭 Browse the Repository

- [Start Here](#start-here)
- [Latest Updates](#news)
- [Research Papers](#research-papers)
- [Overview Papers](#overview-papers)
- [Datasets](#datasets)
- [Challenges and Competitions](#challenges-and-competitions)
- [Reports and Blogs](#reports-and-blogs)
- [Videos](#videos)
- [Historical and Foundational Works](#historical-and-foundational-works)
- [Related Resources](#related-resources)

<details>
<summary><b>About, data, and maintenance</b></summary>

- [Scope](#scope)
- [Inclusion Rules](#inclusion-rules)
- [Repository & Data](#repository-data)
- [Contributing](#contributing)

</details>

<a id="overview-papers"></a>
## 📚 Overview Papers

Five high-signal overview and perspective papers are shown by default. Expand the rest only if you want broader background coverage.

- **[Nature Review]** Revisiting the blueprint for an interpretable virtual cell (**Nature Reviews Genetics 2026**) [[paper](https://www.nature.com/articles/s41576-026-00940-8)]

- **[Cell Review]** A world model of the virtual cell (**Cell 2026**) [[paper](https://doi.org/10.1016/j.cell.2026.08.042)]

- **[Nature Perspective]** Towards Multimodal Foundation Models in Molecular Cell Biology (**Nature 2025**) [[paper](https://www.nature.com/articles/s41586-025-08710-y)] [[中文解读](https://mp.weixin.qq.com/s/BQw0kzfcREYHAyaYqm5MrA)]

- **[Nature Methods]** The virtual cell (**Nature Methods 2025**) [[paper](https://www.nature.com/articles/s41592-025-02951-5)]

- **[Cell Perspective]** How to Build the Virtual Cell with Artificial Intelligence: Priorities and Opportunities (**Cell 2024**) [[paper](https://www.cell.com/cell/fulltext/S0092-8674(24)01332-1)] [[中文解读](https://mp.weixin.qq.com/s/JSV6zclrx3UloG401khHRQ)]

<details>
<summary><b>More overview and perspective papers (18)</b></summary>

- **[Nature Methods Editorial]** Method of the Year 2026: genome-scale cell perturbation (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03414-1)]

- **[Nature Methods]** Simulating the cell: from prediction to planning (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03359-5)]

- **[Nature Methods]** Virtual cells need causal data worlds to explore (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03356-8)]

- **[Nature Perspective]** Towards the construction of a virtual yeast (**Nature 2026**) [[paper](https://doi.org/10.1038/s41586-026-10574-9)]

- **[Nature Biotechnology Comment]** Toward mechanistic virtual immune cells (**Nature Biotechnology 2026**) [[paper](https://doi.org/10.1038/s41587-026-03139-8)]

- **[Nature News]** Can AI Build a Virtual Cell? Scientists Race to Model Life's Smallest Unit (**Nature 2025**) [[paper](https://www.nature.com/articles/d41586-025-02011-0)] [[中文解读](https://mp.weixin.qq.com/s/s-tH8ccpyBAag_QMpv0toQ)]

- **[Nature]** The Human Cell Atlas from a cell census to a unified foundation model (**Nature 2024**) [[paper](https://www.nature.com/articles/s41586-024-08338-4)]

- **[Nature Review]** Interpretation, extrapolation and perturbation of single cells (**Nature Reviews Genetics 2026**) [[paper](https://www.nature.com/articles/s41576-025-00920-4)]

- **[npj Digital Medicine]** AI-driven virtual cell models in preclinical research: technical pathways, validation mechanisms, and clinical translation potential (**npj Digital Medicine 2025**) [[paper](https://www.nature.com/articles/s41746-025-02198-6)]

- **[Nature Review]** Adapting systems biology to address the complexity of human disease in the single-cell era (**Nature Reviews Genetics 2025**) [[paper](https://www.nature.com/articles/s41576-025-00821-6)]

- **[Nature Genetics]** Causal machine learning for single-cell genomics (**Nature Genetics 2025**) [[paper](https://www.nature.com/articles/s41588-025-02124-2)]

- **[Nature Methods]** Multimodal foundation transformer models for multiscale genomics (**Nature Methods 2025**) [[paper](https://www.nature.com/articles/s41592-025-02918-6)]

- **[Nature Methods]** AI proteomics: from protein identification to virtual cells (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03085-y)]

- **[Review]** AI virtual cells for drug discovery and pharmacology (**Trends in Pharmacological Sciences 2026**) [[paper](https://doi.org/10.1016/j.tips.2026.08.006)]

- **[Cell Review]** World models for biomedicine (**Cell 2026**) [[paper](https://doi.org/10.1016/j.cell.2026.08.032)]

- **[Nature Methods]** Towards predictive virtual embryos with genomics and AI (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03055-4)]

- **[Cell Perspective]** Empowering Biomedical Discovery with AI Agents (**Cell 2024**) [[paper](https://www.cell.com/cell/fulltext/S0092-8674(24)01070-5)] [[中文解读](https://mp.weixin.qq.com/s/QX1jzqrIMjy4_fL6brfYlQ)]

- **[Cell Review]** Toward a Foundation Model of Causal Cell and Tissue Biology with a Perturbation Cell and Tissue Atlas (**Cell 2024**) [[paper](https://doi.org/10.1016/j.cell.2024.07.035)] [[中文解读](https://mp.weixin.qq.com/s/uXdSz-XCR_2gC2enwN_lDg)]

</details>

<a id="datasets"></a>
## 🗃️ Datasets

<a id="perturbation-and-cell-state-atlases"></a>
### 🧫 Perturbation and Cell-State Atlases

- **[Arc Virtual Cell Atlas]** Large-scale perturbation atlas and codebase from Arc Institute [[resource](https://arcinstitute.org/tools/virtualcellatlas)] [[repo](https://github.com/ArcInstitute/arc-virtual-cell-atlas)]

- **[Tahoe-100M]** Tahoe-100M: Mapping drug-induced molecular phenotypes at single-cell resolution (**Cell 2026**) [[paper](https://doi.org/10.1016/j.cell.2026.08.035)] [[preprint](https://www.biorxiv.org/content/10.1101/2025.02.20.639398v1)] [[code](https://github.com/ArcInstitute/arc-virtual-cell-atlas)] ![GitHub stars](https://img.shields.io/github/stars/ArcInstitute/arc-virtual-cell-atlas.svg?logo=github&label=Stars)

- **[X-Atlas/Orion]** Genome-Wide Perturb-Seq Datasets via a Scalable Fix-Cryopreserve Platform for Training Dose-Dependent Biological Foundation Models (**bioRxiv 2025**) [[paper](https://www.biorxiv.org/content/10.1101/2025.06.11.659105v1)] [[dataset](https://doi.org/10.25452/figshare.plus.29190726)]

- **[Primary CD4+ T cell Perturb-seq]** Genome-scale perturb-seq in primary human CD4+ T cells maps context-specific regulators of T cell programs and human immune traits (**Cell 2026**) [[paper](https://doi.org/10.1016/j.cell.2026.08.002)] [[dataset](https://genome-scale-tcell-perturb-seq.s3.amazonaws.com/marson2025_data/data_sharing_readme.md)]

- **[TRADE: HepG2 and Jurkat Perturb-seq]** Transcriptome-wide analysis of differential expression in perturbation atlases (**Nature Genetics 2025**) [[paper](https://doi.org/10.1038/s41588-025-02169-3)] [[dataset](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE264667)]

<details>
<summary><b>More resources (11)</b></summary>

- **[scPerturb]** scPerturb: Harmonized Single-Cell Perturbation Data (**Nature Methods 2024**) [[paper](https://www.nature.com/articles/s41592-023-02144-y)] [[dataset](https://projects.sanderlab.org/scperturb/)] [[code](https://github.com/sanderlab/scPerturb)] ![GitHub stars](https://img.shields.io/github/stars/sanderlab/scPerturb.svg?logo=github&label=Stars)

- **[CIGS]** High-Throughput Profiling of Chemical-Induced Gene Expression across 93,644 Perturbations (**Nature Methods 2025**) [[paper](https://www.nature.com/articles/s41592-025-02781-5)] [[dataset](https://cigs.iomicscloud.com/)] [[code](https://github.com/Wang-lab302/CIGS)] ![GitHub stars](https://img.shields.io/github/stars/Wang-lab302/CIGS.svg?logo=github&label=Stars)

- **[L1000/CMap]** A Next Generation Connectivity Map: L1000 Platform and the First 1,000,000 Profiles (**Cell 2017**) [[paper](https://doi.org/10.1016/j.cell.2017.10.049)] [[dataset](https://clue.io/data/CMap2020#LINCS2020)]

- **[Sci-Plex]** Massively Multiplex Chemical Transcriptomics at Single-Cell Resolution (**Science 2019**) [[paper](https://doi.org/10.1126/science.aax6234)] [[dataset](https://figshare.com/articles/dataset/sciPlex_dataset/24681285)] [[code](https://github.com/cole-trapnell-lab/sci-plex)] ![GitHub stars](https://img.shields.io/github/stars/cole-trapnell-lab/sci-plex.svg?logo=github&label=Stars)

- **[Perturb-seq datasets]** Genome-scale and combinatorial Perturb-seq datasets from Replogle, Norman, Dixit, Adamson, and related screens [[overview](https://github.com/sanderlab/scPerturb)]

- **[Virtual Cell Challenge]** Community perturbation-prediction challenge and hidden evaluation resources [[homepage](https://virtualcellchallenge.org/)]

- **[iPSC CRISPRi Perturbation Atlas]** A genome-scale CRISPRi perturbation atlas of human induced pluripotent stem cells: transcriptional and fitness phenotypes for 11,739 targeted genes in KOLF2.1J iPSCs (**Nature Biotechnology 2026**) [[paper](https://www.nature.com/articles/s41587-026-03199-w)] [[dataset](https://doi.org/10.25452/figshare.plus.27261219)] [[code](https://github.com/y-doctor/KOLF2.1J_Perturbation_Cell_Atlas)]

- **[In vivo brain Perturb-seq]** Genome-scale functional mapping of the mammalian whole brain with in vivo Perturb-seq: 1,947 disease-associated genes, over 7.7 million mouse brain cells (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.03.16.711480)]

- **[Human Cytokine Dictionary (Parse 10M PBMC)]** A single-cell cytokine dictionary of human peripheral blood: 9.7 million PBMCs from 12 donors stimulated with 90 cytokines (**bioRxiv 2025**) [[preprint](https://doi.org/10.64898/2025.12.12.693897)] [[dataset](https://www.parsebiosciences.com/datasets/10-million-human-pbmcs-in-a-single-experiment/)]

- **[Immune Dictionary]** Dictionary of immune responses to cytokines at single-cell resolution: 86 cytokines across more than 17 immune cell types in mouse lymph nodes in vivo (**Nature 2023**) [[paper](https://doi.org/10.1038/s41586-023-06816-9)] [[resource](https://www.immune-dictionary.org)]

- **[OP3]** Open Problems perturbation-prediction dataset and benchmark: 146 compounds tested on human PBMCs, from the NeurIPS 2023 competition (**NeurIPS 2024 Datasets and Benchmarks**) [[paper](https://doi.org/10.52202/079017-0650)] [[dataset](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE279945)] [[code](https://github.com/openproblems-bio/task_perturbation_prediction)]

</details>

<a id="single-cell-reference-atlases"></a>
### 🔬 Single-Cell Reference Atlases

- **[scBaseCount]** scBaseCount: An AI agent-curated, standardized, auto-updated single-cell data repository (**Cell 2026**) [[paper](https://doi.org/10.1016/j.cell.2026.08.025)] [[preprint](https://doi.org/10.1101/2025.02.27.640494)] [[code-scRecounter](https://github.com/ArcInstitute/scRecounter)] [[code-SRAgent](https://github.com/ArcInstitute/SRAgent)] ![GitHub stars](https://img.shields.io/github/stars/ArcInstitute/SRAgent.svg?logo=github&label=Stars)

- **[CZ CELLxGENE Discover]** A single-cell data platform for scalable exploration, analysis, and modeling of aggregated data (**NAR 2025**) [[paper](https://academic.oup.com/nar/article/53/D1/D886/7912032)] [[dataset](https://cellxgene.cziscience.com/)]

- **[Human Cell Atlas]** International atlas of human cells and tissues [[portal](https://data.humancellatlas.org/)] [[paper](https://www.nature.com/articles/s41586-024-08338-4)]

<details>
<summary><b>More resources (3)</b></summary>

- **[Tabula Sapiens]** A multiple-organ single-cell transcriptomic atlas of humans (**Science 2022**) [[paper](https://www.science.org/doi/10.1126/science.abl4896)] [[dataset](https://tabula-sapiens-portal.ds.czbiohub.org/)]

- **[Human BioMolecular Atlas Program]** HuBMAP healthy human tissue atlas and common coordinate framework [[portal](https://hubmapconsortium.org/)] [[paper](https://www.nature.com/articles/s41592-024-02563-5)]

- **[GTEx]** Genotype-Tissue Expression project for human tissue expression baselines [[portal](https://gtexportal.org/)] [[overview](https://www.genome.gov/Funded-Programs-Projects/Genotype-Tissue-Expression-Project)]

</details>

<a id="multimodal-morphology-and-imaging"></a>
### 🖼️ Multimodal, Morphology, and Imaging

- **[scGeneScope]** scGeneScope: A Treatment-Matched Single Cell Imaging and Transcriptomics Dataset and Benchmark for Treatment Response Modeling (**NeurIPS 2025 Datasets and Benchmarks Track**) [[paper](https://openreview.net/forum?id=918POZbZ50)] [[dataset](https://huggingface.co/datasets/altoslabs/scGeneScope)]

- **[CPJUMP1]** Three million images and morphological profiles of cells treated with matched chemical and genetic perturbations (**Nature Methods 2024**) [[paper](https://www.nature.com/articles/s41592-024-02241-6)] [[dataset](https://registry.opendata.aws/cellpainting-gallery/)] [[code](https://github.com/jump-cellpainting/2024_Chandrasekaran_NatureMethods_CPJUMP1)] ![GitHub stars](https://img.shields.io/github/stars/jump-cellpainting/2024_Chandrasekaran_NatureMethods_CPJUMP1.svg?logo=github&label=Stars)

- **[Cell Painting Gallery]** Public high-content cell painting datasets from Broad and partners [[dataset](https://registry.opendata.aws/cellpainting-gallery/)] [[overview](https://github.com/broadinstitute/cellpainting-gallery)]

<details>
<summary><b>More resources (5)</b></summary>

- **[RxRx]** Recursion high-content cellular imaging datasets for perturbation and batch-correction research [[datasets](https://www.rxrx.ai/datasets)]

- **[CM4AI]** Cell Maps for Artificial Intelligence: AI-Ready Maps of Human Cell Architecture from Disease-Relevant Cell Lines (**bioRxiv 2024**) [[paper](https://doi.org/10.1101/2024.05.21.589311)] [[dataset](https://cm4ai.org/)]

- **[STAMP]** Single-cell transcriptomics analysis and multimodal profiling through imaging (**Cell 2025**) [[paper](https://doi.org/10.1016/j.cell.2025.05.027)]

- **[JUMP Cell Painting]** JUMP Cell Painting dataset: morphological impact of 136,000 chemical and genetic perturbations, covering over 116,000 compounds, 12,602 overexpressed genes and 7,975 CRISPR knockouts in U2OS cells (**bioRxiv 2023**) [[preprint](https://doi.org/10.1101/2023.03.23.534023)] [[dataset](https://github.com/jump-cellpainting/datasets)] [[gallery](https://registry.opendata.aws/cellpainting-gallery/)]

- **[NeurIPS 2021 Multimodal]** A sandbox for prediction and integration of DNA, RNA, and proteins in single cells: multi-donor bone-marrow CITE-seq and 10x Multiome benchmark data (**NeurIPS 2021 Datasets and Benchmarks**) [[paper](https://datasets-benchmarks-proceedings.neurips.cc/paper/2021/hash/158f3069a435b314a80bdcb024f8e422-Abstract-round2.html)] [[dataset](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE194122)]

</details>

<a id="spatial-and-tissue-context"></a>
### 🗺️ Spatial and Tissue Context

- **[HEST-1k]** HEST-1k: A Dataset for Spatial Transcriptomics and Histology Image Analysis (**NeurIPS 2024**) [[paper](https://arxiv.org/abs/2406.16192)] [[code](https://github.com/mahmoodlab/HEST)] ![GitHub stars](https://img.shields.io/github/stars/mahmoodlab/HEST.svg?logo=github&label=Stars)

- **[TCGA virtual ST atlas]** TCGA virtual spatial transcriptomics atlas: DeepSpot-M predicted transcriptome-wide ST for TCGA H&E (FF + FFPE; ~28.7k slides / 32 cancer types) (**medRxiv 2026**) [[paper](https://www.medrxiv.org/content/10.64898/2026.06.19.26356060v1)] [[dataset](https://huggingface.co/datasets/ratschlab/TCGA_virtual_spatial_transcriptomics_atlas)] [[code](https://github.com/ratschlab/DeepSpotM)] ![GitHub stars](https://img.shields.io/github/stars/ratschlab/DeepSpotM.svg?logo=github&label=Stars)

- **[HEST Xenium virtual ST]** HEST Xenium virtual spatial transcriptomics: DeepSpot-M predicted transcriptome-wide ST for 59 HEST-1k 10x Xenium samples (~13.3M cells) (**medRxiv 2026**) [[paper](https://www.medrxiv.org/content/10.64898/2026.06.19.26356060v1)] [[dataset](https://huggingface.co/datasets/ratschlab/HEST_Xenium_virtual_spatial_transcriptomics)] [[code](https://github.com/ratschlab/DeepSpotM)] ![GitHub stars](https://img.shields.io/github/stars/ratschlab/DeepSpotM.svg?logo=github&label=Stars)

- **[KPMP virtual ST atlas]** KPMP virtual spatial transcriptomics atlas: DeepSpot-M predicted transcriptome-wide ST for 1,534 H&E kidney biopsy slides from 476 KPMP participants (~5.46M spots; linked clinical and histopathological annotations) (**medRxiv 2026**) [[paper](https://www.medrxiv.org/content/10.64898/2026.11.17.26368273v1)] [[dataset](https://huggingface.co/datasets/ratschlab/KPMP_virtual_spatial_transcriptomics_atlas)] [[code](https://github.com/ratschlab/DeepSpotM)] ![GitHub stars](https://img.shields.io/github/stars/ratschlab/DeepSpotM.svg?logo=github&label=Stars)

- **[KPMP Xenium virtual ST]** KPMP Xenium virtual spatial transcriptomics: DeepSpot-M predicted transcriptome-wide ST for 49 H&E sections of KPMP 10x Xenium kidney biopsies (~1.64M cells; includes the measured Xenium panel) (**medRxiv 2026**) [[paper](https://www.medrxiv.org/content/10.64898/2026.11.17.26368273v1)] [[dataset](https://huggingface.co/datasets/ratschlab/KPMP_Xenium_virtual_spatial_transcriptomics)] [[code](https://github.com/ratschlab/DeepSpotM)] ![GitHub stars](https://img.shields.io/github/stars/ratschlab/DeepSpotM.svg?logo=github&label=Stars)

<details>
<summary><b>More resources (5)</b></summary>

- **[Spatial Perturb-seq]** Spatial perturb-seq data for functional genomics within intact tissue architecture (**Nature Communications 2026**) [[paper](https://www.nature.com/articles/s41467-026-69677-6)] [[code](https://github.com/kimberle9/spatialperturbseq)]

- **[Perturb-FISH]** CRISPR screening with imaging-based spatial transcriptomics (**Cell 2025**) [[paper](https://doi.org/10.1016/j.cell.2025.02.012)]

- **[SPAC-seq]** Uncovering spatially resolved functional genomics with CRISPR screen sequencing: pooled CRISPR screens read out with whole-transcriptome spatial profiling in tumors (**Cell 2026**) [[paper](https://doi.org/10.1016/j.cell.2026.04.049)]

- **[10x Genomics spatial datasets]** Visium, Xenium, and related public spatial transcriptomics example datasets [[datasets](https://www.10xgenomics.com/datasets)]

- **[Vizgen MERFISH datasets]** Public MERFISH example datasets for spatial transcriptomics [[datasets](https://vizgen.com/data-release-program/)]

</details>

<a id="protein-organelle-and-molecular-priors"></a>
### 🧬 Protein, Organelle, and Molecular Priors

- **[Human Protein Atlas]** Subcellular and tissue protein expression atlases [[resource](https://www.proteinatlas.org/)] [[subcellular](https://www.proteinatlas.org/humanproteome/subcellular)] [[paper](https://doi.org/10.1126/science.aal3321)]

- **[OpenCell]** Endogenous protein tagging, localization, and interaction data for human cellular organization (**Science 2022**) [[paper](https://doi.org/10.1126/science.abi6983)] [[dataset](https://registry.opendata.aws/czb-opencell/)]

- **[ProtiCelli]** Proteome-wide image generation resources for human cell protein localization (**bioRxiv 2026**) [[paper](https://doi.org/10.64898/2026.03.31.715748)] [[code](https://github.com/CellProfiling/ProtiCelli)]

<details>
<summary><b>More resources (3)</b></summary>

- **[SubCell]** Proteome-aware microscopy foundation model resources based on HPA images (**bioRxiv 2025**) [[paper](https://doi.org/10.1101/2024.12.06.627299)] [[code](https://github.com/CellProfiling/subcell-embed)]

- **[STRING]** Protein functional association and interaction networks [[resource](https://string-db.org/)] [[paper](https://academic.oup.com/nar/article/53/D1/D730/7903368)]

- **[OmniPath]** Signaling, ligand-receptor, and causal network priors for multi-omics analysis [[resource](https://omnipathdb.org/)] [[paper](https://academic.oup.com/nar/article/54/D1/D652/8326458)]

</details>

<a id="chemical-drug-and-target-resources"></a>
### 💊 Chemical, Drug, and Target Resources

- **[Drug Repurposing Hub]** Curated compound library with targets, mechanisms, and clinical annotations (**Nature Medicine 2017**) [[paper](https://www.nature.com/articles/nm.4306)] [[resource](https://clue.io/repurposing)]

- **[DepMap/CCLE/PRISM]** Cancer dependency, molecular profile, and drug-response resources for cell-line perturbation modeling [[resource](https://depmap.org/portal/)] [[paper](https://www.nature.com/articles/s41568-024-00763-x)]

- **[ChEMBL]** Drug-like molecules, bioactivities, targets, and assays [[resource](https://www.ebi.ac.uk/chembl/)] [[paper](https://academic.oup.com/nar/article/52/D1/D1180/7337608)]

<details>
<summary><b>More resources (2)</b></summary>

- **[BindingDB]** Protein-small molecule binding affinity knowledgebase [[resource](https://www.bindingdb.org/)] [[paper](https://academic.oup.com/nar/article/53/D1/D1633/7906836)]

- **[PubChem]** Compound identifiers, structures, assays, and bioactivity records [[resource](https://pubchem.ncbi.nlm.nih.gov/)] [[paper](https://academic.oup.com/nar/article/51/D1/D1373/6777787)]

</details>

<a id="challenges-and-competitions"></a>
## 🏆 Challenges and Competitions

Time-boxed competitions with hidden test sets and live leaderboards. Both entries below ask a version of the same question, whether a model can predict cell state under perturbation, at two different biological scales: cultured cell lines for the Arc challenge, a developing embryo for the NeurIPS one. Their current deadlines are mirrored at the top of [News](#news). [Earlier community challenges](#earlier-community-challenges) lists the closed competitions whose datasets and lessons these build on.

<a id="virtual-cell-challenge-arc-institute"></a>
### 🧪 Virtual Cell Challenge (Arc Institute)

The Virtual Cell Challenge (VCC) is Arc Institute's annual AI virtual cell competition, explicitly modeled on CASP: every edition generates a fresh perturbation benchmark, keeps the test split hidden, and runs a live leaderboard. Two editions have run so far. Note that [virtualcellchallenge.org](https://virtualcellchallenge.org/) now serves the current 2026 edition, so the 2025 links below point to Arc's archived posts rather than to the challenge site.

#### 1st Edition (2025)

- **Question**: can a computational model stand in for a real Perturb-seq experiment?

- **Task**: predict the single-cell transcriptional response to held-out CRISPRi gene knockdowns, in a cell context deliberately chosen to sit off the training distribution of existing foundation models.

- **Data**: a newly generated Perturb-seq dataset of about 300,000 H1 human embryonic stem cells (H1 hESC) covering 300 genetic perturbations, produced with 10x Genomics Flex chemistry and released in segments for training, validation, and testing.

- **Metrics**: Perturbation Discrimination Score (PDS), Differential Expression Score (DES), and Mean Absolute Error (MAE), implemented in Arc's `cell-eval` suite. A Generalist Prize introduced during the competition re-ranked the 50 top-scoring final entries on the average rank across seven metrics: the three challenge metrics plus four from the STATE model paper (Pearson delta, Spearman correlation of log fold change, AUPRC, and Spearman correlation of effect size).

- **Timeline and scale**: registration opened on 26 June 2025, winners were announced on 6 December 2025 at NeurIPS 2025. Over 5,000 people registered from 114 countries, over 1,200 teams submitted results, and over 300 teams made final submissions.

- **Winners**:
  - 1st place, $100k: **BM_xTVC** (BioMap Research), entry `xTrimoSCPerturb`, a hybrid of deep learning with classical statistical features, protein embeddings, and curated public data.
  - 2nd place, $50k: **XLearning Lab** (Sichuan University, Tianfu Jincheng Lab), a metric-driven conditional generation framework over pseudo-bulk representations.
  - 3rd place, $25k: **Outlier** (UChicago, Dartmouth, HKU), entry `TransPert`, cross-cell-line prediction from summary-level statistics with similarity-aware aggregation and global linear scaling.
  - Generalist Prize, $100k: **Altos Labs** (Institute of Computation), entry `go-with-the-flow`, a flow matching generative model that learns time-dependent dynamics directly in gene expression space.

- **Reported takeaway**: the winning entries all paired deep learning with classical statistical features. Arc's own wrap-up states that pure end-to-end neural networks did not yet outperform hybrid models. As of this entry none of the four winning entries has released code or a methods paper; the `TransPert` manuscript is described as forthcoming.

- **[Launch]** Arc Institute launches its inaugural virtual cell competition (**Arc Institute 2025**) [[announcement](https://arcinstitute.org/news/virtual-cell-challenge-2025)]

- **[Commentary]** Virtual Cell Challenge: Toward a Turing Test for the Virtual Cell (**Cell Commentary 2025**) [[paper](https://www.cell.com/cell/fulltext/S0092-8674(25)00675-0)]

- **[Data]** Behind the Data of the Virtual Cell Challenge (**Arc Institute 2025**) [[post](https://arcinstitute.org/news/behind-the-data-virtual-cell-challenge)]

- **[Results]** Virtual Cell Challenge 2025 Wrap-Up: Winners and Reflections (**Arc Institute 2025**) [[post](https://arcinstitute.org/news/virtual-cell-challenge-2025-wrap-up)]

- **[Evaluation Code]** cell-eval: the metrics suite used to score submissions [[code](https://github.com/ArcInstitute/cell-eval)] ![GitHub stars](https://img.shields.io/github/stars/ArcInstitute/cell-eval.svg?logo=github&label=Stars)

- **[Metric Analysis]** Effects of Distance Metrics and Scaling on the Perturbation Discrimination Score (**arXiv 2025**) [[paper](https://arxiv.org/abs/2511.16954)]

#### 2nd Edition (2026)

The second edition was hosted at [virtualcellchallenge.org](https://virtualcellchallenge.org/), sponsored by NVIDIA, 10x Genomics, and Ultima Genomics. The task specifications below come from the challenge homepage, its [Evaluation page](https://virtualcellchallenge.org/evaluation) and accompanying *Cell* paper; the final results were announced by Arc Institute on 19 November 2026.

- **Question**: does a perturbation model transfer to cell contexts in which it has never seen a perturbation?

- **Task**: multi-context generalization and zero-shot prediction. Participants predict how multiple cell lines respond to specified gene knockdowns, given only non-targeting control profiles for those lines. Predictions are scored against new experimental perturbation data that Arc generates from those cell lines and that no submitted model has trained on.

- **Data**: no net-new training dataset this year. Arc ran CRISPRi Perturb-seq with 10x Flex in six cell lines from different tissues. Participants receive only non-targeting control profiles (18,400 control cells per context: 46 guides × 400 cells) for three anonymized validation contexts (A–C), together with the 300 CRISPRi knockdowns to predict in each; the final test set uses a new 300-perturbation panel in three different contexts (D–F). Participants may train on the H1 hESC data from the 2025 edition plus any other public or private data.

- **Submission format**: one `.vcc` file (an AnnData wrapper built with the `vcc` CLI) covering all three contexts, 400 predicted cells per perturbation, raw counts over 18,533 genes; two scored submissions per team per day.

- **Metrics**: six metrics scored by [`cell-eval2`](https://github.com/ArcInstitute/cell-eval2) on its `vcc2026` profile: perturbation discrimination (`pds`), expression accuracy (`mse`), DE log-fold-change accuracy (`nmae`), DE direction fidelity (`fid`), DE direction reach (`reach`), and DE significance overlap (`jac`); the perturbed gene itself is excluded. Each metric is reference-scaled within its context, with 0 = the cell-context mean baseline and 1 = a real replicate experiment (mean of five disjoint half-splits), so scores above 1 and below 0 are both possible. The overall score is the unweighted mean over six metrics × three contexts. Validation and final-test scores are not comparable, and final-test scores stay hidden until winners are announced. This is a substantial revision of the 2025 PDS/DES/MAE scheme.

- **Submission policy**: entries do not require open weights or code. Arc frames this as a deliberate choice to encourage industry participation alongside academia and individual entrants. It also makes this edition less reproducible than the 2025 one, so treat leaderboard positions as claims rather than as verifiable results.

- **Timeline**: registration opened 4 August 2026, submissions and the live leaderboard opened 20 August 2026, the final test set was released 22 October 2026, submissions closed 5 November 2026, and winners were announced 19 November 2026.

- **Prizes**: the top three models win prizes valued at $100,000, $50,000, and $25,000, each half cash and half NVIDIA Brev credits.

- **Final results (19 November 2026)**: **BioInsight AI Lab (Illumina)** placed first with its CellularAI Algorithm (0.4399), followed by **FlowState** (0.3348) and **X-team (Xaira Therapeutics)** (0.3263). The composite score is normalized between the cell-context mean (0) and an experimental replicate reference (1); it is **not** a 44% accuracy rate. The winning systems relied heavily on transferring perturbation responses from related public screens. Illumina has since released the winning method as open-source code (Apache-2.0); a full run needs Illumina's access-controlled Billion Cell Atlas training summaries, so it cannot be reproduced end to end from public data. [[Official winners and evaluation](https://arcinstitute.org/news/virtual-cell-challenge-2026-wrap-up)] [[CellularAI code](https://github.com/Illumina/CellularAI)]

- **[Homepage]** Virtual Cell Challenge (**Arc Institute 2026**) [[homepage](https://virtualcellchallenge.org/)] [[Virtual Cell Initiative](https://arcinstitute.org/virtual-cell-initiative)]

- **[Paper]** Virtual Cell Challenge 2026: Benchmarking zero-shot generalization across cellular contexts (**Cell 2026**) [[paper](https://doi.org/10.1016/j.cell.2026.08.004)]

- **[Evaluation Code]** cell-eval2: GPU-accelerated scorer and the `vcc2026` metric specification [[code](https://github.com/ArcInstitute/cell-eval2)] ![GitHub stars](https://img.shields.io/github/stars/ArcInstitute/cell-eval2.svg?logo=github&label=Stars) [[metric spec](https://github.com/ArcInstitute/cell-eval2/blob/main/docs/vcc2026_metrics/vcc2026-metrics.pdf)]

- **[Metric Paper]** Model evaluation metrics of Virtual Cell Challenge 2026: the reasoning behind the six `vcc2026` metrics, their calibration on a repeat of the experiment, and checks that the 2025 shortcut solutions no longer raise the score (**bioRxiv 2026**) [[preprint](https://doi.org/10.64898/2026.11.17.767214)]

- **[Community Baseline]** zero-shot-perturbation: an open, reproducible transfer baseline for the 2026 task (average the same knockdown's response across six public CRISPRi screens, restore the magnitude; validation rank 433, overall 0.137 in Oct 2026) with a leave-one-line-out benchmark scored by `cell-eval2`, a fast pseudobulk evaluator, and noise- and transfer-ceiling code that bounds what any transfer model can reach [[code](https://github.com/MMatinGerami/zero-shot-perturbation)] ![GitHub stars](https://img.shields.io/github/stars/MMatinGerami/zero-shot-perturbation.svg?logo=github&label=Stars)

<a id="virtual-embryo-challenge-neurips-2026"></a>
### 🐣 Virtual Embryo Challenge (NeurIPS 2026)

The Virtual Embryo Challenge is a NeurIPS 2026 Competition Track entry organized by the Qiu Lab at Stanford with Harvard, UC San Diego, MBZUAI, Carnegie Mellon, GenBio AI, and Vizgen. It moves the perturbation question from cultured cell lines into a developing embryo, and scores prediction across developmental time, 3D position, and gene knockout. Challenge status and final results were refreshed from the official pages on 22 December 2026.

- **Question**: can a generative model predict how an embryo takes shape across space, scale, time, and perturbation?

- **Tasks**: three, scored on shared hidden test sets. Temporal: predict gene-expression distributions at later developmental stages (train on E8.5 and E9.5, validate on E10.5, hidden test at E12.5). Spatial-temporal: jointly predict expression and 3D location across scales, scored separately on the heart and on the whole embryo. Perturbation: predict a held-out knockout from wild-type development plus one observed perturbation (Mab21l2 knockout for training, Gata4 for validation, β-catenin as the hidden test).

- **Data**: one MERFISH resource covering whole embryos and a heart-focused subset, about 1M cells across 11 time points from E6.75 to E12.5. The challenge page says "mammalian" without naming the species; the companion [Virtual Embryo atlas](https://virtualembryo.ai/) is mouse, indexed by Theiler stage.

- **Tracks**: two, scored separately on identical hidden test sets. The Human Team follows a conventional ML competition workflow. The Agent Team requires the run to belong to the coding agent or LLM-driven system: a human may write the initial prompt, but may not inspect intermediate results and feed judgement back in. Because both tracks are scored on the same held-out data, the agent track is a direct comparison against human-designed pipelines.

- **Metrics**: task-specific biological scores are normalized to a reference floor (50) and a split-half experimental reference (100), with an upper cap of 100; scores are not percentages of accuracy. Both tracks use the same hidden test sets. See the [evaluation page](https://virtualembryo.ai/challenge/evaluation) and [leaderboard scoring notes](https://virtualembryo.ai/challenge/leaderboard).

- **Timeline**: portal opened 10 August 2026; starter kit and reference baselines released 15 August; P3 opened 27 October; final submissions closed 25 November at 23:59 AoE (26 November, 12:00 UTC); official evaluation began 26 November. Provisional results were published on 7 December with appeals open until 10 December, and the final list was announced at NeurIPS on **12 December 2026**. [[Official timeline](https://virtualembryo.ai/challenge/timeline)]

- **Final results (12 December 2026)**: total score = T1 + mean of the two T2 scores + T3. [[Final leaderboard](https://virtualembryo.ai/challenge/leaderboard)] [[Rules](https://virtualembryo.ai/challenge/rules)]
  - Human Team track: 1st **Bat** (219.67); 2nd **ratec** (218.72) and **The Null Hypothesis** (214.11); 3rd **Eternal Existence** (213.22), **TeamDino** (211.39) and **maryambani** (209.34).
  - Agent Team track: 1st **JLShen** (215.47); 2nd **ChickenAssassin** (207.92) and **idle_gpu** (204.92); 3rd **Rafael** (204.87), **qingshan** (199.44) and **SynthSystem** (198.71).

- **Reading the ranking**: the organizers reviewed entries before finalizing the list. By submitted score, the winning entries stood 65th on the Human Team board and 22nd on the Agent Team board. The organizers report that all 64 higher-scoring Human Team entries and 20 of the 21 higher-scoring Agent Team entries belonged to groups of linked accounts; the remaining one could not be verified. The raw leaderboard order is therefore not the result.

- **Prizes**: $112K total from the Laude Institute Moonshots Seed Grant, split into $54K in winner prizes ($27K per track: one $8K first, two $5K second, and three $3K third prizes), an $8K Generality Award for the best single architecture that answers more than one task, $30K in travel awards, and a $20K Community Contribution Award.

- **[Homepage]** The Virtual Embryo Challenge: Generative Modeling of Embryogenesis Across Space, Scale and Time (**NeurIPS 2026 Competition Track**) [[homepage](https://virtualembryo.ai/challenge)] [[atlas](https://virtualembryo.ai/)] [[NeurIPS announcement](https://blog.neurips.cc/2026/07/28/neurips-2026-competitions-announced/)]

- **[Background]** Towards Predictive Virtual Embryos with Genomics and AI (**Nature Methods 2026**) [[paper](https://doi.org/10.1038/s41592-026-03055-4)]

<a id="earlier-community-challenges"></a>
### 🗂️ Earlier Community Challenges

Closed competitions that are still useful for their datasets, baselines, and lessons about evaluation. Most were hosted by [Open Problems in Single-Cell Analysis](https://openproblems.bio/), whose living benchmark is described in [Luecken et al., Nature Biotechnology 2025](https://www.nature.com/articles/s41587-025-02694-w).

- **[NeurIPS 2023]** Single-cell perturbation prediction: generalizing experimental interventions to unseen contexts (**Open Problems · Kaggle 2023**): predict small-molecule responses in held-out PBMC cell types; the resulting 146-compound dataset and benchmark became OP3. [[event](https://openproblems.bio/events/2023-08_neurips/)] [[Kaggle](https://www.kaggle.com/competitions/open-problems-single-cell-perturbations)] [[benchmark paper](https://doi.org/10.52202/079017-0650)] [[dataset](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE279945)]

- **[NeurIPS 2022]** Multimodal Single-Cell Integration Across Time, Individuals, and Batches (**Open Problems · Kaggle 2022**): predict one modality from another in a 300,000-cell CD34+ hematopoietic stem and progenitor time course, with the test set taken from a later time point than any training data. [[event](https://openproblems.bio/events/2022-08_neurips)] [[Kaggle](https://www.kaggle.com/competitions/open-problems-multimodal)]

- **[NeurIPS 2021]** Multimodal Single-Cell Data Integration (**Open Problems 2021**): modality prediction, modality matching, and joint embedding on bone-marrow CITE-seq and Multiome data. [[event](https://openproblems.bio/events/2021-09_neurips)] [[results paper](https://proceedings.mlr.press/v176/lance22a.html)] [[dataset paper](https://datasets-benchmarks-proceedings.neurips.cc/paper/2021/hash/158f3069a435b314a80bdcb024f8e422-Abstract-round2.html)]

- **[Schmidt Center]** Cancer Immunotherapy Grand Data Science Challenge (**Broad Institute 2023**): predict the effects of held-out T-cell gene knockouts from in vivo Perturb-seq and propose new perturbations; the Hacohen Lab then tested predictions in mouse models. [[challenge](https://www.ericandwendyschmidtcenter.org/cancer-immunotherapy-grand-data-science-challenge)] [[results preprint](https://doi.org/10.64898/2026.05.21.726863)]

- **[Schmidt Center × CrunchDAO]** Obesity ML Competition (**Broad Institute 2025–2026**): predict how CRISPR perturbations shift adipocytes between energy-storing and energy-burning states from single-cell data, in three rounds from December 2025 to July 2026; submissions are closed and top models are slated for lab testing. [[challenge](https://ericandwendyschmidtcenter.org/ml-competitions/obesity-ml-competition)] [[CrunchDAO](https://hub.crunchdao.com/competitions/broad-obesity-1)]

<a id="reports-and-blogs"></a>
## 📝 Reports and Blogs

- **[Announcement]** International, cross-sector collaboration commits nearly $2 billion to build foundational data for AI models to predict and treat disease: Biohub's Virtual Biology Initiative, with DOE, NIH, Google DeepMind, Isomorphic Labs and Meta (**© by Biohub 2026**) [[announcement](https://biohub.org/news/virtual-biology-initiative-expansion/)] [[DOE release](https://www.energy.gov/science/articles/doe-nih-and-biohub-partner-build-foundational-data-predictive-biological-super)]

- **[Symposium]** AI Proteomics and Virtual Cell (**© by Westlake University 2025**) [[media](https://mp.weixin.qq.com/s/45Evl-tKw9DAY8xdcWSlPg)] [[中文解读](https://mp.weixin.qq.com/s/efB7nMeXLjxEqpfbhv8AWg?scene=1)]

- **[Report]** Projections at the Frontier: Snapshot 2025 (**© by Decoding Bio's Team 2025**) [[slide](https://drive.google.com/file/d/15ku6sly5P9yjehvMnfrija8F2oFl7koR/view)] [[中文解读](https://mp.weixin.qq.com/s/XMtP2LZJIAl6a3nDsw-AEQ?scene=1&click_id=10)]

- **[Post]** Chan Zuckerberg Initiative's rBio Uses Virtual Cells to Train AI, Bypassing Lab Work (**© by Michael Nuñez 2025**) [[blog](https://venturebeat.com/ai/chan-zuckerberg-initiatives-rbio-uses-virtual-cells-to-train-ai-bypassing-lab-work)]

<details>
<summary><b>More reports and blogs (5)</b></summary>

- **[Blog]** AI's Next Frontier: Modeling Life Itself (**© by Chan Zuckerberg Initiative 2025**) [[blog](https://www.freethink.com/artificial-intelligence/virtual-cells)] [[中文解读](https://mp.weixin.qq.com/s/nVJDT3LqzRY6QZUU6odNLQ)]

- **[Blog]** The State of Research on Virtual Cell Modeling (**© by Will Connell 2025**) [[blog](https://behindbioml.substack.com/p/the-state-of-research-on-virtual)]

- **[Blog]** What Are Virtual Cells? Learning "Universal Representations" of Life's Fundamental Unit (**© by Elliot Hershberg 2025**) [[blog](https://centuryofbio.com/p/virtual-cell)]

- **[中文 Blog]** 什么是虚拟细胞：AI 生物学的“登月时刻”和“苦涩教训” (**© by 范阳 2025**) [[blog](https://mp.weixin.qq.com/s/vmXIwW1XNCOVinI31Eh1Bw)]

- **[Introduction]** Virtual Cells (**© by Udara Jay 2025**) [[blog](https://udara.io/science/virtual-cells)]

</details>

<a id="videos"></a>
## 🎥 Videos

- **[Arc Institute]** Predicting Cellular Responses to Perturbation across Diverse Contexts with STATE [[YouTube](https://www.youtube.com/watch?v=rPWzpPf-3N0)]

- **[Valence Labs]** Virtual Cells: Predict, Explain, Discover [[YouTube](https://www.youtube.com/watch?v=QSfVjsa1i4g)]

- **[EPFL]** Virtual Cells and Digital Twins: AI in Personalized Medicine [[YouTube](https://www.youtube.com/watch?v=AJL7fMYvCKE)]

<details>
<summary><b>More videos (4)</b></summary>

- **[SciLifeLab]** Emma Lundberg: AI Virtual Cells Could Revolutionize Biological Science [[YouTube](https://www.youtube.com/watch?v=Ifc1FDdDlvw)]

- **[Chan Zuckerberg Initiative]** AI Virtual Cell Models: How AI is Accelerating Science [[YouTube](https://www.youtube.com/watch?v=bzSdgzDVpq4)]

- **[Chan Zuckerberg Initiative]** CZI's Vision for AI-Powered "Virtual Cells" [[YouTube](https://www.youtube.com/watch?v=DxVL0oVMr60)]

- **[Podcast]** Google DeepMind CEO: We Want to Build a Virtual Cell [[YouTube](https://www.youtube.com/watch?v=CEOOMYxMvY4)]

</details>

<a id="historical-and-foundational-works"></a>
## 🕰️ Historical and Foundational Works

- **[HPA Cell Atlas]** `[Morphology]` A subcellular map of the human proteome (**Science 2017**) [[paper](https://doi.org/10.1126/science.aal3321)] [[resource](https://www.proteinatlas.org/humanproteome/subcellular)]

- **[OpenCell]** `[Morphology]` OpenCell: Endogenous tagging for the cartography of human cellular organization (**Science 2022**) [[paper](https://doi.org/10.1126/science.abi6983)] [[dataset](https://registry.opendata.aws/czb-opencell/)]

- **[Genome-scale Perturb-seq]** `[Perturbation]` Mapping information-rich genotype-phenotype landscapes with genome-scale Perturb-seq (**Cell 2022**) [[paper](https://doi.org/10.1016/j.cell.2022.05.013)] [[code](https://github.com/thomasmaxwellnorman/Perturbseq_GI)]

- **[GEARS]** `[Perturbation]` Predicting transcriptional outcomes of novel multigene perturbations with GEARS (**Nature Biotechnology 2023**) [[paper](https://www.nature.com/articles/s41587-023-01905-6)] [[code](https://github.com/snap-stanford/GEARS)] ![GitHub stars](https://img.shields.io/github/stars/snap-stanford/GEARS.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/snap-stanford/GEARS)]

- **[Geneformer]** `[Foundation Model]` Transfer Learning Enables Predictions in Network Biology (**Nature 2023**) [[paper](https://doi.org/10.1038/s41586-023-06139-9)] [[code](https://huggingface.co/ctheodoris/Geneformer)] [[documentation](https://geneformer.readthedocs.io/)]

- **[CellOT]** `[Perturbation]` Learning Single-Cell Perturbation Responses Using Neural Optimal Transport (**Nature Methods 2023**) [[paper](https://www.nature.com/articles/s41592-023-01969-x)] [[code](https://github.com/bunnech/cellot)] ![GitHub stars](https://img.shields.io/github/stars/bunnech/cellot.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/bunnech/cellot)]

<details>
<summary><b>More historical and foundational works (23)</b></summary>

- **[CPA]** `[Perturbation]` Predicting cellular responses to complex perturbations in high-throughput screens (**Molecular Systems Biology 2023**) [[paper](https://doi.org/10.15252/msb.202211517)] [[code](https://github.com/theislab/cpa)] ![GitHub stars](https://img.shields.io/github/stars/theislab/cpa.svg?logo=github&label=Stars)

- **[CellOracle]** `[Gene Regulation]` `[Perturbation]` Dissecting cell identity via network inference and in silico gene perturbation (**Nature 2023**) [[paper](https://doi.org/10.1038/s41586-022-05688-9)] [[code](https://github.com/morris-lab/CellOracle)] ![GitHub stars](https://img.shields.io/github/stars/morris-lab/CellOracle.svg?logo=github&label=Stars)

- **[chemCPA]** `[Perturbation]` Predicting Cellular Responses to Novel Drug Perturbations at a Single-Cell Resolution (**NeurIPS 2022**) [[paper](https://proceedings.neurips.cc/paper_files/paper/2022/hash/aa933b5abc1be30baece1d230ec575a7-Abstract-Conference.html)] [[code](https://github.com/theislab/chemCPA)] ![GitHub stars](https://img.shields.io/github/stars/theislab/chemCPA.svg?logo=github&label=Stars)

- **[scBERT]** `[Foundation Model]` scBERT as a large-scale pretrained deep language model for cell type annotation of single-cell RNA-seq data (**Nature Machine Intelligence 2022**) [[paper](https://doi.org/10.1038/s42256-022-00534-z)] [[code](https://github.com/TencentAILabHealthcare/scBERT)] ![GitHub stars](https://img.shields.io/github/stars/TencentAILabHealthcare/scBERT.svg?logo=github&label=Stars)

- **[Review]** `[Perturbation]` Machine learning for perturbational single-cell omics (**Cell Systems 2021**) [[paper](https://doi.org/10.1016/j.cels.2021.05.016)]

- **[scGen]** `[Perturbation]` scGen predicts single-cell perturbation responses (**Nature Methods 2019**) [[paper](https://doi.org/10.1038/s41592-019-0494-8)] [[code](https://github.com/theislab/scgen)] ![GitHub stars](https://img.shields.io/github/stars/theislab/scgen.svg?logo=github&label=Stars)

- **[Norman 2019]** `[Perturbation]` Exploring genetic interaction manifolds constructed from rich single-cell phenotypes (**Science 2019**) [[paper](https://doi.org/10.1126/science.aax4438)] [[dataset](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE133344)]

- **[scVI]** `[Representation Learning]` Deep generative modeling for single-cell transcriptomics (**Nature Methods 2018**) [[paper](https://doi.org/10.1038/s41592-018-0229-2)] [[code](https://github.com/scverse/scvi-tools)] ![GitHub stars](https://img.shields.io/github/stars/scverse/scvi-tools.svg?logo=github&label=Stars)

- **[Perturb-seq 2016]** `[Perturbation]` Perturb-Seq: Dissecting Molecular Circuits with Scalable Single-Cell RNA Profiling of Pooled Genetic Screens (**Cell 2016**) [[paper](https://doi.org/10.1016/j.cell.2016.11.038)] · companion: A Multiplexed Single-Cell CRISPR Screening Platform Enables Systematic Dissection of the Unfolded Protein Response (**Cell 2016**) [[paper](https://doi.org/10.1016/j.cell.2016.11.048)] [[dataset](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE90546)]

- **[tGPT]** `[Foundation Model]` Generative Pretraining from Large-Scale Transcriptomes for Single-Cell Deciphering (**iScience 2023**) [[paper](https://doi.org/10.1016/j.isci.2023.106536)] [[code](https://github.com/deeplearningplus/tGPT)] ![GitHub stars](https://img.shields.io/github/stars/deeplearningplus/tGPT.svg?logo=github&label=Stars) [[ask deepwiki](https://deepwiki.com/deeplearningplus/tGPT)]

- `[Virtual Cell]` Building the Next Generation of Virtual Cells to Understand Cellular Biology (**Biophysical Journal 2023**) [[paper](https://doi.org/10.1016/j.bpj.2023.04.006)]

- **[Research Highlight]** `[Virtual Cell]` Simulating a Whole Cell (**Nature Methods 2022**) [[paper](https://doi.org/10.1038/s41592-022-01429-y)]

- **[sciPENN]** `[Protein]` A Multi-Use Deep Learning Method for CITE-seq and Single-Cell RNA-seq Data Integration with Cell Surface Protein Prediction and Imputation (**Nature Machine Intelligence 2022**) [[paper](https://doi.org/10.1038/s42256-022-00545-w)] [[code](https://github.com/jlakkis/sciPENN)] ![GitHub stars](https://img.shields.io/github/stars/jlakkis/sciPENN.svg?logo=github&label=Stars)

- **[totalVI]** `[Protein]` Joint Probabilistic Modeling of Single-Cell Multi-Omic Data with totalVI (**Nature Methods 2021**) [[paper](https://doi.org/10.1038/s41592-020-01050-x)] [[code](https://github.com/scverse/scvi-tools)] ![GitHub stars](https://img.shields.io/github/stars/scverse/scvi-tools.svg?logo=github&label=Stars)

- **[cTP-net]** `[Protein]` Surface Protein Imputation from Single Cell Transcriptomes by Deep Neural Networks (**Nature Communications 2020**) [[paper](https://doi.org/10.1038/s41467-020-14391-0)] [[code](https://github.com/zhouzilu/cTPnet)] ![GitHub stars](https://img.shields.io/github/stars/zhouzilu/cTPnet.svg?logo=github&label=Stars)

- **[CITE-seq]** `[Protein]` Simultaneous Epitope and Transcriptome Measurement in Single Cells (**Nature Methods 2017**) [[paper](https://doi.org/10.1038/nmeth.4380)]

- **[Comment]** Personalized Medicine: Time for One-Person Trials (**Nature Comment 2015**) [[paper](https://doi.org/10.1038/520609a)]

- **[Theory]** `[Virtual Cell]` A Whole-Cell Computational Model Predicts Phenotype from Genotype (**Cell 2012**) [[paper](https://doi.org/10.1016/j.cell.2012.05.044)]

- **[Virtual Cell]** The Virtual Cell - A Candidate Co-Ordinator for "Middle-Out" Modelling of Biological Systems (**BIB 2009**) [[paper](https://doi.org/10.1093/bib/bbp010)]

- **[VCell 7.7]** `[Virtual Cell]` Virtual Cell Modelling and Simulation Software Environment (**IET Systems Biology 2008**) [[paper](https://doi.org/10.1049/iet-syb:20080102)] [[software](https://vcell.org/)]

- Quantitative Cell Biology with the Virtual Cell (**Trends in Cell Biology 2003**) [[paper](https://doi.org/10.1016/j.tcb.2003.09.002)]

- **[Review]** The Virtual Cell: A Software Environment for Computational Cell Biology (**Trends in Biotechnology 2001**) [[paper](https://doi.org/10.1016/S0167-7799(01)01740-1)]

- **[Opinion]** Whole-Cell Simulation: A Grand Challenge of the 21st Century (**Trends in Biotechnology 2001**) [[paper](https://doi.org/10.1016/S0167-7799(01)01636-5)]

</details>

<a id="related-resources"></a>
## 🔗 Related Resources

- **[Virtual Cell Challenge]** Official challenge site for evaluation and community updates [[homepage](https://virtualcellchallenge.org/)]

- **[Virtual Embryo]** Interactive mouse development atlas with 3D reconstructions, annotated sections, and open REST and MCP endpoints [[site](https://virtualembryo.ai/)] [[challenge](https://virtualembryo.ai/challenge)]

- **[Arc Virtual Cell Atlas]** Large-scale perturbation atlas and codebase from Arc Institute [[repo](https://github.com/ArcInstitute/arc-virtual-cell-atlas)]

- **[VCell Software]** Long-running software environment for computational cell biology [[site](https://vcell.org/)]

- **[Noetik OCTO-vc]** Technical report and demo for virtual cells in tissue [[report](https://www.noetik.ai/octo-vc)] [[demo](https://celleporter.noetik.ai/)]

- **[Tahoe-100M vs. SEA-AD Notebook]** Worked notebook that reads Tahoe-100M's pseudobulk differential-expression tables for its three glial lines (H4, SW 1088, A-172) and scores all 379 drugs against the SEA-AD astrocyte signature of Alzheimer's progression; it then shows the reversal score mostly tracks one ribosomal-gene growth axis (Spearman -0.89), so a high score is not evidence of efficacy [[repo](https://github.com/Scigantic/tahoe-seaad-alzheimers)]

- **[CellGemma, measured]** Independent, CPU-only checks of what Google DeepMind's CellGemma (`google/cellgemma-e4b`) outputs depend on: a gene's rank in the emitted list moves the decoded expression change 17–23 times more than the cell's baseline expression, the length of the list can flip its sign, and in a human iPSC-neuron CRISPRi evaluation set two halves of the same cells barely agree (median r = +0.002); scripts and stored runs are included so each number can be rechecked without a GPU; not peer reviewed [[repo](https://github.com/alex00010/cellgemma-measured)] [[preprint (Zenodo)](https://doi.org/10.5281/zenodo.24943842)]

- **[Vitiligo Initiative — CellGemma & EmbeddingGemma Primary Human Skin Audits]** Pre-registered (SHA-256) evaluations of Google DeepMind's CellGemma (`google/cellgemma-e4b`, 8 of 13 decoders) and EmbeddingGemma for Biomedicine (`google/embeddinggemma-biomed`) on primary human vitiligo skin and PBMCs (`GSE272551`, `GSE231794`, `GSE203262`, `GSE298871`): both PBMC cytokine decoders (`parse`, `dong`) reach AUROC 1.000, while 0/12 cancer-line small-molecule decoder runs beat `mean_delta_global` on 3D human pigmented skin despite split-half DEG ceilings of `r_SB = 0.93–0.97`, and frozen `embeddinggemma-biomed` holds 0.8695 AUROC across whole-skin to suction-blister depth shift where PCA-50 drops to 0.6083; scripts, stored outputs, and Zenodo snapshot included; not peer reviewed [[repo](https://github.com/recepsirin/vitiligo-initiative)] [[CellGemma dataset](https://huggingface.co/datasets/re-cep/vitiligo-cellgemma-benchmark)] [[Zenodo](https://doi.org/10.5281/zenodo.25452855)]

<a id="scope"></a>
## 🎯 Scope

Here, **AIVC** stands for **Artificial Intelligence Virtual Cell**, a term popularized by the *Cell* perspective ["How to Build the Virtual Cell with Artificial Intelligence: Priorities and Opportunities."](https://doi.org/10.1016/j.cell.2024.11.015) The repository is intentionally broad but practical: resources that help researchers understand, model, benchmark, or build virtual cells and related cellular foundation models.

- In scope: virtual cell perspectives, perturbation modeling, single-cell and multimodal foundation models, spatial and morphology modeling, biological AI agents, datasets, benchmarks, and community resources closely connected to virtual cell research.
- Also included: adjacent work that is broadly useful for the virtual cell community, especially when it contributes data, evaluation methods, or modeling tools for cellular systems.
- Usually out of scope: generic biomedical AI work with weak cell-modeling relevance, low-confidence secondary sources, broken links, or items that do not add clear value beyond more central references already listed here.

<a id="inclusion-rules"></a>
## ✅ Inclusion Rules

- **Published papers** come only from the journals and conferences listed in [config/venue_policy.json](config/venue_policy.json): leading journals, the main tracks of leading ML conferences, and a short list of solid field journals. CI rejects any other venue.
- **Preprints** are included when they present a new method compared against established baselines, or a new dataset or benchmark. Reviews, perspectives and position papers are added once formally published.
- **Technical reports** from companies and institutes are included when they are first-party and release a model, dataset or code, or report a quantitative evaluation. A blog that announces a listed paper is linked from that paper. Substantive standalone blogs go to [Reports and Blogs](#reports-and-blogs).
- Use primary-source links. Include code, datasets, project pages, or Chinese summaries when they are clearly useful.
- Keep entries concise and broadly reusable for readers who are scanning the field.
- Use the controlled multi-label [taxonomy](docs/taxonomy.md); assign tags from the actual task and evidence, not only model names.

<a id="repository-data"></a>
## 🧰 Repository & Data

These links are mainly for reuse, contribution, and maintenance rather than day-to-day browsing.

- **[Searchable catalog](https://boom5426.github.io/Awesome-Virtual-Cell/)** — filter papers by keyword, year, topic, and publication status.
- **[Curation record](data/curation/2026-09-26.json)** — per-paper tagging rationale, source links and code-association checks.
- **[Structured paper data](data/papers.json)** — machine-readable JSON backing the Research Papers section.
- **[Architecture](docs/architecture.md)** — how structured data, generated views, validation, and automation fit together.
- **[Automation](docs/automation.md)** — how literature updates are proposed and validated.

<a id="contributing"></a>
## 🤝 Contributing

If you want to suggest a paper, dataset, benchmark, blog, or project, open an Issue or Pull Request. Please follow [CONTRIBUTING.md](CONTRIBUTING.md) for the submission format and quality bar.

<a id="star-history"></a>
## ⭐ Star History

<p align="center">
  <a href="https://star-history.com/#Boom5426/Awesome-Virtual-Cell&Date">
    <img src="https://api.star-history.com/svg?repos=Boom5426/Awesome-Virtual-Cell&type=Date" alt="Star History Chart" />
  </a>
</p>



---

## License

This repository's [MITNC-1.0 license](LICENSE) applies only to original material authored by Bo Li (GitHub: `Boom5426`) for which he holds the relevant copyright and authority to license it. Upstream and third-party code, papers, datasets, figures, images, community contributions, and coauthor-owned material are excluded and retain their applicable terms.
