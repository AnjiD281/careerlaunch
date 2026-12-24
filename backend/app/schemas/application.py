from pydantic import BaseModel, ConfigDict
from datetime import datetime, date
from typing import Literal

class Application(BaseModel):
    company_name : str
    job_title : str
    status : Literal[
        "Applied",
        "Shortlisted",
        "Interview",
        "Selected",
        "Rejected",
        "Withdrawn"
    ] = "Applied"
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
    company_name: str | None = None
    job_title: str | None = None

    status: Literal[
        "Applied",
        "Shortlisted",
        "Interview",
        "Selected",
        "Rejected",
        "Withdrawn"
    ] | None = None

    job_type: str | None = None
    location: str | None = None
    job_url: str | None = None