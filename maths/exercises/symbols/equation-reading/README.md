# Micro-Exercises for Reading Mathematical Expressions

## Purpose

This training module helps you develop fluency in **reading, parsing, and understanding mathematical notation** through deliberate practice. Rather than passively reading equations, you'll actively decode their structure, identify components, and translate between symbolic and verbal forms.

## How to Use These Drills

### Daily Practice Routine (5-10 minutes)
1. **Pick a worksheet** based on your current comfort level (beginner/intermediate/advanced)
2. **Work through 2-3 expressions** per session
3. **Focus on accuracy over speed** - the goal is to build mental models
4. **Use the template** (`templates/rewrite.md`) to structure your work
5. **Run random drills** using `python utils/generate_drill.py` for variety

### Progression Path
- **Beginner**: Start here if you struggle with complex nested notation
- **Intermediate**: Move here when you can fluently parse sums, products, and conditions
- **Advanced**: Tackle these when ready for research-level number theory and combinatorics

## 10 Beginner Examples

### 1. Simple Summation
$$\sum_{i=1}^{n} i$$

**Read as**: "The sum from i equals 1 to n of i"

---

### 2. Function Composition
$$f(g(x))$$

**Read as**: "f of g of x" or "f composed with g, evaluated at x"

---

### 3. Set Builder Notation
$$\{x \in \mathbb{R} : x > 0\}$$

**Read as**: "The set of all real numbers x such that x is greater than zero"

---

### 4. Factorial
$$n!$$

**Read as**: "n factorial" (the product of all positive integers up to n)

---

### 5. Absolute Value
$$|x|$$

**Read as**: "The absolute value of x" or "the magnitude of x"

---

### 6. Simple Product
$$\prod_{k=1}^{m} k$$

**Read as**: "The product from k equals 1 to m of k"

---

### 7. Square Root
$$\sqrt{x^2 + y^2}$$

**Read as**: "The square root of x squared plus y squared"

---

### 8. Basic Limit
$$\lim_{x \to 0} f(x)$$

**Read as**: "The limit as x approaches zero of f of x"

---

### 9. Binomial Coefficient
$$\binom{n}{k}$$

**Read as**: "n choose k" (the number of ways to choose k items from n)

---

### 10. Floor Function
$$\lfloor x \rfloor$$

**Read as**: "The floor of x" (the greatest integer less than or equal to x)

---

## 10 Intermediate Examples

### 1. Conditional Sum
$$\sum_{i=1}^{n} a_i \cdot \mathbb{1}_{i \text{ is even}}$$

**Read as**: "The sum from i equals 1 to n of a sub i times the indicator that i is even"

---

### 2. Double Summation
$$\sum_{i=1}^{n} \sum_{j=1}^{m} a_{ij}$$

**Read as**: "The sum over i from 1 to n of the sum over j from 1 to m of a sub ij"

---

### 3. Piecewise Function
$$f(x) = \begin{cases} x^2 & \text{if } x \geq 0 \\ -x & \text{if } x < 0 \end{cases}$$

**Read as**: "f of x equals x squared when x is non-negative, and negative x when x is negative"

---

### 4. Expected Value
$$\mathbb{E}[X] = \sum_{x} x \cdot P(X = x)$$

**Read as**: "The expected value of X equals the sum over all x of x times the probability that X equals x"

---

### 5. Product with Condition
$$\prod_{p \leq x, \, p \text{ prime}} \left(1 - \frac{1}{p}\right)$$

**Read as**: "The product over all primes p up to x of the quantity 1 minus 1 over p"

---

### 6. L² Norm
$$\|x\|_2 = \sqrt{\sum_{i=1}^{n} x_i^2}$$

**Read as**: "The L-two norm of x equals the square root of the sum from i equals 1 to n of x sub i squared"

---

### 7. Probability Density
$$\int_{-\infty}^{\infty} f(x) \, dx = 1$$

**Read as**: "The integral from negative infinity to positive infinity of f of x dx equals one"

---

### 8. Summation with Two Conditions
$$\sum_{\substack{1 \leq i \leq n \\ i \text{ odd}}} i^2$$

**Read as**: "The sum over all i from 1 to n where i is odd, of i squared"

---

### 9. Binomial Expansion
$$(a + b)^n = \sum_{k=0}^{n} \binom{n}{k} a^{n-k} b^k$$

**Read as**: "a plus b to the n equals the sum from k equals 0 to n of n choose k times a to the n minus k times b to the k"

---

### 10. Conditional Probability
$$P(A|B) = \frac{P(A \cap B)}{P(B)}$$

**Read as**: "The probability of A given B equals the probability of A intersect B divided by the probability of B"

---

## 10 Advanced Examples

### 1. Dirichlet Convolution
$$(f * g)(n) = \sum_{d \mid n} f(d) \cdot g\left(\frac{n}{d}\right)$$

**Read as**: "The Dirichlet convolution of f and g at n equals the sum over all divisors d of n, of f of d times g of n over d"

---

### 2. Möbius Function Identity
$$\sum_{d \mid n} \mu(d) = \begin{cases} 1 & \text{if } n = 1 \\ 0 & \text{if } n > 1 \end{cases}$$

**Read as**: "The sum of the Möbius function over all divisors of n equals 1 if n is 1, and 0 otherwise"

---

### 3. Prime Number Theorem Approximation
$$\pi(x) \sim \frac{x}{\log x}$$

**Read as**: "The prime counting function at x is asymptotic to x over log x"

---

### 4. Euler Product Formula
$$\sum_{n=1}^{\infty} \frac{1}{n^s} = \prod_{p \text{ prime}} \frac{1}{1 - p^{-s}}$$

**Read as**: "The sum from n equals 1 to infinity of 1 over n to the s equals the product over all primes p of 1 over 1 minus p to the negative s"

---

### 5. Sieve Weight Sum
$$\sum_{n \leq x} \Lambda(n) = \sum_{n \leq x} \sum_{d \mid n} \mu(d) \log\left(\frac{n}{d}\right)$$

**Read as**: "The sum of the von Mangoldt function up to x equals the double sum over n up to x and divisors d of n, of Möbius of d times log of n over d"

---

### 6. Ramanujan Sum
$$c_q(n) = \sum_{\substack{1 \leq a \leq q \\ \gcd(a,q)=1}} e^{2\pi i an/q}$$

**Read as**: "The Ramanujan sum c sub q of n equals the sum over all a from 1 to q coprime to q, of e to the 2 pi i a n over q"

---

### 7. Chebyshev Theta Function
$$\vartheta(x) = \sum_{p \leq x} \log p$$

**Read as**: "Theta of x equals the sum over all primes p up to x of log p"

---

### 8. Fourier Transform
$$\hat{f}(\xi) = \int_{-\infty}^{\infty} f(x) e^{-2\pi i x \xi} \, dx$$

**Read as**: "The Fourier transform of f at xi equals the integral from negative infinity to positive infinity of f of x times e to the negative 2 pi i x xi dx"

---

### 9. Legendre Symbol
$$\left(\frac{a}{p}\right) = a^{(p-1)/2} \pmod{p}$$

**Read as**: "The Legendre symbol of a over p equals a to the p minus 1 over 2, modulo p"

---

### 10. Generating Function
$$\sum_{n=0}^{\infty} a_n x^n = \frac{1}{1-x}$$

**Read as**: "The sum from n equals 0 to infinity of a sub n times x to the n equals 1 over 1 minus x"

---

## Files in This Module

- **README.md** (this file) - Overview and examples
- **drills.json** - Structured drill database
- **beginner.md** - 20 beginner worksheet problems
- **intermediate.md** - 20 intermediate worksheet problems  
- **advanced.md** - 20 advanced worksheet problems
- **utils/generate_drill.py** - Random drill generator script
- **templates/rewrite.md** - Blank template for expression analysis

## Tips for Success

1. **Say it out loud** - Verbalize each symbol as you read
2. **Identify the skeleton** - What's the main operation? (sum, product, function, etc.)
3. **Parse inside-out** - Start with innermost expressions
4. **Note what varies** - Which symbols are indices, which are fixed?
5. **Check dimensions** - What type of object does the expression produce?
6. **Build intuition** - What does this expression *count* or *measure*?

## Progress Tracking

Create a local file `progress.txt` to log your work:
```
2025-11-29: Completed beginner.md problems 1-5
2025-11-30: Advanced drill #3 - struggled with Dirichlet convolution
```

Good luck, and remember: **fluency comes from repetition!**
