from fastapi import FastAPI,HTTPException,Depends,Header
from db import user_col,mark_col,
from model import UserRegister,UserLogin,UserLogout,Marks
from auth import hash_password,compare_password,create_session_id
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
import json
app=FastAPI()
@app.post("/register") 
def register(user:UserRegister):
    if user_col.find_one({"email":user.email}):
        raise HTTPException (status_code=400,details="Email already ")
    user_data=user.dict()
    user_data["password"]=hash_password(user_data["password"])
    user_col.insert_one(user_data)
    return {"Message":"Registration Sucessfull"}
@app.post("/login")
def login(data:userLogin):
    user = user_col.find_one({"email":data.email})
    if not user or not compare_password
                 (data.password,user["password"]):
        raise HTTPException(status_code=401 detail="Invalid credential")
    r.setex("email",60,user['email'])
    return {"message":"Login Successful"}
@app.get("/profile")
def profile():
      email=r.get("email")
      user=user_col.find_one({"email":email})
      return {"name":user['name'],"email":user['email']}
@app