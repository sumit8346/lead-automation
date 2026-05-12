from pydantic import BaseModel, EmailStr, Field

class EnrichRequest(BaseModel):
    name: str = Field(..., description="Lead's full name")
    email: EmailStr = Field(..., description="Lead's email address")
    company: str = Field(..., description="Lead's company name")

class EnrichResponse(BaseModel):
    linkedin_url: str
    company_size: str
    industry: str

class ClassifyRequest(BaseModel):
    message: str = Field(..., description="Message from the lead")

class ClassifyResponse(BaseModel):
    intent: str
    confidence: float
