"""
pages/1_📝_Saisie_des_Notes.py
Page de configuration des matières et saisie des notes étudiants
"""

import streamlit as st
import pandas as pd
import numpy as np
import sys, os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from utils.calculs import calculer_moyennes_etudiants

st.set_page_config(page_title="Saisie des Notes", page_icon="📝", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600&family=Syne:wght@700;800&display=swap');
html, body, [class*="css"] { font-family: 'JetBrains Mono', monospace; background:#0d1117; color:#e6edf3; }
.block-container { padding-top: 2rem; }
.stButton > button {
    background: linear-gradient(135deg,#1f6feb,#388bfd);
    color:white; border:none; border-radius:8px;
    font-family:'JetBrains Mono',monospace; font-weight:600;
    padding:.5rem 1.2rem; transition:transform .15s;
}
.stButton > button:hover { transform:translateY(-2px); }
.card {
    background:#161b22; border:1px solid #30363d;
    border-radius:12px; padding:1.4rem; margin-bottom:1rem;
}
.section-title {
    font-family:'Syne',sans-serif; font-weight:800; font-size:1.3rem;
    color:#58a6ff; margin:1.5rem 0 .8rem;
    border-bottom:1px solid #21262d; padding-bottom:.4rem;
}
.success { background:rgba(63,185,80,.1); border:1px solid #3fb950;
           border-radius:8px; padding:.8rem 1rem; color:#3fb950; font-weight:600; }
.warn    { background:rgba(247,129,102,.1); border:1px solid #f78166;
           border-radius:8px; padding:.8rem 1rem; color:#f78166; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<h1 style="font-family:'Syne',sans-serif;font-weight:800;font-size:2.2rem;
           background:linear-gradient(90deg,#58a6ff,#3fb950);
           -webkit-background-clip:text;-webkit-text-fill-color:transparent;margin:0 0 .3rem">
  📝 Saisie des Notes
</h1>
<p style="color:#8b949e;font-size:.9rem;margin-bottom:1.5rem">
  Configurez vos matières puis saisissez les notes des étudiants
</p>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# ÉTAPE 1 — Configuration des matières
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-title">① Configuration des Matières & Coefficients</div>', unsafe_allow_html=True)

st.markdown('<div class="card">', unsafe_allow_html=True)

n_matieres = st.number_input("Nombre de matières", min_value=1, max_value=10, value=4, step=1)

cols_mat = st.columns(min(n_matieres, 4))
matieres_input = []
coeffs_input   = []

noms_defaut   = ["Mathématiques", "Statistiques", "Informatique", "Anglais",
                 "Économie", "Droit", "Physique", "Chimie", "Français", "SVT"]
coeffs_defaut = [3, 2, 2, 1, 2, 1, 2, 2, 1, 1]

for i in range(n_matieres):
    with cols_mat[i % 4]:
        nom = st.text_input(f"Matière {i+1}", value=noms_defaut[i] if i < len(noms_defaut) else f"Matière {i+1}", key=f"mat_{i}")
        coeff = st.number_input(f"Coefficient", min_value=1, max_value=10,
                                value=coeffs_defaut[i] if i < len(coeffs_defaut) else 1,
                                key=f"coeff_{i}")
        matieres_input.append(nom)
        coeffs_input.append(coeff)

if st.button("✅ Valider la configuration des matières", type="primary"):
    st.session_state["matieres"]      = matieres_input
    st.session_state["coefficients"]  = dict(zip(matieres_input, coeffs_input))
    st.session_state["df_etudiants"]  = pd.DataFrame(columns=["Numéro", "Nom", "Prénom"] + matieres_input)
    st.session_state["df_calc"]       = None
    st.markdown(f'<div class="success">✅ {n_matieres} matière(s) configurée(s) ! Total coefficients : {sum(coeffs_input)}</div>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# ÉTAPE 2 — Saisie des étudiants
# ══════════════════════════════════════════════════════════════════════════════
if "matieres" not in st.session_state:
    st.info("⬆️ Commencez par valider la configuration des matières ci-dessus.")
    st.stop()

matieres     = st.session_state["matieres"]
coefficients = st.session_state["coefficients"]

tab1, tab2 = st.tabs(["✏️ Saisie manuelle", "📁 Import CSV"])

# ── TAB 1 : Saisie manuelle ───────────────────────────────────────────────────
with tab1:
    st.markdown('<div class="section-title">② Ajouter un Étudiant</div>', unsafe_allow_html=True)
    st.markdown('<div class="card">', unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    with c1:
        num_etu = st.text_input("Numéro étudiant", placeholder="Ex: L1-2024-001")
    with c2:
        nom_etu = st.text_input("Nom", placeholder="Ex: DUPONT")
    with c3:
        prenom_etu = st.text_input("Prénom", placeholder="Ex: Jean")

    st.markdown("**Notes par matière** (sur 20)")
    note_cols = st.columns(min(len(matieres), 4))
    notes_input = []
    for i, mat in enumerate(matieres):
        with note_cols[i % 4]:
            note = st.number_input(
                f"{mat} (coeff {coefficients[mat]})",
                min_value=0.0, max_value=20.0, value=10.0,
                step=0.25, key=f"note_{mat}"
            )
            notes_input.append(note)

    if st.button("➕ Ajouter cet étudiant", type="primary"):
        if not num_etu.strip():
            st.error("Le numéro étudiant est obligatoire.")
        elif not nom_etu.strip():
            st.error("Le nom est obligatoire.")
        elif not prenom_etu.strip():
            st.error("Le prénom est obligatoire.")
        else:
            # Vérifier doublon numéro
            df_exist = st.session_state.get("df_etudiants", pd.DataFrame())
            if not df_exist.empty and num_etu in df_exist["Numéro"].values:
                st.error(f"Un étudiant avec le numéro {num_etu} existe déjà.")
            else:
                new_row = {"Numéro": num_etu, "Nom": nom_etu.upper(),
                           "Prénom": prenom_etu.capitalize()}
                for mat, note in zip(matieres, notes_input):
                    new_row[mat] = note

                new_df = pd.DataFrame([new_row])
                if df_exist.empty:
                    st.session_state["df_etudiants"] = new_df
                else:
                    st.session_state["df_etudiants"] = pd.concat(
                        [df_exist, new_df], ignore_index=True
                    )

                # Recalcul
                st.session_state["df_calc"] = calculer_moyennes_etudiants(
                    st.session_state["df_etudiants"], matieres, coefficients
                )
                st.success(f"✅ {prenom_etu.capitalize()} {nom_etu.upper()} ajouté(e) avec succès !")
                st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)

# ── TAB 2 : Import CSV ────────────────────────────────────────────────────────
with tab2:
    st.markdown('<div class="section-title">② Import depuis un fichier CSV</div>', unsafe_allow_html=True)
    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.markdown(f"""
    Le fichier CSV doit avoir ces colonnes **dans cet ordre** :
    `Numéro`, `Nom`, `Prénom`, `{', '.join(matieres)}`
    """)

    # Générer exemple téléchargeable
    exemple = pd.DataFrame({
        "Numéro":  ["L1-001", "L1-002", "L1-003"],
        "Nom":     ["DUPONT", "MARTIN", "BERNARD"],
        "Prénom":  ["Jean", "Marie", "Paul"],
        **{m: [round(np.random.uniform(8, 18), 2) for _ in range(3)] for m in matieres}
    })
    st.download_button(
        "⬇️ Télécharger un fichier CSV exemple",
        exemple.to_csv(index=False).encode("utf-8"),
        file_name="exemple_notes.csv", mime="text/csv"
    )

    uploaded = st.file_uploader("Importer votre fichier CSV", type=["csv"])
    if uploaded:
        try:
            df_import = pd.read_csv(uploaded)
            required = ["Numéro", "Nom", "Prénom"] + matieres
            missing = [c for c in required if c not in df_import.columns]
            if missing:
                st.error(f"Colonnes manquantes : {missing}")
            else:
                df_import["Nom"]    = df_import["Nom"].str.upper()
                df_import["Prénom"] = df_import["Prénom"].str.capitalize()
                df_import["Numéro"] = df_import["Numéro"].astype(str)
                for m in matieres:
                    df_import[m] = pd.to_numeric(df_import[m], errors="coerce").clip(0, 20)

                st.session_state["df_etudiants"] = df_import[required].copy()
                st.session_state["df_calc"] = calculer_moyennes_etudiants(
                    st.session_state["df_etudiants"], matieres, coefficients
                )
                st.success(f"✅ {len(df_import)} étudiant(s) importé(s) !")
                st.dataframe(df_import.head(), use_container_width=True)
        except Exception as e:
            st.error(f"Erreur : {e}")

    st.markdown('</div>', unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# TABLEAU ACTUEL
# ══════════════════════════════════════════════════════════════════════════════
df_etu = st.session_state.get("df_etudiants", pd.DataFrame())

if not df_etu.empty:
    st.markdown('<div class="section-title">③ Liste des Étudiants Saisis</div>', unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    c1.metric("Total étudiants", len(df_etu))
    c2.metric("Matières", len(matieres))
    c3.metric("Total coefficients", sum(coefficients.values()))

    st.dataframe(df_etu, use_container_width=True, hide_index=True)

    # Supprimer un étudiant
    with st.expander("🗑️ Supprimer un étudiant"):
        num_to_del = st.selectbox("Choisir l'étudiant à supprimer",
                                  df_etu["Numéro"].tolist())
        if st.button("🗑️ Supprimer", type="secondary"):
            st.session_state["df_etudiants"] = df_etu[df_etu["Numéro"] != num_to_del].reset_index(drop=True)
            if not st.session_state["df_etudiants"].empty:
                st.session_state["df_calc"] = calculer_moyennes_etudiants(
                    st.session_state["df_etudiants"], matieres, coefficients
                )
            else:
                st.session_state["df_calc"] = None
            st.success("Étudiant supprimé.")
            st.rerun()

    # Réinitialiser tout
    if st.button("🔄 Réinitialiser toutes les données"):
        for key in ["df_etudiants", "df_calc", "matieres", "coefficients"]:
            if key in st.session_state:
                del st.session_state[key]
        st.rerun()
