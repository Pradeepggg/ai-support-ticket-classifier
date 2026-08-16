from pydantic import BaseModel, Field
from typing import Optional


class SupportTicket(BaseModel):
    subject: str = Field(..., min_length=1)
    body: str = Field(..., min_length=1)


class ClassificationResult(BaseModel):
    category: str
    urgency: str
    confidence: float
    assigned_team: str
    human_review: bool
    reason: Optional[str] = None