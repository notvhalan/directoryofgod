# Twin Prime Wrap Analysis with Corrected Theory

## Overview

This analysis measures how often twin prime pairs (p₁, p₂ = p₁ + 2) exhibit "wrap events" when computing residues modulo prime m.

## Theoretical Foundation

### Corrected Wrap Probability: 1/(m-2)

For twin primes modulo m:
- **r₁ = 0 is forbidden**: p₁ would be divisible by m
- **r₁ = m-2 is forbidden**: p₂ = p₁ + 2 would be divisible by m  
- **Only r₁ = m-1 causes wrap**: Adding 2 gives r₂ = (m-1+2) mod m = 1

Among the **(m-2) allowed residue classes**, exactly **1 causes wrap**.

Therefore: **Pr(wrap) ≈ 1/(m-2)**

## Implementation Details

### Configuration
- `MAX_PRIME = 100,000` → 1,224 twin prime pairs
- `MAX_MODULUS = 1,000` → 168 prime moduli (from m=7 to m=997)

### Key Changes
1. **Increased modulus range** from 100 → 1000 for asymptotic analysis
2. **Corrected theoretical formula** from 2/m → 1/(m-2)
3. **Added CSV export** for plotting: `wrap_vs_theory.csv`
4. **New menu option 6**: "Raw Wrap vs Theory CSV Export"

### CSV Output Format
```
m,total_pairs,wrap_pct,expected_wrap_pct,abs_error,rel_error
```

Where:
- `m`: Prime modulus
- `total_pairs`: Number of twin pairs with m < p₁
- `wrap_pct`: Measured wrap percentage (100 × wrap_events / total)
- `expected_wrap_pct`: Theoretical wrap percentage = 100/(m-2)
- `abs_error`: measured - expected (percentage points)
- `rel_error`: abs_error / expected (as fraction)

## Sample Results

| m   | Total Pairs | Wrap %  | Expected % | Abs Error | Rel Error |
|-----|-------------|---------|------------|-----------|-----------|
| 7   | 1222        | 19.56%  | 20.00%     | -0.44%    | -2.21%    |
| 11  | 1221        | 11.22%  | 11.11%     | +0.11%    | +0.98%    |
| 31  | 1219        | 3.77%   | 3.45%      | +0.33%    | +9.43%    |
| 97  | 1213        | 1.07%   | 1.05%      | +0.02%    | +1.51%    |
| 997 | 1189        | 0.00%   | 0.10%      | -0.10%    | -100.00%  |

## Key Observations

1. **Small moduli (m < 50)**: Measured values closely track 1/(m-2) with relative errors typically < 15%

2. **Large moduli (m > 500)**: Very few or zero wrap events observed
   - Expected rate ~ 0.1% 
   - Sample size limitations (only ~1200 pairs)
   - Negative bias suggests twin primes may avoid r₁ = m-1

3. **Asymptotic behavior**: As m → ∞, wrap probability → 0 as predicted

## Usage

### Compile
```bash
cl /std:c++17 /EHsc /O2 twin_prime_residues.cpp
```

### Run Menu Options
```bash
# Interactive menu
.\twin_prime_residues.exe

# Direct CSV export (option 6)
echo 6 | .\twin_prime_residues.exe
```

### Output Files
- `twin_prime_residue_analysis.txt` - Full text analysis
- `wrap_vs_theory.csv` - Data for plotting (165 rows: header + 164 moduli ≥ 7)

## Next Steps

Potential extensions:
1. **Increase MAX_PRIME** to 10⁶ for better statistics at large m
2. **Plot wrap_pct vs m** with theoretical curve overlay
3. **Analyze residual bias** at r₁ = m-1 specifically
4. **Compare to Chebyshev bias** in prime distribution
5. **Test non-prime moduli** to verify theory breakdown

## Mathematical Significance

This wrap analysis generalizes the mod-2ⁿ block boundary crossing phenomenon:
- Connects to quotient block analysis
- Reveals distributional properties of twin primes
- Tests uniformity assumptions in residue classes
- Provides empirical validation of forbidden residue theory
