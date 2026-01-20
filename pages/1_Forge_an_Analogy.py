"""Generate candidates and run a full analogy audit."""

from __future__ import annotations

import streamlit as st

from src.config import LOW_COST_MODELS, get_settings
from src.data_loader import load_evaluation_cases
from src.pipeline import AnalogyForgePipeline
from src.state import initialize_state
from src.ui import candidate_card, configure_page, hero
from visualizations.charts import candidate_scatter

AUDIT_PAGE = "pages/2_Inspect_the_Mapping.py"
CURATED_MODE = "Curated research example"
CUSTOM_MODE = "Create a custom analogy"

configure_page("Forge an Analogy")
initialize_state(st)
settings = get_settings()
cases = load_evaluation_cases()

hero(
    "Step 1",
    "Forge an Analogy",
    "Start with a prepared research case or create a new cross-domain analogy. The system generates candidate transfers and lets you choose one for detailed relational inspection.",
)

st.markdown("## Start an analysis")
st.write("Choose the path that best matches what you want to do.")
mode = st.radio(
    "Choose how to begin",
    [CURATED_MODE, CUSTOM_MODE],
    horizontal=True,
    key="forge_input_mode",
    label_visibility="collapsed",
)

if mode == CURATED_MODE:
    st.info(
        "Explore one of the 15 prepared cases. The source and target relations, mappings, breakpoints, and reference judgement are already available, so no API call is required."
    )
    st.markdown("## 1. Choose a prepared case")
    labels = {
        f"{case.case_id} · {case.title} · {case.category.replace('_', ' ')}": case
        for case in cases
    }
    selected_label = st.selectbox("Research-curated case", list(labels))
    case = labels[selected_label]

    st.markdown("## 2. Review the source and target")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("#### Source mechanism")
        st.write(case.source_description)
    with c2:
        st.markdown("#### Target problem")
        st.write(case.target_description)

    st.markdown("#### Transfer goal")
    st.write(case.goal)

    profile = case.reference_analysis.semantic_profile
    m1, m2, m3 = st.columns(3)
    m1.metric("Reference structural alignment", f"{profile.structural_alignment:.0%}")
    m2.metric("Reference familiarity proxy", f"{profile.familiarity_proxy:.0%}")
    m3.metric("Reference class", case.category.replace("_", " ").title())

    st.markdown("## 3. Load the prepared analysis")
    if st.button("Load this case and inspect the mapping", type="primary", width="stretch"):
        st.session_state.current_analysis = case.reference_analysis
        st.session_state.candidate_set = None
        st.success("The prepared analysis is loaded. Continue to Inspect the Mapping.")

    if st.session_state.current_analysis is not None:
        st.markdown("## Continue")
        st.page_link(AUDIT_PAGE, label="Continue to Inspect the Mapping")

    with st.expander("Evidence used in curation"):
        for source in case.evidence:
            st.markdown(
                f"**{source.id} · {source.title}**  \n"
                f"{source.organization_or_authors}, {source.year}  \n"
                f"Supports: {source.supports}  \n"
                f"[Open source]({source.url})"
            )

else:
    st.info(
        "Describe your own source mechanism and target problem. A low-cost model generates three candidate analogies; GPT-5.4 is reserved for the final critique and hypothesis synthesis."
    )

    st.markdown("## 1. Choose the testing model")
    model_label = st.selectbox(
        "Low-cost generation and extraction model",
        list(LOW_COST_MODELS),
        index=0,
        help="The selected model generates candidates and extracts graphs. GPT-5.4 remains fixed for the internal critic.",
    )
    test_model = LOW_COST_MODELS[model_label]

    st.markdown("## 2. Define the source mechanism")
    source = st.text_area(
        "Describe a mechanism, system, theory, or failure pattern",
        value=st.session_state.input_source,
        height=180,
        placeholder="Example: Ecological systems maintain function through response diversity and functional redundancy...",
    )

    st.markdown("## 3. Define the target problem")
    target = st.text_area(
        "Describe the problem where knowledge should transfer",
        value=st.session_state.input_target,
        height=180,
        placeholder="Example: Design a multi-agent AI system that degrades gracefully when one model or tool fails...",
    )

    st.markdown("## 4. State the transfer goal")
    goal = st.text_input(
        "What practical hypothesis or design insight should the analogy produce?",
        value=st.session_state.input_goal,
    )

    st.session_state.input_source = source
    st.session_state.input_target = target
    st.session_state.input_goal = goal

    key_available = bool(settings.openai_api_key)
    if not key_available:
        st.warning(
            "OPENAI_API_KEY is not configured. Add it to the local .env file before running a live analysis. "
            "Curated research examples remain available without an API call."
        )

    if st.button(
        "Generate three candidate analogies",
        type="primary",
        disabled=not key_available,
        width="stretch",
    ):
        if len(source.strip()) < 40 or len(target.strip()) < 40:
            st.error("Please provide a more detailed source and target description.")
        else:
            try:
                with st.spinner(f"Generating candidates with {test_model}..."):
                    pipeline = AnalogyForgePipeline(settings, test_model=test_model)
                    st.session_state.candidate_set = pipeline.generate_candidates(
                        source=source.strip(), target=target.strip(), goal=goal.strip()
                    )
                    st.session_state.current_analysis = None
                st.success("Three candidate transfers were generated.")
            except Exception as exc:
                st.exception(exc)

    candidate_set = st.session_state.candidate_set
    if candidate_set:
        st.markdown("## 5. Compare the candidate analogies")
        st.caption(
            "Candidates higher on the chart are estimated to have stronger relational structure. Candidates farther right are more familiar or prototypical."
        )
        st.plotly_chart(candidate_scatter(candidate_set), width="stretch")
        tabs = st.tabs([candidate.id for candidate in candidate_set.candidates])
        for tab, candidate in zip(tabs, candidate_set.candidates):
            with tab:
                candidate_card(candidate)

        st.markdown("## 6. Select one for detailed inspection")
        candidate_lookup = {
            f"{candidate.id} · {candidate.title}": candidate
            for candidate in candidate_set.candidates
        }
        selected = st.selectbox("Candidate to inspect", list(candidate_lookup))
        selected_candidate = candidate_lookup[selected]

        st.caption(
            f"Graph extraction uses `{test_model}`. Breakpoint analysis, counter-analogy generation, and hypothesis synthesis use `{settings.agent_model}`."
        )
        if st.button("Run the full relational audit", type="primary", width="stretch"):
            try:
                with st.spinner("Extracting graphs, mapping relations, and running the high-precision critic..."):
                    pipeline = AnalogyForgePipeline(settings, test_model=test_model)
                    analysis = pipeline.audit(
                        source=source.strip(),
                        target=target.strip(),
                        goal=goal.strip(),
                        candidate=selected_candidate,
                    )
                    st.session_state.current_analysis = analysis
                st.success("The audit is complete. Continue to Inspect the Mapping.")
            except Exception as exc:
                st.exception(exc)

        if st.session_state.current_analysis is not None:
            st.markdown("## Continue")
            st.page_link(AUDIT_PAGE, label="Continue to Inspect the Mapping")
