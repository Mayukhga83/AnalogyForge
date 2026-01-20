"""Shared Streamlit UI helpers."""

from __future__ import annotations

from html import escape

import pandas as pd
import streamlit as st

from src.config import get_settings
from src.schemas import AuditAnalysis, CandidateAnalogy


def configure_page(title: str) -> None:
    st.set_page_config(
        page_title=f"{title} · AnalogyForge",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    apply_global_style()
    render_sidebar()


def apply_global_style() -> None:
    st.markdown(
        """
        <style>
        :root { --af-accent:#7c8cff; --af-cyan:#67e8f9; --af-bg:#0b1020; }
        .stApp { background: linear-gradient(180deg,#0a0f1f 0%,#10172a 100%); }
        [data-testid="stSidebar"] { background:#0b1120; border-right:1px solid #24304a; }
        .af-hero { padding:2.2rem 2.4rem; border:1px solid #263452; border-radius:22px;
                   background:linear-gradient(135deg,rgba(124,140,255,.16),rgba(103,232,249,.06));
                   margin-bottom:1.25rem; }
        .af-kicker { color:#9ca9ff; text-transform:uppercase; letter-spacing:.16em;
                     font-size:.76rem; font-weight:700; }
        .af-title { font-size:3rem; line-height:1.05; font-weight:800; margin:.45rem 0 .7rem; }
        .af-subtitle { color:#c5cee0; max-width:1040px; font-size:1.08rem; }
        .af-hero-chips { margin-top:1rem; }
        .af-hero-chips .af-chip { background:rgba(124,140,255,.16); border:1px solid rgba(124,140,255,.28);
                                  color:#e4e8ff; font-weight:650; }
        .af-card { min-height:178px; padding:1.25rem; border:1px solid #293754;
                   border-radius:16px; background:rgba(16,24,43,.78); }
        .af-card h3 { margin-top:0; font-size:1.05rem; }
        .af-chip { display:inline-block; padding:.28rem .58rem; margin:.12rem;
                   border-radius:999px; background:#1c2944; color:#cdd6f4; font-size:.78rem; }
        .af-note { padding:.85rem 1rem; border-left:3px solid #7c8cff;
                   background:rgba(124,140,255,.08); border-radius:8px; }
        .af-creator { padding:1rem 1.15rem; border-left:4px solid #8b94a7;
                      background:rgba(255,255,255,.045); border-radius:4px;
                      margin:.25rem 0 1.15rem; }
        .af-creator p { margin:.22rem 0; color:#d9dfeb; }
        .af-creator strong { color:#f4f6fb; }
        .af-creator a { color:#91a2ff; text-decoration:underline; }
        .af-research { padding:1.1rem 1.2rem; border:1px solid #293754;
                       background:rgba(16,24,43,.72); border-radius:14px; margin-bottom:1.3rem; }
        .af-research h3 { margin:.05rem 0 .55rem; }
        .af-research p { margin:.25rem 0; color:#cbd4e5; }
        .af-research a { color:#9ba9ff; font-weight:700; }
        .af-guide-card { min-height:245px; padding:1.25rem; border:1px solid #293754;
                         border-radius:16px; background:rgba(16,24,43,.78); margin-bottom:.55rem; }
        .af-guide-number { color:#9ca9ff; font-size:.76rem; font-weight:800;
                           letter-spacing:.12em; text-transform:uppercase; }
        .af-guide-card h3 { margin:.35rem 0 .2rem; font-size:1.2rem; }
        .af-guide-page { color:#91a2ff; font-size:.86rem; font-weight:700; margin-bottom:.7rem; }
        .af-guide-card p { color:#cbd4e5; }
        .af-guide-card ul { margin:.65rem 0 0; padding-left:1.15rem; color:#d7ddeb; }
        .af-workflow { display:flex; gap:.55rem; flex-wrap:wrap; align-items:center;
                       padding:1rem 1.1rem; border:1px solid #293754; border-radius:14px;
                       background:rgba(16,24,43,.6); margin:.4rem 0 1.5rem; }
        .af-workflow-step { padding:.55rem .72rem; border-radius:10px; background:#17233d;
                            color:#e3e8f4; font-weight:650; font-size:.88rem; }
        .af-workflow-arrow { color:#7c8cff; font-weight:800; }
        div[data-testid="stMetric"] { background:rgba(17,25,45,.78); border:1px solid #293754;
                   padding:.8rem; border-radius:14px; }
        div[data-testid="stDataFrame"] { border:1px solid #293754; border-radius:12px; }
        .stButton > button { border-radius:10px; font-weight:650; min-height:2.8rem; }
        div[role="radiogroup"] { gap:1rem !important; width:100%; }
        div[role="radiogroup"] > label { flex:1 1 0; min-height:82px; padding:1rem 1.15rem !important;
                                         border:1px solid #33415f; border-radius:14px;
                                         background:rgba(16,24,43,.82); align-items:center; }
        div[role="radiogroup"] > label:hover { border-color:#6678b9; background:rgba(25,35,61,.9); }
        div[role="radiogroup"] > label:has(input:checked) { border-color:#7c8cff;
                                                            box-shadow:0 0 0 1px rgba(124,140,255,.28);
                                                            background:rgba(124,140,255,.12); }
        div[role="radiogroup"] > label p { font-size:1.08rem !important; font-weight:760 !important;
                                           line-height:1.35 !important; }
        @media (max-width: 800px) {
          .af-title { font-size:2.25rem; }
          .af-guide-card { min-height:auto; }
          div[role="radiogroup"] { flex-direction:column !important; }
          div[role="radiogroup"] > label { width:100%; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_sidebar() -> None:
    settings = get_settings()
    st.sidebar.markdown("## AnalogyForge")
    st.sidebar.caption("Generate, inspect, and stress-test cross-domain analogies")
    if settings.openai_api_key:
        st.sidebar.success("Owner API key connected")
    else:
        st.sidebar.warning("Live API analysis unavailable")
    st.sidebar.markdown("---")
    st.sidebar.markdown("**Model policy**")
    st.sidebar.caption(
        f"Testing: `{settings.default_test_model}`\n\n"
        f"Critic/evaluation: `{settings.agent_model}`\n\n"
        f"Embeddings: `{settings.embedding_model}`"
    )
    st.sidebar.markdown("---")
    st.sidebar.caption("Scores are diagnostic measures, not probabilities that an analogy is true.")


def hero(
    kicker: str,
    title: str,
    subtitle: str,
    chips: list[str] | None = None,
) -> None:
    chip_html = "".join(
        f'<span class="af-chip">{escape(chip)}</span>' for chip in (chips or [])
    )
    chips_block = f'<div class="af-hero-chips">{chip_html}</div>' if chip_html else ""
    st.markdown(
        f"""
        <div class="af-hero">
          <div class="af-kicker">{escape(kicker)}</div>
          <div class="af-title">{escape(title)}</div>
          <div class="af-subtitle">{escape(subtitle)}</div>
          {chips_block}
        </div>
        """,
        unsafe_allow_html=True,
    )


def card(title: str, text: str, chips: list[str] | None = None) -> str:
    chip_html = "".join(f'<span class="af-chip">{escape(chip)}</span>' for chip in (chips or []))
    return (
        f'<div class="af-card"><h3>{escape(title)}</h3>'
        f'<p>{escape(text)}</p>{chip_html}</div>'
    )


def creator_card(name: str, institution: str, email: str) -> str:
    """Render the compact full-width creator panel used across the user's CV demos."""
    safe_email = escape(email)
    return (
        '<div class="af-creator">'
        f'<p><strong>Developed by {escape(name)}</strong></p>'
        f'<p>{escape(institution)}</p>'
        f'<p><a href="mailto:{safe_email}">{safe_email}</a></p>'
        '</div>'
    )


def research_foundation_card(title: str, authors: str, url: str) -> str:
    return (
        '<div class="af-research">'
        '<h3>Research foundation</h3>'
        f'<p><strong>{escape(title)}</strong></p>'
        f'<p>{escape(authors)}</p>'
        f'<p><a href="{escape(url)}" target="_blank" rel="noopener noreferrer">Read the paper on ACL Anthology</a></p>'
        '</div>'
    )


def guide_card(
    number: int,
    title: str,
    page_name: str,
    description: str,
    outputs: list[str],
) -> str:
    items = "".join(f"<li>{escape(item)}</li>" for item in outputs)
    return (
        '<div class="af-guide-card">'
        f'<div class="af-guide-number">Step {number}</div>'
        f'<h3>{escape(title)}</h3>'
        f'<div class="af-guide-page">Page: {escape(page_name)}</div>'
        f'<p>{escape(description)}</p>'
        f'<ul>{items}</ul>'
        '</div>'
    )


def workflow_strip(steps: list[str]) -> str:
    parts: list[str] = []
    for index, step in enumerate(steps):
        if index:
            parts.append('<span class="af-workflow-arrow">→</span>')
        parts.append(f'<span class="af-workflow-step">{escape(step)}</span>')
    return f'<div class="af-workflow">{"".join(parts)}</div>'


def candidate_card(candidate: CandidateAnalogy) -> None:
    st.markdown(f"### {candidate.title}")
    st.write(candidate.transfer_statement)
    c1, c2 = st.columns(2)
    c1.metric("Estimated structural fit", f"{candidate.estimated_structural_fit:.0%}")
    c2.metric("Familiarity proxy", f"{candidate.estimated_familiarity:.0%}")
    st.caption(f"Novelty: {candidate.novelty}")
    st.info(candidate.caveat)


def mapping_dataframe(analysis: AuditAnalysis) -> pd.DataFrame:
    source_lookup = {r.id: r.triple for r in analysis.source_graph.relations}
    target_lookup = {r.id: r.triple for r in analysis.target_graph.relations}
    rows = []
    for mapping in analysis.mappings:
        rows.append(
            {
                "ID": mapping.id,
                "Source relation": source_lookup.get(mapping.source_relation_id, mapping.source_relation_id),
                "Target relation": target_lookup.get(
                    mapping.target_relation_id or "", mapping.target_relation_id or "Unmapped"
                ),
                "Alignment": mapping.alignment_type.value,
                "Confidence": mapping.mapping_confidence,
                "Direction preserved": mapping.direction_preserved,
                "Limitation": mapping.limitation,
            }
        )
    return pd.DataFrame(rows)
