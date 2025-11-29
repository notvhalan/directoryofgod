#!/usr/bin/env python3
"""
find_wrap_moduli.py

Finds all prime moduli (m) where at least one twin prime pair (p1, p2=p1+2) 
below 10,000 exhibits a "wrap event" - that is, RAW integer inequality:

    (p1 mod m) + 2 ≠ (p2 mod m)

This happens exactly when r1 = p1 mod m ∈ {m-2, m-1}, causing:
    r1 + 2 ≥ m

This is NOT modular equality - it detects when the residue wraps around.

Expected result: Almost all prime moduli ≥ 5 should appear, since twin primes
are distributed across all residue classes and eventually one will land in {m-2, m-1}.
"""

import sympy as sp

def primes_up_to(n):
    """Generate all primes up to n using sympy."""
    return list(sp.primerange(2, n+1))

# Generate primes and twin primes
primes = primes_up_to(10000)
prime_set = set(primes)

twin_primes = [(p, p+2) for p in primes if (p+2) in prime_set]

print(f"Found {len(twin_primes)} twin prime pairs below 10,000")
print(f"First few: {twin_primes[:5]}")
print(f"Last few: {twin_primes[-5:]}")
print()

# Candidate moduli = all primes <= 10000
moduli = primes_up_to(10000)

bad_moduli = set()

for m in moduli:
    if m <= 3:
        continue  # raw integer equality meaningless for small m
    
    for p1, p2 in twin_primes:
        if p1 < m:
            continue  # only meaningful when p1 >= m
        
        r1 = p1 % m
        r2 = p2 % m

        # raw integer comparison (NO mod!)
        if r1 + 2 != r2:
            bad_moduli.add(m)
            break  # no need to test more twin primes for this modulus

print("=" * 70)
print("Prime moduli where RAW INTEGER equality fails:")
print("=" * 70)
print(sorted(bad_moduli))
print()
print(f"Count: {len(bad_moduli)} out of {len([m for m in moduli if m > 3])} prime moduli > 3")
print()

# Analysis: which moduli DON'T have wrap events?
all_prime_moduli_gt3 = set([m for m in moduli if m > 3])
no_wrap_moduli = all_prime_moduli_gt3 - bad_moduli

if no_wrap_moduli:
    print("=" * 70)
    print("Prime moduli with NO wrap events (rare!):")
    print("=" * 70)
    print(sorted(no_wrap_moduli))
    print()
    print("These moduli are too large relative to the twin prime sample range.")
    print("Increase MAX_PRIME to see them eventually exhibit wrap events.")
else:
    print("=" * 70)
    print("✓ All prime moduli > 3 exhibit at least one wrap event!")
    print("=" * 70)
    print("This confirms twin primes are distributed across all residue classes.")
