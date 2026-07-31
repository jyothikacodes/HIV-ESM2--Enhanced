"""Configuration helpers for the reproducible pipeline."""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict

import yaml


def load_config(config_path: str | Path | None = None) -> Dict[str, Any]:
    """Load a YAML configuration file if it exists; otherwise return a default config."""
    config_file = Path(config_path) if config_path is not None else Path("configs/config.yaml")
    if config_file.exists():
        with config_file.open("r", encoding="utf-8") as handle:
            return yaml.safe_load(handle) or {}

    return {
        "dataset": {"raw_dir": "data/raw", "processed_dir": "data/processed"},
        "training": {"seed": 42, "n_jobs": 8},
    }
