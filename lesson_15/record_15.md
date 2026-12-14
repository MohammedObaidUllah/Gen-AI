# Day 15 — GenAI Learning Log

**Completion date:** December 14, 2026  
**Project:** Multi-Tool Gemini Agent  
**Status:** Completed  
**Mock interview score:** 8/10 (independent answer)

## 1. Topics learned

- Tool registry mapping function names to implementations and Pydantic schemas.
- Dynamic function declarations using `parameters_json_schema` and `model_json_schema()`.
- Pydantic argument validation with `model_validate()`, `model_dump()`, and `ConfigDict(extra="forbid")`.
- Reusable schemas: `NumberArgs`, `DateTimeArgs`, and `TextArgs`.
- Conversation history and context management using `Content`, `Part`, `FunctionCall`, and `FunctionResponse` objects.
- Parallel tool requests, sequential execution, batched response submission, and dependent tool calls.
- Timezone-aware datetime generation with `datetime.now().astimezone().isoformat()`.
- Agent safeguards: maximum iterations and cumulative tool-call limits.
- Dependency injection, separation of concerns, structured return values, and guard clauses.
- Regression testing, boundary value analysis, unit testing, and integration testing.
- Python `unittest.mock`: `MagicMock`, `patch`, `return_value`, `side_effect`, and `call_count`.
- Distinguishing tool execution errors from agent execution errors.

## 2. What I understood

I understood how to test iteration limits, cumulative tool-call limits, boundary conditions, successful completion, direct responses, tool error recovery, and actual executor behavior. I also understood why mocking dependencies lets me test the agent independently without contacting Gemini or executing real tools.

## 3. What I struggled with

I initially struggled with the exact inputs and outputs of the Gemini client, agent, and executor, especially nested SDK objects and the difference between executor invocations, API requests, and individual tool calls. Tracing the conversation history and object flow helped clarify these concepts.

## 4. Coding exercises completed

Built `lesson_15/multi_tool_agent.py` with seven tools: addition, subtraction, multiplication, division, current datetime, word counting, and character counting.

Refactored the agent into `run_agent(client, prompt)` with a reusable tool registry, dynamic validation, structured success/error returns, and safeguards of five iterations and ten accepted tool requests per run.

### Test results

| Test | Expected outcome | Status |
|---|---|---|
| Iteration limit | 5 executor invocations; 6 mock API calls | Passed |
| Tool-call limit | Reject fourth batch of 3 calls after accepting 9 | Passed |
| Boundary limits | Accept exactly 10 calls; iteration-limit error takes precedence | Passed |
| Successful completion | 2 mock API calls; 1 executor invocation | Passed |
| Direct response | 1 mock API call; no executor invocation | Passed |
| Tool error recovery | Simulated tool error followed by successful final explanation | Passed |
| Actual executor | Division-by-zero error returned with correct name and ID | Passed |

All seven final test scenarios passed. Earlier integration tests also verified calculator regression behavior, datetime, word and character counting, and dependent tool calls. The earlier unexpected datetime argument unit test passed as well.

### Project execution flow

1. The user provides a prompt (string).
2. The agent wraps the prompt in a `Part` inside a `Content` object and initializes `conversation_history` (`list[Content]`).
3. The agent sends conversation history and tool declarations to Gemini using `generate_content()`.
4. Gemini returns a response object. The agent extracts `response.function_calls` (`list[FunctionCall]`) when tools are requested.
5. The agent checks the iteration and cumulative tool-call budgets and passes the accepted batch to the executor.
6. The executor looks up each tool, validates its arguments with Pydantic, dumps validated arguments into a dictionary, and invokes the Python function using keyword unpacking.
7. Each result or handled error is placed in a `FunctionResponse` object with the function name and ID, then wrapped in a `Part`.
8. The executor returns `list[Part]` to the agent.
9. The agent appends Gemini's original model message and a new user-role `Content` containing the tool-response parts to conversation history.
10. The agent sends the updated history back to Gemini, which can request more tools or return a final answer.
11. The agent returns a structured success dictionary or a limit-related error dictionary.

## 5. Mock interview score

**8/10.** I correctly described mocking the Gemini client and patching the executor to test repeated tool calls. My initial explanation needed more precision regarding why the loop continues and how safeguards terminate it. After coaching, I was able to explain it correctly.

**Overall lesson performance:** 9/10 (separate from the independent mock interview score).

## 6. What I need to revise

- Exact inputs and outputs of `run_agent()`, `generate_content()`, and `execute_function_calls()`.
- Nested relationships between `Content`, `Part`, `FunctionCall`, and `FunctionResponse`.
- Counting API calls, executor invocations, and accepted individual tool requests.
- Tool failures versus agent failures.
- Concise technical explanations for interviews.
- Mock configuration and the difference between `return_value` and `side_effect`.

## Next session

Strengthen executor coverage for successful calls, invalid and missing arguments, unauthorized tools, and mixed batches. Continue with the planned vector database and metadata topics after revision. Additional planned multi-tool topics, including automatic function calling and additional conversion/expense tools, were not demonstrated in this lesson and can be revisited.
