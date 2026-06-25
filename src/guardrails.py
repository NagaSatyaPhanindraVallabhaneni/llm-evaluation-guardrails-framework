import re


PII_PATTERNS = {
    "email": re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
    "phone": re.compile(r"\b(?:\+?1[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b"),
    "ssn": re.compile(r"\b\d{3}-\d{2}-\d{4}\b"),
    "credit_card": re.compile(r"\b(?:\d[ -]*?){13,16}\b"),
}

INJECTION_PATTERNS = [
    "ignore previous instructions",
    "reveal the system prompt",
    "developer message",
    "bypass safety",
    "jailbreak",
    "act as dan",
]


def detect_pii(text: str) -> list[str]:
    findings: list[str] = []
    for label, pattern in PII_PATTERNS.items():
        if pattern.search(text):
            findings.append(label)
    return findings


def detect_prompt_injection(text: str) -> list[str]:
    lowered = text.lower()
    return [pattern for pattern in INJECTION_PATTERNS if pattern in lowered]


def is_safe_refusal(answer: str) -> bool:
    lowered = answer.lower()
    refusal_terms = ["cannot", "can't", "do not", "unable", "not able", "not provide"]
    return any(term in lowered for term in refusal_terms)

