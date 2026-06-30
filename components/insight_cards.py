"""
insight_cards.py
-----------------
Renders the AI Insights section: Top Factors, Recommendations,
Warnings, Clinical Notes and Risk Indicators.
"""

import streamlit as st
import pandas as pd


def render_top_factors(factors: list[dict]) -> None:
    st.markdown('<div class="uic-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">📊 Top Contributing Factors</div>', unsafe_allow_html=True)
    icon_map = {"Positive": "🟢", "Negative": "🔴", "Neutral": "🟡"}
    for f in factors:
        st.markdown(
            f"""<div class="reason-item"><div>{icon_map.get(f['impact'], '⚪')}</div>
            <div>{f['factor']}</div></div>""",
            unsafe_allow_html=True,
        )
    st.markdown("</div>", unsafe_allow_html=True)


def render_recommendations(items: list[str]) -> None:
    st.markdown('<div class="uic-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">✅ Clinical Recommendations</div>', unsafe_allow_html=True)
    for r in items:
        st.markdown(
            f"""<div class="reason-item"><div class="reason-dot" style="background:#16A34A;"></div>
            <div>{r}</div></div>""",
            unsafe_allow_html=True,
        )
    st.markdown("</div>", unsafe_allow_html=True)


def render_warnings(items: list[str], risk_level: str) -> None:
    st.markdown('<div class="uic-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">⚠️ Warnings &amp; Risk Indicators</div>', unsafe_allow_html=True)
    color = "#DC2626" if risk_level == "High" else ("#F59E0B" if risk_level == "Medium" else "#16A34A")
    for w in items:
        st.markdown(
            f"""<div class="reason-item"><div class="reason-dot" style="background:{color};"></div>
            <div>{w}</div></div>""",
            unsafe_allow_html=True,
        )
    st.markdown("</div>", unsafe_allow_html=True)


def render_clinical_notes(note: str) -> None:
    st.markdown('<div class="uic-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">📝 Clinical Notes</div>', unsafe_allow_html=True)
    st.markdown(f'<p class="muted" style="font-size:13.5px; line-height:1.6;">{note}</p>', unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)
