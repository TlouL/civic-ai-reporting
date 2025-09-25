from pydantic import BaseModel

class ReportBase(BaseModel):
    title: str
    description: str

class ReportCreate(ReportBase):
    pass

class ReportOut(ReportBase):
    id: int
    category: str
    ai_analysis: str

    class Config:
        orm_mode = True
