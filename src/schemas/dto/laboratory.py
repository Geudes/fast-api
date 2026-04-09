from pydantic import BaseModel, Field
from typing import Optional

class LaboratoryCreate(BaseModel):
    title: str = Field(..., min_length=3, max_length=50)
    description: str = Field(..., min_length=5, max_length=200)
    budget: float = Field(..., ge=1)
    owner_id: int
    faculte_id: int


class LaboratoryUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=3, max_length=50)
    description: Optional[str] = Field(None, min_length=5, max_length=200)
    budget: Optional[float] = Field(None, ge=1)
    owner_id: Optional[int] = None
    faculte_id: Optional[int] = None

class LaboratoryResponse(BaseModel):
    id: int
    title: str
    description: str
    budget: float
    owner_id: int
    faculte_id: int