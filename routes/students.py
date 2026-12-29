from fastapi import APIRouter, HTTPException, status, Query, Depends
from sqlalchemy.orm import Session
from sqlalchemy import select

from database import get_db
from db_models import Student
from models import StudentCreate, StudentUpdate, StudentResponse

from sqlalchemy.exc import IntegrityError

router = APIRouter(prefix="/students", tags=["Students"])


@router.get("/", response_model=list[StudentResponse])
def get_students(db: Session = Depends(get_db),
    department: str | None = None,
    name: str | None = None,
    min_age: int | None = Query(default=None, ge=17),
    limit: int = Query(default=10, ge=1, le=100),
    skip : int = Query(default=0, ge=0)
):
    results = db.query(Student).all()

    stmt = select(Student)

    if department:
        stmt = stmt.where(Student.department.ilike(f"%{department}%"))

    if name:
        stmt = stmt.where(Student.name.ilike(f"%{name}%"))

    if min_age is not None:
        stmt = stmt.where(Student.age >= min_age)

    results = db.scalars(
        stmt.offset(skip).limit(limit)
    ).all()

    return results

@router.get("/{student_id}", response_model=StudentResponse)
def get_student(student_id: int, db: Session = Depends(get_db)):
    stmt = select(Student).where(Student.id == student_id)
    student = db.scalars(stmt).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student

@router.post("/", response_model=StudentResponse, status_code=201)
def create_student(student: StudentCreate, db: Session = Depends(get_db)):
    new_student = Student(**student.model_dump())
    try:
        db.add(new_student)
        db.commit()
        db.refresh(new_student)

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Email already exists"
        )

    return new_student

@router.put("/{student_id}", response_model=StudentResponse)
def update_student(student_id: int, student_update: StudentCreate, db: Session = Depends(get_db)):

    stmt = select(Student).where(Student.id == student_id)
    student = db.scalars(stmt).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    for key, value in student_update.model_dump(exclude_unset=True).items():
        setattr(student, key, value)

    db.commit()
    db.refresh(student)
    return student


@router.delete("/{student_id}", status_code=204)
def delete_student(student_id: int, db: Session = Depends(get_db)):
    stmt = select(Student).where(Student.id == student_id)
    student = db.scalars(stmt).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    db.delete(student)
    db.commit()
    return


@router.patch("/{student_id}", response_model=StudentResponse)
def partial_update_student(student_id: int, student_update: StudentUpdate, db: Session = Depends(get_db)):
    stmt = select(Student).where(Student.id == student_id)
    student = db.scalars(stmt).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    for key, value in student_update.model_dump(exclude_unset=True,exclude_none=True).items():
        setattr(student, key, value)

    db.commit()
    db.refresh(student)
    return student



