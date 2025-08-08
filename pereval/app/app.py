from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List
import logging

# Импорт компонентов проекта
from app.db.session import get_db
from app.db.models import Base
from app.db.repositories import PerevalRepository
from app.schemas.pereval import PerevalCreate, PerevalUpdate, PerevalOut
from app.core.logger import setup_logging
from app.core.config import settings

# Настройка логирования
setup_logging()

app = FastAPI(
    title="Mountain Pass API",
    description="API для учета горных перевалов",
    version="1.0.0",
    openapi_url="/api/v1/openapi.json"
)

# Настройка CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Инициализация БД
@app.on_event("startup")
async def startup():
    async with get_db() as db:
        Base.metadata.create_all(bind=db.bind)


# Роуты API
@app.post("/submitData/", response_model=PerevalOut, status_code=201, summary="Добавить новый перевал")
async def create_pereval(
        pereval: PerevalCreate,
        db: Session = Depends(get_db),
        logger: logging.Logger = Depends(lambda: logging.getLogger("api"))
):
    """
    Добавляет новую запись о горном перевале.

    - **beauty_title**: Краткое название перевала
    - **title**: Полное название
    - **user**: Данные пользователя
    - **coords**: Координаты
    - **level**: Уровни сложности
    """
    try:
        repo = PerevalRepository(db)
        result = repo.create(pereval)
        logger.info(f"Created new pereval with ID: {result.id}")
        return result
    except Exception as e:
        logger.error(f"Error creating pereval: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/submitData/{pereval_id}", response_model=PerevalOut, summary="Получить данные перевала")
async def read_pereval(
        pereval_id: int,
        db: Session = Depends(get_db),
        logger: logging.Logger = Depends(lambda: logging.getLogger("api"))
):
    """Получает полную информацию о перевале по его ID"""
    repo = PerevalRepository(db)
    pereval = repo.get(pereval_id)
    if not pereval:
        logger.warning(f"Pereval not found with ID: {pereval_id}")
        raise HTTPException(status_code=404, detail="Перевал не найден")
    return pereval


@app.patch("/submitData/{pereval_id}", response_model=PerevalOut, summary="Обновить данные перевала")
async def update_pereval(
        pereval_id: int,
        pereval: PerevalUpdate,
        db: Session = Depends(get_db),
        logger: logging.Logger = Depends(lambda: logging.getLogger("api"))
):
    """
    Обновляет данные перевала (только для статуса 'new').

    Нельзя изменять:
    - Данные пользователя
    - Статус модерации
    """
    repo = PerevalRepository(db)
    try:
        result = repo.update(pereval_id, pereval)
        if not result:
            logger.warning(f"Update failed for pereval ID: {pereval_id}")
            raise HTTPException(status_code=404, detail="Перевал не найден")
        logger.info(f"Updated pereval with ID: {pereval_id}")
        return result
    except ValueError as e:
        logger.warning(f"Validation error on update: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error updating pereval: {str(e)}")
        raise HTTPException(status_code=500, detail="Ошибка сервера")


@app.get("/submitData/", response_model=List[PerevalOut], summary="Список перевалов пользователя")
async def read_user_perevals(
        user_email: str,
        db: Session = Depends(get_db),
        logger: logging.Logger = Depends(lambda: logging.getLogger("api"))
):
    """Получает все перевалы, добавленные указанным пользователем"""
    repo = PerevalRepository(db)
    try:
        perevals = repo.get_by_user(user_email)
        if not perevals:
            logger.info(f"No perevals found for user: {user_email}")
            return []
        return perevals
    except Exception as e:
        logger.error(f"Error fetching user perevals: {str(e)}")
        raise HTTPException(status_code=500, detail="Ошибка сервера")


# Health check endpoint
@app.get("/health", include_in_schema=False)
async def health_check():
    return {"status": "OK"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host=settings.SERVER_HOST,
        port=settings.SERVER_PORT,
        reload=settings.DEBUG
    )