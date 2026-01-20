from collections import Counter

from src.data_loader import load_evaluation_cases


def test_evaluation_suite_is_balanced():
    cases = load_evaluation_cases()
    assert len(cases) == 15
    counts = Counter(case.category for case in cases)
    assert counts == {"strong": 5, "partial": 5, "prototype_trap": 5}


def test_all_reference_cases_have_evidence_and_breakpoints():
    for case in load_evaluation_cases():
        assert len(case.evidence) >= 3
        assert len(case.reference_analysis.breakpoints) >= 2
        assert len(case.reference_analysis.source_graph.relations) >= 4
        assert len(case.reference_analysis.target_graph.relations) >= 4
