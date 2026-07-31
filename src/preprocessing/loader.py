"""Dataset manifest preparation and acquisition helpers for reproducible runs."""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List


def ensure_directories(raw_dir: str | Path, processed_dir: str | Path) -> tuple[Path, Path]:
    """Create the raw and processed data directories if they do not exist."""
    raw_path = Path(raw_dir)
    processed_path = Path(processed_dir)
    raw_path.mkdir(parents=True, exist_ok=True)
    processed_path.mkdir(parents=True, exist_ok=True)
    return raw_path, processed_path


def describe_expected_files() -> Dict[str, List[str]]:
    """Return the expected data file categories for this pipeline."""
    return {
        "raw": ["HIVDB sequence files", "phenotype tables", "drug-resistance annotations"],
        "processed": ["standardized CSV/Parquet file", "sequence annotations", "train/test split manifest"],
    }


def build_manifest(raw_dir: str | Path, processed_dir: str | Path) -> Dict[str, Any]:
    """Create a lightweight manifest describing the data layout for a reproducible run."""
    raw_path, processed_path = ensure_directories(raw_dir, processed_dir)
    raw_files = sorted([p.name for p in raw_path.iterdir() if p.is_file()]) if raw_path.exists() else []
    processed_files = sorted([p.name for p in processed_path.iterdir() if p.is_file()]) if processed_path.exists() else []

    return {
        "raw_dir": str(raw_path),
        "processed_dir": str(processed_path),
        "raw_files": raw_files,
        "processed_files": processed_files,
        "expected_files": describe_expected_files(),
        "status": "prepared",
    }


def load_dataset_manifest(raw_dir: str | Path, processed_dir: str | Path) -> Dict[str, Any]:
    """Public entry point for notebooks to inspect the data layout before execution."""
    return build_manifest(raw_dir, processed_dir)
