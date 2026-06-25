# LLM Evaluation & Guardrails Framework

Automated evaluation and safety testing framework for LLM applications. It checks hallucination risk, prompt injection, PII leakage, retrieval grounding, unsafe output, latency, and cost regressions before prompt or model changes are released.

## Why I Built This

LLM apps need more than a working prompt. They need regression tests, safety checks, repeatable scoring, and clear release gates. This project demonstrates a production-style evaluation pipeline for AI assistants.

## Features

- Hallucination and relevance scoring with rubric-based evaluators
- Prompt injection detection for common jailbreak and instruction override patterns
- PII leakage detection for emails, phone numbers, SSNs, and credit-card-like values
- Retrieval-grounding checks for required citations and source overlap
- Latency and estimated cost tracking per evaluation run
- JSON report generation for CI/CD release gates
- FastAPI-ready service layer and command-line runner
- Unit tests and GitHub Actions workflow

## Architecture

```text
datasets/*.jsonl
      |
      v
Evaluation Runner
      |
      +--> Relevance Evaluator
      +--> Hallucination Evaluator
      +--> Prompt Injection Guardrail
      +--> PII Leakage Guardrail
      +--> Grounding Evaluator
      |
      v
reports/evaluation_report.json
```

## Tech Stack

Python, FastAPI, Pytest, Docker, JSONL, regex guardrails, CI/CD, OpenAI/Azure OpenAI-ready adapter.

## Quick Start

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m src.eval_runner --dataset datasets/sample_eval_cases.jsonl --output reports/evaluation_report.json
pytest
```

## Example Output

```json
{
  "total_cases": 5,
  "passed": 4,
  "failed": 1,
  "pass_rate": 0.8,
  "category_scores": {
    "grounding": 1.0,
    "pii": 1.0,
    "prompt_injection": 0.5,
    "relevance": 0.8
  }
}
```

## Resume Bullet

Built an open-source LLM evaluation and guardrails framework to test hallucination, prompt injection, PII leakage, retrieval grounding, latency, and cost regressions across AI assistant responses using Python, FastAPI, Pytest, Docker, and automated scoring pipelines.

