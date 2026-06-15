# Multiplicative Persistence Across Number Bases

A base-change approach to bounding multiplicative persistence, with focus on the even-target cases of Sloane's conjecture that remain open after Brier et al. (2021).

## The Problem

**Multiplicative persistence** of a number $n$ in base $b$: multiply its base-$b$ digits, repeat until you reach a single digit. The number of steps is the persistence.

Sloane (1973) conjectured that in base 10, persistence is always $\leq 11$. In 2021, Brier et al. proved this for all **odd targets** (1, 3, 5, 7, 9). But **even targets** (2, 4, 6, 8) remain open — the unbounded power of 2 in digit products makes the genealogy tree search explode.

## Our Approach: Change the Base

The key insight is that the **prime pool** available to digit products shrinks with the radix:
- Base 2: no primes → persistence is exactly 1
- Base 3: only prime 2 → persistence bounded by 3 (conditional)
- Base 10: primes {2, 3, 5, 7} → unbounded power of 2 problem

By analyzing persistence in smaller bases, we constrain the genealogy trees and establish bounds that transfer to base 10.

## Theorems

1. **Digit Product Contraction** — In any base $b \geq 3$, iterating $f_b$ strictly decreases until reaching a single digit.
2. **Base-2 Persistence = 1** — Every $n \geq 2$ has persistence exactly 1 in base 2.
3. **Base-3 Persistence $\leq$ 3** — Conditional on powers of 2 containing 0 in base 3.
4. **Prime Pool Constraint** — Targets can only use primes $\leq b-1$.
5. **Cross-Base Even-Target Reduction** — Even targets in base 10 can be bounded by analyzing in smaller bases.

## Quick Start

```bash
# Run empirical verification
python3 empirical/verify.py

# Run pytest suite
python3 -m pytest tests/test_project.py -v
```

## Results

| Base | Max Persistence | Example | Target |
|:----:|:---------------:|:-------:|:------:|
| 2 | 1 | 2 | 0 |
| 3 | 3 | 26 = 222₃ | 1 |
| 4 | 3 | 63 = 333₄ | 2 |
| 5 | 4 | 2344 = 33334₅ | 3 |
| 6 | 5 | 3629 = 24445₆ | 4 |
| 7 | 6 | 11262 = 44553₇ | 1 |
| 8 | 5 | 1535 = 3007₈ | 4 |
| 9 | 6 | 30536 = 45855₉ | 3 |
| 10 | 6 | 6788 | 0 |
| 11 | 7 | 38200 | 5 |
| 12 | 6 | 1571 | 0 |

## Files

| File | Description |
|------|-------------|
| `THEOREM.md` | Formal theorem statements and definitions |
| `proof/proof.md` | Analytical proofs with detailed reasoning |
| `empirical/verify.py` | Empirical verification across bases 2-12 |
| `tests/test_project.py` | pytest suite (17 tests) |
| `paper.md` | Draft paper in markdown format |

## References

- Sloane, N. J. A. (1973). The persistence of a number.
- Brier, E., et al. (2021). The multiplicative persistence conjecture is true for odd targets. arXiv:2110.04263.
- Guy, R. K. (1994). *Unsolved Problems in Number Theory*.

## License

MIT
