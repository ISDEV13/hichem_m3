# =============================================================================
#  PRÉTRAITEMENT DES DONNÉES  (sklearn)
#  Prépare les features X et la cible y avant l'entraînement du modèle.
#
#  Pipeline numérique  :  imputation (moyenne)  →  normalisation (StandardScaler)
#  Pipeline catégoriel :  imputation (mode)     →  encodage One-Hot
# =============================================================================

import pandas as pd
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline


# ── Nettoyage ─────────────────────────────────────────────────────────────────

def remove_outliers_iqr(df: pd.DataFrame, columns: list) -> pd.DataFrame:
    """Supprime les lignes dont les valeurs sont en dehors de [Q1-1.5*IQR, Q3+1.5*IQR]."""
    for col in columns:
        if col not in df.columns:
            continue
        Q1  = df[col].quantile(0.25)
        Q3  = df[col].quantile(0.75)
        IQR = Q3 - Q1
        df  = df[(df[col] >= Q1 - 1.5 * IQR) & (df[col] <= Q3 + 1.5 * IQR)]
    return df


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Nettoie le DataFrame :
      1. Supprime les doublons
      2. Supprime les colonnes avec plus de 50 % de NaN
      3. Supprime les outliers IQR sur taille et poids
      4. Impute le loyer_mensuel manquant par la médiane
    """
    df = df.drop_duplicates()

    seuil = 0.5
    colonnes_a_supprimer = df.isnull().mean()[lambda x: x > seuil].index
    df = df.drop(columns=colonnes_a_supprimer)

    df = remove_outliers_iqr(df, columns=["taille", "poids"])

    if "loyer_mensuel" in df.columns:
        df["loyer_mensuel"] = df["loyer_mensuel"].fillna(df["loyer_mensuel"].median())

    return df


# ── Colonnes ──────────────────────────────────────────────────────────────────

NUMERICAL_COLS = [
    "age",
    "taille",
    "poids",
    "revenu_estime_mois",
]

CATEGORICAL_COLS = [
    "sexe",
    "sport_licence",
    "niveau_etude",
    "region",
    "smoker",
    "nationalité_francaise",
]

# Colonnes à exclure des features (identifiants, cible et colonnes discriminatoires)
COLS_TO_DROP = ["nom", "prenom", "montant_pret", "orientation_sexuelle"]
TARGET_COL   = "montant_pret"


# ── Prétraitement ─────────────────────────────────────────────────────────────

def preprocessing(df):
    """
    Applique le pipeline de prétraitement sur le DataFrame brut.

    Args:
        df : DataFrame issu de load_from_db()

    Returns:
        X_processed : array numpy prétraité
        y           : Series des montants de prêt (cible)
        preprocessor: ColumnTransformer fitté (pour réutilisation en inférence)
    """
    # Séparation features / cible
    X = df.drop(columns=COLS_TO_DROP)
    y = df[TARGET_COL]

    # Pipeline pour les colonnes numériques
    num_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="mean")),   # remplace les NaN par la moyenne
        ("scaler",  StandardScaler()),                  # centre et réduit
    ])

    # Pipeline pour les colonnes catégorielles
    cat_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),        # remplace les NaN par le mode
        ("encoder", OneHotEncoder(handle_unknown="ignore",           # ignore les catégories inconnues
                                  sparse_output=False)),             # retourne un array dense
    ])

    # Assemblage des deux pipelines
    preprocessor = ColumnTransformer([
        ("num", num_pipeline, NUMERICAL_COLS),
        ("cat", cat_pipeline, CATEGORICAL_COLS),
    ])

    X_processed = preprocessor.fit_transform(X)
    return X_processed, y, preprocessor


# ── Split train / test ────────────────────────────────────────────────────────

def split(X, y, test_size: float = 0.2, random_state: int = 42):
    """
    Divise les données en ensembles d'entraînement et de test.

    Args:
        test_size    : proportion du jeu de test (défaut 20 %)
        random_state : graine pour la reproductibilité

    Returns:
        X_train, X_test, y_train, y_test
    """
    return train_test_split(X, y, test_size=test_size, random_state=random_state)
