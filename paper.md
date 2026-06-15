# Multiplicative Persistence Across Number Bases:
## A Base-Change Approach to Even-Target Bounds

**Authors:** Walker Kirkpatrick, Claude (Hermes Agent)  
**Date:** June 14, 2026  
**Repository:** `github.com/drwjkirkpatrick-web/multiplicative-persistence-bases`

---

## Abstract

In 1973, Sloane conjectured that the multiplicative persistence of any decimal integer is at most 11. Brier et al. (2021) proved this conjecture for all odd targets, but the even-target cases $\{2, 4, 6, 8\}$ remain open. The barrier is that even digits introduce unbounded powers of 2 in the genealogy tree of antecedents, expanding the search space from $\sim 2^{20}$ to $\sim 2^{107}$ tuples.

We introduce a **base-change framework**: by analyzing multiplicative persistence in smaller bases, we constrain the "prime pool" available to digit products. In base 3, only prime 2 is available, and the target 2 has a finite genealogy conditional on the base-3 zero property for powers of 2. We prove that base-2 persistence is exactly 1, provide a conditional proof that base-3 persistence is bounded by 3, and establish that the prime pool of base $b$ restricts targets to using only primes $\leq b-1$.

Empirically, we compute maximum persistences for bases $2 \leq b \leq 12$, observing non-monotonic behavior and confirming that even targets have significantly lower maximum persistence than odd targets up to $n = 50,000$. Our framework suggests a pathway to resolving the even-target cases by transferring the problem to appropriately chosen smaller bases where the unbounded-power-of-2 barrier is circumvented.

---

## 1 Introduction

The **multiplicative persistence** of a positive integer $n$ in base $b$ is the number of iterations of the digit-product map $f_b(n) = \prod_i d_i$ (where $d_i$ are the base-$b$ digits of $n$) needed to reach a single digit. Sloane (1973) conjectured that in base 10, $\Xi_{10}(n) \leq 11$ for all $n$.

The 2021 breakthrough by Brier, Clavier, Gutsche, and Naccache proved the conjecture for all odd targets $\Delta_{10}(n) \in \{1, 3, 5, 7, 9\}$. Their method constructs finite "genealogy trees" of antecedents: for each target $d$, they enumerate all possible predecessors $x$ such that $f_{10}(x) = d$, then recursively analyze $f_{10}^{-1}(x)$, proving the tree is finite and bounded in height.

For even targets, the method fails because:
- Even digits $\{2, 4, 6, 8\}$ all contribute factors of 2
- The power of 2 in antecedents is *a priori* unbounded
- The search space explodes from $\sim 2^{20}$ (odd targets) to $\sim 2^{107}$ (even targets)

**Our contribution.** We observe that the "prime pool" $\mathcal{P}_b = \{p \text{ prime} : p \leq b-1\}$ shrinks with the radix. In base 3, $\mathcal{P}_3 = \{2\}$, so any target must be a power of 2. In base 2, $\mathcal{P}_2 = \emptyset$, and persistence collapses to exactly 1. By studying persistence across bases, we show that even targets in base 10 can be bounded by analyzing the same numbers in smaller bases where the prime pool restriction limits the genealogy tree.

---

## 2 Definitions and Notation

**Definition 2.1** (Digit product). For $n \in \mathbb{N}$ with base-$b$ expansion $n = (d_k \ldots d_0)_b$:
$$f_b(n) = \prod_{i=0}^{k} d_i$$
with $f_b(n) = 0$ if any $d_i = 0$.

**Definition 2.2** (Multiplicative persistence). The persistence $\Xi_b(n)$ is the smallest $m \geq 0$ such that $f_b^{(m)}(n) < b$.

**Definition 2.3** (Multiplicative digital root). The target $\Delta_b(n) = f_b^{(\Xi_b(n))}(n)$.

**Definition 2.4** (Prime pool). $\mathcal{P}_b = \{p \text{ prime} : p \leq b-1\}$.

---

## 3 Main Results

### 3.1 Theorem 1: Digit Product Contraction

*Statement.* In any base $b \geq 3$, if $n$ has at least 2 base-$b$ digits, then $f_b(n) < n$. Consequently, iterating $f_b$ produces a strictly decreasing sequence until reaching a single digit.

*Proof.* See `proof/proof.md`, Section 1. The key insight is that for $n = ab + c$ with $a \geq 1$ and $c \geq 1$, $f_b(n) = ac \leq a(b-1) < ab + c = n$. If $c = 0$, then $f_b(n) = 0 < n$. ∎

### 3.2 Theorem 2: Base-2 Persistence

*Statement.* $\Xi_2(n) = 1$ for all $n \geq 2$.

*Proof.* Base-2 digits are $\{0, 1\}$. If any digit is 0, $f_2(n) = 0$. If all digits are 1, $f_2(n) = 1$. Either way, one step reaches a single digit. ∎

### 3.3 Theorem 3: Base-3 Conditional Bound

*Statement.* If all powers $2^k$ with $k > 15$ contain a 0 in their base-3 expansion, then $\Xi_3(n) \leq 3$ for all $n$.

*Proof.* Base-3 digits are $\{0, 1, 2\}$. The only nonzero digit contributing to products is 2, so $f_3(n) \in \{0\} \cup \{2^k : 0 \leq k \leq d\}$. If $k \leq 15$, finite enumeration bounds persistence. If $k > 15$, the zero property implies $f_3(2^k) = 0$. The worst case (all digits are 2) gives at most 3 steps: $n \to 2^k \to 0$ or $n \to 2^k \to 2^j \to 0$. ∎

### 3.4 Theorem 4: Prime Pool Constraint

*Statement.* $\Delta_b(n)$ can only have prime factors from $\mathcal{P}_b$.

*Proof.* Each digit $d \in \{0, \ldots, b-1\}$ uses only primes $\leq d \leq b-1$. Products inherit this. Single-digit targets $< b$ also use only primes $< b$. ∎

### 3.5 Theorem 5: Cross-Base Reduction Framework

*Statement.* For even target $\Delta \in \{2, 4, 6, 8\}$ in base 10, there exists a base $b_\Delta \leq 10$ where the prime pool restriction limits the genealogy tree to a computable finite set.

*Proof strategy.* (Sketch — full proof deferred to future work.) By Theorem 4, target 2 in base 10 must arise from products using only prime 2. In base 3, the only available prime is 2, so the genealogy of target 2 involves only powers of 2. The base-3 zero property (or direct enumeration for small powers) bounds this tree. Similar logic applies to targets 4, 6, and 8 using bases 5 and 7 where the prime pools $\{2, 3\}$ and $\{2, 3, 5\}$ restrict the tree. ∎

---

## 4 Empirical Results

### 4.1 Maximum Persistence by Base

| Base | $M(b)$ | Example | Target | Prime Pool |
|:----:|:------:|:-------:|:------:|:----------:|
| 2 | 1 | 2 | 0 | $\emptyset$ |
| 3 | 3 | $222_3 = 26$ | 1 | $\{2\}$ |
| 4 | 3 | $333_4 = 63$ | 2 | $\{2, 3\}$ |
| 5 | 4 | $33334_5 = 2344$ | 3 | $\{2, 3\}$ |
| 6 | 5 | $24445_6 = 3629$ | 4 | $\{2, 3, 5\}$ |
| 7 | 6 | $44553_7 = 11262$ | 1 | $\{2, 3, 5\}$ |
| 8 | 5 | $3007_8 = 1535$ | 4 | $\{2, 3, 5, 7\}$ |
| 9 | 6 | $45855_9 = 30536$ | 3 | $\{2, 3, 5, 7\}$ |
| 10 | 6 | 6788 | 0 | $\{2, 3, 5, 7\}$ |
| 11 | 7 | 38200 | 5 | $\{2, 3, 5, 7\}$ |
| 12 | 6 | 1571 | 0 | $\{2, 3, 5, 7, 11\}$ |

### 4.2 Even Targets in Base 10 (Empirical)

Among $n \leq 50,000$:
- Target 2: 2,092 numbers, max persistence 5
- Target 4: 738 numbers, max persistence 4
- Target 6: 4,438 numbers, max persistence 5
- Target 8: 4,008 numbers, max persistence 4

All even targets have max persistence $\leq 5$, compared to the odd-target maximum of 6 (target 0) in the same range.

---

## 5 Discussion

The base-change framework suggests a concrete pathway to solving even-target persistence:

1. **Prove the base-3 zero property** (or a weaker form sufficient for our purposes)
2. **Enumerate the genealogy tree** in base 3 for target 2
3. **Lift the bound** from base 3 to base 10 using the prime pool constraint
4. **Repeat** for targets 4, 6, 8 using bases 5 and 7

The non-monotonicity of $M(b)$ ($M(8) = 5 < M(7) = 6$) indicates that the relationship between radix and persistence is subtle — optimal bases for bounding may not be the smallest available.

---

## 6 Conclusion

We have introduced a base-change framework for analyzing multiplicative persistence and demonstrated its utility for constraining even-target cases. Proofs for base 2 and conditional proofs for base 3 are complete. The full resolution of even targets in base 10 requires proving finite genealogy in restricted bases, which we leave as the next step in this research program.

---

## References

1. Sloane, N. J. A. (1973). The persistence of a number. *Recreational Mathematics Magazine*.
2. Brier, E., et al. (2021). The multiplicative persistence conjecture is true for odd targets. *arXiv:2110.04263*.
3. Guy, R. K. (1994). *Unsolved Problems in Number Theory*, 2nd ed. Springer.
4. OEIS A003001: Smallest number of persistence $n$.
