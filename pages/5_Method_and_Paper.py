"""Method, system architecture, and research foundation."""

from __future__ import annotations

import streamlit as st

from src.config import get_settings
from src.data_loader import load_paper_results
from src.ui import card, configure_page, hero
from visualizations.charts import paper_results_chart

PAPER_URL = "https://aclanthology.org/2025.inlg-main.28/"

configure_page("Method and Paper")
settings = get_settings()

hero(
    "Research and engineering",
    "Method and Paper",
    "Learn how AnalogyForge translates a complex-analogy research framework into an applied system for hypothesis generation, relational mapping, criticism, and evaluation.",
)

st.markdown("## Research foundation")
st.markdown("**From Prototypical to Relational: How LLMs Navigate Complex Analogies**  ")
st.caption("Mayukh Das and Wolf-Tilo Balke · Institute for Information Systems, TU Braunschweig")
st.markdown(f"[Read the paper on ACL Anthology]({PAPER_URL})")
st.write(
    "The paper studies four-way analogies in which every target is semantically plausible. "
    "It evaluates answers against ranked relational overlap, context-embedding similarity, and prototypicality. "
    "The reported results show stronger performance on contextual and prototypical measures than on fine-grained relational overlap."
)
results = load_paper_results()
st.plotly_chart(paper_results_chart(results), width="stretch")

st.markdown("## Live pipeline")
flow = st.columns(5)
steps = [
    ("1. Candidate generator", "Three competing transfer mechanisms with separate familiarity and structural estimates."),
    ("2. Graph extractor", "Independent source and target graphs with typed, directed, salient relations."),
    ("3. Relation mapper", "Exact, strong, partial, metaphorical, contradictory, and unmapped alignments."),
    ("4. High-precision critic", "GPT-5.4 identifies breakpoints, unsupported rationale claims, and counter-analogies."),
    ("5. Deterministic scorer", "Python calculates structure, coverage, direction, groundedness, risk, and ablation effects."),
]
for column, (title, text) in zip(flow, steps):
    with column:
        st.markdown(card(title, text), unsafe_allow_html=True)

st.markdown("## Model policy")
model1, model2, model3 = st.columns(3)
model1.metric("Public test default", settings.default_test_model)
model2.metric("Internal critic", settings.agent_model)
model3.metric("Evaluation judge", settings.evaluation_model)
st.write(
    "The public selector exposes only low-cost GPT-5.4 mini and nano options. The internal critic and evaluation judge remain fixed to GPT-5.4 so the expensive model is reserved for high-value reasoning stages."
)

st.markdown("## Deterministic structural score")
st.latex(
    r"S_{struct}=\frac{\sum_{r\in R_s} w_r\,a_r\,c_r\,d_r}{\sum_{r\in R_s}w_r}"
)
st.markdown(
    "- $w_r$: source-relation salience  \n"
    "- $a_r$: alignment factor for exact, strong, partial, metaphorical, contradictory, or unmapped relations  \n"
    "- $c_r$: mapping confidence  \n"
    "- $d_r$: directionality factor"
)
st.caption("This is a diagnostic construction, not a probability that an analogy is true.")

st.markdown("## Controlled relation ontology")
st.write(
    "Causal, functional, temporal, information flow, resource flow, control, dependency, constraint, feedback, adaptation, part–whole, goal, and associative relations. Predicates remain free text while relation types stay controlled."
)

st.markdown("## Evaluation design")
st.write(
    "The 15-case suite balances five strong, five partial, and five prototype-trap cases. Each case includes independently described source and target graphs, salience weights, reference mappings, breakpoints, a counter-analogy, a bounded hypothesis, evidence URLs, and review metadata."
)

st.markdown("## Limitations")
limitations = [
    "Live custom analyses infer relations from user descriptions and are not externally fact-checked.",
    "Familiarity is an LLM-generated proxy, not a corpus-grounded objective measure.",
    "The 15 cases are research-curated and transparent, but not independently expert validated.",
    "Graph extraction and criticism remain model-sensitive even with structured outputs.",
    "A high structural score supports a transfer hypothesis; it does not establish empirical truth.",
]
for limitation in limitations:
    st.markdown(f"- {limitation}")
