from sqlalchemy.orm import Session
from app.db.models import Pereval
from app.schemas.pereval import PerevalCreate, PerevalUpdate


class PerevalRepository:
    def __init__(self, db: Session):
        self.db = db

    def get(self, pereval_id: int) -> Pereval:
        return self.db.query(Pereval).filter(Pereval.id == pereval_id).first()

    def get_by_user(self, user_email: str) -> list[Pereval]:
        return (
            self.db.query(Pereval)
            .join(User)
            .filter(User.email == user_email)
            .all()
        )

    def create(self, pereval_data: PerevalCreate) -> Pereval:
        db_pereval = Pereval(**pereval_data.dict())
        self.db.add(db_pereval)
        self.db.commit()
        self.db.refresh(db_pereval)
        return db_pereval

    def update(self, pereval_id: int, pereval_data: PerevalUpdate) -> Pereval:
        db_pereval = self.get(pereval_id)
        if not db_pereval:
            return None

        if db_pereval.status != "new":
            raise ValueError("Only perevals with status 'new' can be updated")

        update_data = pereval_data.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_pereval, field, value)

        self.db.commit()
        self.db.refresh(db_pereval)
        return db_pereval