"""
pages/3_📈_Analyse_Statistique.py
Graphiques et statistiques descriptives de la classe
"""

import streamlit as st
import pandas as pd
import numpy as np
import sys, os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from utils.calculs import stats_par_matiere, repartition_mentions
from utils.charts import histogramme_moyennes, barres_matieres, camembert_mentions, boxplot_matieres

st.set_page_config(page_title="Analyse Statistique", page_icon="📈", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600&family=Syne:wght@700;800&display=swap');
html, body, [class*="css"] { font-family:'JetBrains Mono',monospace; background:#0d1117; color:#e6edf3; }
.block-container { padding-top:2rem; }
.section-title {
    font-family:'Syne',sans-serif; font-weight:800; font-size:1.3rem;
    color:#3fb950; margin:1.5rem 0 .8rem;
    border-bottom:1px solid #21262d; padding-bottom:.4rem;
}
.stat-card {
    background:#161b22; border:1px solid #30363d; border-radius:10px;
    padding:1rem; text-align:center;
}
.stat-label { font-size:.72rem; color:#8b949e; text-transform:uppercase; letter-spacing:.08em; }
.stat-value { font-size:1.4rem; font-weight:700; color:#e6edf3; }
.interp {
    background:rgba(88,166,255,.07); border-left:3px solid #58a6ff;
    border-radius:0 8px 8px 0; padding:.8rem 1.1rem;
    color:#c9d1d9; font-size:.88rem; margin:.5rem 0;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<h1 style="font-family:'Syne',sans-serif;font-weight:800;font-size:2.2rem;
           background:linear-gradient(90deg,#3fb950,#58a6ff);
           -webkit-background-clip:text;-webkit-text-fill-color:transparent;margin:0 0 .3rem">
  📈 Analyse Statistique
</h1>
<p style="color:#8b949e;font-size:.9rem;margin-bottom:1.5rem">
  Graphiques interactifs · Statistiques par matière · Distribution des notes
</p>
""", unsafe_allow_html=True)

# ── Vérification ──────────────────────────────────────────────────────────────
if "df_calc" not in st.session_state or st.session_state["df_calc"] is None:
    st.warning("⚠️ Aucune donnée disponible. Allez sur **📝 Saisie des Notes** d'abord.")
    st.stop()

df_calc      = st.session_state["df_calc"]
matieres     = st.session_state["matieres"]
coefficients = st.session_state["coefficients"]

# ══════════════════════════════════════════════════════════════════════════════
# SECTION 1 — Distribution des moyennes
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-title">① Distribution des Moyennes Générales</div>', unsafe_allow_html=True)

col_hist, col_pie = st.columns(2)
with col_hist:
    st.plotly_chart(histogramme_moyennes(df_calc), use_container_width=True)
with col_pie:
    rep = repartition_mentions(df_calc)
    st.plotly_chart(camembert_mentions(rep), use_container_width=True)

# Interprétation automatique
moy = df_calc["Moyenne"].mean()
std = df_calc["Moyenne"].std()
taux = (df_calc["Moyenne"] >= 10).sum() / len(df_calc) * 100

if taux >= 80:
    niveau = "excellente"
    color  = "#3fb950"
elif taux >= 60:
    niveau = "satisfaisante"
    color  = "#e3b341"
else:
    niveau = "préoccupante"
    color  = "#f78166"

st.markdown(f"""
<div class="interp">
    💡 <strong>Interprétation :</strong> La classe présente une performance <strong style="color:{color}">{niveau}</strong>
    avec un taux de réussite de <strong>{taux:.1f}%</strong>.
    La moyenne générale est de <strong>{moy:.2f}/20</strong> (σ = {std:.2f}).
    {"La dispersion est faible, le groupe est homogène." if std < 3 else "La dispersion est importante, le groupe est hétérogène."}
</div>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# SECTION 2 — Statistiques par matière
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-title">② Statistiques par Matière</div>', unsafe_allow_html=True)

stats_mat = stats_par_matiere(df_calc, matieres)
st.dataframe(stats_mat, use_container_width=True, hide_index=True)

col_bar, col_box = st.columns(2)
with col_bar:
    st.plotly_chart(barres_matieres(stats_mat), use_container_width=True)
with col_box:
    st.plotly_chart(boxplot_matieres(df_calc, matieres), use_container_width=True)

# Matière avec la meilleure et plus faible moyenne
best_mat = stats_mat.loc[stats_mat["Moyenne"].idxmax(), "Matière"]
worst_mat = stats_mat.loc[stats_mat["Moyenne"].idxmin(), "Matière"]
best_val  = stats_mat["Moyenne"].max()
worst_val = stats_mat["Moyenne"].min()

st.markdown(f"""
<div class="interp">
    💡 La matière avec la meilleure moyenne est <strong style="color:#3fb950">{best_mat}</strong>
    ({best_val:.2f}/20) et celle avec la plus faible est
    <strong style="color:#f78166">{worst_mat}</strong> ({worst_val:.2f}/20).
    {"⚠️ Attention : " + worst_mat + " a une moyenne inférieure à 10, ce qui est préoccupant." if worst_val < 10 else ""}
</div>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# SECTION 3 — Tableau récap descriptif complet
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-title">③ Résumé Statistique Descriptif Complet</div>', unsafe_allow_html=True)

moyennes_arr = df_calc["Moyenne"].dropna()
from scipy import stats as scipy_stats

if len(moyennes_arr) >= 3:
    shapiro_w, shapiro_p = scipy_stats.shapiro(moyennes_arr)
    is_normal = shapiro_p > 0.05
else:
    shapiro_w, shapiro_p, is_normal = None, None, None

skewness = float(scipy_stats.skew(moyennes_arr))
kurtosis = float(scipy_stats.kurtosis(moyennes_arr))

recap_data = {
    "Statistique": [
        "N (effectif)", "Moyenne générale", "Médiane", "Écart-type",
        "Variance", "Note min", "Note max", "Étendue",
        "Q1 (25%)", "Q3 (75%)", "IQR",
        "Asymétrie (Skewness)", "Aplatissement (Kurtosis)",
        "Admis (≥10)", "Ajournés (<10)", "Taux de réussite",
        "Shapiro-Wilk W", "Shapiro-Wilk p-value", "Distribution normale ?"
    ],
    "Valeur": [
        len(moyennes_arr),
        f"{moyennes_arr.mean():.4f}",
        f"{moyennes_arr.median():.4f}",
        f"{moyennes_arr.std(ddof=1):.4f}",
        f"{moyennes_arr.var(ddof=1):.4f}",
        f"{moyennes_arr.min():.4f}",
        f"{moyennes_arr.max():.4f}",
        f"{moyennes_arr.max() - moyennes_arr.min():.4f}",
        f"{np.percentile(moyennes_arr, 25):.4f}",
        f"{np.percentile(moyennes_arr, 75):.4f}",
        f"{np.percentile(moyennes_arr, 75) - np.percentile(moyennes_arr, 25):.4f}",
        f"{skewness:.4f}",
        f"{kurtosis:.4f}",
        int((df_calc["Moyenne"] >= 10).sum()),
        int((df_calc["Moyenne"] < 10).sum()),
        f"{(df_calc['Moyenne'] >= 10).sum() / len(df_calc) * 100:.2f}%",
        f"{shapiro_w:.5f}" if shapiro_w else "N/A",
        f"{shapiro_p:.5f}" if shapiro_p else "N/A",
        ("✅ Oui" if is_normal else "❌ Non") if is_normal is not None else "N/A",
    ],
    "Interprétation": [
        "Nombre total d'étudiants", "Moyenne pondérée de la classe",
        "Valeur centrale", "Dispersion autour de la moyenne",
        "Écart-type au carré", "Note la plus basse",
        "Note la plus haute", "Max - Min",
        "1er quartile", "3e quartile", "Plage interquartile",
        "Symétrie de la distribution", "Aplatissement de la distribution",
        "Étudiants ayant réussi", "Étudiants ajournés",
        "Proportion de réussite",
        "Statistique du test", "Seuil α = 5%",
        "H₀ : distribution normale",
    ]
}

st.dataframe(pd.DataFrame(recap_data), use_container_width=True, hide_index=True)

csv = pd.DataFrame(recap_data).to_csv(index=False).encode("utf-8")
st.download_button("⬇️ Exporter le rapport statistique (CSV)", csv,
                   file_name="analyse_statistique.csv", mime="text/csv")
