import json
from pathlib import Path

from checker import check_groundedness


def test_example_files():
    examples = Path(__file__).resolve().parent.parent / "examples"
    for filename in ("supported.json", "unsupported.json", "mixed.json"):
        path = examples / filename
        data = json.loads(path.read_text(encoding="utf-8"))
        actual = check_groundedness(data["reference"], data["answer"])
        assert actual == data["expected_results"], filename


def test_changed_number():
    results = check_groundedness("It costs 50.", "It costs 60.")
    assert results[0]["verdict"] == "UNSUPPORTED"


def test_negation():
    results = check_groundedness("Delivery is free.", "Delivery is not free.")
    assert results[0]["verdict"] == "UNSUPPORTED"
