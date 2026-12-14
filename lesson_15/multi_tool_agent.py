from google import genai
from google.genai import types
from dotenv import load_dotenv
import os
from pydantic import BaseModel, ValidationError, ConfigDict
from datetime import datetime


class NumberArgs(BaseModel):
    a: float
    b: float

class DateTimeArgs(BaseModel):
    model_config = ConfigDict(extra="forbid")

class TextArgs(BaseModel):
    text: str
    model_config = ConfigDict(extra="forbid")

def add_numbers(a: float, b: float) -> float:
    """Add two numbers and return their sum."""
    return float(a + b)

def subtract_numbers(a: float, b: float) -> float:
    """Subtract b from a and return their difference."""
    return float(a - b)

def multiply_numbers(a: float, b: float) -> float:
    """Multiply two numbers and return their product."""
    return float(a * b)

def divide_numbers(a: float, b: float) -> float:
    """Divide a by b and return their quotient."""
    if b == 0:
        raise ZeroDivisionError("Denominator cannot be zero!")
    return float(a / b)

def get_current_datetime():
    """Return current date and time formatted as an ISO string i.e 2026-12-11T17:05:00."""

    current_datetime = datetime.now().astimezone()
    return current_datetime.isoformat()

def count_words(text: str) -> int:
    "Return the number of words in a text."
    return len(text.split())

def count_characters(text: str) -> int:
    "Return the number of characters in a text including spaces and punctuations."
    return len(text)

# print(add_numbers.__name__)
# print(add_numbers.__doc__)
# print(add_numbers.__annotations__)
# print(NumberArgs.model_json_schema())
# print(DateTimeArgs.model_json_schema())

def create_function_declaration(tool):
    func= tool["function"]

    arg_model = tool["schema"]
    declaration = {
        "name": func.__name__,
        "description": func.__doc__,
        "parameters_json_schema": arg_model.model_json_schema()
    }

    return declaration

tool_registry = {
    "add_numbers": {
        "function": add_numbers,
        "schema": NumberArgs
    },
    "subtract_numbers": {
        "function": subtract_numbers,
        "schema": NumberArgs
    },
    "multiply_numbers": {
        "function": multiply_numbers,
        "schema": NumberArgs
    },
    "divide_numbers": {
        "function": divide_numbers,
        "schema": NumberArgs
    },
    "get_current_datetime": {
        "function": get_current_datetime,
        "schema": DateTimeArgs
    },
    "count_words": {
        "function": count_words,
        "schema": TextArgs
    },
    "count_characters":{
        "function": count_characters,
        "schema": TextArgs
    }
}

function_declarations = [create_function_declaration(tool) for tool in tool_registry.values()]


def execute_function_calls(function_calls):
    function_responses = []
    for function_call in function_calls:
        if function_call.name in tool_registry:
            try:
                args = tool_registry[function_call.name]["schema"].model_validate(
                    function_call.args if function_call.args is not None else {}
                )
                result = tool_registry[function_call.name]["function"](
                    **args.model_dump()
                )
                response_data = {"result": result}

            except ValidationError as e:
                response_data = {"error": str(e)}
            except ZeroDivisionError as e:
                response_data = {"error": str(e)}
        else:
            response_data = {"error": "The requested function is not allowed."}

        tool_result = types.FunctionResponse(
            name = function_call.name,
            id = function_call.id,
            response = response_data
        )

        result_part = types.Part(
            function_response= tool_result 
        )

        function_responses.append(result_part)

    return function_responses


def run_agent(client, prompt):
    conversation_history = [types.Content(
        role="user",
        parts = [types.Part.from_text(text=prompt)]
    )]

    config = {
        "tools": [
            {
                "function_declarations": function_declarations
            }
        ]
    }

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=conversation_history,
        config = config
    )

    MAX_ITERATION = 5
    MAX_TOOL_CALLS = 10
    iteration = 0
    cumm_tool_call_counter = 0
    
    while response.function_calls and iteration < MAX_ITERATION :
        print(response.function_calls)
        total_tool_calls = len(response.function_calls)
        print(f"Iteration {iteration + 1}")
        if (cumm_tool_call_counter + total_tool_calls) <= MAX_TOOL_CALLS:
            function_responses = execute_function_calls(response.function_calls)
            cumm_tool_call_counter += total_tool_calls
            # print(response.candidates)
            conversation_history.append(response.candidates[0].content)
            conversation_history.append(types.Content(
                role="user",
                parts = function_responses
            ))
            # print(f"Conversation History: {conversation_history}")
            response = client.models.generate_content(
                model= "gemini-3.5-flash-lite",
                contents = conversation_history,
                config = config
            )

            for part in function_responses:
                print(part.function_response.response)
            iteration += 1
        else:
            return {
                "status": "error",
                "error": "Maximum tool calls limit reached."
            }
    
    if response.function_calls:
        return {
            "status": "error",
            "error": "Maximum iteration limit reached."
        }

    return {
        "status": "success",
        "result": response.text
    }




if __name__ == "__main__":
    load_dotenv()

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini key not found!")

    client = genai.Client(api_key=api_key)
    prompt = input("Enter your question: ")
    result = run_agent(client, prompt)
    print(result)

    


