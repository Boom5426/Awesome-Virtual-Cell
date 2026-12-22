# Faceted catalog schema

Topics describe **what a paper is about**. Facets provide orthogonal search dimensions for task, modality, perturbation type, generalization regime, and paper type.

## Evidence rule

Current evidence basis: **972 abstract-reviewed**, **23 project-documentation-reviewed**, and **46 title/metadata-only provisional** records. Abstracts are primary. Provisional records do not receive inferred fine-grained perturbation/generalization facets.

| Dimension | Meaning | Controlled values |
| --- | --- | --- |
| `task` | Primary scientific/computational tasks. | Representation Learning · Perturbation Modeling · World Modeling · Dynamics · Gene Regulation · Intervention Design · Evaluation & Measurement · Benchmarking · Scientific Agent · Data Resource · Tooling |
| `modality` | Biological/readout modalities explicitly supported by reviewed evidence. | Transcriptomics · Proteomics · Morphology / Imaging · Spatial · Chromatin / Epigenomics · Sequence · Multimodal |
| `perturbation_type` | Intervention type explicitly supported by abstract/project evidence. | Genetic · Chemical / Drug · Combination |
| `generalization` | Generalization regime explicitly supported by abstract/project evidence. | Unseen Perturbation · Unseen Context · Cross-Dataset · Cross-Species · Zero-Shot |
| `paper_type` | Study/resource form. | Method · Benchmark · Evaluation · Dataset · Review · Tool |

## Coverage

### task

- Perturbation Modeling: 402
- Representation Learning: 389
- Evaluation & Measurement: 163
- Dynamics: 159
- Benchmarking: 158
- Gene Regulation: 154
- Data Resource: 89
- Scientific Agent: 88
- Tooling: 85
- Intervention Design: 65
- World Modeling: 23

### modality

- Transcriptomics: 616
- Multimodal: 241
- Spatial: 234
- Morphology / Imaging: 201
- Chromatin / Epigenomics: 93
- Proteomics: 86
- Sequence: 36

### perturbation_type

- Genetic: 210
- Chemical / Drug: 144
- Combination: 37

### generalization

- Unseen Context: 76
- Unseen Perturbation: 65
- Zero-Shot: 47
- Cross-Dataset: 43
- Cross-Species: 20

### paper_type

- Method: 738
- Benchmark: 155
- Evaluation: 124
- Dataset: 90
- Tool: 83
- Review: 44

Empty facet arrays mean the reviewed evidence did not support a confident assignment.
