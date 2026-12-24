from fastapi import APIRouter, status, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.schemas.application import(
    Application, ApplicationResponse,ApplicationUpdate)
from app.database.dependencies import get_db
from app.models.job_application import JobApplication
from app.security.dependencies import get_current_user
from app.models.user import User

router = APIRouter()

@router.post("/applications",
        response_model = ApplicationResponse,
         status_code=status.HTTP_201_CREATED)
def create_application(
    application:Application,
    db: Session = Depends(get_db),
    current_user : User = Depends(get_current_user)):
    new_application = JobApplication(
        user_id=current_user.id,
        company_name=application.company_name,
        job_title=application.job_title,
        status=application.status,
        job_type=application.job_type,
        location=application.location,
        job_url=application.job_url
    )

    try :
        db.add(new_application)
        db.commit()
        db.refresh(new_application)
    except Exception:
        db.rollback()
        raise


    return new_application

@router.get("/applications",
            response_model=list[ApplicationResponse])
def get_applications(db: Session = Depends(get_db),
                     current_user : User = Depends(get_current_user)):

    query = select(JobApplication).where(JobApplication.user_id==current_user.id)

    result = db.execute(query)
    applications = result.scalars().all()

    return applications

@router.get(
    "/applications/{application_id}",
    response_model=ApplicationResponse
)
def get_application(
    application_id: int,
    db: Session = Depends(get_db),
    current_user :User =Depends(get_current_user)):
    query = select(JobApplication).where(
        JobApplication.id == application_id,
        JobApplication.user_id==current_user.id
    )

    result = db.execute(query)

    application = result.scalars().first()

    if application is None:
        raise HTTPException(
            status_code=404,
            detail="Application not found or invalid id"
        )

    return application

@router.patch("/applications/{application_id}",
              response_model=ApplicationResponse)
def update_application(
    application_id : int,
    application_data : ApplicationUpdate,
    db: Session = Depends(get_db),
    current_user : User = Depends(get_current_user)):

    query = select(JobApplication).where(JobApplication.id == application_id,JobApplication.user_id==current_user.id)

    result = db.execute(query)
    application = result.scalars().first()

    if application is None:
        raise HTTPException(
            status_code=404,
            detail="Application not found or invalid id"
        )
    update_data = application_data.model_dump(exclude_unset=True)

    if not update_data:
        raise HTTPException(
            status_code=400,
            detail="No fields provided for update"
        )

    try:
        for key, value in update_data.items():
            setattr(application, key, value)

        db.commit()
        db.refresh(application)

    except Exception:
        db.rollback()
        raise

    return application

@router.delete("/applications/{application_id}",
    status_code = status.HTTP_204_NO_CONTENT)
def delete_application(
    application_id : int,
    db: Session = Depends(get_db),
    current_user : User = Depends(get_current_user)):

    query = select(JobApplication).where(JobApplication.id == application_id, JobApplication.user_id==current_user.id)

    result = db.execute(query)
    application = result.scalars().first()

    if application is None:
        raise HTTPException(
            status_code=404,
            detail="Application not found or invalid id"
        )

    try:
        db.delete(application)
        db.commit()
    except Exception:
        db.rollback()
        raise

    return None