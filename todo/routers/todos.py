from fastapi import APIRouter,Depends,HTTPException,Path
from models import Todos
from database import SessionLocal
from typing import Annotated
from sqlalchemy.orm import Session
from pydantic import BaseModel,Field 
from starlette import status
from database import get_db

router=APIRouter()

db_sesh=Annotated[Session,Depends(get_db)]

class Todo_req(BaseModel):
    title:str=Field(min_length=3)
    description:str=Field(min_length=3,max_length=10)
    priority:int=Field(gt=0,lt=6)
    complete:bool

@router.get("/")
async def read_all(db:db_sesh):
    return db.query(Todos).all()

@router.get("/todos/{todo_id}",status_code=status.HTTP_200_OK)
async def read_id(db:db_sesh,todo_id:int=Path(gt=0)):

    todo_model=db.query(Todos).filter(Todos.id==todo_id).first()
    if todo_model is not None:
        return todo_model
    raise HTTPException(status_code=404,detail='not found')

@router.get("/todo/{todo_title}")
async def read_by_title(db:db_sesh,todo_title:str):
    

    todo_model=db.query(Todos).filter(Todos.title==todo_title).all()

    if todo_model : 
        return todo_model
    raise HTTPException(status_code=404,detail="book not found")

@router.post("/todo/",status_code=status.HTTP_201_CREATED)
async def create_todo(db:db_sesh,todo_req:Todo_req):
    todo_model=Todos(**todo_req.model_dump())
    db.add(todo_model)
    db.commit()

@router.put("/todo/{todo_id}",status_code=status.HTTP_204_NO_CONTENT)
async def update_todo(db:db_sesh,todo_id:int,todo_req:Todo_req=Path(gt=0)):
    todo_model=db.query(Todos).filter(Todos.id==todo_id).first()
    if todo_model is None:
        raise HTTPException(status_code=404,detail="book not found")
    
    todo_model.title=todo_req.title
    todo_model.description=todo_req.description
    todo_model.priority=todo_req.priority
    todo_model.complete=todo_req.complete
    db.add(todo_model)
    db.commit()
@router.delete("/todo/{todo_id}")
async def delete_item(db:db_sesh,todo_id:int=Path(gt=0)):
    todo_model=db.query(Todos).filter(Todos.id==todo_id).first()
    if todo_model is None:
        raise HTTPException(status_code=404,detail="book not found")
    db.query(Todos).filter(Todos.id==todo_id).delete()
    db.commit()


