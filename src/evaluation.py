"""Evaluation helpers for the 15-case research-curated suite."""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

from src.config import ROOT_DIR, Settings
from src.openai_client import OpenAIService
from src.pipeline import AnalogyForgePipeline
from src.prompts import EVALUATION_SYSTEM, EVALUATION_USER
from src.schemas import AuditAnalysis, EvaluationCase, EvaluationJudgement


def judge_analysis(
    generated: AuditAnalysis,
    case: EvaluationCase,
    settings: Settings,
) -> EvaluationJudgement:
    if not settings.openai_api_key:
        raise RuntimeError("OPENAI_API_KEY is required for evaluation.")
    service = OpenAIService(settings.openai_api_key)
    return service.parse(
        model=settings.evaluation_model,
        system_prompt=EVALUATION_SYSTEM,
        user_prompt=EVALUATION_USER.format(
            case_id=case.case_id,
            reference_json=case.reference_analysis.model_dump_json(indent=2),
            generated_json=generated.model_dump_json(indent=2),
        ),
        schema=EvaluationJudgement,
        reasoning_effort="high",
    )


def run_case(case: EvaluationCase, settings: Settings, test_model: str) -> dict:
    pipeline = AnalogyForgePipeline(settings, test_model=test_model)
    generated = pipeline.audit(
        source=case.source_description,
        target=case.target_description,
        goal=case.goal,
        candidate=case.reference_analysis.candidate,
    )
    judgement = judge_analysis(generated, case, settings)
    return {
        "case_id": case.case_id,
        "title": case.title,
        "category": case.category,
        "generated_analysis": generated.model_dump(mode="json"),
        "judgement": judgement.model_dump(mode="json"),
    }


def save_evaluation_run(results: list[dict], metadata: dict | None = None) -> Path:
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    destination = ROOT_DIR / "data" / "evaluation_runs" / f"run_{timestamp}.json"
    destination.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "metadata": metadata or {},
        "results": results,
    }
    destination.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return destination


def aggregate_results(results: list[dict]) -> dict[str, float]:
    if not results:
        return {}
    names = [
        "relation_extraction",
        "mapping_quality",
        "breakpoint_quality",
        "hypothesis_grounding",
        "overall_score",
    ]
    aggregates: dict[str, float] = {}
    for name in names:
        values = []
        for result in results:
            judgement = result["judgement"]
            value = judgement[name]
            values.append(value["score"] if isinstance(value, dict) else value)
        aggregates[name] = round(sum(values) / len(values), 4)
    aggregates["classification_accuracy"] = round(
        sum(bool(r["judgement"]["classification_match"]) for r in results) / len(results),
        4,
    )
    return aggregates
