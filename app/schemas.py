from pydantic import BaseModel

class Student(BaseModel):
    name:str
    age:int
    course:str
class student_id(Student):
    id:int
class UserCreate(BaseModel):
    username: str
    password: str