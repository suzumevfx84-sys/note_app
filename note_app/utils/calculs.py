"""
utils/calculs.py
Toutes les fonctions de calcul pour la gestion des notes
"""

import pandas as pd
import numpy as np
from scipy import stats


def get_mention(moyenne: float) -> str:
    """Retourne la mention selon la moyenne."""
    if moyenne >= 16:
        return "Très Bien"
    elif moyenne >= 14:
        return "Bien"
    elif moyenne >= 12:
        return "Assez Bien"
    elif moyenne >= 10:
        return "Passable"
    else:
        return "Ajourné"


def get_mention_emoji(mention: str) -> str:
    emojis = {
        "Très Bien":   "🏆",
        "Bien":        "⭐",
        "Assez Bien":  "✅",
        "Passable":    "📋",
        "Ajourné":     "❌",
    }
    return emojis.get(mention, "")


def calculer_moyennes_etudiants(df: pd.DataFrame, matieres: list, coefficients: dict) -> pd.DataFrame:
    """
    Calcule la moyenne pondérée de chaque étudiant.
    df        : DataFrame avec les colonnes matières
    matieres  : liste des noms de matières
    coefficients : dict {matiere: coeff}
    """
    result = df.copy()

    total_coeffs = sum(coefficients[m] for m in matieres)

    result["Moyenne"] = result[matieres].apply(
        lambda row: sum(row[m] * coefficients[m] for m in matieres) / total_coeffs,
        axis=1
    ).round(2)

    result["Mention"] = result["Moyenne"].apply(get_mention)
    result["Emoji"]   = result["Mention"].apply(get_mention_emoji)
    result["Admis"]   = result["Moyenne"].apply(lambda x: "✅ Oui" if x >= 10 else "❌ Non")

    # Rang (1 = meilleur)
    result["Rang"] = result["Moyenne"].rank(ascending=False, method="min").astype(int)
    result = result.sort_values("Rang")

    return result


def stats_classe(df_calc: pd.DataFrame, matieres: list) -> dict:
    """Statistiques descriptives globales de la classe."""
    moyennes = df_calc["Moyenne"].dropna()
    n = len(moyennes)

    return {
        "n":           n,
        "moyenne":     round(float(moyennes.mean()), 2),
        "mediane":     round(float(moyennes.median()), 2),
        "ecart_type":  round(float(moyennes.std(ddof=1)), 2) if n > 1 else 0.0,
        "min":         round(float(moyennes.min()), 2),
        "max":         round(float(moyennes.max()), 2),
        "q1":          round(float(np.percentile(moyennes, 25)), 2),
        "q3":          round(float(np.percentile(moyennes, 75)), 2),
        "admis":       int((df_calc["Moyenne"] >= 10).sum()),
        "ajournes":    int((df_calc["Moyenne"] < 10).sum()),
        "taux_reussite": round((df_calc["Moyenne"] >= 10).sum() / n * 100, 1) if n > 0 else 0,
    }


def stats_par_matiere(df_calc: pd.DataFrame, matieres: list) -> pd.DataFrame:
    """Statistiques descriptives par matière."""
    rows = []
    for m in matieres:
        col = df_calc[m].dropna()
        rows.append({
            "Matière":     m,
            "Moyenne":     round(col.mean(), 2),
            "Médiane":     round(col.median(), 2),
            "Écart-type":  round(col.std(ddof=1), 2) if len(col) > 1 else 0.0,
            "Min":         round(col.min(), 2),
            "Max":         round(col.max(), 2),
            "< 10 (échec)": int((col < 10).sum()),
            "≥ 10 (succès)": int((col >= 10).sum()),
        })
    return pd.DataFrame(rows)


def repartition_mentions(df_calc: pd.DataFrame) -> pd.DataFrame:
    """Compte le nombre d'étudiants par mention."""
    ordre = ["Très Bien", "Bien", "Assez Bien", "Passable", "Ajourné"]
    counts = df_calc["Mention"].value_counts()
    rows = []
    for mention in ordre:
        n = int(counts.get(mention, 0))
        total = len(df_calc)
        rows.append({
            "Mention": mention,
            "Effectif": n,
            "Pourcentage (%)": round(n / total * 100, 1) if total > 0 else 0,
        })
    return pd.DataFrame(rows)
