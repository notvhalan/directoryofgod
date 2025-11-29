#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
analyze_triple_recursive_twin_chains.py

Check if any recursive twin prime wraps go even deeper - i.e., if a twin pair
that appears in a recursive wrap itself has recursive wraps, creating a
triple (or deeper) recursive structure.

Example chain:
  Level 0: (6827, 6829) -> m=569, q1=11 (both twin)
  Level 1: (569, 571) -> m=19, q1=29 (both twin) AND (11, 13) -> m=3, q1=3 (both twin)
  Level 2: Does (19, 17), (29, 31), or (3, 5) have recursive wraps?
"""

import sympy as sp
from collections import defaultdict
import csv

def primes_up_to(n):
    """Generate all primes up to n using sympy."""
    return list(sp.primerange(2, n+1))

# Generate primes and twin primes
primes = primes_up_to(100000)
prime_set = set(primes)

twin_primes = [(p, p+2) for p in primes if (p+2) in prime_set]
twin_pair_set = set(twin_primes)

print(f"Found {len(twin_primes)} twin prime pairs below 100,000\n")

# Build comprehensive dictionary of ALL wrap events
all_wrap_events = defaultdict(list)

for p1, p2 in twin_primes:
    for m in primes:
        if m > p1:
            break
        
        r1 = p1 % m
        r2 = p2 % m
        
        if r1 + 2 != r2:
            q1 = p1 // m
            q2 = p2 // m
            
            m_is_twin = sp.isprime(m - 2) or sp.isprime(m + 2)
            m_partner = (m - 2 if sp.isprime(m - 2) else m + 2) if m_is_twin else None
            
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
            
            all_wrap_events[(p1, p2)].append(event)

def get_double_twin_wraps(twin_pair):
    """Get all double-twin wraps for a given twin pair."""
    if twin_pair not in all_wrap_events:
        return []
    
    result = []
    for event in all_wrap_events[twin_pair]:
        if event['m_is_twin'] and event['q1_is_twin']:
            result.append(event)
    return result

def get_recursive_pairs(event):
    """Get the twin pairs that appear in a double-twin event."""
    pairs = []
    
    m = event['m']
    m_partner = event['m_partner']
    m_pair = tuple(sorted([m, m_partner]))
    if m_pair in twin_pair_set:
        pairs.append(('m_pair', m_pair))
    
    q1 = event['q1']
    q1_partner = event['q1_partner']
    q1_pair = tuple(sorted([q1, q1_partner]))
    if q1_pair in twin_pair_set:
        pairs.append(('q1_pair', q1_pair))
    
    return pairs

# Find all double-twin wraps (Level 0)
level0_wraps = []
for twin_pair, events in all_wrap_events.items():
    for event in events:
        if event['m_is_twin'] and event['q1_is_twin']:
            level0_wraps.append(event)

print(f"Level 0: {len(level0_wraps)} double-twin wraps\n")

# Recursive function to find chains of any depth
def find_recursive_chain(event, current_pair, depth=0, chain=None, max_depth=10):
    """
    Recursively find chains to arbitrary depth.
    Returns list of chains where each chain is a list of levels.
    """
    if chain is None:
        chain = []
    
    if depth >= max_depth:
        return [chain]
    
    # Get recursive pairs from current event
    recursive_pairs = get_recursive_pairs(event)
    
    if not recursive_pairs:
        return [chain] if chain else []
    
    all_chains = []
    
    for pair_type, next_pair in recursive_pairs:
        # Get double-twin wraps for this pair
        next_wraps = get_double_twin_wraps(next_pair)
        
        if next_wraps:
            # For each wrap at this level, recurse further
            for next_event in next_wraps:
                level_info = {
                    'depth': depth + 1,
                    'pair': next_pair,
                    'event': next_event,
                    'recursive_type': pair_type
                }
                
                # Recurse to find deeper levels
                deeper_chains = find_recursive_chain(
                    next_event, 
                    next_pair, 
                    depth + 1, 
                    chain + [level_info],
                    max_depth
                )
                all_chains.extend(deeper_chains)
    
    return all_chains if all_chains else ([chain] if chain else [])

# Find all chains starting from level 0
print("Finding all recursive chains...")
all_chains = []

for level0_event in level0_wraps:
    level0_pair = level0_event['twin_pair']
    
    # Start the recursion
    chains = find_recursive_chain(level0_event, level0_pair, depth=0, chain=[], max_depth=10)
    
    for chain in chains:
        if chain:  # Only include non-empty chains (depth >= 1)
            all_chains.append({
                'level0_pair': level0_pair,
                'level0_event': level0_event,
                'chain': chain,
                'max_depth': len(chain)
            })

print(f"Found {len(all_chains)} recursive chains\n")

# Write all chains to CSV
csv_filename = 'all_recursive_twin_chains.csv'
with open(csv_filename, 'w', newline='', encoding='utf-8') as csvfile:
    writer = csv.writer(csvfile)
    
    # Header
    writer.writerow([
        'Chain_ID', 'Max_Depth', 'Level0_Pair', 'Level0_m', 'Level0_m_partner', 
        'Level0_q1', 'Level0_q1_partner', 'Level0_r1',
        'Recursive_Path', 'Final_Pair', 'Final_m', 'Final_q1'
    ])
    
    # Write each chain
    for chain_id, chain_data in enumerate(all_chains, 1):
        level0_pair = chain_data['level0_pair']
        level0_event = chain_data['level0_event']
        chain = chain_data['chain']
        max_depth = chain_data['max_depth']
        
        # Build recursive path
        path_parts = [f"L0:{level0_pair}"]
        for level in chain:
            path_parts.append(f"L{level['depth']}:{level['pair']}")
        recursive_path = " -> ".join(path_parts)
        
        # Get final level info
        if chain:
            final_level = chain[-1]
            final_pair = final_level['pair']
            final_event = final_level['event']
            final_m = final_event['m']
            final_q1 = final_event['q1']
        else:
            final_pair = level0_pair
            final_m = level0_event['m']
            final_q1 = level0_event['q1']
        
        writer.writerow([
            chain_id,
            max_depth,
            str(level0_pair),
            level0_event['m'],
            level0_event['m_partner'],
            level0_event['q1'],
            level0_event['q1_partner'],
            level0_event['r1'],
            recursive_path,
            str(final_pair),
            final_m,
            final_q1
        ])

print(f"All chains written to {csv_filename}\n")

# Display only chains with depth >= 4 in terminal
depth_4_plus = [c for c in all_chains if c['max_depth'] >= 4]

print("=" * 120)
print(f"RECURSIVE CHAINS WITH DEPTH >= 4 (Found {len(depth_4_plus)} chains)")
print("=" * 120)
print()

if depth_4_plus:
    for chain_data in depth_4_plus:
        level0_pair = chain_data['level0_pair']
        level0_event = chain_data['level0_event']
        chain = chain_data['chain']
        max_depth = chain_data['max_depth']
        
        print(f"Recursion Depth: {max_depth}")
        print(f"  Level 0: Twin pair {level0_pair}")
        print(f"           m={level0_event['m']} (twin with {level0_event['m_partner']}), " +
              f"q1={level0_event['q1']} (twin with {level0_event['q1_partner']})")
        print(f"           Division: {level0_pair[0]} = {level0_event['q1']}x{level0_event['m']} + {level0_event['r1']}")
        print()
        
        for level in chain:
            depth = level['depth']
            pair = level['pair']
            event = level['event']
            rec_type = level['recursive_type']
            
            indent = "  " * (depth + 1)
            print(f"{indent}-> Level {depth}: {rec_type} -> Twin pair {pair}")
            print(f"{indent}   m={event['m']} (twin with {event['m_partner']}), " +
                  f"q1={event['q1']} (twin with {event['q1_partner']})")
            print(f"{indent}   Division: {pair[0]} = {event['q1']}x{event['m']} + {event['r1']}")
            print()
        
        print("-" * 120)
        print()
else:
    print("No chains with depth >= 4 found.")

# Statistics
print()
print("=" * 120)
print("STATISTICS FOR ALL CHAINS")
print("=" * 120)

depth_distribution = defaultdict(int)
for chain_data in all_chains:
    depth_distribution[chain_data['max_depth']] += 1

print("\nDepth distribution:")
for depth in sorted(depth_distribution.keys()):
    count = depth_distribution[depth]
    print(f"  Depth {depth}: {count} chains")

print("\nAnalysis complete!")

    
    for i, chain in enumerate(triple_chains, 1):
        level0 = chain['level0']
        level1 = chain['level1']
        level2 = chain['level2']
        
        print(f"Triple Chain {i}:")
        print()
        
        # Level 0
        p0_1, p0_2 = level0['pair']
        e0 = level0['event']
        print(f"  Level 0: Twin pair ({p0_1}, {p0_2})")
        print(f"           m={e0['m']} (twin with {e0['m_partner']}), q1={e0['q1']} (twin with {e0['q1_partner']})")
        print(f"           Division: {p0_1} = {e0['q1']}x{e0['m']} + {e0['r1']}")
        print()
        
        # Level 1
        p1_1, p1_2 = level1['pair']
        e1 = level1['event']
        print(f"  -> Level 1: {level0['recursive_type']} -> Twin pair ({p1_1}, {p1_2})")
        print(f"             m={e1['m']} (twin with {e1['m_partner']}), q1={e1['q1']} (twin with {e1['q1_partner']})")
        print(f"             Division: {p1_1} = {e1['q1']}x{e1['m']} + {e1['r1']}")
        print()
        
        # Level 2
        p2_1, p2_2 = level2['pair']
        print(f"  -> -> Level 2: {level1['recursive_type']} -> Twin pair ({p2_1}, {p2_2})")
        print(f"               Has {len(level2['wraps'])} double-twin wrap(s):")
        for wrap in level2['wraps']:
            print(f"                 m={wrap['m']} (twin with {wrap['m_partner']}), " +
                  f"q1={wrap['q1']} (twin with {wrap['q1_partner']})")
            print(f"                 Division: {p2_1} = {wrap['q1']}x{wrap['m']} + {wrap['r1']}")
        print()
        print("-" * 120)
        print()

# Statistics
print("=" * 120)
print("STATISTICS")
print("=" * 120)

if triple_chains:
    # Count unique pairs at each level
    level0_pairs = set(c['level0']['pair'] for c in triple_chains)
    level1_pairs = set(c['level1']['pair'] for c in triple_chains)
    level2_pairs = set(c['level2']['pair'] for c in triple_chains)
    
    print(f"Unique twin pairs at Level 0: {len(level0_pairs)}")
    print(f"Unique twin pairs at Level 1: {len(level1_pairs)}")
    print(f"Unique twin pairs at Level 2: {len(level2_pairs)}")
    print()
    
    print("Level 2 twin pairs (most deeply recursive):")
    for pair in sorted(level2_pairs):
        count = sum(1 for c in triple_chains if c['level2']['pair'] == pair)
        wraps = [c for c in triple_chains if c['level2']['pair'] == pair][0]['level2']['wraps']
        print(f"  {pair}: appears in {count} triple chain(s), has {len(wraps)} double-twin wrap(s)")
    print()
    
    print("Level 0 twin pairs generating triple chains:")
    for pair in sorted(level0_pairs):
        count = sum(1 for c in triple_chains if c['level0']['pair'] == pair)
        print(f"  {pair}: generates {count} triple chain(s)")
    
    # Check for quadruple recursion
    print("\n" + "=" * 120)
    print("CHECKING FOR QUADRUPLE RECURSION...")
    print("=" * 120)
    print()
    
    quadruple_found = False
    for chain in triple_chains:
        level2_pair = chain['level2']['pair']
        level2_wraps = chain['level2']['wraps']
        
        for level2_event in level2_wraps:
            level2_recursive_pairs = get_recursive_pairs(level2_event)
            
            for pair_type3, level3_pair in level2_recursive_pairs:
                level3_wraps = get_double_twin_wraps(level3_pair)
                
                if level3_wraps:
                    quadruple_found = True
                    print(f"QUADRUPLE RECURSION FOUND!")
                    print(f"  Level 2 pair: {level2_pair}")
                    print(f"  Level 3 pair ({pair_type3}): {level3_pair}")
                    print(f"  Level 3 has {len(level3_wraps)} double-twin wrap(s)")
                    print()
    
    if not quadruple_found:
        print("No quadruple recursion found.")

print("\nAnalysis complete!")
