from pydantic import BaseModel,Field
import uuid
from uuid import UUID

class Book:
    id:UUID
    title:str
    author:str
    description:str
    rating:int

    def __init__(self,title,author,description,rating):
        
        self.id=uuid.uuid4()
        self.title=title
        self.author=author
        self.description=description
        self.rating=rating

class bookRequest(BaseModel):
    
    title:str = Field(min_length=3)
    author:str = Field(min_length=3)
    description:str = Field(min_length=3)
    rating:int = Field(gt=0,lt=5)