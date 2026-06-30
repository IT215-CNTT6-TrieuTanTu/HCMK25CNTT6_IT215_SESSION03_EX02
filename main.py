from fastapi import FastAPI

app = FastAPI()


books = [

  {

    "id": 1,

    "title": "Python Basic",

    "author": "Nguyen Van A",

    "category": "programming",

    "year": 2022,

    "is_available": True

  },
   {

    "id": 2,

    "title": "Web API Design",

    "author": "Tran Van B",

    "category": "web",

    "year": 2021,

    "is_available": False

  }

]

@app.get("/available")
def ava_books():
    avali_books = []
    for book in books:
        if book.get("is_available") == True:
            avali_books.append(book)
    return avali_books
    

@app.get("/borrowed")
def borr_books():
    bo_books = []
    for book in books:
        if book.get("is_available") == False:
            bo_books.append(book)
    return bo_books
        
