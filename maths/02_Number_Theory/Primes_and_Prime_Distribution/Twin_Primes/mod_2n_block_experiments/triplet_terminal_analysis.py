"""
Analysis of terminal twin pairs with PRIME moduli only {2, 3, 5}
Tracking triplet involvement: (1,2,3) and (3,5,7)
"""

import sympy as sp

def is_prime(n):
    """Check if n is prime"""
    return sp.isprime(n)

def is_twin_prime(p):
    """Check if p is part of a twin prime pair"""
    return (is_prime(p) and is_prime(p+2)) or (is_prime(p) and is_prime(p-2))

def get_twin_partner(p):
    """Get the twin partner of p"""
    if is_prime(p+2):
        return p+2
    elif is_prime(p-2):
        return p-2
    return None

def is_in_triplet_123(p):
    """Check if p is in triplet (1,2,3)"""
    return p in [1, 2, 3]

def is_in_triplet_357(p):
    """Check if p is in triplet (3,5,7)"""
    return p in [3, 5, 7]

def check_wrap_with_prime_moduli(p1, p2, test_moduli):
    """
    Check wrap events for twin pair (p1, p2) with given prime moduli
    Returns list of wrap events with triplet information
    
    Wrap event occurs when: (p1 mod m) + 2 ≠ (p2 mod m)
    Since p2 = p1 + 2, this happens when r1 + 2 wraps around m
    """
    wraps = []
    
    for m in test_moduli:
        # Calculate remainders
        r1 = p1 % m
        r2 = p2 % m
        
        # Check for wrap event: r1 + 2 != r2 (mod m)
        # This happens when r1 = m-1 or r1 = m-2
        if r1 + 2 != r2:
            # Calculate quotient q1
            q1 = p1 // m
            
            # Check if m and q1 are prime
            m_is_prime = is_prime(m)
            q1_is_prime = is_prime(q1)
            
            # Check if m and q1 are twin primes
            m_is_twin = is_twin_prime(m)
            q1_is_twin = is_twin_prime(q1)
            
            # Get partners
            m_partner = get_twin_partner(m) if m_is_twin else None
            q1_partner = get_twin_partner(q1) if q1_is_twin else None
            
            # Check triplet membership
            m_in_123 = is_in_triplet_123(m)
            m_in_357 = is_in_triplet_357(m)
            q1_in_123 = is_in_triplet_123(q1)
            q1_in_357 = is_in_triplet_357(q1)
            
            wraps.append({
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
    
    return wraps

# Terminal twin pairs to analyze
terminal_pairs = [
    (11, 13),
    (17, 19),
    (29, 31)
]

# Prime moduli only: {2, 3, 5}
prime_moduli = [2, 3, 5]

print("="*100)
print("TERMINAL TWIN PAIRS ANALYSIS - PRIME MODULI ONLY {2, 3, 5}")
print("Tracking Triplets: (1,2,3) and (3,5,7)")
print("="*100)
print()

all_results = []

for p1, p2 in terminal_pairs:
    print(f"\n{'='*100}")
    print(f"Terminal pair ({p1}, {p2}):")
    print(f"{'='*100}")
    
    wraps = check_wrap_with_prime_moduli(p1, p2, prime_moduli)
    
    if not wraps:
        print("  No wrap events found with prime moduli {2, 3, 5}")
    else:
        for wrap in wraps:
            m = wrap['m']
            q1 = wrap['q1']
            r1 = wrap['r1']
            r2 = wrap['r2']
            
            print(f"\n  m = {m} (PRIME), q1 = {q1}, r1 = {r1}, r2 = {r2}")
            print(f"    Division: {p1} = {q1} × {m} + {r1}")
            
            # Triplet information for m
            triplet_info_m = []
            if wrap['m_in_triplet_123']:
                triplet_info_m.append("TRIPLET (1,2,3)")
            if wrap['m_in_triplet_357']:
                triplet_info_m.append("TRIPLET (3,5,7)")
            if triplet_info_m:
                print(f"    m = {m}: {' & '.join(triplet_info_m)}")
            
            # Triplet information for q1
            triplet_info_q1 = []
            if wrap['q1_in_triplet_123']:
                triplet_info_q1.append("TRIPLET (1,2,3)")
            if wrap['q1_in_triplet_357']:
                triplet_info_q1.append("TRIPLET (3,5,7)")
            if triplet_info_q1:
                print(f"    q1 = {q1}: {' & '.join(triplet_info_q1)}")
            
            # Twin information
            if wrap['m_is_twin']:
                print(f"    *** m = {m} is TWIN with {wrap['m_partner']} ***")
            else:
                print(f"    m = {m} is NOT a twin prime")
            
            if wrap['q1_is_twin']:
                print(f"    *** q1 = {q1} is TWIN with {wrap['q1_partner']} → CAN RECURSE FURTHER ***")
            else:
                print(f"    q1 = {q1} is NOT a twin prime")
            
            # Special note for (11,13) with m=2, q1=5
            if (p1, p2) == (11, 13) and m == 2 and q1 == 5:
                print(f"\n    >>> SPECIAL CASE: (11,13) with m=2 gives q1=5 <<<")
                print(f"    >>> m=2 is in TRIPLET (1,2,3) <<<")
                print(f"    >>> q1=5 is in TRIPLET (3,5,7) <<<")
                print(f"    >>> BOTH m and q1 involve triplets! <<<")
            
            all_results.append({
                'pair': f"({p1}, {p2})",
                'm': m,
                'q1': q1,
                'm_twin': wrap['m_is_twin'],
                'q1_twin': wrap['q1_is_twin'],
                'm_in_123': wrap['m_in_triplet_123'],
                'm_in_357': wrap['m_in_triplet_357'],
                'q1_in_123': wrap['q1_in_triplet_123'],
                'q1_in_357': wrap['q1_in_triplet_357']
            })

# Summary
print(f"\n\n{'='*100}")
print("SUMMARY OF TRIPLET INVOLVEMENT")
print(f"{'='*100}\n")

print("Results where m is in a triplet:")
for result in all_results:
    if result['m_in_123'] or result['m_in_357']:
        triplets = []
        if result['m_in_123']:
            triplets.append("(1,2,3)")
        if result['m_in_357']:
            triplets.append("(3,5,7)")
        print(f"  {result['pair']} with m={result['m']} → m in {', '.join(triplets)}")

print("\nResults where q1 is in a triplet:")
for result in all_results:
    if result['q1_in_123'] or result['q1_in_357']:
        triplets = []
        if result['q1_in_123']:
            triplets.append("(1,2,3)")
        if result['q1_in_357']:
            triplets.append("(3,5,7)")
        print(f"  {result['pair']} with m={result['m']}, q1={result['q1']} → q1 in {', '.join(triplets)}")

print("\nResults where BOTH m and q1 involve triplets:")
for result in all_results:
    if (result['m_in_123'] or result['m_in_357']) and (result['q1_in_123'] or result['q1_in_357']):
        m_triplets = []
        q1_triplets = []
        if result['m_in_123']:
            m_triplets.append("(1,2,3)")
        if result['m_in_357']:
            m_triplets.append("(3,5,7)")
        if result['q1_in_123']:
            q1_triplets.append("(1,2,3)")
        if result['q1_in_357']:
            q1_triplets.append("(3,5,7)")
        print(f"  {result['pair']} with m={result['m']}, q1={result['q1']}")
        print(f"    → m in {', '.join(m_triplets)}, q1 in {', '.join(q1_triplets)}")

print("\nResults where q1 is TWIN and can recurse further:")
recurse_count = 0
for result in all_results:
    if result['q1_twin']:
        recurse_count += 1
        triplet_note = ""
        if result['q1_in_123'] or result['q1_in_357']:
            triplets = []
            if result['q1_in_123']:
                triplets.append("(1,2,3)")
            if result['q1_in_357']:
                triplets.append("(3,5,7)")
            triplet_note = f" [q1 in {', '.join(triplets)}]"
        print(f"  {result['pair']} with m={result['m']} → q1={result['q1']} (twin){triplet_note}")

print(f"\nTotal wrap events: {len(all_results)}")
print(f"Wrap events with twin q1 (can recurse): {recurse_count}")

# Count triplet involvement
m_in_triplet_count = sum(1 for r in all_results if r['m_in_123'] or r['m_in_357'])
q1_in_triplet_count = sum(1 for r in all_results if r['q1_in_123'] or r['q1_in_357'])
both_in_triplet_count = sum(1 for r in all_results if (r['m_in_123'] or r['m_in_357']) and (r['q1_in_123'] or r['q1_in_357']))

print(f"Wrap events where m is in a triplet: {m_in_triplet_count}")
print(f"Wrap events where q1 is in a triplet: {q1_in_triplet_count}")
print(f"Wrap events where BOTH m and q1 are in triplets: {both_in_triplet_count}")

print(f"\n{'='*100}")
