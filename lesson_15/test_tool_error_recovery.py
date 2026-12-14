from multi_tool_agent import execute_function_calls, run_agent
from google.genai import types
from unittest.mock import MagicMock, patch


mock_client = MagicMock()
first_response = MagicMock()
second_response = MagicMock()

first_response.function_calls = [
    types.FunctionCall(
        name="divide_numbers",
        args={"a": 10, "b": 0},
        id="test_call1"
    )
]

second_response.function_calls = []
second_response.text = "Division by zero is undefined."

mock_client.models.generate_content.side_effect = [first_response, second_response]

with patch("multi_tool_agent.execute_function_calls") as mock_executor:
    mock_executor.return_value = [
        types.Part.from_function_response(
            name="divide_numbers",
            response={"error":"Denominator cannot be zero!"}
        ),

    ]
    result = run_agent(mock_client, "divide 10 by 0")

print(result)
print(mock_client.models.generate_content.call_count)


assert result["status"] == "success"
assert result["result"] == "Division by zero is undefined."
assert mock_client.models.generate_content.call_count == 2
assert mock_executor.call_count == 1
print("All tests passed!")