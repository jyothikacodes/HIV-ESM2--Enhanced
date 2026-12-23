> [!IMPORTANT]
> **This repository is superseded and archived. Do not use its results.**
>
> This was exploratory, early-stage work. Its evaluation used **ungrouped cross-validation**, which does not prevent identical or near-identical HIV sequences from appearing in both training and test folds. Any performance figures in this repository are therefore **optimistically biased and should not be cited**.
>
> The work was redesigned with strict sequence-disjoint splits, matched baselines, multi-seed training, and cluster-bootstrap inference. All current results, code, and documentation live in:
>
> ### → **[jyothikacodes/HIV-ESM2-Research](https://github.com/jyothikacodes/HIV-ESM2-Research)**
>
> This repository is retained read-only for provenance and transparency only.

---

# HIV-ESM2-Enhanced

HIV-ESM2-Enhanced is a reproducible research pipeline for HIV-1 drug resistance prediction using ESM-2 sequence representations. The repository is organized as a publication-ready analysis workflow with modular source code, numbered notebooks, and clear data-handling guidance.

## Scientific motivation

Accurate prediction of HIV-1 drug resistance remains essential for treatment optimization and for understanding how sequence variation changes drug susceptibility. This project uses protein sequence representations derived from ESM-2 to support resistance classification and to provide interpretable model outputs.

## Methodology

1. Acquire the canonical Stanford HIVDB data and place it in local data/raw storage.
2. Reconstruct and standardize the sequence and phenotype tables.
3. Generate ESM-2 embeddings for the curated sequences.
4. Select the most informative features for downstream modeling.
5. Train and evaluate classification models with fixed configuration and documented seeds.
6. Perform explainability analysis and produce an audit summary of benchmark performance.

## Pipeline architecture

- src/preprocessing: dataset manifesting and sequence reconstruction utilities
- src/embeddings: embedding-extraction orchestration
- src/feature_selection: feature ranking and selection helpers
- src/models: training and evaluation entry points
- src/explainability: SHAP-based explainability wrappers
- src/evaluation: benchmark reporting utilities
- notebooks/: numbered notebooks for each pipeline stage
- data/README.md: dataset acquisition and preprocessing instructions
- configs/config.yaml: reproducibility configuration template

## Installation

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

Run the notebooks in order:

1. notebooks/01_data_acquisition.ipynb
2. notebooks/02_sequence_reconstruction.ipynb
3. notebooks/03_esm2_embeddings.ipynb
4. notebooks/04_feature_selection.ipynb
5. notebooks/05_model_training.ipynb
6. notebooks/06_explainability_analysis.ipynb
7. notebooks/07_performance_audit.ipynb

## Dataset acquisition

The repository does not include any raw datasets. Please review [data/README.md](data/README.md) for instructions on obtaining the Stanford HIVDB files and preparing the local data directory.

## Reproducibility guidance

- Keep all generated data, embeddings, weights, and figures outside the repository.
- Use the configuration template in [configs/config.yaml](configs/config.yaml).
- Reproduce results with the same random seed and dependency versions whenever possible.
- Document any deviations in hardware, software, or dataset versioning.

## Citation

Please cite this repository using [CITATION.cff](CITATION.cff) when reusing or extending the workflow.

## License

This project is distributed under the MIT License. See [LICENSE](LICENSE).
