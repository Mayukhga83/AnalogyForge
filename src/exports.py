"""Export helpers for analyses."""

from __future__ import annotations

import csv
import io

from src.schemas import AuditAnalysis


def analysis_to_json(analysis: AuditAnalysis) -> str:
    return analysis.model_dump_json(indent=2)


def mappings_to_csv(analysis: AuditAnalysis) -> str:
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(
        [
            "mapping_id",
            "source_relation_id",
            "target_relation_id",
            "alignment_type",
            "mapping_confidence",
            "direction_preserved",
            "explanation",
            "limitation",
        ]
    )
    for mapping in analysis.mappings:
        writer.writerow(
            [
                mapping.id,
                mapping.source_relation_id,
                mapping.target_relation_id or "",
                mapping.alignment_type.value,
                mapping.mapping_confidence,
                mapping.direction_preserved,
                mapping.explanation,
                mapping.limitation,
            ]
        )
    return buffer.getvalue()


def analysis_to_markdown(analysis: AuditAnalysis) -> str:
    profile = analysis.semantic_profile
    lines = [
        f"# AnalogyForge Audit: {analysis.candidate.title}",
        "",
        "## Inputs",
        f"**Source:** {analysis.source_input}",
        "",
        f"**Target:** {analysis.target_input}",
        "",
        f"**Goal:** {analysis.goal}",
        "",
        "## Assessment",
        f"- Classification: **{profile.classification}**",
        f"- Structural alignment: {profile.structural_alignment:.2f}",
        f"- Structural coverage: {profile.structural_coverage:.2f}",
        f"- Context similarity: {profile.context_similarity:.2f}",
        f"- Familiarity/prototypicality proxy: {profile.familiarity_proxy:.2f}",
        f"- Direction consistency: {profile.direction_consistency:.2f}",
        f"- Rationale groundedness: {profile.rationale_groundedness:.2f}",
        f"- Analogy risk: {profile.analogy_risk:.2f}",
        "",
        analysis.analysis_summary,
        "",
        "## Relation mappings",
    ]
    for mapping in analysis.mappings:
        lines.append(
            f"- **{mapping.id} · {mapping.alignment_type.value}:** "
            f"{mapping.source_relation_id} → {mapping.target_relation_id or 'unmapped'} — "
            f"{mapping.explanation} Limitation: {mapping.limitation}"
        )
    lines.extend(["", "## Breakpoints"])
    for breakpoint in analysis.breakpoints:
        lines.append(
            f"- **{breakpoint.title} ({breakpoint.severity}):** {breakpoint.description}"
        )
    lines.extend(
        [
            "",
            "## Bounded transfer hypothesis",
            analysis.hypothesis.statement,
            "",
            f"**Mechanism:** {analysis.hypothesis.mechanism}",
            "",
            f"**Expected effect:** {analysis.hypothesis.expected_effect}",
            "",
            f"**Suggested test:** {analysis.hypothesis.suggested_test}",
            "",
            "## Counter-analogy",
            f"**{analysis.counter_analogy.title}:** {analysis.counter_analogy.transfer_statement}",
            "",
            f"Why it may fit better: {analysis.counter_analogy.why_it_may_fit_better}",
            "",
            "## Model trace",
            f"- Candidate model: {analysis.model_trace.candidate_model}",
            f"- Extraction model: {analysis.model_trace.extraction_model}",
            f"- Critic model: {analysis.model_trace.critic_model}",
            f"- Embedding model: {analysis.model_trace.embedding_model}",
            f"- Prompt version: {analysis.model_trace.prompt_version}",
            f"- Scoring version: {analysis.model_trace.scoring_version}",
        ]
    )
    return "\n".join(lines)
