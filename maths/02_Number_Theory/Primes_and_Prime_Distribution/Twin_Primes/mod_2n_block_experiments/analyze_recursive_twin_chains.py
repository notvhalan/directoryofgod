#!/usr/bin/env python3
"""
analyze_recursive_twin_chains.py

For each double-twin wrap event (where both m and q1 are twin primes),
recursively check if m and q1 themselves participate in wrap events as twin pairs,
and if so, whether those wrap events also have twin prime moduli/quotients.

Example: (6827, 6829) has m=569 (twin with 571), q1=11 (twin with 13)
         → Check if (569, 571) has wrap events with twin m and q1
         → Check if (11, 13) has wrap events with twin m and q1
"""

import sympy as sp
import csv
from collections import defaultdict

def primes_up_to(n):
    """Generate all primes up to n using sympy."""
    return list(sp.primerange(2, n+1))

# Generate primes and twin primes
primes = primes_up_to(10000)
prime_set = set(primes)

twin_primes = [(p, p+2) for p in primes if (p+2) in prime_set]
twin_pair_set = set(twin_primes)

print(f"Found {len(twin_primes)} twin prime pairs below 10,000\n")

# Build a comprehensive dictionary of ALL wrap events with their properties
all_wrap_events = defaultdict(list)

for p1, p2 in twin_primes:
    for m in primes:
        if m > p1:
            break
        
        r1 = p1 % m
        r2 = p2 % m
        
        # Check for wrap event
        if r1 + 2 != r2:
            q1 = p1 // m
            q2 = p2 // m
            
            # Check if m is a twin prime
            m_is_twin = sp.isprime(m - 2) or sp.isprime(m + 2)
            m_partner = (m - 2 if sp.isprime(m - 2) else m + 2) if m_is_twin else None
            
            # Check if q1 is a twin prime (must be prime AND have a prime neighbor)
            q1_is_twin = sp.isprime(q1) and (sp.isprime(q1 - 2) or sp.isprime(q1 + 2))
            q1_partner = (q1 - 2 if sp.isprime(q1 - 2) else q1 + 2) if q1_is_twin else None
            
            event = {
                'twin_pair': (p1, p2),
                'm': m,
                'm_is_twin': m_is_twin,
                'm_partner': m_partner,
                'q1': q1,
                'q1_is_twin': q1_is_twin,
                'q1_partner': q1_partner,
                'r1': r1,
                'r2': r2
            }
            
            # Index by twin pair
            all_wrap_events[(p1, p2)].append(event)

# Find all double-twin cases (both m and q1 are twin primes)
double_twin_cases = []
for twin_pair, events in all_wrap_events.items():
    for event in events:
        if event['m_is_twin'] and event['q1_is_twin']:
            double_twin_cases.append(event)

print(f"Found {len(double_twin_cases)} double-twin wrap events\n")
print("=" * 120)
print("RECURSIVE TWIN CHAIN ANALYSIS")
print("=" * 120)
print()

# For each double-twin case, check if m and q1 themselves form twin pairs that have wrap events
recursive_chains = []

for i, case in enumerate(double_twin_cases, 1):
    p1, p2 = case['twin_pair']
    m = case['m']
    m_partner = case['m_partner']
    q1 = case['q1']
    q1_partner = case['q1_partner']
    
    chain_info = {
        'case_num': i,
        'original_pair': (p1, p2),
        'original_m': m,
        'original_m_partner': m_partner,
        'original_q1': q1,
        'original_q1_partner': q1_partner,
        'original_r1': case['r1'],
        'original_r2': case['r2'],
        'm_pair_wraps': [],
        'q1_pair_wraps': []
    }
    
    # Check if (m, m_partner) forms a twin pair and has wrap events
    m_twin_pair = tuple(sorted([m, m_partner]))
    if m_twin_pair in twin_pair_set and m_twin_pair in all_wrap_events:
        # Get wrap events for this twin pair
        for wrap in all_wrap_events[m_twin_pair]:
            # Check if this wrap also has twin m and q1
            if wrap['m_is_twin'] and wrap['q1_is_twin']:
                chain_info['m_pair_wraps'].append(wrap)
    
    # Check if (q1, q1_partner) forms a twin pair and has wrap events
    q1_twin_pair = tuple(sorted([q1, q1_partner]))
    if q1_twin_pair in twin_pair_set and q1_twin_pair in all_wrap_events:
        # Get wrap events for this twin pair
        for wrap in all_wrap_events[q1_twin_pair]:
            # Check if this wrap also has twin m and q1
            if wrap['m_is_twin'] and wrap['q1_is_twin']:
                chain_info['q1_pair_wraps'].append(wrap)
    
    # Only store if we found recursive chains
    if chain_info['m_pair_wraps'] or chain_info['q1_pair_wraps']:
        recursive_chains.append(chain_info)

# Display results
print(f"Found {len(recursive_chains)} cases with recursive twin chains\n")

for chain in recursive_chains:
    p1, p2 = chain['original_pair']
    m = chain['original_m']
    m_partner = chain['original_m_partner']
    q1 = chain['original_q1']
    q1_partner = chain['original_q1_partner']
    
    print(f"Case {chain['case_num']}:")
    print(f"  Original: Twin pair ({p1}, {p2})")
    print(f"            m={m} (twin with {m_partner}), q1={q1} (twin with {q1_partner})")
    print(f"            Division: {p1} = {q1}×{m} + {chain['original_r1']}")
    print(f"                      {p2} = {q1+1}×{m} + {chain['original_r2']}")
    print()
    
    if chain['m_pair_wraps']:
        print(f"  ↳ Modulus pair ({m}, {m_partner}) has {len(chain['m_pair_wraps'])} double-twin wrap(s):")
        for wrap in chain['m_pair_wraps']:
            wp1, wp2 = wrap['twin_pair']
            print(f"      ({wp1}, {wp2}): m={wrap['m']} (twin with {wrap['m_partner']}), " +
                  f"q1={wrap['q1']} (twin with {wrap['q1_partner']})")
            print(f"                  Division: {wp1} = {wrap['q1']}×{wrap['m']} + {wrap['r1']}")
        print()
    
    if chain['q1_pair_wraps']:
        print(f"  ↳ Quotient pair ({q1}, {q1_partner}) has {len(chain['q1_pair_wraps'])} double-twin wrap(s):")
        for wrap in chain['q1_pair_wraps']:
            wp1, wp2 = wrap['twin_pair']
            print(f"      ({wp1}, {wp2}): m={wrap['m']} (twin with {wrap['m_partner']}), " +
                  f"q1={wrap['q1']} (twin with {wrap['q1_partner']})")
            print(f"                  Division: {wp1} = {wrap['q1']}×{wrap['m']} + {wrap['r1']}")
        print()
    
    print("-" * 120)
    print()

# Statistics
print("=" * 120)
print("RECURSIVE CHAIN STATISTICS")
print("=" * 120)

total_m_wraps = sum(len(c['m_pair_wraps']) for c in recursive_chains)
total_q1_wraps = sum(len(c['q1_pair_wraps']) for c in recursive_chains)

print(f"Total cases with recursive connections: {len(recursive_chains)}")
print(f"Cases where m forms twin pair with wraps: {sum(1 for c in recursive_chains if c['m_pair_wraps'])}")
print(f"Cases where q1 forms twin pair with wraps: {sum(1 for c in recursive_chains if c['q1_pair_wraps'])}")
print(f"Total m-pair double-twin wraps: {total_m_wraps}")
print(f"Total q1-pair double-twin wraps: {total_q1_wraps}")
print(f"Total recursive double-twin wraps: {total_m_wraps + total_q1_wraps}")

# Find cases with both m and q1 having recursive wraps
both_recursive = [c for c in recursive_chains if c['m_pair_wraps'] and c['q1_pair_wraps']]
print(f"\nCases where BOTH m and q1 pairs have double-twin wraps: {len(both_recursive)}")

if both_recursive:
    print("\nThese highly connected cases:")
    for c in both_recursive:
        p1, p2 = c['original_pair']
        print(f"  ({p1}, {p2}): m={c['original_m']} (twin with {c['original_m_partner']}, " +
              f"{len(c['m_pair_wraps'])} wraps), " +
              f"q1={c['original_q1']} (twin with {c['original_q1_partner']}, {len(c['q1_pair_wraps'])} wraps)")

# Find the most recursively connected twin pairs
twin_pair_depth = defaultdict(lambda: {'as_m': 0, 'as_q1': 0})

for chain in recursive_chains:
    m_pair = tuple(sorted([chain['original_m'], chain['original_m_partner']]))
    q1_pair = tuple(sorted([chain['original_q1'], chain['original_q1_partner']]))
    
    if chain['m_pair_wraps']:
        twin_pair_depth[m_pair]['as_m'] += len(chain['m_pair_wraps'])
    if chain['q1_pair_wraps']:
        twin_pair_depth[q1_pair]['as_q1'] += len(chain['q1_pair_wraps'])

print("\nMost recursively connected twin pairs (appear as twin pairs themselves with double-twin wraps):")
sorted_pairs = sorted(twin_pair_depth.items(), 
                     key=lambda x: x[1]['as_m'] + x[1]['as_q1'], 
                     reverse=True)[:15]

for pair, counts in sorted_pairs:
    total = counts['as_m'] + counts['as_q1']
    print(f"  {pair}: {total} recursive wraps (as modulus pair: {counts['as_m']}, as quotient pair: {counts['as_q1']})")

# Save to CSV
csv_filename = 'recursive_twin_chains.csv'
with open(csv_filename, 'w', newline='') as csvfile:
    fieldnames = ['case_num', 'original_p1', 'original_p2', 'original_m', 'original_m_partner',
                  'original_q1', 'original_q1_partner', 'm_pair_wrap_count', 'q1_pair_wrap_count',
                  'm_pair_is_twin', 'q1_pair_is_twin']
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    
    for chain in recursive_chains:
        p1, p2 = chain['original_pair']
        m_pair = tuple(sorted([chain['original_m'], chain['original_m_partner']]))
        q1_pair = tuple(sorted([chain['original_q1'], chain['original_q1_partner']]))
        
        writer.writerow({
            'case_num': chain['case_num'],
            'original_p1': p1,
            'original_p2': p2,
            'original_m': chain['original_m'],
            'original_m_partner': chain['original_m_partner'],
            'original_q1': chain['original_q1'],
            'original_q1_partner': chain['original_q1_partner'],
            'm_pair_wrap_count': len(chain['m_pair_wraps']),
            'q1_pair_wrap_count': len(chain['q1_pair_wraps']),
            'm_pair_is_twin': m_pair in twin_pair_set,
            'q1_pair_is_twin': q1_pair in twin_pair_set
        })

print(f"\nRecursive chain data saved to {csv_filename}")

# Create detailed CSV with all recursive wraps
detailed_csv = 'recursive_twin_chains_detailed.csv'
with open(detailed_csv, 'w', newline='') as csvfile:
    fieldnames = ['original_p1', 'original_p2', 'original_m', 'original_q1',
                  'recursive_type', 'recursive_p1', 'recursive_p2', 
                  'recursive_m', 'recursive_q1']
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    
    for chain in recursive_chains:
        p1, p2 = chain['original_pair']
        
        for wrap in chain['m_pair_wraps']:
            wp1, wp2 = wrap['twin_pair']
            writer.writerow({
                'original_p1': p1,
                'original_p2': p2,
                'original_m': chain['original_m'],
                'original_q1': chain['original_q1'],
                'recursive_type': 'm_pair',
                'recursive_p1': wp1,
                'recursive_p2': wp2,
                'recursive_m': wrap['m'],
                'recursive_q1': wrap['q1']
            })
        
        for wrap in chain['q1_pair_wraps']:
            wp1, wp2 = wrap['twin_pair']
            writer.writerow({
                'original_p1': p1,
                'original_p2': p2,
                'original_m': chain['original_m'],
                'original_q1': chain['original_q1'],
                'recursive_type': 'q1_pair',
                'recursive_p1': wp1,
                'recursive_p2': wp2,
                'recursive_m': wrap['m'],
                'recursive_q1': wrap['q1']
            })

print(f"Detailed recursive wraps saved to {detailed_csv}")
