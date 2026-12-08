from google import genai
from google.genai import types
from dotenv import load_dotenv
import os
from pydantic import BaseModel, ValidationError



class NumberArgs(BaseModel):
    a: float
    b: float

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

# add_numbers_declaration = {
#     "name": "add_numbers",
#     "description": "Add two numbers and return their sum.",
#     "parameters": {
#         "type": "object",
#         "properties": {
#             "a": {
#                 "type": "number"
#             },
#             "b": {
#                 "type": "number"
#             }
#         },
#         "required": ["a", "b"]
#     }
# } 

# print(add_numbers.__name__)
# print(add_numbers.__doc__)
# print(add_numbers.__annotations__)
# print(NumberArgs.model_json_schema())

def create_function_declaration(func, arg_model):
    declaration = {
        "name": func.__name__,
        "description": func.__doc__,
        "parameters": arg_model.model_json_schema()
    }

    return declaration

# add_declaration = create_function_declaration(add_numbers, NumberArgs)
# print(add_declaration)

allowed_functions = {
    "add_numbers": add_numbers,
    "subtract_numbers": subtract_numbers,
    "multiply_numbers": multiply_numbers,
    "divide_numbers": divide_numbers
}

# function_declarations = []

# for func in allowed_functions.values():
#     declaration = create_function_declaration(func, NumberArgs)
#     function_declarations.append(declaration)

function_declarations = [create_function_declaration(func, NumberArgs) for func in allowed_functions.values()]




# function_call = response.function_calls[0]

# print(function_call.name)
# print(function_call.args)

def execute_function_calls(function_calls):
    function_responses = []
    for function_call in function_calls:
        if function_call.name in allowed_functions:
            try:
                args = NumberArgs.model_validate(
                    function_call.args
                )
                result = allowed_functions[function_call.name](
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





if __name__ == "__main__":
    load_dotenv()

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini key not found!")

    client = genai.Client(api_key=api_key)
    max_iterations = 5
    iteration = 0
    prompt = input("Enter your question: ")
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
    
    while response.function_calls and iteration < max_iterations :
        print(response.function_calls)
        print(f"Iteration {iteration + 1}")
        function_responses = execute_function_calls(response.function_calls)
        conversation_history.append(response.candidates[0].content)
        conversation_history.append(types.Content(
            role="user",
            parts = function_responses
        ))
        response = client.models.generate_content(
            model= "gemini-3.5-flash-lite",
            contents = conversation_history,
            config = config
        )

        print(function_responses[0].function_response.response["result"])
        iteration += 1
    
    if response.function_calls:
        print("Function calls reached the maximum iteration limit")
    else:
        print(response.text)

    


