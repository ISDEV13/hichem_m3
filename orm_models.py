# =============================================================================
#  MODÈLES ORM  (SQLAlchemy)
#  Définit les tables de la base de données SQLite.
#
#  Tables :
#    - Personne  →  informations personnelles et financières du demandeur
#    - Pret      →  montant et risque d'un prêt lié à une Personne
# =============================================================================

from datetime import date
from sqlalchemy import Column, Integer, String, Float, Boolean, Date, ForeignKey
from sqlalchemy.orm import DeclarativeBase, relationship


class Base(DeclarativeBase):
    pass


# ── Table : personne ──────────────────────────────────────────────────────────

class Personne(Base):
    __tablename__ = "personne"

    id = Column(Integer, primary_key=True, autoincrement=True)

    # Identité
    nom    = Column(String(100), nullable=False)
    prenom = Column(String(100), nullable=False)
    age    = Column(Integer)
    taille = Column(Float)          # en centimètres
    poids  = Column(Float)          # en kilogrammes
    sexe   = Column(String(1))      # "H" ou "F"

    # Mode de vie
    sport_licence         = Column(Boolean)
    smoker                = Column(Boolean)
    nationalite_francaise = Column(Boolean)
    date_creation_compte  = Column(Date, default=date.today)

    # Contexte socio-géographique
    region              = Column(String(100))
    niveau_etude        = Column(String(50))
    situation_familiale = Column(String(50))

    # Profil financier
    revenu_estime_mois = Column(Float)
    loyer_mensuel      = Column(Float)
    score_credit       = Column(Float)
    historique_credits = Column(Float)   # score de 0 à 5
    
    orientation_sexuelle = Column(String(100), nullable=True)
    nb_enfant = Column(Integer, nullable=True)
    quotien_caf = Column(String(100), nullable=True)
    

    # Relation one-to-many : une Personne peut avoir plusieurs Prêts
    prets = relationship("Pret", back_populates="personne")


# ── Table : pret ──────────────────────────────────────────────────────────────

class Pret(Base):
    __tablename__ = "pret"

    id               = Column(Integer, primary_key=True, autoincrement=True)
    personne_id      = Column(Integer, ForeignKey("personne.id"), nullable=False)
    montant          = Column(Float)
    risque_personnel = Column(Float)    # score entre 0 et 1

    # Relation inverse : chaque Prêt appartient à une Personne
    personne = relationship("Personne", back_populates="prets")
