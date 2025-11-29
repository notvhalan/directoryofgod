/**
 * Twin Prime Residue Analysis
 * 
 * This program analyzes twin prime pairs (p, p+2) up to 100,000 by computing
 * their residue fingerprints modulo various small prime moduli.
 * 
 * The goal is to understand how twin primes behave under modular reduction
 * and identify patterns in their residue pairs.
 * 
 * Compile with: g++ -std=c++17 -O2 -o twin_prime_residues twin_prime_residues.cpp
 * Run with: ./twin_prime_residues (or twin_prime_residues.exe on Windows)
 */

#include <vector>
#include <iostream>
#include <fstream>
#include <unordered_set>
#include <map>
#include <unordered_map>
#include <algorithm>
#include <iomanip>
#include <string>
#include <utility>
#include <cmath>

// ============================================================================
// DATA STRUCTURES
// ============================================================================

struct TwinPrime {
    int p1;
    int p2;
};

// Helper to create a hash function for std::pair<int,int>
struct PairHash {
    std::size_t operator()(const std::pair<int, int>& p) const {
        return std::hash<int>()(p.first) ^ (std::hash<int>()(p.second) << 1);
    }
};

// ============================================================================
// PRIME GENERATION
// ============================================================================

/**
 * Sieve of Eratosthenes: Generate all primes up to limit.
 * 
 * @param limit Upper bound for prime generation (inclusive)
 * @return Vector of all primes <= limit
 */
std::vector<int> sieve_primes(int limit) {
    if (limit < 2) {
        return {};
    }
    
    std::vector<bool> is_prime(limit + 1, true);
    is_prime[0] = is_prime[1] = false;
    
    for (int p = 2; p * p <= limit; ++p) {
        if (is_prime[p]) {
            for (int i = p * p; i <= limit; i += p) {
                is_prime[i] = false;
            }
        }
    }
    
    std::vector<int> primes;
    for (int i = 2; i <= limit; ++i) {
        if (is_prime[i]) {
            primes.push_back(i);
        }
    }
    
    return primes;
}

// ============================================================================
// TWIN PRIME EXTRACTION
// ============================================================================

/**
 * Find all twin prime pairs (p, p+2) where p <= max_p1.
 * 
 * @param primes Sorted vector of prime numbers
 * @param max_p1 Maximum value for p1 in the twin pair
 * @return Vector of TwinPrime structs
 */
std::vector<TwinPrime> find_twin_primes(const std::vector<int>& primes, int max_p1) {
    std::unordered_set<int> prime_set(primes.begin(), primes.end());
    std::vector<TwinPrime> twin_primes;
    
    for (int p : primes) {
        if (p > max_p1) {
            break;
        }
        if (prime_set.count(p + 2)) {
            twin_primes.push_back({p, p + 2});
        }
    }
    
    return twin_primes;
}

// ============================================================================
// MODULI GENERATION
// ============================================================================

/**
 * Extract small prime moduli for residue analysis.
 * 
 * @param primes Vector of all primes
 * @param max_modulus Maximum modulus to include
 * @return Vector of primes <= max_modulus
 */
std::vector<int> small_prime_moduli(const std::vector<int>& primes, int max_modulus) {
    std::vector<int> moduli;
    for (int p : primes) {
        if (p > max_modulus) {
            break;
        }
        moduli.push_back(p);
    }
    return moduli;
}

// ============================================================================
// RESIDUE FINGERPRINT - INDIVIDUAL PAIRS
// ============================================================================

/**
 * Print detailed residue fingerprints for the first few twin prime pairs.
 * 
 * @param twin_primes Vector of all twin prime pairs
 * @param moduli Vector of prime moduli to use
 * @param num_pairs Number of pairs to print (default: 5)
 */
void print_sample_fingerprints(
    const std::vector<TwinPrime>& twin_primes,
    const std::vector<int>& moduli,
    int num_pairs = 5
) {
    std::cout << "\n" << std::string(70, '=') << "\n";
    std::cout << "SAMPLE RESIDUE FINGERPRINTS (First " << num_pairs << " Twin Primes)\n";
    std::cout << std::string(70, '=') << "\n";
    
    int count = 0;
    for (const auto& tp : twin_primes) {
        if (count >= num_pairs) break;
        
        std::cout << "\nTwin pair: p1 = " << tp.p1 << ", p2 = " << tp.p2 << "\n";
        std::cout << std::setw(10) << std::left << "Mod m"
                  << std::setw(8) << std::right << "r1"
                  << std::setw(8) << std::right << "r2" << "\n";
        std::cout << std::string(26, '-') << "\n";
        
        for (int m : moduli) {
            if (m >= tp.p1) break;  // Only consider m < p1
            
            int r1 = tp.p1 % m;
            int r2 = tp.p2 % m;
            
            std::cout << std::setw(10) << std::left << m
                      << std::setw(8) << std::right << r1
                      << std::setw(8) << std::right << r2 << "\n";
        }
        
        count++;
    }
}

// ============================================================================
// RESIDUE SUM ANALYSIS
// ============================================================================

/**
 * Analyze the distribution of residue sums (r1 + r2) mod m.
 * 
 * For twin primes, r2 = r1 + 2, so (r1 + r2) mod m = (2*r1 + 2) mod m.
 * This reveals patterns in how twin primes distribute their sum residues.
 * 
 * @param twin_primes Vector of all twin prime pairs
 * @param moduli Vector of prime moduli to analyze
 */
void print_residue_sum_analysis(
    const std::vector<TwinPrime>& twin_primes,
    const std::vector<int>& moduli
) {
    std::cout << "\n" << std::string(70, '=') << "\n";
    std::cout << "RESIDUE SUM ANALYSIS: (r1 + r2) mod m\n";
    std::cout << std::string(70, '=') << "\n";
    std::cout << "\nFor twin primes (p1, p2) where p2 = p1 + 2,\n";
    std::cout << "we analyze the sum: (r1 + r2) mod m = (2*p1 + 2) mod m\n";
    
    for (int m : moduli) {
        // Count occurrences of each sum value
        std::map<int, long long> sum_counts;
        long long total_pairs = 0;
        
        for (const auto& tp : twin_primes) {
            if (m >= tp.p1) continue;  // Only consider m < p1
            
            int r1 = tp.p1 % m;
            int r2 = tp.p2 % m;
            int sum = (r1 + r2) % m;
            
            sum_counts[sum]++;
            total_pairs++;
        }
        
        if (total_pairs == 0) continue;
        
        // Print statistics for this modulus
        std::cout << "\n" << std::string(70, '-') << "\n";
        std::cout << "Modulus m = " << m << "\n";
        std::cout << "Total pairs: " << total_pairs << "\n";
        std::cout << "\n" << std::setw(10) << std::left << "Sum"
                  << std::setw(15) << std::right << "Count"
                  << std::setw(15) << std::right << "Percent"
                  << std::setw(20) << std::right << "Expected %" << "\n";
        std::cout << std::string(60, '-') << "\n";
        
        // Expected uniform distribution
        double expected_pct = 100.0 / m;
        
        // Print all sum values in order
        for (int s = 0; s < m; ++s) {
            long long count = sum_counts[s];
            if (count == 0) continue;  // Skip sums that never occur
            
            double percent = (100.0 * count) / total_pairs;
            double ratio = percent / expected_pct;
            
            std::cout << std::setw(10) << std::left << s
                      << std::setw(15) << std::right << count
                      << std::setw(14) << std::right << std::fixed << std::setprecision(2)
                      << percent << " %"
                      << std::setw(14) << std::right << std::fixed << std::setprecision(2)
                      << expected_pct << " %";
            
            // Show deviation from expected
            if (ratio > 1.2) {
                std::cout << "  +++";
            } else if (ratio < 0.8) {
                std::cout << "  ---";
            }
            std::cout << "\n";
        }
        
        // Summary statistics
        int num_occurring_sums = 0;
        for (const auto& [sum, count] : sum_counts) {
            if (count > 0) num_occurring_sums++;
        }
        
        std::cout << "\nDistinct sum values occurring: " << num_occurring_sums 
                  << " out of " << m << " possible\n";
    }
}

// ============================================================================
// RESIDUE FINGERPRINT - AGGREGATE STATISTICS
// ============================================================================

/**
 * Compute and print aggregate statistics for residue pairs across all twin primes.
 * 
 * For each modulus m, count how often each (r1, r2) pair occurs and display
 * the most frequent pairs.
 * 
 * @param twin_primes Vector of all twin prime pairs
 * @param moduli Vector of prime moduli to analyze
 * @param top_n Number of top residue pairs to display per modulus (default: 8)
 */
void print_aggregate_residue_stats(
    const std::vector<TwinPrime>& twin_primes,
    const std::vector<int>& moduli,
    int top_n = 8
) {
    std::cout << "\n" << std::string(70, '=') << "\n";
    std::cout << "AGGREGATE RESIDUE STATISTICS\n";
    std::cout << std::string(70, '=') << "\n";
    
    for (int m : moduli) {
        // Map from (r1, r2) to count
        std::unordered_map<std::pair<int, int>, long long, PairHash> residue_counts;
        long long total_pairs = 0;
        
        // Count residue pairs for this modulus
        for (const auto& tp : twin_primes) {
            if (m >= tp.p1) continue;  // Only consider m < p1
            
            int r1 = tp.p1 % m;
            int r2 = tp.p2 % m;
            
            residue_counts[{r1, r2}]++;
            total_pairs++;
        }
        
        if (total_pairs == 0) continue;
        
        // Convert to vector for sorting
        std::vector<std::pair<std::pair<int, int>, long long>> sorted_residues(
            residue_counts.begin(), residue_counts.end()
        );
        
        // Sort by count descending
        std::sort(sorted_residues.begin(), sorted_residues.end(),
            [](const auto& a, const auto& b) {
                return a.second > b.second;
            }
        );
        
        // Print statistics for this modulus
        std::cout << "\n" << std::string(70, '-') << "\n";
        std::cout << "Modulus m = " << m << "\n";
        std::cout << "Total pairs (with m < p1): " << total_pairs << "\n";
        std::cout << "\n" << std::setw(12) << std::left << "(r1, r2)"
                  << std::setw(15) << std::right << "count"
                  << std::setw(15) << std::right << "percent" << "\n";
        std::cout << std::string(42, '-') << "\n";
        
        // Print top N most frequent residue pairs
        int displayed = 0;
        for (const auto& [residue_pair, count] : sorted_residues) {
            if (displayed >= top_n) break;
            
            double percent = (100.0 * count) / total_pairs;
            std::string residue_str = "(" + std::to_string(residue_pair.first) + 
                                     ", " + std::to_string(residue_pair.second) + ")";
            
            std::cout << std::setw(12) << std::left << residue_str
                      << std::setw(15) << std::right << count
                      << std::setw(14) << std::right << std::fixed << std::setprecision(2)
                      << percent << " %\n";
            
            displayed++;
        }
        
        // Show total unique residue pairs
        std::cout << "\nTotal unique (r1, r2) pairs for m = " << m << ": " 
                  << residue_counts.size() << "\n";
    }
}

// ============================================================================
// TWIN PRIME COUNTING AND HARDY-LITTLEWOOD COMPARISON
// ============================================================================

/**
 * Count twin primes up to x and compare to Hardy-Littlewood conjecture:
 * π₂(x) ~ 2C₂ x / (ln x)²
 * where C₂ = ∏(p≥3) (1 - 1/(p-1)²) ≈ 0.66016118158...
 * 
 * @param twin_primes Vector of all twin prime pairs
 */
void analyze_twin_prime_counting(const std::vector<TwinPrime>& twin_primes) {
    std::cout << "\n" << std::string(70, '=') << "\n";
    std::cout << "TWIN PRIME COUNTING - HARDY-LITTLEWOOD COMPARISON\n";
    std::cout << std::string(70, '=') << "\n";
    std::cout << "\nComparing π₂(x) to Hardy-Littlewood: 2C₂ x / (ln x)²\n";
    std::cout << "where C₂ ≈ 0.66016118158 (twin prime constant)\n\n";
    
    const double C2 = 0.66016118158;
    
    // Analyze at various thresholds
    std::vector<int> thresholds = {1000, 10000, 100000, 1000000};
    
    std::cout << std::setw(12) << std::right << "x"
              << std::setw(12) << std::right << "π₂(x)"
              << std::setw(15) << std::right << "2C₂x/(ln x)²"
              << std::setw(15) << std::right << "Ratio"
              << std::setw(15) << std::right << "log(Ratio)" << "\n";
    std::cout << std::string(70, '-') << "\n";
    
    for (int x : thresholds) {
        // Count twin primes up to x
        long long count = 0;
        for (const auto& tp : twin_primes) {
            if (tp.p1 <= x) count++;
            else break;
        }
        
        if (count == 0 || x < 10) continue;
        
        // Hardy-Littlewood prediction
        double ln_x = std::log(x);
        double hl_prediction = 2.0 * C2 * x / (ln_x * ln_x);
        double ratio = count / hl_prediction;
        double log_ratio = std::log(ratio);
        
        std::cout << std::setw(12) << std::right << x
                  << std::setw(12) << std::right << count
                  << std::setw(15) << std::right << std::fixed << std::setprecision(2)
                  << hl_prediction
                  << std::setw(15) << std::right << std::fixed << std::setprecision(6)
                  << ratio
                  << std::setw(15) << std::right << std::fixed << std::setprecision(6)
                  << log_ratio << "\n";
    }
    
    std::cout << "\n" << std::string(70, '=') << "\n";
    std::cout << "INTERPRETATION:\n";
    std::cout << "  - Ratio → 1 as x → ∞ (Hardy-Littlewood conjecture)\n";
    std::cout << "  - log(Ratio) → 0 as x → ∞\n";
    std::cout << "  - Ratio > 1 means more twin primes than predicted\n";
    std::cout << std::string(70, '=') << "\n\n";
}

// ============================================================================
// RAW INTEGER EQUALITY TEST WITH Z-SCORES
// ============================================================================

/**
 * Test raw integer equality: r2 == r1 + 2 (WITHOUT taking mod m)
 * 
 * This measures how often adding 2 to r1 stays within the same residue interval
 * versus causing a "wrap around" or "carry" when r1 >= m - 2.
 * 
 * This is fundamentally different from modular equality - we're measuring
 * the frequency of overflow/wrap events.
 * 
 * CORRECTED THEORY: Expected wrap rate ≈ 1/(m-2) because:
 * - r1 = 0 is forbidden (p1 divisible by m)
 * - r1 = m-2 is forbidden (p2 = p1+2 would be divisible by m)
 * - Only r1 = m-1 causes wrap
 * - Among (m-2) allowed residue classes, exactly 1 causes wrap
 * 
 * Z-SCORE CALCULATION:
 * - Under null hypothesis (uniform distribution), wrap count follows binomial
 * - Expected: E[wraps] = n · p, where p = 1/(m-2)
 * - Variance: Var[wraps] = n · p · (1-p)
 * - Z = (observed - expected) / sqrt(variance)
 * 
 * @param twin_primes Vector of all twin prime pairs
 * @param moduli Vector of prime moduli to test
 * @param export_csv If true, export results to CSV file
 */
void test_raw_integer_equality_r2_eq_r1_plus_2(
    const std::vector<TwinPrime>& twin_primes,
    const std::vector<int>& moduli,
    bool export_csv = false
) {
    std::cout << "\n" << std::string(70, '=') << "\n";
    std::cout << "TEST: RAW INTEGER EQUALITY r2 == r1 + 2 WITH Z-SCORES\n";
    std::cout << std::string(70, '=') << "\n";
    std::cout << "\nMeasuring: How often does r2 == r1 + 2 as RAW INTEGERS?\n";
    std::cout << "           (Not modular equality - this detects wrap/carry events)\n\n";
    std::cout << "CORRECTED THEORY: Wrap probability ≈ 1/(m-2)\n";
    std::cout << "  - r1 = 0 forbidden (p1 divisible by m)\n";
    std::cout << "  - r1 = m-2 forbidden (p2 divisible by m)\n";
    std::cout << "  - Only r1 = m-1 causes wrap\n";
    std::cout << "  - Among (m-2) allowed residues, exactly 1 wraps\n";
    std::cout << "\nZ-SCORE: Measures deviation in standard deviations from expected\n";
    std::cout << "  - |Z| > 2: statistically significant at 95% level\n";
    std::cout << "  - |Z| > 3: highly significant at 99.7% level\n\n";

    // Prepare CSV file if requested
    std::ofstream csv_file;
    if (export_csv) {
        csv_file.open("wrap_vs_theory.csv");
        if (csv_file.is_open()) {
            csv_file << "m,total_pairs,wrap_pct,expected_wrap_pct,abs_error,rel_error,z_score\n";
        }
    }
    
    // Global statistics for combined z-score
    double sum_z_squared = 0.0;
    int num_moduli_analyzed = 0;

    for (int m : moduli) {
        // Skip small moduli where theory breaks down
        if (m < 7) {
            std::cout << "\n" << std::string(70, '-') << "\n";
            std::cout << "Skipping m = " << m 
                      << " (small mod, theory requires m >= 7)\n";
            continue;
        }

        long long total = 0;
        long long equal_raw = 0;
        long long wrap_events = 0;

        for (const auto& tp : twin_primes) {
            if (m >= tp.p1) continue;  // Only consider m < p1

            int r1 = tp.p1 % m;
            int r2 = tp.p2 % m;

            total++;

            // Raw integer equality (NOT modular)
            if (r2 == r1 + 2) {
                equal_raw++;
            } else {
                wrap_events++;
            }
        }

        if (total == 0) continue;

        double measured_wrap_pct = 100.0 * wrap_events / total;
        double expected_wrap_pct = 100.0 / (m - 2);  // CORRECTED FORMULA
        double abs_error = measured_wrap_pct - expected_wrap_pct;
        double rel_error = abs_error / expected_wrap_pct;  // as fraction
        
        // Z-score calculation
        // Under null hypothesis: wraps ~ Binomial(n, p) where p = 1/(m-2)
        double p = 1.0 / (m - 2);
        double expected_wraps = total * p;
        double variance = total * p * (1.0 - p);
        double std_dev = std::sqrt(variance);
        double z_score = (wrap_events - expected_wraps) / std_dev;
        
        // Accumulate for global test
        sum_z_squared += z_score * z_score;
        num_moduli_analyzed++;

        std::cout << "\n" << std::string(70, '-') << "\n";
        std::cout << "Modulus m = " << m << "\n";
        std::cout << std::string(70, '-') << "\n";
        std::cout << "  Total pairs analyzed   = " << total << "\n";
        std::cout << "  Wrap events            = " << wrap_events 
                  << "  (" << std::fixed << std::setprecision(4) 
                  << measured_wrap_pct << " %)\n";
        std::cout << "  Expected wrap rate     = " 
                  << std::fixed << std::setprecision(4)
                  << expected_wrap_pct << " %  [= 100/(m-2)]\n";
        std::cout << "  Absolute error         = " 
                  << std::showpos << std::fixed << std::setprecision(4)
                  << abs_error << " %" << std::noshowpos << "\n";
        std::cout << "  Relative error         = " 
                  << std::showpos << std::fixed << std::setprecision(4)
                  << (rel_error * 100.0) << " %" << std::noshowpos << "\n";
        std::cout << "  Z-score                = " 
                  << std::showpos << std::fixed << std::setprecision(4)
                  << z_score << std::noshowpos;
        if (std::abs(z_score) > 3.0) {
            std::cout << "  ***";
        } else if (std::abs(z_score) > 2.0) {
            std::cout << "  **";
        }
        std::cout << "\n";

        // Write to CSV if enabled
        if (export_csv && csv_file.is_open()) {
            csv_file << m << ","
                     << total << ","
                     << std::fixed << std::setprecision(6) << measured_wrap_pct << ","
                     << expected_wrap_pct << ","
                     << abs_error << ","
                     << rel_error << ","
                     << z_score << "\n";
        }
    }

    if (export_csv && csv_file.is_open()) {
        csv_file.close();
        std::cout << "\n" << std::string(70, '=') << "\n";
        std::cout << "CSV export complete: wrap_vs_theory.csv\n";
        std::cout << std::string(70, '=') << "\n";
    }
    
    // Global Z-score test
    if (num_moduli_analyzed > 0) {
        // Global test statistic: sum of squared z-scores follows chi-square distribution
        // with num_moduli_analyzed degrees of freedom
        double global_chi_square = sum_z_squared;
        double mean_z_squared = sum_z_squared / num_moduli_analyzed;
        
        std::cout << "\n" << std::string(70, '=') << "\n";
        std::cout << "GLOBAL Z-SCORE TEST\n";
        std::cout << std::string(70, '=') << "\n";
        std::cout << "  Number of moduli tested     = " << num_moduli_analyzed << "\n";
        std::cout << "  Sum of Z²                   = " << std::fixed << std::setprecision(4)
                  << global_chi_square << "\n";
        std::cout << "  Mean Z²                     = " << std::fixed << std::setprecision(4)
                  << mean_z_squared << "\n";
        std::cout << "  Expected mean Z² (null hyp) = 1.0000\n";
        std::cout << "\nINTERPRETATION:\n";
        std::cout << "  - Under null hypothesis, sum(Z²) ~ χ²(" << num_moduli_analyzed << ")\n";
        std::cout << "  - Expected sum(Z²) = " << num_moduli_analyzed << "\n";
        std::cout << "  - Mean Z² significantly > 1 suggests systematic deviation\n";
        std::cout << "  - Mean Z² significantly < 1 also suggests deviation\n";
        std::cout << std::string(70, '=') << "\n";
    }

    std::cout << "\n" << std::string(70, '=') << "\n";
    std::cout << "INTERPRETATION:\n";
    std::cout << "  - Wrap events occur when r1 = m-1 (only allowed high residue)\n";
    std::cout << "  - For uniform distribution: Pr(wrap) ≈ 1/(m-2)\n";
    std::cout << "  - As m increases, wrap probability → 0\n";
    std::cout << "  - Negative Z-scores suggest twin primes avoid r1 = m-1\n";
    std::cout << "  - ** = significant at 95%, *** = significant at 99.7%\n";
    std::cout << std::string(70, '=') << "\n\n";
}

// ============================================================================
// CHI-SQUARE UNIFORMITY TEST FOR RESIDUES
// ============================================================================

/**
 * Test uniformity of twin prime residues using chi-square goodness-of-fit.
 * 
 * For each modulus m, we test whether the distribution of r1 values among
 * allowed residue classes {1, 2, ..., m-3, m-1} is uniform.
 * 
 * Note: r1 = 0 and r1 = m-2 are forbidden.
 * 
 * @param twin_primes Vector of all twin prime pairs
 * @param moduli Vector of prime moduli to test
 */
void test_residue_uniformity_chi_square(
    const std::vector<TwinPrime>& twin_primes,
    const std::vector<int>& moduli
) {
    std::cout << "\n" << std::string(70, '=') << "\n";
    std::cout << "CHI-SQUARE UNIFORMITY TEST FOR RESIDUES\n";
    std::cout << std::string(70, '=') << "\n";
    std::cout << "\nTesting: Are twin prime r1 residues uniformly distributed?\n";
    std::cout << "Null hypothesis: r1 uniform over allowed residues {1,2,...,m-3,m-1}\n\n";
    
    for (int m : moduli) {
        // Only test reasonable-sized moduli
        if (m < 7 || m > 100) continue;
        
        // Count occurrences of each r1 value
        std::map<int, long long> r1_counts;
        long long total = 0;
        
        for (const auto& tp : twin_primes) {
            if (m >= tp.p1) continue;
            
            int r1 = tp.p1 % m;
            r1_counts[r1]++;
            total++;
        }
        
        if (total == 0) continue;
        
        // Number of allowed residue classes (excluding 0 and m-2)
        int num_allowed = m - 2;
        double expected_per_class = static_cast<double>(total) / num_allowed;
        
        // Compute chi-square statistic
        double chi_square = 0.0;
        for (int r = 0; r < m; ++r) {
            // Skip forbidden residues
            if (r == 0 || r == m - 2) {
                if (r1_counts[r] > 0) {
                    std::cout << "WARNING: Found r1 = " << r << " for m = " << m << "\n";
                }
                continue;
            }
            
            long long observed = r1_counts[r];
            double diff = observed - expected_per_class;
            chi_square += (diff * diff) / expected_per_class;
        }
        
        // Degrees of freedom = num_allowed - 1
        int df = num_allowed - 1;
        
        std::cout << "\n" << std::string(70, '-') << "\n";
        std::cout << "Modulus m = " << m << "\n";
        std::cout << std::string(70, '-') << "\n";
        std::cout << "  Total pairs              = " << total << "\n";
        std::cout << "  Allowed residue classes  = " << num_allowed << "\n";
        std::cout << "  Expected per class       = " << std::fixed << std::setprecision(2)
                  << expected_per_class << "\n";
        std::cout << "  Chi-square statistic     = " << std::fixed << std::setprecision(4)
                  << chi_square << "\n";
        std::cout << "  Degrees of freedom       = " << df << "\n";
        std::cout << "  Expected χ² (null hyp)   ≈ " << df << "\n";
        
        // Rough significance test
        // Critical values: χ²(df, 0.05) ≈ df + 2*sqrt(2*df) for large df
        double critical_95 = df + 2.0 * std::sqrt(2.0 * df);
        std::cout << "  Critical value (95%)     ≈ " << std::fixed << std::setprecision(2)
                  << critical_95;
        if (chi_square > critical_95) {
            std::cout << "  **REJECT**";
        } else {
            std::cout << "  (accept)";
        }
        std::cout << "\n";
    }
    
    std::cout << "\n" << std::string(70, '=') << "\n";
    std::cout << "INTERPRETATION:\n";
    std::cout << "  - χ² ≈ df suggests uniform distribution (null hypothesis holds)\n";
    std::cout << "  - χ² >> df suggests non-uniform distribution (bias detected)\n";
    std::cout << "  - High χ² often indicates avoidance of certain residue classes\n";
    std::cout << std::string(70, '=') << "\n\n";
}

// ============================================================================
// MENU SYSTEM
// ============================================================================

/**
 * Display the interactive menu and get user selection.
 * 
 * @return User's menu choice (1-10)
 */
int display_menu() {
    std::cout << "\n" << std::string(70, '=') << "\n";
    std::cout << "TWIN PRIME RESIDUE ANALYSIS - MENU\n";
    std::cout << std::string(70, '=') << "\n\n";
    
    std::cout << "Choose analysis to perform:\n\n";
    std::cout << "  1. Sample Fingerprints Only\n";
    std::cout << "     (Show detailed residue tables for first 5 twin primes)\n\n";
    
    std::cout << "  2. Residue Sum Analysis Only\n";
    std::cout << "     (Analyze distribution of (r1 + r2) mod m)\n\n";
    
    std::cout << "  3. Aggregate Residue Statistics Only\n";
    std::cout << "     (Show most frequent (r1, r2) pairs for each modulus)\n\n";
    
    std::cout << "  4. Raw Integer Equality Test with Z-scores\n";
    std::cout << "     (Measure wrap/carry events with statistical significance)\n\n";
    
    std::cout << "  5. Chi-Square Uniformity Test\n";
    std::cout << "     (Test if r1 residues are uniformly distributed)\n\n";
    
    std::cout << "  6. Twin Prime Counting (Hardy-Littlewood)\n";
    std::cout << "     (Compare π₂(x) to 2C₂ x/(ln x)²)\n\n";
    
    std::cout << "  7. Raw Wrap vs Theory CSV Export\n";
    std::cout << "     (Export wrap statistics with z-scores to CSV)\n\n";
    
    std::cout << "  8. Full Statistical Analysis\n";
    std::cout << "     (Options 4, 5, 6: wraps + chi-square + counting)\n\n";
    
    std::cout << "  9. Complete Analysis (All sections)\n";
    std::cout << "     (Options 1-6: everything)\n\n";
    
    std::cout << "  10. Exit\n\n";
    
    std::cout << std::string(70, '=') << "\n";
    std::cout << "Enter your choice (1-10): ";
    
    int choice;
    std::cin >> choice;
    
    return choice;
}

// ============================================================================
// MAIN EXECUTION
// ============================================================================

int main() {
    const int MAX_PRIME = 1000000;
    const int MAX_MODULUS = 1000;
    
    // Display menu and get user choice
    int choice = display_menu();
    
    if (choice == 10) {
        std::cout << "\nExiting program.\n";
        return 0;
    }
    
    if (choice < 1 || choice > 10) {
        std::cerr << "\nInvalid choice. Exiting.\n";
        return 1;
    }
    
    // Set up output file
    std::ofstream output_file("twin_prime_residue_analysis.txt");
    if (!output_file.is_open()) {
        std::cerr << "Error: Could not create output file!\n";
        return 1;
    }
    
    // Redirect cout to file
    std::streambuf* console_buffer = std::cout.rdbuf();
    std::cout.rdbuf(output_file.rdbuf());
    
    std::cout << std::string(70, '=') << "\n";
    std::cout << "TWIN PRIME RESIDUE ANALYSIS\n";
    std::cout << std::string(70, '=') << "\n";
    std::cout << "\nConfiguration:\n";
    std::cout << "  MAX_PRIME   = " << MAX_PRIME << "\n";
    std::cout << "  MAX_MODULUS = " << MAX_MODULUS << "\n";
    
    // Step 1: Generate all primes up to MAX_PRIME
    std::cout << "\n[1/4] Generating primes up to " << MAX_PRIME << "...\n";
    auto primes = sieve_primes(MAX_PRIME);
    std::cout << "      Found " << primes.size() << " primes\n";
    
    // Step 2: Find twin primes
    std::cout << "\n[2/4] Finding twin prime pairs (p1 <= " << MAX_PRIME << ")...\n";
    auto twin_primes = find_twin_primes(primes, MAX_PRIME);
    std::cout << "      Found " << twin_primes.size() << " twin prime pairs\n";
    
    if (twin_primes.empty()) {
        std::cout << "\nNo twin primes found. Check configuration.\n";
        std::cout.rdbuf(console_buffer);
        output_file.close();
        return 1;
    }
    
    // Step 3: Generate small prime moduli
    std::cout << "\n[3/4] Generating prime moduli up to " << MAX_MODULUS << "...\n";
    auto moduli = small_prime_moduli(primes, MAX_MODULUS);
    std::cout << "      Found " << moduli.size() << " prime moduli\n";
    
    // Step 4: Run selected analysis
    std::cout << "\n[4/4] Running selected analysis...\n";
    
    // Perform analysis based on user choice
    switch (choice) {
        case 1:
            print_sample_fingerprints(twin_primes, moduli, 5);
            break;
        
        case 2:
            print_residue_sum_analysis(twin_primes, moduli);
            break;
        
        case 3:
            print_aggregate_residue_stats(twin_primes, moduli, 8);
            break;
        
        case 4:
            test_raw_integer_equality_r2_eq_r1_plus_2(twin_primes, moduli, false);
            break;
        
        case 5:
            test_residue_uniformity_chi_square(twin_primes, moduli);
            break;
        
        case 6:
            analyze_twin_prime_counting(twin_primes);
            break;
        
        case 7:
            // CSV export for wrap vs theory
            test_raw_integer_equality_r2_eq_r1_plus_2(twin_primes, moduli, true);
            break;
        
        case 8:
            // Full statistical analysis
            test_raw_integer_equality_r2_eq_r1_plus_2(twin_primes, moduli, false);
            test_residue_uniformity_chi_square(twin_primes, moduli);
            analyze_twin_prime_counting(twin_primes);
            break;
        
        case 9:
            // Complete analysis - all sections
            print_sample_fingerprints(twin_primes, moduli, 5);
            print_residue_sum_analysis(twin_primes, moduli);
            print_aggregate_residue_stats(twin_primes, moduli, 8);
            test_raw_integer_equality_r2_eq_r1_plus_2(twin_primes, moduli, false);
            test_residue_uniformity_chi_square(twin_primes, moduli);
            analyze_twin_prime_counting(twin_primes);
            break;
    }
    
    // Final summary
    std::cout << "\n" << std::string(70, '=') << "\n";
    std::cout << "ANALYSIS COMPLETE\n";
    std::cout << std::string(70, '=') << "\n";
    std::cout << "\nSummary:\n";
    std::cout << "  Total twin primes analyzed: " << twin_primes.size() << "\n";
    std::cout << "  Prime moduli used: " << moduli.size() << "\n";
    std::cout << "  First twin prime: (" << twin_primes.front().p1 
              << ", " << twin_primes.front().p2 << ")\n";
    std::cout << "  Last twin prime: (" << twin_primes.back().p1 
              << ", " << twin_primes.back().p2 << ")\n";
    std::cout << "\n" << std::string(70, '=') << "\n\n";
    
    // Restore console output and close file
    std::cout.rdbuf(console_buffer);
    output_file.close();
    
    // Print to console only
    std::cout << "\n" << std::string(70, '=') << "\n";
    std::cout << "Analysis complete!\n";
    std::cout << "Full results saved to: twin_prime_residue_analysis.txt\n";
    std::cout << std::string(70, '=') << "\n\n";
    
    return 0;
}
