from sqlalchemy.orm import Session, joinedload
from sqlalchemy import select
from models import Employee

def get_all_employees(db: Session) -> list[Employee]:
    stmt = select(Employee).options(joinedload(Employee.department))
    return db.execute(stmt).scalars().all()
