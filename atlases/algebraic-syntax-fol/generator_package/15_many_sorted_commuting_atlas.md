---
title: "Many-Sorted Algebraic Syntax — Commuting Atlas"
subtitle: "Sort-Indexed Free Syntax, Profiled Substitution, Typed Contexts, Sorted Evaluation, Quotients, Descent, and the Many-Sorted Clone View"
tags: [many-sorted-algebra, typed-syntax, sorted-term-algebra, typed-contexts, substitution, evaluation, quotients, descent, clones, diagrams, panel-atlas]
source-notes:
  - "Many-Sorted Algebraic Syntax — Basic Theory Atlas"
  - "Algebraic Syntax — Master Commuting Atlas"
  - "The Clone–Context–Descent Atlas"
reduction: "many-sorted mirror of the single-sorted atlas; profile conditions explicit"
obsidian-compatible-latex: true
---

# Many-Sorted Algebraic Syntax — Commuting Atlas

**Standing notation.** $S$ is a set of sorts.  
A sorted set is $X=(X_s)_{s\in S}$.  
A sorted signature $\Sigma$ consists of symbols

$$
f:s_1\cdots s_n\to s.
$$

A $\Sigma$-algebra $\mathbf A$ has carriers $A_s$ and operations

$$
f^{\mathbf A}:A_{s_1}\times\cdots\times A_{s_n}\to A_s.
$$

The sorted term algebra on $X$ is $\mathbf T_\Sigma(X)$, with carrier family

$$
T_\Sigma(X)_s.
$$

For a sorted assignment $g:X\to A$, evaluation is

$$
\operatorname{ev}_g:\mathbf T_\Sigma(X)\to\mathbf A,
\qquad
(\operatorname{ev}_g)_s:T_\Sigma(X)_s\to A_s.
$$

For a profile $\vec s=(s_1,\dots,s_n)$, write

$$
X_{\vec s}:=\{x_1:s_1,\dots,x_n:s_n\}.
$$

For typed holes,

$$
E_{\vec s}:=\{\Box_1:s_1,\dots,\Box_n:s_n\}.
$$

> [!note] How to read this atlas
> The many-sorted theory is the single-sorted theory indexed by sorts.  
> Every construction survives, but every map must now respect a profile:
>
> $$
> f:s_1\cdots s_n\to s.
> $$
>
> The governing rule is:
>
> $$
> \boxed{\text{arity correctness}+\text{sort-profile correctness}=\text{typed syntax}.}
> $$
>
> Whenever a square commutes in the single-sorted atlas, the many-sorted version is the same square with one component for each output sort and one product over the declared input sorts.

---

## Panel 1 — The sortwise translation rule

```text
single-sorted                 many-sorted
─────────────                 ───────────
set X                         family (X_s)_{s∈S}
carrier A                     family (A_s)_{s∈S}
operation A^n → A             ∏ᵢ A_{sᵢ} → A_s
map A → B                     family (A_s → B_s)_s
term set T(X)                 family (T(X)_s)_s
congruence θ                  family (θ_s)_s
quotient A/θ                  family (A_s/θ_s)_s
clone                         profile-indexed operation system
context                       output sort + typed holes
```

```mermaid
flowchart LR
    A["single-sorted UA"]
    B["replace carrier by S-indexed family"]
    C["enforce profiles f:s₁…sₙ→s"]
    D["many-sorted UA"]

    A --> B --> C --> D
```

$$
\boxed{\text{The theory is not rebuilt; it is profiled.}}
$$

**Focus.** The only new complexity is bookkeeping discipline.

*Provenance:* many-sorted basic atlas Panel 1.

---

## Panel 2 — Sorted signatures as formation rules

A symbol is not merely an arity; it is a constructor profile:

$$
f:s_1\cdots s_n\to s.
$$

```mermaid
flowchart LR
    F["f"]
    I["input sorts<br/>s₁,…,sₙ"]
    O["output sort<br/>s"]

    F --> I
    F --> O
```

Constants are nullary profiles:

$$
c:\to s.
$$

$$
\boxed{\text{arity says how many children; sorting says which kinds.}}
$$

**Focus.** A term is not first built and then typed; it is formed with a sort.

*Provenance:* many-sorted basic atlas Panel 2.

---

## Panel 3 — Sorted homomorphism square

A homomorphism $h:\mathbf A\to\mathbf B$ is a family

$$
h_s:A_s\to B_s
$$

such that for every $f:s_1\cdots s_n\to s$,

```mermaid
flowchart TD
    A["A_{s₁} × ⋯ × A_{sₙ}"]
    B["A_s"]
    C["B_{s₁} × ⋯ × B_{sₙ}"]
    D["B_s"]

    A -->|"f^A"| B
    C -->|"f^B"| D
    A -->|"h_{s₁} × ⋯ × h_{sₙ}"| C
    B -->|"h_s"| D
```

$$
\boxed{
h_s(f^{\mathbf A}(a_1,\dots,a_n))
=
f^{\mathbf B}(h_{s_1}(a_1),\dots,h_{s_n}(a_n)).
}
$$

**Focus.** There is one preservation square per constructor profile.

*Provenance:* many-sorted basic atlas Panel 3.

---

## Panel 4 — Sorted term formation

Variables and constructors generate sorted term families:

$$
\frac{x\in X_s}{x\in T_\Sigma(X)_s}
\qquad
\frac{t_i\in T_\Sigma(X)_{s_i}}{f(t_1,\dots,t_n)\in T_\Sigma(X)_s}
\quad(f:s_1\cdots s_n\to s).
$$

```mermaid
flowchart TD
    X["variables X_s"]
    C["constants c:→s"]
    F["constructor applications f(t₁,…,tₙ)"]
    T["TΣ(X)_s"]

    X --> T
    C --> T
    F --> T
```

$$
\boxed{\text{each term has a unique output sort by construction}.}
$$

**Focus.** Malformed expressions simply are not elements of any $T_\Sigma(X)_s$.

*Provenance:* many-sorted basic atlas Panel 4.

---

## Panel 5 — Sorted free algebra UMP

The sorted insertion is a family

$$
\eta_X=(\eta_{X,s}:X_s\to T_\Sigma(X)_s)_{s\in S}.
$$

For every sorted assignment $g:X\to A$, there is a unique sorted homomorphism

$$
\operatorname{ev}_g:\mathbf T_\Sigma(X)\to\mathbf A
$$

with

$$
(\operatorname{ev}_g)_s\circ\eta_{X,s}=g_s.
$$

```mermaid
flowchart TD
    X["X"]
    T["TΣ(X)"]
    A["A"]

    X -->|"η_X"| T
    X -->|"g"| A
    T -->|"ev_g unique sorted hom."| A
```

$$
\boxed{
\operatorname{Hom}_\Sigma(\mathbf T_\Sigma(X),\mathbf A)\cong
\prod_{s\in S}A_s^{X_s}.
}
$$

**Focus.** The UMP survives verbatim after replacing sets by sorted families.

*Provenance:* many-sorted basic atlas Panel 6.

---

## Panel 6 — Structural induction and recursion are simultaneous over sorts

A property family $P_s(t)$ holds for all typed terms if it is closed under every formation rule:

$$
P_{s_i}(t_i)\ (i=1,\dots,n)
\Longrightarrow
P_s(f(t_1,\dots,t_n)).
$$

```mermaid
flowchart LR
    A["base cases x∈X_s and c:→s"]
    B["constructor steps by profile"]
    C["all terms in all TΣ(X)_s"]

    A --> B --> C
```

$$
\boxed{\text{sorted induction}=\text{mutual induction over all sorts}.}
$$

**Focus.** Recursion clauses must produce an output in the declared output sort.

*Provenance:* many-sorted basic atlas Panel 7.

---

## Panel 7 — Sorted substitution is evaluation into syntax

A sorted substitution

$$
\sigma:X\to T_\Sigma(Y)
$$

means

$$
\sigma_s:X_s\to T_\Sigma(Y)_s
$$

for each $s$. Its unique extension is

$$
\widehat\sigma:\mathbf T_\Sigma(X)\to\mathbf T_\Sigma(Y).
$$

```mermaid
flowchart TD
    X["X"]
    TX["TΣ(X)"]
    TY["TΣ(Y)"]

    X -->|"η_X"| TX
    X -->|"σ"| TY
    TX -->|"σ̂"| TY
```

Componentwise:

$$
\widehat\sigma_s:T_\Sigma(X)_s\to T_\Sigma(Y)_s.
$$

$$
\boxed{\text{sorted substitution preserves every term's sort}.}
$$

**Focus.** A substitution cannot send a variable of sort $s$ to a term of sort $r\neq s$.

*Provenance:* many-sorted basic atlas Panel 9.

---

## Panel 8 — Sorted substitution composition

For sorted substitutions

$$
\sigma:X\to T_\Sigma(Y),
\qquad
\tau:Y\to T_\Sigma(Z),
$$

define

$$
(\tau\star\sigma)_s(x):=\widehat\tau_s(\sigma_s(x)).
$$

```mermaid
flowchart TD
    TX["TΣ(X)"]
    TY["TΣ(Y)"]
    TZ["TΣ(Z)"]

    TX -->|"σ̂"| TY
    TY -->|"τ̂"| TZ
    TX -->|"(τ⋆σ)^"| TZ
```

$$
\boxed{\widehat\tau\circ\widehat\sigma=\widehat{\tau\star\sigma}.}
$$

**Focus.** Kleisli composition remains sortwise.

*Provenance:* single-sorted substitution law; many-sorted basic atlas Panel 9.

---

## Panel 9 — Evaluation and substitution commute

Given

$$
\sigma:X\to T_\Sigma(Y),
\qquad
v:Y\to A,
$$

define

$$
(v\star\sigma)_s(x):=(\operatorname{ev}_v)_s(\sigma_s(x)).
$$

```mermaid
flowchart TD
    TX["TΣ(X)"]
    TY["TΣ(Y)"]
    A["A"]

    TX -->|"σ̂"| TY
    TY -->|"ev_v"| A
    TX -->|"ev_{v⋆σ}"| A
```

$$
\boxed{
\operatorname{ev}_v\circ\widehat\sigma
=
\operatorname{ev}_{v\star\sigma}.
}
$$

Componentwise:

$$
(\operatorname{ev}_v)_s(\widehat\sigma_s(t))
=
(\operatorname{ev}_{v\star\sigma})_s(t).
$$

**Focus.** The substitution lemma is profile-preserving.

*Provenance:* many-sorted basic atlas Panel 10.

---

## Panel 10 — Sorted presentation transfer

If $\mathbf P(X)$ and $\mathbf Q(X)$ are two sorted free presentations on $X$, there is a unique over-$X$ sorted isomorphism

$$
\theta_X:\mathbf P(X)\to\mathbf Q(X),
\qquad
(\theta_X)_s:P(X)_s\to Q(X)_s.
$$

```mermaid
flowchart TD
    X["X"]
    P["P(X)"]
    Q["Q(X)"]

    X -->|"η^P"| P
    X -->|"η^Q"| Q
    P -->|"θ_X"| Q
```

$$
(\theta_X)_s\circ \eta^P_{X,s}=\eta^Q_{X,s}.
$$

$$
\boxed{\text{typed syntax carriers are presentation-invariant sortwise}.}
$$

**Focus.** Trees may carry typed positions, but the free typed algebra is independent of the tree encoding.

*Provenance:* many-sorted basic atlas Panel 8; master outline transfer principle.

---

## Panel 11 — Sorted generated subalgebras are evaluation images

For $g:X\to A$,

$$
\operatorname{im}(\operatorname{ev}_g)
=
\langle g[X]\rangle_{\mathbf A}.
$$

Sortwise:

$$
\operatorname{im}((\operatorname{ev}_g)_s)
=
\langle g[X]\rangle_{\mathbf A,s}.
$$

```mermaid
flowchart LR
    X["sorted generators X"]
    T["TΣ(X)"]
    A["A"]
    G["⟨g[X]⟩_A"]

    X -->|"η"| T
    X -->|"g"| A
    T -->|"ev_g"| A
    A --> G
```

$$
\boxed{\text{generated typed subalgebra}=\text{image of sorted evaluation}.}
$$

**Focus.** The generated object is a sorted subalgebra, not merely a subset of a disjoint union.

*Provenance:* many-sorted basic atlas Panel 11.

---

## Panel 12 — Sorted congruences and quotients

A sorted congruence is a family

$$
\theta=(\theta_s)_{s\in S},
\qquad
\theta_s\subseteq A_s\times A_s,
$$

compatible with each $f:s_1\cdots s_n\to s$:

$$
(a_i,b_i)\in\theta_{s_i}
\Rightarrow
(f^{\mathbf A}(\bar a),f^{\mathbf A}(\bar b))\in\theta_s.
$$

```mermaid
flowchart TD
    A["A_{s₁}×⋯×A_{sₙ}"]
    B["A_s"]
    QI["(A_{s₁}/θ_{s₁})×⋯×(A_{sₙ}/θ_{sₙ})"]
    QO["A_s/θ_s"]

    A -->|"f^A"| B
    A -->|"quotient inputs"| QI
    B -->|"quotient output"| QO
    QI -->|"f^{A/θ}"| QO
```

$$
f^{\mathbf A/\theta}([a_1],\dots,[a_n])
:=
[f^{\mathbf A}(a_1,\dots,a_n)].
$$

$$
\boxed{\text{well-definedness is compatibility, profile by profile}.}
$$

**Focus.** A quotient is a family of quotients, with one operation on each declared profile.

*Provenance:* many-sorted basic atlas Panels 12–13.

---

## Panel 13 — Sorted evaluation kernel and first isomorphism

For $g:X\to A$, define

$$
\kappa_g:=\ker(\operatorname{ev}_g)
=
((\kappa_g)_s)_{s\in S},
$$

where

$$
(t,u)\in(\kappa_g)_s
\iff
(\operatorname{ev}_g)_s(t)=(\operatorname{ev}_g)_s(u).
$$

```mermaid
flowchart TD
    T["TΣ(X)"]
    Q["TΣ(X)/κ_g"]
    G["⟨g[X]⟩_A"]

    T -->|"nat_{κ_g}"| Q
    T -->|"ev_g"| G
    Q -->|"≅"| G
```

$$
\boxed{
\mathbf T_\Sigma(X)/\kappa_g
\cong
\langle g[X]\rangle_{\mathbf A}.
}
$$

**Focus.** Semantic collapse is sortwise equality after evaluation.

*Provenance:* many-sorted basic atlas Panel 12.

---

## Panel 14 — Typed equations require a common sort

A sorted equation is well-formed only when both sides have the same sort:

$$
s\approx t
\quad\text{requires}\quad
s,t\in T_\Sigma(X)_r
$$

for some $r\in S$.

```mermaid
flowchart LR
    A["left term in TΣ(X)_r"]
    B["right term in TΣ(X)_r"]
    C["well-formed equation"]

    A --> C
    B --> C
```

Malformed comparison:

$$
t\in T_\Sigma(X)_r,\quad u\in T_\Sigma(X)_q,\quad r\neq q
$$

does not define an equation.

$$
\boxed{\text{typed equality is equality inside one sort}.}
$$

**Focus.** In sorted syntax, equality itself is profiled.

*Provenance:* many-sorted basic atlas Panel 14.

---

## Panel 15 — Typed contexts as sorted terms with typed holes

For a hole profile

$$
\vec s=(s_1,\dots,s_n)
$$

and output sort $r$, an $n$-slot context of output sort $r$ is

$$
C\in T_\Sigma(X\sqcup E_{\vec s})_r,
\qquad
E_{\vec s}=\{\Box_1:s_1,\dots,\Box_n:s_n\}.
$$

```mermaid
flowchart TD
    H["typed holes E_{s⃗}"]
    X["parameters X"]
    C["C ∈ TΣ(X ⊔ E_{s⃗})_r"]

    H --> C
    X --> C
```

$$
\boxed{\text{a typed context has both input-hole sorts and an output sort}.}
$$

**Focus.** Unlike the one-sorted case, the arity $n$ is insufficient: the input profile and output sort are part of the context type.

*Provenance:* many-sorted basic atlas Panel 15.

---

## Panel 16 — Sort-correct filling

Let

$$
C\in T_\Sigma(X\sqcup E_{\vec s})_r,
\qquad
t_i\in T_\Sigma(X)_{s_i}.
$$

Define

$$
\sigma_{\bar t}:X\sqcup E_{\vec s}\to T_\Sigma(X)
$$

by

$$
\sigma_{\bar t}(x)=x,
\qquad
\sigma_{\bar t}(\Box_i)=t_i.
$$

```mermaid
flowchart TD
    C["C ∈ TΣ(X ⊔ E_{s⃗})_r"]
    F["C[t₁,…,t_n] ∈ TΣ(X)_r"]
    T["t_i ∈ TΣ(X)_{s_i}"]

    T -->|"sort-correct assignment"| C
    C -->|"plug / substitute holes"| F
```

$$
\boxed{
C[t_1,\dots,t_n]=\widehat{\sigma_{\bar t}}_r(C).
}
$$

**Focus.** Filling is defined exactly when each input term matches the declared hole sort.

*Provenance:* many-sorted basic atlas Panel 16.

---

## Panel 17 — Typed extraction and replacement

In a typed tree presentation, a position $p$ in a term $t\in T_\Sigma(X)_r$ has a subtree sort $s$. Then

$$
t|_p\in T_\Sigma(X)_s,
$$

and the extracted context is

$$
C_{t,p}\in T_\Sigma(X\sqcup\{\Box:s\})_r.
$$

```mermaid
flowchart TD
    T["t ∈ TΣ(X)_r"]
    Sub["t|_p ∈ TΣ(X)_s"]
    Ctx["C_{t,p} ∈ TΣ(X ⊔ {□:s})_r"]
    Recon["C_{t,p}[t|_p]=t"]

    T -->|"extract typed subtree"| Sub
    T -->|"replace position by □:s"| Ctx
    Sub --> Recon
    Ctx --> Recon
```

Replacement:

$$
u\in T_\Sigma(X)_s
\quad\Rightarrow\quad
t[p:=u]=C_{t,p}[u]\in T_\Sigma(X)_r.
$$

$$
\boxed{\text{replacement preserves the outer sort if and only if the replacement has the subtree sort}.}
$$

**Focus.** The tree address is model-relative; the typed context object is carrier-free.

*Provenance:* many-sorted basic atlas Panel 17; single-sorted tree/context reconciliation.

---

## Panel 18 — Profiled context composition

Suppose

$$
C\in T_\Sigma(X\sqcup\{\Box:s\})_r
$$

and

$$
D\in T_\Sigma(X\sqcup\{\Diamond:q\})_s.
$$

Then

$$
C\circ D:=C[\Box\mapsto D]\in T_\Sigma(X\sqcup\{\Diamond:q\})_r.
$$

```mermaid
flowchart LR
    A["q-input context D: q → s"]
    B["s-input context C: s → r"]
    C["composite C∘D: q → r"]

    A --> C
    B --> C
```

$$
(C\circ D)[u]=C[D[u]]
\qquad
(u\in T_\Sigma(X)_q).
$$

$$
\boxed{\text{typed contexts compose only when output/input sorts match}.}
$$

**Focus.** The one-sorted context monoid becomes a many-object category indexed by sorts.

*Provenance:* many-sorted basic atlas Panel 18.

---

## Panel 19 — Many-sorted term operations

For a profile $\vec s=(s_1,\dots,s_n)$ and output sort $r$, a raw operation has type

$$
A_{s_1}\times\cdots\times A_{s_n}\to A_r.
$$

A term

$$
t\in T_\Sigma(X_{\vec s})_r
$$

induces

$$
t^{\mathbf A}:A_{s_1}\times\cdots\times A_{s_n}\to A_r.
$$

```mermaid
flowchart LR
    A["t ∈ TΣ(X_{s⃗})_r"]
    B["t^A : A_{s₁}×⋯×A_{sₙ} → A_r"]
    C["profiled term operation"]

    A --> B --> C
```

$$
\boxed{\operatorname{Clo}_{\vec s,r}(\mathbf A)=\{t^{\mathbf A}:t\in T_\Sigma(X_{\vec s})_r\}.}
$$

**Focus.** Many-sorted clones are profile-indexed operation systems, not merely arity-indexed sets.

*Provenance:* many-sorted basic atlas Panel 19; clone theory transferred sortwise.

---

## Panel 20 — Many-sorted syntax clone / Lawvere-theory view

The many-sorted syntax clone has components

$$
\mathcal T_\Sigma(\vec s;r):=T_\Sigma(X_{\vec s})_r.
$$

Superposition is typed substitution. If

$$
u\in T_\Sigma(X_{s_1,\dots,s_n})_r
$$

and

$$
v_i\in T_\Sigma(X_{\vec q})_{s_i},
$$

then

$$
u[v_1,\dots,v_n]\in T_\Sigma(X_{\vec q})_r.
$$

```mermaid
flowchart TD
    U["u : (s₁,…,sₙ) → r"]
    V["v_i : q⃗ → s_i"]
    W["u[v₁,…,v_n] : q⃗ → r"]

    U --> W
    V --> W
```

$$
\boxed{\text{superposition is defined only when intermediate sorts match}.}
$$

**Focus.** This is the many-sorted version of the syntax clone; categorically it is the free many-sorted algebraic theory.

*Provenance:* single-sorted syntax clone atlas, sorted by profiles.

---

## Panel 21 — Interpretation as a many-sorted clone homomorphism

For every sorted algebra $\mathbf A$,

$$
\operatorname{op}^{\mathbf A}_{\vec s,r}:T_\Sigma(X_{\vec s})_r
\to
\operatorname{Clo}_{\vec s,r}(\mathbf A),
\qquad
t\mapsto t^{\mathbf A}.
$$

```mermaid
flowchart TD
    Syn["typed syntax operations"]
    Sup["typed superposition"]
    Sem["concrete profiled operations"]
    Comp["operation composition"]

    Syn --> Sup
    Syn -->|"op^A"| Sem
    Sup -->|"op^A"| Comp
    Sem --> Comp
```

Commutativity:

$$
\boxed{
\operatorname{op}^{\mathbf A}(u[v_1,\dots,v_n])
=
\operatorname{op}^{\mathbf A}(u)
(
\operatorname{op}^{\mathbf A}(v_1),\dots,\operatorname{op}^{\mathbf A}(v_n)
).
}
$$

**Focus.** Interpretation preserves profiled superposition.

*Provenance:* many-sorted clone mirror of single-sorted clone homomorphism.

---

## Panel 22 — Profiled identities and operation kernels

For $t,u\in T_\Sigma(X_{\vec s})_r$,

$$
\mathbf A\models t\approx u
$$

means

$$
\forall \bar a\in A_{s_1}\times\cdots\times A_{s_n},
\quad
t^{\mathbf A}(\bar a)=u^{\mathbf A}(\bar a).
$$

```mermaid
flowchart TD
    T["TΣ(X_{s⃗})_r"]
    Clo["Clo_{s⃗,r}(A)"]
    Q["TΣ(X_{s⃗})_r / Id_{s⃗,r}(A)"]

    T -->|"op^A"| Clo
    T -->|"quotient by Id_{s⃗,r}(A)"| Q
    Q -->|"≅"| Clo
```

$$
\boxed{
T_\Sigma(X_{\vec s})_r/\operatorname{Id}_{\vec s,r}(\mathbf A)
\cong
\operatorname{Clo}_{\vec s,r}(\mathbf A).
}
$$

**Focus.** Identities are only formed within a common output sort and input profile.

*Provenance:* many-sorted transfer of operation kernel.

---

## Panel 23 — Typed templates and polynomial operations

A typed template with input profile $\vec s=(s_1,\dots,s_n)$ and output $r$ is

$$
u\in T_\Sigma(X\sqcup X_{\vec s})_r.
$$

It induces

$$
P_u:\prod_{i=1}^n T_\Sigma(X)_{s_i}\to T_\Sigma(X)_r.
$$

```mermaid
flowchart TD
    U["u ∈ TΣ(X ⊔ X_{s⃗})_r"]
    P["P_u : ∏ᵢ TΣ(X)_{s_i} → TΣ(X)_r"]
    Pol["Pol_{s⃗,r}(TΣ(X))"]

    U --> P --> Pol
```

$$
P_u(t_1,\dots,t_n)
=
u[x_i\mapsto t_i,\;y\mapsto y].
$$

$$
\boxed{\text{typed polynomial operations are typed template operations}.}
$$

**Focus.** Parameters remain sorted; argument variables have a declared input profile.

*Provenance:* many-sorted basic atlas Panels 19–21 and clone-context atlas Panel 3.

---

## Panel 24 — Descent of typed operations along sorted congruences

Let

$$
F:\prod_{i=1}^n T_\Sigma(X)_{s_i}\to T_\Sigma(X)_r.
$$

For a sorted congruence $\theta$, $F$ descends iff

$$
(t_i,u_i)\in\theta_{s_i}\ \forall i
\Rightarrow
(F(\bar t),F(\bar u))\in\theta_r.
$$

```mermaid
flowchart TD
    Tn["∏ᵢ T_{s_i}"]
    Tr["T_r"]
    Qn["∏ᵢ T_{s_i}/θ_{s_i}"]
    Qr["T_r/θ_r"]

    Tn -->|"F"| Tr
    Tn -->|"quotient inputs"| Qn
    Tr -->|"quotient output"| Qr
    Qn -->|"F̃"| Qr
```

$$
\boxed{
\operatorname{nat}_{\theta,r}\circ F
=
\widetilde F\circ\prod_i\operatorname{nat}_{\theta,s_i}.
}
$$

**Focus.** Descent checks input congruences sort-by-sort and output congruence at the target sort.

*Provenance:* many-sorted version of descent square.

---

## Panel 25 — Typed build–evaluate principle

Let $u\in T_\Sigma(X\sqcup X_{\vec s})_r$, $P_u$ its typed polynomial operation, and $g:X\to A$. Then:

```mermaid
flowchart TD
    TN["∏ᵢ TΣ(X)_{s_i}"]
    TR["TΣ(X)_r"]
    AN["∏ᵢ A_{s_i}"]
    AR["A_r"]

    TN -->|"P_u"| TR
    TN -->|"∏ ev_{g,s_i}"| AN
    TR -->|"ev_{g,r}"| AR
    AN -->|"P_u^g"| AR
```

$$
\boxed{
(\operatorname{ev}_g)_r(P_u(\bar t))
=
P_u^g((\operatorname{ev}_g)_{s_1}(t_1),\dots,(\operatorname{ev}_g)_{s_n}(t_n)).
}
$$

**Focus.** Build-then-evaluate equals evaluate-then-build, profile by profile.

*Provenance:* many-sorted basic atlas Panel 21; single-sorted navigation theorem.

---

## Panel 26 — Many-sorted first-order syntax as an algebra

A first-order syntax package can be organized as a many-sorted algebra with at least the sorts:

$$
\mathsf{Term},\qquad \mathsf{Formula}.
$$

Function symbols have profiles

$$
f:\mathsf{Term}^n\to\mathsf{Term},
$$

relation symbols produce formulas

$$
R:\mathsf{Term}^n\to\mathsf{Formula},
$$

and logical connectives have formula profiles:

$$
\neg:\mathsf{Formula}\to\mathsf{Formula},
\qquad
\wedge:\mathsf{Formula}\,\mathsf{Formula}\to\mathsf{Formula}.
$$

```mermaid
flowchart TD
    Term["Term sort"]
    Formula["Formula sort"]
    Func["f: Term^n → Term"]
    Rel["R: Term^n → Formula"]
    Conn["¬,∧,∨,→ : Formula profiles"]

    Func --> Term
    Rel --> Formula
    Conn --> Formula
    Term --> Rel
```

$$
\boxed{\text{FOL syntax is naturally many-sorted even before binding is added}.}
$$

**Focus.** Quantifiers require binding-aware machinery; the algebraic sorted skeleton still explains term/formula formation.

*Provenance:* algebraic syntax FOL atlas Panel 32; many-sorted basic atlas Panel 20.

---

## Panel 27 — Term evaluation and formula satisfaction

Given a structure $\mathcal M$ and assignment $v$, term evaluation feeds atomic formula satisfaction.

```mermaid
flowchart TD
    Terms["term syntax"]
    Values["semantic values"]
    Atomic["atomic formulas"]
    Truth["truth values / satisfaction"]

    Terms -->|"term evaluation"| Values
    Values -->|"interpret relation symbols"| Atomic
    Atomic --> Truth
```

For substitution into formulas, the expected law is

$$
\mathcal M,v\models \varphi[t/x]
\iff
\mathcal M,v[x\mapsto \operatorname{val}_v(t)]\models\varphi,
$$

subject to capture-avoidance once binders enter.

$$
\boxed{\text{the previous substitution/evaluation laws survive, but binding forces freshness conditions}.}
$$

**Focus.** Binding is not a failure of the algebraic story; it is the point where substitution must be strengthened.

*Provenance:* FOL bridge in algebraic syntax atlas; master outline beyond single-sorted core.

---

## Panel 28 — Many-sorted omnibus diagram

```mermaid
flowchart TD
    Sig["profiled signature Σ"]
    Free["free sorted syntax TΣ(X)"]
    Sub["profiled substitution"]
    Ctx["typed contexts TΣ(X ⊔ E_{s⃗})_r"]
    Clone["many-sorted syntax clone<br/>TΣ(X_{s⃗})_r"]
    Eval["evaluation ev_g"]
    Ker["sorted kernel κ_g"]
    Quot["TΣ(X)/κ_g"]
    Gen["generated sorted algebra ⟨g[X]⟩"]
    Desc["typed descent of polynomial/context ops"]
    FOL["FOL term/formula syntax"]

    Sig --> Free
    Free --> Sub
    Free --> Ctx
    Free --> Clone
    Free --> Eval
    Eval --> Ker
    Free --> Quot
    Ker --> Quot
    Quot -->|"≅"| Gen
    Ctx --> Desc
    Clone --> Desc
    Desc --> Gen
    Free --> FOL
```

$$
\boxed{
\text{single-sorted atlas}+\text{profile discipline}
=
\text{many-sorted algebraic syntax}.
}
$$

**Focus.** The mathematical relationships are the same; every object now carries sort indices.

*Provenance:* many-sorted basic atlas; single-sorted master commuting atlas.

---

## Panel 29 — Source placement

```mermaid
flowchart LR
    SS["single-sorted core<br/>Volumes I–XI"]
    MS["many-sorted mirror"]
    Bind["binding and FOL expansion"]
    Adv["advanced frameworks"]

    SS --> MS
    MS --> Bind
    Bind --> Adv
```

$$
\boxed{
\text{many-sorted syntax should mirror the single-sorted calculus, not replace it.}
}
$$

**Focus.** The single-sorted development proves the mechanisms; the many-sorted volume ports them with profiles.

*Provenance:* master outline beyond-core placement.
