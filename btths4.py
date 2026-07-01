from fastapi import FastAPI, HTTPException, status

app = FastAPI(title="Course Management API")

courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]

@app.get("/courses")
def get_all_courses():
    return {
        "message": "Lấy danh sách khóa học thành công",
        "data": courses
    }

@app.get("/courses/search")
def search_courses(mode: str | None = None, category: str | None = None):
    filtered_courses = []
    
    for course in courses:
        is_match = True
        

        if mode is not None and course["mode"] != mode:
            is_match = False
            
        if category is not None and course["category"] != category:
            is_match = False
            
        if is_match:
            matched_course = {
                "id": course["id"],
                "name": course["name"],
                "category": course["category"],
                "price": course["price"],
                "mode": course["mode"]
            }
            filtered_courses.append(matched_course)
            
    return {
        "message": "Lọc danh sách khóa học thành công",
        "data": filtered_courses
    }


@app.get("/courses/{course_id}")
def get_course_detail(course_id: int):
    
    for course in courses:
        if course["id"] == course_id:
            found_course = {
                "id": course["id"],
                "name": course["name"],
                "category": course["category"],
                "price": course["price"],
                "mode": course["mode"]
            }
            return {
                "message": "Tìm thấy khóa học",
                "data": found_course
            }
            
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Không tìm thấy khóa học"
    ) 