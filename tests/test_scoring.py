from src.data_loader import get_case
from src.scoring import ablate_relation, calculate_score_parts, classify_analogy


def test_reference_categories_have_expected_structure_order():
    strong = get_case("S3").reference_analysis.semantic_profile.structural_alignment
    partial = get_case("P4").reference_analysis.semantic_profile.structural_alignment
    trap = get_case("T2").reference_analysis.semantic_profile.structural_alignment
    assert strong > partial > trap


def test_prototype_trap_classification():
    assert classify_analogy(0.3, 0.9) == "Prototype trap"


def test_ablation_returns_valid_scores():
    analysis = get_case("S1").reference_analysis
    relation_id = analysis.source_graph.relations[0].id
    result = ablate_relation(
        analysis.source_graph,
        analysis.mappings,
        analysis.rationale_claims,
        relation_id,
    )
    assert 0 <= result.structural_alignment <= 1
    assert 0 <= result.structural_coverage <= 1
