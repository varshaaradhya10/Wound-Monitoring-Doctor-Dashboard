"""
prediction_card.py
-------------------
Renders the AI healing-prediction card with a circular progress
indicator (Plotly gauge), status badge, trend, confidence and reasons.
"""

import streamlit as st
import plotly.graph_objects as go
import pandas as pd
from utils.helpers import status_to_badge_class, status_to_hex


def _build_gauge(value: float, color: str) -> go.Figure:
    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=value,
            number={"suffix": "%", "font": {"size": 36, "color": "#0F172A"}},
            gauge={
                "axis": {"range": [0, 100], "visible": False},
                "bar": {"color": color, "thickness": 0.28},
                "bgcolor": "#EEF2F8",
                "borderwidth": 0,
                "shape": "angular",
            },
            domain={"x": [0, 1], "y": [0, 1]},
        )
    )
    fig.update_layout(
        height=220,
        margin=dict(l=10, r=10, t=10, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font={"family": "Inter, sans-serif"},
    )
    return fig


def render_prediction_card(patient: pd.Series, trend_pct: float, reasons: list[str]) -> None:
    st.markdown('<div class="uic-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">🤖 AI Healing Prediction</div>', unsafe_allow_html=True)

    color = status_to_hex(patient["status"])
    col1, col2 = st.columns([1, 1.3])

    with col1:
        fig = _build_gauge(patient["healing_probability"], color)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})
        badge_class = status_to_badge_class(patient["status"])
        trend_symbol = "▲" if trend_pct >= 0 else "▼"
        st.markdown(
            f"""
            <div class="prediction-status">
                <span class="badge {badge_class}" style="font-size:14px; padding:7px 18px;">
                    {patient['status']}
                </span>
                <div class="confidence-pill">
                    Confidence: {patient['confidence']}% &nbsp;|&nbsp;
                    Trend: {trend_symbol} {abs(trend_pct):.1f}%
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            '<p style="font-weight:700; color:#0F172A; margin-bottom:6px;">Key Reasons</p>',
            unsafe_allow_html=True,
        )
        items_html = "".join(
            f"""<div class="reason-item"><div class="reason-dot"></div><div>{r}</div></div>"""
            for r in reasons
        )
        st.markdown(items_html, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)
