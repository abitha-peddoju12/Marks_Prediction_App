from pydantic import BaseModel,EmailStr
class UserRegister (BaseModel):
    name:str
    email:EmailStr
    password:str
class UserLogin(BaseModel):
    email:EmailStr
    password:str
class UserLogout(BaseModel):
    name:str
    password:str
class Marks(BaseModel):
    userid:str
    mark1:float
    mark2:float
    mark3:float
    result:str



