from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session
from database import get_db
from schemas import EmployeeCreateSchema, EmployeeResponseSchema
from service import employee_service
from response import build_response

router = APIRouter(prefix="/employees", tags=["Employees"])

@router.get("")
def get_employees(request: Request, db: Session = Depends(get_db)):
    employees = employee_service.get_all_employees(db)
    data = [EmployeeResponseSchema.model_validate(e).model_dump() for e in employees]
    return build_response(200, "Lấy danh sách nhân viên thành công!", data, None, request.url.path)
