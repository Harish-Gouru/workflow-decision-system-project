from pydantic import BaseModel

class RequestModel(BaseModel):
    id: str
    type: str
    amount: float
    salary: float
    credit_score: int