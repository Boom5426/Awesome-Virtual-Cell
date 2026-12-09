# Faceted catalog schema

Topics describe **what a paper is about**. Facets provide orthogonal search dimensions for task, modality, perturbation type, generalization regime, and paper type.

## Evidence rule

Current evidence basis: **668 abstract-reviewed**, **23 project-documentation-reviewed**, and **45 title/metadata-only provisional** records. Abstracts are primary. Provisional records do not receive inferred fine-grained perturbation/generalization facets.

| Dimension | Meaning | Controlled values |
| --- | --- | --- |
| `task` | Primary scientific/computational tasks. | Representation Learning · Perturbation Modeling · World Modeling · Dynamics · Gene Regulation · Intervention Design · Evaluation & Measurement · Benchmarking · Scientific Agent · Data Resource · Tooling |
| `modality` | Biological/readout modalities explicitly supported by reviewed evidence. | Transcriptomics · Proteomics · Morphology / Imaging · Spatial · Chromatin / Epigenomics · Sequence · Multimodal |
| `perturbation_type` | Intervention type explicitly supported by abstract/project evidence. | Genetic · Chemical / Drug · Combination |
| `generalization` | Generalization regime explicitly supported by abstract/project evidence. | Unseen Perturbation · Unseen Context · Cross-Dataset · Cross-Species · Zero-Shot |
| `paper_type` | Study/resource form. | Method · Benchmark · Evaluation · Dataset · Review · Tool |

## Coverage

### task

- Perturbation Modeling: 329
- Representation Learning: 264
- Evaluation & Measurement: 134
- Benchmarking: 125
- Gene Regulation: 106
- Dynamics: 85
- Scientific Agent: 67
- Tooling: 67
- Intervention Design: 59
- Data Resource: 47
- World Modeling: 19

### modality

- Transcriptomics: 383
- Multimodal: 183
- Spatial: 139
- Morphology / Imaging: 124
- Proteomics: 58
- Chromatin / Epigenomics: 51
- Sequence: 34

### perturbation_type

- Genetic: 142
- Chemical / Drug: 112
- Combination: 31

### generalization

- Unseen Context: 65
- Unseen Perturbation: 53
- Cross-Dataset: 38
- Zero-Shot: 33
- Cross-Species: 17

### paper_type

- Method: 486
- Benchmark: 123
- Evaluation: 112
- Tool: 66
- Dataset: 46
- Review: 40

Empty facet arrays mean the reviewed evidence did not support a confident assignment.
