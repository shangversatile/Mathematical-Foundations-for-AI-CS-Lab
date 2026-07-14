"""Tests for the logic truth table experiment."""

from __future__ import annotations

import sys
from pathlib import Path


SRC_DIR = Path(__file__).resolve().parents[1] / "src"
sys.path.insert(0, str(SRC_DIR))

from truth_table import (  # noqa: E402
    implication_equivalent_to_contrapositive,
    implication_equivalent_to_converse,
    implication_equivalent_to_inverse,
    implies,
    truth_table,
)


def test_implication_truth_table() -> None:
    """P -> Q is false only when P is true and Q is false."""

    expected = {
        (True, True): True,
        (True, False): False,
        (False, True): True,
        (False, False): True,
    }

    assert {(row.p, row.q): row.implication for row in truth_table()} == expected
    assert all(row.implication == implies(row.p, row.q) for row in truth_table())


def test_contrapositive_equivalence() -> None:
    """P -> Q is equivalent to not Q -> not P."""

    assert implication_equivalent_to_contrapositive() is True


def test_converse_non_equivalence() -> None:
    """P -> Q is not equivalent to Q -> P."""

    assert implication_equivalent_to_converse() is False


def test_inverse_non_equivalence() -> None:
    """P -> Q is not equivalent to not P -> not Q."""

    assert implication_equivalent_to_inverse() is False

