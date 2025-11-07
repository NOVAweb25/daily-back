from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from models import Report, Employee
from database import get_db
from pydantic import BaseModel
from datetime import date, timedelta
import json

router = APIRouter(prefix="/reports")

class ReportSchema(BaseModel):
    employee_id: int
    section: str
    data: dict
    total_cost: float = 0.0

@router.post("/add")
def add_report(report: ReportSchema, db: Session = Depends(get_db)):
    new_report = Report(
        employee_id=report.employee_id,
        section=report.section,
        data=json.dumps(report.data),
        total_cost=report.total_cost,
    )
    db.add(new_report)
    db.commit()
    return {"message": "✅ تم حفظ التقرير"}

@router.get("/daily")
def get_daily_reports(db: Session = Depends(get_db)):
    today = date.today()
    reports = db.query(Report).filter(Report.date == today).all()
    return reports

@router.get("/weekly-summary")
def get_weekly_summary(db: Session = Depends(get_db)):
    start = date.today() - timedelta(days=7)
    reports = db.query(Report).filter(Report.date >= start).all()
    summary = {}
    for r in reports:
        emp = db.query(Employee).filter(Employee.id == r.employee_id).first()
        key = f"{emp.first_name} {emp.last_name}"
        if key not in summary:
            summary[key] = {"tasks": 0, "expenses": 0, "total_cost": 0}
        if r.section == "tasks":
            summary[key]["tasks"] += 1
        elif r.section == "expenses":
            summary[key]["expenses"] += 1
            summary[key]["total_cost"] += r.total_cost
    return summary
