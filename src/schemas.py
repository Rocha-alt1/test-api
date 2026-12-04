from typing import Literal

from pydantic import BaseModel, Field


class CustomerFeatures(BaseModel):
    
    tenure_months: int = Field(ge=0, le=120)
    monthly_charge: float = Field(gt=0, le=500)
    support_tickets_90d: int = Field(gt=0)
    contract_type: Literal["monthly", "one_year", "two_year"]
    auto_pay: bool


class ChurnProbability(BaseModel):

    churn_probability: float = Field(ge=0, le=1)
    will_churn: bool