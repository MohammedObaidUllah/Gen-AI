from calculator import execute_function_calls
from google.genai import types

call_1 = types.FunctionCall(
    name= "add_numbers",
    args = {"a": 25, "b": 17},
    id= "test_call_1"
)
call_2 = types.FunctionCall(
    name= "calculate_percentage",
    args = {"a": 100, "b": 10},
    id= "test_call_2"
)
call_3 = types.FunctionCall(
    name= "divide_numbers",
    args = {"a": 100, "b": 0},
    id= "test_call_3"
)
call_4 = types.FunctionCall(
    name= "add_numbers",
    args = {"a": "hello", "b": 17},
    id= "test_call_4"
)

function_calls = [call_1, call_2, call_3, call_4]

responses = execute_function_calls(function_calls)


for part in responses:
    print(part.function_response.response)


assert len(responses) == 4, "Response count mismatch"

assert responses[0].function_response.response["result"] == 42.0

assert responses[1].function_response.response["error"] == "The requested function is not allowed."

assert responses[2].function_response.response["error"] == "Denominator cannot be zero!"

assert "float_parsing" in responses[3].function_response.response["error"]

assert execute_function_calls([]) == []

print("All tests passed!")