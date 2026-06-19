---
title: "Theory Atlas — Generation Grammar"
subtitle: "How to stage the atlas: object rooms, engines in flow, hands-up graphs, and targeted transfer notes."
tags:
  - theory-atlas
  - generation-instructions
  - formatting
  - presentation-flow
  - objects
  - engines
  - graphs
  - obsidian
---

# Theory Atlas — Generation Grammar

This file records the intended **generation grammar** for the Theory Atlas. It is not the mathematical spine itself and not a replacement for the source notes. It explains how the mathematical material should be staged, paced, visualized, and handed forward in the final atlas.

The atlas should read like a sequence of **mathematical rooms**.

Each room introduces a curated set of objects, places the relevant engine exactly where it starts doing work, shows a compact hands-up graph, and then hands forward the objects/capabilities that downstream sections need.

The goal is not to produce a database, theorem compendium, or maximal dependency web. The goal is a navigable mathematical atlas:

> Here are the objects in play.  
> Here is the engine that makes them move.  
> Here is what this section exports downstream.  
> Now we go to the next layer.

---

# 1. What the final atlas should feel like

The atlas should be **curated, staged, and readable**.

It should not read as:

```text
Definitions
Definitions
Definitions
Engines
Results
Huge graph
```

It should read as:

```text
room orientation
selected object entries
engine callout exactly where it matters
small result bundle, only if load-bearing
hands-up graph
handoff sentence
```

Each section should answer four questions:

```text
What objects were introduced?
What engine fired?
What now exists that did not exist before?
What gets carried forward?
```

The governing unit is therefore not a “chapter” in the usual expository sense, and not a database section. It is a **room**: a local mathematical environment with a finite payload.

---

# 2. The five context files and their roles

## 2.1 `theory_atlas-FLOW_OF_PRESENTATION.md`

This is the **pacing model**.

Its role is to show how the note should move locally. A section should breathe:

```text
section title
short italic orientation
selected object entries
engine callout in context
maybe one or two consequences or secondary objects
hands-up graph
handoff sentence
```

The engine is not isolated in a detached “engines” chapter. It is inserted **inside the flow**, after the relevant objects have been introduced and exactly before the consequences start.

For example, the universal algebra room introduces objects such as:

```text
Σ
Σ-Alg
hom
T_Σ(X)
η
```

Then the `UMP` engine appears, because all of its inputs are now on the table. Only after that does the room talk about recursion, substitution, evaluation, transfer, kernels, or first-isomorphism readings.

**Takeaway:** use this file for local choreography: how much material goes in one section, where the engine is placed, where the hands-up graph appears, and how the section hands off.

---

## 2.2 `theory_atlas-MATH-OUTLINE.md`

This is the **mathematical coverage / dependency source**.

It answers:

- what objects belong;
- what the global development order is;
- which objects are core, supporting, or downstream;
- which engines are load-bearing;
- which universal-algebra transfer points are legitimate;
- where the logic spine must remain logic-first.

It determines the mathematical material, not the final visual density.

It tells us that the atlas must cover, at a minimum, the major blocks:

```text
signature
algebra
homomorphism
generated subalgebra
congruence
quotient
free algebra
UMP
presentations
transfer
substitution
contexts
clones
evaluation
kernel
descent
language
terms
atoms
formulas
binding
alpha
semantics
deduction
theories
Lindenbaum–Tarski
model theory
```

But these should not appear as a flat catalogue. They must be staged into rooms by the flow grammar.

**Takeaway:** use this file to decide what belongs and in what mathematical order.

---

## 2.3 `theory_atlas-OBJECT_ENTRY-ANATOMY.md`

This is the **single-object entry grammar**.

An object entry is not just a name and prose gloss. It should display the object as a datum whenever possible.

Each object entry should answer:

```text
What is the object extensionally?
What data constitutes it?
What does it need?
What does it yield?
What does it link to?
What role does it play downstream?
```

A weak entry says:

```text
A signature is a collection of operation symbols.
```

A better atlas entry says:

```md
**`\Sigma`** · Profiled signature — typed operation symbols.

$$
\Sigma=\big(S,(\operatorname{Op}_{w,s})_{(w,s)\in S^{<\omega}\times S}\big)
$$

**needs** sort set `S`, profiles `w`  
**yields** `\Sigma`-algebras, free algebras, functional reducts  
**links** constants are symbols in `\operatorname{Op}_{(),s}`; in logic this becomes `\Sigma_L`.
```

The displayed datum matters. The object is not merely explained; it is **presented**.

There should be no global `type` field. The formal datum itself should reveal the mathematical species.

**Takeaway:** use this file for the internal anatomy of every selected object entry: handle, name, essence, displayed datum, then `needs / yields / links`.

---

## 2.4 renamed graph-format file

This is the **graph grammar**.

Its role is not to decide the content, but to govern how dependency maps are drawn.

The graph conventions are:

```text
solid edge    = construction / dependency
labelled edge = engine-powered move
dotted edge   = instance / specialization / presentation comparison
subgraph      = local room, not whole universe
```

Graphs should be clean, local, and sparse. They should not attempt to show every possible relation. They should usually answer one question:

```text
What does this section hand up?
```

or:

```text
What engine moves us from these objects to those objects?
```

or:

```text
Where is this object an instance of an earlier object?
```

They should not answer:

```text
How does every concept in the entire atlas relate to every other concept?
```

That produces spiderwebs and destroys the point.

**Takeaway:** use this file for visual dependency-map conventions: clean maps, engines on edges, dotted instance edges, and compact hands-up diagrams.

---

## 2.5 `theory_atlas_slice_sample.md`

This is the **worked style sample**.

It demonstrates the intended output at small scale. Its role is to show the final rhythm in action:

```text
orientation
curated objects
engine in flow
hands-up graph
handoff
```

It is not meant to settle all mathematical content. It is a formatting and pacing sample for generating the real atlas.

**Takeaway:** use this file as the closest model for how a finished slice should read.

---

# 3. The section unit

The final atlas should be generated section-by-section according to this template.

```text
1. Name the room.
2. Say what the room is for in 2–4 lines.
3. Introduce the selected objects.
4. Use object entries with:
   handle · name · essence
   displayed datum
   needs · yields · links
5. Insert the central engine where its inputs have just appeared.
6. Add only the result bundle needed to justify the movement.
7. Add a hands-up graph.
8. End with a handoff sentence.
```

A section is successful if a reader can say:

```text
This room built X.
It used engine E.
It hands forward Y.
The next room needs Y.
```

---

# 4. Object entries

Object entries should be concise but mathematically inspectable.

Use the following shape:

```md
**`handle`** · Name — one-line essence.

$$
\text{formal datum / construction / defining equation}
$$

**needs** dependencies  
**yields** what the object makes available  
**links** reduct-of / free-on / quotient-of / instance-of / feeds
```

Use handles in backticks. Use displayed LaTeX for formal data. Use Obsidian-compatible block math:

```md
$$
...
$$
```

Avoid global taxonomic fields such as:

```text
type: set
$type$: algebra
species: relation
```

The object’s datum and role should carry that information.

---

# 5. Engines

Engines are not just important theorems. They are **moves**.

An engine should be placed exactly where it starts doing work.

Use this shape:

```md
> **`engine-handle`** ⚙ ENGINE · Engine name
>
> Short mathematical statement of the mechanism.
>
> $$
> \text{central formula / universal property / descent condition}
> $$
>
> **drives** the step it powers  
> **powered by** the result or property underneath  
> **enables** downstream constructions
```

The engine should appear after the objects it consumes have been introduced.

For example, `UMP` should appear after `\Sigma`, `\Sigma`-algebras, `T_\Sigma(X)`, and `\eta` have appeared. Then its downstream uses become visible: recursion, substitution, evaluation, and transfer.

Engines should not be listed in a detached catalogue. They are the verbs that move the section forward.

---

# 6. Hands-up graphs

A hands-up graph summarizes what leaves the room.

It should be local and digestible, not exhaustive.

It should show:

```text
objects introduced in this section
the central engine
the downstream payload
```

A universal-algebra room might hand up:

```text
Σ
T_Σ(X)
UMP
ker / first-iso
Term_L as later instance
substitution/evaluation/transfer as later uses
```

It should not include all of first-order logic, model theory, every quotient, every map, or every future equality notion.

The graph is a “what leaves the room” diagram.

---

# 7. Graph grammar

## 7.1 Solid edges

Use solid edges for construction or dependency.

```mermaid
flowchart LR
    SIG["Σ"] --> ALG["Σ-Alg"]
    SIG --> FREE["T_Σ(X)"]
```

Meaning: the target object is built from or depends on the source object.

---

## 7.2 Labelled engine edges

Use labelled edges when an engine powers the transition.

```mermaid
flowchart LR
    FREE["T_Σ(X)"] -->|"⚙ UMP"| EV["evaluation"]
```

Meaning: this edge is not merely dependency; it is an engine-driven move.

---

## 7.3 Dotted edges

Use dotted edges for instance, specialization, or presentation comparison.

```mermaid
flowchart LR
    FREE["T_Σ(X)"] -. "instance" .-> TERM["Term_L"]
```

Meaning: `Term_L` is an instance/specialization of the earlier abstract object, not just a later object in a causal chain.

---

## 7.4 Subgraphs

Use subgraphs only when they make a room legible.

```mermaid
flowchart LR
    subgraph UA["Universal algebra room"]
        SIG["Σ"] --> FREE["T_Σ(X)"]
        FREE -->|"⚙ UMP"| USE["recursion · substitution · evaluation"]
    end
```

Subgraphs should not become giant containers full of everything. Use them to frame a local room.

---

# 8. Object density

Each room should include a **load-bearing curated set** of objects.

Do not include every possible object just because it exists in the source notes. The atlas is not complete by enumeration; it is complete by functional coverage.

For example, a universal-algebra engine room might include:

```text
S
w
Σ
Σ-Alg
hom
⟨X⟩
θ
A/θ
T_Σ(X)
η
ker
Clo / SynClo
```

That is enough to make the room function. Additional objects should be included only if they are needed for the engine, the handoff, or a later dependency.

---

# 9. What “full detail” means

Full detail does **not** mean:

```text
include every theorem
include every definition
include every edge
include every relation
make every graph maximal
```

Full detail means:

```text
for every selected object, give its extensional form
for every selected engine, say exactly what it consumes and powers
for every section, say exactly what it hands forward
for every graph, encode only the relevant local dependency
```

So full detail is precision, not maximal inclusion.

---

# 10. The logic-half rule

The logic half must be developed as logic.

Universal algebra should appear only where an already-developed algebraic engine actually powers a logical construction.

Do not force logic to look like universal algebra.

The pattern is:

```text
logic introduces its own primitive data
logic motivates the object in its own terms
then, at the exact construction point, insert the UA transfer note if appropriate
```

Example:

```text
A first-order language has variables, constants, function symbols, relation symbols, equality, and logical symbols.
Terms are object-denoting expressions.
Terms are generated from variables/constants by function application.
UA transfer: the term set is the free algebra on variables for the function-symbol signature.
Then logic continues to atoms, formulas, satisfaction, deduction, theories, and models.
```

The UA transfer is not a gloss and not a metaphor. It is a precise invocation of a previously developed engine.

But not every logical object has such an entry point. If no specific UA engine powers the construction, do not insert one.

---

# 11. Example section skeleton

```md
# PART I · Universal Algebra — the engine room

*The self-contained algebra of signatures, algebras, and free objects. No logic yet. This room hands up the free algebra and the UMP.*

**`\Sigma`** · Profiled signature — typed operation symbols.

$$
\Sigma=\big(S,(\operatorname{Op}_{w,s})_{(w,s)}\big)
$$

**needs** `S`, profiles  
**yields** `\Sigma`-algebras, free syntax  
**links** constants are nullary operation symbols.

---

**`\mathbf A`** · `\Sigma`-algebra — carrier interpreting every symbol.

$$
\mathbf A=\big(A,(f^{\mathbf A})_{f\in|\Sigma|}\big)
$$

**needs** `\Sigma`  
**yields** targets for interpretation  
**links** structures later have algebraic reducts of this form.

---

> **`UMP`** ⚙ ENGINE · Universal mapping property
>
> Every assignment of generators into a target algebra extends uniquely to a homomorphism.
>
> $$
> \operatorname{Hom}_{\Sigma}(T_{\Sigma}(X),A)
> \cong
> \operatorname{Set}^{S}(X,UA)
> $$
>
> **powers** recursion, substitution, evaluation, and transfer.

```mermaid
flowchart LR
    SIG["Σ"] -->|"construct"| FREE["T_Σ(X)"]
    FREE -->|"⚙ UMP"| USE["recursion · substitution · evaluation · transfer"]
    FREE -. "instance" .-> TERM["Term_L"]
```

**Hands up.** This room exports `T_Σ(X)` and `UMP`. Everything downstream that interprets syntax uses this mechanism.
```

---

# 12. What to avoid

Avoid a final atlas that looks like:

```text
Part I
  Definitions
  Definitions
  Definitions
  Engines
  Results
  Maps
Part II
  Definitions
  Definitions
  Definitions
  Engines
  Results
  Maps
```

That is too taxonomic.

Also avoid:

```text
one massive master graph
dense edge overlays
everything pointing to everything
UA arrows all over logic
logic treated as a UA-shaped object
```

That is too synthetic and too forced.

The target is:

```text
curated object room
engine move
hands-up graph
handoff
next room
```

That is the intended atlas grammar.
