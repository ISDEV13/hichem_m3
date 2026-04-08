import csv                         
from datetime import date           
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from models_orm import Base, Personne, Pret 

# URL de connexion : SQLite crée le fichier ma_base.db dans le dossier courant
DATABASE_URL = "sqlite:///ma_base.db"
CSV_PATH = "data.csv"


# ── Fonctions de conversion ────────────────────────────────────────────────────
# Le CSV contient tout en texte ; ces fonctions convertissent vers le bon type
# et renvoient None si la valeur est vide ou invalide (évite des erreurs).

def _bool(value: str) -> bool | None:
    # "oui" / "non" dans le CSV → True / False en Python
    if value in ("oui", "true", "1"):
        return True
    if value in ("non", "false", "0"):
        return False
    return None  # valeur absente ou non reconnue


def _float(value: str) -> float | None:
    try:
        return float(value)
    except (ValueError, TypeError):
        return None  # chaîne vide ou non numérique


def _int(value: str) -> int | None:
    try:
        return int(value)
    except (ValueError, TypeError):
        return None


def _date(value: str) -> date | None:
    try:
        # Attend le format ISO 8601 : "YYYY-MM-DD"
        return date.fromisoformat(value)
    except (ValueError, TypeError):
        return None


# ── Chargement des données ─────────────────────────────────────────────────────

def seed(session: Session) -> None:
    """Lit le CSV ligne par ligne et insère les données en base."""

    with open(CSV_PATH, encoding="utf-8") as f:
        # DictReader expose chaque ligne comme un dict {colonne: valeur}
        reader = csv.DictReader(f)

        for row in reader:
            # Création d'un objet Personne avec toutes ses colonnes
            personne = Personne(
                nom=row["nom"],
                prenom=row["prenom"],
                age=_int(row["age"]),
                taille=_float(row["taille"]),
                poids=_float(row["poids"]),
                sexe=row["sexe"].strip() or None,
                sport_licence=_bool(row["sport_licence"]),
                smoker=_bool(row["smoker"]),
                nationalite_francaise=_bool(row["nationalité_francaise"]),
                date_creation_compte=_date(row["date_creation_compte"]),
                region=row["region"].strip() or None,
                niveau_etude=row["niveau_etude"].strip() or None,
                situation_familiale=row["situation_familiale"].strip() or None,
                revenu_estime_mois=_float(row["revenu_estime_mois"]),
                loyer_mensuel=_float(row["loyer_mensuel"]),
                score_credit=_float(row["score_credit"]),
                historique_credits=row["historique_credits"].strip() or None,
            )
            # On ajoute l'objet à la session (pas encore en base)
            session.add(personne)

            # Un prêt n'existe que si le montant est renseigné dans le CSV
            montant = _float(row["montant_pret"])
            if montant is not None:
                # Le lien personne= permet à SQLAlchemy de remplir personne_id
                # automatiquement sans avoir à connaître l'id à l'avance
                session.add(Pret(
                    personne=personne,
                    montant=montant,
                    risque_personnel=_float(row["risque_personnel"]),
                ))

    # commit() envoie toutes les insertions en une seule transaction
    session.commit()
    print("Base de données alimentée avec succès.")


# ── Point d'entrée ─────────────────────────────────────────────────────────────

if __name__ == "__main__":
    # create_engine ouvre la connexion à la base (le fichier .db est créé ici)
    engine = create_engine(DATABASE_URL, echo=False)

    # create_all génère les tables définies dans models.py
    # Si elles existent déjà, elles ne sont pas recréées (IF NOT EXISTS)
    Base.metadata.create_all(engine)
    print("Tables créées.")

    with Session(engine) as session:
        # On vérifie si la table personne est vide avant d'insérer
        # Cela évite de dupliquer les données à chaque relance du script
        if session.query(Personne).first() is None:
            seed(session)
        else:
            print("Base déjà alimentée, seed ignoré.")
