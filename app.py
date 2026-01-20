"""AnalogyForge landing page."""

from __future__ import annotations

import streamlit as st

from src.state import initialize_state
from src.ui import (
    card,
    configure_page,
    creator_card,
    guide_card,
    hero,
    research_foundation_card,
    workflow_strip,
)

PAPER_URL = "https://aclanthology.org/2025.inlg-main.28/"
FORGE_PAGE = "pages/1_Forge_an_Analogy.py"
AUDIT_PAGE = "pages/2_Inspect_the_Mapping.py"
STRESS_PAGE = "pages/3_Stress_Test_the_Analogy.py"
EVALUATION_PAGE = "pages/4_Research_Evaluation.py"
METHOD_PAGE = "pages/5_Method_and_Paper.py"

configure_page("Home")
initialize_state(st)

hero(
    "Relational hypothesis generation and analogy validation",
    "AnalogyForge",
    "AnalogyForge converts a source mechanism and target problem into relational graphs, maps the corresponding relationships, identifies where the analogy breaks, checks whether the LLM’s explanation is supported by those mappings, and produces a bounded, testable hypothesis.",
    chips=[
        "Relation Graphs",
        "Source–Target Mappings",
        "Breakpoints",
        "Explanation Grounding",
        "Testable Hypothesis",
    ],
)

start_curated, start_custom = st.columns(2)
with start_curated:
    if st.button("Start with a curated research example", type="primary", width="stretch"):
        st.session_state.forge_input_mode = "Curated research example"
        st.switch_page(FORGE_PAGE)
with start_custom:
    if st.button("Create a custom analogy", width="stretch"):
        st.session_state.forge_input_mode = "Create a custom analogy"
        st.switch_page(FORGE_PAGE)

st.markdown(
    creator_card(
        name="Mayukh Das",
        institution="TU Braunschweig",
        email="mayukh@ifis.cs.tu-bs.de",
    ),
    unsafe_allow_html=True,
)

st.markdown(
    research_foundation_card(
        title="From Prototypical to Relational: How LLMs Navigate Complex Analogies",
        authors="Mayukh Das and Wolf-Tilo Balke",
        url=PAPER_URL,
    ),
    unsafe_allow_html=True,
)

st.markdown("## How to use AnalogyForge")
st.write(
    "Follow the pages in order for a guided analysis, or open the Research Evaluation page to explore prepared cases without making an API call."
)

row1_left, row1_right = st.columns(2)
with row1_left:
    st.markdown(
        guide_card(
            1,
            "Forge an analogy",
            "Forge an Analogy",
            "Choose a prepared case or describe a source mechanism, a target problem, and the goal of the transfer.",
            ["Three candidate analogies", "Initial structure and familiarity estimates", "A candidate to inspect"],
        ),
        unsafe_allow_html=True,
    )
    st.page_link(FORGE_PAGE, label="Start forging an analogy")
with row1_right:
    st.markdown(
        guide_card(
            2,
            "Inspect the mapping",
            "Inspect the Mapping",
            "See which source and target relations correspond, which remain unsupported, and where the analogy stops being reliable.",
            ["Interactive relation graph", "Mapped and unmapped relations", "Breakpoints and bounded hypothesis"],
        ),
        unsafe_allow_html=True,
    )
    st.page_link(AUDIT_PAGE, label="Open a relational audit")

row2_left, row2_right = st.columns(2)
with row2_left:
    st.markdown(
        guide_card(
            3,
            "Stress-test the analogy",
            "Stress-Test the Analogy",
            "Remove important relations, check causal direction, and compare the selected analogy with a plausible alternative.",
            ["Relation ablation", "Directionality checks", "Counter-analogy challenge"],
        ),
        unsafe_allow_html=True,
    )
    st.page_link(STRESS_PAGE, label="Open the stress test")
with row2_right:
    st.markdown(
        guide_card(
            4,
            "Examine the evaluation",
            "Research Evaluation",
            "Explore 15 transparent reference cases covering strong transfers, partial transfers, and familiar but structurally weak analogies.",
            ["Research-curated cases", "Reference classifications", "Live GPT-5.4 evaluation option"],
        ),
        unsafe_allow_html=True,
    )
    st.page_link(EVALUATION_PAGE, label="Open Research Evaluation")

st.markdown("## The workflow")
st.markdown(
    workflow_strip(
        [
            "Describe a mechanism",
            "Generate candidates",
            "Inspect relations",
            "Stress-test the transfer",
            "Produce a bounded hypothesis",
        ]
    ),
    unsafe_allow_html=True,
)

st.markdown("## Why AnalogyForge matters")
st.write(
    "LLMs can produce analogies that sound convincing while relying mainly on familiar concepts, shared vocabulary, or prototypical examples. "
    "AnalogyForge makes the transfer inspectable by separating structural correspondence, contextual similarity, familiarity, explanation groundedness, and transfer limitations."
)

why1, why2, why3 = st.columns(3)
with why1:
    st.markdown(
        card(
            "Separate semantic lenses",
            "Structural alignment, context similarity, and familiarity remain visible instead of being collapsed into one opaque score.",
        ),
        unsafe_allow_html=True,
    )
with why2:
    st.markdown(
        card(
            "Expose unsupported reasoning",
            "Explanation claims are linked to relation mappings so fluent but weakly grounded statements can be identified.",
        ),
        unsafe_allow_html=True,
    )
with why3:
    st.markdown(
        card(
            "Bound the transfer",
            "The system reports assumptions, breakpoints, a counter-analogy, and a suggested test rather than declaring an analogy true.",
        ),
        unsafe_allow_html=True,
    )

st.markdown("## Learn about the method")
st.page_link(METHOD_PAGE, label="Open Method and Paper")
st.caption(
    "The 15 reference cases are research-curated diagnostic examples, not an independently expert-validated gold standard."
)
