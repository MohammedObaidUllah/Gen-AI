from multi_tool_agent import execute_function_calls, run_agent
from google.genai import types
from unittest.mock import MagicMock, patch


mock_client = MagicMock()
first_response = MagicMock()
second_response = MagicMock()

first_response.function_calls = [
    types.FunctionCall(
        name="get_current_datetime",
        args={},
        id="test_call1"
    )
]

second_response.function_calls = []
second_response.text = "Okay"

mock_client.models.generate_content.side_effect = [first_response, second_response]

with patch("multi_tool_agent.execute_function_calls") as mock_executor:
    mock_executor.return_value = [
        types.Part.from_function_response(
            name="get_current_datetime",
            response={"result":"ok"}
        ),

    ]
    result = run_agent(mock_client, "what is the time right now?")

print(result)
print(mock_client.models.generate_content.call_count)


assert result["status"] == "success"
assert result["result"] == "Okay"
assert mock_client.models.generate_content.call_count == 2
assert mock_executor.call_count == 1
print("All tests passed!")