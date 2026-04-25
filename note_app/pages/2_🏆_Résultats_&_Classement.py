"""
pages/2_🏆_Résultats_&_Classement.py
Tableau des résultats complet avec rang et mentions
"""

import streamlit as st
import pandas as pd
import numpy as np
import sys, os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from utils.calculs import calculer_moyennes_etudiants, stats_classe, repartition_mentions

st.set_page_config(page_title="Résultats & Classement", page_icon="🏆", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600&family=Syne:wght@700;800&display=swap');
html, body, [class*="css"] { font-family:'JetBrains Mono',monospace; background:#0d1117; color:#e6edf3; }
.block-container { padding-top:2rem; }
.section-title {
    font-family:'Syne',sans-serif; font-weight:800; font-size:1.3rem;
    color:#e3b341; margin:1.5rem 0 .8rem;
    border-bottom:1px solid #21262d; padding-bottom:.4rem;
}
.kpi-card {
    background:#161b22; border:1px solid #30363d; border-radius:12px;
    padding:1.2rem; text-align:center;
}
.kpi-label { font-size:.72rem; color:#8b949e; text-transform:uppercase; letter-spacing:.08em; }
.kpi-value { font-size:1.8rem; font-weight:700; color:#e6edf3; }
[data-testid="stMetric"] { background:#161b22; border:1px solid #21262d; border-radius:10px; padding:1rem; }
[data-testid="stMetricValue"] { color:#58a6ff !important; font-weight:700; }
.stButton > button {
    background:linear-gradient(135deg,#1f6feb,#388bfd);
    color:white; border:none; border-radius:8px;
    font-family:'JetBrains Mono',monospace; font-weight:600; padding:.5rem 1.2rem;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<h1 style="font-family:'Syne',sans-serif;font-weight:800;font-size:2.2rem;
           background:linear-gradient(90deg,#e3b341,#f78166);
           -webkit-background-clip:text;-webkit-text-fill-color:transparent;margin:0 0 .3rem">
  🏆 Résultats & Classement
</h1>
<p style="color:#8b949e;font-size:.9rem;margin-bottom:1.5rem">
  Tableau complet · Moyennes · Mentions · Rang
</p>
""", unsafe_allow_html=True)

# ── Vérification ──────────────────────────────────────────────────────────────
if "df_calc" not in st.session_state or st.session_state["df_calc"] is None:
    st.warning("⚠️ Aucune donnée disponible. Allez sur **📝 Saisie des Notes** pour commencer.")
    st.stop()

df_calc      = st.session_state["df_calc"]
matieres     = st.session_state["matieres"]
coefficients = st.session_state["coefficients"]

# ══════════════════════════════════════════════════════════════════════════════
# KPI GLOBAUX
# ══════════════════════════════════════════════════════════════════════════════
s = stats_classe(df_calc, matieres)

st.markdown('<div class="section-title">① Indicateurs Globaux de la Classe</div>', unsafe_allow_html=True)

c1, c2, c3, c4, c5, c6 = st.columns(6)
kpis = [
    (c1, "Étudiants",        str(s["n"]),              "#58a6ff"),
    (c2, "Moyenne classe",   f"{s['moyenne']}/20",     "#e3b341"),
    (c3, "Médiane",          f"{s['mediane']}/20",     "#d2a8ff"),
    (c4, "Écart-type",       str(s["ecart_type"]),     "#79c0ff"),
    (c5, "Admis ✅",          str(s["admis"]),          "#3fb950"),
    (c6, "Ajournés ❌",       str(s["ajournes"]),       "#f78166"),
]
for col, label, val, color in kpis:
    col.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">{label}</div>
        <div class="kpi-value" style="color:{color}">{val}</div>
    </div>
    """, unsafe_allow_html=True)

# Taux de réussite
st.markdown("<br>", unsafe_allow_html=True)
col_taux, col_min, col_max, col_q1, col_q3 = st.columns(5)
col_taux.metric("Taux de réussite", f"{s['taux_reussite']}%")
col_min.metric("Note min", f"{s['min']}/20")
col_max.metric("Note max", f"{s['max']}/20")
col_q1.metric("Q1 (25%)", f"{s['q1']}/20")
col_q3.metric("Q3 (75%)", f"{s['q3']}/20")

# ══════════════════════════════════════════════════════════════════════════════
# TABLEAU DE CLASSEMENT
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-title">② Tableau de Classement Complet</div>', unsafe_allow_html=True)

# Filtre
col_f1, col_f2, col_f3 = st.columns(3)
with col_f1:
    filtre_mention = st.multiselect(
        "Filtrer par mention",
        ["Très Bien", "Bien", "Assez Bien", "Passable", "Ajourné"],
        default=[]
    )
with col_f2:
    filtre_admis = st.selectbox("Filtrer par statut", ["Tous", "Admis ✅", "Ajournés ❌"])
with col_f3:
    recherche = st.text_input("Rechercher un étudiant (nom/numéro)", "")

df_affiche = df_calc.copy()

if filtre_mention:
    df_affiche = df_affiche[df_affiche["Mention"].isin(filtre_mention)]
if filtre_admis == "Admis ✅":
    df_affiche = df_affiche[df_affiche["Moyenne"] >= 10]
elif filtre_admis == "Ajournés ❌":
    df_affiche = df_affiche[df_affiche["Moyenne"] < 10]
if recherche:
    mask = (df_affiche["Nom"].str.contains(recherche.upper(), na=False) |
            df_affiche["Prénom"].str.contains(recherche.capitalize(), na=False) |
            df_affiche["Numéro"].str.contains(recherche, na=False))
    df_affiche = df_affiche[mask]

# Colonnes à afficher
cols_afficher = ["Rang", "Numéro", "Nom", "Prénom"] + matieres + ["Moyenne", "Mention", "Emoji", "Admis"]
df_display = df_affiche[cols_afficher].copy()
df_display.insert(5 + len(matieres), "Mention", df_display.pop("Mention"))

# Couleurs conditionnelles
def color_moyenne(val):
    if isinstance(val, float):
        if val >= 14:   return "color: #e3b341; font-weight:700"
        elif val >= 12: return "color: #3fb950; font-weight:700"
        elif val >= 10: return "color: #58a6ff"
        else:           return "color: #f78166"
    return ""

def color_admis(val):
    if "Oui" in str(val): return "color: #3fb950"
    if "Non" in str(val): return "color: #f78166"
    return ""

styled = df_display.style \
    .applymap(color_moyenne, subset=["Moyenne"]) \
    .applymap(color_admis, subset=["Admis"])

st.dataframe(styled, use_container_width=True, hide_index=True)
st.caption(f"Affichage : {len(df_affiche)} étudiant(s) sur {len(df_calc)}")

# ══════════════════════════════════════════════════════════════════════════════
# RÉPARTITION DES MENTIONS
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-title">③ Répartition des Mentions</div>', unsafe_allow_html=True)

rep = repartition_mentions(df_calc)
st.dataframe(rep, use_container_width=True, hide_index=True)

# ══════════════════════════════════════════════════════════════════════════════
# TOP 3
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-title">④ Podium — Top 3</div>', unsafe_allow_html=True)

top3 = df_calc.nsmallest(3, "Rang")
medals = ["🥇", "🥈", "🥉"]
cols_pod = st.columns(3)
for i, (_, row) in enumerate(top3.iterrows()):
    cols_pod[i].markdown(f"""
    <div style="background:#161b22;border:1px solid #30363d;border-radius:12px;
                padding:1.5rem;text-align:center">
        <div style="font-size:2.5rem">{medals[i]}</div>
        <div style="font-size:1.1rem;font-weight:700;color:#e6edf3;margin:.3rem 0">
            {row['Prénom']} {row['Nom']}
        </div>
        <div style="color:#8b949e;font-size:.82rem">{row['Numéro']}</div>
        <div style="font-size:1.6rem;font-weight:700;color:#e3b341;margin:.5rem 0">
            {row['Moyenne']}/20
        </div>
        <div style="color:#d2a8ff">{row['Emoji']} {row['Mention']}</div>
    </div>
    """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# EXPORT
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("---")
st.markdown("### ⬇️ Exporter les résultats")

cols_export = ["Rang", "Numéro", "Nom", "Prénom"] + matieres + ["Moyenne", "Mention", "Admis"]
csv = df_calc[cols_export].to_csv(index=False).encode("utf-8")
st.download_button(
    "⬇️ Télécharger le bulletin complet (CSV)",
    csv, file_name="resultats_classe.csv", mime="text/csv"
)
