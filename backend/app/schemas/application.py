from pydantic import BaseModel, ConfigDict
from datetime import datetime, date

class Application(BaseModel):
    company_name : str
    job_title : str
    status : str = "Applied"
    job_type : str |None=None
    location : str | None=None
    job_url : str | None=None

class ApplicationResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id : int
    user_id : int
    company_name : str
    job_title : str
    status : str
    job_type : str | None
    location : str | None
    job_url : str | None
    applied_date : date
    created_at : datetime

class ApplicationUpdate(BaseModel):
    status: str | None=None