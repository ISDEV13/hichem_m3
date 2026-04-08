from datetime import date
from sqlalchemy import Column, Integer, String, Float, Boolean, Date, ForeignKey
from sqlalchemy.orm import DeclarativeBase, relationship


class Base(DeclarativeBase):
    pass


class Personne(Base):
    __tablename__ = "personne"

    id = Column(Integer, primary_key=True, autoincrement=True)

    # Identité
    nom = Column(String(100), nullable=False)
    prenom = Column(String(100), nullable=False)
    age = Column(Integer)
    taille = Column(Float)                  
    poids = Column(Float)                   
    sexe = Column(String(1))                
    sport_licence = Column(Boolean)
    smoker = Column(Boolean)
    nationalite_francaise = Column(Boolean)
    date_creation_compte = Column(Date, default=date.today)

    # Contexte personnel
    region = Column(String(100))
    niveau_etude = Column(String(50))       
    situation_familiale = Column(String(50))

    # Profil financier
    revenu_estime_mois = Column(Float)
    loyer_mensuel = Column(Float)
    score_credit = Column(Float)
    historique_credits = Column(Float)  # score entre 0 et 5, nullable

    prets = relationship("Pret", back_populates="personne")


class Pret(Base):
    __tablename__ = "pret"

    id = Column(Integer, primary_key=True, autoincrement=True)
    personne_id = Column(Integer, ForeignKey("personne.id"), nullable=False)

    montant = Column(Float)
    risque_personnel = Column(Float)        # score entre 0 et 1

    personne = relationship("Personne", back_populates="prets")
