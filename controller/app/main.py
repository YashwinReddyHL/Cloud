from fastapi import FastAPI
from pydantic import BaseModel,Field,EmailStr
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

app = FastAPI(title="Cloud Controller",version="0.1.0")

class UserCreate(BaseModel):
    username:str=Field(min_length=3,max_length=15)
    email:EmailStr

@app.get("/health",status_code=200)
def health_check():
    return {"status":"healthy"}

@app.post("/users")
def create_user(user:UserCreate):
    return{
    "message":"User received successfully",
    "username":user.username,
    "email":user.email
    }

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request,exc):
    exc_err=exc.errors()
    friendly_errors=[]
    for valid_err in exc_err:
        cont={
            "field":valid_err["loc"][-1],
            "message":valid_err["msg"]
        }
        friendly_errors.append(cont)
    return JSONResponse(
        status_code=422,
        content={
            "success":False,
            "message":"Please correct the submitted information.",
            "errors":friendly_errors 
        }
)