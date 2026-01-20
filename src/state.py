"""Streamlit session-state helpers."""

from __future__ import annotations

from typing import Any


DEFAULTS: dict[str, Any] = {
    "candidate_set": None,
    "current_analysis": None,
    "selected_candidate_id": None,
    "input_source": "",
    "input_target": "",
    "input_goal": "Generate a bounded, testable cross-domain hypothesis.",
    "last_evaluation": None,
    "forge_input_mode": "Curated research example",
}


def initialize_state(st_module) -> None:
    for key, value in DEFAULTS.items():
        if key not in st_module.session_state:
            st_module.session_state[key] = value
