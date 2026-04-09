from pydantic import BaseModel, Field
from typing import Optional

class FaculteCreate(BaseModel):
    title: str = Field(..., min_length=3, max_length=50)
    description: str = Field(..., min_length=5, max_length=200)
    decan_id: int


class FaculteUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=3, max_length=50)
    description: Optional[str] = Field(None, min_length=5, max_length=200)
    decan_id: Optional[int] = None

class FaculteResponse(BaseModel):
    id: int
    title: str
    description: str
    decan_id: int