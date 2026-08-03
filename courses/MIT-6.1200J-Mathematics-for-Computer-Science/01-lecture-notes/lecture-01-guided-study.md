# Lecture 1 Guided Study: Predicates, Sets, and Proofs

## 0. Official Source Context

Course: MIT 6.1200J Mathematics for Computer Science, Spring 2024  
Lecture: Lecture 1 - Predicates, Sets, and Proofs

Officially listed focus:

- What a proof is
- Propositions
- Logical deductions
- Axioms
- Predicate logic
- Combining propositions
- Implications

This file is a guided study scaffold, not a final lecture note.

---

## 1. Why This Lecture Matters

### Basic Orientation

This lecture introduces the language of formal mathematical reasoning. It is not only about learning symbols; it is about learning how to make statements precise, how to reason from assumptions, and how to distinguish proof from intuition.

For AI and CS research, this matters because many claims have the form "if assumptions hold, then a property follows." Lecture 1 is the first step toward reading and writing those claims rigorously.

### My Pre-Lecture Reflection

TODO: Before watching the lecture, answer:

1. What do I currently think a mathematical proof is?
2. When do I usually feel that I have "understood" a statement?
3. What is the difference between seeing many examples and proving a general claim?
4. Why might this matter for AI, algorithms, and reliable systems?

My answer:

```text
TODO
```

---

## 2. Core Objects to Watch For

### 2.1 Proposition

Basic idea:

A proposition is a statement that has a truth value: true or false.

Do not over-finalize this definition yet. After watching the lecture, refine it in your own words.

My refined definition:

```text
TODO
```

Example from my own thinking:

```text
TODO
```

Non-example:

```text
TODO
```

---

### 2.2 Predicate

Basic idea:

A predicate is like a statement with variables. It becomes true or false only after the variables are assigned values from some domain.

My refined definition:

```text
TODO
```

Example:

```text
TODO
```

Why predicates matter for CS / AI:

```text
TODO
```

---

### 2.3 Set

Basic idea:

A set is a collection of objects. In this lecture, sets matter because predicates often define sets, and mathematical statements often quantify over sets.

My refined definition:

```text
TODO
```

Example:

```text
TODO
```

Connection between predicates and sets:

```text
TODO
```

---

### 2.4 Axiom

Basic idea:

An axiom is an accepted starting assumption within a formal system.

My refined understanding:

```text
TODO
```

Question:

Why can a proof depend on axioms without being "just opinion"?

My answer:

```text
TODO
```

---

### 2.5 Logical Deduction

Basic idea:

Logical deduction is the process of deriving conclusions from assumptions using valid rules of reasoning.

My refined understanding:

```text
TODO
```

A deduction step I found important in the lecture:

```text
TODO
```

---

## 3. Implication and Related Statements

The lecture introduces implications, which are central to mathematical proof.

### 3.1 Basic Forms

Let P and Q be propositions.

- Implication: P -> Q
- Converse: Q -> P
- Inverse: not P -> not Q
- Contrapositive: not Q -> not P

### 3.2 What I Need to Understand

Before watching:

What do I think `P -> Q` means?

```text
TODO
```

After watching:

What does `P -> Q` mean formally?

```text
TODO
```

Important warning:

An implication is not necessarily a real-world causal relationship.

My explanation of this warning:

```text
TODO
```

---

## 4. Truth Table Reconstruction

Do not copy a finished table from anywhere. Reconstruct it yourself.

Fill in the table after studying the lecture:

| P | Q | P -> Q | Q -> P | not P -> not Q | not Q -> not P |
| - | - | ------ | ------ | -------------- | -------------- |
| T | T | TODO   | TODO   | TODO           | TODO           |
| T | F | TODO   | TODO   | TODO           | TODO           |
| F | T | TODO   | TODO   | TODO           | TODO           |
| F | F | TODO   | TODO   | TODO           | TODO           |

### Questions

1. Is `P -> Q` equivalent to its contrapositive?
2. Is `P -> Q` equivalent to its converse?
3. Is `P -> Q` equivalent to its inverse?
4. Why do people often confuse converse and contrapositive?

My answers:

```text
TODO
```

---

## 5. What Is a Proof?

### Basic Orientation

A proof is not a feeling of certainty.  
A proof is not a collection of examples.  
A proof is not merely a computation.  
A proof is a valid chain of reasoning from assumptions and definitions to a conclusion.

### My Working Definition

After watching the lecture, write my own definition:

```text
TODO
```

### Proof vs. Example

Explain the difference:

```text
TODO
```

### Proof vs. Computation

Explain the difference:

```text
TODO
```

### Proof vs. Intuition

Explain the difference:

```text
TODO
```

---

## 6. Counterexample

Basic idea:

A single counterexample can disprove a universal statement.

### My Explanation

```text
TODO
```

### My Own Example

Write a universal claim and then give a counterexample.

Universal claim:

```text
TODO
```

Counterexample:

```text
TODO
```

### Connection to Reliable AI

How is a counterexample similar to a failure case in model evaluation?

```text
TODO
```

---

## 7. Guided Watching Notes

While watching the lecture, record only important moments.

### Timestamp / Topic / My Understanding

| Timestamp | Topic | My Understanding / Confusion |
| --------- | ----- | ---------------------------- |
| TODO      | TODO  | TODO                         |
| TODO      | TODO  | TODO                         |
| TODO      | TODO  | TODO                         |

---

## 8. Common Misunderstandings to Check

After watching, mark which ones I still struggle with.

- [ ] Confusing implication with causation
- [ ] Confusing proposition with predicate
- [ ] Thinking examples prove universal statements
- [ ] Thinking computation replaces proof
- [ ] Confusing converse with contrapositive
- [ ] Ignoring the role of assumptions
- [ ] Writing intuitive explanations without valid logical steps

My biggest misunderstanding:

```text
TODO
```

---

## 9. Implementation Connection

Existing experiment:

```text
courses/MIT-6.1200J-Mathematics-for-Computer-Science/05-coding-experiments/logic-truth-table/
```

This experiment can help test finite truth-table relationships among implication, converse, inverse, and contrapositive.

Run it only after reconstructing the table manually.

### What the code can help with

```text
TODO
```

### What the code cannot replace

```text
TODO
```

### My result after running the code

```text
TODO
```

---

## 10. Connection to AI / CS Research

Do not over-expand. Keep this tied to Lecture 1.

### Algorithm Correctness

How does proof relate to showing that an algorithm always works?

```text
TODO
```

### Trustworthy AI

Why is "works on examples" weaker than "has a verified property"?

```text
TODO
```

### Causal Reliability

Why is implication not the same as causation?

```text
TODO
```

### LLM Reasoning Evaluation

Why can a fluent explanation still fail as a proof?

```text
TODO
```

---

## 11. Post-Lecture Self-Test

Answer without looking at notes.

1. What is a proposition?
2. What is a predicate?
3. What is an implication?
4. What is a contrapositive?
5. Why is the contrapositive equivalent to the original implication?
6. Why is the converse not generally equivalent?
7. What is a counterexample?
8. What is the difference between proof and intuition?
9. What is the difference between proof and computation?
10. Why does this lecture matter for future AI / CS research?

My answers:

```text
TODO
```

---

## 12. What Should Become the Final Note?

After I complete this guided study file, the final lecture note should be generated separately as:

```text
courses/MIT-6.1200J-Mathematics-for-Computer-Science/01-lecture-notes/lecture-01-predicates-sets-proofs.md
```

The final note should only be created after I fill in:

- refined definitions;
- truth table;
- proof vs example explanation;
- proof vs computation explanation;
- counterexample section;
- research connections;
- post-lecture self-test.

Do not create the final note yet.

