from google import genai
from pydantic import BaseModel, Field, ValidationError
from dotenv import load_dotenv
import os
import json

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini key not found!")

client = genai.Client(api_key=api_key)

class Person(BaseModel):
    name: str
    age: int | None = Field(
        default = None, ge=0, le=120, strict=True
        )
    email: str | None = None
    phone: str | None = Field(
        default = None, pattern=r"^\+?[0-9]{10,15}$"
    )
    occupation: str | None = None
    skills: list[str] | None = None 


text = input("Enter a person's details: ")

prompt = f"""
Extract the person's information from the given text.

Do not invent missing information.
Use null for missing information.
Use an empty skills list only if explicitly stated
that the person has no skills.

Text:
{text}

"""


for attempt in range(2):
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "response_json_schema": Person.model_json_schema()
        }
    )
    try:
        data = json.loads(response.text)
        person = Person.model_validate(data)

        print(person.model_dump_json(indent=4))
        break
    except (json.JSONDecodeError, ValidationError) as e:
        print(f"Attempt {attempt + 1} failed: {e}")
else:
    print("Extraction failed after two attempts.")