"""Deterministic scoring for relational analogy audits."""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np

from src.schemas import (
    AlignmentType,
    DomainGraph,
    RationaleClaim,
    RelationMapping,
    RelationType,
    SemanticProfile,
)

ALIGNMENT_FACTORS: dict[AlignmentType, float] = {
    AlignmentType.EXACT: 1.0,
    AlignmentType.STRONG: 0.85,
    AlignmentType.PARTIAL: 0.55,
    AlignmentType.METAPHORICAL: 0.30,
    AlignmentType.CONTRADICTORY: 0.0,
    AlignmentType.UNMAPPED: 0.0,
}

DIRECTION_SENSITIVE = {
    RelationType.CAUSAL,
    RelationType.TEMPORAL,
    RelationType.CONTROL,
    RelationType.DEPENDENCY,
    RelationType.INFORMATION_FLOW,
    RelationType.RESOURCE_FLOW,
}


@dataclass(frozen=True)
class ScoreParts:
    structural_alignment: float
    structural_coverage: float
    direction_consistency: float
    rationale_groundedness: float


def clamp(value: float) -> float:
    return max(0.0, min(1.0, float(value)))


def cosine_similarity(a: list[float], b: list[float]) -> float:
    va = np.asarray(a, dtype=float)
    vb = np.asarray(b, dtype=float)
    denominator = float(np.linalg.norm(va) * np.linalg.norm(vb))
    if denominator == 0:
        return 0.0
    return clamp(float(np.dot(va, vb) / denominator))


def calculate_score_parts(
    source_graph: DomainGraph,
    mappings: list[RelationMapping],
    rationale_claims: list[RationaleClaim],
) -> ScoreParts:
    source_by_id = {relation.id: relation for relation in source_graph.relations}
    total_weight = sum(relation.salience for relation in source_graph.relations) or 1.0

    best_mapping_by_source: dict[str, RelationMapping] = {}
    for mapping in mappings:
        current = best_mapping_by_source.get(mapping.source_relation_id)
        if current is None:
            best_mapping_by_source[mapping.source_relation_id] = mapping
            continue
        current_value = ALIGNMENT_FACTORS[current.alignment_type] * current.mapping_confidence
        new_value = ALIGNMENT_FACTORS[mapping.alignment_type] * mapping.mapping_confidence
        if new_value > current_value:
            best_mapping_by_source[mapping.source_relation_id] = mapping

    weighted_alignment = 0.0
    covered_weight = 0.0
    direction_numerator = 0.0
    direction_denominator = 0.0

    for source_id, relation in source_by_id.items():
        mapping = best_mapping_by_source.get(source_id)
        if mapping is None:
            continue
        factor = ALIGNMENT_FACTORS[mapping.alignment_type]
        direction_factor = 1.0 if mapping.direction_preserved else 0.25
        weighted_alignment += (
            relation.salience * factor * mapping.mapping_confidence * direction_factor
        )
        if factor >= ALIGNMENT_FACTORS[AlignmentType.PARTIAL]:
            covered_weight += relation.salience
        if relation.relation_type in DIRECTION_SENSITIVE:
            direction_denominator += relation.salience * max(mapping.mapping_confidence, 0.1)
            if mapping.direction_preserved:
                direction_numerator += relation.salience * max(mapping.mapping_confidence, 0.1)

    structural_alignment = clamp(weighted_alignment / total_weight)
    structural_coverage = clamp(covered_weight / total_weight)
    direction_consistency = (
        clamp(direction_numerator / direction_denominator)
        if direction_denominator
        else 1.0
    )

    claim_weights = {"grounded": 1.0, "partial": 0.5, "unsupported": 0.0}
    rationale_groundedness = (
        clamp(sum(claim_weights[c.status] for c in rationale_claims) / len(rationale_claims))
        if rationale_claims
        else 0.0
    )

    return ScoreParts(
        structural_alignment=structural_alignment,
        structural_coverage=structural_coverage,
        direction_consistency=direction_consistency,
        rationale_groundedness=rationale_groundedness,
    )


def classify_analogy(structural: float, familiarity: float) -> str:
    if structural >= 0.72 and familiarity < 0.55:
        return "Structurally promising and non-obvious"
    if structural >= 0.72 and familiarity >= 0.55:
        return "Strong and intuitive"
    if structural < 0.48 and familiarity >= 0.65:
        return "Prototype trap"
    if structural >= 0.45:
        return "Partial but potentially useful"
    return "Weak or unstable transfer"


def calculate_risk(
    structural: float,
    familiarity: float,
    groundedness: float,
    direction: float,
    breakpoint_severities: list[str],
) -> float:
    severity_values = {"low": 0.2, "medium": 0.55, "high": 0.9}
    breakpoint_penalty = (
        sum(severity_values.get(item, 0.5) for item in breakpoint_severities)
        / len(breakpoint_severities)
        if breakpoint_severities
        else 0.0
    )
    prototype_gap = max(0.0, familiarity - structural)
    risk = (
        0.34 * (1.0 - structural)
        + 0.21 * prototype_gap
        + 0.18 * (1.0 - groundedness)
        + 0.12 * (1.0 - direction)
        + 0.15 * breakpoint_penalty
    )
    return clamp(risk)


def build_semantic_profile(
    *,
    source_graph: DomainGraph,
    mappings: list[RelationMapping],
    rationale_claims: list[RationaleClaim],
    context_similarity: float,
    familiarity_proxy: float,
    breakpoint_severities: list[str],
) -> SemanticProfile:
    parts = calculate_score_parts(source_graph, mappings, rationale_claims)
    classification = classify_analogy(parts.structural_alignment, familiarity_proxy)
    risk = calculate_risk(
        parts.structural_alignment,
        familiarity_proxy,
        parts.rationale_groundedness,
        parts.direction_consistency,
        breakpoint_severities,
    )
    return SemanticProfile(
        structural_alignment=round(parts.structural_alignment, 4),
        context_similarity=round(clamp(context_similarity), 4),
        familiarity_proxy=round(clamp(familiarity_proxy), 4),
        rationale_groundedness=round(parts.rationale_groundedness, 4),
        direction_consistency=round(parts.direction_consistency, 4),
        structural_coverage=round(parts.structural_coverage, 4),
        analogy_risk=round(risk, 4),
        classification=classification,
    )


def ablate_relation(
    source_graph: DomainGraph,
    mappings: list[RelationMapping],
    rationale_claims: list[RationaleClaim],
    relation_id: str,
) -> ScoreParts:
    reduced_graph = source_graph.model_copy(
        update={
            "relations": [
                relation for relation in source_graph.relations if relation.id != relation_id
            ]
        }
    )
    reduced_mappings = [m for m in mappings if m.source_relation_id != relation_id]
    return calculate_score_parts(reduced_graph, reduced_mappings, rationale_claims)


def relation_context(graph: DomainGraph) -> str:
    ordered = sorted(graph.relations, key=lambda relation: relation.salience, reverse=True)
    triples = "; ".join(relation.triple for relation in ordered)
    return f"{graph.domain}. {graph.summary}. Relations: {triples}"
