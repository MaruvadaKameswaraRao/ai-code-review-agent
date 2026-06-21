from pydantic import BaseModel, Field
from typing import List

class ReviewRequest(BaseModel):
    diff: str = Field(..., description="Git diff or pull request patch")

class Finding(BaseModel):
    severity: str
    category: str
    message: str
    recommendation: str

class ReviewResponse(BaseModel):
    summary: str
    findings: List[Finding]
