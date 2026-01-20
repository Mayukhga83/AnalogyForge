"""Pydantic schemas used across AnalogyForge."""

from __future__ import annotations

from enum import Enum
from typing import Literal

from pydantic import BaseModel, Field


class RelationType(str, Enum):
    CAUSAL = "causal"
    FUNCTIONAL = "functional"
    TEMPORAL = "temporal"
    INFORMATION_FLOW = "information_flow"
    RESOURCE_FLOW = "resource_flow"
    CONTROL = "control"
    DEPENDENCY = "dependency"
    CONSTRAINT = "constraint"
    FEEDBACK = "feedback"
    ADAPTATION = "adaptation"
    PART_WHOLE = "part_whole"
    GOAL = "goal"
    ASSOCIATIVE = "associative"


class AlignmentType(str, Enum):
    EXACT = "exact_structural"
    STRONG = "strong_functional"
    PARTIAL = "partial"
    METAPHORICAL = "metaphorical"
    CONTRADICTORY = "contradictory"
    UNMAPPED = "unmapped"


class BreakpointType(str, Enum):
    CONCEPTUAL = "conceptual"
    CAUSAL = "causal"
    OPERATIONAL = "operational"
    NORMATIVE = "normative"
    SCALE = "scale"
    AGENCY = "agency"
    MEASUREMENT = "measurement"


class Relation(BaseModel):
    id: str = Field(description="Stable relation identifier such as SRC_R1 or TGT_R1")
    subject: str
    predicate: str
    object: str
    relation_type: RelationType
    direction: Literal["forward", "bidirectional", "none"] = "forward"
    salience: float = Field(ge=0.0, le=1.0)
    evidence_span: str = Field(description="Short supporting span from the supplied description")
    confidence: float = Field(ge=0.0, le=1.0)

    @property
    def triple(self) -> str:
        return f"{self.subject} —{self.predicate}→ {self.object}"


class DomainGraph(BaseModel):
    domain: str
    summary: str
    entities: list[str]
    relations: list[Relation] = Field(min_length=3, max_length=10)


class CandidateAnalogy(BaseModel):
    id: str
    title: str
    transfer_statement: str
    source_focus: str
    target_focus: str
    novelty: str
    estimated_familiarity: float = Field(ge=0.0, le=1.0)
    estimated_structural_fit: float = Field(ge=0.0, le=1.0)
    caveat: str


class CandidateSet(BaseModel):
    candidates: list[CandidateAnalogy] = Field(min_length=3, max_length=3)


class RelationMapping(BaseModel):
    id: str
    source_relation_id: str
    target_relation_id: str | None
    alignment_type: AlignmentType
    mapping_confidence: float = Field(ge=0.0, le=1.0)
    direction_preserved: bool
    explanation: str
    limitation: str


class GraphExtraction(BaseModel):
    source_graph: DomainGraph
    target_graph: DomainGraph
    mappings: list[RelationMapping] = Field(min_length=3, max_length=12)


class Breakpoint(BaseModel):
    id: str
    title: str
    description: str
    severity: Literal["low", "medium", "high"]
    breakpoint_type: BreakpointType
    affected_mapping_ids: list[str]


class RationaleClaim(BaseModel):
    claim: str
    supporting_mapping_ids: list[str]
    status: Literal["grounded", "partial", "unsupported"]
    note: str


class CounterAnalogy(BaseModel):
    title: str
    source_domain: str
    transfer_statement: str
    why_it_may_fit_better: str
    tradeoff: str


class Hypothesis(BaseModel):
    statement: str
    mechanism: str
    expected_effect: str
    supporting_mapping_ids: list[str]
    assumptions: list[str]
    suggested_test: str


class CritiqueOutput(BaseModel):
    analysis_summary: str
    familiarity_proxy: float = Field(ge=0.0, le=1.0)
    breakpoints: list[Breakpoint] = Field(min_length=2, max_length=6)
    rationale_claims: list[RationaleClaim] = Field(min_length=3, max_length=8)
    counter_analogy: CounterAnalogy
    hypothesis: Hypothesis
    assumptions: list[str]
    warnings: list[str]


class SemanticProfile(BaseModel):
    structural_alignment: float = Field(ge=0.0, le=1.0)
    context_similarity: float = Field(ge=0.0, le=1.0)
    familiarity_proxy: float = Field(ge=0.0, le=1.0)
    rationale_groundedness: float = Field(ge=0.0, le=1.0)
    direction_consistency: float = Field(ge=0.0, le=1.0)
    structural_coverage: float = Field(ge=0.0, le=1.0)
    analogy_risk: float = Field(ge=0.0, le=1.0)
    classification: str


class ModelTrace(BaseModel):
    candidate_model: str
    extraction_model: str
    critic_model: str
    embedding_model: str
    prompt_version: str
    scoring_version: str


class AuditAnalysis(BaseModel):
    analysis_id: str
    source_input: str
    target_input: str
    goal: str
    candidate: CandidateAnalogy
    source_graph: DomainGraph
    target_graph: DomainGraph
    mappings: list[RelationMapping]
    semantic_profile: SemanticProfile
    breakpoints: list[Breakpoint]
    rationale_claims: list[RationaleClaim]
    counter_analogy: CounterAnalogy
    hypothesis: Hypothesis
    analysis_summary: str
    assumptions: list[str]
    warnings: list[str]
    model_trace: ModelTrace


class EvidenceSource(BaseModel):
    id: str
    title: str
    organization_or_authors: str
    year: str
    url: str
    supports: str


class ReviewMetadata(BaseModel):
    status: str
    curator_note: str
    confidence: float = Field(ge=0.0, le=1.0)
    last_reviewed: str


class EvaluationCase(BaseModel):
    case_id: str
    title: str
    category: Literal["strong", "partial", "prototype_trap"]
    difficulty: Literal["moderate", "hard", "very_hard"]
    source_domain: str
    target_domain: str
    source_description: str
    target_description: str
    goal: str
    reference_analysis: AuditAnalysis
    evidence: list[EvidenceSource]
    review: ReviewMetadata


class MetricJudgement(BaseModel):
    score: float = Field(ge=0.0, le=1.0)
    rationale: str


class EvaluationJudgement(BaseModel):
    case_id: str
    relation_extraction: MetricJudgement
    mapping_quality: MetricJudgement
    breakpoint_quality: MetricJudgement
    hypothesis_grounding: MetricJudgement
    classification_match: bool
    overall_score: float = Field(ge=0.0, le=1.0)
    observed_errors: list[str]
    strengths: list[str]
