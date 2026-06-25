from fastapi import FastAPI

from src.eval_runner import run_evaluation
from src.models import EvalCase

app = FastAPI(title="LLM Evaluation & Guardrails Framework")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/evaluate")
def evaluate(cases: list[dict]) -> dict:
    parsed_cases = [EvalCase.from_dict(case) for case in cases]
    return run_evaluation(parsed_cases)

