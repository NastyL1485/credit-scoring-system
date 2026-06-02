from datetime import datetime

from sqlalchemy import Column, Integer, Float, String, DateTime

from app.database import Base


class Application(Base):
    __tablename__ = "applications"

    id = Column(Integer, primary_key=True, index=True)

    age = Column(Integer, nullable=False)
    income = Column(Integer, nullable=False)
    loan_amount = Column(Integer, nullable=False)
    months_employed = Column(Integer, nullable=False)
    num_credit_lines = Column(Integer, nullable=False)
    interest_rate = Column(Float, nullable=False)
    loan_term = Column(Integer, nullable=False)
    dti_ratio = Column(Float, nullable=False)

    education = Column(String, nullable=False)
    employment_type = Column(String, nullable=False)
    marital_status = Column(String, nullable=False)
    has_mortgage = Column(String, nullable=False)
    has_dependents = Column(String, nullable=False)
    loan_purpose = Column(String, nullable=False)
    has_cosigner = Column(String, nullable=False)

    pd = Column(Float, nullable=False)
    threshold = Column(Float, nullable=False)
    predicted_class = Column(Integer, nullable=False)
    risk_category = Column(String, nullable=False)
    decision = Column(String, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)