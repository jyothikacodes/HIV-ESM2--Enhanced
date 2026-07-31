"""SHAP-based explainability wrapper for reproducible analyses."""

from __future__ import annotations

from typing import Any, Dict


def compute_shap(model: Any | None = None) -> Dict[str, Any]:
    """Return a placeholder explainability summary for notebook execution."""
    return {
        "status": "placeholder",
        "model_type": type(model).__name__ if model is not None else None,
        "note": "Generate SHAP values locally and do not commit large explainability artifacts.",
    }
