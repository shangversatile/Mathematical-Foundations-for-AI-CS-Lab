"""Truth table utilities for basic implication relationships."""

from __future__ import annotations

from typing import Callable, NamedTuple


class TruthRow(NamedTuple):
    """One row of the two-variable truth table."""

    p: bool
    q: bool
    implication: bool
    converse: bool
    inverse: bool
    contrapositive: bool


def implies(p: bool, q: bool) -> bool:
    """Return the truth value of the implication p -> q."""

    return (not p) or q


def converse(p: bool, q: bool) -> bool:
    """Return the truth value of the converse q -> p."""

    return implies(q, p)


def inverse(p: bool, q: bool) -> bool:
    """Return the truth value of the inverse not p -> not q."""

    return implies(not p, not q)


def contrapositive(p: bool, q: bool) -> bool:
    """Return the truth value of the contrapositive not q -> not p."""

    return implies(not q, not p)


def truth_table() -> list[TruthRow]:
    """Generate the full truth table for P and Q."""

    rows: list[TruthRow] = []
    for p in (True, False):
        for q in (True, False):
            rows.append(
                TruthRow(
                    p=p,
                    q=q,
                    implication=implies(p, q),
                    converse=converse(p, q),
                    inverse=inverse(p, q),
                    contrapositive=contrapositive(p, q),
                )
            )
    return rows


def equivalent(
    left: Callable[[bool, bool], bool],
    right: Callable[[bool, bool], bool],
) -> bool:
    """Return True when two Boolean formulas agree on every P, Q assignment."""

    return all(left(p, q) == right(p, q) for p in (True, False) for q in (True, False))


def implication_equivalent_to_contrapositive() -> bool:
    """Verify that P -> Q is logically equivalent to its contrapositive."""

    return equivalent(implies, contrapositive)


def implication_equivalent_to_converse() -> bool:
    """Check whether P -> Q is logically equivalent to its converse."""

    return equivalent(implies, converse)


def implication_equivalent_to_inverse() -> bool:
    """Check whether P -> Q is logically equivalent to its inverse."""

    return equivalent(implies, inverse)


if __name__ == "__main__":
    for row in truth_table():
        print(row)

