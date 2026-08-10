"""Add at least four focused student-authored tests below."""

import pytest
from src.lab01 import classify_score, format_student_record

def test_typical_valid_score():
    """Test a standard, non-boundary score."""
    assert classify_score(85) == "green"
    assert format_student_record("Alice", 85) == "Alice | 85 | green"

def test_boundary_59_60_passing():
    """Test exactly on the 60 side of the 59/60 boundary."""
    assert classify_score(60) == "amber"
    assert format_student_record("Bob", 60) == "Bob | 60 | amber"

def test_boundary_79_80_failing():
    """Test exactly on the 79 side of the 79/80 boundary."""
    assert classify_score(79) == "amber"
    assert format_student_record("Charlie", 79) == "Charlie | 79 | amber"

def test_invalid_score_raises_value_error():
    """Test a score well outside the 0-100 acceptable range."""
    with pytest.raises(ValueError):
        classify_score(150)