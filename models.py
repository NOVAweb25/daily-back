from sqlalchemy import Column, Integer, String, Date, Text, ForeignKey, Float
from sqlalchemy.orm import relationship
from database import Base
import datetime

class Employee(Base):
    __tablename__ = "employees"
    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String)
    last_name = Column(String)
    username = Column(String, unique=True)
    phone = Column(String)
    password = Column(String)
    reports = relationship("Report", back_populates="employee")

class Report(Base):
    __tablename__ = "reports"
    id = Column(Integer, primary_key=True, index=True)
    employee_id = Column(Integer, ForeignKey("employees.id"))
    section = Column(String)
    data = Column(Text)
    total_cost = Column(Float, default=0.0)
    date = Column(Date, default=datetime.date.today)
    employee = relationship("Employee", back_populates="reports")
