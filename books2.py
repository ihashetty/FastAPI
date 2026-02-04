from book_layout import *
from fastapi import FastAPI,Path,Query,HTTPException
from uuid import UUID
from starlette import status
app=FastAPI()

books=[Book('new age science','author 1','The book describes science fundamnetals',4),
       Book('new age math','author 2','The book describes math fundamnetals',4),
       Book('new age english','author 3','The book describes english fundamnetals',5),
       Book('new age grography','author 4s','The book describes gepgraphy well',3)]

@app.get("/books",status_code=status.HTTP_200_OK)
async def read_all_books():
    return books

@app.get("/books/",status_code=status.HTTP_200_OK)
async def read_author_book(author:str=Query(min_length=3)):
    new_arr=[]
    for book in books:
        if book.author.casefold() == author.casefold():
            new_arr.append(book)
    return new_arr

@app.get("/books/{book_id}",status_code=status.HTTP_200_OK)
async def read_book(book_id:UUID):

    for book in books:
        if book.id==book_id:
            return book
    raise HTTPException(status_code=404, detail="book not found")
        

@app.post("/books/create_book",status_code=status.HTTP_201_CREATED)
async def create_book(new_book:bookRequest):
    new_book=Book(**new_book.model_dump())
    books.append(new_book)

@app.put("/books/update_book",status_code=status.HTTP_204_NO_CONTENT)
async def update_book(book_update:bookRequest):
    h=False
    for i in range(len(books)):
        if books[i].title.casefold()==book_update.title.casefold():
            books[i]=book_update
            h=True
    if not h:
        raise HTTPException(status_code=404,detail="book not found")

@app.delete("/books/delete_books/{title}",status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(title:str=Path(min_length=3)):
    
    for i in range(len(books)):
        if books[i].title.casefold()==title.casefold():
            books.pop(i)
            return {"message": "Book deleted successfully"}
    raise HTTPException(status_code=404,detail="book not found")
    
    