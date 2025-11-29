#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
extended_composite_recursion.py

For terminal twin pairs like (11,13), (17,19), (29,31), check if they continue
recursing with composite moduli m = 2, 3, 4, 5, 6, 8, 9, 10, etc.

This extends beyond prime-only moduli to discover deeper recursive structures.
"""

import sympy as sp
import csv

def primes_up_to(n):
    """Generate all primes up to n."""
    return list(sp.primerange(2, n+1))

def find_twin_primes(primes, max_p1):
    """Find twin prime pairs."""
    prime_set = set(primes)
    return [(p, p+2) for p in primes if p <= max_p1 and (p+2) in prime_set]

def check_wrap_with_moduli(p1, p2, test_moduli, twin_pairs_set):
    """
    Check if (p1, p2) has wrap events with given moduli.
    Returns list of dictionaries with wrap information.
    """
    results = []
    
    for m in test_moduli:
        if p1 < m:
            continue
            
        r1 = p1 % m
        r2 = p2 % m
        
        # Check for wrap event
        if r1 + 2 != r2:
            q1 = p1 // m
            
            # Check if q1 is prime or small composite
            m_is_prime = sp.isprime(m)
            q1_is_prime = sp.isprime(q1)
            
            # Check if m and q1 are twin primes
            m_is_twin = (m, m+2) in twin_pairs_set or (m-2, m) in twin_pairs_set
            q1_is_twin = (q1, q1+2) in twin_pairs_set or (q1-2, q1) in twin_pairs_set
            
            results.append({
                'm': m,
                'q1': q1,
                'r1': r1,
                'r2': r2,
                'm_is_prime': m_is_prime,
                'q1_is_prime': q1_is_prime,
                'm_is_twin': m_is_twin,
                'q1_is_twin': q1_is_twin
            })
    
    return results

# Generate twin primes up to 100,000
print("Generating twin primes up to 100,000...")
primes = primes_up_to(100000)
twin_primes = find_twin_primes(primes, 100000)
twin_pairs_set = set(twin_primes)

print(f"Found {len(twin_primes)} twin prime pairs\n")

# Terminal twin pairs that appear at the end of deep recursion chains
terminal_pairs = [
    (3, 5),
    (5, 7),
    (11, 13),
    (17, 19),
    (29, 31),
    (41, 43),
    (59, 61),
    (71, 73),
    (101, 103),
    (107, 109),
    (137, 139),
    (149, 151),
    (179, 181),
    (191, 193),
    (197, 199),
    (227, 229),
    (239, 241),
    (269, 271),
    (281, 283),
    (311, 313),
    (347, 349),
    (461, 463),
    (521, 523),
    (569, 571),
    (599, 601),
    (659, 661)
]

# Composite and small prime moduli to test
# Include small composites: 4, 6, 8, 9, 10, 12, 14, 15, 16, 18, 20, etc.
# And small primes: 2, 3, 5, 7
composite_moduli = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 15, 16, 18, 20, 22, 24, 25, 27, 28, 30, 32]

print(f"Checking {len(terminal_pairs)} terminal twin pairs with extended moduli...")
print(f"Moduli tested: {composite_moduli}\n")
print("="*120)

all_extended_chains = []
chains_with_twin_q1 = 0

for p1, p2 in terminal_pairs:
    wraps = check_wrap_with_moduli(p1, p2, composite_moduli, twin_pairs_set)
    
    if wraps:
        print(f"\nTerminal pair ({p1}, {p2}):")
        print("-"*120)
        
        for wrap in wraps:
            m = wrap['m']
            q1 = wrap['q1']
            r1 = wrap['r1']
            r2 = wrap['r2']
            
            m_type = "PRIME" if wrap['m_is_prime'] else "COMPOSITE"
            q1_type = "PRIME" if wrap['q1_is_prime'] else "COMPOSITE"
            
            print(f"  m={m:3d} ({m_type:9s}), q1={q1:3d} ({q1_type:9s}), r1={r1:2d}, r2={r2:2d}")
            print(f"    Division: {p1} = {q1}×{m} + {r1}")
            
            if wrap['q1_is_twin']:
                q1_partner = q1+2 if (q1, q1+2) in twin_pairs_set else q1-2
                print(f"    *** q1={q1} is TWIN with {q1_partner} → CAN RECURSE FURTHER ***")
                chains_with_twin_q1 += 1
                
                all_extended_chains.append({
                    'level': 1,
                    'source_pair': f"({p1}, {p2})",
                    'terminal_p1': p1,
                    'terminal_p2': p2,
                    'extended_m': m,
                    'extended_q1': q1,
                    'm_type': m_type,
                    'q1_type': q1_type,
                    'm_is_twin': wrap['m_is_twin'],
                    'q1_is_twin': wrap['q1_is_twin'],
                    'q1_partner': q1_partner
                })

print(f"\n{'='*120}")
print(f"LEVEL 1 SUMMARY: Found {chains_with_twin_q1} chains where q1 is a twin prime")
print(f"{'='*120}\n")

# Now check Level 2: For q1 values that are twin primes, check if they recurse further
print("\n" + "="*120)
print("LEVEL 2: CHECKING IF TWIN Q1 VALUES RECURSE FURTHER")
print("="*120)

level2_chains = []
level2_count = 0

# Get unique q1 twin pairs from level 1
unique_q1_twins = set()
for chain in all_extended_chains:
    if chain['q1_is_twin']:
        q1 = chain['extended_q1']
        q1_partner = chain['q1_partner']
        pair = tuple(sorted([q1, q1_partner]))
        unique_q1_twins.add(pair)

print(f"\nChecking {len(unique_q1_twins)} unique twin pairs from Level 1...\n")

for q1_pair in sorted(unique_q1_twins):
    p1, p2 = q1_pair
    
    # Find which original pairs led to this
    sources = [c['source_pair'] for c in all_extended_chains 
               if (c['extended_q1'] == p1 or c['extended_q1'] == p2)]
    
    wraps = check_wrap_with_moduli(p1, p2, composite_moduli, twin_pairs_set)
    
    if wraps:
        print(f"\nLevel 2: ({p1}, {p2}) [from {', '.join(set(sources))}]:")
        print("-"*120)
        
        for wrap in wraps:
            m = wrap['m']
            q1 = wrap['q1']
            r1 = wrap['r1']
            
            m_type = "PRIME" if wrap['m_is_prime'] else "COMPOSITE"
            q1_type = "PRIME" if wrap['q1_is_prime'] else "COMPOSITE"
            
            print(f"  m={m:3d} ({m_type:9s}), q1={q1:3d} ({q1_type:9s})")
            print(f"    Division: {p1} = {q1}×{m} + {r1}")
            
            if wrap['q1_is_twin']:
                q1_partner = q1+2 if (q1, q1+2) in twin_pairs_set else q1-2
                print(f"    *** q1={q1} is TWIN with {q1_partner} → LEVEL 3 POSSIBLE ***")
                level2_count += 1
                
                level2_chains.append({
                    'level': 2,
                    'source_pair': f"({p1}, {p2})",
                    'terminal_p1': p1,
                    'terminal_p2': p2,
                    'extended_m': m,
                    'extended_q1': q1,
                    'm_type': m_type,
                    'q1_type': q1_type,
                    'm_is_twin': wrap['m_is_twin'],
                    'q1_is_twin': wrap['q1_is_twin'],
                    'q1_partner': q1_partner,
                    'original_sources': ', '.join(set(sources))
                })

print(f"\n{'='*120}")
print(f"LEVEL 2 SUMMARY: Found {level2_count} chains where q1 is a twin prime")
print(f"{'='*120}\n")

# Level 3 check
if level2_chains:
    print("\n" + "="*120)
    print("LEVEL 3: CHECKING IF LEVEL 2 TWIN Q1 VALUES RECURSE FURTHER")
    print("="*120)
    
    unique_level2_twins = set()
    for chain in level2_chains:
        if chain['q1_is_twin']:
            q1 = chain['extended_q1']
            q1_partner = chain['q1_partner']
            pair = tuple(sorted([q1, q1_partner]))
            unique_level2_twins.add(pair)
    
    print(f"\nChecking {len(unique_level2_twins)} unique twin pairs from Level 2...\n")
    
    level3_count = 0
    for q1_pair in sorted(unique_level2_twins):
        p1, p2 = q1_pair
        
        wraps = check_wrap_with_moduli(p1, p2, composite_moduli, twin_pairs_set)
        
        if wraps:
            print(f"\nLevel 3: ({p1}, {p2}):")
            print("-"*120)
            
            for wrap in wraps:
                m = wrap['m']
                q1 = wrap['q1']
                r1 = wrap['r1']
                
                m_type = "PRIME" if wrap['m_is_prime'] else "COMPOSITE"
                q1_type = "PRIME" if wrap['q1_is_prime'] else "COMPOSITE"
                
                print(f"  m={m:3d} ({m_type:9s}), q1={q1:3d} ({q1_type:9s})")
                print(f"    Division: {p1} = {q1}×{m} + {r1}")
                
                if wrap['q1_is_twin']:
                    q1_partner = q1+2 if (q1, q1+2) in twin_pairs_set else q1-2
                    print(f"    *** q1={q1} is TWIN with {q1_partner} → CONTINUES ***")
                    level3_count += 1
    
    print(f"\n{'='*120}")
    print(f"LEVEL 3 SUMMARY: Found {level3_count} chains where q1 is a twin prime")
    print(f"{'='*120}\n")

# Save all extended chains to CSV
csv_file = 'extended_composite_recursion.csv'
all_chains_combined = all_extended_chains + level2_chains

with open(csv_file, 'w', newline='', encoding='utf-8') as f:
    if all_chains_combined:
        # Get all unique fieldnames from all dictionaries
        all_fieldnames = set()
        for chain in all_chains_combined:
            all_fieldnames.update(chain.keys())
        fieldnames = sorted(all_fieldnames)
        
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction='ignore')
        writer.writeheader()
        writer.writerows(all_chains_combined)

print(f"\n{'='*120}")
print(f"FINAL SUMMARY:")
print(f"  Level 1 extended chains (terminal pairs with composite moduli): {chains_with_twin_q1}")
print(f"  Level 2 extended chains: {level2_count}")
if level2_chains:
    print(f"  Level 3 extended chains: {level3_count}")
print(f"\n  All extended chains saved to: {csv_file}")
print(f"{'='*120}")
