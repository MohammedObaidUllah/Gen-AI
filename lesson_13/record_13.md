# Day 13 — Learning Log

**Date:** 06-12-2026  
**Status:** Completed

## Topics learned
- Prompt-based JSON generation and schema-based structured outputs
- JSON parsing and exception handling
- Pydantic models, type coercion and strict validation
- Optional fields, default values, field constraints and pattern matching
- JSON Schema and Gemini structured output configuration
- Validation error handling and retry mechanisms

## What I understood
- JSON parsing checks syntactic validity, while Pydantic validates fields, types and constraints.
- Schema-based structured outputs constrain response structure but do not guarantee factual accuracy.
- `None` represents unknown skills, while `[]` represents explicitly no skills in our extractor.
- How to integrate a Pydantic schema with Gemini and retry once after parsing or validation failures.

## What I struggled with
- Articulating technical concepts precisely during interviews.
- Combining optional fields with strict validation and field constraints.
- Distinguishing structural correctness from factual accuracy.

## Coding exercises completed
- Prompt-based JSON generation and parsing
- JSON exception handling
- Pydantic field constraints, optional fields and strict validation
- Gemini schema-based structured output integration
- Retry mechanism and edge-case testing

## Mini-project — AI Information Extractor
**Status:** Completed

Built an application that extracts structured personal information from unstructured text using Gemini and Pydantic. Implemented JSON parsing, schema validation and a maximum of two extraction attempts for parsing or validation failures. Edge-case tests passed, as reported after reloading.

## Mock interview score
**9/10**

## What I need to revise
- Schema validation versus factual accuracy
- Pydantic field declaration syntax
- JSON Schema generation using `model_json_schema()`
- Concise, technically precise interview answers
