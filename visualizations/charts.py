"""Plotly visualizations used by the Streamlit application."""

from __future__ import annotations

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from src.schemas import AuditAnalysis, CandidateSet, EvaluationCase

PLOT_TEMPLATE = "plotly_dark"


def semantic_profile_chart(analysis: AuditAnalysis) -> go.Figure:
    profile = analysis.semantic_profile
    frame = pd.DataFrame(
        {
            "Measure": [
                "Structural alignment",
                "Structural coverage",
                "Direction consistency",
                "Rationale groundedness",
                "Context similarity",
                "Familiarity proxy",
            ],
            "Score": [
                profile.structural_alignment,
                profile.structural_coverage,
                profile.direction_consistency,
                profile.rationale_groundedness,
                profile.context_similarity,
                profile.familiarity_proxy,
            ],
        }
    )
    fig = px.bar(
        frame,
        x="Score",
        y="Measure",
        orientation="h",
        range_x=[0, 1],
        text=frame["Score"].map(lambda value: f"{value:.0%}"),
        title="Semantic lens profile",
        template=PLOT_TEMPLATE,
    )
    fig.update_traces(marker_color="#7c8cff", textposition="outside")
    fig.update_layout(height=390, margin=dict(l=20, r=40, t=60, b=20), yaxis_title=None)
    return fig


def candidate_scatter(candidate_set: CandidateSet) -> go.Figure:
    frame = pd.DataFrame(
        [
            {
                "Candidate": candidate.title,
                "Familiarity": candidate.estimated_familiarity,
                "Structural fit": candidate.estimated_structural_fit,
                "ID": candidate.id,
            }
            for candidate in candidate_set.candidates
        ]
    )
    fig = px.scatter(
        frame,
        x="Familiarity",
        y="Structural fit",
        text="ID",
        hover_name="Candidate",
        range_x=[0, 1],
        range_y=[0, 1],
        title="Surface familiarity versus estimated structure",
        template=PLOT_TEMPLATE,
    )
    fig.add_vline(x=0.55, line_dash="dash", line_color="#64748b")
    fig.add_hline(y=0.60, line_dash="dash", line_color="#64748b")
    fig.add_annotation(x=0.25, y=0.92, text="Non-obvious structural transfer", showarrow=False)
    fig.add_annotation(x=0.78, y=0.18, text="Prototype-trap region", showarrow=False)
    fig.update_traces(marker={"size": 15, "color": "#67e8f9"}, textposition="top center")
    fig.update_layout(height=480)
    return fig


def ablation_chart(original: float, new: float, relation_label: str) -> go.Figure:
    frame = pd.DataFrame(
        {
            "State": ["Original", "After ablation"],
            "Structural alignment": [original, new],
        }
    )
    fig = px.bar(
        frame,
        x="State",
        y="Structural alignment",
        range_y=[0, 1],
        text=frame["Structural alignment"].map(lambda value: f"{value:.0%}"),
        title=f"Effect of removing: {relation_label}",
        template=PLOT_TEMPLATE,
    )
    fig.update_traces(marker_color=["#7c8cff", "#f59e0b"], textposition="outside")
    fig.update_layout(height=380)
    return fig


def evaluation_case_map(cases: list[EvaluationCase]) -> go.Figure:
    frame = pd.DataFrame(
        [
            {
                "Case": case.case_id,
                "Title": case.title,
                "Category": case.category,
                "Familiarity": case.reference_analysis.semantic_profile.familiarity_proxy,
                "Structural alignment": case.reference_analysis.semantic_profile.structural_alignment,
            }
            for case in cases
        ]
    )
    fig = px.scatter(
        frame,
        x="Familiarity",
        y="Structural alignment",
        color="Category",
        text="Case",
        hover_name="Title",
        range_x=[0, 1],
        range_y=[0, 1],
        title="Research-curated evaluation suite",
        template=PLOT_TEMPLATE,
    )
    fig.add_vline(x=0.6, line_dash="dash", line_color="#64748b")
    fig.add_hline(y=0.6, line_dash="dash", line_color="#64748b")
    fig.update_traces(marker={"size": 13}, textposition="top center")
    fig.update_layout(height=540)
    return fig


def paper_results_chart(frame: pd.DataFrame) -> go.Figure:
    subset = frame[["model", "rel_knowledge", "context_knowledge", "proto_knowledge"]].copy()
    subset = subset.melt(
        id_vars="model",
        var_name="Semantic measure",
        value_name="Accuracy",
    )
    labels = {
        "rel_knowledge": "Relational overlap",
        "context_knowledge": "Context embedding",
        "proto_knowledge": "Prototypicality",
    }
    subset["Semantic measure"] = subset["Semantic measure"].map(labels)
    fig = px.bar(
        subset,
        x="model",
        y="Accuracy",
        color="Semantic measure",
        barmode="group",
        title="Knowledge-prompt accuracy reported in the paper",
        template=PLOT_TEMPLATE,
    )
    fig.update_layout(height=530, xaxis_tickangle=-45, yaxis_title="Accuracy (%)")
    return fig
