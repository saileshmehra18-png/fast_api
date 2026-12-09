# Lecture 6.1 - Why Pydantic?  dict body (no validation) vs BaseModel
from typing import Any,List,Dict,Optional
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, EmailStr,Field,field_validator, model_validator

app = FastAPI()

products = {
    1001: {"name": "Wireless Mouse", "price": 18.99, "stock": 42},
    1002: {"name": "Mechanical Keyboard", "price": 64.99, "stock": 18},
}


# A schema = a class that inherits BaseModel + typed class variables
class Product(BaseModel):
    name: str
    price: float
    stock: int

def get_or_404(id: int) -> dict[str, Any]:
    if id not in products:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product with the given ID was not found!",
        )
    return products[id]

@app.get('/')
def get_product(id: int) -> dict[str, Any]:
  return get_or_404(id)

# BEFORE: plain dict body -> "price": "cheap" is accepted, nothing validated
@app.post("/product/unsafe")
def create_product_unsafe(data: dict[str, Any]) -> dict[str, int]:
    new_id = max(products.keys()) + 1
    products[new_id] = data
    return {"id": new_id}


# AFTER: Pydantic model -> FastAPI validates every field's type for us
@app.post("/product")
def create_product(product: Product) ->dict[str, int]:
    if product.price <= 0:                      # dot access, like any object
        raise HTTPException(
            status_code=status.HTTP_406_NOT_ACCEPTABLE,
            detail="Product price must be greater than zero.",
        )

    new_id = max(products.keys()) + 1
    products[new_id] = {
        "name": product.name,
        "price": product.price,
        "stock": product.stock,
    }
    return {"id": new_id}

class Student(BaseModel):
    name: str = Field(max_length=20)
    age:int = Field(gt=0,lt=100,description="age should be in between 0 and 100",strict=True)
    cgpa:float
    email:EmailStr
    hostel:bool
    interest:List[str]
    contact_detail:Optional[Dict[str,str]] = None

    @field_validator('email')
    @classmethod
    def email_validator(cls,value):
      if not str(value).endswith(".edu"):
        raise ValueError("email must be in .edu domain")
      return value

    @field_validator('age',mode='before') #here before means evaluvate our process before the pydantic system process for chekcing errors
    @classmethod
    def age_validator(cls,value):
       if 0< value <100:
          return value
       else:
          raise ValueError

    @model_validator(mode='after') #in model validator we must pass a mode but in rest default is after and we can always change it
    @classmethod
    def validate_emergency_contact(cls,model):
       if model.age>20 and model.contact_detail is None:
          raise ValueError("student must have a emergency no.")
       else:
          return model


student_info = {
    "name":"ramesh",
    "age":99,  #pydantic auto converts it from str to int #now bcz we initialised strict = True so it can't covert string to int anymore.
    "cgpa":3.9,
    "email":"student@uni.edu",
    "hostel":False,
    "interest":["coding","reading"]

}

std= Student(**student_info)

def insert_student(student:Student):
    print(student.name)
    print(student.age)
    print(student.cgpa)
    print(student.contact_detail)
insert_student(std)
