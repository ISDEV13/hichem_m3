import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from models_orm import Personne, Pret

DATABASE_URL = "sqlite:///ma_base.db"


def load_from_db():
    """Charge les données depuis la base SQLite (jointure personne + pret)."""
    engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

    with Session(engine) as session:
        rows = (
            session.query(Personne, Pret)
            .join(Pret, Pret.personne_id == Personne.id)
            .all()
        )

        data = [
            {
                "nom": p.nom,
                "prenom": p.prenom,
                "age": p.age,
                "taille": p.taille,
                "poids": p.poids,
                "sexe": p.sexe,
                "sport_licence": p.sport_licence,
                "niveau_etude": p.niveau_etude,
                "region": p.region,
                "smoker": p.smoker,
                "nationalité_francaise": p.nationalite_francaise,
                "revenu_estime_mois": p.revenu_estime_mois,
                "montant_pret": pret.montant,
            }
            for p, pret in rows
        ]

    df = pd.DataFrame(data)
    print(f"{len(df)} lignes chargées depuis la base.")
    return df
