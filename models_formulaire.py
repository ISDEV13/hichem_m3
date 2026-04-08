from datetime import date
from pydantic import BaseModel


# ── Prêt ──────────────────────────────────────────────────────────────────────

class PretCreate(BaseModel):
    """Données attendues pour créer un prêt."""
    personne_id: int
    montant: float
    risque_personnel: float | None = None


class PretRead(BaseModel):
    """Données renvoyées lors d'une lecture."""
    id: int
    personne_id: int
    montant: float | None
    risque_personnel: float | None

    model_config = {"from_attributes": True}


# ── Personne ───────────────────────────────────────────────────────────────────

class PersonneCreate(BaseModel):
    """Données attendues pour créer une personne."""
    nom: str
    prenom: str
    age: int | None = None
    taille: float | None = None
    poids: float | None = None
    sexe: str | None = None
    sport_licence: bool | None = None
    smoker: bool | None = None
    nationalite_francaise: bool | None = None
    region: str | None = None
    niveau_etude: str | None = None
    situation_familiale: str | None = None
    revenu_estime_mois: float | None = None
    loyer_mensuel: float | None = None
    score_credit: float | None = None
    historique_credits: float | None = None  # score entre 0 et 5


class PersonneRead(BaseModel):
    """Données renvoyées lors d'une lecture (inclut les prêts liés)."""
    id: int
    nom: str
    prenom: str
    age: int | None
    taille: float | None
    poids: float | None
    sexe: str | None
    sport_licence: bool | None
    smoker: bool | None
    nationalite_francaise: bool | None
    date_creation_compte: date | None
    region: str | None
    niveau_etude: str | None
    situation_familiale: str | None
    revenu_estime_mois: float | None
    loyer_mensuel: float | None
    score_credit: float | None
    historique_credits: float | None
    prets: list[PretRead] = []

    model_config = {"from_attributes": True}
