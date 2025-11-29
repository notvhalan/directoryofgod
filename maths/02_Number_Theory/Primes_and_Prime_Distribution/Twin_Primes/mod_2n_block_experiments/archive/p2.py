#!/usr/bin/env python3
"""
analyze_all_twin_prime_wraps.py

For ALL twin prime pairs up to 10,000, analyze wrap events and identify cases
where both m (modulus) and q (quotient) are twin primes.
"""

import sympy as sp
import csv
import matplotlib.pyplot as plt
import numpy as np
from collections import Counter

def primes_up_to(n):
    """Generate all primes up to n using sympy."""
    return list(sp.primerange(2, n+1))

# Generate primes and twin primes
primes = primes_up_to(10000)
prime_set = set(primes)

twin_primes = [(p, p+2) for p in primes if (p+2) in prime_set]

print(f"Found {len(twin_primes)} twin prime pairs below 10,000")
print()

# Candidate moduli = all primes <= 10000
moduli = primes_up_to(10000)

# Store all cases where both m and q are twin primes
twin_m_twin_q_cases = []

# Analyze all twin prime pairs
for p1, p2 in twin_primes:
    for m in moduli:
        if m <= 3:
            continue
        
        if p1 < m:
            continue
        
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
            
            # If both are twin primes, record this case
            if m_is_twin and q1_is_twin:
                m_twin_partner = m - 2 if sp.isprime(m - 2) else m + 2
                q1_twin_partner = q1 - 2 if sp.isprime(q1 - 2) else q1 + 2
                
                twin_m_twin_q_cases.append({
                    'twin_pair': (p1, p2),
                    'm': m,
                    'm_partner': m_twin_partner,
                    'q1': q1,
                    'q1_partner': q1_twin_partner,
                    'r1': r1,
                    'r2': r2
                })

print("=" * 80)
print(f"CASES WHERE BOTH m AND q1 ARE TWIN PRIMES: {len(twin_m_twin_q_cases)} found")
print("=" * 80)
print()

if twin_m_twin_q_cases:
    for i, case in enumerate(twin_m_twin_q_cases, 1):
        print(f"Case {i}:")
        print(f"  Twin prime pair: ({case['twin_pair'][0]}, {case['twin_pair'][1]})")
        print(f"  Modulus m={case['m']} is twin with {case['m_partner']}")
        print(f"  Quotient q1={case['q1']} is twin with {case['q1_partner']}")
        print(f"  Division: {case['twin_pair'][0]} = {case['q1']}×{case['m']} + {case['r1']}")
        print(f"            {case['twin_pair'][1]} = {case['q1']+1}×{case['m']} + {case['r2']}")
        print()
else:
    print("No cases found where both m and q1 are twin primes.")

print("=" * 80)
print("SUMMARY STATISTICS")
print("=" * 80)
print(f"Total twin prime pairs analyzed: {len(twin_primes)}")
print(f"Cases with both m and q1 as twin primes: {len(twin_m_twin_q_cases)}")
print(f"Percentage: {100 * len(twin_m_twin_q_cases) / len(twin_primes):.2f}%")

# Save to CSV
csv_filename = 'twin_prime_double_twin_wraps.csv'
with open(csv_filename, 'w', newline='') as csvfile:
    fieldnames = ['case_num', 'p1', 'p2', 'm', 'm_partner', 'q1', 'q1_partner', 'r1', 'r2']
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()
    for i, case in enumerate(twin_m_twin_q_cases, 1):
        writer.writerow({
            'case_num': i,
            'p1': case['twin_pair'][0],
            'p2': case['twin_pair'][1],
            'm': case['m'],
            'm_partner': case['m_partner'],
            'q1': case['q1'],
            'q1_partner': case['q1_partner'],
            'r1': case['r1'],
            'r2': case['r2']
        })
print(f"\nData saved to {csv_filename}")

# Create visualizations
if twin_m_twin_q_cases:
    # Extract data for plotting
    m_values = [case['m'] for case in twin_m_twin_q_cases]
    q1_values = [case['q1'] for case in twin_m_twin_q_cases]
    twin_pair_starts = [case['twin_pair'][0] for case in twin_m_twin_q_cases]
    
    # Count frequencies
    m_counts = Counter(m_values)
    q1_counts = Counter(q1_values)
    
    # Create figure with multiple subplots
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Twin Prime Wrap Events: Double-Twin Analysis', fontsize=16, fontweight='bold')
    
    # Plot 1: Frequency of twin moduli m
    m_sorted = sorted(m_counts.items())
    m_vals, m_freqs = zip(*m_sorted)
    axes[0, 0].bar(range(len(m_vals)), m_freqs, color='steelblue', alpha=0.7)
    axes[0, 0].set_xticks(range(len(m_vals)))
    axes[0, 0].set_xticklabels([str(m) for m in m_vals], rotation=90, fontsize=8)
    axes[0, 0].set_xlabel('Twin Prime Modulus m')
    axes[0, 0].set_ylabel('Frequency')
    axes[0, 0].set_title('Distribution of Twin Prime Moduli')
    axes[0, 0].grid(axis='y', alpha=0.3)
    
    # Plot 2: Top 15 twin quotients q1
    q1_top = sorted(q1_counts.items(), key=lambda x: x[1], reverse=True)[:15]
    q1_vals, q1_freqs = zip(*q1_top)
    axes[0, 1].barh(range(len(q1_vals)), q1_freqs, color='coral', alpha=0.7)
    axes[0, 1].set_yticks(range(len(q1_vals)))
    axes[0, 1].set_yticklabels([str(q) for q in q1_vals])
    axes[0, 1].set_xlabel('Frequency')
    axes[0, 1].set_ylabel('Twin Prime Quotient q1')
    axes[0, 1].set_title('Top 15 Most Frequent Twin Prime Quotients')
    axes[0, 1].grid(axis='x', alpha=0.3)
    axes[0, 1].invert_yaxis()
    
    # Plot 3: Scatter plot m vs q1
    axes[1, 0].scatter(m_values, q1_values, alpha=0.5, s=50, c='green', edgecolors='black', linewidth=0.5)
    axes[1, 0].set_xlabel('Twin Prime Modulus m')
    axes[1, 0].set_ylabel('Twin Prime Quotient q1')
    axes[1, 0].set_title('Relationship between m and q1')
    axes[1, 0].grid(alpha=0.3)
    # Add diagonal reference line
    max_val = max(max(m_values), max(q1_values))
    axes[1, 0].plot([0, max_val], [0, max_val], 'r--', alpha=0.3, linewidth=1, label='m=q1')
    axes[1, 0].legend()
    
    # Plot 4: Distribution over twin prime range
    axes[1, 1].scatter(twin_pair_starts, m_values, alpha=0.6, s=30, c='purple', label='m (modulus)', marker='o')
    axes[1, 1].scatter(twin_pair_starts, q1_values, alpha=0.6, s=30, c='orange', label='q1 (quotient)', marker='^')
    axes[1, 1].set_xlabel('Twin Prime Pair (p1)')
    axes[1, 1].set_ylabel('Value')
    axes[1, 1].set_title('Distribution of m and q1 across Twin Prime Range')
    axes[1, 1].legend()
    axes[1, 1].grid(alpha=0.3)
    axes[1, 1].set_yscale('log')
    
    plt.tight_layout()
    plot_filename = 'twin_prime_double_twin_wraps.png'
    plt.savefig(plot_filename, dpi=300, bbox_inches='tight')
    print(f"Visualization saved to {plot_filename}")
    plt.show()
    
    print(f"\nMost frequent twin moduli:")
    for m, count in sorted(m_counts.items(), key=lambda x: x[1], reverse=True)[:10]:
        partner = m - 2 if sp.isprime(m - 2) else m + 2
        print(f"  m={m} (twin with {partner}): {count} occurrences")
    
    print(f"\nMost frequent twin quotients:")
    for q, count in sorted(q1_counts.items(), key=lambda x: x[1], reverse=True)[:10]:
        partner = q - 2 if sp.isprime(q - 2) else q + 2
        print(f"  q1={q} (twin with {partner}): {count} occurrences")
