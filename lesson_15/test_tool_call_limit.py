from multi_tool_agent import execute_function_calls, run_agent
from google.genai import types
from unittest.mock import MagicMock, patch


mock_client = MagicMock()
mock_response = MagicMock()
mock_response.function_calls = [
    types.FunctionCall(
        name="get_current_datetime",
        args={},
        id="test_call1"
    ),
    types.FunctionCall(
        name="get_current_datetime",
        args={},
        id="test_call2"
    ),
    types.FunctionCall(
        name="get_current_datetime",
        args={},
        id="test_call3"
    )
]

mock_client.models.generate_content.return_value = mock_response

with patch("multi_tool_agent.execute_function_calls") as mock_executor:
    mock_executor.return_value = [
        types.Part.from_function_response(
            name="get_current_datetime",
            response={"result":"ok"}
        ),
        types.Part.from_function_response(
            name="get_current_datetime",
            response={"result":"ok"}
        ),
        types.Part.from_function_response(
            name="get_current_datetime",
            response={"result":"ok"}
        )
    ]
    result = run_agent(mock_client, "what is the time right now?")

print(result)
print(mock_client.models.generate_content.call_count)


assert result["status"] == "error"
assert result["error"] == "Maximum tool calls limit reached."
assert mock_client.models.generate_content.call_count == 4
assert mock_executor.call_count == 3
print("All tests passed!")