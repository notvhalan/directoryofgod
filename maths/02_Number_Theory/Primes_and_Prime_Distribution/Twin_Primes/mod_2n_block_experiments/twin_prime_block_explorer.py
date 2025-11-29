"""
Twin Prime mod-2^n Block Explorer

This script analyzes how twin prime pairs (p, p+2) behave with respect to 
blocks of size 2^n. Specifically, it checks whether p and p+2 fall in the
same quotient block when divided by M = 2^n.

The key question: As n increases, how often do twin primes cross block boundaries?
"""

from typing import List, Tuple
from collections import Counter


# ============================================================================
# CONFIGURATION
# ============================================================================

MAX_N = 1_000_000_0  # Maximum value to search for primes
N_VALUES = [2, 3, 4, 5, 6, 7, 8, 10, 12, 14, 16]  # Exponents n for M = 2^n


# ============================================================================
# PRIME GENERATION
# ============================================================================

def sieve_primes(limit: int) -> List[int]:
    """
    Sieve of Eratosthenes: Generate all primes up to limit.
    
    Args:
        limit: Upper bound for prime generation (inclusive)
    
    Returns:
        List of all primes <= limit
    """
    if limit < 2:
        return []
    
    # Create boolean array "is_prime[0..limit]" and initialize all as true
    is_prime = [True] * (limit + 1)
    is_prime[0] = is_prime[1] = False
    
    p = 2
    while p * p <= limit:
        if is_prime[p]:
            # Mark all multiples of p as not prime
            for i in range(p * p, limit + 1, p):
                is_prime[i] = False
        p += 1
    
    # Collect all numbers that are still marked as prime
    return [num for num in range(2, limit + 1) if is_prime[num]]


def find_twin_primes(primes: List[int], max_val: int) -> List[Tuple[int, int]]:
    """
    Extract all twin prime pairs (p, p+2) from a list of primes.
    
    Args:
        primes: Sorted list of prime numbers
        max_val: Maximum value; both p and p+2 must be <= max_val
    
    Returns:
        List of tuples (p, p+2) where both are prime and <= max_val
    """
    prime_set = set(primes)
    twin_pairs = []
    
    for p in primes:
        if p + 2 <= max_val and (p + 2) in prime_set:
            twin_pairs.append((p, p + 2))
    
    return twin_pairs


# ============================================================================
# MOD 2^n BLOCK ANALYSIS
# ============================================================================

def analyze_mod_2n_blocks(twin_pairs: List[Tuple[int, int]], n: int) -> dict:
    """
    Analyze twin prime pairs with respect to blocks of size M = 2^n.
    
    For each pair (p, p+2), determine whether p and p+2 fall in the same
    quotient block (i.e., whether p // M == (p+2) // M).
    
    Args:
        twin_pairs: List of (p, p+2) tuples
        n: Exponent such that M = 2^n
    
    Returns:
        Dictionary with analysis results:
            - 'M': The modulus (2^n)
            - 'total': Total number of twin pairs analyzed
            - 'same_quotient': Count where p // M == (p+2) // M
            - 'different_quotient': Count where p // M != (p+2) // M
            - 'carry_zone': Count where p % M >= M - 2 (causes quotient change)
    """
    M = 2 ** n
    
    same_quotient = 0
    different_quotient = 0
    carry_zone = 0
    
    for p, p2 in twin_pairs:
        q1 = p // M
        q2 = p2 // M
        r1 = p % M
        
        if q1 == q2:
            same_quotient += 1
        else:
            different_quotient += 1
        
        # Check if p is in the "carry zone" (remainder >= M - 2)
        # These are exactly the cases where adding 2 changes the quotient
        if r1 >= M - 2:
            carry_zone += 1
    
    return {
        'M': M,
        'n': n,
        'total': len(twin_pairs),
        'same_quotient': same_quotient,
        'different_quotient': different_quotient,
        'carry_zone': carry_zone
    }


def analyze_doublings_from_base_different_only(
    twin_pairs: List[Tuple[int, int]],
    base_M: int = 6,
    max_doublings: int = 32,
) -> Tuple[Counter, int]:
    """
    For each twin prime pair (p, p+2), start at modulus M = base_M.
    
    - Only consider pairs where p and p+2 are in DIFFERENT blocks at M = base_M.
    - Then repeatedly double M: M -> 2M -> 4M -> ...
    - Count how many doublings are needed until they fall in the SAME block.
    
    Returns:
        (counts, total_considered)
        - counts: Counter[d] = number of pairs that needed exactly d doublings.
          Here:
            d = 1  means: different at M, same at 2M
            d = 2  means: different at M and 2M, same at 4M
            etc.
          If they never merge within max_doublings, they're recorded under key max_doublings.
        - total_considered: number of twin pairs that were initially in different blocks.
    """
    counts: Counter[int] = Counter()
    total_considered = 0

    for p, p2 in twin_pairs:
        # First check at base_M: we ONLY care about pairs that start off in different blocks
        q1_base = p // base_M
        q2_base = p2 // base_M
        
        if q1_base == q2_base:
            # Already in same block at base_M -> skip this pair entirely
            continue
        
        total_considered += 1
        
        # Now start doubling from base_M
        M = base_M * 2
        d = 1  # number of doublings so far (we've done one: base_M -> 2*base_M)

        while d <= max_doublings:
            q1 = p // M
            q2 = p2 // M
            if q1 == q2:
                counts[d] += 1
                break
            
            M *= 2
            d += 1
        else:
            # did not merge within max_doublings doublings
            counts[max_doublings] += 1

    return counts, total_considered


def print_analysis_results(results: dict) -> None:
    """
    Print formatted analysis results for a given n value.
    
    Args:
        results: Dictionary returned by analyze_mod_2n_blocks()
    """
    n = results['n']
    M = results['M']
    total = results['total']
    same = results['same_quotient']
    diff = results['different_quotient']
    carry = results['carry_zone']
    
    # Calculate percentages
    same_pct = (same / total * 100) if total > 0 else 0.0
    diff_pct = (diff / total * 100) if total > 0 else 0.0
    carry_pct = (carry / total * 100) if total > 0 else 0.0
    
    print(f"\n{'=' * 70}")
    print(f"Twin primes analysis for n = {n}, M = 2^{n} = {M:,}")
    print(f"{'=' * 70}")
    print(f"  Total twin pairs considered:       {total:8,}")
    print(f"  Same quotient blocks:              {same:8,}  ({same_pct:6.2f} %)")
    print(f"  Different quotient blocks:         {diff:8,}  ({diff_pct:6.2f} %)")
    print(f"  Carry-zone remainders (r >= M-2):  {carry:8,}  ({carry_pct:6.2f} %)")
    
    # Theoretical expectation: proportion in carry zone should be ~ 2/M
    theoretical_carry_pct = (2 / M * 100) if M > 0 else 0.0
    print(f"\n  Theoretical carry-zone %:          ~{theoretical_carry_pct:6.2f} %")
    print(f"  (Expectation: 2 / {M:,} × 100)")


# ============================================================================
# MAIN EXECUTION
# ============================================================================

def main():
    """
    Main execution function.
    
    1. Generate all primes up to MAX_N
    2. Extract twin prime pairs
    3. For each n in N_VALUES, analyze mod-2^n block behavior
    4. Print results and trends
    """
    print("=" * 70)
    print("TWIN PRIME MOD-2^n BLOCK EXPLORER")
    print("=" * 70)
    print(f"\nConfiguration:")
    print(f"  MAX_N = {MAX_N:,}")
    print(f"  N_VALUES = {N_VALUES}")
    
    # Step 1: Generate primes
    print(f"\n[1/3] Generating primes up to {MAX_N:,}...")
    primes = sieve_primes(MAX_N)
    print(f"      Found {len(primes):,} primes")
    
    # Step 2: Find twin primes
    print(f"\n[2/3] Extracting twin prime pairs...")
    twin_pairs = find_twin_primes(primes, MAX_N)
    print(f"      Found {len(twin_pairs):,} twin prime pairs")
    
    if len(twin_pairs) == 0:
        print("\nNo twin primes found. Increase MAX_N or check configuration.")
        return
    
    # Step 3: Analyze for each n value
    print(f"\n[3/3] Analyzing mod-2^n block behavior...\n")
    
    all_results = []
    for n in N_VALUES:
        results = analyze_mod_2n_blocks(twin_pairs, n)
        all_results.append(results)
        print_analysis_results(results)
    
    # Summary: Show trend
    print("\n" + "=" * 70)
    print("SUMMARY: Proportion of Different Quotient Blocks vs n")
    print("=" * 70)
    print(f"{'n':>4}  {'M = 2^n':>12}  {'Different %':>14}  {'Theoretical 1/2^(n-1) %':>26}")
    print("-" * 70)
    
    for res in all_results:
        n = res['n']
        M = res['M']
        diff_pct = (res['different_quotient'] / res['total'] * 100) if res['total'] > 0 else 0.0
        
        # Theoretical: proportion crossing boundary ~ 1 / 2^(n-1) when n is small
        # More precisely: carry zone has size 2, so proportion ~ 2/M = 1/2^(n-1)
        theoretical_pct = (1 / (2 ** (n - 1)) * 100) if n > 0 else 0.0
        
        print(f"{n:4}  {M:12,}  {diff_pct:13.2f} %  {theoretical_pct:25.2f} %")
    
    print("\n" + "=" * 70)
    print("Observation:")
    print("  As n increases (larger block sizes), the proportion of twin primes")
    print("  that cross block boundaries decreases approximately as 1 / 2^(n-1).")
    print("  This matches the expectation that only ~2 remainders out of M = 2^n")
    print("  cause a quotient change when adding 2.")
    print("=" * 70 + "\n")
    
    # ------------------------------------------------------------------
    # EXTRA: Start from M = 6, but ONLY for pairs that are different at M
    # ------------------------------------------------------------------
    base_M = 6
    print("\n" + "=" * 70)
    print(f"DOUBLING EXPERIMENT (DIFFERENT-ONLY):")
    print(f"  Start at M = {base_M}, keep doubling until p and p+2")
    print("  fall in the same quotient block, but ONLY for pairs")
    print("  that are initially in different blocks at M.")
    print("=" * 70)
    
    doubling_counts, total_considered = analyze_doublings_from_base_different_only(
        twin_pairs,
        base_M=base_M,
    )
    
    print(f"\nTwin pairs initially in different blocks at M = {base_M}: {total_considered:,}")
    if total_considered == 0:
        print("No such pairs (this would be weird for real data).")
        return
    
    print(f"\n{'doublings':>10}  {'count':>12}  {'percent':>10}")
    print("-" * 40)
    
    for d in sorted(doubling_counts.keys()):
        count = doubling_counts[d]
        pct = (count / total_considered * 100) if total_considered > 0 else 0.0
        label = f"{d}" if d < 32 else f"{d}+"
        print(f"{label:>10}  {count:12,}  {pct:9.2f} %")
    
    print("\nInterpretation:")
    print(f"  We only look at pairs where floor(p/{base_M}) != floor((p+2)/{base_M}).")
    print("  d = 1 : they merge after first doubling (M -> 2M)")
    print("  d = 2 : they merge only after second doubling (2M -> 4M)")
    print("  etc.")
    print("=" * 70 + "\n")


if __name__ == "__main__":
    main()
