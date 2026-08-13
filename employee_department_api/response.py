from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder

def build_response(status_code: int, message: str, data=None, error: str = None, path: str = ""):
    return JSONResponse(
        status_code=status_code,
        content=jsonable_encoder({
            "statusCode": status_code,
            "message": message,
            "data": data,
            "error": error,
            "path": path
        })
    )
