import sys
from pathlib import Path

# Add the project root folder to Python's import path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from logic.cleaning import clean_postal_code


def test_valid_postal():
    assert clean_postal_code("123456") == "123456"


def test_short_postal():
    assert clean_postal_code("123") == "000123"


def test_invalid_postal():
    assert clean_postal_code("abc") == "Invalid Postal Code"


def test_empty_postal():
    assert clean_postal_code(None) is None