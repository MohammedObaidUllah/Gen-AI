from google import genai
import os
from dotenv import load_dotenv
import json
from pydantic import BaseModel, Field, ValidationError

class Person(BaseModel):
    name: str
    age: int = Field(ge=0, le=120, strict=True)
    email: str | None = None

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini key not found!")

client = genai.Client(api_key=api_key)


text = input("Enter a person's details: ")

prompt = f"""
Extract the person's name, age and email
from the following text.

Do not invent missing information.

Text:
{text}
"""

success = False
for i in range(3):
    print(f"Attempt {i + 1}/3:")
    response = client.models.generate_content(
        model= "gemini-3.5-flash-lite",
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "response_json_schema": Person.model_json_schema()
        }
    )

    print(response.text)

    try:
        data = json.loads(response.text)
        person = Person.model_validate(data)
        # print(Person.model_json_schema())
    except json.JSONDecodeError:
        print("Invalid JSON, please retry")
    except ValidationError as e:
        print("Schema not matched")
        print("Error: ", e)
    else:
        success = True
        print(type(response.text))
        print(person)
        print(type(data))
        print(person.name)
        print(type(person.age))
        break

if not success:
    print("Unable to obtain valid structured data after three attempts!!")