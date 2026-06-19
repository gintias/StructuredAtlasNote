---
title: "Theory Atlas — Math Density Template"
subtitle: "How much mathematical content each room should contain"
tags: [theory-atlas, density-template, generation-rules, universal-algebra, first-order-logic, syntax, obsidian]
obsidian-compatible-latex: true
---

# Theory Atlas — Math Density Template

This file controls **how much mathematics** each TOC item should receive when generating the atlas.

It does not decide the order of topics. The high-level spine decides order. This file decides **density, selection, bundling, graph scope, and stopping points**.

The target is a dense object-level atlas, not a textbook, not a proof compendium, and not a giant dependency database.

$$
\boxed{\text{full detail} = \text{precise selected objects + exact engines + local maps, not maximal expansion}.}
$$

---

# 0. Core principle

Each TOC item should become a **room**.

A room is a local mathematical development with a limited payload:

```text
orientation
selected objects
one central engine
small result bundle
hands-up graph
handoff
```

The room should answer four questions:

```text
What objects now exist?
What engine makes them move?
What maps or equalities must be typed carefully?
What gets handed forward?
```

A room should not try to answer every possible question about the topic.

---

# 1. Density tiers

Not every TOC item gets the same treatment. Assign each room a density tier before generating it.

## 1.1 Small room

Use for definitions, boundary layers, conventions, or transitional material.

**Typical payload:**

```text
3–5 object entries
0–1 engine callout
0–1 result bundle
1 small graph, optional
1 handoff sentence
```

**Use when:**

- the topic introduces notation or a lightweight distinction;
- the topic is necessary but not a main construction engine;
- the room mostly prepares the next room.

Examples:

```text
Variables versus constants
Reducts and expansions
Map-type discipline
Equality taxonomy
```

---

## 1.2 Standard room

Use for most atlas rooms.

**Typical payload:**

```text
5–10 object entries
1 central engine callout
1 compact result bundle
1 hands-up graph
1 handoff sentence
```

**Use when:**

- the topic has one primary mathematical move;
- several objects are introduced and then used immediately;
- the room exports a clear downstream object, map, or construction.

Examples:

```text
Signatures and algebras
Free algebras and the UMP
Substitution as syntax-valued evaluation
First-order terms
Structures and assignments
Satisfaction
```

---

## 1.3 Large room

Use sparingly, only when the topic has two tightly coupled moves that should stay together.

**Typical payload:**

```text
10–14 object entries
1–2 engine callouts
1–2 compact result bundles
1 hands-up graph, possibly with two subgraphs
1 explicit internal checkpoint
1 handoff sentence
```

**Use when splitting would damage the mathematical continuity.**

Examples:

```text
Concrete presentations and transfer
Contexts, holes, and plugging
Evaluation, kernels, and generated images
Quotients and descent
Binding and capture-avoidance
```

---

## 1.4 Split condition

Split the room if any of the following happen:

```text
more than 14 object entries
more than 2 central engines
hands-up graph exceeds about 8 nodes
more than 10 meaningful graph edges
one room contains two unrelated narrative moves
logic is being bent to fit a UA story
one-sorted and many-sorted material both need full treatment
```

$$
\boxed{\text{If the graph becomes a spiderweb, the room is too large.}}
$$

---

# 2. What counts as an object entry

Object entries are for mathematical objects that the reader may need to reference later.

Use an object entry for:

```text
primitive data
constructed carriers
maps
relations
quotients
canonical operations
schemas/templates/contexts
semantic structures
closure operators
named equivalence relations
```

Do **not** use object entries for:

```text
ordinary explanatory prose
minor hypotheses
proof tricks
examples that are not reused
one-time notation
obvious components already visible in a displayed datum
```

An object entry should usually include:

```text
handle · name · short essence
formal datum or extensional form
needs · yields · links
```

Example shape:

```md
**`T_\Omega(X)`** · Term carrier — raw syntax generated from variables and operation symbols.

$$
T_\Omega(X)=\langle X\cup\Omega_0\rangle_{\text{formal constructors}}
$$

**needs** signature `\Omega`, generator set `X`  
**yields** term algebra `\mathbf T_\Omega(X)`, induction, recursion, substitution  
**links** becomes `Term_L` for the function-symbol reduct of a first-order language.
```

No global `type` field. The displayed datum and prose identify the kind of object.

---

# 3. Object-handle discipline

Every reusable object should have a stable handle.

## 3.1 Good handles

Use compact, canonical handles:

```text
Ω
Σ
S
X
A
T_Ω(X)
η_X
Sub_Ω(X,Y)
Ctx_n(X)
κ_g
θ
A/θ
q_θ
L
Term_L
Form_L
M
s ⊨_M φ
Th(M)
LT(T)
```

## 3.2 Handle rules

A handle should be:

```text
short enough to recur
mathematically standard when possible
local if the object is local
not overloaded across layers unless explicitly explained
```

When the same symbol appears at different layers, say so.

Example:

```text
f(t_1,…,t_n)        syntax constructor
f^A(a_1,…,a_n)      operation value in an algebra
f^M                 interpretation in a first-order structure
```

## 3.3 Map handles

Important maps should always display source and target.

Good:

$$
\widehat\sigma:\mathbf T_\Omega(X)\to\mathbf T_\Omega(Y)
$$

Bad:

```text
σ acts on terms.
```

The atlas should be strict about map typing because most errors in this subject are domain/codomain confusions.

---

# 4. What counts as an engine

An engine is a reusable mathematical move, not merely an important theorem.

A theorem becomes an engine only when it powers downstream construction.

## 4.1 Core engine test

Call something an engine only if it does at least two of the following:

```text
extends data from generators
constructs a new object canonically
transfers structure across presentations
defines a recursive operation
licenses quotient-level operations
explains why a diagram commutes
reappears in several later rooms
```

## 4.2 Standard engines for this atlas

Use these as the central engine callouts when they become active:

```text
UMP extension
constructor-generation / no-junk no-confusion
canonical presentation transfer
substitution as syntax-valued evaluation
plugging as substitution at holes
context composition
evaluation as homomorphic extension
first-isomorphism image/kernel comparison
quotient descent
closure under rules
capture-avoiding substitution
truth recursion
term-model construction
Lindenbaum–Tarski quotienting
```

## 4.3 Non-engines

Do not call these engines unless a room specifically uses them to move forward:

```text
an isolated definition
an example
an arbitrary proposition
background notation
advanced theory not used by the spine
```

Avoid distracting detours. In particular, general clone-lattice and Galois-connection theory should not enter the main line unless the TOC explicitly requests a synthesis room about it.

---

# 5. Result bundles

A result bundle is a compressed list of facts needed to move forward.

Use a result bundle when the facts are load-bearing but do not deserve separate engine treatment.

Example:

```md
> [!result] Core quotient facts
> - Kernels of homomorphisms are congruences.
> - Quotient operations are well-defined exactly under compatibility.
> - A homomorphism factors through `A/θ` iff `θ ⊆ ker h`.
> - The first isomorphism identifies `A/ker h` with `im(h)`.
```

Do not expand proofs unless the proof itself is the object of the room.

$$
\boxed{\text{bundle connective facts; spotlight engines.}}
$$

---

# 6. Graph density and edge discipline

Graphs are local dependency maps, not global encyclopedias.

A graph should usually show:

```text
objects introduced in the room
the central engine edge
the payload handed forward
```

## 6.1 Graph size limits

Default graph budget:

```text
4–8 nodes
4–10 edges
1 central path
0–2 dotted instance/comparison edges
edge labels only where they clarify the engine
```

Avoid:

```text
more than 10 nodes
cross-room global overlays
everything pointing to everything
multiple unrelated engines in one graph
unlabelled dense arrows
```

## 6.2 Edge meanings

Use edge types consistently.

```text
solid edge       construction, dependency, or handoff
labelled edge    engine-powered move
dotted edge      instance, specialization, comparison, or presentation mirror
subgraph         local room only
```

Example:

```mermaid
flowchart LR
    Omega["Ω"] --> T["T_Ω(X)"]
    X["X"] --> T
    T -->|"⚙ UMP"| Eval["evaluation / substitution / recursion"]
    TermL["Term_L"] -. "instance" .-> T
```

## 6.3 Edge economy test

Before adding an edge, ask:

```text
Does this edge encode a real construction, dependency, engine, or instance relation?
Would removing it make the room harder to understand?
Is it local to this room?
```

If the answer is no, omit it.

---

# 7. Room-type templates

Different TOC items require different density patterns.

---

## 7.1 Universal-algebra object room

Use for rooms like signatures, algebras, homomorphisms, subalgebras, congruences, quotients.

**Payload:**

```text
6–10 object entries
1 preservation or compatibility engine
1 result bundle
1 hands-up graph
```

**Include:**

```text
formal data
operation profiles
map typing
compatibility/equality condition
what gets exported downstream
```

**Avoid:**

```text
general structure theory not used later
variety theory unless explicitly needed
long theorem chains
```

---

## 7.2 Free-syntax / UMP room

Use for free algebra, term algebra, generator insertion, recursion, evaluation, substitution.

**Payload:**

```text
5–8 object entries
1 UMP engine callout
1 result bundle: uniqueness, generatedness, recursion/induction
1 graph centered on the UMP triangle
```

**Required objects:**

```text
X
η_X
T_Ω(X)
mathbf T_Ω(X)
g:X→A
ev_g
```

**Required engine:**

```text
assignment on generators → unique homomorphic extension
```

**Avoid:**

```text
concrete tree/string details before freeness is established
semantic examples that make syntax look value-dependent
```

---

## 7.3 Concrete-presentation room

Use for trees, strings, tuples, expressions, syntax trees, concrete carriers.

**Payload:**

```text
6–12 object entries
1 constructor-certification engine
1 transfer result bundle
1 graph showing abstract free object ↔ concrete presentations
```

**Include:**

```text
carrier
insertion map
constructor maps
generatedness / no-junk
unique decomposition / no-confusion
comparison map
canonical over-generator isomorphism
```

**Avoid:**

```text
claiming trees/strings are literally the free algebra
reproving all syntax operations separately for every presentation
implementation-specific details unless they affect freeness or parsing
```

---

## 7.4 Substitution room

Use when developing substitution as a syntax operation.

**Payload:**

```text
5–8 object entries
1 engine: substitution = evaluation into syntax
1 result bundle: identity, composition, evaluation compatibility
1 graph showing X → T(Y), T(X) → T(Y)
```

**Required maps:**

$$
\sigma:X\to T_\Omega(Y),
\qquad
\widehat\sigma:T_\Omega(X)\to T_\Omega(Y).
$$

**Include:**

```text
identity substitution
Kleisli composition
evaluation-substitution square
renaming as special case
```

**Avoid:**

```text
text replacement language without homomorphic extension
capture-avoidance discussion before binding exists
```

---

## 7.5 Context / hole / plugging room

Use for contexts, holes, templates, context composition, replacement.

**Payload:**

```text
8–12 object entries
1–2 engines: plugging = substitution at holes; context composition
1 result bundle: extraction, replacement, context closure
1 hands-up graph with holes/context/template flow
```

**Required objects:**

```text
E_n
T_Ω(X ⊔ E_n)
C[s_1,…,s_n]
P_C
one-hole context
context composition
```

**Include:**

```text
hole variables versus ordinary variables
plugging map
tree extraction only as a concrete presentation of invariant context
context closure of congruence
```

**Avoid:**

```text
turning contexts into a separate theory detached from substitution
excessive tree-address arithmetic unless the room is explicitly about trees
```

---

## 7.6 Evaluation / kernel / image room

Use for semantic interpretation of algebraic syntax.

**Payload:**

```text
6–10 object entries
1 engine: evaluation as homomorphic extension
1 engine or result bundle: first-isomorphism comparison
1 graph showing syntax → image and syntax/kernel ≅ image
```

**Required objects:**

```text
g:X→B
ev_g
im(ev_g)
⟨g[X]⟩_B
κ_g
T_Ω(X)/κ_g
```

**Include:**

```text
syntax equality versus semantic equality
generated image = evaluation image
kernel = semantic collapse
first isomorphism theorem as comparison engine
```

**Avoid:**

```text
confusing one-assignment kernel with an equational theory
jumping from algebraic evaluation to full FOL satisfaction too early
```

---

## 7.7 Quotient / descent room

Use for syntax modulo congruence, quotient operations, descended maps.

**Payload:**

```text
6–10 object entries
1 engine: compatibility = descent
1 result bundle: quotient projection, factorization, induced operations
1 graph showing operation/map commuting with quotient projection
```

**Required objects:**

```text
θ ∈ Con(T)
q_θ or nat_θ
T/θ
F descends to F̃
compatibility condition
```

**Include:**

```text
representative-independence test
substitution on quotients when stable
fully invariant congruence only if schematic substitution closure matters
```

**Avoid:**

```text
quotient equality as representative equality
assuming every syntax map descends automatically
```

---

## 7.8 Many-sorted wrapper room

Use when a construction must be made profile-aware.

**Payload:**

```text
4–8 object entries
0–1 engine, usually the same as single-sorted but sort-indexed
1 small graph or table showing single-sorted → sorted replacement
```

**Include:**

```text
sort set S
sorted family X=(X_s)
profile f:s_1…s_n→s
component maps h_s
sorted term family T_Σ(X)_s
typed context profile (s_1,…,s_n)⇒s
```

**Rule:**

Present the one-sorted version first when clearer, then immediately give the sorted/profiled wrapper when it matters.

Do not treat many-sortedness as a late FOL-only topic.

$$
\boxed{\text{many-sortedness is a profile discipline, not a new narrative stage}.}
$$

---

## 7.9 First-order logic room

Use for the logic half.

**Payload:**

```text
5–10 logic-native object entries
0–1 targeted UA insertion
1 logic-native engine or recursion/semantics result
1 local hands-up graph
```

**Include:**

```text
ordinary logical role first
formal datum second
UA transfer only where exact
```

**Logic-first rule:**

A logic room must still read correctly if the universal-algebra half were removed.

Good:

```text
Terms are object-denoting expressions of the language.
UA insertion: the term set is the free algebra on variables for the functional reduct.
```

Bad:

```text
Formulas are basically a universal algebra, so logic is just UA.
```

## UA insertion limit

For a logic room:

```text
0 UA notes = fine
1 targeted UA note = normal
2 UA notes = okay only for terms/substitution/term models
3+ UA notes = probably overfitting
```

---

# 8. Bundle versus expand

Expand only when the room's purpose is to introduce the mechanism.

Bundle when the mechanism is standard and only needed as support.

## 8.1 Expand

Expand these when first introduced:

```text
UMP
constructor-generation criterion
presentation transfer
substitution as syntax-valued evaluation
plugging as substitution at holes
evaluation/kernel/image comparison
compatibility/descent
truth recursion
capture-avoidance
closure under rules
term model / canonical model construction
```

## 8.2 Bundle

Bundle these unless the TOC names them directly:

```text
routine closure properties
identity/composition proofs
kernel-is-congruence proof
quotient well-definedness proof
standard induction proof
routine diagram commutativity
minor equivalences between presentations
```

## 8.3 Omit or defer

Do not include in the main line unless explicitly requested:

```text
full clone lattice theory
Pol–Inv / Id–Mod as major developments
Birkhoff theorem
Maltsev conditions
advanced categorical algebra
effectivity/parsing algorithms beyond hygiene conditions
implementation details not needed for freeness
```

These can appear later as optional synthesis or external appendices, but they should not distract from the atlas spine.

---

# 9. Formula density

Formal notation should expose the object, not flood the room.

Default per standard room:

```text
one displayed datum per selected object when helpful
one displayed formula for the central engine
one displayed result bundle
one graph
```

Avoid stacking many formulas with no prose between them.

Use formulas for:

```text
object data
map source/target
universal property
compatibility condition
quotient definition
semantic recursion
commuting square equation
```

Do not use formulas for decorative restatement.

---

# 10. Warning density

Warnings are useful, but too many warnings make the atlas defensive.

Default:

```text
0–1 warning per room
2 only if the room is a known confusion zone
```

High-value warning zones:

```text
constants versus variables
syntax equality versus semantic equality
trees/strings as presentations, not literal syntax
substitution versus evaluation
context plugging versus text replacement
quotient equality versus representative equality
FOL equality atom versus meta-level equality
binding and capture
```

Warning format:

```md
> [!warning] Layer distinction
> `f(t)` as formal syntax and `f^A(a)` as semantic operation value are different objects.
```

---

# 11. Handoff discipline

Every room should end by naming what it hands forward.

Good handoff:

```text
This room hands forward the free term algebra, the UMP, and the recursion principle. The next room uses these to define substitution without choosing a concrete syntax carrier.
```

Bad handoff:

```text
We have discussed free algebras.
```

The handoff should name:

```text
objects exported
engine exported
next use
```

---

# 12. Final checklist for a generated room

Before accepting a generated room, check:

```text
[ ] Does the room have one clear mathematical move?
[ ] Are object entries curated rather than exhaustive?
[ ] Does every reusable object have a stable handle?
[ ] Are map domains and codomains displayed?
[ ] Is the central engine placed after its inputs exist?
[ ] Are supporting facts bundled rather than sprawled?
[ ] Is the hands-up graph local and readable?
[ ] Are edge meanings consistent?
[ ] Does the handoff name what leaves the room?
[ ] If this is a logic room, does it remain logic-first?
[ ] If UA appears in logic, is the insertion exact and necessary?
[ ] If many-sortedness appears, is it a profile wrapper rather than a separate detour?
```

$$
\boxed{
\text{A good atlas room is precise enough to use, small enough to retain, and connected enough to hand forward.}
}
$$
