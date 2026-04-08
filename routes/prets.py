from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models_orm import Pret, Personne
from models_formulaire import PretCreate, PretRead

router = APIRouter(prefix="/prets", tags=["Prêts"])


@router.get("/", response_model=list[PretRead])
def lister_prets(skip: int = 0, limit: int = 20, db: Session = Depends(get_db)):
    """Retourne une liste paginée de prêts."""
    return db.query(Pret).offset(skip).limit(limit).all()


@router.get("/{pret_id}", response_model=PretRead)
def obtenir_pret(pret_id: int, db: Session = Depends(get_db)):
    """Retourne un prêt par son id."""
    pret = db.get(Pret, pret_id)
    if pret is None:
        raise HTTPException(status_code=404, detail="Prêt introuvable")
    return pret


@router.post("/", response_model=PretRead, status_code=201)
def creer_pret(data: PretCreate, db: Session = Depends(get_db)):
    """Crée un prêt pour une personne existante."""
    if db.get(Personne, data.personne_id) is None:
        raise HTTPException(status_code=404, detail="Personne introuvable")
    pret = Pret(**data.model_dump())
    db.add(pret)
    db.commit()
    db.refresh(pret)
    return pret


@router.delete("/{pret_id}", status_code=204)
def supprimer_pret(pret_id: int, db: Session = Depends(get_db)):
    """Supprime un prêt par son id."""
    pret = db.get(Pret, pret_id)
    if pret is None:
        raise HTTPException(status_code=404, detail="Prêt introuvable")
    db.delete(pret)
    db.commit()
