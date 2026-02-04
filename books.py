from fastapi import Body,FastAPI

app=FastAPI()

books=[{"title":'tite 1','author':"Author 1",'category':'science',"issued":True},
       {"title":'tite 2','author':"Author 2",'category':'math',"issued":False},
       {"title":'tite 3','author':"Author 3",'category':'english',"issued":True},
       {"title":'tite 4','author':"Author 4",'category':'PE',"issued":False},
       {"title":'tite 5','author':"Author 1",'category':'science',"issued":False}]

@app.get("/books/{dynamic_param}")
async def read_book(dynamic_param):
    for i in range(len(books)):
        if books[i].get("title").casefold()==dynamic_param.casefold():
            return books[i]

@app.get("/books")
async def read_all_books():
    return books

@app.get("/books/")
async def read_category_book(category:str):
    new_arr=[]
    for i in range(len(books)):
        if books[i].get('category').casefold()==category.casefold():
            new_arr.append(books[i])
    return new_arr

@app.get("/books/{author}/")
async def read_author_category_book(author:str,category:str | None=None):
    new_arr=[]

    for book in books:
        if book.get("author").casefold() == author.casefold():
            if category is None or book.get("category").casefold() == category.casefold():
                new_arr.append(book)
    return new_arr
            
@app.get("/books/issueStatus/{title}")
def book_issued(title):

    for i in range(len(books)):
        if books[i].get("title").casefold()==title:
            if books[i].get("issued")==True:
                return {"message":"The book is already issued"}
            else:
                return {"message":"The book is already issued"}
            break

@app.post("/books/create_book")
async def create_book(new_book=Body()):
    books.append(new_book)
@app.put("/books/update_book")
async def update_book(book_update=Body()):

    for i in range(len(books)):
        if books[i].get('title').casefold()==book_update['title'].casefold():
            books[i]=book_update


@app.delete("/books/delete_books/{title}")
async def delete_book(title:str):
    for i in range(len(books)):
        if books[i].get("title").casefold()==title.casefold():
            books.pop(i)
            break
    
    