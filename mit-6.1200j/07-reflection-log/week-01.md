# Week 01 Reflection Log

## Goal

Build the foundation for proof-based mathematical thinking in computer science.

## Planned Tasks

- Read the syllabus and understand the role of MIT 6.1200J.
- Write the course positioning note.
- Study Lecture 1: predicates, sets, and proofs.
- Build the first proof pattern library.
- Implement the first small coding experiment: truth table and implication verifier.
- Reflect on the difference between understanding a statement and proving it.

## Key Reflection Questions

1. What does it mean to prove something rigorously?
2. Why is proof different from intuition?
3. How can computation help reveal structure without replacing proof?
4. How does proof discipline support trustworthy AI and reliable systems?
5. What mathematical habits should I build from the first week?

## Lecture 1 Learning Mode

Lecture 1 should not be treated as a finished summary before learning.  
The correct workflow is:

1. Read the official lecture description.
2. Create a guided study scaffold.
3. Watch the lecture actively.
4. Fill in definitions, examples, truth tables, and confusions.
5. Run the small coding experiment.
6. Reflect on proof vs intuition vs computation.
7. Only then generate the final lecture note.

The goal is to build mathematical habits, not to outsource understanding.

## Lecture 1 Working Note Mode

Lecture 1 is maintained as a working note first.  
The official lecture content is reconstructed before discussion.  
Then tutor-guided questions, my answers, corrections, and additional thoughts are added through later interactions.  
Only after that should a polished final lecture note be generated.
## Interaction 1 Reflection: Proof, Explanation, and Reliability

The first tutor interaction clarified three distinctions:

1. Proof vs explanation:
   - proof establishes validity;
   - explanation establishes intelligibility.

2. Mathematical proof vs engineering reliability:
   - finite tests do not prove universal claims;
   - engineering reliability requires explicit risk, domain, uncertainty, and failure assumptions.

3. Material implication vs causality:
   - `$P \to Q$` is not a causal claim;
   - predicate implication can often be read as a satisfaction-set inclusion;
   - causality requires stronger structure such as intervention, counterfactual dependence, or mechanism.

## Interaction 2 Formal Refinement

This refinement clarified that:

- $\Gamma \vdash \varphi$ is usually shorthand for $\Gamma \vdash_S \varphi$, derivability in a chosen proof system $S$.
- $\vdash$ and $\models$ are metatheoretic relations, not object-language formulas.
- first-order formulas with free variables require variable assignments for semantic satisfaction;
- failing to give a proof is weaker than proving non-derivability;
- model-theoretic models and machine learning models use the word "model" differently.
