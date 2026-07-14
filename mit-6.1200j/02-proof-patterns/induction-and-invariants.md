# Induction and Invariants

## 1. What Induction Is

Induction is a proof method for statements indexed by natural numbers or by structures that can be built step by step. It proves an infinite family of claims by showing that the first claim holds and that truth is preserved from one stage to the next.

The key idea is not repetition. The key idea is a justified transfer rule: once the base case is true and the step is valid, every later case is reached by repeated application of the step.

## 2. Simple Induction vs. Strong Induction

Simple induction proves `P(n + 1)` from `P(n)`. It is appropriate when the next case depends only on the immediately previous case.

Strong induction proves `P(n + 1)` from all earlier cases `P(0), P(1), ..., P(n)`. It is appropriate when a problem can decompose into several smaller subproblems, not necessarily just one step smaller.

The two methods are logically equivalent in strength over the natural numbers, but they organize reasoning differently. Strong induction often matches recursive decomposition more naturally.

## 3. What an Invariant Is

An invariant is a property that remains true throughout a process. It is usually attached to a state machine, algorithm, loop, game, protocol, or sequence of transitions.

To prove an invariant, show:

1. Initialization: the property holds at the start.
2. Preservation: every allowed transition preserves the property.
3. Use: the invariant implies the target safety, impossibility, or correctness claim.

## 4. Induction and Recursion

Recursion defines an object or computation in terms of smaller instances. Induction proves properties about recursively defined objects or computations.

For a recursive algorithm, induction often follows the recursive structure: prove correctness for the base inputs, assume correctness for smaller recursive calls, and prove correctness for the current input.

## 5. Invariants and Reliable Systems

Reliable systems require properties that survive operation, not just properties that hold at initialization. Examples include conservation constraints, permission boundaries, type constraints, consistency conditions, monotonic progress, or safety rules.

Invariant thinking asks: what must never become false, no matter how many allowed steps occur?

## 6. Why AI Systems, Algorithms, and Distributed Systems Need Invariant Thinking

Algorithms need invariants to prove loop correctness and data-structure consistency. Distributed systems need invariants to reason about concurrent state changes and protocol safety. AI systems need invariant-like constraints when enforcing safety policies, calibration assumptions, input-output contracts, memory consistency, or tool-use boundaries.

For agents and LLM-based systems, invariant thinking is especially useful because behavior unfolds through repeated transitions: prompt state, memory state, tool state, external environment state, and evaluation state. A reliable design must specify which properties should persist across those transitions.

## 7. Common Misunderstandings

- Thinking induction is only a formula trick rather than a proof about all reachable cases.
- Forgetting to prove the base case.
- Stating an induction hypothesis that is too weak to prove the next step.
- Using strong induction without proving enough base cases.
- Calling a property an invariant without proving preservation.
- Proving that a property holds in examples but not across all allowed transitions.
- Confusing the invariant with the final result; the invariant is often stronger, more structural, or more stable than the final claim.

