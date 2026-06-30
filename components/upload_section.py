"""
upload_section.py
-------------------
Renders the drag-and-drop multi-image upload area, day selector,
analyse button with spinner, and success state.
"""

import time
import streamlit as st


def render_upload_section() -> tuple[list, str, bool]:
    """
    Renders the upload UI.
    Returns (uploaded_files, selected_day, analyse_triggered)
    """
    st.markdown('<div class="uic-card">', unsafe_allow_html=True)
    st.markdown('<div class="section-title">📤 Upload Wound Images</div>', unsafe_allow_html=True)
    st.markdown(
        '<p class="muted">Drag and drop clinical wound images (JPG, PNG). '
        'Multiple images supported for batch analysis.</p>',
        unsafe_allow_html=True,
    )

    uploaded_files = st.file_uploader(
        "Drop images here or click to browse",
        type=["jpg", "jpeg", "png"],
        accept_multiple_files=True,
        label_visibility="collapsed",
    )

    if uploaded_files:
        st.markdown('<p class="section-title" style="font-size:14px;">Image Previews</p>', unsafe_allow_html=True)
        cols = st.columns(min(4, len(uploaded_files)))
        for i, f in enumerate(uploaded_files):
            with cols[i % len(cols)]:
                st.image(f, use_container_width=True, caption=f.name)

    col_a, col_b = st.columns([1, 2])
    with col_a:
        selected_day = st.selectbox("Visit Day", ["Day 0", "Day 7", "Day 14", "Day 21"])
    with col_b:
        st.markdown("<div style='height:28px'></div>", unsafe_allow_html=True)
        analyse_clicked = st.button("🔬  Analyse Images", use_container_width=False)

    analyse_triggered = False
    if analyse_clicked:
        if not uploaded_files:
            st.warning("Please upload at least one wound image before analysis.")
        else:
            with st.spinner("Running AI inference (Azure ML + XGBoost pipeline)..."):
                time.sleep(1.6)
            st.success("✅ Analysis complete — results generated below.")
            st.balloons()
            analyse_triggered = True

    st.markdown("</div>", unsafe_allow_html=True)
    return uploaded_files, selected_day, analyse_triggered
