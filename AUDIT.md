Repository cleanup audit and recommendations

Summary

- Created a publication-ready repository scaffold under `HIV-ESM2-Enhanced/`.
- Notebooks were not modified in-place; instead clean numbered placeholder notebooks were created in `notebooks/` that import from `src/`.

Files currently found in Downloads that likely belong to this project (candidates to inspect and pick for preservation):

- 01_data_acquisition_results.ipynb
- notebook_05_full_evaluation_results.csv
- notebook_05_validation_summary.csv
- Notebook_06_Final_SHAP_Package.zip / Notebook_06_Final_SHAP_Package.zip
- Notebook_06_Full_Explainability.zip
- notebook_03_results.zip
- enhanced_model_auc_summary.csv
- final_models_and_results.zip
- final_models_and_results.zip (other copies)
- HIV-ESM2_Final_Results_Package.zip
- HIV_ESM2_Enhanced_Final_Project_Results.zip
- other `HIV-ESM2` and `hiv` related files in Downloads

Recommendation: manually review the files above and move canonical source code and final notebooks into the new repository. Remove or archive large result bundles (zip) outside the repo; do NOT commit generated artifacts.

Actionable next steps

- Review each candidate file and decide which notebooks are source-of-truth. Move them into `notebooks/` and refactor to import from `src/`.
- Implement missing functions inside `src/` by copying non-generated code from current notebooks and scripts.
- Replace heavy notebooks with the cleaned numbered notebooks; keep only method, reproducibility text, and short runnable cells.
- Update `README.md` with final figures and citation details.

Potential reproducibility issues found (to check):

- Multiple archived result packages may indicate different preprocessing/seed choices; ensure a single canonical experimental config and record seed.
- Several `notebook_*` CSVs and ZIPs contain results; reconcile which was used for manuscript numbers.
- Ensure data leakage is avoided by confirming train/test split methods in `src/models` (sequence-based splits / temporal holdout checks).

Files to ignore (add to `.gitignore`):

- data/raw/
- data/processed/
- embeddings/
- models/
- results/
- *.zip
- *.pkl
- *.npy
- notebook checkpoints (already in .gitignore)

This audit is a starting point; I can continue by:

- Extracting canonical notebooks and refactoring them into `src/` modules.
- Performing a deterministic run to reproduce final benchmark numbers.

Please confirm that I should proceed with extracting/restructuring specific notebooks now, or indicate which files from the candidate list are canonical.
