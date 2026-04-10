# =============================================================================
#  CRÉATION ET INITIALISATION DE LA BASE DE DONNÉES
#  Lancement :  python create_database.py
#
#  Ce script :
#    1. Crée les tables SQLite (si elles n'existent pas encore)
#    2. Lit le fichier data.csv et insère les données (seed)
#       → Si la base est déjà remplie, le seed est ignoré.
# =============================================================================

import csv
from datetime import date
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from orm_models import Base, Personne, Pret

DATABASE_URL = "sqlite:///ma_base.db"
CSV_PATH     = "data_new.csv"


# ── Convertisseurs CSV → Python ────────────────────────────────────────────────
# Le CSV ne contient que du texte ; ces helpers convertissent chaque valeur
# vers le bon type Python, et renvoient None si la valeur est absente/invalide.

def _bool(value: str) -> bool | None:
    """Convertit "oui"/"non"/"true"/"false"/"1"/"0" en booléen."""
    if value in ("oui", "true", "1"):
        return True
    if value in ("non", "false", "0"):
        return False
    return None


def _float(value: str) -> float | None:
    """Convertit une chaîne en float, renvoie None si invalide."""
    try:
        return float(value)
    except (ValueError, TypeError):
        return None


def _int(value: str) -> int | None:
    """Convertit une chaîne en entier, renvoie None si invalide."""
    try:
        return int(value)
    except (ValueError, TypeError):
        return None


def _date(value: str) -> date | None:
    """Convertit une chaîne ISO 8601 (YYYY-MM-DD) en date, None si invalide."""
    try:
        return date.fromisoformat(value)
    except (ValueError, TypeError):
        return None


# ── Seed : insertion des données CSV ──────────────────────────────────────────

def seed(session: Session) -> None:
    """Lit data.csv ligne par ligne et insère chaque personne et son prêt."""

    with open(CSV_PATH, encoding="utf-8") as f:
        reader = csv.DictReader(f)   # chaque ligne devient un dict {col: val}

        for row in reader:
            # Création de l'objet Personne
            personne = Personne(
                nom                   = row["nom"],
                prenom                = row["prenom"],
                age                   = _int(row["age"]),
                taille                = _float(row["taille"]),
                poids                 = _float(row["poids"]),
                sexe                  = row["sexe"].strip() or None,
                sport_licence         = _bool(row["sport_licence"]),
                smoker                = _bool(row["smoker"]),
                nationalite_francaise = _bool(row["nationalité_francaise"]),
                date_creation_compte  = _date(row["date_creation_compte"]),
                region                = row["region"].strip() or None,
                niveau_etude          = row["niveau_etude"].strip() or None,
                situation_familiale   = row["situation_familiale"].strip() or None,
                revenu_estime_mois    = _float(row["revenu_estime_mois"]),
                loyer_mensuel         = _float(row["loyer_mensuel"]),
                score_credit          = _float(row["score_credit"]),
                historique_credits    = _float(row["historique_credits"]),
                orientation_sexuelle  = row["orientation_sexuelle"].strip() or None,
                nb_enfant             = _int(row["nb_enfants"]),
                quotien_caf           = row["quotient_caf"].strip() or None,
            )
            session.add(personne)

            # Création du Prêt associé (seulement si un montant existe)
            montant = _float(row["montant_pret"])
            if montant is not None:
                # SQLAlchemy déduit personne_id automatiquement via la relation
                session.add(Pret(
                    personne         = personne,
                    montant          = montant,
                    risque_personnel = _float(row["risque_personnel"]),
                ))

    session.commit()
    print("Base de données alimentée avec succès.")


# ── Point d'entrée ────────────────────────────────────────────────────────────

if __name__ == "__main__":
    engine = create_engine(DATABASE_URL, echo=False)

    # Drop toutes les tables puis les recrée from scratch
    Base.metadata.drop_all(engine)
    Base.metadata.create_all(engine)
    print("Tables recréées.")

    with Session(engine) as session:
        seed(session)
