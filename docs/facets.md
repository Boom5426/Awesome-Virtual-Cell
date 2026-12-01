# Faceted catalog schema

Topics describe **what a paper is about**. Facets provide orthogonal search dimensions for task, modality, perturbation type, generalization regime, and paper type.

## Evidence rule

Current evidence basis: **564 abstract-reviewed**, **22 project-documentation-reviewed**, and **32 title/metadata-only provisional** records. Abstracts are primary. Provisional records do not receive inferred fine-grained perturbation/generalization facets.

| Dimension | Meaning | Controlled values |
| --- | --- | --- |
| `task` | Primary scientific/computational tasks. | Representation Learning · Perturbation Modeling · World Modeling · Dynamics · Gene Regulation · Intervention Design · Evaluation & Measurement · Benchmarking · Scientific Agent · Data Resource · Tooling |
| `modality` | Biological/readout modalities explicitly supported by reviewed evidence. | Transcriptomics · Proteomics · Morphology / Imaging · Spatial · Chromatin / Epigenomics · Sequence · Multimodal |
| `perturbation_type` | Intervention type explicitly supported by abstract/project evidence. | Genetic · Chemical / Drug · Combination |
| `generalization` | Generalization regime explicitly supported by abstract/project evidence. | Unseen Perturbation · Unseen Context · Cross-Dataset · Cross-Species · Zero-Shot |
| `paper_type` | Study/resource form. | Method · Benchmark · Evaluation · Dataset · Review · Tool |

## Coverage

### task

- Perturbation Modeling: 295
- Representation Learning: 232
- Benchmarking: 115
- Evaluation & Measurement: 106
- Gene Regulation: 86
- Dynamics: 65
- Scientific Agent: 60
- Tooling: 56
- Intervention Design: 50
- Data Resource: 38
- World Modeling: 17

### modality

- Transcriptomics: 311
- Multimodal: 146
- Spatial: 112
- Morphology / Imaging: 108
- Proteomics: 49
- Chromatin / Epigenomics: 32
- Sequence: 29

### perturbation_type

- Genetic: 118
- Chemical / Drug: 93
- Combination: 26

### generalization

- Unseen Context: 49
- Unseen Perturbation: 43
- Cross-Dataset: 28
- Zero-Shot: 26
- Cross-Species: 13

### paper_type

- Method: 411
- Benchmark: 114
- Evaluation: 87
- Tool: 53
- Dataset: 37
- Review: 25

Empty facet arrays mean the reviewed evidence did not support a confident assignment.
