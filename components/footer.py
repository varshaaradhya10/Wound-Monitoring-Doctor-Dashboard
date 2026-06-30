"""
footer.py
---------
Renders the global footer bar shown on every page.
"""

import streamlit as st


def render_footer() -> None:
    st.markdown(
        """
        <div class="footer-bar">
            <div>🔬 <b>Research Prototype</b> — Not for Clinical Use</div>
            <div>Version 1.0</div>
            <div>⚡ Powered by Azure AI + XGBoost</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
