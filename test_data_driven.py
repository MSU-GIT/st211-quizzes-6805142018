import json
from pathlib import Path

import pytest


def load_cases():
    data_file = Path(__file__).with_name("test_cases.json")
    with data_file.open(encoding="utf-8") as file:
        data = json.load(file)
    return [(case["input"], case["expected"]) for case in data]


@pytest.mark.parametrize("text,expected", load_cases())
def test_uppercase(text, expected):
    assert text.upper() == expected
