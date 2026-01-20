"""Explore and optionally run the 15-case evaluation suite."""

from __future__ import annotations

import json

import pandas as pd
import streamlit as st

from src.config import LOW_COST_MODELS, get_settings
from src.data_loader import list_evaluation_run_files, load_evaluation_cases
from src.evaluation import aggregate_results, run_case, save_evaluation_run
from src.state import initialize_state
from src.ui import configure_page, hero
from visualizations.charts import evaluation_case_map

AUDIT_PAGE = "pages/2_Inspect_the_Mapping.py"

configure_page("Research Evaluation")
initialize_state(st)
settings = get_settings()
cases = load_evaluation_cases()

hero(
    "Step 4",
    "Research Evaluation",
    "Explore 15 transparent reference cases and inspect how the system distinguishes strong structural transfers, partial analogies, and familiar but structurally weak prototype traps.",
)

st.info(
    "These are research-curated references created from authoritative sources and a fixed annotation rubric. "
    "They are not an independently expert-validated gold standard. The full records and evidence URLs are included in the repository."
)

counts = pd.Series([case.category for case in cases]).value_counts()
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total cases", len(cases))
c2.metric("Strong", int(counts.get("strong", 0)))
c3.metric("Partial", int(counts.get("partial", 0)))
c4.metric("Prototype traps", int(counts.get("prototype_trap", 0)))

st.markdown("## Structural alignment versus familiarity")
st.caption(
    "Strong cases should appear higher on structural alignment. Prototype traps are intentionally familiar but have weaker relational correspondence."
)
st.plotly_chart(evaluation_case_map(cases), width="stretch")

st.markdown("## Browse the reference cases")
filter_value = st.selectbox(
    "Filter category",
    ["all", "strong", "partial", "prototype_trap"],
)
filtered = cases if filter_value == "all" else [case for case in cases if case.category == filter_value]
summary_frame = pd.DataFrame(
    [
        {
            "ID": case.case_id,
            "Title": case.title,
            "Category": case.category,
            "Difficulty": case.difficulty,
            "Reference structure": case.reference_analysis.semantic_profile.structural_alignment,
            "Familiarity proxy": case.reference_analysis.semantic_profile.familiarity_proxy,
            "Classification": case.reference_analysis.semantic_profile.classification,
            "Review confidence": case.review.confidence,
        }
        for case in filtered
    ]
)
st.dataframe(
    summary_frame,
    width="stretch",
    hide_index=True,
    column_config={
        "Reference structure": st.column_config.ProgressColumn(min_value=0, max_value=1, format="%.2f"),
        "Familiarity proxy": st.column_config.ProgressColumn(min_value=0, max_value=1, format="%.2f"),
        "Review confidence": st.column_config.ProgressColumn(min_value=0, max_value=1, format="%.2f"),
    },
)

st.markdown("## Inspect one reference case")
case_lookup = {f"{case.case_id} · {case.title}": case for case in cases}
selected_label = st.selectbox("Case", list(case_lookup))
case = case_lookup[selected_label]
analysis = case.reference_analysis

left, right = st.columns(2)
with left:
    st.markdown("#### Source mechanism")
    st.write(case.source_description)
    st.markdown("#### Target problem")
    st.write(case.target_description)
with right:
    st.markdown("#### Reference judgement")
    st.write(analysis.analysis_summary)
    st.markdown("#### Bounded hypothesis")
    st.write(analysis.hypothesis.statement)
    st.markdown("#### Reviewer status")
    st.write(case.review.status)

with st.expander("Evidence sources"):
    for source in case.evidence:
        st.markdown(
            f"**{source.id} · {source.title}**  \n"
            f"{source.organization_or_authors}, {source.year}  \n"
            f"Supports: {source.supports}  \n"
            f"[Open source]({source.url})"
        )

if st.button("Load this case for relational inspection", width="stretch"):
    st.session_state.current_analysis = analysis
    st.success("The reference analysis is loaded.")

if st.session_state.current_analysis is not None:
    st.page_link(AUDIT_PAGE, label="Open Inspect the Mapping")

st.markdown("## Run one live evaluation case")
model_label = st.selectbox("Low-cost extraction model", list(LOW_COST_MODELS), key="eval_model")
test_model = LOW_COST_MODELS[model_label]
st.caption(
    f"The pipeline uses `{test_model}` for graph extraction and `{settings.agent_model}` for the internal critic. "
    f"The generated output is then graded by `{settings.evaluation_model}`."
)
if not settings.openai_api_key:
    st.warning("OPENAI_API_KEY is required to run a live evaluation.")

if st.button(
    "Run selected case and judge it",
    type="primary",
    disabled=not bool(settings.openai_api_key),
    width="stretch",
):
    try:
        with st.spinner("Running the selected case through the full pipeline and GPT-5.4 judge..."):
            result = run_case(case, settings, test_model)
            st.session_state.last_evaluation = result
            path = save_evaluation_run(
                [result],
                metadata={
                    "scope": "single_case_streamlit",
                    "test_model": test_model,
                    "critic_model": settings.agent_model,
                    "judge_model": settings.evaluation_model,
                },
            )
        st.success(f"Evaluation complete and saved to {path.name}.")
    except Exception as exc:
        st.exception(exc)

result = st.session_state.last_evaluation
if result:
    judgement = result["judgement"]
    st.markdown("### Latest judgement")
    m1, m2, m3, m4, m5 = st.columns(5)
    m1.metric("Relations", f"{judgement['relation_extraction']['score']:.0%}")
    m2.metric("Mappings", f"{judgement['mapping_quality']['score']:.0%}")
    m3.metric("Breakpoints", f"{judgement['breakpoint_quality']['score']:.0%}")
    m4.metric("Hypothesis", f"{judgement['hypothesis_grounding']['score']:.0%}")
    m5.metric("Overall", f"{judgement['overall_score']:.0%}")
    st.write("Classification match:", judgement["classification_match"])
    st.markdown("**Observed errors**")
    for error in judgement["observed_errors"]:
        st.markdown(f"- {error}")
    st.markdown("**Strengths**")
    for strength in judgement["strengths"]:
        st.markdown(f"- {strength}")

st.markdown("## Saved evaluation runs")
run_files = list_evaluation_run_files()
if not run_files:
    st.caption("No live evaluation runs have been saved yet.")
else:
    selected_run = st.selectbox("Saved run", run_files, format_func=lambda path: path.name)
    payload = json.loads(selected_run.read_text(encoding="utf-8"))
    aggregates = aggregate_results(payload.get("results", []))
    if aggregates:
        aggregate_frame = pd.DataFrame(
            [{"Metric": key.replace("_", " ").title(), "Score": value} for key, value in aggregates.items()]
        )
        st.dataframe(
            aggregate_frame,
            width="stretch",
            hide_index=True,
            column_config={"Score": st.column_config.ProgressColumn(min_value=0, max_value=1, format="%.2f")},
        )

st.markdown("## Full-suite command")
st.code(
    "python scripts/run_evaluation.py --all --test-model gpt-5.4-mini",
    language="powershell",
)
st.caption("A full run makes multiple GPT-5.4 calls. Run it deliberately from the command line rather than automatically on app startup.")
