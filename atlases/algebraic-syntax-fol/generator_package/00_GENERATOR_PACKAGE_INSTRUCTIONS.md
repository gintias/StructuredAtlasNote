---
title: "Theory Atlas — Generator Package Instructions"
subtitle: "Use this file as the front door for generating the final Theory Atlas from this package."
tags: [theory-atlas, generator-package, instructions, universal-algebra, algebraic-syntax, first-order-logic, obsidian]
obsidian-compatible-latex: true
status: "authoritative package instructions"
---

# Theory Atlas — Generator Package Instructions

This package is intended to be self-contained. A user should be able to attach the files in this folder and prompt:

```text
Generate the complete Theory Atlas as a single Obsidian-compatible Markdown note, following 00_GENERATOR_PACKAGE_INSTRUCTIONS.md as authoritative.
```

The final atlas should be a dense, object-level mathematical atlas moving from **universal algebra / algebraic syntax** into **first-order logic**.

It should not be a textbook, proof compendium, database dump, or maximal dependency graph. It should read as a sequence of mathematical rooms: selected objects, a local engine, a compact hands-up graph, and a handoff.

---

# 0. Core task

Generate the final **Theory Atlas** as a single Obsidian-compatible Markdown note.

The atlas has three movements:

```text
PART I   · Universal algebra and algebraic syntax
PART II  · First-order logic, developed as logic
PART III · Cross-spine synthesis and exact transfer ledger
```

The left side of the spine is **universal algebra / algebraic syntax**. It is self-contained. It is not first-order logic.

The right side of the spine is **first-order logic**. It must be developed faithfully as logic: language, terms, atoms, formulas, binding, substitution, semantics, deduction, theories, and models.

Universal algebra enters the logic half only at exact construction points where logic itself uses an algebraic engine.

$$
\boxed{\text{logic first in the logic half; UA only where it genuinely powers the construction.}}
$$

---

# 1. Included files and roles

Read the files in this order.

## 1.1 Master controls

| Package file | Role | Use |
|---|---|---|
| `01_high_level_spine.md` | Authoritative room-order spine. | Controls TOC/order. Do not add major rooms unless mathematically necessary. |
| `02_math_density_template.md` | Density and stopping rules. | Controls how much content per room, when to bundle, when to split, and when to stop. |
| `03_generation_grammar.md` | Global room grammar. | Controls the room model: orientation → objects → engine → hands-up graph → handoff. |

## 1.2 Style and formatting controls

| Package file | Role | Use |
|---|---|---|
| `04_flow_of_presentation.md` | Local pacing model. | Shows how rooms breathe: curated objects, engine in flow, graph after relevant material, handoff. |
| `05_entry_anatomy_object_format.md` | Object-entry anatomy. | Controls entries. Do not use a global `type` field. Displayed datum and prose carry species. |
| `06_graph_format.md` | Graph grammar. | Controls Mermaid maps: clean local graphs, labelled engine edges, dotted instance/specialization edges, no spiderwebs. |
| `07_slice_sample.md` | Positive worked sample. | Closest example of final output feel. It is a style target, not the content spine. |

## 1.3 Mathematical sources for Part I

| Package file | Role | Use |
|---|---|---|
| `10_algebraic_syntax_index_and_master_graph.md` | Navigation layer for algebraic source files. | Use to understand how the single-sorted, context/descent, and many-sorted files fit together. |
| `11_algebraic_syntax_master_commuting_atlas.md` | Single-sorted algebraic syntax source. | Primary source for UMP, transfer, substitution, contexts, evaluation, kernels, quotients, descent. |
| `12_algebraic_syntax_core_skeleton.md` | Compressed algebraic-syntax skeleton. | Use to verify object/engine coverage for the algebraic syntax layer. Despite title, treat it primarily as algebraic syntax preparation, not final FOL exposition. |
| `13_clone_context_descent_skeleton.md` | Context, clone, and descent source. | Use for syntax clone, templates, contexts, plugging, context composition, congruence closure, build–evaluate navigation, and descent. |
| `14_many_sorted_basic_skeleton.md` | Basic many-sorted algebraic syntax source. | Use for sorted signatures, sorted algebras, sorted UMP, typed substitution, typed contexts, typed quotients. |
| `15_many_sorted_commuting_atlas.md` | Many-sorted commuting diagram source. | Use as the profiled mirror of the single-sorted commuting atlas. |

---

# 2. Files intentionally excluded

Do not reconstruct or request the omitted files unless the user explicitly asks.

The following are intentionally excluded from the active generator package:

```text
old MATH-OUTLINE files
advanced clone / Galois-connection theory skeletons
long full treatises
older draft spines
```

Reason: they are useful historically, but they tend to pull generation toward maximal expansion or general universal algebra rather than the intended atlas.

The final atlas may mention clone/context machinery because it is part of algebraic syntax. But it should not expand into general clone theory, Pol–Inv, Id–Mod, pp-definability, or Birkhoff theory unless the prompt explicitly asks.

If a source file contains advanced panels at the tail end, treat them as background only. The main line is:

```text
free syntax
→ faithful presentations
→ substitution / contexts
→ evaluation
→ kernels / quotients
→ descent
→ targeted FOL transfer
```

---

# 3. Conflict-resolution order

When files conflict, resolve in this order:

1. `00_GENERATOR_PACKAGE_INSTRUCTIONS.md`.
2. `01_high_level_spine.md` for room order.
3. `02_math_density_template.md` for content volume and stopping rules.
4. `03_generation_grammar.md` for room structure.
5. `04_flow_of_presentation.md`, `05_entry_anatomy_object_format.md`, `06_graph_format.md`, and `07_slice_sample.md` for local presentation.
6. Mathematical source files `10`–`15` for content.

Latest clarified principle wins over older wording in source files.

---

# 4. Final atlas unit: the room

Every TOC item becomes a **room**.

A standard room has this shape:

```text
room title
short orientation paragraph
curated object entries
engine callout exactly where it starts doing work
small result bundle if needed
hands-up graph
handoff sentence
```

The room should answer:

```text
What objects now exist?
What engine makes them move?
What maps/equalities require careful typing?
What gets handed forward?
```

A room is not a database category. It is a local mathematical environment with a limited payload.

---

# 5. Object-entry rules

Use object entries for mathematical objects that will be referenced downstream.

A normal object entry should have:

```md
**`handle`** · Name — one-line essence.

$$
\text{formal datum / extensional form}
$$

**needs** dependencies · **yields** outputs · **links** neighbouring objects / later uses.
```

Do not use a global `type` line.

The displayed datum and prose should make clear whether the entry is a set, sorted family, algebra, map, relation, quotient, closure operator, syntactic carrier, semantic object, etc.

Good entries are mathematically inspectable. Avoid mere glosses.

Bad:

```text
A signature is a collection of operation symbols.
```

Better:

```md
**`\Sigma`** · Profiled signature — operation symbols sorted by input profile and output sort.

$$
\Sigma=\big(S,(\operatorname{Op}_{w,s})_{(w,s)\in S^{<\omega}\times S}\big)
$$

**needs** `S`, profiles `w` · **yields** `\Sigma`-algebras, free algebras · **links** constants are symbols in `\operatorname{Op}_{(),s}`.
```

---

# 6. Engine rules

Engines are mechanisms, not ordinary definitions.

An engine should be called out only when it powers a step in the development.

Typical engines:

```text
UMP / homomorphic extension
presentation transfer
substitution as syntax-valued evaluation
plugging as substitution at holes
first-isomorphism collapse
quotient descent
closure under derivation rules
truth recursion
Henkin construction / completeness
```

An engine callout should say:

```text
what it consumes
what it produces
what theorem/property powers it
what downstream construction it enables
```

Engines should appear inside the flow, not in a detached engine catalogue.

The engine appears after its inputs have been introduced and before its consequences are used.

---

# 7. Result-bundle rules

Do not expand every theorem.

Use compact result bundles when several facts are needed only as connective tissue.

Example:

```md
### Core results

- Kernels of homomorphisms are congruences.
- Quotient operations are well-defined exactly under compatibility.
- A homomorphism factors through a quotient iff the quotient relation lies inside its kernel.
```

Pull out a result as its own named engine only when it drives multiple downstream constructions.

No proof blocks unless the user explicitly asks for proofs.

---

# 8. Graph rules

Use Mermaid graphs as local dependency maps.

They should be clean, sparse, and readable.

Graph conventions:

```text
solid edge          = construction / dependency
labelled edge       = engine-powered move
dotted edge         = instance / specialization / comparison
subgraph            = local room, not whole universe
```

Avoid:

```text
spiderwebs
whole-atlas graphs inside local rooms
edges for vague thematic associations
graphs with more than about 8 nodes or 10 meaningful edges
```

A hands-up graph should show what the room exports downstream, not everything the topic touches.

---

# 9. Many-sorted handling

Many-sortedness is a structural wrapper, not a late FOL appendix.

Use this rule:

```text
single-sorted display first when clearer;
then immediately give the sorted/profiled wrapper where profile discipline matters.
```

Do not quarantine many-sortedness at the end of the logic half.

The many-sorted move is:

```text
set X                         → family (X_s)
carrier A                     → family (A_s)
operation A^n → A             → profiled operation ∏ A_{s_i} → A_s
map A → B                     → family (A_s → B_s)_s
term set T(X)                 → family (T(X)_s)_s
congruence θ                  → family (θ_s)_s
quotient A/θ                  → family (A_s/θ_s)_s
context                       → output sort + typed holes
```

The many-sorted material belongs mostly inside Part I as universal algebra / typed algebraic syntax. It is not first-order logic by itself.

---

# 10. Logic-half discipline

The logic half must read as legitimate first-order logic even if Part I were deleted.

Develop logic from its own primitives:

```text
language
terms
atomic formulas
raw formulas
binding
alpha-equivalence
capture-avoiding substitution
structures
assignments
term denotation
satisfaction
semantic consequence
deduction
theories
Lindenbaum–Tarski quotient
models
```

Use UA only at exact transfer points:

```text
term formation = free algebra on variables for the functional reduct
term denotation = homomorphic extension into the algebraic reduct of a structure
term substitution = syntax-valued homomorphic extension
term model / quotient syntax = quotient and descent machinery
Lindenbaum–Tarski = deliberate algebraization of formulas modulo logical equivalence/provable equivalence
```

Do not force UA onto every logical object.

Important boundary:

$$
\boxed{\text{terms are the direct free-algebra instance; formulas require a separate formula-constructor layer.}}
$$

Relation symbols do not produce terms. Equality atoms are not raw syntax equality. Binding is not ordinary term algebra. Formula substitution requires capture control.

---

# 11. Density rules

Use `02_math_density_template.md` as authoritative, but the short version is:

```text
small room:     3–5 object entries, 0–1 engine
standard room:  5–10 object entries, 1 central engine
large room:     10–14 object entries, 1–2 engines
split room:     more than 14 entries, more than 2 engines, or graph becomes a spiderweb
```

Full detail means:

```text
precise selected objects
exact engines
local maps and equalities
clean handoff
```

Full detail does not mean:

```text
every theorem
every proof
every edge
every possible side topic
```

---

# 12. Obsidian and LaTeX rules

Use Obsidian-compatible Markdown.

Use display math with:

```md
$$
...
$$
```

Use standard LaTeX macros such as:

```tex
\operatorname{Hom}
\operatorname{Con}
\operatorname{im}
\ker
\langle - \rangle
```

Avoid custom HTML.

Mermaid diagrams are allowed.

Do not rely on nonstandard LaTeX packages.

---

# 13. Final output requirements

The generated note should include:

1. a brief opening orientation;
2. a master development map;
3. Part I rooms following the high-level spine;
4. Part II rooms following the high-level spine;
5. Part III synthesis ledgers:
   - engine ledger;
   - map-type ledger;
   - equality taxonomy;
   - exact UA-transfer ledger;
   - final dependency map.

Do not include a bibliography unless requested.

Do not write about the package itself in the final atlas.

Do not explain that you are following these instructions. Just generate the atlas.

---

# 14. One-line prompt

Use this prompt with the package:

```text
Generate the complete Theory Atlas as a single Obsidian-compatible Markdown note, following 00_GENERATOR_PACKAGE_INSTRUCTIONS.md as authoritative.
```
