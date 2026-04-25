# 🎓 GestiNotes — Application de Gestion des Notes Étudiants

> Application web Python développée avec Streamlit pour la collecte, la gestion et l'analyse statistique des notes d'étudiants en Licence.

---

## 📸 Aperçu

| Page | Description |
|------|-------------|
| 🏠 Accueil | Tableau de bord général |
| 📝 Saisie des Notes | Ajout des étudiants et leurs notes |
| 🏆 Résultats & Classement | Tableau complet avec rang et mentions |
| 📈 Analyse Statistique | Graphiques et statistiques descriptives |
| 🎯 Profil Étudiant | Fiche individuelle et radar de compétences |

---

## 🗂️ Structure du Projet

```
notes_app/
├── app.py                               ← Point d'entrée (page d'accueil)
├── requirements.txt                     ← Dépendances Python
├── README.md                            ← Ce fichier
│
├── pages/
│   ├── 1_📝_Saisie_des_Notes.py        ← Configuration matières + saisie étudiants
│   ├── 2_🏆_Résultats_&_Classement.py  ← Tableau de classement + podium
│   ├── 3_📈_Analyse_Statistique.py     ← Graphiques + stats descriptives
│   └── 4_🎯_Profil_Étudiant.py         ← Radar individuel + fiche étudiant
│
└── utils/
    ├── __init__.py                      ← Fichier requis (peut rester vide)
    ├── calculs.py                       ← Moyennes pondérées, mentions, rang
    └── charts.py                        ← Graphiques Plotly interactifs
```

---

## ⚡ Installation & Lancement

### Prérequis
- **Python 3.9 ou plus** → [Télécharger Python](https://www.python.org/downloads/)
- ⚠️ Lors de l'installation Python, cocher **"Add Python to PATH"**

### Étape 1 — Télécharger le projet
Téléchargez tous les fichiers et placez-les dans un dossier `notes_app` en respectant la structure ci-dessus.

### Étape 2 — Ouvrir le terminal dans le dossier
Sur Windows :
1. Ouvrez le dossier `notes_app` dans l'explorateur de fichiers
2. Cliquez dans la barre d'adresse en haut
3. Tapez `cmd` puis appuyez sur **Entrée**

### Étape 3 — Installer les dépendances
```bash
pip install -r requirements.txt
```

### Étape 4 — Lancer l'application
```bash
python -m streamlit run app.py
```

L'application s'ouvre automatiquement sur **http://localhost:8501** 🚀

---

## 📖 Guide d'utilisation

### 1️⃣ Configurer les matières
- Rendez-vous sur **📝 Saisie des Notes**
- Choisissez le nombre de matières (max 10)
- Entrez le nom et le coefficient de chaque matière
- Cliquez sur **"Valider la configuration"**

### 2️⃣ Ajouter les étudiants
Deux méthodes disponibles :

**Saisie manuelle** — Remplissez pour chaque étudiant :
- Numéro étudiant (ex: `L1-2024-001`)
- Nom et Prénom
- Note sur 20 pour chaque matière

**Import CSV** — Téléchargez le fichier exemple, remplissez-le et importez-le.
Format attendu :
```
Numéro,Nom,Prénom,Mathématiques,Statistiques,...
L1-001,DUPONT,Jean,14.5,12.0,...
```

### 3️⃣ Consulter les résultats
- **🏆 Résultats & Classement** → tableau complet avec filtres, podium Top 3, export CSV
- **📈 Analyse Statistique** → graphiques interactifs, stats descriptives complètes
- **🎯 Profil Étudiant** → sélectionnez un étudiant pour voir sa fiche et son radar

---

## 📊 Fonctionnalités détaillées

### Calculs automatiques
| Calcul | Détail |
|--------|--------|
| Moyenne pondérée | Calculée avec les coefficients définis |
| Mention | Attribuée automatiquement selon le barème |
| Rang | Classement du meilleur au moins bon |
| Statut | Admis (≥ 10) ou Ajourné (< 10) |

### Barème des mentions
| Mention | Moyenne |
|---------|---------|
| 🏆 Très Bien | ≥ 16/20 |
| ⭐ Bien | ≥ 14/20 |
| ✅ Assez Bien | ≥ 12/20 |
| 📋 Passable | ≥ 10/20 |
| ❌ Ajourné | < 10/20 |

### Statistiques calculées
- Moyenne, médiane, mode
- Écart-type, variance, étendue
- Quartiles Q1, Q3, IQR
- Asymétrie (Skewness), Aplatissement (Kurtosis)
- Test de normalité Shapiro-Wilk
- Taux de réussite, nombre d'admis/ajournés
- Statistiques par matière (min, max, moyenne, écart-type)

### Visualisations
- 📊 Histogramme de distribution des moyennes
- 🥧 Camembert de répartition des mentions
- 📦 Boîtes à moustaches par matière
- 📊 Barres comparatives par matière
- 🕸️ Radar de compétences individuel vs classe

---

## 📦 Dépendances

| Package | Version | Rôle |
|---------|---------|------|
| `streamlit` | latest | Interface web |
| `pandas` | latest | Manipulation des données |
| `numpy` | latest | Calculs numériques |
| `scipy` | latest | Tests statistiques |
| `plotly` | latest | Graphiques interactifs |
| `openpyxl` | latest | Lecture/écriture Excel |

---

## 🌐 Déploiement en ligne (Streamlit Cloud)

Pour partager l'application via un lien public :

1. Créez un compte sur [GitHub](https://github.com) et [Streamlit Cloud](https://streamlit.io/cloud)
2. Uploadez le projet sur un repository GitHub
3. Sur Streamlit Cloud → **New app** → choisissez votre repo → **Main file : `app.py`**
4. Cliquez **Deploy** → vous obtenez un lien public du type :
```
https://votre-nom-notes-app.streamlit.app
```

---

## 🆘 Problèmes fréquents

| Erreur | Solution |
|--------|----------|
| `pip` non reconnu | Réinstaller Python en cochant "Add to PATH" |
| `streamlit` non reconnu | Utiliser `python -m streamlit run app.py` |
| `ModuleNotFoundError` | Relancer `pip install -r requirements.txt` |
| Fichier CSV non importé | Vérifier que les colonnes correspondent exactement |
| `requirements.txt` introuvable | S'assurer d'être dans le bon dossier avec `cd` |

---

## 👨‍💻 Développé avec

- **Python 3.x**
- **Streamlit** — Framework web
- **Plotly** — Graphiques interactifs
- **Pandas / NumPy / SciPy** — Analyse de données

---

*Projet réalisé dans le cadre d'un Travail Pratique (TP) de Statistiques — Niveau Licence*
