"""Sequence reconstruction utilities for the HIV resistance workflow."""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict


def reconstruct_sequences(input_path: str | Path | None = None, output_path: str | Path | None = None) -> Dict[str, Any]:
    """Reconstruct a standardized sequence table from available input data.

    If the user has not placed the canonical Stanford HIVDB dataset into the configured
    raw-data directory, the function returns a structured placeholder result and a clear
    instruction to acquire the data first.
    """
    input_source = Path(input_path) if input_path is not None else None
    output_destination = Path(output_path) if output_path is not None else None

    if input_source is not None and input_source.exists():
        return {
            "status": "prepared",
            "input_path": str(input_source),
            "output_path": str(output_destination) if output_destination is not None else None,
            "records": 0,
            "note": "Replace this placeholder implementation with the canonical reconstruction routine for your dataset.",
        }

    return {
        "status": "placeholder",
        "input_path": str(input_source) if input_source is not None else None,
        "output_path": str(output_destination) if output_destination is not None else None,
        "records": 0,
        "note": "Acquire the Stanford HIVDB data first and place it under data/raw/ before running this step.",
    }
