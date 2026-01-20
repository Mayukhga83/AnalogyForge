"""Run one or all research-curated cases through the live AnalogyForge pipeline."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.config import get_settings
from src.data_loader import get_case, load_evaluation_cases
from src.evaluation import aggregate_results, run_case, save_evaluation_run


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--case", help="Run one case ID, for example S1 or T3")
    group.add_argument("--all", action="store_true", help="Run all 15 cases")
    parser.add_argument(
        "--test-model",
        default="gpt-5.4-mini",
        choices=["gpt-5.4-mini", "gpt-5.4-nano"],
        help="Low-cost model for graph extraction. GPT-5.4 is fixed for critic and judge.",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=None,
        help="Optional case limit when --all is used.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    settings = get_settings(require_api_key=True)
    cases = [get_case(args.case)] if args.case else load_evaluation_cases()
    if args.limit is not None:
        cases = cases[: max(0, args.limit)]

    results: list[dict] = []
    for index, case in enumerate(cases, start=1):
        print(f"[{index}/{len(cases)}] Running {case.case_id}: {case.title}", flush=True)
        try:
            result = run_case(case, settings, args.test_model)
            results.append(result)
            print(
                f"  overall={result['judgement']['overall_score']:.3f} "
                f"classification_match={result['judgement']['classification_match']}",
                flush=True,
            )
        except Exception as exc:
            print(f"  ERROR: {exc}", file=sys.stderr, flush=True)

    if not results:
        print("No cases completed successfully.", file=sys.stderr)
        return 1

    destination = save_evaluation_run(
        results,
        metadata={
            "scope": "full_suite" if args.all else "single_case",
            "requested_cases": len(cases),
            "completed_cases": len(results),
            "test_model": args.test_model,
            "critic_model": settings.agent_model,
            "judge_model": settings.evaluation_model,
            "embedding_model": settings.embedding_model,
        },
    )
    print(f"\nSaved: {destination}")
    print("Aggregates:")
    for metric, value in aggregate_results(results).items():
        print(f"  {metric}: {value:.3f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
