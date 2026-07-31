"""Feature ranking utilities for the HIV resistance model."""

from __future__ import annotations

from typing import Any, Dict


def select_features(feature_matrix: Any | None = None) -> Dict[str, Any]:
    """Return a placeholder selection summary for notebooks to call."""
    return {
        "status": "placeholder",
        "selected_features": [],
        "note": "Implement the canonical feature-ranking workflow in this module before publication.",
    }
