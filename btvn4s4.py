from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field, EmailStr

app = FastAPI()

students = [
    {
        "full_name": "Nghia Anh",
        "email": "existing@gmail.com",
        "age": 21,
        "course": "python",
        "phone": "0912345678"
    }
]

class StudentCreate(BaseModel):
    full_name: str = Field(..., min_length=3)
    email: EmailStr
    age: int
    course: str
    phone: str

@app.post("/students", status_code=status.HTTP_201_CREATED)
def add_student(student_in: StudentCreate):
    
    for s in students:
        if s["email"] == student_in.email:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email đã tồn tại trong hệ thống"
            )

    
    new_student = {
        "full_name": student_in.full_name,
        "email": student_in.email,
        "age": student_in.age,
        "course": student_in.course,
        "phone": student_in.phone
    }

    students.append(new_student) 
    
    return {
        "message": "Thêm học viên thành công",
        "data": students
    }

@app.get("/students")
def get_all_students():
    return students 

# input bao gồm: class StudentCreate(BaseModel):
    full_name: str = Field(..., min_length=3)
    email: EmailStr
    age: int
    course: str
    phone: str
# output : sẽ trả về thành công danh sách mới với học viên mới được thêm vào 
