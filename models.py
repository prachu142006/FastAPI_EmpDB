from sqlalchemy import Column,Integer,String,Float
from database import Base

class Employee(Base):
      __tablename__ = "employees"


      EmployeeID = Column(Integer,primary_key=True)
      FirstName = Column(String(50))
      Email = Column(String(50),unique=True)
      Salary = Column(Float)
