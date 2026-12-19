from fastapi import APIRouter, status, Depends, HTTPException
from app.schemas.application import(
    Application, ApplicationResponse,ApplicationUpdate)
from app.database.dependencies import get_db
from app.models.job_application import JobApplication
from sqlalchemy import select

router = APIRouter()

@router.post("/applications", status_code=status.HTTP_201_CREATED)
def create_application(
    application:Application,
    response_model = ApplicationResponse,
    db = Depends(get_db)):
    new_application = JobApplication(
        user_id=1,
        company_name=application.company_name,
        job_title=application.job_title,
        status=application.status,
        job_type=application.job_type,
        location=application.location,
        job_url=application.job_url
    )

    db.add(new_application)
    db.commit()
    db.refresh(new_application)

    return new_application

@router.get("/applications",
            response_model=list[ApplicationResponse])
def get_applications(db: session = Depends(get_db)):

    query = select(JobApplication).where(JobApplication.user_id==1)

    result = db.execute(query)
    applications = result.scalars().all()

    return applications

@router.get("/applications/{application_id}",
            response_model=ApplicationResponse)
def get_application(
    applicaiton_id:int,
    db: session = Depends(get_db)):
    querey = select(JobApplication).where(JobApplication.id == applicaiton_id, JobApplication.user_id ==1)

    result = db.execute(querey)

    applications = result.scalars().first()

    if applications is None :
        raise HTTPException(
            status_code = 404,
            detail = "Application not found or invalid id"
        )
    return applications

@router.patch("/applications/{application_id}",
              response_model=ApplicationResponse)
def update_application(
    application_id : int,
    application_data : ApplicationUpdate,
    db: Session = Depends(get_db)):

    query = select(JobApplication).where(JobApplication.id == application_id,JobApplication.user_id == 1)

    result = db.execute(query)
    application = result.scalars().first()

    if application is None:
        raise HTTPException(
            status_code=404,
            detail="Application not found or invalid id"
        )
    update_data = application_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(application, key, value)

    db.commit()
    db.refresh(application)

    return application

@router.delete("/applications/{application_id}",
    status_code = status.HTTP_204_NO_CONTENT)
def delete_application(
    application_id : int,
    db: Session = Depends(get_db)):

    query = select(JobApplication).where(JobApplication.id == application_id, JobApplication.user_id == 1)

    result = db.execute(query)
    application = result.scalars().first()

    if application is None:
        raise HTTPException(
            status_code=404,
            detail="Application not found or invalid id"
        )

    db.delete(application)
    db.commit()

    return None