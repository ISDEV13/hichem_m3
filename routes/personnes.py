from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models_orm import Personne
from models_formulaire import PersonneCreate, PersonneRead

router = APIRouter(prefix="/personnes", tags=["Personnes"])


@router.get("/", response_model=list[PersonneRead])
def lister_personnes(skip: int = 0, limit: int = 20, db: Session = Depends(get_db)):
    """Retourne une liste paginée de personnes (skip / limit)."""
    return db.query(Personne).offset(skip).limit(limit).all()


@router.get("/{personne_id}", response_model=PersonneRead)
def obtenir_personne(personne_id: int, db: Session = Depends(get_db)):
    """Retourne une personne par son id."""
    personne = db.get(Personne, personne_id)
    if personne is None:
        raise HTTPException(status_code=404, detail="Personne introuvable")
    return personne


@router.post("/", response_model=PersonneRead, status_code=201)
def creer_personne(data: PersonneCreate, db: Session = Depends(get_db)):
    """Crée une nouvelle personne."""
    personne = Personne(**data.model_dump())
    db.add(personne)
    db.commit()
    db.refresh(personne)
    return personne


@router.delete("/{personne_id}", status_code=204)
def supprimer_personne(personne_id: int, db: Session = Depends(get_db)):
    """Supprime une personne et ses prêts associés."""
    personne = db.get(Personne, personne_id)
    if personne is None:
        raise HTTPException(status_code=404, detail="Personne introuvable")
    db.delete(personne)
    db.commit()
