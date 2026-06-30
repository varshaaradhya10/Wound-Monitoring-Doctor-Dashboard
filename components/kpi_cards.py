"""
kpi_cards.py
------------
Renders the top-row KPI summary cards (Total Patients, Healing Rate, etc.)
"""

import streamlit as st
from utils.helpers import trend_arrow


def render_kpi_row(kpis: list[dict]) -> None:
    """
    kpis: list of dicts with keys: icon, value, label, trend (float, % change)
    """
    cols = st.columns(len(kpis))
    for col, kpi in zip(cols, kpis):
        with col:
            st.markdown(
                f"""
                <div class="kpi-card">
                    <div class="kpi-icon">{kpi['icon']}</div>
                    <div class="kpi-value">{kpi['value']}</div>
                    <div class="kpi-label">{kpi['label']}</div>
                    {trend_arrow(kpi['trend'])}
                </div>
                """,
                unsafe_allow_html=True,
            )
