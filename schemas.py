# =============================================================================
#  SCHÉMAS PYDANTIC  (validation des données de l'API)
#  Chaque ressource a deux schémas :
#    - *Create  →  données attendues en entrée (POST)
#    - *Read    →  données renvoyées en sortie (GET)
# =============================================================================

from datetime import date
from pydantic import BaseModel


# ── Prêt ──────────────────────────────────────────────────────────────────────

class PretCreate(BaseModel):
    """Corps de la requête pour créer un prêt."""
    personne_id:      int
    montant:          float
    risque_personnel: float | None = None


class PretRead(BaseModel):
    """Représentation d'un prêt retournée par l'API."""
    id:               int
    personne_id:      int
    montant:          float | None
    risque_personnel: float | None

    model_config = {"from_attributes": True}


# ── Personne ──────────────────────────────────────────────────────────────────

class PersonneCreate(BaseModel):
    """Corps de la requête pour créer une personne."""
    nom:    str
    prenom: str

    # Données physiques
    age:    int   | None = None
    taille: float | None = None   # en centimètres
    poids:  float | None = None   # en kilogrammes
    sexe:   str   | None = None   # "H" ou "F"

    # Mode de vie
    sport_licence:         bool | None = None
    smoker:                bool | None = None
    nationalite_francaise: bool | None = None
    date_creation_compte:  date | None = None

    # Contexte socio-géographique
    region:              str | None = None
    niveau_etude:        str | None = None
    situation_familiale: str | None = None

    # Profil financier
    revenu_estime_mois: float | None = None
    loyer_mensuel:      float | None = None
    score_credit:       float | None = None
    historique_credits: float | None = None   # score de 0 à 5

    # Informations complémentaires
    orientation_sexuelle: str | None = None
    nb_enfant:            int | None = None
    quotien_caf:          str | None = None


class PersonneRead(BaseModel):
    """Représentation d'une personne retournée par l'API (avec ses prêts)."""
    id:     int
    nom:    str
    prenom: str

    age:    int   | None
    taille: float | None
    poids:  float | None
    sexe:   str   | None

    sport_licence:         bool | None
    smoker:                bool | None
    nationalite_francaise: bool | None
    date_creation_compte:  date | None

    region:              str | None
    niveau_etude:        str | None
    situation_familiale: str | None

    revenu_estime_mois: float | None
    loyer_mensuel:      float | None
    score_credit:       float | None
    historique_credits: float | None

    orientation_sexuelle: str | None
    nb_enfant:            int | None
    quotien_caf:          str | None

    # Liste des prêts associés (peut être vide)
    prets: list[PretRead] = []

    model_config = {"from_attributes": True}
