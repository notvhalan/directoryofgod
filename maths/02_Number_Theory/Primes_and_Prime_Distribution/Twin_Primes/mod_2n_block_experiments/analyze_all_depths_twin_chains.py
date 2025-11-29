#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
analyze_all_depths_twin_chains.py

Find recursive twin prime wrap chains to arbitrary depth.
Includes triplet analysis for terminal twins.
Writes all chains to CSV, displays only depth >= 4 in terminal.
"""

import sympy as sp
from collections import defaultdict
import csv

def primes_up_to(n):
    """Generate all primes up to n using sympy."""
    return list(sp.primerange(2, n+1))

def is_in_triplet_123(p):
    """Check if p is in triplet (1,2,3)"""
    return p in [1, 2, 3]

def is_in_triplet_357(p):
    """Check if p is in triplet (3,5,7)"""
    return p in [3, 5, 7]

def check_terminal_triplet_extension(twin_pair):
    """
    For terminal twin pairs, check extensions with prime moduli {2,3,5}
    and track triplet involvement
    """
    p1, p2 = twin_pair
    prime_moduli = [2, 3, 5]
    extensions = []
    
    for m in prime_moduli:
        r1 = p1 % m
        r2 = p2 % m
        
        # Check for wrap event
        if r1 + 2 != r2:
            q1 = p1 // m
            
            # Check if m and q1 are prime
            m_is_prime = sp.isprime(m)
            q1_is_prime = sp.isprime(q1)
            
            # Check if m and q1 are twin primes
            m_is_twin = sp.isprime(m) and (sp.isprime(m - 2) or sp.isprime(m + 2))
            q1_is_twin = sp.isprime(q1) and (sp.isprime(q1 - 2) or sp.isprime(q1 + 2))
            
            # Get partners
            m_partner = (m - 2 if sp.isprime(m - 2) else m + 2) if m_is_twin else None
            q1_partner = (q1 - 2 if sp.isprime(q1 - 2) else q1 + 2) if q1_is_twin else None
            
            # Check triplet membership
            m_in_123 = is_in_triplet_123(m)
            m_in_357 = is_in_triplet_357(m)
            q1_in_123 = is_in_triplet_123(q1)
            q1_in_357 = is_in_triplet_357(q1)
            
            extensions.append({
                'm': m,
                'q1': q1,
                'r1': r1,
                'r2': r2,
                'm_is_prime': m_is_prime,
                'q1_is_prime': q1_is_prime,
                'm_is_twin': m_is_twin,
                'q1_is_twin': q1_is_twin,
                'm_partner': m_partner,
                'q1_partner': q1_partner,
                'm_in_triplet_123': m_in_123,
                'm_in_triplet_357': m_in_357,
                'q1_in_triplet_123': q1_in_123,
                'q1_in_triplet_357': q1_in_357
            })
    
    return extensions

# Generate primes and twin primes
MAX_PRIME = 100000
primes = primes_up_to(MAX_PRIME)
prime_set = set(primes)

twin_primes = [(p, p+2) for p in primes if (p+2) in prime_set]
twin_pair_set = set(twin_primes)

print(f"Found {len(twin_primes)} twin prime pairs below {MAX_PRIME:,}\n")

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
    if m_partner:
        m_pair = tuple(sorted([m, m_partner]))
        if m_pair in twin_pair_set:
            pairs.append(('m_pair', m_pair))
    
    q1 = event['q1']
    q1_partner = event['q1_partner']
    if q1_partner:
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
def find_recursive_chain(event, depth=0, chain=None, max_depth=10):
    """
    Recursively find chains to arbitrary depth.
    A chain advances to the next level only when we find twin pairs (from m or q1)
    that themselves have double-twin wraps (both m AND q1 are twin primes).
    Returns list of chains where each chain is a list of levels.
    """
    if chain is None:
        chain = []
    
    if depth >= max_depth:
        return [chain] if chain else []
    
    # Get recursive pairs from current event (m_pair and/or q1_pair)
    recursive_pairs = get_recursive_pairs(event)
    
    if not recursive_pairs:
        return [chain] if chain else []
    
    all_chains = []
    
    for pair_type, next_pair in recursive_pairs:
        # Get DOUBLE-TWIN wraps for this pair (must have BOTH m and q1 as twin primes)
        next_wraps = get_double_twin_wraps(next_pair)
        
        if next_wraps:
            # For each double-twin wrap at this level, recurse further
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
    chains = find_recursive_chain(level0_event, depth=0, chain=[], max_depth=10)
    
    for chain in chains:
        if chain:  # Only include non-empty chains (depth >= 1)
            all_chains.append({
                'level0_pair': level0_pair,
                'level0_event': level0_event,
                'chain': chain,
                'max_depth': len(chain)
            })

print(f"Found {len(all_chains)} recursive chains\n")

# Identify terminal pairs (depth >= 3) for triplet analysis
terminal_pairs_for_analysis = set()
for chain_data in all_chains:
    if chain_data['max_depth'] >= 3:
        chain = chain_data['chain']
        if chain:
            final_level = chain[-1]
            final_pair = final_level['pair']
            terminal_pairs_for_analysis.add(final_pair)

# Analyze terminal pairs with triplet extensions
print(f"Analyzing {len(terminal_pairs_for_analysis)} terminal pairs for triplet extensions...")
terminal_triplet_data = {}
for terminal_pair in terminal_pairs_for_analysis:
    extensions = check_terminal_triplet_extension(terminal_pair)
    if extensions:
        terminal_triplet_data[terminal_pair] = extensions

print(f"Found triplet extensions for {len(terminal_triplet_data)} terminal pairs\n")

# Write all chains to CSV with triplet information
csv_filename = 'all_recursive_twin_chains_with_triplets.csv'
with open(csv_filename, 'w', newline='', encoding='utf-8') as csvfile:
    writer = csv.writer(csvfile)
    
    # Header
    writer.writerow([
        'Chain_ID', 'Max_Depth', 'Level0_Pair', 'Level0_m', 'Level0_m_partner', 
        'Level0_q1', 'Level0_q1_partner', 'Level0_r1',
        'All_m_Values', 'All_q1_Values',
        'Recursive_Path', 'Final_Pair', 'Final_m', 'Final_q1',
        'Terminal_Triplet_Extensions', 'Terminal_m_Values', 'Terminal_q1_Values',
        'Terminal_m_in_123', 'Terminal_m_in_357', 'Terminal_q1_in_123', 'Terminal_q1_in_357',
        'Terminal_Both_Triplets'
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
        
        # Collect all m and q1 values throughout the chain
        all_m_values = [level0_event['m']]
        all_q1_values = [level0_event['q1']]
        
        for level in chain:
            all_m_values.append(level['event']['m'])
            all_q1_values.append(level['event']['q1'])
        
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
        
        # Get triplet extension info for terminal pair
        triplet_ext_count = 0
        terminal_m_values = []
        terminal_q1_values = []
        m_in_123_list = []
        m_in_357_list = []
        q1_in_123_list = []
        q1_in_357_list = []
        both_triplets_count = 0
        
        if final_pair in terminal_triplet_data:
            extensions = terminal_triplet_data[final_pair]
            triplet_ext_count = len(extensions)
            
            for ext in extensions:
                terminal_m_values.append(ext['m'])
                terminal_q1_values.append(ext['q1'])
                
                if ext['m_in_triplet_123']:
                    m_in_123_list.append(ext['m'])
                if ext['m_in_triplet_357']:
                    m_in_357_list.append(ext['m'])
                if ext['q1_in_triplet_123']:
                    q1_in_123_list.append(ext['q1'])
                if ext['q1_in_triplet_357']:
                    q1_in_357_list.append(ext['q1'])
                
                # Count cases where both m and q1 are in triplets
                if (ext['m_in_triplet_123'] or ext['m_in_triplet_357']) and \
                   (ext['q1_in_triplet_123'] or ext['q1_in_triplet_357']):
                    both_triplets_count += 1
        
        # Format triplet info for CSV
        terminal_m_str = ','.join(map(str, terminal_m_values)) if terminal_m_values else ''
        terminal_q1_str = ','.join(map(str, terminal_q1_values)) if terminal_q1_values else ''
        m_in_123_str = ','.join(map(str, m_in_123_list)) if m_in_123_list else ''
        m_in_357_str = ','.join(map(str, m_in_357_list)) if m_in_357_list else ''
        q1_in_123_str = ','.join(map(str, q1_in_123_list)) if q1_in_123_list else ''
        q1_in_357_str = ','.join(map(str, q1_in_357_list)) if q1_in_357_list else ''
        
        # Format all m and q1 values
        all_m_str = ','.join(map(str, all_m_values))
        all_q1_str = ','.join(map(str, all_q1_values))
        
        writer.writerow([
            chain_id,
            max_depth,
            str(level0_pair),
            level0_event['m'],
            level0_event['m_partner'],
            level0_event['q1'],
            level0_event['q1_partner'],
            level0_event['r1'],
            all_m_str,
            all_q1_str,
            recursive_path,
            str(final_pair),
            final_m,
            final_q1,
            triplet_ext_count,
            terminal_m_str,
            terminal_q1_str,
            m_in_123_str,
            m_in_357_str,
            q1_in_123_str,
            q1_in_357_str,
            both_triplets_count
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
        
        # Show triplet extensions for terminal pair
        if chain:
            final_pair = chain[-1]['pair']
            if final_pair in terminal_triplet_data:
                extensions = terminal_triplet_data[final_pair]
                print(f"  TERMINAL PAIR {final_pair} - TRIPLET EXTENSIONS (prime moduli {{2,3,5}}):")
                for ext in extensions:
                    triplets = []
                    if ext['m_in_triplet_123']:
                        triplets.append(f"m={ext['m']} in (1,2,3)")
                    if ext['m_in_triplet_357']:
                        triplets.append(f"m={ext['m']} in (3,5,7)")
                    if ext['q1_in_triplet_123']:
                        triplets.append(f"q1={ext['q1']} in (1,2,3)")
                    if ext['q1_in_triplet_357']:
                        triplets.append(f"q1={ext['q1']} in (3,5,7)")
                    
                    triplet_str = ", ".join(triplets) if triplets else "No triplets"
                    twin_str = " [TWIN, can recurse]" if ext['q1_is_twin'] else ""
                    print(f"    m={ext['m']} -> q1={ext['q1']}{twin_str} | {triplet_str}")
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

print(f"\nAnalysis complete! CSV file: {csv_filename}")
