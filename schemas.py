from pydantic import BaseModel


class EmployeeCreate(BaseModel):
              FirstName:str
              Email:str
              Salary:float

class EmployeeResponse(EmployeeCreate):
        EmployeeID: int
        #model_config = configDict(from_atributes=True)
        class config:
                from_attributes = True



                