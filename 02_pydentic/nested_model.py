
from enum import Enum
from pydantic import BaseModel

class Gender(str,Enum):
  male = "male"
  female = "female"

class Address(BaseModel):
  city : str
  pin : str

class Student(BaseModel):
  name : str
  gender : Gender
  address : Address

std_address = {"city":"lahore","pin":"2212"}

student_dict = {"name":"ramesh","gender":"male","address":std_address}


s = Student(**student_dict)
print(s.name)
print(s.gender)
print(s.address.city)

temp1 = s.model_dump_json(exclude=["gender"])
temp2 = s.model_dump_json(include=["gender"])
temp3 = s.model_dump(include=["gender"])

print(type(temp1),temp1)
print(type(temp2),temp2)
print(type(temp3),temp3)
