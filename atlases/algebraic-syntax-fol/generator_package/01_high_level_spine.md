---
title: "Theory Atlas — High-Level Spine v1"
subtitle: "Room-order spine for the atlas: universal algebra / algebraic syntax on the left, first-order logic on the right"
tags: [theory-atlas, spine, universal-algebra, algebraic-syntax, first-order-logic, toc, obsidian]
obsidian-compatible-latex: true
status: "high-level spine only; no object entries; no proofs; no density rules"
---

# Theory Atlas — High-Level Spine v1

This is the room-order spine only.

No object entries, no theorem exposition, no proof sketches, no density instructions.

---

# PART I · Universal Algebra and Algebraic Syntax

## I.0 · Sorting convention

1. One-sorted display convention
2. Many-sorted / profiled wrapper
3. Sort-indexed families
4. Profile-correct maps
5. Typed syntax as sort-correct free syntax

---

## I.1 · Signatures and operation data

1. Operation symbols
2. Arities
3. Nullary operation symbols
4. Generator sets versus constants
5. Sorted operation profiles
6. Reducts and expansions

---

## I.2 · Algebras and homomorphisms

1. Algebra carriers
2. Interpreted operations
3. Sorted carriers
4. Profiled operation interpretation
5. Homomorphism preservation
6. Isomorphisms and generator-preserving isomorphisms

---

## I.3 · Subalgebras and generated structure

1. Closed subsets / subuniverses
2. Subalgebras
3. Generated subalgebras
4. Finitary stage closure
5. Homomorphic images
6. Generatedness versus freeness

---

## I.4 · Kernels, congruences, and quotients

1. Kernel of a homomorphism
2. Congruence relations
3. Congruence-generated relations
4. Quotient algebras
5. Quotient projections
6. Factorization through quotients
7. First isomorphism theorem

---

## I.5 · Free algebras and the UMP

1. Generator insertion
2. Free algebra on generators
3. Universal mapping property
4. Homomorphic extension
5. Uniqueness over generators
6. Generatedness of free algebras
7. Uniqueness up to unique generator-preserving isomorphism
8. Sorted UMP

---

## I.6 · Raw term algebras

1. Formal term formation
2. Variable terms
3. Nullary-symbol terms
4. Compound terms
5. Formal constructor operations
6. Term algebra as free algebra
7. Syntax equality versus semantic equality
8. Unique readability
9. Structural induction
10. Structural recursion

---

## I.7 · Constructor presentations and free-syntax certification

1. Constructor systems
2. Candidate carriers
3. No-junk / generatedness
4. No-confusion / unique decomposition
5. Constructor injectivity
6. Comparison map from the abstract term algebra
7. Freeness criterion for concrete syntax carriers

---

## I.8 · Concrete syntax carriers

1. Recursive expression syntax
2. Tree syntax
3. Addressed syntax trees
4. Tuple and tagged-tuple syntax
5. String syntax and parsing hygiene
6. DAG and implementation carriers
7. Concrete carrier versus invariant syntax object

---

## I.9 · Presentation-neutral syntax and transfer

1. Abstract free syntax
2. Faithful presentations
3. Canonical over-generator isomorphism
4. Presentation transfer
5. Transfer by conjugation
6. Presentation-invariant constructions
7. Presentation-bound data

---

## I.10 · Substitution as syntax-valued evaluation

1. Syntax-valued assignments
2. Substitution extension
3. Identity substitution
4. Composition of substitutions
5. Kleisli law
6. Substitution on sorted syntax
7. Evaluation-substitution compatibility
8. Homomorphism absorption
9. Four-corner calculus

---

## I.11 · Contexts, holes, and plugging

1. Hole variables
2. Hole-extended syntax
3. One-hole contexts
4. Multi-hole contexts
5. Plugging as substitution at holes
6. Induced context operations
7. Repeated holes and linear contexts
8. Context substitution laws

---

## I.12 · Trees, positions, extraction, and replacement

1. Tree positions
2. Subtree extraction
3. Context extraction from a position
4. Master decomposition
5. Replacement at a position
6. Tree-relative data versus carrier-free context object
7. Address arithmetic under plugging

---

## I.13 · Typed contexts and sort-correct filling

1. Typed holes
2. Context profiles
3. Output sort of a context
4. Sort-correct filling
5. Typed extraction
6. Typed replacement
7. Profiled context composition
8. Context category by sorts

---

## I.14 · Syntax clone and superposition

1. Fixed-arity term sets
2. Projections as variable terms
3. Superposition as simultaneous substitution
4. Clone laws as substitution laws
5. Presentation transfer as clone isomorphism
6. Many-sorted syntax clone by profiles

---

## I.15 · Templates and context operations

1. Terms with argument variables
2. Templates with parameters
3. Contexts with holes
4. Hole-variable / argument-variable comparison
5. Template actions on syntax
6. Context actions on syntax
7. Context closure of relations

---

## I.16 · Evaluation into target algebras

1. Target algebras
2. Generator assignments into targets
3. Term evaluation
4. Evaluation as homomorphic extension
5. Evaluation image
6. Generated semantic subalgebra
7. Sorted evaluation
8. Build-then-evaluate versus evaluate-then-build

---

## I.17 · Semantic collapse and quotient comparison

1. Evaluation kernel
2. Semantic equality under one assignment
3. Generated image as quotient of syntax
4. First-isomorphism comparison for evaluation
5. Local valuation collapse
6. Operation-level collapse
7. Identities as all-assignments equality
8. Typed equations within a common sort

---

## I.18 · Quotient syntax and descent

1. Syntax modulo congruence
2. Descent of maps
3. Descent of operations
4. Descent of substitution
5. Descent of context operations
6. Descent of evaluation
7. Compatibility as well-definedness
8. Substitution-stable quotient syntax

---

## I.19 · Algebraic-syntax synthesis

1. Free syntax object
2. Concrete presentation layer
3. Internal syntax-operation layer
4. Semantic evaluation layer
5. Kernel / image / quotient layer
6. Descent layer
7. Map-type ledger
8. Equality ledger
9. Left-side hands-up map

---

# PART II · First-Order Logic

## II.0 · Logic-side standing convention

1. Logic developed as logic
2. Universal-algebra transfer only at exact construction points
3. Single-sorted display with sorted/profiled variants where needed
4. Term layer separated from formula layer
5. Binding treated as a new layer

---

## II.1 · First-order language data

1. Sorts or one domain sort
2. Variable supply
3. Function symbols
4. Constant symbols
5. Relation symbols
6. Equality symbol
7. Logical symbols
8. Functional reduct
9. Relation profiles

---

## II.2 · Terms

1. Variable terms
2. Constant-symbol terms
3. Function-symbol terms
4. Term formation
5. Term sorting / object sorts
6. Term algebra for the functional reduct
7. Term induction and recursion
8. Term substitution
9. Term support / variables occurring in a term

---

## II.3 · Atomic formulas

1. Equality atoms
2. Relation atoms
3. Term tuples as inputs to atoms
4. Sorted equality atoms
5. Relation profiles and sort-correct atom formation
6. Atom layer as the first formula-producing layer

---

## II.4 · Raw formulas

1. Atomic formulas as base cases
2. Boolean connectives
3. Quantifier formation
4. Formula generation
5. Formula trees / constructor view
6. Formula induction
7. Formula recursion
8. Formula layer not identical to term algebra

---

## II.5 · Variables, occurrence, and binding

1. Variable occurrences
2. Free occurrences
3. Bound occurrences
4. Free-variable set
5. Sentences
6. Fresh variables
7. Binding scope
8. Renaming boundaries

---

## II.6 · Alpha-equivalence

1. Bound-variable renaming
2. Alpha-equivalence relation
3. Capture conditions
4. Formulas modulo alpha-equivalence
5. Alpha-compatible operations
6. Descent of formula operations to alpha-classes

---

## II.7 · Term substitution inside formulas

1. Term substitution at term leaves
2. Substitution into atomic formulas
3. Substitution through connectives
4. Substitution through quantifiers
5. Capture-avoidance
6. Admissibility conditions
7. Substitution lemma boundary

---

## II.8 · Structures and assignments

1. Carrier/domain data
2. Sorted carrier families
3. Function-symbol interpretation
4. Constant-symbol interpretation
5. Relation-symbol interpretation
6. Equality interpretation
7. Variable assignments
8. Assignment updates
9. Algebraic reduct of a structure

---

## II.9 · Term denotation

1. Denotation of variables
2. Denotation of constants
3. Denotation of function-symbol terms
4. Term evaluation in the algebraic reduct
5. Assignment dependence
6. Locality of term denotation
7. Compatibility with term substitution

---

## II.10 · Satisfaction

1. Satisfaction of equality atoms
2. Satisfaction of relation atoms
3. Satisfaction of Boolean combinations
4. Satisfaction of quantified formulas
5. Assignment update for quantifiers
6. Satisfaction of sentences
7. Locality of satisfaction
8. Compatibility with alpha-equivalence

---

## II.11 · Semantic consequence

1. Truth in a structure
2. Model of a set of sentences
3. Semantic consequence
4. Validity
5. Satisfiability
6. Elementary equivalence preview
7. Theory of a structure

---

## II.12 · Deductive calculi

1. Formula schemata
2. Inference rules
3. Derivation objects
4. Assumptions
5. Provability
6. Rule closure
7. Structural induction on derivations
8. Substitution instances of rules

---

## II.13 · Soundness and completeness

1. Soundness
2. Consistency
3. Maximal consistent sets
4. Henkin constants / witnesses
5. Term model construction
6. Truth lemma
7. Completeness
8. Compactness

---

## II.14 · Theories

1. Sets of sentences
2. Deductive closure
3. Semantic closure
4. Complete theories
5. Consistent theories
6. Extensions of theories
7. Theory morphisms / reducts / expansions
8. Generated theories

---

## II.15 · Term models and definable quotients

1. Closed terms
2. Provable equality on terms
3. Term quotient by theory
4. Interpretation of function symbols on term classes
5. Interpretation of relation symbols on term classes
6. Well-definedness by congruence / compatibility
7. Canonical model / term model

---

## II.16 · Lindenbaum--Tarski quotients

1. Provable equivalence of formulas
2. Formula quotient by provable equivalence
3. Boolean operations on equivalence classes
4. Quantifier operations on equivalence classes
5. Descent of logical constructors
6. Relation to theories and completeness

---

## II.17 · Model-theoretic layer

1. Substructures
2. Generated substructures
3. Homomorphisms and embeddings
4. Elementary embeddings
5. Diagrams
6. Types
7. Omitting / realizing types
8. Löwenheim--Skolem layer
9. Ultraproduct layer

---

# PART III · Cross-Spine Synthesis

## III.1 · Engine ledger

1. Generated closure
2. Unique readability
3. UMP extension
4. Presentation transfer
5. Syntax-valued evaluation
6. Context plugging
7. Semantic evaluation
8. Kernel collapse
9. Quotient descent
10. Rule closure

---

## III.2 · Map-type ledger

1. Generator insertion
2. Presentation comparison
3. Parser
4. Substitution
5. Context operation
6. Evaluation
7. Homomorphism
8. Quotient projection
9. Descended map
10. Derivation map / proof transform

---

## III.3 · Equality taxonomy

1. Raw syntax equality
2. Presentation equality
3. Transferred equality
4. Alpha-equivalence
5. Semantic equality under assignment
6. Equality in a structure
7. Provable equality
8. Quotient equality
9. Operation equality
10. Definitional equality in a presentation

---

## III.4 · Where universal algebra enters logic

1. Functional reduct of a language
2. Term formation as free algebra
3. Term denotation as homomorphic extension
4. Term substitution as syntax-valued extension
5. Term model quotient by provable equality
6. Descent checks for quotient-level syntax
7. Closure patterns for theories and derivations

---

## III.5 · Final dependency maps

1. Left-side algebraic-syntax map
2. Right-side logic map
3. Targeted UA-transfer map
4. Equality/descent map
5. Final atlas map of maps

---

# End of spine
