---
title: "Theory Atlas — Objects, Engines, and the Development Map"
subtitle: "A navigational reference for the stack: universal algebra → presentation-neutral syntax → multi-sorted formal languages → first-order logic → binding → semantics → deduction → model theory. Objects (nouns), engines (the mechanisms that drive each step), and a skeletal development map."
tags: [atlas, reference, universal-algebra, free-algebra, syntax, many-sorted, first-order-logic, binding, semantics, descent, dependency-map]
---

# Theory Atlas — Objects, Engines, and the Development Map

## How to read this

Three registers, kept visually distinct.

- **Objects** — the *nouns*. Each is stated as *what it is · what it needs · what it yields · how it links*. No proofs.
- **Engines** ⚙ — the *mechanisms* that drive a significant step in the development. An engine names a **capability** (interpret, transfer, collapse), says **what step it drives** on the map, **what powers it** (the result underneath, summarized — never a full proof), and **what it enables** downstream. Engines are the verbs; they are what let you move.
- **Results** — the smaller theorems that are the connective tissue between objects. Bundled into a one-line summary per section; only pulled out when load-bearing.

Each part carries a **section map** (objects as nodes, engine-driven moves as labelled edges); the whole thing resolves into a **master development map** at the end. Cross-references `[Def 3.3]` point to *Many-Sorted First-Order Logic — Formal Theory Reference*.

The spine, as capabilities rather than theorems:

$$
\boxed{\textbf{construct}\ \text{free syntax}\;\Rightarrow\;\textbf{interpret}\ \text{it anywhere}\;\Rightarrow\;\textbf{transfer}\ \text{across carriers}\;\Rightarrow\;\textbf{collapse}\ \text{by kernels}\;\Rightarrow\;\textbf{descend}\ \text{to quotients}.}
$$

Standing correction, load-bearing throughout: **formulas are not a sort of the functional signature** $\Sigma_{\mathcal L}$. That signature carries only function symbols; relations and equality form atoms, while connectives and quantifiers generate a separate formula layer [Warning 2.7]. Raw formulas may themselves be viewed as a free constructor algebra after introducing a separate formula-constructor signature [Defs 4.5–4.6], but that is an additional construction, not part of the term algebra. The propositional and Lindenbaum–Tarski algebras in Part VIII are further, deliberate algebraizations.

---

## Master development map

Universal algebra sits at the **origin** on the left; the development flows rightward. UA is not "above" the logic — it is the source the rest is drawn out of. Bold edges are engine-driven steps.

```mermaid
flowchart LR
    subgraph UA["I–II · UNIVERSAL ALGEBRA + presentation-neutral syntax (the source)"]
        direction TB
        SIG["Σ"] -->|"⚙ free construction"| FREE["T_Σ(X)"]
        FREE -->|"⚙ interpretation (UMP)"| CAP["recursion · substitution · evaluation"]
        FREE -->|"⚙ transfer"| PRES["any presentation"]
        SIG --> CONG["θ, A/θ"]
        FREE -->|"⚙ kernel factorization"| GEN["generated algebra = syntax / equations"]
        CONG --> GEN
    end

    UA -->|"Σ ↦ Σ_L"| TERM["III · Term_L<br/>(instance of T_Σ(X))"]
    TERM -->|"layer change<br/>(closure, not Σ_L-algebra)"| FORM["IV · Atom, Form^raw"]
    FORM --> BIND["V · ≡_α, capture-avoiding subst"]

    UA -->|"⚙ interpretation"| OP["VI · substitution monad ·<br/>contexts · clones"]
    TERM --> OP

    TERM -->|"⚙ interpretation<br/>(target = structure)"| SEM["VII · evaluation, ⊨"]
    FORM --> SEM
    BIND --> SEM

    UA -->|"⚙ descent"| QD["VIII · congruence / quotient /<br/>Lindenbaum–Tarski"]
    FORM --> QD

    SEM --> DED["IX · ⊢, soundness,<br/>Henkin completeness"]
    QD --> DED
    DED --> MT["X · model theory<br/>compactness, LS, types"]
    SEM --> MT

    classDef src fill:#eef,stroke:#557;
    class UA src;
```

Three edges carry the whole integration: **`Σ ↦ Σ_L`** (the term layer *is* UA, by instantiation — no adaptation); **`Term_L → Atom`** is a *layer change* from the free $\Sigma_{\mathcal L}$-algebra to a separately generated formula system; and **`interpretation`** is the one engine reused with three targets — another free algebra (substitution), a structure (evaluation), another presentation (transfer).

---

# PART I · Universal Algebra — the source

*The self-contained algebra of sorted signatures and their free objects. No relations-as-primitives, no formulas. It exports two capabilities — construct and interpret — plus the collapse machinery.*

## Objects

**`S`** · Sort set — *the index of typed universes.*
**needs** nothing (primitive) · **yields** the indexing for every sorted family · **links** base of `w`, `Σ`, `X`, carriers.

**`w`** · Profile / word — *a finite list of sorts $w\in S^{<\omega}$.*
**needs** `S` · **yields** the arity discipline · **links** input side of every symbol; $A_w:=\prod_i A_{s_i}$.

**`Σ`** · Profiled signature — *typed operation symbols $(\operatorname{Op}_{w,s})$.*
**needs** `S`; pairwise-disjoint symbol sets · **yields** the notion of `Σ-Alg`, the data free construction consumes · **links** in the logic instance this is `Σ_L`, the functional reduct [Def 2.8] — *constants are the $w=()$ symbols.*

**`Σ-Alg`** · Algebra — *a typed carrier interpreting every symbol* [Def 3.1].
**needs** `Σ`; carrier $(A_s)$; $f^{\mathbf A}:A_w\to A_s$ per symbol · **yields** the targets interpretation maps into · **links** a structure's algebraic reduct `M_alg` is one of these (Part VII).

**`hom`** · Homomorphism — *sorted map commuting with all operations* [Def 3.2].
**needs** two `Σ-Alg`s · **yields** iso / embedding / kernel · **links** out of a free algebra, the *only* hom fixing generators is the unique extension $\widehat g$.

**`T_Σ(X)`** · **Free algebra** — *the syntax object.*
**needs** `Σ`; sorted generators $X$ · **yields** carrier = least sorted family closed under the formal operations and containing $X$; insertion `η` · **links** unique up to unique generator-preserving iso; in the logic instance, `Term_L` [Def 3.3]. *The central object of the entire stack.*

**`η`** · Generator insertion — *$\eta:X\to T_\Sigma(X)$.*
**needs** `T_Σ(X)` · **yields** the comparison point $\widehat g\circ\eta=g$ · **links** mono; image is the generating set.

**`⟨X⟩`** · Generated subalgebra — *least closed subcarrier containing $X$.*
**needs** a `Σ-Alg`; subset family $X$ · **yields** finite generation; image of any hom · **links** = image of evaluation $\widehat g$; the codomain of `kernel factorization`.

**`θ` / `A/θ`** · Congruence / quotient — *operation-compatible equivalence, and syntax modulo it.*
**needs** a `Σ-Alg`; `θ` · **yields** representative-level operations · **links** kernels are congruences; the carrier of all collapse (Part VIII); well-definedness is the `descent` engine.

**`ker`** · Evaluation kernel — *$\kappa_g=\ker(\widehat g)$, the terms one valuation identifies.*
**needs** an assignment $g:X\to A$ · **yields** the measure of semantic collapse · **links** a congruence on `T_Σ(X)`; input to `kernel factorization`.

**`Clo(A)` / `SynClo(Σ)`** · Clones — *operation-level syntax* [§18.2].
**needs** `T_Σ(X)` on finite generators; a `Σ-Alg` · **yields** superposition = substitution; the clone hom `SynClo→Clo(A)` · **links** kernel `Id(A)` = same operation under *all* valuations (vs. `ker`, same value under *one*).

## Development

> ⚙ **ENGINE · Construct** — *building syntax from a signature.*
> **drives** `Σ` ⟶ `T_Σ(X)` (the step from "symbols" to "an actual algebra of expressions").
> **powered by** the least-fixed-point closure of the formal operations over $X$ (existence) together with freeness (no-confusion ⇒ unique reading).
> **enables** everything below — there is no syntax to interpret until this fires.

> ⚙ **ENGINE · Interpret** — *mapping syntax into any target.* **The hinge of the whole stack.**
> **drives** `T_Σ(X)` ⟶ recursion, substitution, evaluation, transfer (the step from "have syntax" to "use syntax").
> **powered by** the **UMP** [Def 3.3, Rmk 21.3]: every sorted $g:X\to A$ extends to a *unique* hom $\widehat g$ with $\widehat g\circ\eta=g$, i.e. $\mathbf{Alg}(\Sigma)(T_\Sigma(X),\mathbf A)\cong\mathbf{Set}^S(X,U\mathbf A)$.
> **enables** the same engine with three targets — another free algebra ⟶ **substitution** (VI); a structure ⟶ **evaluation** (VII); another presentation ⟶ **transfer** (II). One mechanism, three capabilities.

> ⚙ **ENGINE · Collapse (kernel factorization)** — *identifying generated structure with syntax-mod-equations.*
> **drives** `ev` ⟶ `⟨X⟩` (the step from "interpret terms" to "every generated algebra *is* a quotient of syntax").
> **powered by** first-iso: $T_\Sigma(X)/\kappa_g\cong\langle g[X]\rangle_{\mathbf A}$.
> **enables** term models, presented algebras, Lindenbaum–Tarski (VIII), and the Henkin model (IX).

**Results (bundled).** *Generated subalgebra = least operation-closure* (so `⟨X⟩` is a fixed-point object). *Induction/recursion asymmetry* — induction needs only that $X$ generates; recursion needs freeness (unique reading) — this is exactly the gap `Construct` must close. *Kernels are congruences* (so `ker` feeds `Collapse`). *Quotient operations are well-defined iff `θ` is a congruence* (the `descent` obligation, Part VIII, in seed form).

## Map

```mermaid
flowchart LR
    SIG["Σ"] -->|"⚙ construct"| FREE["T_Σ(X) + η"]
    FREE -->|"⚙ interpret"| SUB["substitution (→VI)"]
    FREE -->|"⚙ interpret"| EV["evaluation (→VII)"]
    FREE -->|"⚙ interpret"| TR["transfer (→II)"]
    G["assignment g"] --> EV
    EV -->|"ker"| KER["κ_g"]
    KER -->|"⚙ collapse"| GEN["⟨X⟩ = T_Σ(X)/κ_g"]
    SIG --> CONG["θ, A/θ"]
    CONG --> GEN
    FREE -.->|instance| TERML["Term_L (III)"]
```

---

# PART II · Presentation-Neutral Syntax

*Syntax is the abstract free object; trees, strings, tuples, de Bruijn codes are presentations of it. It exports one capability: define once, use on every carrier.*

## Objects

**`abstract syntax`** · The invariant object — *= `T_Σ(X)`, no chosen carrier* [§14.1].
**needs** `Σ`, `X` · **yields** the definitions all presentations must agree on · **links** everything *definable from the algebra structure* lives here; addresses, substrings, pointers do not.

**`presentation`** · A faithful concrete model — *$(\mathbf P,\iota,\rho)$.*
**needs** a concrete `Σ-Alg` $\mathbf P$; insertion $\iota:X\to P$; the induced comparison hom $\rho:T_\Sigma(X)\to\mathbf P$ · **yields** a usable carrier (trees for positions, strings for I/O) · **links** *faithful* iff $\rho$ is an iso; two faithful presentations meet via a unique generator-preserving iso.

**`Cov / Hasse`** · Dependency order on a carrier — *subterm/covering structure, when addressable.*
**needs** a presentation exposing positions (trees) · **yields** positions, occurrences, the subterm order · **links** *presentation-bound* — does not transfer; home of the relation constructions $R\mapsto R^+\mapsto\le_R\mapsto\operatorname{Cov}$.

## Development

> ⚙ **ENGINE · Transfer (conjugation)** — *moving definitions across carriers.*
> **drives** `abstract syntax` ⟶ any `presentation` (the step from "one invariant definition" to "it holds on trees, strings, tuples alike").
> **powered by** rigidity: any two faithful presentations are uniquely isomorphic over $X$, so an invariant $F$ transports by $F_{\mathbf P}=\rho\circ F\circ(\rho^{-1})^{\times n}$ and all comparison isos commute.
> **enables** proving operations, induction, recursion, substitution, contexts *once*, on whichever carrier is convenient (VI), and frees the logic from caring what a term "really is."

**Results (bundled).** *Faithful = comparison iso* (the criterion for a presentation to count). *Invariance criterion* — a notion transfers iff preserved by every generator-preserving iso; **positions/addresses fail it**, which is exactly why the dependency order `Cov` is quarantined to a chosen carrier and reappears only where binding needs occurrences (V).

## Map

```mermaid
flowchart LR
    ABS["abstract syntax = T_Σ(X)"] -->|"⚙ transfer"| PRES["presentation (P, ι, ρ)"]
    PRES -->|"faithful = ρ iso"| ABS
    PRES --> CARRY["operations · subst · contexts<br/>(transport)"]
    PRES --> BOUND["positions · Cov<br/>(presentation-bound)"]
    ABS -.->|is| TERML["Term_L (III)"]
```

---

# PART III · Language Datum and Term Layer

*The first logic-specific data. The functional fragment is an exact instance of Part I; relations are held back for atomic formulas in Part IV.*

## Objects

**`L`** · Many-sorted first-order signature — *the nonlogical vocabulary.*
**needs** a sort set `S` · **yields** families $\operatorname{Func}_{\mathcal L,w,s}$ and $\operatorname{Rel}_{\mathcal L,w}$ · **links** function symbols have profiles $w\to s$; relation symbols have input profiles $w$ but no output sort; constants are the $()\to s$ function symbols [Defs 2.1–2.2].

**`Var`** · Variable supply — *the sorted generators of terms.*
**needs** `S` · **yields** pairwise-disjoint infinite sets $(\operatorname{Var}_s)_{s\in S}$ · **links** infinitude supplies fresh variables for binding; disjointness makes a variable's sort recoverable [Def 2.4].

**`Σ_L`** · Functional reduct — *the algebraic signature extracted from `L`.*
**needs** the function-symbol part of `L` · **yields**
$$
\Sigma_{\mathcal L}=\big(S,(\operatorname{Func}_{\mathcal L,w,s})_{(w,s)}\big)
$$
· **links** is exactly `Σ` from Part I; relation and logical symbols are deliberately absent [Def 2.8].

**`Rel_L`** · Relational profile family — *the symbols that predicate of term tuples.*
**needs** `L` · **yields** $(\operatorname{Rel}_{\mathcal L,w})_{w\in S^{<\omega}}$ · **links** consumed by `Atom_L`; never constructs a term [Def 2.9].

**`Term_L`** · Term algebra — *the free $\Sigma_{\mathcal L}$-algebra on `Var`.*
**needs** `Σ_L`, `Var` · **yields** the sorted family $\operatorname{Term}_{\mathcal L}=(\operatorname{Term}_{\mathcal L,s})_{s\in S}$ and insertion $\eta:\operatorname{Var}\to\operatorname{Term}_{\mathcal L}$ · **links**
$$
\mathbf{Term}_{\mathcal L}\cong\mathbf T_{\Sigma_{\mathcal L}}(\operatorname{Var});
$$
this is the exact universal-algebraic core of first-order syntax [Def 3.3, Thm 3.5].

**`Var(t)`** · Variables occurring in a term — *the finite sorted support of `t`.*
**needs** term recursion · **yields** $\operatorname{Var}_r(t)\subseteq\operatorname{Var}_r$ · **links** assignment locality, freshness, and substitution support [Def 3.10].

## Development

> ⚙ **ENGINE · Instantiate** — *specializing the free-syntax engine to a language.*
> **drives** `L` ⟶ `Σ_L` ⟶ `Term_L`.
> **powered by** profile extraction followed by `Construct` from Part I.
> **enables** sorted induction, recursion, substitution, and evaluation without a second syntax mechanism.

**Results (bundled).** *Profile correctness* — $f:w\to s$ consumes terms in $\operatorname{Term}_{\mathcal L,w}$ and produces one in $\operatorname{Term}_{\mathcal L,s}$. *Unique readability* separates variables and constructor images and recovers the outer symbol and arguments. *Term induction and recursion* are the generatedness and UMP faces of the same free object. *Finite support* follows by structural induction.

## Map

```mermaid
flowchart LR
    L["L = (S, Func, Rel)"] --> SIGL["Σ_L = functional reduct"]
    L --> REL["Rel_L (→IV)"]
    VAR["Var"] --> TERM["Term_L"]
    SIGL -->|"⚙ instantiate / construct"| TERM
    TERM --> UMP["induction · recursion · substitution · evaluation"]
    TERM --> ATOM["sort-correct term tuples (→IV)"]
```

---

# PART IV · Atomic and Formula Layers

*Terms denote objects. Formulas make assertions. The passage from one to the other is a change of syntactic layer, not an extension of $\Sigma_{\mathcal L}$.*

## Objects

**`EqAtom_L`** · Equality atoms — *same-sort term pairs displayed as equations.*
**needs** $t,u\in\operatorname{Term}_{\mathcal L,s}$ · **yields** $t=_s u$ · **links** equality is logical and sort-indexed; mixed-sort equality is not formed [Def 4.1].

**`R-Atom`** · Relation atoms — *profile-matching term tuples tagged by a relation symbol.*
**needs** $R\in\operatorname{Rel}_{\mathcal L,w}$ and $\vec t\in\operatorname{Term}_{\mathcal L,w}$ · **yields** $R(\vec t)$ · **links** relations consume terms but do not become operations of the term algebra [Def 4.2].

**`Atom_L`** · Atomic formula set — *the disjoint union of equality and relation atoms.*
**needs** `Term_L`, equality, `Rel_L` · **yields** the base cases of formula formation · **links** the seam between term evaluation and truth [Def 4.3].

**`Form^raw_L`** · Raw formulas — *the least set generated from atoms by logical constructors.*
**needs** `Atom_L`; $\neg$; $\to$; unary constructors $\forall_x$ for sorted variables $x$ · **yields**
$$
\operatorname{Form}^{\mathrm{raw}}_{\mathcal L}
$$
closed under those constructors and nothing else · **links** generated independently of semantics; may be treated as a free algebra for this **separate** constructor signature [Defs 4.5–4.6].

**`FV`** · Free-variable family — *the variables whose values can affect a formula.*
**needs** formula recursion and term supports · **yields** $\operatorname{FV}(\varphi)=(\operatorname{FV}_s(\varphi))_{s\in S}$ · **links** quantification removes the bound variable from one sort component; feeds substitution guards and semantic locality [Def 4.11].

**`Sent_L`** · Sentences — *closed formulas.*
**needs** `FV` · **yields** formulas with $\operatorname{FV}_s(\sigma)=\varnothing$ for every sort · **links** truth no longer depends on an assignment; theories are sets of sentences [Def 4.13].

## Development

> ⚙ **ENGINE · Close (formula formation)** — *building formulas from atomic assertions.*
> **drives** `Atom_L` ⟶ `Form^raw_L`.
> **powered by** least closure under $\neg$, $\to$, and each $\forall_x$.
> **enables** formula induction and recursion, binding analysis, satisfaction, and derivations.

> ⚙ **ENGINE · Recur on formulas** — *defining a function by the four formation cases.*
> **drives** raw formula ⟶ free-variable analysis, substitution clauses, or semantic truth clauses.
> **powered by** unique readability for the separate formula constructors [Thm 4.9].
> **enables** every later structural definition on formulas; it is not the UMP of `Term_L`.

**Results (bundled).** *Sort correctness of atoms* is exactly profile membership. *Formula induction* follows from least closure. *Formula recursion* follows from the separate constructor presentation. *Finite support* holds for every formula. Defined connectives such as $\wedge,\vee,\leftrightarrow,\exists$ add notation, not primitive formation power, unless explicitly promoted to constructors.

## Map

```mermaid
flowchart LR
    TERM["Term_L"] --> EQ["same-sort equality atoms"]
    TERM --> REL["profile-matching relation atoms"]
    EQ --> ATOM["Atom_L"]
    REL --> ATOM
    ATOM -->|"⚙ least closure"| RAW["Form^raw_L"]
    RAW --> FV["FV"]
    FV --> SENT["Sent_L"]
    RAW --> BIND["binding (→V)"]
```

---

# PART V · Binding, Hygiene, and Alpha-Equivalence

*Raw quantifier formation is easy; substitution through binders is not. This part records the extra data that prevents variable capture and makes bound names inessential.*

## Objects

**`σ`** · Sorted term substitution datum — *a sort-preserving assignment of terms to variables.*
**needs** `Var`, `Term_L` · **yields** $\sigma:\operatorname{Var}\to\operatorname{Term}_{\mathcal L}$ · **links** extends homomorphically on terms (VI); formula substitution uses that extension only at atomic leaves [Def 5.1].

**`Cap`** · Capture obstruction — *the condition that a binder would capture a variable introduced by substitution.*
**needs** $\forall x\,\varphi$, `FV`, and supports of the terms $\sigma(y)$ · **yields** $\operatorname{Cap}_{x,\sigma}(\varphi)$ · **links** negating it is part of the raw substitution guard [Def 5.6].

**`SubstOK`** · Raw admissibility guard — *the recursively defined domain of safe raw formula substitution.*
**needs** `Cap` and binder-erased substitutions $\sigma^{\setminus x}$ · **yields** a partial operation $\varphi[\sigma]$ on raw formulas · **links** makes the failure of naive textual replacement explicit [Defs 5.7–5.8].

**`fresh`** · Fresh variable — *a same-sort variable outside the finite occurrence support in play.*
**needs** infinite `Var_s` and finite formula/term supports · **yields** a name available for safe binder renaming · **links** is the resource that turns guarded substitution into total capture-avoiding substitution [Def 5.11].

**`≡_α`** · Alpha-equivalence — *equality up to consistent capture-free renaming of bound variables.*
**needs** fresh renaming steps and closure under all formula constructors · **yields** the least constructor-compatible equivalence containing those steps · **links** preserves free variables and satisfaction [Def 5.13].

**`Form_L`** · Binding-aware formulas — *raw formulas modulo alpha-equivalence.*
**needs** `Form^raw_L`, `≡_α` · **yields**
$$
\operatorname{Form}_{\mathcal L}:=
\operatorname{Form}^{\mathrm{raw}}_{\mathcal L}/\!\equiv_\alpha
$$
· **links** capture-avoiding substitution and satisfaction descend here [Def 5.14].

## Development

> ⚙ **ENGINE · Avoid capture** — *turning substitution under binders into a meaning-preserving operation.*
> **drives** guarded raw substitution ⟶ total substitution on alpha-classes.
> **powered by** finite support + infinite same-sort variable supplies + alpha-renaming.
> **enables** schema instantiation, substitution lemmas, and quantifier rules without accidental rebinding.

> ⚙ **ENGINE · Alpha quotient** — *forgetting irrelevant bound-variable names.*
> **drives** `Form^raw_L` ⟶ `Form_L`.
> **powered by** the equivalence closure of fresh renaming and compatibility with constructors.
> **enables** binder-insensitive syntax; every operation or relation used on classes still owes a descent proof.

**Results (bundled).** *Alpha-equivalence preserves free variables.* *Every finite obstruction admits a fresh same-sort variable.* *Capture-avoiding substitution exists on alpha-classes and is independent of representatives and fresh-name choices.* *Satisfaction is alpha-invariant* (proved semantically in VII). Raw substitution remains legitimately partial when no renaming convention has been chosen.

## Map

```mermaid
flowchart LR
    SIGMA["σ: Var→Term_L"] --> GUARD["Cap + SubstOK"]
    RAW["Form^raw_L"] --> GUARD
    FRESH["finite support + infinite Var_s"] -->|"⚙ avoid capture"| RENAME["fresh alpha-renaming"]
    GUARD --> RENAME
    RENAME --> ALPHA["≡_α"]
    RAW -->|"⚙ alpha quotient"| FORM["Form_L"]
    ALPHA --> FORM
    FORM --> SUBF["total capture-avoiding substitution"]
```

---

# PART VI · Substitution, Contexts, and Clones

*The operational calculus of algebraic syntax. Substitution acts on generators, contexts expose holes, and clones collect the resulting operations by profile.*

## Objects

**`σ̂`** · Extended term substitution — *syntax-valued interpretation.*
**needs** $\sigma:X\to T_\Sigma(Y)$ · **yields** the unique homomorphism
$$
\widehat\sigma:T_\Sigma(X)\to T_\Sigma(Y)
$$
with $\widehat\sigma\circ\eta=\sigma$ · **links** first exact reuse of `Interpret`; in logic, $X=Y=\operatorname{Var}$ [Construction 5.2].

**`TermMonad`** · Term monad — *free syntax as a substitution machine.*
**needs** the free-forgetful adjunction $F\dashv U$ · **yields** unit $\eta_X:X\to T(X)$ and multiplication $\mu_X:T(T(X))\to T(X)$ · **links** $\mu$ flattens terms whose variables are themselves terms; monad laws are substitution laws [§18.1].

**`Ctx_H(X)`** · Context family — *terms over ordinary variables and distinguished holes.*
**needs** a sorted hole family $H$ · **yields**
$$
\operatorname{Ctx}_H(X):=T_\Sigma(X\sqcup H)
$$
· **links** a one-hole context is the special case with one distinguished generator in one sort; no tree address is primitive.

**`plug`** · Context filling — *substitution at holes while ordinary variables are fixed.*
**needs** $C\in T_\Sigma(X\sqcup H)$ and a sorted filling $\alpha:H\to T_\Sigma(X)$ · **yields** $C[\alpha]$ · **links** is exactly $\widehat\sigma(C)$ for $\sigma|_X=\eta_X$ and $\sigma|_H=\alpha$.

**`SynClo(Σ)`** · Syntactic coloured clone — *formal operations indexed by input profile and output sort.*
**needs** terms in distinguished variables $x_i:s_i$ · **yields**
$$
\operatorname{SynClo}(\Sigma)_{w,s}
=T_\Sigma(x_0{:}s_0,\dots,x_{n-1}{:}s_{n-1})_s
$$
with projections and superposition · **links** superposition is substitution [§18.2].

**`Clo(A)`** · Semantic term clone — *the operations induced on an algebra.*
**needs** a `Σ-Alg` $\mathbf A$ · **yields** profile-indexed functions $A_w\to A_s$ represented by terms · **links** interpretation gives a clone homomorphism $\operatorname{SynClo}(\Sigma)\to\operatorname{Clo}(\mathbf A)$.

**`Id(A)`** · Operation kernel — *formal terms inducing the same operation under every valuation.*
**needs** the clone interpretation map · **yields** an operation-level congruence · **links** differs from $\kappa_g$, which compares values under one fixed valuation.

## Development

> ⚙ **ENGINE · Substitute** — *interpreting generators by syntax.*
> **drives** $X\to T_\Sigma(Y)$ ⟶ $T_\Sigma(X)\to T_\Sigma(Y)$.
> **powered by** the UMP.
> **enables** identity, associative composition, renaming, context plugging, and superposition.

> ⚙ **ENGINE · Plug** — *specializing substitution to a hole family.*
> **drives** context + filling ⟶ filled term.
> **powered by** the coproduct generator family $X\sqcup H$ and `Substitute`.
> **enables** context composition, induced polynomial operations, and congruence tests by unary contexts.

> ⚙ **ENGINE · Interpret operations** — *mapping formal superposition to semantic composition.*
> **drives** `SynClo(Σ)` ⟶ `Clo(A)`.
> **powered by** term evaluation together with the substitution-evaluation lemma.
> **enables** operation identities and the operation kernel `Id(A)`.

**Results (bundled).** Identity and Kleisli composition satisfy
$$
\widehat{\tau\star\sigma}=\widehat\tau\circ\widehat\sigma.
$$
Plugging is associative because substitution is associative. Substitution distributes through plugging. Hole-only contexts induce term operations; ordinary variables held fixed act as parameters and yield polynomial operations. Clone interpretation preserves projections and superposition.

## Map

```mermaid
flowchart LR
    ASSIGN["σ: X→T(Y)"] -->|"⚙ substitute"| EXT["σ̂: T(X)→T(Y)"]
    EXT --> MONAD["term monad"]
    CTX["T(X⊔H)"] -->|"⚙ plug"| FILLED["T(X)"]
    EXT --> CTX
    TERMS["profiled terms"] --> SYN["SynClo(Σ)"]
    SYN -->|"⚙ interpret operations"| SEM["Clo(A)"]
    SEM --> K["kernel Id(A)"]
```

---

# PART VII · Structures, Evaluation, and Satisfaction

*Semantics reuses the term-interpretation engine and then adds genuinely logical truth clauses. The algebraic reduct interprets terms; the full structure interprets atoms and formulas.*

## Objects

**`M`** · Many-sorted structure — *a sort-correct interpretation of the nonlogical vocabulary.*
**needs** `L` · **yields** nonempty carriers $(M_s)_{s\in S}$, functions
$$
f^{\mathcal M}:M_w\to M_s,
$$
and relations $R^{\mathcal M}\subseteq M_w$ · **links** functions belong to `M_alg`; relations are extra structure [Def 6.1].

**`M_alg`** · Algebraic reduct — *the $\Sigma_{\mathcal L}$-algebra obtained by forgetting relations.*
**needs** `M` · **yields**
$$
\mathcal M_{\mathrm{alg}}=((M_s)_{s\in S},(f^{\mathcal M})_f)
$$
· **links** the target of term evaluation; it is not the whole first-order structure [Def 6.2].

**`a`** · Assignment — *a sorted interpretation of variables.*
**needs** `Var`, the carriers of `M` · **yields** $a=(a_s:\operatorname{Var}_s\to M_s)_{s\in S}$ · **links** is exactly a generator assignment into `M_alg` [Def 6.4].

**`a[x↦m]`** · Assignment update — *variation at one variable within its sort.*
**needs** $x\in\operatorname{Var}_s$ and $m\in M_s$ · **yields** an assignment equal to $a$ except at $x$ · **links** supplies the quantifier clause [Def 6.5].

**`ev_M,a`** · Term evaluation — *the unique homomorphic extension of an assignment.*
**needs** `Term_L`, `M_alg`, `a` · **yields**
$$
\operatorname{ev}^{\mathcal M}_a:
\mathbf{Term}_{\mathcal L}\to\mathcal M_{\mathrm{alg}},
\qquad
\operatorname{ev}^{\mathcal M}_a=\widehat a
$$
· **links** sends a term of sort $s$ to an element of $M_s$ [§6.2, Rmk 21.3].

**`⊨`** · Satisfaction — *truth of a formula in a structure under an assignment.*
**needs** term evaluation; relation interpretations; Boolean clauses; assignment updates · **yields** $\mathcal M\models\varphi[a]$ · **links** equality atoms compare denotations, relation atoms test membership, connectives recurse on truth, quantifiers range over the appropriate carrier [Defs 7.1–7.2].

**`Mod`** · Model class — *structures satisfying a sentence set.*
**needs** $\Gamma\subseteq\operatorname{Sent}_{\mathcal L}$ · **yields**
$$
\operatorname{Mod}(\Gamma)=\{\mathcal M:\mathcal M\models\Gamma\}
$$
· **links** theories and model theory (X).

**`⊨ consequence`** · Semantic consequence — *truth preservation in every relevant structure and assignment.*
**needs** satisfaction · **yields** $\Gamma\models\varphi$ · **links** validity is consequence from no premises; satisfiability is nonempty `Mod`; compared with derivability only after a calculus is fixed (IX) [Defs 7.7–7.10].

## Development

> ⚙ **ENGINE · Evaluate** — *interpreting terms in a structure.*
> **drives** assignment `a` ⟶ `ev_M,a`.
> **powered by** `Interpret` with target `M_alg`.
> **enables** the atomic truth clauses and term-induced semantic operations.

> ⚙ **ENGINE · Satisfy** — *extending atomic truth through logical formation.*
> **drives** evaluated atoms ⟶ truth of every formula.
> **powered by** formula recursion plus assignment variation at quantifiers.
> **enables** validity, semantic consequence, model classes, and model theory.

**Results (bundled).** Term evaluation is sort-correct and depends only on variables occurring in the term. Satisfaction depends only on free variables and is invariant under alpha-equivalence, so it descends to `Form_L`. For a term substitution $\sigma$ and pulled-back assignment $a_\sigma(x)=\operatorname{ev}^{\mathcal M}_a(\sigma(x))$,
$$
\operatorname{ev}^{\mathcal M}_a(\widehat\sigma(t))
=\operatorname{ev}^{\mathcal M}_{a_\sigma}(t).
$$
The formula substitution lemma is the binding-aware analogue:
$$
\mathcal M\models\varphi[\sigma][a]
\Longleftrightarrow
\mathcal M\models\varphi[a_\sigma].
$$
Sentence truth is assignment-independent.

## Map

```mermaid
flowchart LR
    M["structure M"] --> RED["M_alg"]
    A["assignment a"] -->|"⚙ evaluate (UMP)"| EV["ev_M,a"]
    TERM["Term_L"] --> EV
    RED --> EV
    EV --> AT["equality / relation atoms"]
    M --> AT
    AT -->|"⚙ satisfy"| SAT["M ⊨ φ[a]"]
    FORM["Form_L"] --> SAT
    SAT --> CONSEQ["semantic consequence"]
    CONSEQ --> MOD["Mod(Γ)"]
```

---

# PART VIII · Quotients, Descent, and Logical Algebraization

*A quotient forgets distinctions. Descent is the proof that an operation or relation does not need the forgotten information.*

## Objects

**`π_θ`** · Quotient projection — *the map sending an element to its equivalence class.*
**needs** an equivalence relation $\theta$ · **yields** $\pi_\theta:A\to A/\theta$ · **links** every quotient-level construction must factor through this map.

**`descent test`** · Compatibility with representatives — *the criterion for defining an operation on classes.*
**needs** $F:A_{s_0}\times\cdots\times A_{s_{n-1}}\to A_s$ and sorted equivalence $\theta$ · **yields** $\overline F([a_0],\dots,[a_{n-1}])=[F(\vec a)]$ exactly when
$$
a_i\mathrel{\theta_{s_i}}b_i\ \forall i
\Longrightarrow
F(\vec a)\mathrel{\theta_s}F(\vec b).
$$
· **links** this is congruence compatibility for algebra operations and the general obligation for every representative-defined operation.

**`structure congruence`** · Equality-compatible collapse of a first-order structure — *an algebra congruence plus relation compatibility.*
**needs** `M` and sorted equivalence $\theta$ · **yields** a quotient structure only when functions preserve classes and
$$
a_i\mathrel\theta b_i\ \forall i
\Longrightarrow
\big(R^{\mathcal M}(\vec a)\Longleftrightarrow R^{\mathcal M}(\vec b)\big)
$$
for every relation symbol · **links** stronger than a congruence on `M_alg` alone [§13.1].

**`κ_g`** · Evaluation-kernel quotient — *syntax modulo equality under one interpretation.*
**needs** $\widehat g:T_\Sigma(X)\to\mathbf A$ · **yields**
$$
T_\Sigma(X)/\kappa_g\cong\langle g[X]\rangle_{\mathbf A}
$$
· **links** element-level semantic collapse and generated models.

**`rewrite`** · Directed computational presentation — *rules $\ell\to r$ closed under substitution and contexts.*
**needs** oriented equations · **yields** a reduction relation and its generated congruence · **links** termination + confluence produce unique normal forms; a quotient can exist without either property.

**`Fm(P)`** · Propositional formula algebra — *free Boolean-signature syntax on parameters `P`.*
**needs** a parameter set and propositional constructors · **yields** schema contexts that can be instantiated by first-order formulas · **links** separates the propositional skeleton from quantifier and term structure [§14.3].

**`LT(P)`** · Lindenbaum–Tarski algebra — *propositional formulas modulo tautological equivalence.*
**needs** `Fm(P)` and the congruence $\equiv_{\mathrm{taut}}$ · **yields**
$$
LT(P)=\mathbf{Fm}(P)/\!\equiv_{\mathrm{taut}},
$$
the free Boolean algebra on $P$ · **links** a genuine algebraization of logical equivalence; first-order instances arise by filling propositional parameters with first-order formulas.

**`≡_T`** · Theory-relative provable equivalence — *formulas identified when a fixed calculus and theory prove their equivalence.*
**needs** a calculus, theory `T`, and a chosen formula signature · **yields** a quotient only for operations proved compatible · **links** must not be conflated with alpha-equivalence, one-assignment denotational equality, or equivalence in all models.

## Development

> ⚙ **ENGINE · Descend** — *moving structure from representatives to equivalence classes.*
> **drives** compatible raw operation/relation ⟶ quotient-level operation/relation.
> **powered by** independence of representatives.
> **enables** alpha-quotient substitution, algebra quotients, structure quotients, term models, and Lindenbaum–Tarski algebras.

> ⚙ **ENGINE · Collapse** — *describing an image as a quotient by a kernel.*
> **drives** interpretation map ⟶ syntax modulo the identifications it forces.
> **powered by** kernel congruence + first isomorphism theorem.
> **enables** generated-algebra presentations and the algebraic core of term-model constructions.

> ⚙ **ENGINE · Normalize** — *choosing canonical representatives computationally.*
> **drives** rewrite rules ⟶ normal-form decision procedure, when available.
> **powered by** termination and confluence.
> **enables** equality checking by normalization; neither hypothesis is required merely to generate a congruence.

**Results (bundled).** Every term operation and polynomial/context operation preserves every algebra congruence, hence descends automatically. Arbitrary syntax-inspecting operations do not. Alpha-equivalence requires its own compatibility proofs. Quotienting a full first-order structure requires relation compatibility in addition to function compatibility. The equality taxonomy is therefore essential: literal equality, alpha-equivalence, denotational equality, semantic equivalence, provable equivalence, and quotient equality answer different questions.

## Map

```mermaid
flowchart LR
    RAW["raw object A"] --> EQ["equivalence θ"]
    OP["operation / relation F"] --> TEST["compatibility test"]
    EQ --> TEST
    TEST -->|"⚙ descend"| QUOT["A/θ with induced structure"]
    EV["interpretation h"] --> KER["ker(h)"]
    KER -->|"⚙ collapse"| IMG["A/ker(h) ≅ im(h)"]
    RULES["rewrite rules"] -->|"context + substitution closure"| EQ
    RULES -->|"termination + confluence"| NF["unique normal forms"]
    FM["Fm(P)"] --> LT["LT(P)"]
    EQ --> LT
```

---

# PART IX · Deduction, Soundness, and Completeness

*A proof calculus is additional data. Syntax and semantics do not select axioms or inference rules, and semantic consequence is not derivability until soundness and completeness connect them.*

## Objects

**`C`** · Calculus datum — *axioms and finitary rules over a chosen judgment form.*
**needs** `Form_L` and explicit side conditions · **yields** a proof system, for example Hilbert judgments, natural-deduction judgments, or sequents · **links** quantifier and equality rules depend on substitution, freshness, and sort discipline [§10, §16].

**`schema`** · Mathematical schema record — *parameters, admissible substitutions, side conditions, and an output formula/rule.*
**needs** a parameter domain and instantiation map · **yields** a controlled family of axiom or rule instances · **links** prevents a metalinguistic ellipsis from masquerading as one object [§10.2, §15].

**`derivation`** · Proof object — *a finite tree or sequence built from assumptions, axioms, and rules.*
**needs** `C` and premises $\Gamma$ · **yields** a witness for a judgment · **links** supports induction on the last rule [Def 10.3].

**`⊢`** · Derivability — *the least consequence relation generated by the calculus.*
**needs** `C`, assumptions $\Gamma$ · **yields** $\Gamma\vdash_{\mathsf C}\varphi$ iff a finite derivation exists · **links** syntactic consequence; distinct from $\Gamma\models\varphi$.

**`sound`** · Soundness — *every derivable conclusion is semantically forced.*
**needs** a calculus and semantics · **yields**
$$
\Gamma\vdash\varphi\Longrightarrow\Gamma\models\varphi
$$
· **links** established rule-by-rule and lifted by derivation induction [Def 10.9].

**`complete`** · Completeness — *every semantic consequence is derivable.*
**needs** a sufficiently expressive calculus and a model-existence construction · **yields**
$$
\Gamma\models\varphi\Longrightarrow\Gamma\vdash\varphi
$$
· **links** usually proved contrapositively by building a model from a consistent extension [Def 10.10, §11].

**`Henkin data`** · Witness expansion — *fresh constants and axioms witnessing existential requirements.*
**needs** a consistent theory and an expanded language · **yields** a Henkin-complete maximal consistent theory · **links** supplies named witnesses for the canonical model [§11.1].

**`term model`** · Canonical syntactic model — *terms modulo theory-induced provable equality.*
**needs** Henkin data and
$$
t\equiv_T u\Longleftrightarrow T\vdash t=_s u
$$
· **yields** sorted domains $\operatorname{Term}_{\mathcal L',s}/\!\equiv_T$ with representative-defined functions and relations · **links** requires the descent conditions of Part VIII; the truth lemma connects membership in `T` with satisfaction [§11.2].

## Development

> ⚙ **ENGINE · Close under rules** — *generating derivability.*
> **drives** assumptions + axioms + rules ⟶ `⊢`.
> **powered by** least finitary closure, represented by derivation objects.
> **enables** proof search, metatheorems, and syntactic consistency.

> ⚙ **ENGINE · Soundness induction** — *lifting local rule validity to all proofs.*
> **drives** truth preservation of each rule ⟶ $\vdash\Rightarrow\models$.
> **powered by** induction on derivations.
> **enables** semantic reliability of the calculus.

> ⚙ **ENGINE · Henkin model construction** — *turning absence of contradiction into a countermodel or model.*
> **drives** consistent theory ⟶ witnessed maximal extension ⟶ term model.
> **powered by** fresh constants, extension lemmas, quotient/descent, and the truth lemma.
> **enables** completeness and compactness.

**Results (bundled).** Derivability is calculus-relative and finitary. Soundness checks axioms and rules, not formulas in isolation. Completeness is a theorem about the chosen calculus and semantics, not a definition of either. In a sound and complete calculus, syntactic and semantic consequence coincide, but their constructions remain distinct. The term model is the point where free syntax, provable equality, descent, and satisfaction meet.

## Map

```mermaid
flowchart LR
    DATA["axioms + rules + side conditions"] -->|"⚙ rule closure"| DER["derivations"]
    DER --> PROV["Γ ⊢ φ"]
    PROV -->|"⚙ soundness induction"| SEM["Γ ⊨ φ"]
    CONS["consistent Γ"] --> HEN["Henkin witnesses + maximal extension"]
    HEN -->|"⚙ quotient / descent"| TM["term model"]
    TM --> TRUTH["truth lemma"]
    TRUTH --> COMP["Γ ⊨ φ ⇒ Γ ⊢ φ"]
```

---

# PART X · Theories and Model Theory

*The final layer studies classes of structures, definability, elementary structure, types, and model existence. Universal algebra remains present through term reducts and quotients, but it is no longer the governing theory.*

## Objects

**`T`** · Theory — *a set of sentences, often closed under consequence.*
**needs** `Sent_L` · **yields** model class $\operatorname{Mod}(T)$, semantic closure $\operatorname{Cn}(T)$, and—after choosing a calculus—deductive closure · **links** axiomatized theories need not already be closed [Def 7.12].

**`Th(M)`** · Complete theory of a structure — *all sentences true in one structure.*
**needs** `M`, satisfaction · **yields**
$$
\operatorname{Th}(\mathcal M)=
\{\sigma\in\operatorname{Sent}_{\mathcal L}:\mathcal M\models\sigma\}
$$
· **links** $\mathcal M\equiv\mathcal N$ iff their complete theories agree [Def 17.12].

**`≺`** · Elementary embedding/substructure — *a map preserving truth of every formula with parameters.*
**needs** structures in the same language · **yields** $\mathcal M\preccurlyeq\mathcal N$ · **links** stronger than a homomorphism or ordinary substructure; central to Löwenheim–Skolem and elementary chains [Def 8.10].

**`Def_M(A)`** · Definable sets — *subsets cut out by formulas with allowed parameters.*
**needs** a profile $w$, structure `M`, parameter family $A$, and formula $\varphi(\vec x)$ · **yields**
$$
\{\vec m\in M_w:\mathcal M\models\varphi[\vec m]\}
$$
· **links** parameter-free definability is automorphism-invariant; set existence alone does not imply definability [§17.1].

**`p(x̄)`** · Type — *a consistent collection of formulas describing a possible tuple.*
**needs** a variable profile, theory or structure, and optional parameters · **yields** realization and omission questions · **links** compactness turns finite satisfiability into realization in a model or elementary extension [§17.2].

**`Diag(M)`** · Diagram — *sentences in a language expanded by names for elements of `M`.*
**needs** a structure and parameter constants · **yields** atomic or elementary diagrams · **links** models of the atomic diagram encode embeddings; models of the elementary diagram encode elementary embeddings [§12.3].

**`compactness`** · Finite satisfiability theorem — *global satisfiability detected on finite subsets.*
**needs** first-order consequence and completeness (or an alternative proof) · **yields**
$$
\Gamma\text{ satisfiable}
\Longleftrightarrow
\text{every finite }\Gamma_0\subseteq\Gamma\text{ is satisfiable}
$$
· **links** nonstandard models, type realization, and many extension constructions [§12.1].

**`LS`** · Löwenheim–Skolem theorems — *cardinality control for models and elementary substructures.*
**needs** the size of the language and a model-existence/Skolem construction · **yields** downward elementary submodels and upward models in controlled cardinalities · **links** first-order theories generally do not determine one infinite cardinality [§12.2].

## Development

> ⚙ **ENGINE · Theory–model duality** — *moving contravariantly between sentences and structures.*
> **drives** $T$ ⟶ $\operatorname{Mod}(T)$ and $\mathcal K$ ⟶ $\operatorname{Th}(\mathcal K)$.
> **powered by** satisfaction.
> **enables** semantic closure, elementary classes, complete theories, and definability questions.

> ⚙ **ENGINE · Compactness** — *promoting finite realizability to global realizability.*
> **drives** all finite fragments satisfiable ⟶ whole set satisfiable.
> **powered by** completeness or an equivalent model-theoretic argument.
> **enables** type realization, elementary extensions, and many model-existence constructions.

> ⚙ **ENGINE · Elementary transfer** — *preserving every formula, not merely atomic structure.*
> **drives** elementary embedding ⟶ agreement on formulas with transported parameters.
> **powered by** the definition of `≺` and satisfaction induction; the Tarski–Vaught test supplies a practical criterion for substructures.
> **enables** elementary chains and downward Löwenheim–Skolem.

**Results (bundled).** Isomorphic structures are elementarily equivalent, but the converse need not hold. $\operatorname{Th}(\mathcal M)$ is complete. Definable sets are invariant under automorphisms fixing their parameters, but invariance alone need not imply definability. Consistent types are realized in suitable elementary extensions by compactness. Compactness and Löwenheim–Skolem are first-order model-theoretic theorems, not consequences of universal algebra.

## Map

```mermaid
flowchart LR
    T["theory T"] -->|"models"| MOD["Mod(T)"]
    K["class K"] -->|"true sentences"| TH["Th(K)"]
    MOD --> TH
    TH --> CLOS["semantic closure"]
    SAT["satisfaction"] --> MOD
    MOD --> DEF["definable sets"]
    MOD --> TYPE["types"]
    COMP["⚙ compactness"] --> TYPE
    DIAG["diagrams"] --> EMB["embeddings / elementary embeddings"]
    EMB --> LS["Löwenheim–Skolem · chains"]
```

---

# Final Navigation

## Consolidated development map

```mermaid
flowchart LR
    SIG["I · signature Σ"] -->|"⚙ construct"| FREE["free syntax T_Σ(X)"]
    FREE -->|"⚙ transfer"| PRES["II · presentations"]
    FREE -->|"instantiate Σ_L"| TERM["III · Term_L"]
    TERM --> ATOM["IV · atoms"]
    ATOM -->|"⚙ close"| RAW["raw formulas"]
    RAW -->|"⚙ alpha quotient"| BIND["V · Form_L"]
    FREE -->|"⚙ substitute"| OP["VI · contexts · clones"]
    TERM -->|"⚙ evaluate"| SEM["VII · satisfaction"]
    BIND --> SEM
    FREE -->|"kernels"| Q["VIII · quotient / descent"]
    BIND --> Q
    SEM --> DED["IX · soundness / completeness"]
    Q --> DED
    DED --> MT["X · theories / model theory"]
    SEM --> MT
```

The dependency spine is:

$$
S
\prec
\mathcal L
\prec
\Sigma_{\mathcal L}
\prec
\mathbf{Term}_{\mathcal L}
\prec
\operatorname{Atom}_{\mathcal L}
\prec
\operatorname{Form}^{\mathrm{raw}}_{\mathcal L}
\prec
\equiv_\alpha
\prec
\operatorname{Form}_{\mathcal L}.
$$

Semantics has its own dependency chain:

$$
\mathcal L
\prec
\mathcal M
\prec
a
\prec
\operatorname{ev}^{\mathcal M}_a
\prec
\models_{\mathcal L}.
$$

No semantic object is used to construct terms or formulas.

## Engine ledger

| Engine | Input → output | Governing fact |
|---|---|---|
| `construct` | signature + generators → free syntax | least closure + unique readability |
| `interpret` | generator map → homomorphism | universal mapping property |
| `transfer` | one faithful presentation → another | unique generator-preserving isomorphism |
| `substitute` | syntax-valued assignment → syntax map | homomorphic extension / term monad |
| `plug` | context + fillings → term | substitution on $X\sqcup H$ |
| `evaluate` | structure + assignment + term → value | UMP into the algebraic reduct |
| `satisfy` | structure + assignment + formula → truth | recursion on formula formation |
| `collapse` | map → quotient by kernel | first isomorphism theorem |
| `descend` | compatible raw operation → quotient operation | independence of representatives |
| `close` | base data + rules → least closed object | induction on generation |
| `compactness` | finite satisfiability → satisfiability | first-order compactness theorem |

## Handle index

| Part | Handles |
|---|---|
| I · Universal algebra | `S`, `w`, `Σ`, `Σ-Alg`, `hom`, `T_Σ(X)`, `η`, `⟨X⟩`, `θ`, `A/θ`, `ker`, `SynClo(Σ)`, `Clo(A)` |
| II · Presentations | `abstract syntax`, `presentation`, `Cov / Hasse`, `transfer` |
| III · Terms | `L`, `Var`, `Σ_L`, `Rel_L`, `Term_L`, `Var(t)` |
| IV · Formulas | `EqAtom_L`, `R-Atom`, `Atom_L`, `Form^raw_L`, `FV`, `Sent_L` |
| V · Binding | `σ`, `Cap`, `SubstOK`, `fresh`, `≡_α`, `Form_L` |
| VI · Operations | `σ̂`, `TermMonad`, `Ctx_H(X)`, `plug`, `SynClo(Σ)`, `Clo(A)`, `Id(A)` |
| VII · Semantics | `M`, `M_alg`, `a`, `a[x↦m]`, `ev_M,a`, `⊨`, `Mod`, `⊨ consequence` |
| VIII · Quotients | `π_θ`, `descent test`, `structure congruence`, `κ_g`, `rewrite`, `Fm(P)`, `LT(P)`, `≡_T` |
| IX · Deduction | `C`, `schema`, `derivation`, `⊢`, `sound`, `complete`, `Henkin data`, `term model` |
| X · Model theory | `T`, `Th(M)`, `≺`, `Def_M(A)`, `p(x̄)`, `Diag(M)`, `compactness`, `LS` |

## Final compression

Universal algebra supplies the reusable syntax engine. First-order logic uses it exactly for terms, term substitution, term evaluation, contexts, clones, kernels, and algebraic quotients. Formula formation, binding, satisfaction, deduction, and model theory add their own data and governing results. The integration is strongest when each transfer is named precisely and weakest when every recursive construction is called “the same algebra.”

The operational rule of the atlas is therefore:

```text
construct the invariant syntax
name the target before interpreting it
separate term structure from formula structure
track binding before substituting
identify the equivalence relation before quotienting
prove descent before using representatives
keep semantic consequence distinct from derivability
use universal algebra only where its hypotheses are actually present
```
