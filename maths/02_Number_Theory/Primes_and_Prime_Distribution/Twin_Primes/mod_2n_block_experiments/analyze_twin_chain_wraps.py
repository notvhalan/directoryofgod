#!/usr/bin/env python3
"""
analyze_twin_chain_wraps.py

When both m and q1 are twin primes, check if their twin partners (m_partner and q1_partner)
also exhibit wrap events with twin prime moduli/quotients, creating a "chain" of twin prime relationships.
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

print(f"Found {len(twin_primes)} twin prime pairs below 10,000\n")

# Store all wrap events with their properties
all_wrap_events = []

# Find all wrap events where both m and q1 are twin primes
for p1, p2 in twin_primes:
    # Test only prime moduli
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
            
            # Check if q1 is a twin prime (must be prime AND have a prime neighbor)
            q1_is_twin = sp.isprime(q1) and (sp.isprime(q1 - 2) or sp.isprime(q1 + 2))
            
            # Store all wrap events with their twin status
            m_partner = (m - 2 if sp.isprime(m - 2) else m + 2) if m_is_twin else None
            q1_partner = (q1 - 2 if sp.isprime(q1 - 2) else q1 + 2) if q1_is_twin else None
            
            all_wrap_events.append({
                'twin_pair': (p1, p2),
                'm': m,
                'm_is_twin': m_is_twin,
                'm_partner': m_partner,
                'q1': q1,
                'q1_is_twin': q1_is_twin,
                'q1_partner': q1_partner,
                'r1': r1,
                'r2': r2
            })

# Now for each double-twin case, check the partners
print("=" * 100)
print("TWIN PRIME CHAIN ANALYSIS")
print("=" * 100)
print()

chain_cases = []

for event in all_wrap_events:
    if not (event['m_is_twin'] and event['q1_is_twin']):
        continue
    
    p1, p2 = event['twin_pair']
    m = event['m']
    m_partner = event['m_partner']
    q1 = event['q1']
    q1_partner = event['q1_partner']
    
    # Now check if m_partner or q1_partner appear as twin moduli/quotients in wrap events
    # involving the same twin pair or their partners
    
    chain_info = {
        'original': event,
        'm_partner_as_m': [],
        'm_partner_as_q': [],
        'q1_partner_as_m': [],
        'q1_partner_as_q': []
    }
    
    # Check if m_partner appears as a modulus in other twin wrap events
    for other_event in all_wrap_events:
        if other_event['m'] == m_partner and other_event['m_is_twin'] and other_event['q1_is_twin']:
            chain_info['m_partner_as_m'].append(other_event)
        
        if other_event['q1'] == m_partner and other_event['m_is_twin'] and other_event['q1_is_twin']:
            chain_info['m_partner_as_q'].append(other_event)
    
    # Check if q1_partner appears as a modulus or quotient in other twin wrap events
    for other_event in all_wrap_events:
        if other_event['m'] == q1_partner and other_event['m_is_twin'] and other_event['q1_is_twin']:
            chain_info['q1_partner_as_m'].append(other_event)
        
        if other_event['q1'] == q1_partner and other_event['m_is_twin'] and other_event['q1_is_twin']:
            chain_info['q1_partner_as_q'].append(other_event)
    
    # Only store if we found connections
    if (chain_info['m_partner_as_m'] or chain_info['m_partner_as_q'] or 
        chain_info['q1_partner_as_m'] or chain_info['q1_partner_as_q']):
        chain_cases.append(chain_info)

# Display results
print(f"Found {len(chain_cases)} cases where twin partners also participate in double-twin wraps\n")

for i, chain in enumerate(chain_cases, 1):
    orig = chain['original']
    p1, p2 = orig['twin_pair']
    m = orig['m']
    m_partner = orig['m_partner']
    q1 = orig['q1']
    q1_partner = orig['q1_partner']
    
    print(f"Chain {i}:")
    print(f"  Original: Twin pair ({p1}, {p2})")
    print(f"            m={m} (twin with {m_partner}), q1={q1} (twin with {q1_partner})")
    print(f"            Division: {p1} = {q1}×{m} + {orig['r1']}")
    print()
    
    if chain['m_partner_as_m']:
        print(f"  → m_partner={m_partner} also appears as MODULUS in {len(chain['m_partner_as_m'])} double-twin wrap(s):")
        for event in chain['m_partner_as_m']:
            ep1, ep2 = event['twin_pair']
            print(f"      ({ep1}, {ep2}): m={event['m']}, q1={event['q1']} (twin with {event['q1_partner']})")
        print()
    
    if chain['m_partner_as_q']:
        print(f"  → m_partner={m_partner} also appears as QUOTIENT in {len(chain['m_partner_as_q'])} double-twin wrap(s):")
        for event in chain['m_partner_as_q']:
            ep1, ep2 = event['twin_pair']
            print(f"      ({ep1}, {ep2}): m={event['m']} (twin with {event['m_partner']}), q1={event['q1']}")
        print()
    
    if chain['q1_partner_as_m']:
        print(f"  → q1_partner={q1_partner} also appears as MODULUS in {len(chain['q1_partner_as_m'])} double-twin wrap(s):")
        for event in chain['q1_partner_as_m']:
            ep1, ep2 = event['twin_pair']
            print(f"      ({ep1}, {ep2}): m={event['m']}, q1={event['q1']} (twin with {event['q1_partner']})")
        print()
    
    if chain['q1_partner_as_q']:
        print(f"  → q1_partner={q1_partner} also appears as QUOTIENT in {len(chain['q1_partner_as_q'])} double-twin wrap(s):")
        for event in chain['q1_partner_as_q']:
            ep1, ep2 = event['twin_pair']
            print(f"      ({ep1}, {ep2}): m={event['m']} (twin with {event['m_partner']}), q1={event['q1']}")
        print()
    
    print("-" * 100)
    print()

# Statistics on chain connectivity
print("=" * 100)
print("CHAIN CONNECTIVITY STATISTICS")
print("=" * 100)

total_m_partner_as_m = sum(len(c['m_partner_as_m']) for c in chain_cases)
total_m_partner_as_q = sum(len(c['m_partner_as_q']) for c in chain_cases)
total_q1_partner_as_m = sum(len(c['q1_partner_as_m']) for c in chain_cases)
total_q1_partner_as_q = sum(len(c['q1_partner_as_q']) for c in chain_cases)

print(f"Total cases with chain connections: {len(chain_cases)}")
print(f"m_partner appears as modulus: {total_m_partner_as_m} connections")
print(f"m_partner appears as quotient: {total_m_partner_as_q} connections")
print(f"q1_partner appears as modulus: {total_q1_partner_as_m} connections")
print(f"q1_partner appears as quotient: {total_q1_partner_as_q} connections")
print(f"Total chain connections: {total_m_partner_as_m + total_m_partner_as_q + total_q1_partner_as_m + total_q1_partner_as_q}")

# Find the most connected twin primes
twin_connection_count = defaultdict(int)
for chain in chain_cases:
    orig = chain['original']
    m_partner = orig['m_partner']
    q1_partner = orig['q1_partner']
    
    count = (len(chain['m_partner_as_m']) + len(chain['m_partner_as_q']) + 
             len(chain['q1_partner_as_m']) + len(chain['q1_partner_as_q']))
    
    twin_connection_count[(orig['m'], m_partner)] += count
    twin_connection_count[(orig['q1'], q1_partner)] += count

print("\nMost connected twin prime pairs:")
for twin_pair, count in sorted(twin_connection_count.items(), key=lambda x: x[1], reverse=True)[:10]:
    print(f"  {twin_pair}: {count} chain connections")

# Save chain data to CSV
csv_filename = 'twin_prime_chain_wraps.csv'
with open(csv_filename, 'w', newline='') as csvfile:
    fieldnames = ['chain_id', 'p1', 'p2', 'm', 'm_partner', 'q1', 'q1_partner', 
                  'm_partner_as_m_count', 'm_partner_as_q_count', 
                  'q1_partner_as_m_count', 'q1_partner_as_q_count']
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    
    for i, chain in enumerate(chain_cases, 1):
        orig = chain['original']
        writer.writerow({
            'chain_id': i,
            'p1': orig['twin_pair'][0],
            'p2': orig['twin_pair'][1],
            'm': orig['m'],
            'm_partner': orig['m_partner'],
            'q1': orig['q1'],
            'q1_partner': orig['q1_partner'],
            'm_partner_as_m_count': len(chain['m_partner_as_m']),
            'm_partner_as_q_count': len(chain['m_partner_as_q']),
            'q1_partner_as_m_count': len(chain['q1_partner_as_m']),
            'q1_partner_as_q_count': len(chain['q1_partner_as_q'])
        })

print(f"\nChain data saved to {csv_filename}")
