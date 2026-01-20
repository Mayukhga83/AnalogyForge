"""Validate local data and reference integrity without making API calls."""

from __future__ import annotations

import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.data_loader import load_evaluation_cases, load_paper_results


def main() -> int:
    cases = load_evaluation_cases()
    assert len(cases) == 15, f"Expected 15 cases, found {len(cases)}"
    counts = Counter(case.category for case in cases)
    assert counts == {"strong": 5, "partial": 5, "prototype_trap": 5}, counts

    for case in cases:
        analysis = case.reference_analysis
        source_ids = {relation.id for relation in analysis.source_graph.relations}
        target_ids = {relation.id for relation in analysis.target_graph.relations}
        mapping_ids = {mapping.id for mapping in analysis.mappings}

        assert len(case.evidence) >= 3, f"{case.case_id}: insufficient evidence"
        assert len(analysis.breakpoints) >= 2, f"{case.case_id}: insufficient breakpoints"
        assert all(mapping.source_relation_id in source_ids for mapping in analysis.mappings)
        assert all(
            mapping.target_relation_id is None or mapping.target_relation_id in target_ids
            for mapping in analysis.mappings
        )
        assert all(
            mapping_id in mapping_ids
            for claim in analysis.rationale_claims
            for mapping_id in claim.supporting_mapping_ids
        )
        assert all(
            mapping_id in mapping_ids
            for mapping_id in analysis.hypothesis.supporting_mapping_ids
        )
        assert all(
            mapping_id in mapping_ids
            for breakpoint in analysis.breakpoints
            for mapping_id in breakpoint.affected_mapping_ids
        )

    paper = load_paper_results()
    assert not paper.empty
    required = {"model", "rel_knowledge", "context_knowledge", "proto_knowledge"}
    assert required.issubset(paper.columns)

    print("AnalogyForge validation passed")
    print(f"Cases: {len(cases)}")
    print(f"Categories: {dict(counts)}")
    print(f"Paper-result rows: {len(paper)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
