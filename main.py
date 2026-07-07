from fastapi import FastAPI

app = FastAPI()

books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Nguyen Van A",
        "category": "programming",
        "year": 2018,
        "is_available": True
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Tran Van B",
        "category": "web",
        "year": 2023,
        "is_available": False
    },
    {
        "id": 3,
        "title": "Database System",
        "author": "Lê Minh Huyền",
        "category": "web",
        "year": 2020,
        "is_available": False
    },
    {
        "id": 4,
        "title": "Clean Code",
        "author": "Lê Ánh Linh",
        "category": "programming",
        "year": 2008,
        "is_available": True
    },
    {
        "id": 5,
        "title": "Computer Network",
        "author": "Vũ Hồng Vân",
        "category": "network",
        "year": 2019,
        "is_available": True
    }
]
@app.get("/books/statistics")
def get_statist() :
    total_books = 0
    available_books = 0
    borrowed_books = 0
    for count in books :
        total_books += 1
        if count['is_available'] == True :
            available_books += 1
        elif count['is_available'] == False :
            borrowed_books += 1
        
    return {
        "total_books": total_books,
        "available_books": available_books,
        "borrowed_books": borrowed_books
    }

@app.get("/books/categories")
def get_categories() :
    book_list = []
    for count in books :
        if count['category'] not in book_list:
            book_list.append(count['category'])
    return book_list

@app.get("/books/latest")
def get_latest() :
    if not books :
        return {"message": "No books available"}
    
    latest_book = books[0]
    for count in books :
        if count['year'] >= latest_book['year'] :
            latest_book = count
    return latest_book
    