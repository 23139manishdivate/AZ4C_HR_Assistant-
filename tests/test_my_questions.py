"""The assignment's own question set, with expected facts from the generated handbook."""
from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

from assistant import answer

CASES = json.loads(Path(__file__).with_name("my_questions.json").read_text(encoding="utf-8"))


def simple(text: str) -> str:
    """Normalize currency and thousands separators for fact checks."""
    text = str(text).lower().replace("₹", " ")
    return " ".join(re.sub(r"(?<=\d),(?=\d)", "", text).split())


@pytest.mark.parametrize("case", CASES, ids=lambda item: item["question"][:48])
def test_own_question(case):
    result = answer(case["question"])
    assert set(result) == {"answer", "section"}
    normalized = simple(result["answer"])
    if case["section"] is None:
        assert result["section"] is None
        assert "ask hr" in normalized
        return

    match = re.search(r"\b(\d+\.\d+)\b", str(result["section"] or ""))
    assert match and match.group(1) == case["section"]
    for expected in case["must_include"]:
        assert simple(expected) in normalized, f"missing {expected!r} from {result['answer']!r}"
    for alternatives in case.get("must_include_any", []):
        assert any(simple(expected) in normalized for expected in alternatives), (
            f"expected one of {alternatives!r} in {result['answer']!r}"
        )
