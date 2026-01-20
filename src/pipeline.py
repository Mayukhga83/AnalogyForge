"""End-to-end staged analogy generation and audit pipeline."""

from __future__ import annotations

import json
import uuid

from src.config import Settings
from src.openai_client import OpenAIService
from src.prompts import (
    CANDIDATE_SYSTEM,
    CANDIDATE_USER,
    CRITIC_SYSTEM,
    CRITIC_USER,
    EXTRACTION_SYSTEM,
    EXTRACTION_USER,
)
from src.schemas import (
    AuditAnalysis,
    CandidateAnalogy,
    CandidateSet,
    CritiqueOutput,
    GraphExtraction,
    ModelTrace,
)
from src.scoring import build_semantic_profile, cosine_similarity, relation_context


class AnalogyForgePipeline:
    def __init__(self, settings: Settings, test_model: str | None = None):
        if not settings.openai_api_key:
            raise RuntimeError("OPENAI_API_KEY is required for live analysis.")
        self.settings = settings
        self.test_model = test_model or settings.default_test_model
        self.service = OpenAIService(settings.openai_api_key)

    def generate_candidates(self, source: str, target: str, goal: str) -> CandidateSet:
        return self.service.parse(
            model=self.test_model,
            system_prompt=CANDIDATE_SYSTEM,
            user_prompt=CANDIDATE_USER.format(source=source, target=target, goal=goal),
            schema=CandidateSet,
            reasoning_effort="low",
        )

    def extract_graphs(
        self,
        source: str,
        target: str,
        goal: str,
        candidate: CandidateAnalogy,
    ) -> GraphExtraction:
        return self.service.parse(
            model=self.test_model,
            system_prompt=EXTRACTION_SYSTEM,
            user_prompt=EXTRACTION_USER.format(
                source=source,
                target=target,
                goal=goal,
                candidate_json=candidate.model_dump_json(indent=2),
            ),
            schema=GraphExtraction,
            reasoning_effort="medium",
        )

    def critique(
        self,
        source: str,
        target: str,
        goal: str,
        candidate: CandidateAnalogy,
        extraction: GraphExtraction,
    ) -> CritiqueOutput:
        return self.service.parse(
            model=self.settings.agent_model,
            system_prompt=CRITIC_SYSTEM,
            user_prompt=CRITIC_USER.format(
                source=source,
                target=target,
                goal=goal,
                candidate_json=candidate.model_dump_json(indent=2),
                extraction_json=extraction.model_dump_json(indent=2),
            ),
            schema=CritiqueOutput,
            reasoning_effort="high",
        )

    def context_similarity(self, extraction: GraphExtraction) -> float:
        source_context = relation_context(extraction.source_graph)
        target_context = relation_context(extraction.target_graph)
        vectors = self.service.embed(
            [source_context, target_context], model=self.settings.embedding_model
        )
        return cosine_similarity(vectors[0], vectors[1])

    def audit(
        self,
        *,
        source: str,
        target: str,
        goal: str,
        candidate: CandidateAnalogy,
    ) -> AuditAnalysis:
        extraction = self.extract_graphs(source, target, goal, candidate)
        critic = self.critique(source, target, goal, candidate, extraction)
        context_score = self.context_similarity(extraction)

        profile = build_semantic_profile(
            source_graph=extraction.source_graph,
            mappings=extraction.mappings,
            rationale_claims=critic.rationale_claims,
            context_similarity=context_score,
            familiarity_proxy=critic.familiarity_proxy,
            breakpoint_severities=[bp.severity for bp in critic.breakpoints],
        )

        return AuditAnalysis(
            analysis_id=str(uuid.uuid4()),
            source_input=source,
            target_input=target,
            goal=goal,
            candidate=candidate,
            source_graph=extraction.source_graph,
            target_graph=extraction.target_graph,
            mappings=extraction.mappings,
            semantic_profile=profile,
            breakpoints=critic.breakpoints,
            rationale_claims=critic.rationale_claims,
            counter_analogy=critic.counter_analogy,
            hypothesis=critic.hypothesis,
            analysis_summary=critic.analysis_summary,
            assumptions=critic.assumptions,
            warnings=critic.warnings,
            model_trace=ModelTrace(
                candidate_model=self.test_model,
                extraction_model=self.test_model,
                critic_model=self.settings.agent_model,
                embedding_model=self.settings.embedding_model,
                prompt_version=self.settings.prompt_version,
                scoring_version=self.settings.scoring_version,
            ),
        )
