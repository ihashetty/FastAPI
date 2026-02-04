from fastapi import APIRouter,Depends
from pydantic import BaseModel
from models import users
from database import get_db
from typing import Annotated
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from fastapi.security import OAuth2PasswordRequestForm 
router =APIRouter()

db_sesh=Annotated[Session,Depends(get_db)]

bcrypt_context=CryptContext(schemes=['bcrypt'],deprecated='auto')

class create_user(BaseModel):
    username:str
    email:str
    first_name:str
    last_name:str
    password:str
    role:str


def hash_password(raw: str) -> str:
    return bcrypt_context.hash(raw)

def authenticate_user(username:str,password:str,db):
    user=db.query(users).filter(users.username==username).first()
    if not user:
        return False
    if not bcrypt_context.verify(password,user.hashed_pass):
        return False
    return True


@router.post("/auth/")
async def create_user(create_user_req:create_user,db:db_sesh):
    create_user_model=users(
        email=create_user_req.email,
        username=create_user_req.username,
        first_name=create_user_req.first_name,
        last_name=create_user_req.last_name,
        hashed_pass=hash_password(create_user_req.password),
        is_active=True,
        role=create_user_req.role)
    db.add(create_user_model)
    db.commit()


    
    return create_user_model

@router.post("/token")
def loginForAccessToken(form_data:Annotated[OAuth2PasswordRequestForm,Depends()],db:db_sesh):
    user=authenticate_user(form_data.username,form_data.password,db)
    if not user:
        return 'Failed'
    return 'Success'
