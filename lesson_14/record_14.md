# Daily Learning Log — 08-12-2026

**Lesson 14:** Function Calling, Automated Testing and Multi-Step AI Agents  
**Project:** Gemini Calculator Agent  
**Mock interview score (reported during session):** 8.9/10

## Topics learned

- Function declarations vs. function implementations.
- FunctionCall, FunctionResponse, Part and Content objects.
- Function call IDs and response correlation.
- Function allowlists, Pydantic argument validation and exception handling.
- Local testing with simulated function calls and Python assertions.
- Edge-case testing, including empty inputs and repeated function names.
- Multi-step function calling, conversation history and agent loops.
- Maximum iteration limits and agent safety.
- Parallel vs. sequential function calling.
- Unit testing vs. integration testing.

## What I understood

- The model selects tools and generates arguments; the application validates and executes them.
- Function declarations describe the available tools without exposing their implementation.
- Preserving function names and call IDs allows results to be correlated with requests.
- The SDK serializes structured Part objects for API communication.
- Conversation history preserves the original prompt, model function calls and execution results.
- Function declarations must be supplied with each independent API request in our implementation.
- An agent loop repeatedly processes function calls until no calls remain or the iteration limit is reached.
- Independent operations can be requested together; dependent operations require sequential execution. Our executor itself runs calls one at a time.
- Iteration limits alone do not guarantee safety or correctness.

## What I struggled with

- Initially confusing parallel and sequential function calling when operations depend on earlier results.
- Distinguishing unit testing from integration testing; importing another module does not automatically make a test an integration test.
- Understanding why an empty-list test fails when the return statement is incorrectly placed inside a loop.
- Remembering to reuse the tool configuration on every API request.
- Explaining technical concepts concisely and precisely during mock interviews.

## Coding exercises completed

- [x] Simulated Gemini function calls without contacting the API.
- [x] Verified successful addition, unauthorized functions, division by zero and invalid arguments.
- [x] Implemented five automated assertions; terminal output confirmed all passed.
- [x] Implemented a multi-step agent loop with a maximum of five iterations.
- [x] Maintained conversation history and reused function declarations across requests.
- [x] Verified three successive tool-call rounds using actual Gemini responses.
- [ ] Confirm automated assertions for empty inputs and repeated function names with distinct IDs (discussed, but execution was not shown).

### Verified agent execution

**Prompt:** Add 25 and 17, multiply the result by 3, and then divide the resulting number by 7.

| Iteration | Function | Result |
| --- | --- | ---: |
| 1 | `add_numbers(25, 17)` | 42.0 |
| 2 | `multiply_numbers(42, 3)` | 126.0 |
| 3 | `divide_numbers(126, 7)` | 18.0 |

**Final output:** The final result is 18.

## Mock interview performance

**Session score reported:** 8.9/10.

Strengths: tool-call lifecycle, function declarations, call ID correlation, validation, exception handling and conversation history.

Areas to improve: testing terminology, parallel versus sequential execution, and concise explanations under interview conditions.

## What I need to revise

- Unit tests isolate a unit of behavior; integration tests verify interactions among components and do not necessarily require a live API.
- Pydantic performs validation; `try-except` handles exceptions.
- Practice explaining the complete agent lifecycle in under one minute.
- Review additional agent safeguards: timeouts, tool authorization, resource limits and human approval for sensitive actions.
- Complete the remaining edge-case assertions and rerun the local tests.

## Key takeaway

> The model decides; the application validates and executes.

**Lesson status:** Core Lesson 14 implementation completed and verified. Two additional edge-case assertions remain unconfirmed.
