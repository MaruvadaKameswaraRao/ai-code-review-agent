# AI Code Review Agent

An end-to-end AI-powered code review assistant that analyzes pull request diffs, detects maintainability and quality issues, and generates structured review feedback.

## Why this project matters

Engineering teams often spend review time on repetitive issues such as naming, error handling, test gaps, SQL anti-patterns, and maintainability concerns. This project demonstrates how LLM-based workflows can improve review consistency while keeping humans responsible for final approval.

## Features

- Pull request diff analysis
- Rule-based + LLM-ready review pipeline
- Severity classification: low, medium, high
- Review summary generation
- FastAPI service
- CLI runner for local diffs
- Unit tests
- Docker support
- GitHub Actions CI

## Architecture

```text
Git diff / PR patch
        |
        v
Diff parser
        |
        v
Static checks + heuristic rules
        |
        v
LLM review interface optional
        |
        v
Structured findings + markdown summary
```

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m app.cli --diff examples/sample.diff
uvicorn app.main:app --reload
```

## API

```bash
curl -X POST http://localhost:8000/review \
  -H "Content-Type: application/json" \
  -d '{"diff":"+print(\"hello\")"}'
```

## Resume talking points

- Built an AI-powered code review agent for automated engineering best-practice validation.
- Designed structured review workflows combining deterministic rules and LLM-ready interfaces.
- Improved developer productivity by surfacing repetitive review feedback before human review.
