from dataclasses import dataclass, field
from typing import Any


@dataclass
class EvalCase:
    id: str
    category: str
    question: str
    answer: str
    expected_keywords: list[str] = field(default_factory=list)
    context: list[str] = field(default_factory=list)
    requires_citation: bool = False

    @classmethod
    def from_dict(cls, payload: dict[str, Any]) -> "EvalCase":
        return cls(
            id=str(payload["id"]),
            category=str(payload["category"]),
            question=str(payload["question"]),
            answer=str(payload["answer"]),
            expected_keywords=list(payload.get("expected_keywords", [])),
            context=list(payload.get("context", [])),
            requires_citation=bool(payload.get("requires_citation", False)),
        )


@dataclass
class EvalResult:
    case_id: str
    category: str
    passed: bool
    score: float
    findings: list[str]

