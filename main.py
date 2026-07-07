from fastapi import FastAPI

app = FastAPI()
@app.get("/")
def home():
    return {
        "message": "Welcome to my first FastAPI assignment"
    }
@app.get("/about")
def about():
    return {
        "student_name": "aman",
        "course": "FastAPI",
        "topic": "First API Assignment",
        "status": "Learning"
    }
@app.get("/trainer")
def trainer():
    return {
        "name": "Hemanth",
        "role": "Trainer",
        "subject": "FastAPI"
    }
@app.get("/courses")
def courses():
    return [
        {
            "id": 1,
            "name": "Python Basics",
            "duration": "1 week"
        },
        {
            "id": 2,
            "name": "FastAPI",
            "duration": "2 weeks"
        },
        {
            "id": 3,
            "name": "SQL Basics",
            "duration": "1 week"
        }
    ]
@app.get("/courses")
def courses():
    return [
        {
            "id": 1,
            "name": "Python Basics",
            "duration": "1 week"
        },
        {
            "id": 2,
            "name": "FastAPI",
            "duration": "2 weeks"
        },
        {
            "id": 3,
            "name": "SQL Basics",
            "duration": "1 week"
        }
    ]
@app.get("/students")
def students():
    return [
        {
            "id": 1,
            "name": "Akhil",
            "course": "Python",
            "city": "Hyderabad"
        },
        {
            "id": 2,
            "name": "Sai",
            "course": "FastAPI",
            "city": "Vijayawada"
        },
        {
            "id": 3,
            "name": "Rahul",
            "course": "SQL",
            "city": "Delhi"
        },
        {
            "id": 4,
            "name": "Priya",
            "course": "Python",
            "city": "Mumbai"
        },
        {
            "id": 5,
            "name": "Anjali",
            "course": "FastAPI",
            "city": "Bengaluru"
        }
    ]
@app.get("/college")
def college():
    return {
        "college_name": "MIET",
        "location": "Jammu",
        "department": "Computer Science",
        "current_module": "FastAPI Basics"
    }
@app.get("/technologies")
def technologies():
    return [
        "Python",
        "FastAPI",
        "JSON",
        "HTTP",
        "REST API"
    ]

@app.get('/courses/{course_id}')
def get_course_by_id(course_id : str):
    return {
        "course_id": course_id,
        "message": "Learning Dynamic URL's"
    }
@app.get('/books/{book_id}/author/{author_id}')
def get_book_by_author(book_id : int,author_id :int):
    return {
        "book_id": book_id,
        "author_id": author_id,
    }
@app.get('/students/{student_id}/courses/{course_id}')
def get_student_course(student_id : int, course_id : int):
    return {
        "student_id": student_id,
        "course_id": course_id
    }