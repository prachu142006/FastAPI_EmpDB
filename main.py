from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import sqlalchemy
import models
import schemas
import crud
from database import engine,SessionLocal

app=FastAPI()
models.Base.metadata.create_all(bind=engine)

def get_db():
    db= SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/employees/",
              response_model=schemas.EmployeeResponse)
def create_employee(
        employee: schemas.EmployeeCreate,
        db:Session = Depends(get_db)):
        return crud.create_employee(db, employee)

@app.get("/employees/{emp_id}", response_model=schemas.EmployeeResponse)
def get_employee(emp_id: int,
                 db: Session = Depends(get_db)):

    employee = crud.get_employee_by_id(db, emp_id)

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return employee

@app.put("/employees/{emp_id}",
         response_model=schemas.EmployeeResponse)
def update_employee(
    emp_id: int,
    employee: schemas.EmployeeCreate,
    db: Session = Depends(get_db)
):

    updated_employee = crud.update_employee(
        db,
        emp_id,
        employee
    )

    if not updated_employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return updated_employee


@app.delete("/employees/{emp_id}")
def delete_employee(emp_id: int, db: Session = Depends(get_db)):

    employee = crud.delete_employee(db, emp_id)

    if employee is None:
        raise HTTPException(status_code=404, detail="Employee not found")

    return {"message": "Employee deleted successfully"}