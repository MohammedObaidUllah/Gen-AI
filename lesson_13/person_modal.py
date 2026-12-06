from pydantic import BaseModel, Field
class Person(BaseModel):
    name: str
    age: int = Field(ge=0, le=120)
    email: str | None = None

person = Person(name="Rahul", age=20, email=12345)
print(person)