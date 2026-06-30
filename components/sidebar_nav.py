"""
sidebar_nav.py
---------------
Renders the branded sidebar navigation and returns the selected page.
"""

import streamlit as st

NAV_ITEMS = {
    "Dashboard": "🏠  Dashboard",
    "Patient History": "📋  Patient History",
    "Upload Images": "📤  Upload Images",
    "AI Analysis": "🤖  AI Analysis",
    "Reports": "📑  Reports",
    "Settings": "⚙️  Settings",
}


def render_sidebar() -> str:
    with st.sidebar:
        st.markdown(
            """
            <div class="sidebar-brand">
                <div class="logo-badge">🏥</div>
                <div class="brand-text">
                    <strong>Apex Wound Care</strong>
                    <span>AI Diagnostics Suite</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        selection = st.radio(
            "Navigation",
            list(NAV_ITEMS.keys()),
            format_func=lambda key: NAV_ITEMS[key],
            label_visibility="collapsed",
        )

        st.markdown(
            """
            <div class="sidebar-footer">
                🔒 HIPAA &amp; DPDP compliant environment<br>
                Research Prototype — v1.0<br>
                Powered by Azure AI + XGBoost
            </div>
            """,
            unsafe_allow_html=True,
        )

    return selection
