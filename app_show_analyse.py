# =============================================================================
#  ANALYSE EXPLORATOIRE COMPLÈTE
# =============================================================================

import pandas as pd
from modules.load_data    import load_from_db
from modules.preprocess   import clean_data
from modules.visualisation import (
    analyse_missing_values,
    analyse_distributions,
    analyse_correlations,
    analyse_boxplots,
)

# ── 1. CHARGEMENT ─────────────────────────────────────────────────────────────

df = load_from_db()
df = pd.read_csv("data_new.csv")
print(df.shape)
print(df.dtypes)
print(df.describe())

# ── 2. VALEURS MANQUANTES ─────────────────────────────────────────────────────

analyse_missing_values(df)

# ── 3. DISTRIBUTIONS ──────────────────────────────────────────────────────────

analyse_distributions(df)

# ── 4. OUTLIERS ───────────────────────────────────────────────────────────────

analyse_boxplots(df)

# ── 5. NETTOYAGE ──────────────────────────────────────────────────────────────

# df_clean = clean_data(df)
# print(f"\nAprès nettoyage : {df_clean.shape[0]} lignes  ({df.shape[0] - df_clean.shape[0]} supprimées)")

# ── 6. CORRÉLATIONS (sur données nettoyées) ───────────────────────────────────

analyse_correlations(df)
