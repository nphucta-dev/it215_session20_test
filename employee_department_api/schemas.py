from pydantic import BaseModel, Field, ConfigDict

class DepartmentSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    department_code: str
    department_name: str


class EmployeeCreateSchema(BaseModel):
    employee_code: str = Field(min_length=3, max_length=20)
    full_name: str = Field(min_length=2, max_length=100)
    email: str
    department_id: int = Field(ge=1)


class EmployeeResponseSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    employee_code: str
    full_name: str
    email: str
    department: DepartmentSchema
