# Advanced Expression Worksheet

**Analytic Number Theory & Combinatorics**

**Instructions**: These expressions appear in research-level mathematics. Identify all functions, understand divisibility conditions, and parse complex iteration patterns.

---

## Expression 1: Dirichlet Convolution

$$(f * g)(n) = \sum_{d \mid n} f(d) \cdot g\left(\frac{n}{d}\right)$$

### Arithmetic Functions
- **f**: ___________________
- **g**: ___________________
- **\***: ___________________

### Divisibility & Iteration
- **d | n**: ___________________
- **Sum range**: ___________________

### Purpose
_____________________________________________________________

### Rewrite in Words
_____________________________________________________________

_____________________________________________________________

---

## Expression 2: Möbius Function Identity

$$\sum_{d \mid n} \mu(d) = \begin{cases} 1 & \text{if } n = 1 \\ 0 & \text{if } n > 1 \end{cases}$$

### Functions
- **μ(d)**: ___________________
- **Cases**: ___________________

### Key Property
_____________________________________________________________

### Rewrite in Words
_____________________________________________________________

_____________________________________________________________

---

## Expression 3: Prime Number Theorem

$$\pi(x) \sim \frac{x}{\log x}$$

### Functions
- **π(x)**: ___________________
- **~**: ___________________
- **log x**: ___________________

### Asymptotic Meaning
_____________________________________________________________

### Rewrite in Words
_____________________________________________________________

_____________________________________________________________

---

## Expression 4: Euler Product Formula

$$\sum_{n=1}^{\infty} \frac{1}{n^s} = \prod_{p \text{ prime}} \frac{1}{1 - p^{-s}}$$

### LHS vs RHS
- **Zeta function (LHS)**: ___________________
- **Euler product (RHS)**: ___________________
- **s**: ___________________

### Fundamental Connection
_____________________________________________________________

### Rewrite in Words
_____________________________________________________________

_____________________________________________________________

---

## Expression 5: Von Mangoldt Sieve Sum

$$\sum_{n \leq x} \Lambda(n) = \sum_{n \leq x} \sum_{d \mid n} \mu(d) \log\left(\frac{n}{d}\right)$$

### Functions
- **Λ(n)**: ___________________
- **μ(d)**: ___________________
- **Double sum structure**: ___________________

### Sieve Interpretation
_____________________________________________________________

### Rewrite in Words
_____________________________________________________________

_____________________________________________________________

---

## Expression 6: Ramanujan Sum

$$c_q(n) = \sum_{\substack{1 \leq a \leq q \\ \gcd(a,q)=1}} e^{2\pi i an/q}$$

### Functions & Constraints
- **c_q(n)**: ___________________
- **gcd(a,q)=1**: ___________________
- **e^{2πian/q}**: ___________________

### Summation Condition
_____________________________________________________________

### Rewrite in Words
_____________________________________________________________

_____________________________________________________________

---

## Expression 7: Chebyshev Theta Function

$$\vartheta(x) = \sum_{p \leq x} \log p$$

### Functions
- **ϑ(x)**: ___________________
- **Sum over primes**: ___________________
- **log p**: ___________________

### Analytic Purpose
_____________________________________________________________

### Rewrite in Words
_____________________________________________________________

_____________________________________________________________

---

## Expression 8: Fourier Transform

$$\hat{f}(\xi) = \int_{-\infty}^{\infty} f(x) e^{-2\pi i x \xi} \, dx$$

### Transform Components
- **f̂(ξ)**: ___________________
- **e^{-2πixξ}**: ___________________
- **Integration variable**: ___________________

### Domain Transformation
_____________________________________________________________

### Rewrite in Words
_____________________________________________________________

_____________________________________________________________

---

## Expression 9: Legendre Symbol

$$\left(\frac{a}{p}\right) = a^{(p-1)/2} \pmod{p}$$

### Number Theory Notation
- **(a/p)**: ___________________
- **≡ (mod p)**: ___________________
- **a^{(p-1)/2}**: ___________________

### Quadratic Residue Test
_____________________________________________________________

### Rewrite in Words
_____________________________________________________________

_____________________________________________________________

---

## Expression 10: Generating Function Identity

$$\sum_{n=0}^{\infty} a_n x^n = \frac{1}{1-x}$$

### Series Components
- **a_n**: ___________________
- **Geometric series**: ___________________
- **Convergence**: ___________________

### Combinatorial Interpretation
_____________________________________________________________

### Rewrite in Words
_____________________________________________________________

_____________________________________________________________

---

## Expression 11: Riemann Zeta Function

$$\zeta(s) = \sum_{n=1}^{\infty} \frac{1}{n^s}, \quad \Re(s) > 1$$

### Functions
- **ζ(s)**: ___________________
- **s**: ___________________
- **ℜ(s) > 1**: ___________________

### Convergence Domain
_____________________________________________________________

### Rewrite in Words
_____________________________________________________________

_____________________________________________________________

---

## Expression 12: Dirichlet's Divisor Problem

$$\sum_{n \leq x} d(n) = x \log x + (2\gamma - 1)x + O(x^{1/2})$$

### Functions
- **d(n)**: ___________________
- **γ**: ___________________
- **O(x^{1/2})**: ___________________

### Asymptotic Expansion
_____________________________________________________________

### Rewrite in Words
_____________________________________________________________

_____________________________________________________________

---

## Expression 13: Inclusion-Exclusion Principle

$$\left|\bigcup_{i=1}^{n} A_i\right| = \sum_{k=1}^{n} (-1)^{k+1} \sum_{|S|=k} \left|\bigcap_{i \in S} A_i\right|$$

### Combinatorial Structure
- **⋃**: ___________________
- **(-1)^{k+1}**: ___________________
- **|S|=k**: ___________________

### Alternating Sum Pattern
_____________________________________________________________

### Rewrite in Words
_____________________________________________________________

_____________________________________________________________

---

## Expression 14: Stirling Numbers (Second Kind)

$$x^n = \sum_{k=0}^{n} \left\{\begin{matrix} n \\ k \end{matrix}\right\} \binom{x}{k} k!$$

### Functions
- **{n k}** (Stirling): ___________________
- **C(x,k)**: ___________________
- **k!**: ___________________

### Combinatorial Meaning
_____________________________________________________________

### Rewrite in Words
_____________________________________________________________

_____________________________________________________________

---

## Expression 15: Mellin Transform

$$\mathcal{M}\{f\}(s) = \int_0^{\infty} x^{s-1} f(x) \, dx$$

### Transform Components
- **𝓜{f}(s)**: ___________________
- **x^{s-1}**: ___________________
- **Integration domain**: ___________________

### Analytic Use
_____________________________________________________________

### Rewrite in Words
_____________________________________________________________

_____________________________________________________________

---

## Expression 16: Prime Omega Function

$$\Omega(n) = \sum_{p^k \| n} k$$

### Functions
- **Ω(n)**: ___________________
- **p^k || n**: ___________________
- **Sum over prime powers**: ___________________

### Counting What?
_____________________________________________________________

### Rewrite in Words
_____________________________________________________________

_____________________________________________________________

---

## Expression 17: Möbius Inversion

$$g(n) = \sum_{d \mid n} f(d) \iff f(n) = \sum_{d \mid n} \mu\left(\frac{n}{d}\right) g(d)$$

### Functions
- **f, g**: ___________________
- **⇔**: ___________________
- **μ**: ___________________

### Inverse Relationship
_____________________________________________________________

### Rewrite in Words
_____________________________________________________________

_____________________________________________________________

---

## Expression 18: Liouville Lambda Function

$$\lambda(n) = (-1)^{\Omega(n)}$$

### Functions
- **λ(n)**: ___________________
- **Ω(n)**: ___________________
- **(-1)^{...}**: ___________________

### Multiplicative Property
_____________________________________________________________

### Rewrite in Words
_____________________________________________________________

_____________________________________________________________

---

## Expression 19: Selberg Sieve Weight

$$\lambda_d = \mu(d) \sum_{\substack{e \mid P(z)/d \\ e < y}} \mu(e)$$

### Sieve Components
- **λ_d**: ___________________
- **P(z)**: ___________________
- **Nested divisor sum**: ___________________

### Sieve Purpose
_____________________________________________________________

### Rewrite in Words
_____________________________________________________________

_____________________________________________________________

---

## Expression 20: Catalan Numbers

$$C_n = \frac{1}{n+1}\binom{2n}{n} = \frac{(2n)!}{(n+1)! \, n!}$$

### Components
- **C_n**: ___________________
- **Normalization factor**: ___________________
- **Binomial form**: ___________________

### Combinatorial Interpretation
_____________________________________________________________

### Rewrite in Words
_____________________________________________________________

_____________________________________________________________

---

## Reference: Common Number Theory Functions

| Symbol | Name | Definition |
|--------|------|------------|
| μ(n) | Möbius function | 1 if n squarefree with even # primes, -1 if odd, 0 otherwise |
| Λ(n) | von Mangoldt | log p if n=p^k, else 0 |
| π(x) | Prime counting | Number of primes ≤ x |
| ϑ(x) | Chebyshev theta | ∑_{p≤x} log p |
| ζ(s) | Riemann zeta | ∑_{n≥1} 1/n^s |
| d(n) | Divisor function | Number of divisors of n |
| Ω(n) | Prime omega | Count prime factors with multiplicity |
| λ(n) | Liouville | (-1)^{Ω(n)} |
| c_q(n) | Ramanujan sum | Exponential sum over coprime residues |

---

## Advanced Practice Tips

1. **Divisor sums**: Always clarify the range (all divisors d|n)
2. **Multiplicative functions**: Look for products over primes
3. **Asymptotic notation**: ~ means ratio → 1, O(...) bounds growth
4. **Complex exponentials**: e^{2πi...} are roots of unity in number theory
5. **Indicator/characteristic functions**: 𝟙 or χ filter summation terms
