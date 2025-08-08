from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.repositories import PerevalRepository
from app.schemas.pereval import PerevalCreate, PerevalUpdate, PerevalOut
from app.db.session import get_db

router = APIRouter(prefix="/submitData", tags=["pereval"])

@router.post("/", response_model=PerevalOut)
def create_pereval(pereval: PerevalCreate, db: Session = Depends(get_db)):
    repo = PerevalRepository(db)
    try:
        return repo.create(pereval)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{pereval_id}", response_model=PerevalOut)
def read_pereval(pereval_id: int, db: Session = Depends(get_db)):
    repo = PerevalRepository(db)
    pereval = repo.get(pereval_id)
    if not pereval:
        raise HTTPException(status_code=404, detail="Pereval not found")
    return pereval

@router.patch("/{pereval_id}", response_model=PerevalOut)
def update_pereval(
    pereval_id: int,
    pereval: PerevalUpdate,
    db: Session = Depends(get_db)
):
    repo = PerevalRepository(db)
    try:
        updated = repo.update(pereval_id, pereval)
        if not updated:
            raise HTTPException(status_code=404, detail="Pereval not found")
        return updated
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))