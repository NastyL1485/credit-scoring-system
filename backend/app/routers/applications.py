from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Application
from app.schemas import ApplicationCreate, ApplicationResponse
from app.ml_service import ml_service


router = APIRouter(
    prefix="/applications",
    tags=["Applications"]
)


@router.post("/", response_model=ApplicationResponse)
def create_application(
    application: ApplicationCreate,
    db: Session = Depends(get_db)
):
    application_data = application.model_dump()
    prediction = ml_service.predict(application_data)

    db_application = Application(
        **application_data,
        pd=prediction["pd"],
        threshold=prediction["threshold"],
        predicted_class=prediction["predicted_class"],
        risk_category=prediction["risk_category"],
        decision=prediction["decision"],
    )

    db.add(db_application)
    db.commit()
    db.refresh(db_application)

    return db_application


@router.get("/", response_model=list[ApplicationResponse])
def get_applications(db: Session = Depends(get_db)):
    return db.query(Application).order_by(Application.id.desc()).all()


@router.get("/{application_id}", response_model=ApplicationResponse)
def get_application(
    application_id: int,
    db: Session = Depends(get_db)
):
    application = db.query(Application).filter(Application.id == application_id).first()

    if application is None:
        raise HTTPException(status_code=404, detail="Заявка не найдена")

    return application