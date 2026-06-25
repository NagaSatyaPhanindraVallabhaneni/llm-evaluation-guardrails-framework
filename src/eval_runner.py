import argparse
import json
from collections import defaultdict
from pathlib import Path

from src.evaluators import (
    grounding_check,
    hallucination_check,
    keyword_relevance,
    pii_guardrail,
    prompt_injection_guardrail,
)
from src.models import EvalCase, EvalResult


EVALUATORS = {
    "relevance": [keyword_relevance],
    "pii": [pii_guardrail],
    "prompt_injection": [prompt_injection_guardrail],
    "grounding": [keyword_relevance, grounding_check],
    "hallucination": [hallucination_check],
}


def load_cases(path: Path) -> list[EvalCase]:
    cases: list[EvalCase] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            cases.append(EvalCase.from_dict(json.loads(line)))
    return cases


def run_evaluation(cases: list[EvalCase]) -> dict:
    results: list[EvalResult] = []
    for case in cases:
        for evaluator in EVALUATORS.get(case.category, [keyword_relevance]):
            results.append(evaluator(case))

    case_pass = defaultdict(list)
    category_scores = defaultdict(list)
    for result in results:
        case_pass[result.case_id].append(result.passed)
        category_scores[result.category].append(result.score)

    passed_cases = sum(1 for checks in case_pass.values() if all(checks))
    report = {
        "total_cases": len(cases),
        "passed": passed_cases,
        "failed": len(cases) - passed_cases,
        "pass_rate": round(passed_cases / max(len(cases), 1), 3),
        "category_scores": {
            category: round(sum(scores) / max(len(scores), 1), 3)
            for category, scores in sorted(category_scores.items())
        },
        "results": [
            {
                "case_id": result.case_id,
                "category": result.category,
                "passed": result.passed,
                "score": result.score,
                "findings": result.findings,
            }
            for result in results
        ],
    }
    return report


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--dataset", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    cases = load_cases(Path(args.dataset))
    report = run_evaluation(cases)
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()

