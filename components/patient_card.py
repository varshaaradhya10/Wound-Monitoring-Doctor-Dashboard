"""
patient_card.py
----------------
Renders the professional patient profile card.
"""

import streamlit as st
import pandas as pd
from utils.helpers import status_to_badge_class, risk_to_badge_class, initials


def render_patient_card(patient: pd.Series) -> None:
    st.markdown('<div class="uic-card">', unsafe_allow_html=True)
    col1, col2 = st.columns([1, 3])

    with col1:
        st.markdown(
            f"""<div class="patient-avatar">{initials(patient['name'])}</div>""",
            unsafe_allow_html=True,
        )

    with col2:
        status_badge = status_to_badge_class(patient["status"])
        risk_badge = risk_to_badge_class(patient["risk_level"])
        st.markdown(
            f"""
            <p class="patient-name">{patient['name']}</p>
            <p class="patient-meta">Case ID: {patient['patient_id']} &nbsp;•&nbsp;
            {patient['age']} yrs &nbsp;•&nbsp; {patient['gender']}</p>
            <div style="margin-top:8px; display:flex; gap:8px; flex-wrap:wrap;">
                <span class="badge {status_badge}">● {patient['status']}</span>
                <span class="badge {risk_badge}">⚠ {patient['risk_level']} Risk</span>
                <span class="badge badge-blue">🩹 {patient['stage']}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown(
        f"""
        <div class="info-grid">
            <div class="info-item">
                <div class="info-label">Diabetes Type</div>
                <div class="info-value">{patient['diabetes_type']}</div>
            </div>
            <div class="info-item">
                <div class="info-label">Attending Doctor</div>
                <div class="info-value">{patient['doctor']}</div>
            </div>
            <div class="info-item">
                <div class="info-label">Last Visit</div>
                <div class="info-value">{patient['last_visit_days_ago']} days ago</div>
            </div>
            <div class="info-item">
                <div class="info-label">Current Stage</div>
                <div class="info-value">{patient['stage']}</div>
            </div>
            <div class="info-item">
                <div class="info-label">Wound Area</div>
                <div class="info-value">{patient['wound_area_cm2']} cm²</div>
            </div>
            <div class="info-item">
                <div class="info-label">Model Confidence</div>
                <div class="info-value">{patient['confidence']}%</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown("</div>", unsafe_allow_html=True)
