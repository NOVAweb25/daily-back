from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from models import Employee
from database import get_db
from utils import generate_username, hash_password, verify_password
from pydantic import BaseModel

router = APIRouter(prefix="/auth")

class RegisterSchema(BaseModel):
    first_name: str
    last_name: str
    phone: str
    password: str

class LoginSchema(BaseModel):
    username: str
    password: str

@router.post("/register")
def register(emp: RegisterSchema, db: Session = Depends(get_db)):
    username = generate_username()
    hashed = hash_password(emp.password)
    new_emp = Employee(
        first_name=emp.first_name,
        last_name=emp.last_name,
        username=username,
        phone=emp.phone,
        password=hashed
    )
    db.add(new_emp)
    db.commit()
    db.refresh(new_emp)
    return {"message": "تم التسجيل بنجاح", "username": username}

@router.post("/login")
def login(user: LoginSchema, db: Session = Depends(get_db)):
    emp = db.query(Employee).filter(Employee.username == user.username).first()
    if not emp or not verify_password(user.password, emp.password):
        raise HTTPException(status_code=401, detail="بيانات تسجيل الدخول غير صحيحة")
    return {"message": "تم تسجيل الدخول بنجاح", "employee_id": emp.id}
