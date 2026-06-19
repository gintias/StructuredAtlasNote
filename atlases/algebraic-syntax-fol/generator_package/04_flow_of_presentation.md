---
title: "Theory Atlas — Objects, Dependencies, and Engines"
subtitle: "A navigational reference for the stack: universal algebra → presentation-neutral syntax → multi-sorted formal languages → first-order logic → binding → semantics → deduction → model theory. Objects, not proofs; what each consumes, yields, and links to."
tags: [atlas, reference, universal-algebra, free-algebra, syntax, many-sorted, first-order-logic, binding, semantics, descent, dependency-map]
---

# Theory Atlas — Objects, Dependencies, and Engines

## How to read this

This is an **object map**, not a treatise. Each entry is a mathematical object stated as *what it is*, *what it consumes*, *what it yields*, and *how it links* to its neighbours. No proofs. The only theorems that appear are **engines** — the few universal properties that power an entire section; these are marked ⚙ and get a fuller line. Cross-references in brackets `[Def 3.3]` point to *Many-Sorted First-Order Logic — Formal Theory Reference* (the air-tight note); unmarked claims are definitional.

**Entry format.**

> **`handle`** · Name — *one-line essence.*
> **needs** inputs/dependencies · **yields** what it makes available · **links** reduct-of / free-on / quotient-of / instance-of / feeds.

Handles in `backticks` are stable keys; the index at the end maps every handle to its part. Between major parts, a **synthesis graph** shows the internal wiring and the one or two objects handed downstream. The spine slogan throughout:

$$
\boxed{\text{free algebra builds }\textbf{terms}\;;\;\text{ inductive closure builds }\textbf{formulas}\;;\;\text{ UMP interprets both}\;;\;\text{ kernels measure collapse}\;;\;\text{ descent licenses quotients.}}
$$

One standing correction, load-bearing for the whole map: **formulas are not a sort.** The sorted signature carries only function symbols; relations, equality, connectives, and quantifiers build the *formula* layer as a separate recursively generated set over the term algebra [Warning 2.7]. "Syntax is a free algebra" is exact for terms and is recovered for formulas only by a deliberate algebraization (the propositional skeleton → Lindenbaum–Tarski, Part VIII).

---

## Master map

```mermaid
flowchart TD
    subgraph UA["I · Universal algebra (engine room)"]
        SIG["Σ — profiled signature"]
        FREE["T_Σ(X) — free algebra"]
        UMP["⚙ UMP"]
        CONG["θ — congruence / quotient"]
        SIG --> FREE --> UMP
        SIG --> CONG
    end
    subgraph PN["II · Presentation-neutral syntax"]
        ABS["abstract syntax = free object"]
        PRES["presentation + comparison iso"]
        TR["⚙ transfer"]
        ABS --> PRES --> TR
    end
    subgraph LANG["III · Language datum + term layer"]
        LDAT["L = (S, Func, Rel) + Var"]
        SIGL["Σ_L — functional reduct"]
        TERM["Term_L — free Σ_L-algebra"]
        LDAT --> SIGL --> TERM
    end
    subgraph FORM["IV · Formula layer (closure, not algebra)"]
        ATOM["Atom_L"]
        RAW["Form^raw_L"]
        ATOM --> RAW
    end
    subgraph BIND["V · Binding"]
        ALPHA["≡_α, Form_L"]
        CAS["capture-avoiding subst"]
    end
    subgraph OP["VI · Operational calculus"]
        SUB["⚙ substitution monad"]
        CTX["contexts T_Σ(X⊔H)"]
        CLO["coloured clone"]
        SUB --> CTX --> CLO
    end
    subgraph SEM["VII · Semantics"]
        STR["structure M + assignment a"]
        EV["ev = â (UMP instance)"]
        SAT["⊨ satisfaction"]
        STR --> EV --> SAT
    end
    subgraph QD["VIII · Quotient / descent"]
        DESC["⚙ descent criterion"]
        LT["Lindenbaum–Tarski"]
    end
    subgraph DED["IX · Deduction"]
        CALC["⊢ calculus"]
        SC["soundness / completeness"]
    end
    subgraph MT["X · Model theory"]
        THY["theories, models, types, LS"]
    end

    UMP --> ABS
    FREE --> TERM
    CONG --> CTX
    UMP --> SUB
    TERM --> ATOM
    RAW --> ALPHA
    TERM --> EV
    RAW --> SAT
    ALPHA --> SAT
    SUB --> CAS
    EV --> SAT --> SC
    CONG --> DESC --> LT
    RAW --> LT
    SC --> THY
    SAT --> THY
    PRES -.transports.-> TERM
    PRES -.transports.-> CTX
```

The edges that carry the integration: **`UMP` → everything interpretive** (it is the single source of recursion, substitution, evaluation, and transfer); **`Term_L` is literally an instance of `T_Σ(X)`** (the term layer *is* universal algebra, no adaptation); **the term→formula edge is a layer change** (free algebra to inductive closure), not another algebra.

---

# PART I · Universal Algebra — the engine room

*The self-contained algebra of sorted signatures and their free objects. No logic, no relations-as-primitives, no formulas. Hands up two things: the free algebra and the UMP.*

**`S`** · Sort set — *the index of typed universes.*
**needs** nothing (primitive) · **yields** the indexing for every sorted family below · **links** base of `w`, `Σ`, `X`, carriers.

**`w`** · Profile / word — *a finite list of sorts $w=(s_0,\dots,s_{n-1})\in S^{<\omega}$.*
**needs** `S` · **yields** the arity discipline (which inputs an operation consumes) · **links** the input side of every symbol in `Σ`; $A_w:=\prod_i A_{s_i}$.

**`Σ`** · Profiled signature — *typed operation symbols.*
**needs** `S`; a family $(\operatorname{Op}_{w,s})_{(w,s)\in S^{<\omega}\times S}$ of pairwise-disjoint symbol sets · **yields** the notion of `Σ-Alg`; the data the free algebra is built from · **links** in the logic instance this is exactly `Σ_L`, the functional reduct [Def 2.8] — *constants are the $w=()$ symbols, no separate primitive.*

**`Σ-Alg`** · Algebra — *a typed carrier interpreting every symbol.*
**needs** `Σ`; a sorted carrier $A=(A_s)$; an operation $f^{\mathbf A}:A_w\to A_s$ per symbol [Def 3.1] · **yields** the category objects homomorphisms live between · **links** *target* of evaluation; a *structure*'s algebraic reduct `M_alg` is one of these (Part VII).

**`hom`** · Homomorphism — *a sorted map commuting with all operations* [Def 3.2].
**needs** two `Σ-Alg`s · **yields** iso / embedding / kernel; composition · **links** determined by action on generators when the source is generated; the unique extension $\widehat g$ is the only hom out of a free algebra fixing generators.

**`⟨X⟩`** · Generated subalgebra — *least closed subcarrier containing $X$.*
**needs** a `Σ-Alg`; a subset family $X$ · **yields** finite-generation, the image of any hom · **links** = least fixed point of the one-step operation-closure; image of evaluation $\widehat g$ is $\langle g[X]\rangle$ — the bridge to the kernel quotient.

**`θ`** · Congruence — *an equivalence compatible with every operation.*
**needs** a `Σ-Alg` · **yields** the quotient `A/θ`; the descent obligation · **links** kernels are congruences; congruence-generated-by-a-relation is itself a least-closure construction; carrier of all collapse phenomena (Part VIII).

**`A/θ`** · Quotient algebra — *syntax modulo identifications* [Def, Part 8].
**needs** `Σ-Alg`; `θ` · **yields** representative-level operations, well-defined *because* `θ` is a congruence · **links** every "syntax mod equivalence" object (Lindenbaum–Tarski, term models, presented algebras) is an instance.

**`T_Σ(X)`** · **Free algebra** — *the syntax object.*
**needs** `Σ`; sorted generators $X$ · **yields** carrier = least sorted family closed under the formal operations and containing $X$; insertion `η`; **the UMP** · **links** unique up to unique generator-preserving iso; in the logic instance this is `Term_L` [Def 3.3]. *This is the central object of the entire stack.*

**`η`** · Generator insertion — *$\eta:X\to T_\Sigma(X)$, variables as atomic terms.*
**needs** `T_Σ(X)` · **yields** the comparison point for the UMP ($\widehat g\circ\eta=g$) · **links** mono; its image is the generating set.

> **`UMP`** ⚙ **ENGINE** · Universal mapping property [Def 3.3, Rmk 21.3]
> *Every sorted assignment $g:X\to A$ into any `Σ-Alg` extends to a **unique** hom $\widehat g:T_\Sigma(X)\to A$ with $\widehat g\circ\eta=g$:*
> $$\mathbf{Alg}(\Sigma)\big(T_\Sigma(X),\mathbf A\big)\;\cong\;\mathbf{Set}^S\big(X,\,U\mathbf A\big).$$
> **powers** structural induction (generators + closed-under-ops ⇒ all); structural recursion (define a hom by its generator values); **substitution** (target a free algebra, Part VI); **evaluation** (target a structure's reduct, Part VII); **transfer** (target another presentation, Part II); the **kernel quotient** (`first-iso`). One theorem, four downstream tools, distinguished only by the target.

**`induction / recursion`** · Structural principles — *the two faces of freeness.*
**needs** `UMP` (recursion) / generatedness (induction) · **yields** define-by-cases and prove-by-cases over terms · **links** induction needs only that $X$ generates; recursion needs freeness (unique reading) — the standing asymmetry.

**`ker`** · Evaluation kernel — *$\kappa_g=\ker(\widehat g)$, the terms $g$ identifies* [Def, Part 8].
**needs** an assignment $g:X\to A$; `UMP` · **yields** the measure of semantic collapse under one valuation · **links** a congruence on `T_Σ(X)`; its quotient is the generated subalgebra (next).

> **`first-iso`** ⚙ **ENGINE** · Kernel factorization
> $$T_\Sigma(X)\big/\kappa_g\;\cong\;\langle g[X]\rangle_{\mathbf A}.$$
> **says** every generated algebra is *syntax modulo the identifications an interpretation forces.* The universal hinge between free syntax and semantic structure: image = generated subalgebra, kernel = forced equations.

**`Clo(A)` / `SynClo(Σ)`** · Clones — *operation-level syntax* [§18.2].
**needs** `T_Σ(X)` on finite sorted generators (formal); a `Σ-Alg` (semantic) · **yields** superposition = substitution; the clone hom `SynClo(Σ) → Clo(A)` · **links** its kernel `Id(A)` is the *operation-level* analogue of `ker` (same operation under **all** valuations, vs. same value under one). Coloured = sort-profiled.

### ═══ I hands up ═══

```mermaid
flowchart LR
    SIG["Σ"] --> FREE["T_Σ(X) + η"]
    FREE --> UMP["⚙ UMP"]
    UMP --> R["recursion / substitution / evaluation / transfer"]
    SIG --> CONG["θ, A/θ"]
    UMP --> KER["ker → first-iso"]
    CONG --> KER
    FREE -.->|instance| TERM["Term_L (Part III)"]
    UMP -.->|powers| ALL["all interpretation (Parts VI–VII)"]
```

Two objects leave this room and never stop being used: **`T_Σ(X)`** (becomes `Term_L`, becomes contexts, becomes the propositional algebra) and **`UMP`** (becomes substitution, evaluation, transfer). Everything downstream is a choice of *what to map the free algebra into*.

---

# PART II · Presentation-Neutral Syntax

*Syntax is the abstract free object; trees, strings, tuples, de Bruijn codes, AST nodes are presentations of it. Hands up: the licence to define once and transport everywhere.*

**`abstract syntax`** · The invariant object — *= `T_Σ(X)` itself, no chosen carrier* [§14.1].
**needs** `Σ`, `X` · **yields** the definitions all presentations must agree on · **links** everything *definable from the algebra structure* lives here; addresses, substrings, pointers do **not**.

**`presentation`** · A faithful concrete model — *$(\mathbf P,\iota,\rho)$.*
**needs** a concrete `Σ-Alg` $\mathbf P$; generator insertion $\iota:X\to P$; the induced comparison hom $\rho:T_\Sigma(X)\to\mathbf P$ (by `UMP`) · **yields** a usable carrier (trees for addresses, strings for I/O) · **links** *faithful* iff $\rho$ is an iso; two faithful presentations meet via a unique generator-preserving iso $\theta:\mathbf P\cong\mathbf Q$.

**`Cov / interval / Hasse`** · Dependency order on a presentation — *subterm/covering structure when the carrier is addressable.*
**needs** a presentation exposing subterm positions (trees) · **yields** positions, occurrences, the subterm partial order, its Hasse diagram · **links** *presentation-bound* — does not transfer (see below); the relation-side constructions $R\mapsto R^+\mapsto\le_R\mapsto\operatorname{Cov}$ live here.

> **`transfer`** ⚙ **ENGINE** · Conjugation across presentations [§14, transfer principle]
> *Any invariant operation $F$ on abstract syntax transports to a presentation $\mathbf P$ by $F_{\mathbf P}=\rho\circ F\circ(\rho^{-1})^{\times n}$, and all comparison isos commute.*
> **says** prove once on whichever carrier is convenient; the result holds on all of them. **scope** carries operations, predicates, equality, induction, recursion, substitution, contexts. **excludes** addresses, substrings, parse stacks, pointer identity, DAG sharing, codes — these become theoretical only after an invariance theorem ties them back.

**`invariance criterion`** · The transfer/encoding boundary — *definable-from-structure vs. encoding-bound.*
**needs** `transfer` · **yields** a test: a notion transfers iff preserved by every generator-preserving iso · **links** the reason positions (`Cov`) need a *chosen* carrier — they fail the test; the honest seam between abstract syntax and implementation.

### ═══ II hands up ═══

```mermaid
flowchart LR
    ABS["abstract syntax = T_Σ(X)"] --> PRES["presentation (P, ι, ρ)"]
    PRES --> TR["⚙ transfer (conjugation)"]
    TR --> INV["invariance criterion"]
    INV --> CARRY["operations · subst · contexts — transport"]
    INV --> BOUND["positions · addresses — presentation-bound"]
    PRES -.->|faithful = ρ iso| ABS
```

Downstream this means: **every later object is defined on the abstract syntax**, and any time a concrete carrier appears (trees for binding positions, strings for parsing), `transfer` says it agrees. The one thing that genuinely needs a carrier — **positional surgery** — is quarantined by the invariance criterion and reappears only where binding and occurrences demand it (Part V).
