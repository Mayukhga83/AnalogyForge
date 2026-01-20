"""Deterministic analogy stress tests."""

from __future__ import annotations

import pandas as pd
import streamlit as st

from src.data_loader import load_evaluation_cases
from src.schemas import AuditAnalysis
from src.scoring import ablate_relation, calculate_score_parts
from src.state import initialize_state
from src.ui import configure_page, hero
from visualizations.charts import ablation_chart

FORGE_PAGE = "pages/1_Forge_an_Analogy.py"
AUDIT_PAGE = "pages/2_Inspect_the_Mapping.py"

configure_page("Stress-Test the Analogy")
initialize_state(st)

hero(
    "Step 3",
    "Stress-Test the Analogy",
    "Challenge the selected analogy by removing important relations, checking causal direction, comparing alternatives, and reviewing its main breakpoints.",
)

analysis = st.session_state.current_analysis
if analysis is None:
    st.warning(
        "Stress testing requires a selected analogy. Forge a new candidate first, or load a prepared example below."
    )
    left, right = st.columns(2)
    with left:
        st.page_link(FORGE_PAGE, label="Forge an analogy")
    with right:
        if st.button("Load a prepared example", width="stretch"):
            st.session_state.current_analysis = load_evaluation_cases()[0].reference_analysis
            st.rerun()
    st.stop()
if not isinstance(analysis, AuditAnalysis):
    analysis = AuditAnalysis.model_validate(analysis)

st.markdown(f"## {analysis.candidate.title}")

st.markdown("### 1. Remove an important relation")
st.write(
    "Ablation shows how much the analogy depends on a selected source relation. A large score drop means that relation carries substantial structural weight."
)
relation_lookup = {
    f"{relation.id} · {relation.triple} · salience {relation.salience:.2f}": relation
    for relation in sorted(
        analysis.source_graph.relations, key=lambda relation: relation.salience, reverse=True
    )
}
selected_label = st.selectbox("Source relation to remove", list(relation_lookup))
selected_relation = relation_lookup[selected_label]
original_parts = calculate_score_parts(
    analysis.source_graph, analysis.mappings, analysis.rationale_claims
)
ablated_parts = ablate_relation(
    analysis.source_graph,
    analysis.mappings,
    analysis.rationale_claims,
    selected_relation.id,
)
delta = ablated_parts.structural_alignment - original_parts.structural_alignment

c1, c2, c3 = st.columns(3)
c1.metric("Original structure", f"{original_parts.structural_alignment:.0%}")
c2.metric("After ablation", f"{ablated_parts.structural_alignment:.0%}")
c3.metric("Change", f"{delta:+.1%}")
st.plotly_chart(
    ablation_chart(
        original_parts.structural_alignment,
        ablated_parts.structural_alignment,
        selected_relation.triple,
    ),
    width="stretch",
)

if delta > 0.02:
    st.warning(
        "Removing this relation increased the normalized structural score. The relation may be weakly mapped and currently dilutes the analogy."
    )
elif delta < -0.08:
    st.success("The analogy depends substantially on this relation.")
else:
    st.info("The analogy is relatively insensitive to this single relation.")

st.markdown("### 2. Check whether direction is preserved")
st.write("Causal and temporal relations should normally point in the same direction in the source and target.")
source_lookup = {relation.id: relation for relation in analysis.source_graph.relations}
direction_rows = []
for mapping in analysis.mappings:
    source_relation = source_lookup.get(mapping.source_relation_id)
    direction_rows.append(
        {
            "Mapping": mapping.id,
            "Source relation": source_relation.triple if source_relation else mapping.source_relation_id,
            "Relation type": source_relation.relation_type.value if source_relation else "unknown",
            "Direction preserved": mapping.direction_preserved,
            "Alignment": mapping.alignment_type.value,
            "Confidence": mapping.mapping_confidence,
        }
    )
st.dataframe(
    pd.DataFrame(direction_rows),
    width="stretch",
    hide_index=True,
    column_config={
        "Direction preserved": st.column_config.CheckboxColumn(),
        "Confidence": st.column_config.ProgressColumn(min_value=0, max_value=1, format="%.2f"),
    },
)

st.markdown("### 3. Compare a counter-analogy")
counter = analysis.counter_analogy
st.markdown(f"#### {counter.title}")
st.caption(counter.source_domain)
st.write(counter.transfer_statement)
col1, col2 = st.columns(2)
with col1:
    st.markdown("**Why it may fit better**")
    st.write(counter.why_it_may_fit_better)
with col2:
    st.markdown("**Tradeoff**")
    st.write(counter.tradeoff)

st.markdown("### 4. Review the breakpoints")
breakpoint_frame = pd.DataFrame(
    [
        {
            "Breakpoint": breakpoint.title,
            "Type": breakpoint.breakpoint_type.value,
            "Severity": breakpoint.severity,
            "Affected mappings": ", ".join(breakpoint.affected_mapping_ids),
            "Description": breakpoint.description,
        }
        for breakpoint in analysis.breakpoints
    ]
)
st.dataframe(breakpoint_frame, width="stretch", hide_index=True)

st.markdown("## Return to the full audit")
st.page_link(AUDIT_PAGE, label="Back to Inspect the Mapping")
