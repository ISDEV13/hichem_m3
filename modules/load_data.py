# =============================================================================
#  CHARGEMENT DES DONNÉES  (base SQLite → DataFrame)
#  Effectue une jointure Personne ⋈ Pret et retourne un DataFrame pandas
#  prêt à être passé au pipeline de prétraitement.
# =============================================================================

import os
import sys
import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

# Ajoute la racine du projet au chemin Python pour trouver orm_models
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from orm_models import Personne, Pret

DATABASE_URL = "sqlite:///ma_base.db"


# ── Chargement ────────────────────────────────────────────────────────────────

def load_from_db() -> pd.DataFrame:
    """
    Charge les données depuis la base SQLite via une jointure Personne ⋈ Pret.

    Returns:
        DataFrame avec une ligne par (personne, prêt), incluant la colonne
        cible `montant_pret`.
    """
    engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

    with Session(engine) as session:
        rows = (
            session.query(Personne, Pret)
            .join(Pret, Pret.personne_id == Personne.id)
            .all()
        )

        data = [
            {
                # Identité
                "nom":    p.nom,
                "prenom": p.prenom,
                "age":    p.age,
                "taille": p.taille,
                "poids":  p.poids,
                "sexe":   p.sexe,

                # Mode de vie
                "sport_licence":         p.sport_licence,
                "smoker":                p.smoker,
                "nationalite_francaise": p.nationalite_francaise,
                "date_creation_compte":  p.date_creation_compte,

                # Contexte socio-géographique
                "region":              p.region,
                "niveau_etude":        p.niveau_etude,
                "situation_familiale": p.situation_familiale,

                # Profil financier
                "revenu_estime_mois": p.revenu_estime_mois,
                "loyer_mensuel":      p.loyer_mensuel,
                "score_credit":       p.score_credit,
                "historique_credits": p.historique_credits,

                # Informations complémentaires
                "orientation_sexuelle": p.orientation_sexuelle,
                "nb_enfant":            p.nb_enfant,
                "quotien_caf":          p.quotien_caf,

                # Prêt
                "montant_pret":    pret.montant,
                "risque_personnel": pret.risque_personnel,
            }
            for p, pret in rows
        ]

    df = pd.DataFrame(data)
    print(f"{len(df)} lignes chargées depuis la base.")
    return df
