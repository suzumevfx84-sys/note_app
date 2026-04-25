"""
utils/charts.py
Graphiques Plotly pour l'application de notes
"""

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from scipy import stats as scipy_stats

# ── Thème ────────────────────────────────────────────────────────────────────
BG      = "#0d1117"
CARD    = "#161b22"
GRID    = "#21262d"
TEXT    = "#e6edf3"
BLUE    = "#58a6ff"
RED     = "#f78166"
GREEN   = "#3fb950"
PURPLE  = "#d2a8ff"
GOLD    = "#e3b341"

MENTION_COLORS = {
    "Très Bien":  GOLD,
    "Bien":       GREEN,
    "Assez Bien": BLUE,
    "Passable":   PURPLE,
    "Ajourné":    RED,
}

BASE = dict(
    paper_bgcolor=BG,
    plot_bgcolor=CARD,
    font=dict(family="monospace", color=TEXT, size=12),
    margin=dict(l=50, r=30, t=50, b=50),
    xaxis=dict(gridcolor=GRID, zerolinecolor=GRID),
    yaxis=dict(gridcolor=GRID, zerolinecolor=GRID),
)


def histogramme_moyennes(df_calc: pd.DataFrame) -> go.Figure:
    arr = df_calc["Moyenne"].dropna().values
    fig = go.Figure()

    fig.add_trace(go.Histogram(
        x=arr, nbinsx=min(max(int(np.sqrt(len(arr))), 5), 20),
        marker=dict(color=BLUE, opacity=0.75, line=dict(color=PURPLE, width=0.8)),
        name="Étudiants",
    ))

    # Ligne moyenne
    moy = float(np.mean(arr))
    fig.add_vline(x=moy, line_color=GOLD, line_width=2, line_dash="dash",
                  annotation_text=f"Moy. {moy:.2f}", annotation_font_color=GOLD)

    # Ligne 10 (seuil admis)
    fig.add_vline(x=10, line_color=RED, line_width=1.5, line_dash="dot",
                  annotation_text="Seuil 10", annotation_font_color=RED)

    fig.update_layout(**BASE,
                      title=dict(text="<b>Distribution des Moyennes Générales</b>",
                                 font=dict(size=15, color=TEXT)),
                      xaxis_title="Moyenne /20",
                      yaxis_title="Nombre d'étudiants")
    return fig


def barres_matieres(stats_mat: pd.DataFrame) -> go.Figure:
    fig = go.Figure()

    fig.add_trace(go.Bar(
        x=stats_mat["Matière"], y=stats_mat["Moyenne"],
        name="Moyenne", marker_color=BLUE,
        text=stats_mat["Moyenne"].astype(str), textposition="outside",
    ))
    fig.add_trace(go.Bar(
        x=stats_mat["Matière"], y=stats_mat["Min"],
        name="Min", marker_color=RED, opacity=0.7,
    ))
    fig.add_trace(go.Bar(
        x=stats_mat["Matière"], y=stats_mat["Max"],
        name="Max", marker_color=GREEN, opacity=0.7,
    ))

    fig.add_hline(y=10, line_color=GOLD, line_dash="dash", line_width=1.5,
                  annotation_text="Seuil 10", annotation_font_color=GOLD)

    fig.update_layout(**BASE,
                      title=dict(text="<b>Statistiques par Matière</b>",
                                 font=dict(size=15, color=TEXT)),
                      barmode="group",
                      yaxis_title="Note /20",
                      legend=dict(bgcolor=CARD, bordercolor=GRID))
    return fig


def camembert_mentions(repartition: pd.DataFrame) -> go.Figure:
    repartition = repartition[repartition["Effectif"] > 0]
    colors = [MENTION_COLORS.get(m, BLUE) for m in repartition["Mention"]]

    fig = go.Figure(go.Pie(
        labels=repartition["Mention"],
        values=repartition["Effectif"],
        marker=dict(colors=colors, line=dict(color=BG, width=2)),
        textinfo="label+percent",
        textfont=dict(size=12, color=TEXT),
        hole=0.35,
    ))

    fig.update_layout(
        paper_bgcolor=BG,
        font=dict(family="monospace", color=TEXT),
        title=dict(text="<b>Répartition des Mentions</b>",
                   font=dict(size=15, color=TEXT)),
        legend=dict(bgcolor=CARD, bordercolor=GRID),
        margin=dict(l=20, r=20, t=50, b=20),
    )
    return fig


def boxplot_matieres(df_calc: pd.DataFrame, matieres: list) -> go.Figure:
    fig = go.Figure()
    palette = [BLUE, PURPLE, GREEN, GOLD, RED, "#79c0ff", "#ffa657"]

    for i, m in enumerate(matieres):
        col = df_calc[m].dropna()
        fig.add_trace(go.Box(
            y=col, name=m,
            marker_color=palette[i % len(palette)],
            line_color=palette[i % len(palette)],
            fillcolor=f"rgba({int(palette[i%len(palette)][1:3],16)},"
                      f"{int(palette[i%len(palette)][3:5],16)},"
                      f"{int(palette[i%len(palette)][5:7],16)},0.15)",
            boxmean=True,
        ))

    fig.add_hline(y=10, line_color=RED, line_dash="dash", line_width=1.5,
                  annotation_text="Seuil 10", annotation_font_color=RED)

    fig.update_layout(**BASE,
                      title=dict(text="<b>Boîtes à Moustaches par Matière</b>",
                                 font=dict(size=15, color=TEXT)),
                      yaxis_title="Note /20")
    return fig


def radar_etudiant(df_calc: pd.DataFrame, matieres: list, numero: str) -> go.Figure:
    row = df_calc[df_calc["Numéro"] == numero]
    if row.empty:
        return None

    row = row.iloc[0]
    notes = [float(row[m]) for m in matieres]
    moy_classe = [float(df_calc[m].mean()) for m in matieres]

    categories = matieres + [matieres[0]]
    notes_closed = notes + [notes[0]]
    moy_closed   = moy_classe + [moy_classe[0]]

    fig = go.Figure()

    fig.add_trace(go.Scatterpolar(
        r=notes_closed, theta=categories,
        fill="toself", name=f"{row['Prénom']} {row['Nom']}",
        line=dict(color=BLUE, width=2),
        fillcolor="rgba(88,166,255,0.15)",
    ))
    fig.add_trace(go.Scatterpolar(
        r=moy_closed, theta=categories,
        fill="toself", name="Moyenne classe",
        line=dict(color=GOLD, width=1.5, dash="dash"),
        fillcolor="rgba(227,179,65,0.08)",
    ))

    fig.update_layout(
        paper_bgcolor=BG,
        font=dict(family="monospace", color=TEXT),
        polar=dict(
            bgcolor=CARD,
            radialaxis=dict(visible=True, range=[0, 20], color=TEXT, gridcolor=GRID),
            angularaxis=dict(color=TEXT, gridcolor=GRID),
        ),
        title=dict(text=f"<b>Profil — {row['Prénom']} {row['Nom']}</b>",
                   font=dict(size=14, color=TEXT)),
        legend=dict(bgcolor=CARD, bordercolor=GRID),
        margin=dict(l=60, r=60, t=60, b=60),
    )
    return fig
