from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass

#import models so sqlalchemy registers their tables
from app.models.job_application import JobApplication
from app.models.user import User
