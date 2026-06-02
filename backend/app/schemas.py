from datetime import datetime

from pydantic import BaseModel, Field


class ApplicationCreate(BaseModel):
    age: int = Field(..., ge=18, le=100)
    income: int = Field(..., gt=0)
    loan_amount: int = Field(..., gt=0)
    months_employed: int = Field(..., ge=0)
    num_credit_lines: int = Field(..., ge=0)
    interest_rate: float = Field(..., ge=0)
    loan_term: int = Field(..., gt=0)
    dti_ratio: float = Field(..., ge=0, le=1)

    education: str
    employment_type: str
    marital_status: str
    has_mortgage: str
    has_dependents: str
    loan_purpose: str
    has_cosigner: str


class ApplicationResponse(ApplicationCreate):
    id: int
    pd: float
    threshold: float
    predicted_class: int
    risk_category: str
    decision: str
    created_at: datetime

    class Config:
        from_attributes = True