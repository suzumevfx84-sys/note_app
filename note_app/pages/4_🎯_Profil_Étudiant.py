"""
pages/4_🎯_Profil_Étudiant.py
Fiche individuelle et radar de compétences d'un étudiant
"""

import streamlit as st
import pandas as pd
import numpy as np
import sys, os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from utils.calculs import get_mention_emoji
from utils.charts import radar_etudiant

st.set_page_config(page_title="Profil Étudiant", page_icon="🎯", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600&family=Syne:wght@700;800&display=swap');
html, body, [class*="css"] { font-family:'JetBrains Mono',monospace; background:#0d1117; color:#e6edf3; }
.block-container { padding-top:2rem; }
.section-title {
    font-family:'Syne',sans-serif; font-weight:800; font-size:1.3rem;
    color:#d2a8ff; margin:1.5rem 0 .8rem;
    border-bottom:1px solid #21262d; padding-bottom:.4rem;
}
.fiche {
    background:linear-gradient(135deg,#161b22,#1c2128);
    border:1px solid #30363d; border-radius:16px;
    padding:2rem; margin-bottom:1.5rem;
}
.fiche-name {
    font-family:'Syne',sans-serif; font-weight:800; font-size:1.8rem;
    color:#e6edf3; margin:0;
}
.fiche-num { color:#8b949e; font-size:.85rem; margin-top:.2rem; }
.note-mat {
    background:#0d1117; border:1px solid #21262d; border-radius:8px;
    padding:.7rem 1rem; text-align:center; margin:.3rem 0;
}
.note-mat-name { font-size:.75rem; color:#8b949e; text-transform:uppercase; }
.note-mat-val  { font-size:1.3rem; font-weight:700; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<h1 style="font-family:'Syne',sans-serif;font-weight:800;font-size:2.2rem;
           background:linear-gradient(90deg,#d2a8ff,#58a6ff);
           -webkit-background-clip:text;-webkit-text-fill-color:transparent;margin:0 0 .3rem">
  🎯 Profil Étudiant
</h1>
<p style="color:#8b949e;font-size:.9rem;margin-bottom:1.5rem">
  Fiche individuelle · Radar de compétences · Comparaison à la classe
</p>
""", unsafe_allow_html=True)

# ── Vérification ──────────────────────────────────────────────────────────────
if "df_calc" not in st.session_state or st.session_state["df_calc"] is None:
    st.warning("⚠️ Aucune donnée disponible. Allez sur **📝 Saisie des Notes** d'abord.")
    st.stop()

df_calc      = st.session_state["df_calc"]
matieres     = st.session_state["matieres"]
coefficients = st.session_state["coefficients"]

# ── Sélection étudiant ────────────────────────────────────────────────────────
options = [f"{row['Numéro']} — {row['Prénom']} {row['Nom']}" for _, row in df_calc.iterrows()]
choix = st.selectbox("Sélectionner un étudiant", options)
num_selec = choix.split(" — ")[0]

row = df_calc[df_calc["Numéro"] == num_selec].iloc[0]

# ══════════════════════════════════════════════════════════════════════════════
# FICHE ÉTUDIANT
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-title">① Fiche Individuelle</div>', unsafe_allow_html=True)

moy_val    = row["Moyenne"]
mention    = row["Mention"]
rang       = row["Rang"]
n_total    = len(df_calc)
admis      = moy_val >= 10

# Couleur selon mention
couleur_moy = (
    "#e3b341" if moy_val >= 14 else
    "#3fb950" if moy_val >= 12 else
    "#58a6ff" if moy_val >= 10 else
    "#f78166"
)

st.markdown(f"""
<div class="fiche">
  <div style="display:flex;justify-content:space-between;align-items:flex-start;flex-wrap:wrap;gap:1rem">
    <div>
      <div class="fiche-name">{row['Emoji']} {row['Prénom']} {row['Nom']}</div>
      <div class="fiche-num">N° {row['Numéro']}</div>
      <div style="margin-top:.8rem">
        <span style="background:rgba(88,166,255,.15);border:1px solid #58a6ff;
                     color:#58a6ff;border-radius:20px;padding:3px 14px;font-size:.8rem">
          Rang {rang} / {n_total}
        </span>
        &nbsp;
        <span style="background:{'rgba(63,185,80,.15)' if admis else 'rgba(247,129,102,.15)'};
                     border:1px solid {'#3fb950' if admis else '#f78166'};
                     color:{'#3fb950' if admis else '#f78166'};
                     border-radius:20px;padding:3px 14px;font-size:.8rem">
          {'✅ Admis' if admis else '❌ Ajourné'}
        </span>
      </div>
    </div>
    <div style="text-align:center">
      <div style="font-size:.8rem;color:#8b949e;text-transform:uppercase;letter-spacing:.08em">Moyenne générale</div>
      <div style="font-size:3rem;font-weight:800;color:{couleur_moy};line-height:1">{moy_val}/20</div>
      <div style="color:#d2a8ff;font-size:1rem;margin-top:.3rem">{row['Emoji']} {mention}</div>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)

# Notes par matière
st.markdown('<div class="section-title">② Notes par Matière</div>', unsafe_allow_html=True)

moy_classe = {m: df_calc[m].mean() for m in matieres}
cols_notes = st.columns(min(len(matieres), 4))

for i, mat in enumerate(matieres):
    note = row[mat]
    moy_c = moy_classe[mat]
    diff  = note - moy_c
    note_color = (
        "#e3b341" if note >= 14 else
        "#3fb950" if note >= 12 else
        "#58a6ff" if note >= 10 else
        "#f78166"
    )
    diff_str   = f"{'▲' if diff >= 0 else '▼'} {abs(diff):.2f} vs classe"
    diff_color = "#3fb950" if diff >= 0 else "#f78166"

    with cols_notes[i % 4]:
        st.markdown(f"""
        <div class="note-mat">
            <div class="note-mat-name">{mat}</div>
            <div class="note-mat-name">Coeff. {coefficients[mat]}</div>
            <div class="note-mat-val" style="color:{note_color}">{note}/20</div>
            <div style="font-size:.75rem;color:{diff_color};margin-top:.2rem">{diff_str}</div>
            <div style="font-size:.72rem;color:#8b949e">Moy. classe : {moy_c:.2f}</div>
        </div>
        """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# RADAR
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-title">③ Radar de Compétences vs Classe</div>', unsafe_allow_html=True)

fig_radar = radar_etudiant(df_calc, matieres, num_selec)
if fig_radar:
    col_r, col_txt = st.columns([2, 1])
    with col_r:
        st.plotly_chart(fig_radar, use_container_width=True)
    with col_txt:
        st.markdown("**Analyse des points forts / faibles**")
        for mat in matieres:
            note  = row[mat]
            moy_c = moy_classe[mat]
            diff  = note - moy_c
            icon  = "🟢" if diff >= 1 else ("🔴" if diff <= -1 else "🟡")
            st.markdown(f"{icon} **{mat}** : {note}/20 ({'+ ' if diff >= 0 else ''}{diff:.1f})")

        st.markdown("---")
        points_forts  = [m for m in matieres if row[m] - moy_classe[m] >= 1]
        points_faibles = [m for m in matieres if row[m] - moy_classe[m] <= -1]

        if points_forts:
            st.markdown(f"✅ **Points forts :** {', '.join(points_forts)}")
        if points_faibles:
            st.markdown(f"⚠️ **À améliorer :** {', '.join(points_faibles)}")
        if not points_forts and not points_faibles:
            st.markdown("📊 Performance dans la moyenne sur toutes les matières.")

# ══════════════════════════════════════════════════════════════════════════════
# CLASSEMENT relatif
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-title">④ Position dans la Classe</div>', unsafe_allow_html=True)

percentile = (n_total - rang) / n_total * 100
st.markdown(f"""
<div style="background:#161b22;border:1px solid #30363d;border-radius:12px;padding:1.5rem">
  <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:1rem;text-align:center">
    <div>
      <div style="font-size:.75rem;color:#8b949e;text-transform:uppercase">Rang</div>
      <div style="font-size:2rem;font-weight:700;color:#58a6ff">{rang}<span style="font-size:1rem;color:#8b949e">/{n_total}</span></div>
    </div>
    <div>
      <div style="font-size:.75rem;color:#8b949e;text-transform:uppercase">Meilleur que</div>
      <div style="font-size:2rem;font-weight:700;color:#3fb950">{percentile:.0f}%</div>
      <div style="font-size:.75rem;color:#8b949e">de la classe</div>
    </div>
    <div>
      <div style="font-size:.75rem;color:#8b949e;text-transform:uppercase">Écart à la moy.</div>
      <div style="font-size:2rem;font-weight:700;color:{'#3fb950' if moy_val >= df_calc['Moyenne'].mean() else '#f78166'}">
        {'▲' if moy_val >= df_calc['Moyenne'].mean() else '▼'}
        {abs(moy_val - df_calc['Moyenne'].mean()):.2f}
      </div>
    </div>
  </div>
</div>
""", unsafe_allow_html=True)
