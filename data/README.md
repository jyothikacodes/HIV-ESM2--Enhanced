# Data availability and preprocessing

This repository intentionally does not ship the raw HIV resistance datasets.

## Dataset source

The intended source is the Stanford HIV Drug Resistance Database (HIVDB) resource.
Please download the canonical data files from the official HIVDB portal and place them in
this directory structure before running the pipeline:

```text
data/
  raw/
    <stanford-hivdb-files>
  processed/
    <standardized-analysis-tables>
```

## Preprocessing expectations

1. Place the raw HIVDB files in data/raw/.
2. Run the sequence reconstruction step from notebook 02.
3. Generate the processed table used by notebooks 03–07.
4. Keep all generated artifacts outside the repository (for example, in a local outputs/ directory).

## Notes

- Do not commit raw datasets, model checkpoints, embeddings, or generated result files.
- All notebooks should be run against a fixed random seed and documented configuration.
