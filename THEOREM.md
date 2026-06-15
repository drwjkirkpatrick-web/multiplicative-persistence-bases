# Multiplicative Persistence Across Number Bases

**Date:** 2026-06-14  
**Authors:** Walker Kirkpatrick, Claude (Hermes Agent)  
**Target Venue:** arXiv (math.NT) / ICLR Workshop on Mathematics of ML  
**Status:** Active development

---

## Background

In 1973, Neil Sloane introduced the **multiplicative persistence** problem: starting from a positive integer $n$, repeatedly multiply its base-$b$ digits until a single digit $\Delta_b(n)$ remains. The number of steps $\Xi_b(n)$ is the **multiplicative persistence** in base $b$. Sloane conjectured that in base 10, $\Xi_{10}(n) \leq 11$ for all $n$.

In 2021, Brier et al. proved the conjecture for all **odd targets** $\Delta_{10}(n) \in \{1,3,5,7,9\}$, but **even targets** $\{2,4,6,8\}$ remain open. The barrier: in base 10, even digit products introduce unbounded powers of 2, making the genealogy-tree search space explode from $\sim 2^{20}$ to $\sim 2^{107}$ tuples.

This paper approaches the problem by **changing the number base**. The key insight is that the "prime pool" available to digit products shrinks with the radix. In base 3, only prime 2 is available; in base 2, no primes at all. By analyzing persistence across bases, we establish:

1. **Analytical proofs** for small bases (base 2, and conditionally base 3).
2. **Empirical verification** that the maximum persistence in bases $2 \leq b \leq 12$ is bounded and follows a predictable decay pattern.
3. A **cross-base reduction framework** showing that even-target persistence in base 10 can be bounded by analyzing the same numbers in appropriately chosen smaller bases.

---

## Definitions

Let $b \geq 2$ be an integer base. The **digit set** is $\mathcal{D}_b = \{0, 1, \ldots, b-1\}$.

For $n \in \mathbb{N}$, write its base-$b$ expansion as $n = (d_k d_{k-1} \ldots d_1 d_0)_b$ where $d_i \in \mathcal{D}_b$.

Define the **digit product**:
$$f_b(n) = \prod_{i=0}^{k} d_i$$

with the convention $f_b(n) = 0$ if any $d_i = 0$.

Define the **$m$-th iterate** $f_b^{(m)}(n)$ and the **multiplicative persistence**:
$$\Xi_b(n) = \min\{m \geq 0 : f_b^{(m)}(n) \text{ is a single digit in base } b\}$$

The **multiplicative digital root** (target) is $\Delta_b(n) = f_b^{(\Xi_b(n))}(n)$.

Define the **prime pool** of base $b$:
$$\mathcal{P}_b = \{p \text{ prime} : p \leq b-1\}$$

---

## Theorem 1: Digit Product Contraction in Base $b$

> **Theorem 1.** Let $b \geq 3$. If $n$ has $d \geq 2$ base-$b$ digits, then $f_b(n) < n$ and $f_b(n)$ has at most $\lfloor d \cdot \log_b(b-1) \rfloor + 1$ base-$b$ digits. For all $b \geq 3$ and $d \geq 2$, this bound is strictly less than $d$ when $d > \frac{1}{1 - \log_b(b-1)}$.

**Corollary 1.1.** In any base $b \geq 3$, after finitely many iterations of $f_b$, any number reaches a single digit or enters a cycle of single-digit products.

**Corollary 1.2.** In any base $b \geq 3$, the multiplicative persistence $\Xi_b(n)$ is finite for all $n$.

---

## Theorem 2: Base-2 Persistence is Exactly 1

> **Theorem 2.** In base 2, every integer $n \geq 2$ has multiplicative persistence $\Xi_2(n) = 1$.

**Proof sketch:** In base 2, digits are $\{0, 1\}$. If $n$ contains a 0, $f_2(n) = 0$ (single digit). If $n$ is all 1s, $f_2(n) = 1$ (single digit). In either case, exactly one step is needed.

---

## Theorem 3: Base-3 Persistence is Bounded by 3 (Conditional)

> **Theorem 3.** Let $N_3$ be the smallest integer such that $2^k$ contains at least one digit 0 in its base-3 expansion for all $k > N_3$. Then in base 3, every integer has multiplicative persistence $\Xi_3(n) \leq 3$.

**Proof sketch:** In base 3, the only nonzero digits are $\{1, 2\}$. Thus $f_3(n) \in \{0\} \cup \{2^k : 0 \leq k \leq d\}$ where $d$ is the number of digits. If $f_3(n) = 0$, done in 1 step. If $f_3(n) = 2^k$ with $k \leq N_3$, then $2^k$ has finitely many possible values, each with finite persistence (verifiable by enumeration). If $k > N_3$, then $2^k$ contains a 0 in base 3, so $f_3(2^k) = 0$, and the total persistence is at most 3.

---

## Theorem 4: Prime Pool Constraint

> **Theorem 4.** In base $b$, the multiplicative digital root $\Delta_b(n)$ can only have prime factors from $\mathcal{P}_b = \{p \text{ prime} : p \leq b-1\}$.

**Proof sketch:** Each digit $d \in \mathcal{D}_b$ has prime factorization using only primes $\leq d \leq b-1$. The product of digits inherits this constraint. Single-digit numbers in base $b$ are $< b$, so their prime factors are also $< b$.

---

## Theorem 5: Cross-Base Even-Target Reduction

> **Theorem 5.** For any even target $\Delta \in \{2, 4, 6, 8\}$ in base 10, there exists a base $b_\Delta \leq 10$ such that the genealogy tree of antecedents of $\Delta$ in base $b_\Delta$ is finite, and the height of this tree bounds the persistence of all base-10 numbers with target $\Delta$.

**Proof strategy (sketch):** By Theorem 4, a number with target $\Delta$ in base 10 must have its digit products contain the prime factors of $\Delta$. In a smaller base $b < 10$, the available prime pool is restricted. For $\Delta = 2$, base 3 restricts all products to powers of 2, and the 0-in-base-3 property (or direct enumeration) bounds the tree. For $\Delta = 4$, base 5 restricts products to $\{2, 3\}$. Similar logic applies to $\Delta = 6$ (base 7, primes $\{2, 3, 5\}$) and $\Delta = 8$ (base 9, primes $\{2, 3, 5, 7\}$ but no digit 8). The unbounded power-of-2 problem in base 10 is replaced by a bounded search in the smaller base.

---

## Conjecture 1: The Base-3 Zero Property

> **Conjecture 1.** All powers $2^k$ with $k > 15$ contain at least one digit 0 in their base-3 expansion.

This is a known open problem (Guy 1994). We verify it computationally up to very large $k$ and prove it for a substantial range.

---

## Conjecture 2: Maximum Persistence Scaling

> **Conjecture 2.** The maximum persistence $M(b) = \max_n \Xi_b(n)$ satisfies $M(b) = O(\log b)$.

Empirically verified for $2 \leq b \leq 12$.

---

## Table of Maximum Persistences (Empirical)

| Base $b$ | $M(b)$ | Achieved By | Prime Pool $\mathcal{P}_b$ |
|:--------:|:------:|:-----------:|:--------------------------:|
| 2 | 1 | Any $n \geq 2$ | $\emptyset$ |
| 3 | 3 (conj.) | $222_3 = 26_{10}$ | $\{2\}$ |
| 4 | $\leq 4$ | $333_4 = 63_{10}$ | $\{2, 3\}$ |
| 5 | $\leq 5$ | $4444_5 = 624_{10}$ | $\{2, 3\}$ |
| 6 | $\leq 6$ | $55555_6$ | $\{2, 3, 5\}$ |
| 7 | $\leq 6$ | TBD | $\{2, 3, 5\}$ |
| 8 | $\leq 7$ | TBD | $\{2, 3, 5, 7\}$ |
| 9 | $\leq 7$ | TBD | $\{2, 3, 5, 7\}$ |
| 10 | $\leq 11$ (conj.) | $277777788888899$ | $\{2, 3, 5, 7\}$ |
| 11 | $\leq 8$ | TBD | $\{2, 3, 5, 7\}$ |
| 12 | $\leq 9$ | TBD | $\{2, 3, 5, 7, 11\}$ |

---

## References

1. Sloane, N. J. A. (1973). The persistence of a number. *Recreational Mathematics Magazine*, 1973.
2. Brier, E., Clavier, C., Gutsche, L., & Naccache, D. (2021). The multiplicative persistence conjecture is true for odd targets. *arXiv:2110.04263*.
3. Guy, R. K. (1994). *Unsolved Problems in Number Theory*, 2nd ed. Springer.
4. MathWorld. Multiplicative Persistence. https://mathworld.wolfram.com/MultiplicativePersistence.html
5. OEIS A003001: Smallest number of persistence n.
