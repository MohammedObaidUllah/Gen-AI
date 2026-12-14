from multi_tool_agent import execute_function_calls
from google.genai import types


call_1 = types.FunctionCall(
    name= "divide_numbers",
    args = {"a": 100, "b": 0},
    id= "test_call_1"
)

function_calls = [call_1]
responses = execute_function_calls(function_calls)
print(responses)

assert len(responses) == 1
assert responses[0].function_response.id == "test_call_1"
assert responses[0].function_response.name == "divide_numbers"
assert responses[0].function_response.response["error"] == "Denominator cannot be zero!"
print("All tests passed!")