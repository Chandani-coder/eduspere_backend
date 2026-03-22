from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app import models, schemas
from app.auth import get_current_user_token

router = APIRouter(prefix="/courses", tags=["Courses"])


@router.post("/add", response_model=schemas.CourseResponse)
def add_course(
    course: schemas.CourseCreate,
    db: Session = Depends(get_db),
    current_user_email: str = Depends(get_current_user_token)  
):
    user = db.query(models.User).filter(
        models.User.email == current_user_email
    ).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    new_course = models.Course(
        title=course.title,
        description=course.description,
        youtube_link=course.youtube_link,
        created_by=user.id
    )

    db.add(new_course)
    db.commit()
    db.refresh(new_course)

    return new_course


@router.get("/all", response_model=list[schemas.CourseResponse])
def get_courses(
    db: Session = Depends(get_db),
    current_user_email: str = Depends(get_current_user_token)  
):
    return db.query(models.Course).all()


@router.get("/{course_id}", response_model=schemas.CourseResponse)
def get_course(
    course_id: int,
    db: Session = Depends(get_db),
    current_user_email: str = Depends(get_current_user_token) 
):
    course = db.query(models.Course).filter(
        models.Course.id == course_id
    ).first()

    if not course:
        raise HTTPException(status_code=404, detail="Course not found")

    return course