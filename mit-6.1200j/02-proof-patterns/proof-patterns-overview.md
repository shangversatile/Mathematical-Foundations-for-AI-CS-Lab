# Proof Patterns Overview

This file is a reusable proof pattern library. It records methods, not official problem set answers. Each pattern should be expanded with original examples and personal mistakes over time.

## Proof, Explanation, and Evidence

A proof establishes validity under explicit assumptions.

An explanation establishes intelligibility: it helps clarify why a result makes sense, but it may not by itself be a proof.

Examples support intuition but usually do not prove universal statements.

A counterexample can disprove a universal statement.

Computation can test finite cases, reveal structure, or find counterexamples, but it does not automatically replace general proof.

For AI and engineering systems, empirical evidence must be connected to operational domains, uncertainty, risk, and failure definitions.

## Direct Proof

### When to use

Use when the claim naturally follows from definitions, algebraic manipulation, known facts, or a sequence of implications from assumptions to conclusion.

### Core structure

Assume the hypotheses. Unpack definitions. Apply valid transformations or known results. Arrive at the desired conclusion.

### Common mistakes

- using the conclusion as an assumption;
- skipping the definition that makes the key step valid;
- proving only an example instead of the universal claim;
- hiding quantifier dependencies.

### Example skeleton

```text
Assume x satisfies H.
By definition of H, ...
Therefore ...
Hence x satisfies C.
```

### AI / CS relevance

Direct proofs appear in algorithm correctness, type and specification checking, loss-function properties, and simple guarantees about data transformations.

## Proof by Contrapositive

### When to use

Use for implications of the form `P -> Q` when `not Q -> not P` is easier to prove.

### Core structure

Replace the target implication with its logically equivalent contrapositive. Assume the negation of the conclusion. Prove the negation of the hypothesis.

### Common mistakes

- confusing contrapositive with converse;
- negating quantified statements incorrectly;
- proving a related but non-equivalent statement.

### Example skeleton

```text
To prove P -> Q, prove not Q -> not P.
Assume not Q.
Then ...
Therefore not P.
Thus P -> Q.
```

### AI / CS relevance

Contrapositive reasoning is useful in impossibility arguments, debugging specifications, safety analysis, and identifying necessary conditions for a system property.

## Proof by Contradiction

### When to use

Use when assuming the negation of the claim creates an impossible condition, violates a known theorem, or conflicts with a minimality or parity argument.

### Core structure

Assume the claim is false. Derive a contradiction. Conclude the original claim is true.

### Common mistakes

- deriving something surprising but not contradictory;
- losing track of which assumption caused the contradiction;
- using contradiction when a direct proof would be clearer.

### Example skeleton

```text
Assume, for contradiction, that the claim is false.
Then ...
This contradicts ...
Therefore the original claim must be true.
```

### AI / CS relevance

Contradiction proofs appear in lower bounds, uniqueness arguments, impossibility results, and consistency checks for models or protocols.

## Proof by Cases

### When to use

Use when the domain naturally partitions into exhaustive and mutually relevant cases, and each case can be handled separately.

### Core structure

State the cases. Prove they cover all possibilities. Prove the claim in each case.

### Common mistakes

- missing a case;
- using overlapping cases without handling the overlap;
- proving different conclusions in different cases;
- failing to justify that the cases are exhaustive.

### Example skeleton

```text
There are two cases: A and not A.
Case 1: A. Then ...
Case 2: not A. Then ...
In all cases, the claim holds.
```

### AI / CS relevance

Case analysis appears in algorithm branches, state-machine transitions, edge-case reasoning, and robustness analysis across data regimes.

## Induction

### When to use

Use for claims indexed by natural numbers where the truth of a case can be derived from a previous case.

### Core structure

Prove a base case. State the induction hypothesis. Use it to prove the next case.

### Common mistakes

- forgetting the base case;
- assuming more than the induction hypothesis allows;
- proving the same case rather than the next case;
- using examples as if they prove all natural numbers.

### Example skeleton

```text
Base case: prove P(0).
Induction hypothesis: assume P(n).
Inductive step: prove P(n + 1).
Therefore P(n) holds for all n >= 0.
```

### AI / CS relevance

Induction supports recursive algorithms, loop reasoning, dynamic programming, recurrence analysis, and proofs about iterative learning procedures.

## Strong Induction

### When to use

Use when proving the next case requires several or all previous cases, not only the immediately preceding one.

### Core structure

Prove base cases. Assume all cases up to `n`. Use that stronger hypothesis to prove the next case.

### Common mistakes

- not proving enough base cases;
- invoking a previous case outside the established range;
- failing to state the strong induction hypothesis clearly.

### Example skeleton

```text
Base cases: prove P(0), ..., P(k).
Strong induction hypothesis: assume P(j) for all 0 <= j <= n.
Inductive step: use previous cases to prove P(n + 1).
Therefore P(n) holds for all n >= 0.
```

### AI / CS relevance

Strong induction appears in recursive decomposition, divide-and-conquer algorithms, parsing, graph reachability arguments, and structural proofs.

## Invariant Argument

### When to use

Use for processes, algorithms, games, state machines, or systems where a property must remain true across transitions.

### Core structure

Define the invariant. Prove it holds initially. Prove every allowed transition preserves it. Use it to conclude the desired property.

### Common mistakes

- choosing a property that is true initially but not preserved;
- failing to check every transition;
- confusing the invariant with the final goal;
- stating the invariant too vaguely.

### Example skeleton

```text
Invariant I: ...
Initialization: I holds at the starting state.
Preservation: if I holds before a transition, it holds after the transition.
Conclusion: since every reachable state preserves I, the target property follows.
```

### AI / CS relevance

Invariant reasoning is central to reliable systems, safety constraints, distributed protocols, program verification, and agent behavior under repeated actions.

## Counting Argument

### When to use

Use when the claim is about the size of a set, the number of possibilities, existence through pigeonhole reasoning, or equality by counting the same objects in two ways.

### Core structure

Define the objects being counted. Choose a counting method. Avoid double counting or undercounting. Relate the count to the desired claim.

### Common mistakes

- counting ordered objects as unordered or the reverse;
- double counting without correction;
- ignoring impossible configurations;
- failing to define the sample space.

### Example skeleton

```text
Let S be the set of objects satisfying ...
Count S by method A: ...
Count S by method B: ...
Since both count the same set, ...
```

### AI / CS relevance

Counting underlies combinatorics, sample spaces, generalization bounds, randomized algorithms, search spaces, and evaluation design.

## Graph Argument

### When to use

Use when relationships can be modeled as vertices and edges, and the claim depends on connectivity, paths, cycles, degrees, cuts, matchings, or structure.

### Core structure

Define the graph precisely. Translate the original problem into graph language. Apply a structural property. Translate the result back.

### Common mistakes

- defining the wrong graph;
- assuming directed and undirected properties are interchangeable;
- ignoring isolated vertices or edge cases;
- proving a property of the drawing rather than the graph.

### Example skeleton

```text
Construct a graph G where vertices represent ...
Edges represent ...
The desired claim is equivalent to ...
By graph property ...
Therefore ...
```

### AI / CS relevance

Graph arguments support causal graphs, dependency graphs, knowledge graphs, message passing, networks, scheduling, and representation structure.

## Probabilistic Argument

### When to use

Use when the claim involves events, random variables, expectation, concentration, existence through positive probability, or uncertainty over finite structures.

### Core structure

Define the probability space. Define events or random variables. Apply probability rules or expectation. Interpret the result.

### Common mistakes

- not defining the sample space;
- assuming independence without proof;
- confusing conditional probability with joint probability;
- treating empirical frequency as a proof of probability.

### Example skeleton

```text
Let the sample space be ...
Define event A as ...
Compute or bound Pr[A].
Therefore ...
```

### AI / CS relevance

Probabilistic arguments are essential for randomized algorithms, ML evaluation, calibration, uncertainty estimation, reliability, and causal reasoning under uncertainty.

