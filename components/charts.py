"""
charts.py
---------
Reusable Plotly chart builders, themed consistently with the dashboard's
medical-blue design language. Every chart is hover-enabled and styled
with a transparent background so it blends into the card surfaces.
"""

import plotly.graph_objects as go
import plotly.express as px
import pandas as pd

PRIMARY = "#0B5FFF"
TEAL = "#00B8A9"
ORANGE = "#F59E0B"
RED = "#DC2626"
INK = "#334155"

_BASE_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Inter, sans-serif", color=INK, size=12.5),
    margin=dict(l=10, r=10, t=30, b=10),
    hoverlabel=dict(bgcolor="white", font_size=12.5, font_family="Inter"),
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
)


def wound_area_trend_chart(df: pd.DataFrame) -> go.Figure:
    """Smooth line chart of wound area (cm²) over visits."""
    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=df["date"], y=df["wound_area_cm2"],
            mode="lines+markers",
            line=dict(color=PRIMARY, width=3, shape="spline"),
            marker=dict(size=7, color=PRIMARY),
            fill="tozeroy",
            fillcolor="rgba(11,95,255,0.08)",
            hovertemplate="<b>%{x|%d %b}</b><br>Wound area: %{y} cm²<extra></extra>",
            name="Wound Area",
        )
    )
    fig.update_layout(**_BASE_LAYOUT, height=300, title="Wound Area Trend (cm²)")
    fig.update_xaxes(showgrid=False)
    fig.update_yaxes(showgrid=True, gridcolor="#EEF2F8")
    return fig


def tissue_composition_chart(df: pd.DataFrame) -> go.Figure:
    """Stacked bar chart of tissue composition percentages."""
    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=df["date"], y=df["granulation_pct"], name="Granulation",
        marker_color=TEAL,
        hovertemplate="Granulation: %{y}%<extra></extra>",
    ))
    fig.add_trace(go.Bar(
        x=df["date"], y=df["slough_pct"], name="Slough",
        marker_color=ORANGE,
        hovertemplate="Slough: %{y}%<extra></extra>",
    ))
    fig.add_trace(go.Bar(
        x=df["date"], y=df["necrosis_pct"], name="Necrosis",
        marker_color=RED,
        hovertemplate="Necrosis: %{y}%<extra></extra>",
    ))
    fig.update_layout(
        **_BASE_LAYOUT, barmode="stack", height=300, title="Tissue Composition (%)"
    )
    fig.update_xaxes(showgrid=False)
    fig.update_yaxes(showgrid=True, gridcolor="#EEF2F8", range=[0, 100])
    return fig


def healing_probability_chart(df: pd.DataFrame) -> go.Figure:
    """Line chart of healing probability over time with target band."""
    fig = go.Figure()
    fig.add_hrect(y0=70, y1=100, fillcolor="rgba(22,163,74,0.06)", line_width=0)
    fig.add_trace(
        go.Scatter(
            x=df["date"], y=df["healing_probability"],
            mode="lines+markers",
            line=dict(color=TEAL, width=3, shape="spline"),
            marker=dict(size=7, color=TEAL),
            hovertemplate="<b>%{x|%d %b}</b><br>Healing probability: %{y}%<extra></extra>",
            name="Healing Probability",
        )
    )
    fig.update_layout(**_BASE_LAYOUT, height=300, title="Healing Probability Over Time")
    fig.update_xaxes(showgrid=False)
    fig.update_yaxes(showgrid=True, gridcolor="#EEF2F8", range=[0, 100])
    return fig


def area_reduction_chart(df: pd.DataFrame) -> go.Figure:
    """Bar chart of cumulative area reduction percentage."""
    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=df["date"], y=df["area_reduction_pct"],
        marker_color=PRIMARY,
        marker_line_width=0,
        hovertemplate="<b>%{x|%d %b}</b><br>Area reduced: %{y}%<extra></extra>",
        name="Area Reduction",
    ))
    fig.update_layout(**_BASE_LAYOUT, height=300, title="Area Reduction (%)")
    fig.update_xaxes(showgrid=False)
    fig.update_yaxes(showgrid=True, gridcolor="#EEF2F8")
    return fig


def visit_timeline_chart(df: pd.DataFrame) -> go.Figure:
    """Horizontal timeline of visits."""
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=df["date"], y=[1] * len(df),
        mode="markers+text",
        marker=dict(size=18, color=PRIMARY, line=dict(width=2, color="white")),
        text=[f"V{v}" for v in df["visit"]],
        textposition="top center",
        textfont=dict(size=11, color=INK),
        hovertemplate="<b>Visit %{text}</b><br>%{x|%d %b %Y}<extra></extra>",
    ))
    fig.update_layout(
        **_BASE_LAYOUT, height=160, title="Timeline of Visits",
        showlegend=False,
    )
    fig.update_yaxes(visible=False, range=[0.5, 1.5])
    fig.update_xaxes(showgrid=False)
    return fig


def weekly_progress_chart(df: pd.DataFrame) -> go.Figure:
    """Bar + line combo for weekly healing progress."""
    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=df["week"], y=df["progress_pct"],
        marker_color="rgba(11,95,255,0.18)",
        hovertemplate="%{x}: %{y}%<extra></extra>",
        name="Weekly Progress",
    ))
    fig.add_trace(go.Scatter(
        x=df["week"], y=df["progress_pct"],
        mode="lines+markers",
        line=dict(color=PRIMARY, width=3),
        marker=dict(size=8, color=PRIMARY),
        hovertemplate="%{x}: %{y}%<extra></extra>",
        name="Trend",
    ))
    fig.update_layout(**_BASE_LAYOUT, height=300, title="Weekly Progress (%)")
    fig.update_xaxes(showgrid=False)
    fig.update_yaxes(showgrid=True, gridcolor="#EEF2F8", range=[0, 100])
    return fig
