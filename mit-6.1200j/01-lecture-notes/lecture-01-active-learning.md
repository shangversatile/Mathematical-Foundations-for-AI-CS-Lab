# Lecture 1 Working Note: Predicates, Sets, and Proofs

## 0. Source and Learning Status

### 0.1 Official Sources

Course: MIT 6.1200J Mathematics for Computer Science, Spring 2024  
Lecture: Lecture 1 - Predicates, Sets, and Proofs

Main official materials:

- Official OCW course page: https://ocw.mit.edu/courses/6-1200j-mathematics-for-computer-science-spring-2024/
- Official Lecture 1 video page: https://ocw.mit.edu/courses/6-1200j-mathematics-for-computer-science-spring-2024/resources/lecture-1-predicates-sets-and-proofs/
- Official Lecture 1 notes PDF: https://ocw.mit.edu/courses/6-1200j-mathematics-for-computer-science-spring-2024/mit6_1200j_s24_lec01.pdf
- Official readings page: https://ocw.mit.edu/courses/6-1200j-mathematics-for-computer-science-spring-2024/pages/readings/
- Assigned textbook readings: Mathematics for Computer Science, Sections 1.0-1.7, Sections 3.1-3.3, Section 3.6

Source status:

- [x] Official course page checked
- [x] Official lecture video page checked
- [x] Official lecture notes PDF checked
- [x] Official readings list checked
- [ ] Assigned textbook sections read in full by learner
- [ ] Warm-up / problem-set relevance checked by learner

All explanatory content below is a reconstructed summary in my own words, not copied official text.

### 0.2 Learning Status

- [x] Official content reconstructed
- [ ] Tutor-guided questions answered
- [ ] My additional thoughts added
- [x] Truth table reconstructed in this working note
- [ ] Logic truth-table code inspected or run by learner
- [ ] Final polished note generated

---

## 1. Lecture Positioning

### 1.1 Official Content Reconstruction

Lecture 1 establishes the basic language of mathematical reasoning for the course. The central object is proof: a disciplined way to justify that a claim follows from stated assumptions, definitions, axioms, and valid deduction rules.

The lecture introduces the objects needed to write and inspect proofs:

- propositions, which are statements with definite truth values;
- predicates, which become truth-valued after variables and domains are specified;
- sets, which organize collections of objects and domains of discourse;
- axioms, which serve as accepted starting points inside a formal system;
- logical deductions, which turn accepted statements into new justified statements;
- implications, which express conditional claims of the form "if P, then Q."

The lecture is not trying to solve advanced problems yet. It is setting up the precision needed for later proof techniques.

### 1.2 Why This Matters

Later induction requires a precise proposition `P(n)` before any base case or induction step can be meaningful. Graph and counting arguments require clear sets, objects, and predicates. Algorithm correctness requires a formal statement of what the algorithm is assumed to receive and what it must guarantee.

The whole course depends on separating four things:

- examples that illustrate;
- computation that explores or checks finite cases;
- intuition that guides;
- proof that justifies a general claim under stated assumptions.

### 1.3 Tutor-Guided Questions

```text
Q1. What do I currently think a proof is?
My response:

Q2. Why are examples not enough to prove a universal claim?
My response:

Q3. Why does this lecture matter for future algorithms / AI / systems work?
My response:
```

---

## 2. What Is a Proof?

### 2.1 Official Content Reconstruction

A proof establishes a claim from accepted starting points. Those starting points may include definitions, axioms, previously proved results, and assumptions introduced for the current argument.

The important point is that a proof is not just a persuasive explanation. Each step must follow from earlier statements by a valid rule of reasoning. A proof should make clear:

- what is assumed;
- what definitions are being used;
- what conclusion is being proved;
- why each deduction step is valid.

A proof differs from intuition, examples, empirical observation, and computation. Those can support learning, suggest a theorem, or find mistakes, but they are not automatically a general justification.

### 2.2 Formal Structure

```text
Definitions / Axioms / Assumptions
-> Valid logical deduction
-> Theorem / conclusion
```

Definitions specify the meanings of mathematical objects. Axioms provide accepted starting rules inside a formal system. Assumptions are temporary or problem-specific statements used in a proof. Logical deduction is the controlled process of deriving new statements from what is already allowed. A theorem or conclusion is the statement justified by the argument.

### 2.3 Intuition

A proof is not a feeling that something is true. It is a transferable certificate of why something must be true under stated assumptions. If another reader accepts the definitions, axioms, assumptions, and deduction rules, the proof should let them verify the claim independently.

### 2.4 Common Confusions

- Examples vs proof: many examples can support a guess, but they do not prove a universal claim.
- Plausibility vs proof: a statement can feel obvious and still need justification.
- Computation vs proof: finite checking may not cover an infinite or unspecified domain.
- Hidden assumptions: an argument can look valid while relying on an unstated condition.
- Circular reasoning: a proof cannot assume the statement it is trying to prove.

### 2.5 Tutor-Guided Questions

```text
Q1. When do I usually feel I have "understood" a mathematical statement?
My response:

Q2. What would make an explanation fail as a proof?
My response:

Q3. Can a proof be correct but unintuitive? Can an intuitive explanation be invalid?
My response:
```

### 2.6 My Additional Thoughts

```text
TODO: Add my own thoughts after discussion.
```

---

## 3. Propositions

### 3.1 Official Content Reconstruction

A proposition is a statement with a definite truth value. It is either true or false, even if the listener does not yet know which. Propositions are the basic objects that logical connectives combine.

Questions, commands, and vague claims are not propositions because they do not have a precise truth value. Open statements with variables are not propositions by themselves unless the variables and domains are fixed.

### 3.2 Examples and Non-Examples

| Statement                                          |  Proposition? | Reason                                         |
| -------------------------------------------------- | ------------: | ---------------------------------------------- |
| 2 + 3 = 5                                          |           Yes | It has a definite truth value.                 |
| x > 3                                              | Not by itself | It depends on x and its domain.                |
| Please prove this theorem.                         |            No | It is a command, not a truth-valued statement. |
| This algorithm is efficient.                       |     Ambiguous | It needs a formal definition of efficient.     |
| Every finite tree with n vertices has n - 1 edges. |           Yes | It is a precise mathematical claim.            |

### 3.3 Intuition

A proposition is the kind of object that can enter a proof as a statement to be established, assumed, combined, negated, or used to derive another statement.

### 3.4 Common Confusions

- Confusing open statements with propositions.
- Treating vague natural language as a formal claim.
- Forgetting that terms such as efficient, robust, fair, and reliable need definitions before they support proof.
- Assuming that a statement is not a proposition just because its truth value is unknown.

### 3.5 Tutor-Guided Questions

```text
Q1. Is "this model is robust" a proposition?
My response:

Q2. What extra definitions would make it a proposition?
My response:
```

### 3.6 My Additional Thoughts

```text
TODO
```

---

## 4. Predicates

### 4.1 Official Content Reconstruction

A predicate is a statement form involving variables. It becomes truth-valued after the variables are assigned values from a specified domain.

The same predicate can behave differently depending on the domain. For example, a property that is meaningful over integers may need reinterpretation over real numbers or over strings. This is why predicates and domains must be specified together.

Predicates are central because many mathematical claims say that all objects in a domain satisfy a condition, or that at least one object satisfies a condition.

### 4.2 Predicate vs Proposition

```text
Proposition: already truth-valued.
Predicate: becomes truth-valued after variable assignment and domain specification.
```

### 4.3 Domain of Discourse

The domain of discourse tells us which objects a variable may range over. Without a domain, a predicate can be ambiguous or meaningless.

Reconstructed example:

```text
P(x): x is even.
Domain: integers -> meaningful.
Domain: real numbers -> needs careful interpretation.
```

Over integers, "even" has a standard divisibility meaning. Over real numbers, the same phrase is not normally used unless a special definition is supplied.

### 4.4 Connection to Quantifiers

The assigned readings around predicate logic introduce the basic quantified forms:

```text
For all x in D, P(x)
There exists x in D such that P(x)
```

These forms convert predicates into propositions once the domain `D` and predicate `P` are specified. This working note only records the basic connection because detailed quantifier proof patterns will be expanded later.

### 4.5 Common Confusions

- Forgetting the domain.
- Treating `P(x)` as true or false before specifying `x`.
- Confusing a predicate with the set of objects satisfying it.
- Failing to check whether the predicate is meaningful for every object in the domain.

### 4.6 Tutor-Guided Questions

```text
Q1. Why does the domain matter when evaluating a predicate?
My response:

Q2. In ML evaluation, what is the equivalent of "domain of discourse"?
My response:
```

### 4.7 My Additional Thoughts

```text
TODO
```

---

## 5. Sets

### 5.1 Official Content Reconstruction

A set is a collection of objects. The objects in a set are called elements or members. Set notation lets us state domains, define collections by properties, and express mathematical claims compactly.

In Lecture 1, sets matter because predicates often define sets and because proofs need clear domains. If the domain is vague, a quantified mathematical statement may be ambiguous.

### 5.2 Predicate-Set Relationship

```text
Given a predicate P(x) over domain D, the set {x in D : P(x)} contains exactly the objects satisfying P.
```

For example, if `D` is the set of integers and `P(x)` means "`x` is divisible by 2," then `{x in D : P(x)}` is the set of even integers.

### 5.3 Intuition

A set is a way to turn a condition into an object that can be reasoned about. Once a collection is represented as a set, we can ask about membership, subsets, intersections, unions, and relationships with other sets.

### 5.4 Common Confusions

- Object vs set containing object: `x` and `{x}` are not the same.
- Predicate vs set: a predicate is a condition; the corresponding set is the collection of objects satisfying it.
- Domain vs subset: the domain is the full universe being considered; a subset is a selected collection inside it.
- Vague collections vs formally defined sets: informal groupings may not support precise proof.

### 5.5 Tutor-Guided Questions

```text
Q1. Why is a benchmark dataset like a set, but not always a well-defined domain?
My response:

Q2. How can a predicate define a failure set for a model?
My response:
```

### 5.6 My Additional Thoughts

```text
TODO
```

---

## 6. Axioms and Logical Deduction

### 6.1 Official Content Reconstruction

Axioms are accepted starting points inside a formal system. They are not proved inside that system; instead, they define part of the system's ground rules. Proofs use axioms, definitions, assumptions, and previously established statements to derive new conclusions.

Logical deduction is the process that makes this derivation valid. A proof is valid only if every step follows from allowed rules or from statements already justified. Hidden assumptions can make a proof incomplete, and assuming the target conclusion makes the argument circular.

Lecture 1 also motivates why formal systems matter: once rules are explicit, we can discuss what can be proved from them and where reasoning may be limited. This working note records that idea only at the level needed for Lecture 1.

### 6.2 Intuition

Axioms are not arbitrary opinions inserted into the middle of a proof. They are the declared ground rules of the system.

Logical deduction is the mechanism that prevents reasoning from becoming rhetorical persuasion. It forces the proof writer to show how the conclusion follows from accepted statements rather than relying on confidence or style.

### 6.3 Common Confusions

- Thinking axioms are personal beliefs.
- Using unstated assumptions.
- Skipping deduction steps that carry the real proof burden.
- Proving a claim by assuming the claim.
- Treating a definition as if it were an empirical fact.

### 6.4 Tutor-Guided Questions

```text
Q1. What is an example of a hidden assumption in a machine learning claim?
My response:

Q2. Why is "the model worked on my test set" not a logical proof of reliability?
My response:
```

### 6.5 My Additional Thoughts

```text
TODO
```

---

## 7. Logical Connectives

### 7.1 Official Content Reconstruction

Logical connectives build compound propositions from simpler propositions.

- `not P`: negation. It reverses the truth value of `P`.
- `P and Q`: conjunction. It is true exactly when both `P` and `Q` are true.
- `P or Q`: disjunction. In standard mathematical logic, this is usually inclusive, meaning it is true when at least one of `P` or `Q` is true.
- `P -> Q`: implication. It states that whenever `P` is true, `Q` is true.
- `P iff Q`: biconditional, if covered. It states that `P` and `Q` have the same truth value, or equivalently that both `P -> Q` and `Q -> P` hold.

### 7.2 Truth-Functional View

Logical connectives define how the truth values of compound propositions depend on the truth values of their parts. This is why truth tables are useful for propositional logic: they enumerate possible truth assignments and show the resulting value of the compound statement.

### 7.3 Common Confusions

- Mathematical `or` is often inclusive unless exclusive-or is explicitly stated.
- Natural language "if" can suggest time or causality; mathematical implication is truth-functional.
- A compound proposition may be true even when one part sounds irrelevant in ordinary language.
- `P iff Q` is stronger than `P -> Q`; it requires both directions.

### 7.4 Tutor-Guided Questions

```text
Q1. Which logical connective feels most different from everyday language?
My response:

Q2. Why can natural language make proof writing dangerous?
My response:
```

### 7.5 My Additional Thoughts

```text
TODO
```

---

## 8. Implication, Converse, Inverse, Contrapositive

### 8.1 Official Content Reconstruction

For propositions `P` and `Q`, the main implication and its related statements are:

```text
Original implication: P -> Q
Converse: Q -> P
Inverse: not P -> not Q
Contrapositive: not Q -> not P
```

The original implication is logically equivalent to its contrapositive. It is not generally equivalent to its converse or inverse. The converse and inverse are equivalent to each other.

An implication is also not the same as causation. `P -> Q` says that no case has `P` true while `Q` is false. It does not by itself describe a real-world causal mechanism or intervention.

### 8.2 Truth Table

| P | Q | P -> Q | Q -> P | not P -> not Q | not Q -> not P |
| - | - | ------ | ------ | -------------- | -------------- |
| T | T | T      | T      | T              | T              |
| T | F | F      | T      | T              | F              |
| F | T | T      | F      | F              | T              |
| F | F | T      | T      | T              | T              |

The original implication and contrapositive have the same column. The converse and inverse also have the same column. The original differs from the converse and inverse, so proving `Q -> P` does not prove `P -> Q`.

### 8.3 Intuition

Contrapositive reasoning says:

```text
If being in category A guarantees property B,
then lacking property B guarantees not being in category A.
```

This is often easier to prove than the original direction because it turns a positive guarantee into an exclusion rule.

### 8.4 Causality Warning

`P -> Q` means whenever `P` is true, `Q` is true. It does not by itself say that making `P` true would cause `Q` to become true. Causal claims require additional modeling assumptions beyond propositional implication.

### 8.5 Tutor-Guided Questions

```text
Q1. Why is the contrapositive equivalent to the original implication?
My response:

Q2. Why do people confuse converse with contrapositive?
My response:

Q3. Give one AI-related example where implication and causation are easily confused.
My response:
```

### 8.6 My Additional Thoughts

```text
TODO
```

---

## 9. Counterexamples

### 9.1 Official Content Reconstruction

Examples can illustrate a claim and help build intuition, but examples usually do not prove universal statements. A universal statement says that every object in a domain has some property. To disprove it, one counterexample is enough: a single object in the domain for which the claimed property fails.

Counterexamples are useful because they reveal the boundary of a theorem. They often show that a statement is false, missing a condition, using the wrong domain, or stated too broadly.

### 9.2 Intuition

A counterexample is not just a failed example. It is evidence that the claimed universal statement is false or under-specified. Good counterexamples improve proof writing because they force the claim to become more precise.

### 9.3 Tutor-Guided Questions

```text
Q1. Give a false universal claim in math or ML.
My response:

Q2. Give one counterexample.
My response:

Q3. What condition could repair the statement?
My response:
```

### 9.4 My Additional Thoughts

```text
TODO
```

---

## 10. Proof vs Example vs Computation vs Intuition

### 10.1 Official Content Reconstruction

| Mode        | What it gives                                       | What it cannot guarantee                             |
| ----------- | --------------------------------------------------- | ---------------------------------------------------- |
| Intuition   | A mental picture or plausibility                    | General validity                                     |
| Example     | A concrete case                                     | Universal truth                                      |
| Computation | Finite checking, exploration, counterexample search | A general proof over infinite or unspecified domains |
| Proof       | General validity under explicit assumptions         | Empirical truth outside the formal assumptions       |

### 10.2 Course-Level Interpretation

Lecture 1 is trying to move the learner from informal plausibility to explicit proof. Intuition is still valuable, but it should guide proof construction rather than replace it.

### 10.3 Tutor-Guided Questions

```text
Q1. Why do examples feel convincing?
My response:

Q2. When is computation useful in mathematical reasoning?
My response:

Q3. When can computation mislead?
My response:
```

### 10.4 My Additional Thoughts

```text
TODO
```

---

## 11. Implementation Connection: Logic Truth Table

### 11.1 Existing Experiment

Reference:

```text
mit-6.1200j/05-coding-experiments/logic-truth-table/
```

### 11.2 What It Demonstrates

The experiment demonstrates finite truth-table checking for implication, converse, inverse, and contrapositive. It checks that the original implication and contrapositive agree on every assignment of two Boolean variables, and that the original implication is not generally equivalent to its converse.

### 11.3 What It Does Not Replace

The code verifies a finite propositional truth table, but it does not replace the general discipline of proof writing. It helps build intuition, catch mistakes, and connect formulas to computation.

### 11.4 Commands

```powershell
cd C:\Users\lenovo\Desktop\UCSD\Mathematical-Foundations-for-AI-CS-Lab\mit-6.1200j\05-coding-experiments\logic-truth-table
python src\truth_table.py
python -m pytest
```

If pytest is not installed:

```powershell
python -m pip install pytest
```

Do not install automatically.

---

## 12. Tutor Interaction Log

This section is important. It will be updated after I discuss the lecture with ChatGPT.

Use this format:

```markdown
### Interaction 1: Date / Topic

Tutor question:

My answer:

Tutor correction / expansion:

Integrated note update:
```

For now, create the section and leave the first entry blank:

### Interaction 1: Lecture 1 initial understanding

Tutor question:

My answer:

Tutor correction / expansion:

Integrated note update:

---

## 13. My Additional Thoughts

This section is for any extra ideas I voluntarily provide.

Use this format:

```markdown
### Thought 1: Title

My thought:

Where it connects in the lecture:

How it should affect the final note:
```

### Thought 1: Title

My thought:

Where it connects in the lecture:

How it should affect the final note:

---

## 14. Final Note Readiness Checklist

The polished final note should only be created after:

- [x] Official content reconstruction is complete.
- [ ] I have answered tutor-guided questions.
- [ ] My misunderstandings have been corrected.
- [ ] Truth table and implication relationships are clear.
- [ ] Proof vs example vs computation is clear.
- [ ] Any personal thoughts have been integrated.
- [ ] Research connections are concise and not over-expanded.

Final note target:

```text
mit-6.1200j/01-lecture-notes/lecture-01-predicates-sets-proofs.md
```

Do not create this file yet.

