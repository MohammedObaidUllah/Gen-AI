from multi_tool_agent import execute_function_calls, run_agent
from google.genai import types
from unittest.mock import MagicMock, patch

call = types.FunctionCall(
    name = "get_current_datetime",
    args = {"timezone": "IST"},
    id = "test_call1"
)

print(call.args)
function_calls = [call]
responses = execute_function_calls(function_calls)

for part in responses:
    print(part.function_response)

assert "error" in responses[0].function_response.response
assert "result" not in responses[0].function_response.response
assert responses[0].function_response.id == "test_call1"
print("All tests passed!")


