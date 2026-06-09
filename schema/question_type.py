from pydantic import BaseModel
from typing import Literal

class InterviewResponse(BaseModel):
    type:Literal["question","followup"]
    question:str