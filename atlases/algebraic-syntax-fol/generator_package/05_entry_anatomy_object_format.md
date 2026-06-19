---
title: "Theory Atlas — Definitions, Engines, and the Development Map"
subtitle: "A navigational reference for the stack: universal algebra → presentation-neutral syntax → multi-sorted formal languages → first-order logic → binding → semantics → deduction → model theory. Each entry is the formal datum; engines drive the steps; a skeletal development map connects them."
tags: [atlas, reference, universal-algebra, free-algebra, syntax, many-sorted, first-order-logic, binding, semantics, descent, dependency-map]
---

# Theory Atlas — Definitions, Engines, and the Development Map

## How to read this

Three registers, kept visually distinct.

- **Definitions** — the *data*. Each entry **is** the formal object as you would meet it in the treatment: its defining tuple/family/relation, in notation, tagged with its set-theoretic **type** (species), and — where the object is characterized by a property rather than just assembled — its **defining property**. No proofs.
- **Engines** ⚙ — the *mechanisms* that drive a step in the development. An engine names a **capability** (construct, interpret, transfer, collapse, descend), says **what step it drives**, **what powers it** (the result underneath, summarized), and **what it enables**. Engines are the verbs.
- **Results** — the connective theorems between definitions, **bundled** into one summary line per section; pulled out only when load-bearing.

Each part carries a **section map** (definitions as nodes, engine-driven moves as labelled edges); the whole resolves into a **master development map** at the end. Cross-references `[Def 3.3]` point to *Many-Sorted First-Order Logic — Formal Theory Reference*.

**Entry anatomy.**

> **`handle`** · Name — `[ref]`
> **type** the set-theoretic species
> $$\text{the defining datum, in notation}$$
> **defining property** (only when the object is characterized by one)
> **needs** dependencies · **yields** what it makes available · **links** reduct-of / free-on / instance-of / feeds.

The spine, as capabilities:

$$
\boxed{\textbf{construct}\ \text{free syntax}\;\Rightarrow\;\textbf{interpret}\ \text{it anywhere}\;\Rightarrow\;\textbf{transfer}\ \text{across carriers}\;\Rightarrow\;\textbf{collapse}\ \text{by kernels}\;\Rightarrow\;\textbf{descend}\ \text{to quotients}.}
$$

**Standing correction, load-bearing throughout.** Formulas are **not** a sort. The signature carries only function symbols; relations, equality, connectives, quantifiers build the *formula* layer as a separate inductive closure over the term algebra [Warning 2.7]. "Syntax is a free algebra" is exact for **terms**; for formulas it is recovered only by deliberate algebraization (propositional skeleton → Lindenbaum–Tarski, Part VIII). This shows in the entry shapes: term-level objects carry **type** *algebra* and a UMP line; formula-level objects carry **type** *set* and a least-closure line, with no operations and no UMP.

---

## Master development map

Universal algebra sits at the **origin** on the left; development flows rightward. UA is not "above" the logic — it is the source the rest is drawn out of. Bold edges are engine-driven steps.

```mermaid
flowchart LR
    subgraph UA["I–II · UNIVERSAL ALGEBRA + presentation-neutral syntax (the source)"]
        direction TB
        SIG["Σ"] -->|"⚙ construct"| FREE["T_Σ(X)"]
        FREE -->|"⚙ interpret (UMP)"| CAP["recursion · substitution · evaluation"]
        FREE -->|"⚙ transfer"| PRES["any presentation"]
        SIG --> CONG["θ, A/θ"]
        FREE -->|"⚙ collapse"| GEN["⟨X⟩ = T_Σ(X)/ker"]
        CONG --> GEN
    end

    UA -->|"Σ ↦ Σ_L"| TERM["III · Term_L<br/>(instance of T_Σ(X))"]
    TERM -->|"layer change<br/>(closure, not algebra)"| FORM["IV · Atom, Form^raw"]
    FORM --> BIND["V · ≡_α, capture-avoiding subst"]

    UA -->|"⚙ interpret"| OP["VI · substitution monad ·<br/>contexts · clones"]
    TERM --> OP

    TERM -->|"⚙ interpret<br/>(target = structure)"| SEM["VII · evaluation, ⊨"]
    FORM --> SEM
    BIND --> SEM

    UA -->|"⚙ descend"| QD["VIII · congruence / quotient /<br/>Lindenbaum–Tarski"]
    FORM --> QD

    SEM --> DED["IX · ⊢, soundness,<br/>Henkin completeness"]
    QD --> DED
    DED --> MT["X · model theory<br/>compactness, LS, types"]
    SEM --> MT

    classDef src fill:#eef,stroke:#557;
    class UA src;
```

Three edges carry the integration: **`Σ ↦ Σ_L`** (the term layer *is* UA, by instantiation); **`Term_L → Atom`** is a *layer change* (free algebra ⟶ inductive closure), not another algebra; and **`interpret`** is one engine reused with three targets — another free algebra (substitution), a structure (evaluation), another presentation (transfer).

---

# PART I · Universal Algebra — the source

*The self-contained algebra of sorted signatures and their free objects. No relations-as-primitives, no formulas. It exports two capabilities — construct, interpret — and the collapse machinery.*

## Definitions

**`S`** · Sort set — `[cf. Def 1.4]`
**type** set
$$S.$$
Elements are **sorts**. One-sorted is the special case $S=\{*\}$.
**needs** — (primitive) · **yields** the index of every sorted family below · **links** base of `w`, `Σ`, `X`, all carriers.

**`w`** · Profile / arity word — `[cf. §1.1]`
**type** finite tuple — an element of the free monoid $S^{<\omega}$
$$w=(s_0,\dots,s_{n-1})\in S^{<\omega}.$$
For a sorted family $A=(A_s)$, write $A_w:=\prod_{i<n}A_{s_i}$, with $A_{()}$ a one-point set (empty product).
**needs** `S` · **yields** the arity discipline; the input side of each symbol · **links** profiles index the symbol sets of `Σ` and the domains of operations.

**`Σ`** · Signature (many-sorted, profiled) — `[cf. Def 2.8]`
**type** pair = (set, family of pairwise-disjoint sets)
$$\Sigma=\big(S,\,(\operatorname{Op}_{w,s})_{(w,s)\in S^{<\omega}\times S}\big),\qquad |\Sigma|:=\coprod_{(w,s)}\operatorname{Op}_{w,s}.$$
For $f\in\operatorname{Op}_{w,s}$ write $f:w\to s$, with $\operatorname{in}(f)=w$, $\operatorname{out}(f)=s$. **Constants** of sort $s$ are the elements of $\operatorname{Op}_{(),s}$ — no separate primitive.
**needs** `S` · **yields** the notion of `Σ-Alg`; the input to `construct` · **links** instantiated as `Σ_L`, the functional reduct of a language (III).

**`Σ-Alg`** · Algebra — `[Def 3.1]`
**type** tuple = (sorted family of sets, family of functions)
$$\mathbf A=\big(A,(f^{\mathbf A})_{f\in|\Sigma|}\big),\qquad A=(A_s)_{s\in S},\qquad f^{\mathbf A}:A_w\to A_s\ \ (f\in\operatorname{Op}_{w,s}).$$
**needs** `Σ` · **yields** the targets `interpret` maps into · **links** a structure's algebraic reduct `M_alg` is one of these (VII); the carrier $A$ is a *family of sets*, the interpretation $(f^{\mathbf A})$ a *family of functions*.

**`hom`** · Homomorphism — `[Def 3.2]`
**type** $S$-sorted family of functions
$$h=(h_s:A_s\to B_s)_{s\in S},\qquad h_s\big(f^{\mathbf A}(a_0,\dots,a_{n-1})\big)=f^{\mathbf B}\big(h_{s_0}(a_0),\dots,h_{s_{n-1}}(a_{n-1})\big)\ \ \forall f.$$
**needs** two `Σ-Alg`s · **yields** iso (bijective sortwise), embedding (injective), `ker`; composition · **links** a hom out of `T_Σ(X)` is fixed by its values on generators — the only such hom is the unique extension $\widehat g$.

**`⟨X⟩`** · Generated subalgebra (subuniverse) — `[cf. §1.3]`
**type** $S$-sorted subfamily of a carrier, closed under all operations
$$\langle X\rangle=\bigcap\{\,B\ \text{subuniverse}:X\subseteq B\,\}=\bigcup_{n\in\mathbb N}X^{(n)},\quad X^{(0)}=X,\ \ X^{(n+1)}_s=X^{(n)}_s\cup\{f^{\mathbf A}(\vec a):f\in\operatorname{Op}_{w,s},\,\vec a\in (X^{(n)})_w\}.$$
**defining property** least operation-closed sorted subfamily containing $X$ (a least fixed point).
**needs** a `Σ-Alg`; a sorted subset $X$ · **yields** finite generation; the image of any hom is a subuniverse · **links** = image of evaluation $\widehat g$; codomain of `collapse`.

**`T_Σ(X)`** · **Free algebra** — `[cf. Def 3.3]`
**type** algebra = (sorted family of sets, family of functions), **free** on $X$
$$(\mathbf T_\Sigma(X),\eta),\qquad \mathrm T_\Sigma(X)=(\mathrm T_\Sigma(X)_s)_{s\in S},\qquad \eta_s:X_s\to \mathrm T_\Sigma(X)_s.$$
**defining property (UMP)** for every `Σ-Alg` $\mathbf A$ and every sorted map $g:X\to A$, there is a **unique** hom $\widehat g:\mathbf T_\Sigma(X)\to\mathbf A$ with $\widehat g\circ\eta=g$; equivalently $\mathbf{Alg}(\Sigma)(\mathbf T_\Sigma(X),\mathbf A)\cong\mathbf{Set}^S(X,U\mathbf A)$.
**needs** `Σ`; sorted generators $X$ · **yields** carrier = least sorted family closed under the formal operations containing $\eta(X)$; structural induction and recursion · **links** unique up to unique generator-preserving iso; instantiated as `Term_L` (III). *The central object of the stack.*

**`η`** · Generator insertion — `[cf. Def 3.3]`
**type** $S$-sorted family of injective functions
$$\eta=(\eta_s:X_s\hookrightarrow \mathrm T_\Sigma(X)_s)_{s\in S}.$$
**needs** `T_Σ(X)` · **yields** the comparison condition $\widehat g\circ\eta=g$ that pins $\widehat g$ down · **links** image $\eta(X)$ generates `T_Σ(X)`; each $\eta_s$ mono.

**`θ`** · Congruence — `[cf. §2.5]`
**type** $S$-sorted family of relations, each an equivalence, jointly operation-compatible
$$\theta=(\theta_s\subseteq A_s\times A_s)_{s\in S},\qquad a_i\,\theta_{s_i}\,b_i\ (\forall i)\ \Longrightarrow\ f^{\mathbf A}(\vec a)\,\theta_s\,f^{\mathbf A}(\vec b)\ \ \forall f.$$
**needs** a `Σ-Alg` · **yields** the quotient `A/θ`; the well-definedness (descent) obligation · **links** kernels are congruences; congruence-generated-by-a-relation is itself a least-closure object; carrier of all collapse (VIII).

**`A/θ`** · Quotient algebra — `[cf. §2.5, §13]`
**type** algebra
$$\mathbf A/\theta=\big((A_s/\theta_s)_{s},\,(f^{\mathbf A/\theta})\big),\qquad f^{\mathbf A/\theta}([a_0],\dots,[a_{n-1}])=[\,f^{\mathbf A}(\vec a)\,].$$
**defining property** the operations are well-defined **exactly because** $\theta$ is a congruence (this is `descend`).
**needs** `Σ-Alg`; `θ` · **yields** representative-level computation · **links** every "syntax mod equivalence" object (Lindenbaum–Tarski, term models, presented algebras) is an instance.

**`ker`** · Kernel of a homomorphism — `[Def, §13.2]`
**type** $S$-sorted family of relations (a congruence)
$$\ker(h)=(\ker(h)_s)_s,\qquad a\,\ker(h)_s\,b\iff h_s(a)=h_s(b).$$
For an evaluation $\widehat g$, write $\kappa_g:=\ker(\widehat g)$.
**needs** a `hom` (typically $\widehat g$) · **yields** the measure of collapse under one valuation · **links** a congruence on `T_Σ(X)`; the input to `collapse`.

**`Clo(A)` / `SynClo(Σ)`** · Clones — `[§18.2]`
**type** graded family of sets of functions (semantic) / graded family of term-sets (formal), each closed under projections and superposition
$$\operatorname{Clo}(\mathbf A)_{w,s}\subseteq A_s^{\,A_w}\ \ (\text{term operations}),\qquad \operatorname{SynClo}(\Sigma)_{w,s}=\mathrm T_\Sigma(x_0{:}s_0,\dots,x_{n-1}{:}s_{n-1})_s.$$
**needs** `T_Σ(X)` on finite profiled generators; a `Σ-Alg` · **yields** superposition = substitution; the clone hom $\operatorname{SynClo}(\Sigma)\to\operatorname{Clo}(\mathbf A)$ · **links** its kernel $\operatorname{Id}(\mathbf A)$ = same operation under *all* valuations (vs. `ker`: same value under *one*).

## Development

> ⚙ **ENGINE · Construct** — *building syntax from a signature.*
> **drives** `Σ` ⟶ `T_Σ(X)` (from "symbols" to "an algebra of expressions").
> **powered by** the least-fixed-point closure of the formal operations over $X$ (existence of the carrier) together with **freeness** — no-confusion gives unique reading, so the formal operations are injective with disjoint ranges.
> **enables** everything below; there is no syntax to interpret until this fires.

> ⚙ **ENGINE · Interpret** — *mapping syntax into any target.* **The hinge of the stack.**
> **drives** `T_Σ(X)` ⟶ recursion, substitution, evaluation, transfer (from "have syntax" to "use syntax").
> **powered by** the **UMP**: every sorted $g:X\to A$ extends to a unique hom $\widehat g$ with $\widehat g\circ\eta=g$.
> **enables** the *same* engine at three targets — another free algebra ⟶ **substitution** (VI); a structure ⟶ **evaluation** (VII); another presentation ⟶ **transfer** (II). One mechanism, three capabilities.

> ⚙ **ENGINE · Collapse (kernel factorization)** — *identifying generated structure with syntax-mod-equations.*
> **drives** `ev` ⟶ `⟨X⟩` (from "interpret terms" to "every generated algebra is a quotient of syntax").
> **powered by** the first isomorphism theorem: $\mathbf T_\Sigma(X)/\kappa_g\cong\langle g[X]\rangle_{\mathbf A}$.
> **enables** term models, presented algebras, Lindenbaum–Tarski (VIII), the Henkin model (IX).

**Results (bundled).** *Generated subalgebra = least operation-closure* (so `⟨X⟩` is a fixed-point object, computed by stages $X^{(n)}$). *Induction/recursion asymmetry* — induction needs only that $X$ generates; recursion needs freeness (unique reading) — exactly the gap `Construct` closes. *Homomorphisms are determined by their values on generators.* *Kernels are congruences* (so `ker` feeds `Collapse`). *Quotient operations are well-defined iff `θ` is a congruence* — the `descend` obligation (VIII) in seed form.

## Map

```mermaid
flowchart LR
    SIG["Σ = (S, Op_{w,s})"] -->|"⚙ construct"| FREE["T_Σ(X) + η"]
    FREE -->|"⚙ interpret"| SUB["substitution (→VI)"]
    FREE -->|"⚙ interpret"| EV["evaluation (→VII)"]
    FREE -->|"⚙ interpret"| TR["transfer (→II)"]
    G["assignment g: X→A"] --> EV
    EV -->|"ker"| KER["κ_g"]
    KER -->|"⚙ collapse"| GEN["⟨X⟩ ≅ T_Σ(X)/κ_g"]
    SIG --> CONG["θ, A/θ"]
    CONG --> GEN
    FREE -.->|instance| TERML["Term_L (III)"]
```

---

# PART II · Presentation-Neutral Syntax

*Syntax is the abstract free object; trees, strings, tuples, de Bruijn codes, AST nodes are presentations of it. It exports one capability: define once, use on every carrier.*

## Definitions

**`abstract syntax`** · The invariant object — `[§14.1]`
**type** algebra — *it is `T_Σ(X)` itself*, with no chosen carrier
$$\mathbf T_\Sigma(X)\quad\text{considered up to unique generator-preserving isomorphism.}$$
**needs** `Σ`, `X` · **yields** the definitions all presentations must agree on · **links** everything *definable from the algebra structure and `η`* lives here; addresses, substrings, pointers do not.

**`presentation`** · A faithful concrete model — `[§14.1]`
**type** triple = (concrete algebra, sorted insertion-map, comparison hom)
$$(\mathbf P,\ \iota,\ \rho),\qquad \mathbf P\ \text{a `Σ-Alg`},\quad \iota:X\to P\ \text{sorted},\quad \rho:\mathbf T_\Sigma(X)\to\mathbf P\ \text{the hom with }\rho\circ\eta=\iota.$$
**defining property (faithful)** $\rho$ is an isomorphism.
**needs** a concrete carrier ($\mathbf P$) · **yields** a usable model (trees for positions, strings for I/O) · **links** any two faithful presentations meet via a unique generator-preserving iso $\theta:\mathbf P\cong\mathbf Q$ (namely $\rho_Q\circ\rho_P^{-1}$).

**`Cov`** · Dependency order on a carrier — `[cf. §1.1 Hasse]`
**type** binary relation (covering relation) on a presentation's carrier, generating the subterm partial order
$$x\lessdot y\iff x<y\ \text{(proper subterm)}\ \text{and no }z\ \text{with}\ x<z<y;\qquad \le\ =\ \operatorname{Cov}^{*}\ \text{(when cover-saturated)}.$$
**needs** a presentation exposing positions (trees) · **yields** positions, occurrences, the subterm order and its Hasse diagram · **links** **presentation-bound** — fails the invariance test; home of the relation constructions $R\mapsto R^+\mapsto\le_R\mapsto\operatorname{Cov}$.

## Development

> ⚙ **ENGINE · Transfer (conjugation)** — *moving definitions across carriers.*
> **drives** `abstract syntax` ⟶ any `presentation` (from "one invariant definition" to "it holds on trees, strings, tuples alike").
> **powered by** rigidity: any two faithful presentations are uniquely isomorphic over $X$, so an invariant $n$-ary operation $F$ transports by $F_{\mathbf P}=\rho\circ F\circ(\rho^{-1})^{\times n}$, and all comparison isos commute.
> **enables** proving operations, induction, recursion, substitution, contexts **once**, on whichever carrier is convenient (VI); frees the logic from caring what a term "really is."

**Results (bundled).** *Faithful = comparison iso* — the criterion for a candidate carrier to count as the syntax [§14.1]. *Invariance criterion* — a notion transfers iff it is preserved by every generator-preserving iso; **positions/addresses fail it**, which is exactly why `Cov` is quarantined to a chosen carrier and reappears only where binding needs occurrences (V).

## Map

```mermaid
flowchart LR
    ABS["abstract syntax = T_Σ(X)"] -->|"⚙ transfer"| PRES["presentation (P, ι, ρ)"]
    PRES -->|"faithful = ρ iso"| ABS
    PRES --> CARRY["operations · subst · contexts<br/>(transport across carriers)"]
    PRES --> BOUND["positions · Cov<br/>(presentation-bound)"]
    ABS -.->|is| TERML["Term_L (III)"]
```

---

# PART III · Language Datum & Term Layer

*The first FOL-specific data. The term layer is universal algebra by instantiation; the formula layer (IV) is not.*

## Definitions

**`L`** · Many-sorted first-order signature — `[Def 2.1]`
**type** tuple = (set, family of symbol-sets, family of symbol-sets)
$$\mathcal L=(S,\operatorname{Func}_{\mathcal L},\operatorname{Rel}_{\mathcal L}),\qquad \operatorname{Func}_{\mathcal L}=(\operatorname{Func}_{\mathcal L,w,s})_{(w,s)\in S^{<\omega}\times S},\qquad \operatorname{Rel}_{\mathcal L}=(\operatorname{Rel}_{\mathcal L,w})_{w\in S^{<\omega}},$$
all symbol-sets pairwise disjoint. Write $f:w\to s$ for $f\in\operatorname{Func}_{\mathcal L,w,s}$, and $R:w$ for $R\in\operatorname{Rel}_{\mathcal L,w}$.
**needs** `S` · **yields** `Σ_L`, `Rel_L` by splitting · **links** constants = the $w=()$ function symbols [Def 2.2]; **no formula sort** [Warning 2.7]; logical symbols $\neg,\to,\forall,=_s$ are not in $|\operatorname{Func}|$ or $|\operatorname{Rel}|$ [Rmk 2.6].

**`Var`** · Variable supply — `[Def 2.4]`
**type** $S$-sorted family of sets
$$\operatorname{Var}=(\operatorname{Var}_s)_{s\in S},\qquad \text{each }\operatorname{Var}_s\ \text{infinite, pairwise disjoint.}$$
**needs** `S` · **yields** the generators of `Term_L` · **links** infiniteness is what powers freshness and α-renaming (V).

**`Σ_L`** · Functional reduct (term signature) — `[Def 2.8]`
**type** many-sorted algebraic signature = (set, family of symbol-sets)
$$\Sigma_{\mathcal L}:=\big(S,(\operatorname{Func}_{\mathcal L,w,s})_{(w,s)}\big).$$
**needs** `L` · **yields** the notion of `Σ_L`-algebra; the input to `construct` · **links** = `Σ` of Part I, instantiated; carries **all** algebraic content of `L`; relations are excluded by construction.

**`Rel_L`** · Relational part — `[Def 2.9]`
**type** family of sets indexed by $S^{<\omega}$
$$\operatorname{Rel}_{\mathcal L}=(\operatorname{Rel}_{\mathcal L,w})_{w\in S^{<\omega}}.$$
**needs** `L` · **yields** the relation symbols of the atomic layer (IV) · **links** produces **no terms** — used only inside atomic formulas [Def 2.9].

**`Σ_L-Alg`** · $\Sigma_{\mathcal L}$-algebra — `[Def 3.1]`
**type** tuple = (sorted family of sets, family of functions)
$$\mathbf A=\big(A,(f^{\mathbf A})_{f\in|\operatorname{Func}_{\mathcal L}|}\big),\qquad A=(A_s)_{s\in S},\qquad f^{\mathbf A}:A_w\to A_s\ \ (f\in\operatorname{Func}_{\mathcal L,w,s}).$$
**needs** `Σ_L` · **yields** the targets term evaluation maps into · **links** a structure's algebraic reduct `M_alg` is one of these (VII); instance of `Σ-Alg` (I).

**`Term_L`** · $\mathcal L$-term algebra — `[Def 3.3, Thm 3.5]`
**type** algebra = (sorted family of sets, family of functions), **free** on `Var`
$$(\mathbf{Term}_{\mathcal L},\eta),\qquad \operatorname{Term}_{\mathcal L}=(\operatorname{Term}_{\mathcal L,s})_{s\in S},\qquad \eta_s:\operatorname{Var}_s\to\operatorname{Term}_{\mathcal L,s}.$$
**defining property (UMP)** for every $\Sigma_{\mathcal L}$-algebra $\mathbf A$ and sorted $g:\operatorname{Var}\to A$, a unique hom $\widehat g:\mathbf{Term}_{\mathcal L}\to\mathbf A$ with $\widehat g\circ\eta=g$.
**needs** `Σ_L`, `Var` · **yields** carrier = least sorted family closed under the $f^{\mathbf{Term}}$ containing $\eta(\operatorname{Var})$; structural induction and recursion · **links** **instance of** `T_Σ(X)` (I); unique up to unique generator-preserving iso [Thm 3.5].

## Development

> ⚙ **ENGINE · Construct** *(refired here)* — **drives** `Σ_L` ⟶ `Term_L`. **powered by** the least-fixed-point closure of the $\Sigma_{\mathcal L}$-operations over `Var`, plus freeness (unique reading). **enables** every interpretive use of terms (VI, VII). *This is Part I's `Construct` at $\Sigma=\Sigma_{\mathcal L}$, $X=\operatorname{Var}$ — no new mechanism, which is the whole point: the term layer is universal algebra.*

**Results (bundled).** *Language decomposition* $\mathcal L\equiv(\Sigma_{\mathcal L},\operatorname{Rel}_{\mathcal L})$ — function and relation data split cleanly with no shared primitive [Prop 2.10]. *Existence & rigidity* — `Term_L` exists, and any two free $\Sigma_{\mathcal L}$-algebras on `Var` are uniquely isomorphic over `Var` [Thm 3.5]. *Constants-as-nullary* — no separate primitive constant set [Def 2.2].

## Map

```mermaid
flowchart LR
    L["L = (S, Func, Rel)"] -->|split| SIGL["Σ_L"]
    L -->|split| RELL["Rel_L"]
    S["S"] --> VAR["Var"]
    SIGL -->|"⚙ construct"| TERM["Term_L (free on Var)"]
    VAR --> TERM
    SIGL -.->|instance of Σ| P1["T_Σ(X) — Part I"]
    TERM --> ATOM["Atom_L — Part IV"]
    RELL --> ATOM
```

The hand-off downstream: `Term_L` and `Rel_L` both feed `Atom_L`, where the **layer change** happens — relations applied to terms land in the *formula* world, which (IV) is a least closure, **not** an algebra.

---

*Parts IV–X to follow in this register: IV formula layer (the term→formula boundary, formulas as closure not algebra) · V binding (free variables, ≡_α, capture-avoiding substitution as a partial operation) · VI operational calculus (substitution monad, contexts, coloured clones) · VII semantics (structure, evaluation as the `interpret` engine refired, satisfaction, the substitution lemma) · VIII quotient / descent / Lindenbaum–Tarski / rewriting · IX deduction (⊢, soundness, Henkin completeness) · X model theory — then the consolidated master development map and the handle index close.*
