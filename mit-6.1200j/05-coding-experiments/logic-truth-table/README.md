# Logic Truth Table Experiment

This experiment checks basic propositional logic relationships for two Boolean variables `P` and `Q`.

It implements:

- implication: `P -> Q`;
- converse: `Q -> P`;
- inverse: `not P -> not Q`;
- contrapositive: `not Q -> not P`;
- equivalence check between implication and contrapositive;
- non-equivalence checks for implication vs. converse and implication vs. inverse.

The experiment illustrates a proof lesson: examples and computation can reveal logical structure, but a truth table is also a finite exhaustive proof for propositional formulas over finitely many variables.

## Run

From this directory:

```powershell
python -m pytest
```

If `pytest` is not installed:

```powershell
python -m pip install pytest
```

