"""Load and validate local project datasets."""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

from src.config import ROOT_DIR
from src.schemas import EvaluationCase


def load_evaluation_cases(path: Path | None = None) -> list[EvaluationCase]:
    source_path = path or ROOT_DIR / "data" / "evaluation_cases.json"
    payload = json.loads(source_path.read_text(encoding="utf-8"))
    return [EvaluationCase.model_validate(item) for item in payload]


def get_case(case_id: str) -> EvaluationCase:
    for case in load_evaluation_cases():
        if case.case_id == case_id:
            return case
    raise KeyError(f"Unknown evaluation case: {case_id}")


def load_paper_results() -> pd.DataFrame:
    return pd.read_csv(ROOT_DIR / "data" / "paper_model_results.csv")


def list_evaluation_run_files() -> list[Path]:
    run_dir = ROOT_DIR / "data" / "evaluation_runs"
    return sorted(run_dir.glob("*.json"), reverse=True)
