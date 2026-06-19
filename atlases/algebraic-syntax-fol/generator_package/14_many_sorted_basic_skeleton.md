---
title: "Many-Sorted Algebraic Syntax — Basic Theory Atlas"
subtitle: "Sorted Signatures, Free Typed Syntax, UMP, Substitution, Evaluation, Quotients, and Context Filling"
tags: [many-sorted-algebra, typed-syntax, universal-algebra, term-algebra, free-algebra, substitution, evaluation, quotients, contexts, diagrams, theory-atlas]
source: "Many_Sorted_Typed_UA_setup.md"
references:
  - "Typed Context Trees and Sort-Correct Filling(5).md"
  - "clone_context_descent_atlas(1).md"
  - "clones_term_operations_theory_skeleton(1).md"
reduction: "basic panel atlas; many-sorted transfer of algebraic syntax overview; no binding/effectivity/coalgebra/advanced clone theory"
---

# Many-Sorted Algebraic Syntax — Basic Theory Atlas

**Standing notation.** $S$ is a set of sorts. A sorted set is $X=(X_s)_{s\in S}$. A sorted signature is $\Sigma$, with operation symbols

$$
f:s_1\cdots s_n\to s.
$$

A $\Sigma$-algebra $A$ has carriers $|A|_s$ and operations

$$
f^A:|A|_{s_1}\times\cdots\times |A|_{s_n}\to |A|_s.
$$

The sorted term algebra on $X$ is $\mathbf T_\Sigma(X)$, with carriers $T_\Sigma(X)_s$. For a sorted assignment $g:X\to |A|$, evaluation is

$$
\operatorname{ev}_g:\mathbf T_\Sigma(X)\to A.
$$

The guiding slogan:

$$
\boxed{\text{many-sorted syntax}=\text{ordinary syntax performed sortwise, with profiles enforced at every map.}}
$$

---

## How to read this atlas

The basic move is always the same: replace each single carrier by an $S$-indexed family, then require every constructor, map, equation, and quotient to respect its input/output profile.

The important difference from the single-sorted case is not conceptual depth; it is **bookkeeping discipline**. A malformed object is often not wrong because it has the wrong arity, but because one child has the wrong sort. The right mental target is therefore:

```text
arity-correct syntax  +  sort-profile discipline  =  typed syntax
```

Focus on four mechanisms:

1. **UMP:** sorted assignments extend uniquely to homomorphisms.
2. **Substitution:** sorted syntax-valued assignments extend uniquely to syntax maps.
3. **Evaluation:** semantic assignments extend uniquely to semantic maps.
4. **Quotients/contexts:** every descent or filling operation is well-defined exactly when sorts and congruences are respected.

---

## Panel 1 — The sortwise translation rule

Single-sorted universal algebra transfers by replacing objects with sorted families:

```text
single-sorted              many-sorted / typed
─────────────              ───────────────────
set X                      family X=(X_s)_{s∈S}
carrier A                  carriers (A_s)_{s∈S}
operation Aⁿ→A             profiled operation ∏ᵢ A_{sᵢ}→A_s
map A→B                    family (A_s→B_s)_s
term set TΣ(X)             family (TΣ(X)_s)_s
congruence θ               family (θ_s)_s
quotient A/θ               family (A_s/θ_s)_s
Set                        Set^S
```

```mermaid
flowchart LR
    A["ordinary UA"]
    B["replace carrier by S-indexed family"]
    C["enforce profiles f:s1…sn→s"]
    D["many-sorted UA"]
    A --> B --> C --> D
```

$$
\boxed{\text{The theory is not rebuilt; it is indexed by sorts.}}
$$

**Focus.** Most theorems survive verbatim. The work is checking that the output sort of each expression is exactly the declared target sort.

*Provenance:* Many-sorted setup §§1–4.

---

## Panel 2 — Sorted signatures are constructor profiles

A sorted signature records not only arity but also input/output sorts:

$$
\Sigma=(\mathrm{Op},\operatorname{type}),\qquad
\operatorname{type}(f)=(s_1\cdots s_n,s).
$$

Write

$$
f:s_1\cdots s_n\to s.
$$

```mermaid
flowchart LR
    A["f"]
    B["input profile<br/>s1,…,sn"]
    C["output sort<br/>s"]
    A --> B
    A --> C
```

Constants are nullary operations:

$$
c:{\to}s.
$$

Forgetting sorts gives an ordinary ranked alphabet, but loses the typing constraint:

```text
typed profile:       f : Term Term → Term
ranked shadow:       ar(f)=2
```

$$
\boxed{\text{arity says how many children; sorting says which kinds of children.}}
$$

**Focus.** In typed syntax, a constructor symbol is not just a name plus arity. It is a typed formation rule.

*Provenance:* Many-sorted setup §3; typed context trees §2.

---

## Panel 3 — Sorted algebras and homomorphisms

A $\Sigma$-algebra $A$ is a family of carriers plus profiled operations:

$$
f^A:\prod_{i=1}^n |A|_{s_i}\to |A|_s.
$$

A homomorphism $h:A\to B$ is a sorted family

$$
h=(h_s:|A|_s\to |B|_s)_{s\in S}
$$

such that

$$
h_s\big(f^A(a_1,\dots,a_n)\big)
=
f^B\big(h_{s_1}(a_1),\dots,h_{s_n}(a_n)\big).
$$

```mermaid
flowchart TD
    A["∏ᵢ |A|_{sᵢ}"]
    B["|A|_s"]
    C["∏ᵢ |B|_{sᵢ}"]
    D["|B|_s"]
    A -->|"f^A"| B
    C -->|"f^B"| D
    A -->|"∏ h_{sᵢ}"| C
    B -->|"h_s"| D
```

$$
\boxed{\text{homomorphism = one component map per sort + one preservation square per constructor.}}
$$

**Focus.** You never apply a single global function to all syntax. Every semantic map has one component for each sort.

*Provenance:* Many-sorted setup §4.

---

## Panel 4 — Sorted term formation

A sorted variable family is

$$
X=(X_s)_{s\in S}.
$$

The term family $T_\Sigma(X)$ is generated by the rules

$$
\frac{x\in X_s}{x\in T_\Sigma(X)_s}
\qquad
\frac{t_i\in T_\Sigma(X)_{s_i}\ (1\le i\le n)}
     {f(t_1,\dots,t_n)\in T_\Sigma(X)_s}
\quad(f:s_1\cdots s_n\to s).
$$

```mermaid
flowchart TD
    A["variables X_s"]
    B["constants c:→s"]
    C["constructor applications<br/>f(t1,…,tn)"]
    D["TΣ(X)_s"]
    A --> D
    B --> D
    C --> D
```

Each term has a unique sort.

$$
\boxed{\text{formation is profile-checking. A term is born already typed.}}
$$

**Focus.** Sort correctness is not a later validation pass; it is part of term formation itself.

*Provenance:* Many-sorted setup §5; typed context trees §§3–5.

---

## Panel 5 — The sorted term algebra

The sorted term algebra $\mathbf T_\Sigma(X)$ has carriers

$$
|\mathbf T_\Sigma(X)|_s=T_\Sigma(X)_s
$$

and formal operations

$$
f^{\mathbf T}(t_1,\dots,t_n):=f(t_1,\dots,t_n).
$$

The generator insertion is sortwise:

$$
\eta_{X,s}:X_s\to T_\Sigma(X)_s,\qquad x\mapsto x.
$$

```mermaid
flowchart LR
    A["X_s"]
    B["TΣ(X)_s"]
    C["TΣ(X)"]
    A -->|"η_{X,s}"| B
    B --> C
```

$$
\boxed{\mathbf T_\Sigma(X)=\text{free typed syntax on the sorted variable family }X.}
$$

**Focus.** The algebra is not one set of terms; it is a family of term-sets indexed by result sort.

*Provenance:* Many-sorted setup §5.

---

## Panel 6 — The sorted UMP: assignments extend uniquely

For every $\Sigma$-algebra $A$ and sorted assignment

$$
g=(g_s:X_s\to |A|_s)_{s\in S},
$$

there is a unique homomorphism

$$
\operatorname{ev}_g:\mathbf T_\Sigma(X)\to A
$$

with

$$
\operatorname{ev}_g\circ\eta_X=g.
$$

Recursion:

$$
\operatorname{ev}_g(x)=g_s(x),
\qquad
\operatorname{ev}_g\big(f(t_1,\dots,t_n)\big)
=
f^A(\operatorname{ev}_g(t_1),\dots,\operatorname{ev}_g(t_n)).
$$

```mermaid
flowchart TD
    X["X"]
    T["TΣ(X)"]
    A["A"]
    X -->|"η_X"| T
    X -->|"g"| A
    T -->|"unique ev_g"| A
```

Equivalently:

$$
\mathbf T_\Sigma(-)\dashv U:\mathbf{Alg}(\Sigma)\to\mathbf{Set}^S.
$$

$$
\boxed{\text{The UMP is the whole engine: evaluation, recursion, substitution, and transfer all reuse it.}}
$$

**Focus.** Once the values of sorted variables are fixed, every term value is forced.

*Provenance:* Many-sorted setup §5.

---

## Panel 7 — Structural induction and recursion are simultaneous over sorts

To prove a property $\mathcal P_s$ of all terms/trees of sort $s$, prove it constructor-by-constructor:

$$
\Big(\mathcal P_{s_i}(t_i)\ \forall i\Big)
\Longrightarrow
\mathcal P_s\big(f(t_1,\dots,t_n)\big)
\quad(f:s_1\cdots s_n\to s).
$$

For recursion, given operations

$$
h_f:A_{s_1}\times\cdots\times A_{s_n}\to A_s,
$$

there is a unique sorted family

$$
H_s:T_\Sigma(X)_s\to A_s
$$

compatible with all constructors.

```mermaid
flowchart LR
    A["constructor clauses h_f"]
    B["unique sorted fold H"]
    C["one component H_s per sort"]
    A --> B --> C
```

$$
\boxed{\text{typed recursion is ordinary structural recursion, but all sorts recurse together.}}
$$

**Focus.** Do not prove separate unrelated inductions per sort; constructor profiles link the sorts.

*Provenance:* typed context trees §5; many-sorted setup §5.

---

## Panel 8 — Presentations transfer sortwise

Suppose $\mathbf P(X)$ and $\mathbf Q(X)$ are two free typed syntax presentations over the same sorted variables: trees, strings, tuples, or other carriers.

The UMP gives a unique isomorphism over $X$:

$$
\theta_X:\mathbf P(X)\xrightarrow{\cong}\mathbf Q(X),
\qquad
(\theta_X)_s:P(X)_s\to Q(X)_s.
$$

```mermaid
flowchart TD
    A["P(X)_s"]
    B["Q(X)_s"]
    C["P(X)"]
    D["Q(X)"]
    A -->|"θ_{X,s}"| B
    C -->|"θ_X"| D
```

Every constructor square commutes:

$$
\theta_s\big(f^{\mathbf P}(p_1,\dots,p_n)\big)
=
f^{\mathbf Q}\big(\theta_{s_1}(p_1),\dots,\theta_{s_n}(p_n)\big).
$$

$$
\boxed{\text{different typed carriers present the same free sorted syntax.}}
$$

**Focus.** Tree-specific data such as addresses does not automatically transfer. Constructor-theoretic data does.

*Provenance:* many-sorted UMP; typed context trees; clone-context atlas transfer pattern.

---

## Panel 9 — Sorted substitution is evaluation into syntax

A sorted substitution is a family

$$
\sigma_s:X_s\to T_\Sigma(Y)_s.
$$

By the UMP, it extends uniquely to a homomorphism

$$
\widehat\sigma:\mathbf T_\Sigma(X)\to\mathbf T_\Sigma(Y).
$$

Write

$$
t\sigma:=\widehat\sigma(t).
$$

```mermaid
flowchart TD
    A["X"]
    B["TΣ(Y)"]
    C["TΣ(X)"]
    A -->|"σ"| B
    A -->|"η_X"| C
    C -->|"unique σ̂"| B
```

Sort preservation:

$$
t\in T_\Sigma(X)_s\Longrightarrow t\sigma\in T_\Sigma(Y)_s.
$$

Kleisli composition:

$$
(\sigma;\tau)(x):=(\sigma(x))\tau,
\qquad
t(\sigma;\tau)=(t\sigma)\tau.
$$

$$
\boxed{\text{substitution is not a new primitive: it is evaluation with syntax as target.}}
$$

**Focus.** A substitution cannot change the sort of a variable. That is the core typed discipline.

*Provenance:* Many-sorted setup §7; clone-context atlas Panels 1, 4, 16.

---

## Panel 10 — Evaluation and substitution commute

Let

$$
\sigma:X\to T_\Sigma(Y),
\qquad
v:Y\to |A|.
$$

Define the composite assignment

$$
(v\star\sigma)_s(x):=\operatorname{ev}_v(\sigma_s(x)).
$$

Then

$$
\operatorname{ev}_v(t\sigma)
=
\operatorname{ev}_{v\star\sigma}(t).
$$

```mermaid
flowchart TD
    A["TΣ(X)"]
    B["TΣ(Y)"]
    C["A"]
    A -->|"σ̂"| B
    B -->|"ev_v"| C
    A -->|"ev_{v⋆σ}"| C
```

$$
\boxed{\text{substitute then evaluate = evaluate the substituted assignment.}}
$$

**Focus.** This is the operational rule that makes symbolic preprocessing safe before semantic interpretation.

*Provenance:* Many-sorted setup §7; clone-context atlas Panel 16.

---

## Panel 11 — Generated subalgebras are evaluation images

For a sorted assignment

$$
g:X\to |A|,
$$

evaluation lands in the sorted subalgebra generated by the assigned variables:

$$
\operatorname{im}(\operatorname{ev}_g)=\langle g[X]\rangle_A.
$$

```mermaid
flowchart LR
    A["sorted variables X"]
    B["evaluation ev_g"]
    C["image im(ev_g)"]
    D["generated subalgebra ⟨g[X]⟩_A"]
    A --> B --> C --> D
```

$$
\boxed{\text{generated = all typed term-values built from the chosen generator values.}}
$$

**Focus.** Generatedness is surjectivity of evaluation onto the generated subalgebra. Freeness requires no extra collapses.

*Provenance:* Many-sorted setup §§4–6; algebraic syntax pattern.

---

## Panel 12 — Kernels and the first isomorphism theorem

The kernel of $h:A\to B$ is sortwise:

$$
(\ker h)_s
=
\{(a,a')\in |A|_s^2:h_s(a)=h_s(a')\}.
$$

It is a sorted congruence. For evaluation,

$$
\kappa_g:=\ker(\operatorname{ev}_g).
$$

The first isomorphism theorem gives

$$
\mathbf T_\Sigma(X)/\kappa_g
\cong
\langle g[X]\rangle_A.
$$

```mermaid
flowchart TD
    A["TΣ(X)"]
    B["⟨g[X]⟩_A"]
    C["TΣ(X)/κ_g"]
    A -->|"ev_g"| B
    A -->|"nat"| C
    C -->|"≅"| B
```

$$
\boxed{\text{semantic collapse is recorded sort-by-sort by }\kappa_g.}
$$

**Focus.** Terms of different sorts are never identified. A kernel has one equivalence relation per sort.

*Provenance:* Many-sorted setup §6; clone/term skeleton evaluation-kernel pattern.

---

## Panel 13 — Sorted congruences and quotient syntax

A sorted congruence is a family

$$
\theta=(\theta_s)_{s\in S}
$$

with each $\theta_s$ an equivalence relation on $|A|_s$ and

$$
(a_i,b_i)\in\theta_{s_i}\ \forall i
\Longrightarrow
\big(f^A(\bar a),f^A(\bar b)\big)\in\theta_s.
$$

The quotient has carriers

$$
|A/\theta|_s:=|A|_s/\theta_s
$$

and operations

$$
f^{A/\theta}([a_1],\dots,[a_n])
:=
[f^A(a_1,\dots,a_n)].
$$

```mermaid
flowchart LR
    A["A_s"]
    B["A_s/θ_s"]
    C["A/θ"]
    A -->|"class map"| B
    B --> C
```

$$
\boxed{\text{quotient syntax is allowed exactly when identifications respect every constructor profile.}}
$$

**Focus.** Compatibility is the descent condition. Without it, operations on equivalence classes are ill-defined.

*Provenance:* Many-sorted setup §6.

---

## Panel 14 — Sorted equations require a context

A sorted equation carries its variable context:

$$
\Gamma\vdash t\approx u,
\qquad
t,u\in T_\Sigma(\Gamma)_s.
$$

Satisfaction:

$$
A\models(\Gamma\vdash t\approx u)
\iff
\forall v:\Gamma\to |A|,\ 
\operatorname{ev}_v(t)=\operatorname{ev}_v(u).
$$

```mermaid
flowchart TD
    A["Γ sorted variables"]
    B["t,u ∈ TΣ(Γ)_s"]
    C["all assignments v:Γ→A"]
    D["ev_v(t)=ev_v(u)"]
    A --> B --> C --> D
```

$$
\boxed{\text{equations compare terms of the same sort under the same sorted context.}}
$$

**Focus.** In many-sorted logic, omitting $\Gamma$ can be dangerous when some sorts are empty. Keep contexts explicit.

*Provenance:* Many-sorted setup §8.

---

## Panel 15 — Typed contexts are sorted terms with holes

A typed hole profile is

$$
\Gamma=(s_0,\dots,s_{n-1}).
$$

Add fresh hole constants

$$
\Box_i^{s_i}:{\to}s_i.
$$

A context of profile $\Gamma\Rightarrow s$ is a sorted term/tree

$$
C\in T_{\Sigma[\Gamma]}(\varnothing)_s
\quad\text{or, with parameters,}\quad
C\in T_{\Sigma[\Gamma]}(X)_s.
$$

Write

$$
C:(s_0,\dots,s_{n-1})\Rightarrow s.
$$

```mermaid
flowchart LR
    A["hole profile Γ=(s0,…,sn−1)"]
    B["add holes □ᵢ^{sᵢ}:→sᵢ"]
    C["context C:Γ⇒s"]
    A --> B --> C
```

$$
\boxed{\text{a context is a typed term whose special leaves announce what sort of filler they accept.}}
$$

**Focus.** Holes are meta-syntactic placeholders, not automatically object-language variables.

*Provenance:* typed context trees §§6–7; clone-context atlas Panels 3–5.

---

## Panel 16 — Sort-correct filling

If

$$
C:(s_0,\dots,s_{n-1})\Rightarrow s
$$

and

$$
t_i\in T_\Sigma(X)_{s_i},
$$

then filling is defined by the substitution

$$
\Box_i^{s_i}\mapsto t_i,
$$

and produces

$$
C[t_0,\dots,t_{n-1}]\in T_\Sigma(X)_s.
$$

```mermaid
flowchart TD
    A["C:(s0,…,sn−1)⇒s"]
    B["t_i:s_i"]
    C["hole substitution"]
    D["C[t0,…,tn−1]:s"]
    A --> C
    B --> C
    C --> D
```

$$
\boxed{\text{well-sorted context + matching fillers = well-sorted result.}}
$$

**Focus.** Filling is just typed substitution at holes. The theorem says the output sort is guaranteed if the profile matches.

*Provenance:* typed context trees §8; clone-context atlas Panel 4.

---

## Panel 17 — Extraction and replacement at a typed position

For a typed tree $t:s$ and a position $p$ whose subtree has sort $r$,

$$
t|_p:r.
$$

Extract a one-hole context

$$
C_p^t:(r)\Rightarrow s
$$

so that

$$
t=C_p^t[t|_p].
$$

Replacement by $u:r$ is

$$
t[p:=u]=C_p^t[u]:s.
$$

```mermaid
flowchart TD
    A["tree t:s"]
    B["subtree t|_p:r"]
    C["context C_p^t:(r)⇒s"]
    D["reconstruction C_p^t[t|_p]=t"]
    A --> B
    A --> C
    B --> D
    C --> D
```

$$
\boxed{\text{a position determines the input sort of the replacement.}}
$$

**Focus.** Typed replacement is not merely “put something there”; it is “put an object of the subtree's sort there.”

*Provenance:* typed context trees §9; clone-context atlas Panel 7.

---

## Panel 18 — Context composition is profiled composition

Given

$$
C:(s_0,\dots,s_{n-1})\Rightarrow s
$$

and contexts

$$
D_i:\Delta_i\Rightarrow s_i,
$$

simultaneous composition gives

$$
C[D_0,\dots,D_{n-1}]
:
\Delta_0+\cdots+\Delta_{n-1}
\Rightarrow s.
$$

```mermaid
flowchart TD
    A["D_i:Δ_i⇒s_i"]
    B["C:(s_i)_i⇒s"]
    C["C[D_i]_i:(ΣΔ_i)⇒s"]
    A --> C
    B --> C
```

Identity contexts are holes:

$$
\Box^s:(s)\Rightarrow s.
$$

Composition is associative and unital once hole names are kept fresh/renamed as needed.

$$
\boxed{\text{typed contexts compose exactly when output sorts match input holes.}}
$$

**Focus.** In the single-sorted case every plug type matches automatically. In the typed case, composition is partial unless profiles line up.

*Provenance:* typed context trees §10; clone-context atlas Panel 6.

---

## Panel 19 — Basic profiled term operations

For an input profile

$$
w=s_1\cdots s_n
$$

let $X_w$ be the sorted variable family with distinguished variables $x_i:s_i$ for $1\le i\le n$. A term

$$
t\in T_\Sigma(X_w)_s
$$

induces a profiled operation on any algebra $A$:

$$
t^A:|A|_{s_1}\times\cdots\times |A|_{s_n}\to |A|_s.
$$

```mermaid
flowchart LR
    A["t ∈ TΣ(X_w)_s"]
    B["assignment of inputs in A"]
    C["t^A:∏ᵢ A_{sᵢ}→A_s"]
    A --> B --> C
```

Substitution of terms presents composition of such operations, with profiles enforcing which composites exist.

$$
\boxed{\text{the typed analogue of an arity is an input profile plus an output sort.}}
$$

**Focus.** This is the only clone-like layer needed here: terms induce operations of matching profile; no full clone theory is required.

*Provenance:* many-sorted setup §§5–7; clone/term skeleton §§3, 6.

---

## Panel 20 — First-order syntax as a many-sorted algebra

For ordinary first-order syntax, use syntactic sorts such as

$$
S=\{\mathrm{Term},\mathrm{Formula}\}.
$$

Typical constructors:

$$
f:\mathrm{Term}\cdots\mathrm{Term}\to\mathrm{Term},
$$

$$
R:\mathrm{Term}\cdots\mathrm{Term}\to\mathrm{Formula},
$$

$$
\wedge:\mathrm{Formula}\ \mathrm{Formula}\to\mathrm{Formula}.
$$

For many-sorted object languages, refine term sorts:

$$
S=\{\mathrm{Term}_\tau:\tau\in\mathsf{ObjSort}\}\cup\{\mathrm{Formula}\}.
$$

Then

$$
f:\mathrm{Term}_{\tau_1}\cdots\mathrm{Term}_{\tau_n}\to\mathrm{Term}_\tau,
$$

$$
R:\mathrm{Term}_{\tau_1}\cdots\mathrm{Term}_{\tau_n}\to\mathrm{Formula}.
$$

```mermaid
flowchart TD
    A["object sorts τ"]
    B["syntactic term sorts Term_τ"]
    C["Formula"]
    D["typed FOL syntax"]
    A --> B
    B --> D
    C --> D
```

$$
\boxed{\text{typed UA supplies formation, substitution, and evaluation before binding is added.}}
$$

**Focus.** Quantifiers can be treated as typed constructors for sort correctness, but capture-avoidance and $\alpha$-equivalence require a later binding layer.

*Provenance:* typed context trees §§11–12; many-sorted setup scope.

---

## Panel 21 — The typed build–evaluate principle

For any typed context

$$
C:(s_0,\dots,s_{n-1})\Rightarrow s
$$

and fillers $t_i:s_i$,

$$
\operatorname{ev}_g\big(C[t_0,\dots,t_{n-1}]\big)
=
C^A\big(\operatorname{ev}_g(t_0),\dots,\operatorname{ev}_g(t_{n-1})\big),
$$

where $C^A$ is the operation induced by interpreting the context in $A$.

```mermaid
flowchart TD
    A["typed fillers t_i:s_i"]
    B["build syntax C[t_i]:s"]
    C["evaluate fillers ev_g(t_i)"]
    D["semantic result in A_s"]
    A -->|"build first"| B
    B -->|"ev_g"| D
    A -->|"evaluate first"| C
    C -->|"C^A"| D
```

$$
\boxed{\text{symbolic typed construction commutes with semantic typed evaluation.}}
$$

**Focus.** This is the practical payoff: type-correct symbolic assembly can be evaluated late without changing the result.

*Provenance:* many-sorted UMP/substitution; clone-context atlas build–evaluate pattern.

---

## Panel 22 — Omnibus diagram

```mermaid
flowchart TD
    A["sorted signature Σ"]
    B["sorted variables X"]
    C["free typed syntax TΣ(X)"]
    D["sorted substitution σ̂"]
    E["typed contexts Γ⇒s"]
    F["sort-correct filling"]
    G["evaluation ev_g"]
    H["generated subalgebra ⟨g[X]⟩_A"]
    I["kernel κ_g"]
    J["quotient syntax TΣ(X)/κ_g"]
    K["sorted equations Γ⊢t≈u"]
    L["typed FOL syntax"]

    A --> C
    B --> C
    C --> D
    E --> F
    C --> F
    C --> G
    G --> H
    G --> I
    I --> J
    J --> H
    C --> K
    A --> L
```

**Final slogans.**

$$
\boxed{\text{many-sorted term algebra}=\text{free typed syntax};}
$$

$$
\boxed{\text{substitution}=\text{evaluation into typed syntax};}
$$

$$
\boxed{\text{evaluation kernel}=\text{sortwise semantic collapse};}
$$

$$
\boxed{\text{typed context}=\text{profiled syntax operation with holes}.}
$$

---

## What to focus on

| Topic | Takeaway |
|---|---|
| Sorts | Every carrier, map, equation, and quotient is indexed by sort. |
| Profiles | A constructor has input sorts and an output sort, not merely arity. |
| UMP | A sorted assignment extends uniquely to a homomorphism. |
| Substitution | Syntax-valued sorted assignments extend uniquely to syntax maps. |
| Evaluation | Semantic sorted assignments extend uniquely to semantic maps. |
| Congruence | Quotients require one compatible equivalence relation per sort. |
| Equations | Terms compared by an equation must have the same sort and context. |
| Contexts | Holes declare expected sorts; filling is typed substitution. |
| Transfer | Any two free typed presentations are canonically isomorphic sortwise. |
| FOL use | This handles formation/substitution/evaluation; binding is a later layer. |

---

## Source placement

| Panels | Main source |
|---|---|
| 1–6 | Many-sorted setup §§1–5 |
| 7 | Typed context trees §5 |
| 8 | UMP + presentation-transfer pattern |
| 9–10 | Many-sorted setup §7 |
| 11–13 | Many-sorted setup §§4, 6 |
| 14 | Many-sorted setup §8 |
| 15–18 | Typed context trees §§6–10 |
| 19 | Term-operation skeleton, kept at basic profile level |
| 20 | Typed context trees §§11–12 |
| 21 | Build–evaluate pattern, typed version |
| 22 | Synthesis |
