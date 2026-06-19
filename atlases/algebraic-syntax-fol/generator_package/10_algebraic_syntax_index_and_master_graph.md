---
title: "Algebraic Syntax — Atlas Index and Master Graph"
subtitle: "How the Single-Sorted, Clone–Context–Descent, and Many-Sorted Files Fit Together"
tags: [universal-algebra, syntax, master-outline, diagrams, roadmap, panel-index]
obsidian-compatible-latex: true
---

# Algebraic Syntax — Atlas Index and Master Graph

This file is the navigation layer for the atlas set. It does not replace the mathematical files; it tells the reader where each commuting relationship lives.

---

## 1. File map

```mermaid
flowchart TD
    A["Master Outline"]
    B["Algebraic Syntax — Master Commuting Atlas<br/>single-sorted full picture"]
    C["Clone–Context–Descent layer<br/>syntax clone, contexts, polynomial descent"]
    D["Clones + Two Galois Connections<br/>operation theory layer"]
    E["Many-Sorted Algebraic Syntax — Commuting Atlas<br/>profiled mirror"]
    F["FOL / binding expansions"]

    A --> B
    B --> C
    B --> D
    B --> E
    E --> F
```

$$
\boxed{\text{The single-sorted atlas is the spine; the many-sorted atlas is the profiled mirror.}}
$$

---

## 2. Mathematical dependency spine

```mermaid
flowchart LR
    I["generated closure"]
    II["universal algebra"]
    III["freeness / UMP"]
    IV["concrete free carriers"]
    V["transfer"]
    VI["syntax operations"]
    VII["syntax clone"]
    VIII["contexts/templates"]
    IX["evaluation"]
    X["kernels / quotients"]
    XI["descent"]
    XII["Galois connections"]
    XIII["rewriting / FOL"]

    I --> II --> III --> IV --> V --> VI --> VII --> VIII --> IX --> X --> XI --> XII --> XIII
```

$$
\boxed{
\text{closure}\to\text{algebra}\to\text{freeness}\to\text{syntax}\to\text{operations}\to\text{evaluation}\to\text{quotients}.
}
$$

---

## 3. The four master commuting mechanisms

```mermaid
flowchart TD
    A["UMP extension"]
    B["substitution/evaluation compatibility"]
    C["presentation transfer"]
    D["descent along quotients"]

    A --> B
    A --> C
    B --> D
    C --> D
```

### UMP extension

$$
\operatorname{ev}_g\circ\eta_X=g.
$$

### Substitution/evaluation compatibility

$$
\operatorname{ev}_v\circ\widehat\sigma
=
\operatorname{ev}_{v\star\sigma}.
$$

### Presentation transfer

$$
\theta_Y\circ\widehat\sigma^P
=
\widehat{\sigma^\theta}^{\,Q}\circ\theta_X.
$$

### Descent

$$
\operatorname{nat}_\theta\circ F
=
\widetilde F\circ(\operatorname{nat}_\theta)^n.
$$

$$
\boxed{\text{Most diagrams in the atlas are instances or composites of these four.}}
$$

---

## 4. Volume-to-panel index

| Master outline location | Main mathematical content | Atlas home |
|---|---|---|
| I. Set-theoretic foundations | closure, free generation, recursion | Master Commuting Atlas Panels 3, 36 |
| II. Universal algebra core | homomorphisms, congruences, quotients | Panels 1, 23, 25 |
| III. Freeness and the Criterion | UMP, rigidity, constructor systems | Panels 2–4 |
| IV. Trees | positions, extraction, replacement | Panel 11 |
| V. Other carriers | alternative free presentations | Panels 4–5, 17 |
| VI. Transfer | invariance criterion, presentation maps | Panels 4–5, 17 |
| VII. Operations on free syntax | substitution, contexts, syntactic clone | Panels 6–20 |
| VIII. Clones / Pol–Inv | term/polynomial ops, compatibility | Panels 21–22, 30–31 |
| IX. Evaluation / descent / Id–Mod | kernels, quotients, equations | Panels 23–33 |
| X. Rewriting | normal forms as quotient sections | Panel 34 |
| XI. Synthesis | two Galois connections, master diagrams | Panels 33–36 |
| XII+ Many-sorted/FOL | profiles, typed contexts, FOL syntax | Many-Sorted Atlas Panels 1–29 |

---

## 5. Single-sorted core graph

```mermaid
flowchart TD
    Free["free algebra TΩ(X)"]
    Subst["substitution σ̂"]
    Ctx["contexts TΩ(X⊔E_n)"]
    Syn["syntax clone (TΩ(X_n))_n"]
    PolT["Pol(TΩ(X))"]
    Eval["ev_g"]
    Kappa["κ_g"]
    Quot["TΩ(X)/κ_g"]
    Gen["⟨g[X]⟩"]
    Clo["Clo(A)"]
    Id["Id(A)"]
    Galois["Pol–Inv and Id–Mod"]

    Free --> Subst
    Free --> Ctx
    Free --> Syn
    Ctx --> PolT
    Syn --> Clo
    Syn --> Id
    Free --> Eval --> Kappa
    Kappa --> Quot --> Gen
    PolT -->|"descent"| Gen
    Clo --> Galois
    Id --> Galois
```

---

## 6. Many-sorted mirror graph

```mermaid
flowchart TD
    Sorts["sorts S"]
    Sig["profiled signature Σ"]
    Free["TΣ(X)_s"]
    Subst["sorted substitution"]
    Ctx["typed contexts TΣ(X⊔E_{s⃗})_r"]
    Clone["profiled syntax clone TΣ(X_{s⃗})_r"]
    Eval["sorted evaluation"]
    Quot["sorted quotient"]
    Desc["profiled descent"]
    FOL["Term / Formula syntax"]

    Sorts --> Sig --> Free
    Free --> Subst
    Free --> Ctx
    Free --> Clone
    Free --> Eval --> Quot
    Ctx --> Desc
    Clone --> Desc
    Quot --> Desc
    Free --> FOL
```

---

## 7. Recommended reading path

1. Read the **Master Commuting Atlas** Panels 1–10 for the UMP/substitution/evaluation calculus.
2. Read Panels 11–20 for trees, contexts, templates, and the syntax clone.
3. Read Panels 21–33 for interpretation, kernels, quotients, descent, and the two Galois connections.
4. Read the **Many-Sorted Commuting Atlas** only after the one-sorted mechanisms are clear.
5. Return to the master outline to place each panel in the intended volume sequence.

$$
\boxed{\text{The diagrams are not illustrations after the fact; they are the organizational skeleton.}}
$$
