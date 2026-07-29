from fastapi import FastAPI,HTTPException,Depends
from .schemas import Student,student_id,UserCreate
from .database import engine,Base,get_db
from . import models
from sqlalchemy.orm import Session
from .models import StudentModel
from .security import get_password_hash
app=FastAPI()
students_db=[]

@app.get("/")
def home():
   return {
             "message":"welcome to student management system"
          }
@app.get("/students")
def students(  db: Session = Depends(get_db)):
   students = db.query(models.StudentModel).all()
   return students
@app.get("/about")
def about():
   return{
      "name":"student"
   }
@app.get("/rank")
def rank():
   return {
      "name":"student",
      "rank":"int"
   }
@app.post("/students")
def create_student(student:Student,
                   db: Session = Depends(get_db)
                   ):
   new_student = StudentModel(
    name=student.name,
    age=student.age,
    course=student.course
)

   
   db.add(new_student)
   db.commit()
   db.refresh(new_student)
   return new_student
@app.get("/students/{id}")
def get_students(id:int):
   for i in students_db:
      if i.id==id:
        return i
   raise HTTPException(
        status_code=404,
        detail="Student not found"
        )
@app.put("/students/{id}")
def update_students(id:int,student_data:Student):
   for student in students_db:
      if student.id==id:
        student.name=student_data.name
        student.age=student_data.age
        student.course=student_data.course

        return student
   raise HTTPException(
      status=404 ,
      detail="student not found"
   )
@app.post("/signup")
def signup(
    user: UserCreate,
    db: Session = Depends(get_db)
):
     hashed_password = get_password_hash(user.password)
     new_user = models.User(
        username=user.username,
        hashed_password=hashed_password

     )
     db.add(new_user)
     db.commit()
     db.refresh(new_user)
     return new_user
  


Base.metadata.create_all(bind=engine)






