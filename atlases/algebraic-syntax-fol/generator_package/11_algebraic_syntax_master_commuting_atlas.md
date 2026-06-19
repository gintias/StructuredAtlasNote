---
title: "Algebraic Syntax — Master Commuting Atlas"
subtitle: "Single-Sorted Free Syntax, Presentations, Transfer, Contexts, Clones, Evaluation, Quotients, Descent, and the Two Galois Connections"
tags: [universal-algebra, syntax, term-algebra, trees, contexts, substitution, clones, polynomial-operations, evaluation, quotients, descent, galois-connections, diagrams, panel-atlas]
source-notes:
  - "Algebraic Syntax for First-Order Logic — Theory Skeleton Atlas"
  - "The Clone–Context–Descent Atlas"
  - "Clones and Term Operations – The Fundamental Galois Connections of Universal Algebra"
  - "Algebraic Syntax — Master Outline, Final"
reduction: "panel atlas; definitions, commuting diagrams, exact equations, minimal prose"
obsidian-compatible-latex: true
---

# Algebraic Syntax — Master Commuting Atlas

**Standing notation.**  $\Omega=(\Omega,\operatorname{ar})$ is a one-sorted finitary signature.  
$X,Y,Z$ are generator/variable sets; $X_n:=\{x_1,\dots,x_n\}$; $E_n:=\{\Box_1,\dots,\Box_n\}$.  
$\mathbf T_X:=\mathbf T_\Omega(X)$, $T_X:=T_\Omega(X)$, and $\eta_X:X\to T_X$ is insertion.  
For an $\Omega$-algebra $\mathbf A$, carrier $A$, and assignment $g:X\to A$,

$$
\operatorname{ev}_g:\mathbf T_X\to\mathbf A
$$

denotes the unique homomorphic extension.  
For $\sigma:X\to T_Y$, write $\widehat\sigma:T_X\to T_Y$ for the unique substitution homomorphism.  
For $g:X\to B$,

$$
\kappa_g:=\ker(\operatorname{ev}_g).
$$

For an algebra $\mathbf A$,

$$
\operatorname{op}^{\mathbf A}_n:T_\Omega(X_n)\to\operatorname{Clo}_n(\mathbf A),
\qquad
t\mapsto t^{\mathbf A},
$$

and

$$
\operatorname{Id}_n(\mathbf A):=\ker(\operatorname{op}^{\mathbf A}_n).
$$

> [!note] How to read this atlas
> The entire single-sorted development is governed by four commuting mechanisms:
>
> $$
> \text{UMP extension},\qquad
> \text{substitution/evaluation compatibility},\qquad
> \text{presentation transfer},\qquad
> \text{descent along quotients}.
> $$
>
> The repeated test is:
>
> $$
> \boxed{\text{Does the proposed map preserve the structure needed by the target?}}
> $$
>
> For homomorphisms: preserve operations.  
> For quotients: respect congruence classes.  
> For syntax operations: commute with substitution/superposition.  
> For semantic descent: send equivalent syntactic inputs to equivalent outputs.

---

## Panel 1 — Signature, algebra, and homomorphism square

A signature supplies operation types:

$$
f\in\Omega_n
\quad\Rightarrow\quad
f^{\mathbf A}:A^n\to A.
$$

A homomorphism $h:\mathbf A\to\mathbf B$ is exactly preservation:

$$
h(f^{\mathbf A}(a_1,\dots,a_n))
=
f^{\mathbf B}(h(a_1),\dots,h(a_n)).
$$

```mermaid
flowchart TD
    A["A^n"]
    B["A"]
    C["B^n"]
    D["B"]

    A -->|"f^A"| B
    C -->|"f^B"| D
    A -->|"h^n"| C
    B -->|"h"| D
```

$$
\boxed{h\circ f^{\mathbf A}=f^{\mathbf B}\circ h^n.}
$$

**Focus.** Every later square is a refinement of this preservation square.

*Provenance:* universal algebra core; algebraic syntax atlas Panels 1, 4.

---

## Panel 2 — Free algebra UMP triangle

$(\mathbf T_X,\eta_X)$ is free on $X$ iff every assignment $g:X\to A$ extends uniquely:

$$
\operatorname{ev}_g:\mathbf T_X\to\mathbf A,
\qquad
\operatorname{ev}_g\circ\eta_X=g.
$$

```mermaid
flowchart TD
    X["X"]
    TX["TΩ(X)"]
    A["A"]

    X -->|"η_X"| TX
    X -->|"g"| A
    TX -->|"ev_g unique hom."| A
```

$$
\boxed{\operatorname{Hom}_\Omega(\mathbf T_X,\mathbf A)\cong A^X.}
$$

**Focus.** Evaluation is not a recursively guessed map. It is the unique homomorphism forced by the generator assignment.

*Provenance:* algebraic syntax atlas Panels 6, 9.

---

## Panel 3 — Constructor-system criterion

A concrete carrier $C$ with insertion $\iota:X\to C$ and constructors

$$
\varphi_f:C^n\to C
$$

is free when it is generated and has unique decomposition.

```mermaid
flowchart LR
    A["constructor data<br/>(C, ι, φ_f)"]
    B["generatedness<br/>no junk"]
    C["unique decomposition<br/>no confusion"]
    D["structural recursion + induction"]
    E["UMP / freeness"]

    A --> B
    A --> C
    B --> D
    C --> D
    D --> E
```

$$
\boxed{\text{generatedness}+\text{unique decomposition}\Longrightarrow\text{free algebra}.}
$$

**Focus.** Trees, expressions, tuples, strings, and other carriers are verified intrinsically; none is mathematically canonical.

*Provenance:* master outline Volumes III–V.

---

## Panel 4 — Rigidity of free presentations

If $(\mathbf P_X,\iota_X^P)$ and $(\mathbf Q_X,\iota_X^Q)$ are both free on $X$, then there is a unique over-$X$ isomorphism

$$
\theta_X:\mathbf P_X\to\mathbf Q_X.
$$

```mermaid
flowchart TD
    X["X"]
    P["P(X)"]
    Q["Q(X)"]

    X -->|"ι_X^P"| P
    X -->|"ι_X^Q"| Q
    P -->|"θ_X unique"| Q
    Q -->|"θ_X^{-1} unique"| P
```

$$
\theta_X\circ \iota_X^P=\iota_X^Q.
$$

$$
\boxed{\text{free syntax is invariant; presentations are coordinates.}}
$$

**Focus.** This is the formal source of the transfer theorem.

*Provenance:* master outline Decisions 1, Volume VI; clone-context atlas Panel 2.

---

## Panel 5 — Transfer commutes with substitution

Given $\sigma:X\to P(Y)$, transport it to

$$
\sigma^\theta:X\to Q(Y),
\qquad
\sigma^\theta(x):=\theta_Y(\sigma(x)).
$$

Then substitution commutes with the presentation isomorphism.

```mermaid
flowchart TD
    PX["P(X)"]
    PY["P(Y)"]
    QX["Q(X)"]
    QY["Q(Y)"]

    PX -->|"σ̂^P"| PY
    QX -->|"σ̂^{Q}_{σ^θ}"| QY
    PX -->|"θ_X"| QX
    PY -->|"θ_Y"| QY
```

$$
\boxed{
\theta_Y\circ\widehat\sigma^{\,P}
=
\widehat{\sigma^\theta}^{\,Q}\circ\theta_X.
}
$$

**Focus.** Substitution is definable from freeness alone, hence transfers.

*Provenance:* transfer volume; master outline VI.6/VII.3.

---

## Panel 6 — Substitution is evaluation into syntax

A substitution

$$
\sigma:X\to T_Y
$$

is an assignment into the term algebra $\mathbf T_Y$. Its extension is the substitution map:

$$
\widehat\sigma:T_X\to T_Y.
$$

```mermaid
flowchart TD
    X["X"]
    TX["TΩ(X)"]
    TY["TΩ(Y)"]

    X -->|"η_X"| TX
    X -->|"σ"| TY
    TX -->|"σ̂"| TY
```

$$
\widehat\sigma\circ\eta_X=\sigma.
$$

$$
\boxed{\text{substitution}=\text{evaluation whose target is syntax}.}
$$

**Focus.** This is why all substitution laws are UMP consequences.

*Provenance:* algebraic syntax atlas Panel 16; master outline VII.3.

---

## Panel 7 — Substitution composition / Kleisli law

For

$$
\sigma:X\to T_Y,\qquad \tau:Y\to T_Z,
$$

define

$$
(\tau\star\sigma)(x):=\widehat\tau(\sigma(x)).
$$

Then

```mermaid
flowchart TD
    TX["TΩ(X)"]
    TY["TΩ(Y)"]
    TZ["TΩ(Z)"]

    TX -->|"σ̂"| TY
    TY -->|"τ̂"| TZ
    TX -->|"(τ⋆σ)^"| TZ
```

$$
\boxed{\widehat\tau\circ\widehat\sigma
=
\widehat{\tau\star\sigma}.}
$$

Identity substitution:

$$
\widehat{\eta_X}=\operatorname{id}_{T_X}.
$$

**Focus.** Associativity of substitution is associativity of this Kleisli composition.

*Provenance:* algebraic syntax atlas Panel 16; clone-context atlas Panel 1.

---

## Panel 8 — Evaluation–substitution square

Given

$$
\sigma:X\to T_Y,
\qquad
v:Y\to A,
$$

evaluate after substituting, or pull the valuation back and evaluate once.

```mermaid
flowchart TD
    TX["TΩ(X)"]
    TY["TΩ(Y)"]
    A["A"]

    TX -->|"σ̂"| TY
    TY -->|"ev_v"| A
    TX -->|"ev_{v⋆σ}"| A
```

where

$$
(v\star\sigma)(x):=\operatorname{ev}_v(\sigma(x)).
$$

$$
\boxed{
\operatorname{ev}_v\circ\widehat\sigma
=
\operatorname{ev}_{v\star\sigma}.
}
$$

**Focus.** This is the substitution lemma.

*Provenance:* algebraic syntax atlas Panel 17; master outline VII.3.

---

## Panel 9 — Homomorphism absorption

Given a homomorphism $h:\mathbf A\to\mathbf B$ and assignment $g:X\to A$,

```mermaid
flowchart TD
    TX["TΩ(X)"]
    A["A"]
    B["B"]

    TX -->|"ev_g"| A
    A -->|"h"| B
    TX -->|"ev_{h∘g}"| B
```

$$
\boxed{
h\circ\operatorname{ev}_g
=
\operatorname{ev}_{h\circ g}.
}
$$

**Focus.** Homomorphisms commute with term interpretation because both maps extend the same assignment $h\circ g$.

*Provenance:* four-corner calculus; clone-context atlas Panel 16.

---

## Panel 10 — The four-corner calculus

For

$$
\sigma:X\to T_Y,\qquad v:Y\to A,\qquad h:\mathbf A\to\mathbf B,
$$

every composite of substitution, evaluation, and homomorphism normalizes to one evaluation.

```mermaid
flowchart TD
    TX["TΩ(X)"]
    TY["TΩ(Y)"]
    A["A"]
    B["B"]

    TX -->|"σ̂"| TY
    TY -->|"ev_v"| A
    A -->|"h"| B
    TX -->|"ev_{v⋆σ}"| A
    TY -->|"ev_{h∘v}"| B
    TX -->|"ev_{h∘v⋆σ}"| B
```

$$
\boxed{
h\circ\operatorname{ev}_v\circ\widehat\sigma
=
\operatorname{ev}_{h\circ v\star\sigma}.
}
$$

**Focus.** This is the navigation calculus between syntax and semantics.

*Provenance:* clone-context atlas Panel 16; master outline VII.3/IX.

---

## Panel 11 — Tree extraction and carrier-free context

In the tree presentation, a position $p\in\operatorname{Pos}(t)$ gives a subtree $t|_p$ and extracted context

$$
C_{t,p}:=t[p:=\Box].
$$

The master decomposition is

$$
t=C_{t,p}[t|_p].
$$

```mermaid
flowchart TD
    T["tree t"]
    Sub["subtree t|_p"]
    Ctx["context C_{t,p}=t[p:=□]"]
    Recon["C_{t,p}[t|_p]=t"]

    T -->|"extract subtree"| Sub
    T -->|"extract context"| Ctx
    Sub --> Recon
    Ctx --> Recon
```

Replacement:

$$
t[p:=s]=C_{t,p}[s].
$$

$$
\boxed{\text{positions are tree-relative; contexts are free-algebra objects}.}
$$

**Focus.** The positional tree context is the model-relative shadow of the invariant object in $T_\Omega(X\sqcup\{\Box\})$.

*Provenance:* master outline IV.10, VI.5, VII.4; clone-context atlas Panel 7.

---

## Panel 12 — Hole-extended syntax and plugging

For $n$-holes,

$$
E_n:=\{\Box_1,\dots,\Box_n\},
\qquad
C\in T_\Omega(X\sqcup E_n).
$$

For $\bar s=(s_1,\dots,s_n)\in T_X^n$, define

$$
\sigma_{\bar s}:X\sqcup E_n\to T_X
$$

by

$$
\sigma_{\bar s}(x)=x,\qquad \sigma_{\bar s}(\Box_i)=s_i.
$$

```mermaid
flowchart TD
    A["X ⊔ E_n"]
    B["TΩ(X ⊔ E_n)"]
    C["TΩ(X)"]

    A -->|"η"| B
    A -->|"σ_s"| C
    B -->|"σ̂_s"| C
```

$$
\boxed{
C[s_1,\dots,s_n]=\widehat{\sigma_{\bar s}}(C).
}
$$

**Focus.** Plugging is substitution at holes.

*Provenance:* clone-context atlas Panels 3–4; master outline VII.4.

---

## Panel 13 — Context composition

For one-hole contexts

$$
C,D\in T_\Omega(X\sqcup\{\Box\}),
$$

define

$$
C\circ D:=C[\Box\mapsto D].
$$

Then

```mermaid
flowchart TD
    S["s"]
    DS["D[s]"]
    CDS["C[D[s]]"]
    COMP["(C∘D)[s]"]

    S -->|"D"| DS
    DS -->|"C"| CDS
    S -->|"C∘D"| COMP
    COMP -->|"="| CDS
```

$$
\boxed{P_{C\circ D}=P_C\circ P_D.}
$$

The identity context is $\Box$.

$$
\boxed{T_\Omega(X\sqcup\{\Box\})\text{ forms a context monoid under plugging}.}
$$

**Focus.** Typed/sorted contexts later refine this monoid into a profiled category.

*Provenance:* tree volume context monoid; clone-context atlas Panel 6.

---

## Panel 14 — Substitution distributes over plugging

Let

$$
C\in T_\Omega(X\sqcup E_n),
\qquad
\tau:X\to T_Y.
$$

Extend $\tau$ to holes by

$$
\tau^\Box(x)=\tau(x),
\qquad
\tau^\Box(\Box_i)=\Box_i.
$$

```mermaid
flowchart TD
    C["C ∈ TΩ(X ⊔ E_n)"]
    PlugX["C[s₁,…,s_n] ∈ TΩ(X)"]
    CY["τ^□(C) ∈ TΩ(Y ⊔ E_n)"]
    PlugY["τ(C[s₁,…,s_n]) ∈ TΩ(Y)"]

    C -->|"plug s_i"| PlugX
    C -->|"substitute τ on parameters"| CY
    PlugX -->|"τ̂"| PlugY
    CY -->|"plug τ̂(s_i)"| PlugY
```

$$
\boxed{
\widehat\tau(C[s_1,\dots,s_n])
=
\widehat{\tau^\Box}(C)[\widehat\tau(s_1),\dots,\widehat\tau(s_n)].
}
$$

**Focus.** This is the algebraic version of “substitution commutes with extraction and filling.”

*Provenance:* clone-context atlas Panel 8; master outline VII.4.

---

## Panel 15 — Context closure equals congruence generation

For $E\subseteq T_X\times T_X$, the congruence generated by $E$ is obtained by replacing equals inside arbitrary contexts and chaining.

```mermaid
flowchart LR
    E["generating pairs E"]
    C["context instances C[ℓ] ~ C[r]"]
    Chain["reflexive/symmetric/transitive closure"]
    Cong["Cg_T(E)"]

    E --> C --> Chain --> Cong
```

$$
(s,t)\in\operatorname{Cg}_{\mathbf T_X}(E)
$$

iff there is a chain

$$
s=w_0,\dots,w_k=t
$$

with each step

$$
\{w_{j-1},w_j\}=\{C_j[\ell_j],C_j[r_j]\}
$$

for $(\ell_j,r_j)\in E\cup E^{-1}$.

$$
\boxed{\text{syntax congruence calculus}=\text{context replacement calculus}.}
$$

**Focus.** Context closure is not a syntactic hack; it is Mal'cev translation closure specialized to the term algebra.

*Provenance:* clone-context atlas Panel 10; master outline IX.5.

---

## Panel 16 — The syntax clone

The syntax clone is the arity tower

$$
\mathcal T_\Omega:=\big(T_\Omega(X_n)\big)_{n\ge1}.
$$

For

$$
u\in T_\Omega(X_n),\qquad v_i\in T_\Omega(X_m),
$$

superposition is substitution:

$$
u[v_1,\dots,v_n]:=u[x_i\mapsto v_i]_{i=1}^n.
$$

```mermaid
flowchart TD
    A["u ∈ TΩ(X_n)"]
    B["v₁,…,v_n ∈ TΩ(X_m)"]
    C["u[v₁,…,v_n] ∈ TΩ(X_m)"]

    A --> C
    B --> C
```

$$
T_\Omega(X_n)\times T_\Omega(X_m)^n\to T_\Omega(X_m).
$$

$$
\boxed{\text{clone laws}=\text{substitution laws in fixed-arity form}.}
$$

**Focus.** The free algebra is arity-one syntax; the syntax clone is all arities at once.

*Provenance:* clones term operations note §6; clone-context atlas Panel 1.

---

## Panel 17 — Free-presentation transfer is a clone isomorphism

For two free presentations $P,Q$, the maps

$$
\theta_n:P(X_n)\to Q(X_n)
$$

assemble into a clone isomorphism.

```mermaid
flowchart TD
    A["P(X_n) × P(X_m)^n"]
    B["P(X_m)"]
    C["Q(X_n) × Q(X_m)^n"]
    D["Q(X_m)"]

    A -->|"superposition in P"| B
    C -->|"superposition in Q"| D
    A -->|"θ_n × θ_m^n"| C
    B -->|"θ_m"| D
```

$$
\boxed{
\theta_m(u[v_1,\dots,v_n])
=
\theta_n(u)[\theta_m(v_1),\dots,\theta_m(v_n)].
}
$$

**Focus.** This is the full mathematical content of “all free carriers present the same syntax.”

*Provenance:* master outline VI.6/VII.5; clone-context atlas Panel 2.

---

## Panel 18 — Term operations of the term algebra

For $t\in T_\Omega(X_n)$, the term operation on the term algebra $T_X$ is

$$
t^{\mathbf T_X}(s_1,\dots,s_n)
=
t[x_1\mapsto s_1,\dots,x_n\mapsto s_n].
$$

```mermaid
flowchart LR
    A["t ∈ TΩ(X_n)"]
    B["substitution map t^T"]
    C["Clo_n(TΩ(X))"]

    A --> B --> C
```

When $X$ has at least $n$ distinct variables,

$$
\operatorname{op}^{\mathbf T_X}_n:T_\Omega(X_n)\to\operatorname{Clo}_n(\mathbf T_X)
$$

is injective:

$$
s^{\mathbf T_X}=t^{\mathbf T_X}\iff s=t.
$$

$$
\boxed{\operatorname{Id}_n(\mathbf T_X)=\Delta,\qquad \operatorname{Clo}_n(\mathbf T_X)\cong T_\Omega(X_n).}
$$

**Focus.** Raw syntax satisfies no nontrivial laws against itself when enough variables are available.

*Provenance:* clones term operations note §6; master outline VII.5.

---

## Panel 19 — Templates and syntactic polynomial operations

A template in $n$ holes over $X$ is

$$
u\in T_\Omega(X_n\sqcup X).
$$

It induces

$$
P_u:T_X^n\to T_X,
\qquad
P_u(s_1,\dots,s_n)
=
u[x_i\mapsto s_i,\;y\mapsto y\ (y\in X)].
$$

```mermaid
flowchart TD
    A["u ∈ TΩ(X_n ⊔ X)"]
    B["P_u : T_X^n → T_X"]
    C["Pol_n(T_X)"]

    A -->|"substitute into argument variables"| B
    B --> C
```

$$
\boxed{
\operatorname{Pol}_n(\mathbf T_X)
=
\{P_u:u\in T_\Omega(X_n\sqcup X)\}.
}
$$

With a sufficiently large parameter reservoir, $u\mapsto P_u$ is bijective.

**Focus.** Polynomial operations on raw syntax are exactly template operations.

*Provenance:* clones term operations note §6.2; clone-context atlas Panel 3.

---

## Panel 20 — Contexts as the linear/multihole face of templates

A context is

$$
C\in T_\Omega(X\sqcup E_n).
$$

Reading $\Box_i$ as $x_i$ identifies contexts with templates up to atom renaming.

```mermaid
flowchart LR
    A["contexts<br/>TΩ(X ⊔ E_n)"]
    B["templates<br/>TΩ(X_n ⊔ X)"]
    C["polynomial operations<br/>Pol_n(T_X)"]

    A -->|"□ᵢ ↦ xᵢ"| B
    B -->|"u ↦ P_u"| C
```

Linear $n$-hole contexts:

$$
\text{each }\Box_i\text{ occurs exactly once}
$$

correspond to multilinear template operations.

$$
\boxed{\text{contexts}=\text{polynomial syntax read operationally as filling}.}
$$

**Focus.** Contexts are not an add-on to the clone story; they are the polynomial/contextual face of the syntax clone.

*Provenance:* master outline VII.4/VII.5; clone-context atlas Panels 3, 9.

---

## Panel 21 — Interpretation as a clone homomorphism

For every algebra $\mathbf A$,

$$
\operatorname{op}^{\mathbf A}_n:T_\Omega(X_n)\to\operatorname{Clo}_n(\mathbf A),
\qquad
t\mapsto t^{\mathbf A},
$$

assembles into a clone homomorphism

$$
\operatorname{op}^{\mathbf A}:\mathcal T_\Omega\to\operatorname{Clo}(\mathbf A).
$$

```mermaid
flowchart TD
    A["TΩ(X_n) × TΩ(X_m)^n"]
    B["TΩ(X_m)"]
    C["Clo_n(A) × Clo_m(A)^n"]
    D["Clo_m(A)"]

    A -->|"syntax superposition"| B
    C -->|"operation superposition"| D
    A -->|"op_n^A × (op_m^A)^n"| C
    B -->|"op_m^A"| D
```

$$
\boxed{
\operatorname{op}^{\mathbf A}_m(u[v_1,\dots,v_n])
=
\operatorname{op}^{\mathbf A}_n(u)
(\operatorname{op}^{\mathbf A}_m(v_1),\dots,\operatorname{op}^{\mathbf A}_m(v_n)).
}
$$

**Focus.** Interpretation commutes with superposition.

*Provenance:* clones term operations note §§3, 9; clone-context atlas Panel 11.

---

## Panel 22 — Operation kernel: identities

The operation map factors through its kernel:

```mermaid
flowchart TD
    Tn["TΩ(X_n)"]
    Clo["Clo_n(A)"]
    Quot["TΩ(X_n) / Id_n(A)"]

    Tn -->|"op_n^A"| Clo
    Tn -->|"nat"| Quot
    Quot -->|"≅"| Clo
```

$$
\operatorname{Id}_n(\mathbf A)=\ker(\operatorname{op}^{\mathbf A}_n).
$$

$$
\boxed{
T_\Omega(X_n)/\operatorname{Id}_n(\mathbf A)
\cong
\operatorname{Clo}_n(\mathbf A).
}
$$

**Focus.** Identities are operation-level semantic identifications: two terms are identified iff they induce the same operation under all valuations.

*Provenance:* clones term operations note §3.2; clone-context atlas Panel 12.

---

## Panel 23 — Element kernel: evaluation under one assignment

For $g:X\to B$,

$$
\kappa_g=\ker(\operatorname{ev}_g).
$$

```mermaid
flowchart TD
    TX["TΩ(X)"]
    C["⟨g[X]⟩_B"]
    Q["TΩ(X)/κ_g"]

    TX -->|"ev_g"| C
    TX -->|"nat_{κ_g}"| Q
    Q -->|"≅"| C
```

$$
\boxed{
T_\Omega(X)/\kappa_g
\cong
\langle g[X]\rangle_{\mathbf B}.
}
$$

**Focus.** A generated subalgebra is syntax modulo the semantic equalities forced by one generator assignment.

*Provenance:* algebraic syntax atlas Panels 23–25; clone terms note Notation 1.1.3.

---

## Panel 24 — Two kernels, two collapses

```mermaid
flowchart TD
    A["TΩ(X)<br/>one variable reservoir"]
    B["TΩ(X)/κ_g"]
    C["⟨g[X]⟩_B"]

    D["TΩ(X_n)<br/>arity-n syntax"]
    E["TΩ(X_n)/Id_n(A)"]
    F["Clo_n(A)"]

    A -->|"quotient by κ_g"| B
    B -->|"≅"| C

    D -->|"quotient by Id_n(A)"| E
    E -->|"≅"| F
```

$$
\boxed{
\kappa_g=\text{one-assignment element collapse};
\qquad
\operatorname{Id}_n(\mathbf A)=\text{all-assignments operation collapse}.
}
$$

Also:

$$
\operatorname{Id}_X(\mathbf B)=\bigcap_{v:X\to B}\kappa_v.
$$

**Focus.** Valuation kernels and clone kernels are related but not interchangeable.

*Provenance:* clone-context atlas Panel 12; clones term operations note §§3, 7, 8.

---

## Panel 25 — Descent of an operation along a congruence

Let

$$
F:T_X^n\to T_X,\qquad \theta\in\operatorname{Con}(\mathbf T_X).
$$

$F$ descends along $\theta$ iff

$$
(s_i,t_i)\in\theta\ \forall i
\Longrightarrow
(F(\bar s),F(\bar t))\in\theta.
$$

```mermaid
flowchart TD
    TN["T_X^n"]
    T["T_X"]
    QN["(T_X/θ)^n"]
    Q["T_X/θ"]

    TN -->|"F"| T
    TN -->|"nat_θ^n"| QN
    T -->|"nat_θ"| Q
    QN -->|"F̃"| Q
```

$$
\boxed{
\operatorname{nat}_\theta\circ F
=
\widetilde F\circ(\operatorname{nat}_\theta)^n.
}
$$

**Focus.** Compatibility with the congruence is exactly well-definedness on quotient classes.

*Provenance:* algebraic syntax atlas Panels 27–29; clone terms note §7.

---

## Panel 26 — Polynomial operations descend unconditionally

If

$$
P\in\operatorname{Pol}_n(\mathbf T_X),
$$

then $P$ is compatible with every congruence $\theta$.

```mermaid
flowchart TD
    TN["T_X^n"]
    T["T_X"]
    QN["(T_X/θ)^n"]
    Q["T_X/θ"]

    TN -->|"P ∈ Pol_n(T_X)"| T
    TN -->|"nat_θ^n"| QN
    T -->|"nat_θ"| Q
    QN -->|"P̃ ∈ Pol_n(T_X/θ)"| Q
```

$$
\boxed{
\operatorname{nat}_\theta(P(\bar s))
=
\widetilde P([\bar s]_\theta).
}
$$

**Focus.** Templates carry their own descent certificate.

*Provenance:* clone-context atlas Panel 13; master outline VIII–IX.

---

## Panel 27 — Evaluation descent / build–evaluate theorem

Let $C:=\langle g[X]\rangle_{\mathbf B}$. For $P\in\operatorname{Pol}_n(\mathbf T_X)$,

```mermaid
flowchart TD
    TN["T_X^n"]
    T["T_X"]
    CN["C^n"]
    C["C"]

    TN -->|"P"| T
    TN -->|"(ev_g)^n"| CN
    T -->|"ev_g"| C
    CN -->|"P^g"| C
```

$$
\boxed{
\operatorname{ev}_g(P(\bar s))
=
P^g(\operatorname{ev}_g(s_1),\dots,\operatorname{ev}_g(s_n)).
}
$$

Equivalently:

$$
\text{build in syntax then evaluate}
=
\text{evaluate inputs then build concretely}.
$$

**Focus.** This is the central syntax–semantics navigation square.

*Provenance:* clone-context atlas Panel 14; clones term operations note §7.

---

## Panel 28 — Polynomial clone surjection induced by evaluation

The preceding square assembles over all arities into a clone homomorphism

$$
\operatorname{Pol}(\mathbf T_X)\twoheadrightarrow\operatorname{Pol}(\mathbf C),
\qquad
P\mapsto P^g.
$$

```mermaid
flowchart LR
    A["Pol(T_X)"]
    B["Pol(C)"]

    A -->|"evaluate parameters / descend"| B
```

Compatibility with superposition:

$$
\boxed{
(P(Q_1,\dots,Q_n))^g
=
P^g(Q_1^g,\dots,Q_n^g).
}
$$

**Focus.** The concrete polynomial calculus of a generated algebra is the descended image of the syntactic template calculus.

*Provenance:* clone-context atlas Panel 15.

---

## Panel 29 — Quotient syntax and substitution on quotients

Let $\theta_X\in\operatorname{Con}(\mathbf T_X)$ and $\theta_Y\in\operatorname{Con}(\mathbf T_Y)$.  
A substitution $\sigma:X\to T_Y$ induces

$$
\bar\sigma:T_X/\theta_X\to T_Y/\theta_Y
$$

iff

$$
(s,t)\in\theta_X\Rightarrow(\widehat\sigma(s),\widehat\sigma(t))\in\theta_Y.
$$

```mermaid
flowchart TD
    TX["T_X"]
    TY["T_Y"]
    QX["T_X/θ_X"]
    QY["T_Y/θ_Y"]

    TX -->|"σ̂"| TY
    TX -->|"nat_X"| QX
    TY -->|"nat_Y"| QY
    QX -->|"σ̄ exists iff compatible"| QY
```

$$
\boxed{
\operatorname{nat}_Y\circ\widehat\sigma
=
\bar\sigma\circ\operatorname{nat}_X.
}
$$

**Focus.** Substitution on quotient syntax is not automatic; it requires invariance of the source congruence under the substitution.

*Provenance:* algebraic syntax atlas Panel 29; master outline IX.

---

## Panel 30 — Fully invariant congruence

A congruence $\theta\in\operatorname{Con}(\mathbf T_X)$ is fully invariant iff every endosubstitution preserves it:

$$
(s,t)\in\theta
\Rightarrow
(\widehat\sigma(s),\widehat\sigma(t))\in\theta
\qquad
(\sigma:X\to T_X).
$$

```mermaid
flowchart LR
    E["equations E"]
    Cg["Cg_T(E)<br/>context closure"]
    FI["Cg_T^fi(E)<br/>context + substitution closure"]

    E --> Cg --> FI
```

$$
\boxed{
\text{equational theories}=\text{fully invariant congruences on syntax}.}
$$

**Focus.** Context closure gives congruence; substitution closure gives schematic/equational invariance.

*Provenance:* master outline IX.7–IX.8; clones term operations note §8.

---

## Panel 31 — Pol–Inv Galois connection

On a fixed carrier $A$, operations and relations are connected by preservation.

$$
\operatorname{Inv}(\mathcal F)
=
\{\rho:\text{every }F\in\mathcal F\text{ preserves }\rho\},
$$

$$
\operatorname{Pol}(\mathcal R)
=
\{F:\text{every }\rho\in\mathcal R\text{ is preserved by }F\}.
$$

```mermaid
flowchart LR
    Ops["operations on A"]
    Rels["relations on A"]

    Ops -->|"Inv"| Rels
    Rels -->|"Pol"| Ops
```

$$
\boxed{
\mathcal F\subseteq\operatorname{Pol}(\mathcal R)
\iff
\mathcal R\subseteq\operatorname{Inv}(\mathcal F).
}
$$

**Focus.** Pol–Inv is fixed-carrier structure: operations versus relations on one set.

*Provenance:* clones term operations note §5; master outline VIII.

---

## Panel 32 — Id–Mod Galois connection

For equations $E$ and classes of algebras $\mathcal K$,

$$
\operatorname{Mod}(E)
=
\{\mathbf A:\mathbf A\models E\},
$$

$$
\operatorname{Id}(\mathcal K)
=
\{s\approx t:\forall\mathbf A\in\mathcal K,\ \mathbf A\models s\approx t\}.
$$

```mermaid
flowchart LR
    Eq["equations / syntax"]
    Alg["classes of Ω-algebras"]

    Eq -->|"Mod"| Alg
    Alg -->|"Id"| Eq
```

$$
\boxed{
E\subseteq\operatorname{Id}(\mathcal K)
\iff
\mathcal K\subseteq\operatorname{Mod}(E).
}
$$

Closed equation sets are equational theories; closed algebra classes are varieties.

**Focus.** Id–Mod is fixed-signature structure: syntax versus model classes.

*Provenance:* clones term operations note §8; master outline IX.

---

## Panel 33 — Bridge between the two Galois connections

The operation map

$$
\operatorname{op}^{\mathbf A}:\mathcal T_\Omega\to\operatorname{Clo}(\mathbf A)
$$

connects fixed-signature syntax to fixed-carrier operation structure.

```mermaid
flowchart TD
    Syn["syntax clone 𝒯Ω"]
    Clo["Clo(A)"]
    Id["Id(A)=ker(op^A)"]
    PolInv["Pol–Inv on carrier A"]
    IdMod["Id–Mod on signature Ω"]

    Syn -->|"op^A"| Clo
    Syn -->|"kernel"| Id
    Id -->|"quotient"| Clo
    Clo --> PolInv
    Syn --> IdMod
```

$$
\boxed{
\operatorname{Id}(\mathbf A)\text{ measures syntax lost under }\operatorname{op}^{\mathbf A};
\quad
\operatorname{Clo}(\mathbf A)\text{ is what remains operationally.}
}
$$

**Focus.** Id–Mod controls which terms collapse; Pol–Inv controls what the resulting operations preserve.

*Provenance:* clones term operations note §10; master outline XI.

---

## Panel 34 — Rewriting as a quotient section when convergent

If a rewrite system presents a congruence $\theta$ and is terminating + confluent, then every term has a unique normal form $\operatorname{nf}(t)$.

```mermaid
flowchart TD
    T["T_X"]
    NF["NF"]
    Q["T_X/θ"]

    T -->|"nf"| NF
    T -->|"nat_θ"| Q
    NF -->|"≅"| Q
```

$$
\boxed{
\operatorname{nat}_\theta
=
\gamma\circ\operatorname{nf}.
}
$$

**Focus.** Normal forms give canonical representatives only under convergence. Without convergence, quotient syntax exists algebraically but lacks a canonical section.

*Provenance:* master outline X; synthesis volume.

---

## Panel 35 — Master omnibus diagram

```mermaid
flowchart TD
    Free["free syntax TΩ(X)<br/>element level"]
    Syn["syntax clone 𝒯Ω=(TΩ(X_n))_n<br/>operation level"]
    Ctx["contexts/templates TΩ(X ⊔ E_n)"]
    PolT["Pol(TΩ(X))"]
    CloA["Clo(A)"]
    IdA["Id(A)=ker(op^A)"]
    Ev["ev_g : TΩ(X) → B"]
    Kappa["κ_g=ker(ev_g)"]
    Quot["TΩ(X)/κ_g"]
    Gen["⟨g[X]⟩_B"]
    PolGen["Pol(⟨g[X]⟩_B)"]
    Pinv["Pol–Inv<br/>fixed carrier"]
    Imod["Id–Mod<br/>fixed signature"]
    Rew["rewriting / normal forms"]

    Free --> Syn
    Ctx --> PolT
    Syn -->|"op^A"| CloA
    Syn -->|"quotient by Id(A)"| IdA
    IdA --> CloA

    Free -->|"ev_g"| Ev
    Ev --> Kappa
    Free -->|"quotient by κ_g"| Quot
    Quot -->|"≅"| Gen

    PolT -->|"descend along κ_g"| PolGen
    Gen --> PolGen

    CloA --> Pinv
    Syn --> Imod

    Quot --> Rew
    Rew -->|"canonical section only if convergent"| Free
```

$$
\boxed{
\text{syntax builds freely;}
\quad
\text{substitution composes internally;}
\quad
\text{evaluation interprets externally;}
\quad
\text{kernels measure collapse;}
\quad
\text{descent is compatibility with that collapse.}
}
$$

**Focus.** This is the single-sorted mathematical spine.

*Provenance:* master outline Volumes I–XI; all atlas sources.

---

## Panel 36 — Placement in the master outline

```mermaid
flowchart LR
    I["I Set closure"]
    II["II UA core"]
    III["III Freeness + Criterion"]
    IV["IV Trees"]
    V["V Other carriers"]
    VI["VI Transfer"]
    VII["VII Syntax operations"]
    VIII["VIII Clones + Pol–Inv"]
    IX["IX Evaluation + Id–Mod + descent"]
    X["X Rewriting"]
    XI["XI Synthesis"]

    I --> II --> III --> IV --> VI --> VII --> VIII --> IX --> X --> XI
    III --> V --> VI
    VII --> IX
    VIII --> XI
    IX --> XI
```

$$
\boxed{
\text{Volumes VII–IX are the commuting-calculus core: substitution/context/clone }\to\text{ evaluation/descent/Galois.}
}
$$

**Focus.** The earlier volumes certify syntax; the middle volumes operate on it; the later volumes quotient, reason, and rewrite.

*Provenance:* Master Outline — Final.
