"""
app.py — Page d'accueil
Lancez avec : python -m streamlit run app.py
"""

import streamlit as st

st.set_page_config(
    page_title="GestiNotes — Licence",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@300;400;600&family=Syne:wght@700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'JetBrains Mono', monospace;
    background-color: #0d1117;
    color: #e6edf3;
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#161b22,#0d1117);
    border-right: 1px solid #21262d;
}
[data-testid="stSidebar"] * { color: #c9d1d9 !important; }

.stButton > button {
    background: linear-gradient(135deg,#1f6feb,#388bfd);
    color: white; border: none; border-radius: 8px;
    font-family: 'JetBrains Mono', monospace; font-weight: 600;
    padding: 0.55rem 1.4rem;
    transition: transform .15s, box-shadow .15s;
}
.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 20px rgba(31,111,235,.4);
}
[data-testid="stMetric"] {
    background:#161b22; border:1px solid #21262d;
    border-radius:10px; padding:1rem;
}
[data-testid="stMetricValue"] { color:#58a6ff !important; font-weight:700; }
.block-container { padding-top:2rem; max-width:1100px; }

.hero {
    background: linear-gradient(135deg,#161b22,#1c2128);
    border: 1px solid #30363d; border-radius:16px;
    padding: 3rem; text-align:center; margin-bottom:2rem;
    position:relative; overflow:hidden;
}
.hero::before {
    content:''; position:absolute; inset:0;
    background: radial-gradient(ellipse at 50% 0%,rgba(88,166,255,.1),transparent 70%);
}
.hero-title {
    font-family:'Syne',sans-serif; font-weight:800; font-size:2.8rem;
    background:linear-gradient(90deg,#58a6ff,#d2a8ff,#e3b341);
    -webkit-background-clip:text; -webkit-text-fill-color:transparent;
    margin:0 0 .5rem;
}
.hero-sub { color:#8b949e; font-size:1rem; margin-bottom:1.5rem; }
.badge {
    display:inline-block; background:rgba(88,166,255,.12);
    border:1px solid rgba(88,166,255,.3); color:#58a6ff;
    border-radius:20px; padding:3px 14px;
    font-size:.78rem; font-weight:600; margin:0 4px;
}

.feat-grid { display:grid; grid-template-columns:repeat(3,1fr); gap:1.2rem; margin-bottom:2rem; }
.feat-card {
    background:#161b22; border:1px solid #21262d; border-radius:12px;
    padding:1.4rem; transition:border-color .25s, transform .2s;
}
.feat-card:hover { border-color:#58a6ff; transform:translateY(-3px); }
.feat-icon { font-size:2rem; margin-bottom:.5rem; }
.feat-title { font-family:'Syne',sans-serif; font-weight:700; color:#e6edf3; margin-bottom:.4rem; }
.feat-desc { color:#8b949e; font-size:.82rem; line-height:1.5; }

.step {
    display:flex; gap:1rem; align-items:flex-start;
    background:#161b22; border:1px solid #21262d;
    border-radius:10px; padding:1rem 1.2rem; margin-bottom:.7rem;
}
.step-num {
    min-width:32px; height:32px;
    background:linear-gradient(135deg,#1f6feb,#388bfd);
    border-radius:50%; display:flex; align-items:center;
    justify-content:center; font-weight:700; color:white; flex-shrink:0;
}
.step-text { color:#c9d1d9; font-size:.88rem; line-height:1.6; }
.step-text strong { color:#58a6ff; }
</style>
""", unsafe_allow_html=True)

# ── HERO ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <div class="hero-title">🎓 GestiNotes</div>
  <p class="hero-sub">Gestion et analyse des notes étudiants — Niveau Licence</p>
  <span class="badge">Streamlit</span>
  <span class="badge">Python</span>
  <span class="badge">Plotly</span>
  <span class="badge">Pandas</span>
</div>
""", unsafe_allow_html=True)

# ── FEATURES ─────────────────────────────────────────────────────────────────
st.markdown("""
<div class="feat-grid">
  <div class="feat-card">
    <div class="feat-icon">📝</div>
    <div class="feat-title">Saisie des Notes</div>
    <div class="feat-desc">Ajoutez les étudiants un par un avec leurs notes par matière et coefficients personnalisables. Import CSV possible.</div>
  </div>
  <div class="feat-card">
    <div class="feat-icon">📊</div>
    <div class="feat-title">Calculs Automatiques</div>
    <div class="feat-desc">Moyenne pondérée, mention, admission, rang dans la classe — tout calculé instantanément.</div>
  </div>
  <div class="feat-card">
    <div class="feat-icon">📈</div>
    <div class="feat-title">Analyse Statistique</div>
    <div class="feat-desc">Moyenne de classe, écart-type, min/max, histogramme, boxplot, répartition des mentions.</div>
  </div>
  <div class="feat-card">
    <div class="feat-icon">🏆</div>
    <div class="feat-title">Classement</div>
    <div class="feat-desc">Tableau de classement complet avec rang, mention et statut d'admission pour chaque étudiant.</div>
  </div>
  <div class="feat-card">
    <div class="feat-icon">🎯</div>
    <div class="feat-title">Profil Étudiant</div>
    <div class="feat-desc">Graphique radar individuel comparant les notes de l'étudiant à la moyenne de la classe.</div>
  </div>
  <div class="feat-card">
    <div class="feat-icon">⬇️</div>
    <div class="feat-title">Export</div>
    <div class="feat-desc">Téléchargez le bulletin complet de la classe en CSV, prêt pour votre rapport.</div>
  </div>
</div>
""", unsafe_allow_html=True)

# ── GUIDE ─────────────────────────────────────────────────────────────────────
st.markdown("### 🚀 Comment utiliser l'application")
st.markdown("""
<div class="step">
  <div class="step-num">1</div>
  <div class="step-text"><strong>📝 Saisie des Notes</strong> — Configurez vos matières et coefficients, puis ajoutez les étudiants un par un ou importez un fichier CSV.</div>
</div>
<div class="step">
  <div class="step-num">2</div>
  <div class="step-text"><strong>📊 Résultats & Classement</strong> — Consultez le tableau complet avec moyennes, mentions et rang de chaque étudiant.</div>
</div>
<div class="step">
  <div class="step-num">3</div>
  <div class="step-text"><strong>📈 Analyse Statistique</strong> — Explorez les graphiques, les stats par matière et la répartition des mentions.</div>
</div>
<div class="step">
  <div class="step-num">4</div>
  <div class="step-text"><strong>🎯 Profil Étudiant</strong> — Sélectionnez un étudiant pour voir son radar de compétences comparé à la classe.</div>
</div>
""", unsafe_allow_html=True)

# ── ÉTAT SESSION ──────────────────────────────────────────────────────────────
st.markdown("---")
if "df_etudiants" in st.session_state and len(st.session_state["df_etudiants"]) > 0:
    df = st.session_state["df_etudiants"]
    matieres = st.session_state.get("matieres", [])
    st.markdown("### 📋 Données actuellement en mémoire")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Étudiants", len(df))
    c2.metric("Matières", len(matieres))
    if "df_calc" in st.session_state:
        dc = st.session_state["df_calc"]
        c3.metric("Moyenne classe", f"{dc['Moyenne'].mean():.2f}/20")
        c4.metric("Taux de réussite", f"{(dc['Moyenne']>=10).sum()/len(dc)*100:.1f}%")
else:
    st.info("💡 Aucune donnée encore saisie. Commencez par **📝 Saisie des Notes** dans le menu à gauche.")

st.markdown("""
<div style="text-align:center;margin-top:3rem;padding-top:1.5rem;
            border-top:1px solid #21262d;color:#484f58;font-size:.78rem">
  GestiNotes · Application TP Statistiques · Licence · Python & Streamlit
</div>
""", unsafe_allow_html=True)
