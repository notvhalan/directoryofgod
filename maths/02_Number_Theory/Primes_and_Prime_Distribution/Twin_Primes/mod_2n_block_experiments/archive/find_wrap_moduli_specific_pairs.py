#!/usr/bin/env python3
"""
find_wrap_moduli_specific_pairs.py

For specific twin prime pairs, find all prime moduli where RAW integer equality fails:
    (p1 mod m) + 2 ≠ (p2 mod m)

This happens when r1 = p1 mod m ∈ {m-2, m-1} (wrap event).

Enhanced to find closest twin primes less than and greater than m and q.
"""

import sympy as sp

def find_closest_twin_prime_below(n):
    """Find the largest twin prime pair (p, p+2) where p+2 < n."""
    for p in range(n - 1, 2, -1):
        if sp.isprime(p) and sp.isprime(p + 2):
            return (p, p + 2)
    return None

def find_closest_twin_prime_above(n):
    """Find the smallest twin prime pair (p, p+2) where p > n."""
    p = n + 1
    while p < n + 10000:  # reasonable upper limit
        if sp.isprime(p) and sp.isprime(p + 2):
            return (p, p + 2)
        p += 1
    return None

def primes_up_to(n):
    """Generate all primes up to n using sympy."""
    return list(sp.primerange(2, n+1))

# Specific twin prime pairs to analyze
specific_pairs = [(9677, 9679), (9719, 9721), (9767, 9769), (9857, 9859), (9929, 9931)]

print("Analyzing specific twin prime pairs for wrap events")
print("=" * 70)
print()

# Generate all prime moduli up to the largest twin prime value
max_value = max(p2 for p1, p2 in specific_pairs)
moduli = primes_up_to(max_value)

for p1, p2 in specific_pairs:
    print(f"Twin prime pair: ({p1}, {p2})")
    print("-" * 70)
    
    wrap_moduli = []
    wrap_data = []  # Store (m, q1, q2) tuples
    
    for m in moduli:
        if m <= 3:
            continue  # skip trivial moduli
        
        if p1 < m:
            continue  # only meaningful when p1 >= m
        
        r1 = p1 % m
        r2 = p2 % m
        
        # Check raw integer inequality (wrap event)
        if r1 + 2 != r2:
            q1 = p1 // m
            q2 = p2 // m
            wrap_moduli.append(m)
            wrap_data.append((m, q1, q2))
    
    if wrap_moduli:
        print(f"Prime moduli where wrap occurs: {len(wrap_moduli)} moduli")
        print(f"First 20: {wrap_moduli[:20]}")
        print(f"Last 20: {wrap_moduli[-20:]}")
        print()
        
        # Show which residue classes cause the wrap
        print("Detailed analysis (all wrap events):")
        for m, q1, q2 in wrap_data:
            r1 = p1 % m
            r2 = p2 % m
            
            # Check if m and quotients are prime
            m_is_prime = sp.isprime(m)
            q1_is_prime = sp.isprime(q1)
            q2_is_prime = sp.isprime(q2)
            
            print(f"  m={m:4d}: r1={r1:4d}, r2={r2:4d}, r1+2={r1+2:4d} (expected {m} or {m+1}, got {r2})")
            print(f"         p1={p1} = {q1}×{m} + {r1}, p2={p2} = {q2}×{m} + {r2}")
            print(f"         m is prime: {m_is_prime}, q1={q1} is prime: {q1_is_prime}, q2={q2} is prime: {q2_is_prime}")
            
            # Find closest twin primes for m
            if m_is_prime:
                twin_below_m = find_closest_twin_prime_below(m)
                twin_above_m = find_closest_twin_prime_above(m)
                
                print(f"         Closest twin primes around m={m}:")
                midpoint_below = None
                midpoint_above = None
                
                if twin_below_m:
                    p_low, p_high = twin_below_m
                    midpoint_below = (p_low + p_high) / 2
                    gap_to_m = m - p_high
                    print(f"           Below: ({p_low}, {p_high}), midpoint={midpoint_below}, gap to m={gap_to_m}")
                else:
                    print(f"           Below: NONE found")
                
                if twin_above_m:
                    p_low, p_high = twin_above_m
                    midpoint_above = (p_low + p_high) / 2
                    gap_from_m = p_low - m
                    print(f"           Above: ({p_low}, {p_high}), midpoint={midpoint_above}, gap from m={gap_from_m}")
                else:
                    print(f"           Above: NONE found")
                
                # Calculate midpoint of the two twin midpoints
                if midpoint_below is not None and midpoint_above is not None:
                    central_midpoint = (midpoint_below + midpoint_above) / 2
                    offset_from_center = m - central_midpoint
                    print(f"           Central midpoint of twin boundaries: {central_midpoint}")
                    print(f"           m={m} offset from center: {offset_from_center:+.1f}")
                
                # Check if m itself is a twin prime
                if sp.isprime(m - 2):
                    print(f"           *** m={m} is TWIN with {m-2} ***")
                elif sp.isprime(m + 2):
                    print(f"           *** m={m} is TWIN with {m+2} ***")
            
            # Find closest twin primes for q1
            if q1_is_prime:
                twin_below_q1 = find_closest_twin_prime_below(q1)
                twin_above_q1 = find_closest_twin_prime_above(q1)
                
                print(f"         Closest twin primes around q1={q1}:")
                midpoint_below = None
                midpoint_above = None
                
                if twin_below_q1:
                    p_low, p_high = twin_below_q1
                    midpoint_below = (p_low + p_high) / 2
                    gap_to_q1 = q1 - p_high
                    print(f"           Below: ({p_low}, {p_high}), midpoint={midpoint_below}, gap to q1={gap_to_q1}")
                else:
                    print(f"           Below: NONE found")
                
                if twin_above_q1:
                    p_low, p_high = twin_above_q1
                    midpoint_above = (p_low + p_high) / 2
                    gap_from_q1 = p_low - q1
                    print(f"           Above: ({p_low}, {p_high}), midpoint={midpoint_above}, gap from q1={gap_from_q1}")
                else:
                    print(f"           Above: NONE found")
                
                # Calculate midpoint of the two twin midpoints
                if midpoint_below is not None and midpoint_above is not None:
                    central_midpoint = (midpoint_below + midpoint_above) / 2
                    offset_from_center = q1 - central_midpoint
                    print(f"           Central midpoint of twin boundaries: {central_midpoint}")
                    print(f"           q1={q1} offset from center: {offset_from_center:+.1f}")
                
                # Check if q1 itself is a twin prime
                if sp.isprime(q1 - 2):
                    print(f"           *** q1={q1} is TWIN with {q1-2} ***")
                elif sp.isprime(q1 + 2):
                    print(f"           *** q1={q1} is TWIN with {q1+2} ***")
            
            print()
        print()
    else:
        print(f"NO wrap events (all moduli are > {p1})")
        print()
    
    print()

# Summary statistics
print("=" * 70)
print("SUMMARY")
print("=" * 70)
print()

for p1, p2 in specific_pairs:
    wrap_count = 0
    for m in moduli:
        if m <= 3 or p1 < m:
            continue
        r1 = p1 % m
        r2 = p2 % m
        if r1 + 2 != r2:
            wrap_count += 1
    
    eligible_moduli = len([m for m in moduli if m > 3 and p1 >= m])
    print(f"({p1}, {p2}): {wrap_count}/{eligible_moduli} eligible prime moduli exhibit wrap")
