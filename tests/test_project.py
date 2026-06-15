"""
test_project.py
===============

pytest suite for multiplicative persistence across bases.
All tests are analytical or brute-force verification — no ML training.
"""

import pytest
import sys
from pathlib import Path

# Add empirical directory to path
sys.path.insert(0, str(Path(__file__).parent.parent / "empirical"))

from verify import (
    to_base,
    from_base,
    digit_product,
    multiplicative_persistence,
    prime_pool,
    prime_factors,
    find_max_persistence,
)


class TestBaseConversions:
    """Test base conversion utilities."""

    def test_to_base_examples(self):
        assert to_base(0, 10) == [0]
        assert to_base(1, 10) == [1]
        assert to_base(10, 10) == [0, 1]
        assert to_base(26, 3) == [2, 2, 2]  # 26 = 2*9 + 2*3 + 2 = 222_3

    def test_roundtrip(self):
        for n in range(1, 1000):
            for b in range(2, 13):
                digits = to_base(n, b)
                assert from_base(digits, b) == n

    def test_base3_zero_property(self):
        """Verify 2^k has a 0 in base 3 for k=16 to 100."""
        for k in range(16, 101):
            digits = to_base(2 ** k, 3)
            assert 0 in digits, f"2^{k} = {2**k} has no 0 in base 3"


class TestDigitProduct:
    """Test digit product function."""

    def test_contains_zero(self):
        assert digit_product(10, 10) == 0  # digits [0, 1]
        assert digit_product(20, 10) == 0  # digits [0, 2]

    def test_no_zero(self):
        assert digit_product(11, 10) == 1
        assert digit_product(123, 10) == 6  # 1*2*3
        assert digit_product(999, 10) == 729  # 9*9*9

    def test_base2(self):
        assert digit_product(5, 2) == 0  # 5 = 101_2, digits [1,0,1] → product 0
        assert digit_product(7, 2) == 1  # 7 = 111_2, digits [1,1,1] → product 1


class TestMultiplicativePersistence:
    """Test persistence computation."""

    def test_base2_all_one(self):
        """Theorem 2: All n ≥ 2 have persistence 1 in base 2."""
        for n in range(2, 1000):
            p, t = multiplicative_persistence(n, 2)
            assert p == 1, f"n={n} has persistence {p} in base 2"
            assert t in {0, 1}, f"n={n} has target {t} in base 2"

    def test_base3_max(self):
        """Theorem 3: Base-3 persistence ≤ 3 (empirically verified)."""
        max_p = 0
        for n in range(1, 10000):
            p, t = multiplicative_persistence(n, 3)
            max_p = max(max_p, p)
        assert max_p <= 3, f"Base-3 max persistence {max_p} > 3"

    def test_base10_known_values(self):
        """Known persistence values from literature."""
        # 39 → 27 → 14 → 4, persistence 3
        p, t = multiplicative_persistence(39, 10)
        assert p == 3 and t == 4

        # 77 → 49 → 36 → 18 → 8, persistence 4
        p, t = multiplicative_persistence(77, 10)
        assert p == 4 and t == 8

        # 679 → 378 → 168 → 48 → 32 → 6, persistence 5
        p, t = multiplicative_persistence(679, 10)
        assert p == 5 and t == 6

    def test_zero(self):
        p, t = multiplicative_persistence(0, 10)
        assert p == 0 and t == 0


class TestPrimePool:
    """Test Theorem 4: Prime Pool Constraint."""

    def test_prime_pool_sizes(self):
        assert prime_pool(2) == set()
        assert prime_pool(3) == {2}
        assert prime_pool(4) == {2, 3}
        assert prime_pool(5) == {2, 3}
        assert prime_pool(6) == {2, 3, 5}
        assert prime_pool(10) == {2, 3, 5, 7}

    def test_targets_only_use_allowed_primes(self):
        """Verify all targets for n ≤ 10000 use only primes ≤ b-1."""
        for b in range(3, 13):
            allowed = prime_pool(b)
            for n in range(1, 10000):
                _, target = multiplicative_persistence(n, b)
                if target <= 1:
                    continue
                factors = prime_factors(target)
                for p in factors:
                    assert p in allowed or p <= b - 1, \
                        f"base {b}: n={n}, target={target} has prime {p} > {b-1}"


class TestContraction:
    """Test Theorem 1: Digit product contraction."""

    def test_contraction_base10(self):
        """For d-digit numbers in base 10, product of digits < n."""
        for d in range(2, 8):
            n_max = 10**d - 1
            prod = digit_product(n_max, 10)
            assert prod < n_max, f"d={d}: product {prod} >= n_max {n_max}"

    def test_contraction_multiple_bases(self):
        for b in range(3, 13):
            for d in range(2, 6):
                n_max = b**d - 1
                prod = digit_product(n_max, b)
                assert prod < n_max, f"base {b}, d={d}: {prod} >= {n_max}"


class TestPersistenceTable:
    """Empirical table of maximum persistences."""

    @pytest.mark.parametrize("b,expected_max", [
        (2, 1),
        (3, 3),
        (4, 3),
    ])
    def test_small_bases(self, b, expected_max):
        """Verify known maximum persistences for small bases."""
        max_p, _, _ = find_max_persistence(b, 50000)
        assert max_p == expected_max, f"Base {b}: got {max_p}, expected {expected_max}"
