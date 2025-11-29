# Twin Prime mod-2ⁿ Block Experiments

This directory contains computational experiments exploring how twin prime pairs (p, p+2) behave with respect to blocks of size 2ⁿ.

## Core Question

When dividing by M = 2ⁿ, do twin primes p and p+2 typically fall in the **same quotient block** or **different quotient blocks**?

## Mathematical Context

For a twin prime pair (p, p+2) and modulus M = 2ⁿ:
- Let `q₁ = ⌊p / M⌋` and `q₂ = ⌊(p+2) / M⌋`
- Let `r₁ = p mod M` and `r₂ = (p+2) mod M`

The quotients differ (q₁ ≠ q₂) if and only if p is in the **carry zone**: `r₁ ≥ M - 2`

## Theoretical Expectation

- The carry zone has size 2 (remainders M-2 and M-1)
- If remainders were uniformly distributed, we'd expect:
  - Proportion in carry zone ≈ 2/M = 1/2^(n-1)
  - This should decrease exponentially as n increases

## Files

### `twin_prime_block_explorer.py`
Main computational script that:
1. Generates primes using Sieve of Eratosthenes
2. Extracts twin prime pairs (p, p+2)
3. For each n in [2, 3, 4, ..., 16], analyzes quotient block behavior
4. Prints statistics and compares to theoretical expectations

**Configuration:**
- `MAX_N`: Upper limit for prime search (default: 1,000,000)
- `N_VALUES`: List of exponents to test (default: [2, 3, 4, 5, 6, 7, 8, 10, 12, 14, 16])

**Usage:**
```bash
python twin_prime_block_explorer.py
```

## Key Findings

*(To be filled in after running experiments)*

## Future Directions

- [ ] Explore patterns in remainder distributions
- [ ] Compare with other prime gap sizes (Sophie Germain, cousin primes, etc.)
- [ ] Investigate deviations from theoretical expectations
- [ ] Analyze correlation with Chebyshev bias
- [ ] Test with larger datasets (MAX_N > 10^9)
- [ ] Visualize remainder distributions as heatmaps

## Related Topics

- **Prime gaps** - `../Prime_Gaps/`
- **Chebyshev bias** - `../Chebyshev_Bias/`
- **Sieve methods** - `../Sieve_Methods/`
- **Heuristics** - `../heuristics/`
- **Computations** - `../computations/`

## References

*(Add relevant papers, articles, and resources here)*

---

**Last Updated:** November 29, 2025
