from fastapi import FastAPI, HTTPException, Request, Depends, status
from sqlalchemy.orm import Session
from sqlalchemy import text
from database import get_db
from fastapi.exceptions import RequestValidationError
from database import Base, engine
from router.employee_router import router as employee_router
from response import build_response

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Employee-Department API")

app.include_router(employee_router)


@app.get("/database", tags= ["DATABASE"], status_code=status.HTTP_200_OK)
def check_conect_db(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
    except Exception:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)
    else:
        return {
            "statusCode": 200,
            "error": "null",
            "message": "API đang chạy",
            "data": "null"
        }

@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return build_response(
        status_code=exc.status_code,
        message=exc.detail if isinstance(exc.detail, str) else "Đã xảy ra lỗi!",
        error=exc.detail.get("error") if isinstance(exc.detail, dict) else "ERR-HTTP",
        path=request.url.path
    )

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return build_response(
        status_code=422,
        message="Dữ liệu đầu vào không hợp lệ!",
        error="ERR-VALIDATION-01",
        path=request.url.path
    )

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return build_response(
        status_code=500,
        message="Lỗi hệ thống, vui lòng thử lại sau!",
        error="ERR-INTERNAL-01",
        path=request.url.path
    )