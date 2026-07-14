# Logic Truth Table Experiment

This experiment supports MIT 6.1200J Lecture 1 learning by checking basic propositional logic relationships for two Boolean variables `P` and `Q`.

It implements:

- implication: `P -> Q`;
- converse: `Q -> P`;
- inverse: `not P -> not Q`;
- contrapositive: `not Q -> not P`;
- equivalence check between implication and contrapositive;
- non-equivalence checks for implication vs. converse and implication vs. inverse.

The experiment illustrates a proof lesson: examples and computation can reveal logical structure, but they should not replace careful reasoning. Run this only after reconstructing the truth table manually in the guided study scaffold.

It helps verify finite truth-table relationships and supports understanding implication, converse, inverse, and contrapositive. It does not replace proof habits such as stating definitions, tracking assumptions, and explaining why each logical step is valid.

Use it after studying the Lecture 1 concepts and reconstructing the truth table manually.

## Run

From this directory:

```powershell
python -m pytest
```

If `pytest` is not installed:

```powershell
python -m pip install pytest
```

