<div align="center">


# LLM Evaluation & Guardrails Framework


### Automated evaluation and safety testing for LLM applications — catch hallucinations, prompt injections, and PII leaks *before* a prompt or model change ships.


[![CI](https://github.com/NagaSatyaPhanindraVallabhaneni/llm-evaluation-guardrails-framework/actions/workflows/tests.yml/badge.svg)](https://github.com/NagaSatyaPhanindraVallabhaneni/llm-evaluation-guardrails-framework/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/python-3.12-blue)


**LLM apps need more than a working prompt. They need regression tests, safety checks, repeatable scoring, and clear release gates. This project is a production-style evaluation pipeline: run a dataset of eval cases through rubric-based evaluators and guardrails, get a JSON report with per-category scores, and gate your CI/CD on it.**


</div>


## Why this exists

Prompts and models change constantly, and behavior regresses silently. This framework answers the questions every team shipping an AI assistant eventually asks: *did the new prompt make answers worse? does it leak PII? can it be jailbroken? is the grounding still there — and how much did the run cost?* It checks hallucination risk, prompt injection, PII leakage, retrieval grounding, unsafe output, latency, and cost regressions before changes are released.


## Features

- **Hallucination & relevance scoring** with rubric-based evaluators.
- **Prompt-injection detection** for common jailbreak and instruction-override patterns.
- **PII-leakage detection** for emails, phone numbers, SSNs, and credit-card-like values.
- **Retrieval-grounding checks** for required citations and source overlap.
- **Latency & estimated cost tracking** per evaluation run.
- **JSON report generation** built for CI/CD release gates.
- **FastAPI service layer + command-line runner** (`src/api.py`, `src/eval_runner.py`).
- **Dockerized**; OpenAI/Azure-ready adapter configured via `.env.example`.
- **Unit tests + GitHub Actions** workflow.


## Architecture

```
src/
├── eval_runner.py   CLI: python -m src.eval_runner --dataset ... --output ...
├── evaluators.py    Relevance & hallucination scoring
├── guardrails.py    Prompt-injection & PII-leakage detectors
├── models.py        Shared data models
└── api.py           FastAPI service layer
```

```
datasets/*.jsonl
      │
      ▼
Evaluation Runner
      │
      ├── Relevance Evaluator
      ├── Hallucination Evaluator
      ├── Prompt Injection Guardrail
      ├── PII Leakage Guardrail
      └── Grounding Evaluator
      │
      ▼
reports/evaluation_report.json
```


## Quick start

```bash
python -m venv .venv
# macOS / Linux:
source .venv/bin/activate
# Windows:
# .venv\Scripts\activate
pip install -r requirements.txt
python -m src.eval_runner --dataset datasets/sample_eval_cases.jsonl --output reports/evaluation_report.json
pytest
```


## Example output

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


## Testing

```bash
pytest
```

Unit tests cover the evaluators, guardrails, and runner. CI runs the full suite on every push to `main` (Python 3.12) — see the green badge at the top.


## Tech stack

Python · FastAPI · pytest · Docker · JSONL datasets · regex-based guardrails · GitHub Actions


## About the author

Built by [Naga Satya Phanindra Vallabhaneni](https://www.linkedin.com/in/naga-vallabhaneni-394822438/) — backend & AI engineer focused on LLM evaluation, guardrails, and agentic systems.


## Resume bullet

Built an open-source LLM evaluation and guardrails framework to test hallucination, prompt injection, PII leakage, retrieval grounding, latency, and cost regressions across AI assistant responses — Python, FastAPI, pytest, Docker, and automated scoring pipelines with JSON reports for CI/CD release gates.
