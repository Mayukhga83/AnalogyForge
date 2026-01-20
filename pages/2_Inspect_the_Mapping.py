"""Inspect the current analogy audit."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from src.data_loader import load_evaluation_cases
from src.exports import analysis_to_json, analysis_to_markdown, mappings_to_csv
from src.schemas import AuditAnalysis
from src.state import initialize_state
from src.ui import configure_page, hero, mapping_dataframe
from visualizations.charts import semantic_profile_chart
from visualizations.graph_view import build_relation_graph_html

FORGE_PAGE = "pages/1_Forge_an_Analogy.py"
STRESS_PAGE = "pages/3_Stress_Test_the_Analogy.py"

configure_page("Inspect the Mapping")
initialize_state(st)

hero(
    "Step 2",
    "Inspect the Mapping",
    "Examine which source and target relations correspond, which remain unsupported, and where the analogy stops being a defensible transfer.",
)

analysis = st.session_state.current_analysis
if analysis is None:
    st.warning(
        "No analogy is selected yet. Start in Forge an Analogy, or load a prepared example below to see how a complete audit works."
    )
    left, right = st.columns(2)
    with left:
        st.page_link(FORGE_PAGE, label="Start a new analogy")
    with right:
        if st.button("Load a prepared example", width="stretch"):
            st.session_state.current_analysis = load_evaluation_cases()[0].reference_analysis
            st.rerun()
    st.stop()
if not isinstance(analysis, AuditAnalysis):
    analysis = AuditAnalysis.model_validate(analysis)

st.markdown(f"## {analysis.candidate.title}")
st.write(analysis.analysis_summary)

profile = analysis.semantic_profile
metric_columns = st.columns(7)
metric_columns[0].metric("Structure", f"{profile.structural_alignment:.0%}")
metric_columns[1].metric("Coverage", f"{profile.structural_coverage:.0%}")
metric_columns[2].metric("Direction", f"{profile.direction_consistency:.0%}")
metric_columns[3].metric("Groundedness", f"{profile.rationale_groundedness:.0%}")
metric_columns[4].metric("Context", f"{profile.context_similarity:.0%}")
metric_columns[5].metric("Familiarity", f"{profile.familiarity_proxy:.0%}")
metric_columns[6].metric("Risk", f"{profile.analogy_risk:.0%}")

st.info(f"Diagnostic classification: **{profile.classification}**")

left, right = st.columns([1.15, 1])
with left:
    st.plotly_chart(semantic_profile_chart(analysis), width="stretch")
with right:
    st.markdown("### Selected transfer")
    st.write(analysis.candidate.transfer_statement)
    st.markdown("### Main caveat")
    st.write(analysis.candidate.caveat)
    st.markdown("### Model trace")
    st.code(
        "\n".join(
            [
                f"candidate_model   = {analysis.model_trace.candidate_model}",
                f"extraction_model  = {analysis.model_trace.extraction_model}",
                f"critic_model      = {analysis.model_trace.critic_model}",
                f"embedding_model   = {analysis.model_trace.embedding_model}",
                f"prompt_version    = {analysis.model_trace.prompt_version}",
                f"scoring_version   = {analysis.model_trace.scoring_version}",
            ]
        )
    )

st.markdown("## Interactive relational mapping graph")
st.caption(
    "Blue nodes are source relations, green nodes are target relations, and cross-domain edges show the mapping type. Hover for salience, confidence, evidence, and limitations."
)
st.iframe(build_relation_graph_html(analysis), height=735, width="stretch")

mapping_tab, breakpoint_tab, rationale_tab, hypothesis_tab, graph_tab = st.tabs(
    ["Mappings", "Breakpoints", "Rationale grounding", "Hypothesis", "Raw graphs"]
)

with mapping_tab:
    frame = mapping_dataframe(analysis)
    st.dataframe(
        frame,
        width="stretch",
        hide_index=True,
        column_config={
            "Confidence": st.column_config.ProgressColumn(min_value=0, max_value=1, format="%.2f"),
            "Direction preserved": st.column_config.CheckboxColumn(),
        },
    )

with breakpoint_tab:
    for breakpoint in analysis.breakpoints:
        severity = breakpoint.severity.upper()
        st.markdown(f"#### {breakpoint.id} · {breakpoint.title} · {severity}")
        st.write(breakpoint.description)
        st.caption(
            f"Type: {breakpoint.breakpoint_type.value} · Affected mappings: "
            f"{', '.join(breakpoint.affected_mapping_ids) or 'general'}"
        )

with rationale_tab:
    rationale_frame = pd.DataFrame(
        [
            {
                "Claim": claim.claim,
                "Supporting mappings": ", ".join(claim.supporting_mapping_ids) or "None",
                "Status": claim.status,
                "Note": claim.note,
            }
            for claim in analysis.rationale_claims
        ]
    )
    st.dataframe(rationale_frame, width="stretch", hide_index=True)

with hypothesis_tab:
    hypothesis = analysis.hypothesis
    st.markdown("### Bounded transfer hypothesis")
    st.success(hypothesis.statement)
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("**Mechanism**")
        st.write(hypothesis.mechanism)
        st.markdown("**Expected effect**")
        st.write(hypothesis.expected_effect)
    with c2:
        st.markdown("**Assumptions**")
        for assumption in hypothesis.assumptions:
            st.markdown(f"- {assumption}")
        st.markdown("**Supporting mappings**")
        st.write(", ".join(hypothesis.supporting_mapping_ids))
    st.markdown("**Suggested test**")
    st.write(hypothesis.suggested_test)

    st.markdown("### Counter-analogy")
    counter = analysis.counter_analogy
    st.markdown(f"**{counter.title} — {counter.source_domain}**")
    st.write(counter.transfer_statement)
    st.write(f"Why it may fit better: {counter.why_it_may_fit_better}")
    st.write(f"Tradeoff: {counter.tradeoff}")

with graph_tab:
    src_frame = pd.DataFrame([r.model_dump(mode="json") | {"triple": r.triple} for r in analysis.source_graph.relations])
    tgt_frame = pd.DataFrame([r.model_dump(mode="json") | {"triple": r.triple} for r in analysis.target_graph.relations])
    st.markdown("#### Source graph")
    st.dataframe(src_frame, width="stretch", hide_index=True)
    st.markdown("#### Target graph")
    st.dataframe(tgt_frame, width="stretch", hide_index=True)

st.markdown("## Export")
export1, export2, export3 = st.columns(3)
export1.download_button(
    "Download Markdown report",
    data=analysis_to_markdown(analysis),
    file_name=f"analogyforge_{analysis.analysis_id}.md",
    mime="text/markdown",
    width="stretch",
)
export2.download_button(
    "Download JSON analysis",
    data=analysis_to_json(analysis),
    file_name=f"analogyforge_{analysis.analysis_id}.json",
    mime="application/json",
    width="stretch",
)
export3.download_button(
    "Download mapping CSV",
    data=mappings_to_csv(analysis),
    file_name=f"analogyforge_{analysis.analysis_id}_mappings.csv",
    mime="text/csv",
    width="stretch",
)

st.markdown("## Continue")
st.page_link(STRESS_PAGE, label="Continue to Stress-Test the Analogy")
