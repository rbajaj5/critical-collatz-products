# Denominators of primitive critical Collatz products

[Five-page proof draft](Critical-Products.pdf) · [LaTeX source](Critical-Products.tex) · [Plasma AI’s L14456, part (1)](https://github.com/plasma-ai/collatz/blob/e501190a82635e166e47e06e713026508bd8f32d/wiki/theory/g0_cycles/L14456_critical_products_and_cancellation/_index.md)

How small can the denominator of a rational Collatz cycle be? For one family of parity words, Plasma AI gets a lower bound by comparing two rotations. This draft proposes a stronger bound under the same hypotheses by comparing several rotations at once.

Let $n$ be the period and $q$ the reduced denominator of the rational starting value. The quantity $\log_2 q$ measures the size of the denominator in bits.

| Estimate for primitive critical products | Bound on $\log_2 q$ |
| --- | --- |
| Plasma AI, L14456(1) | $\displaystyle \gg \sqrt n\,\ln n$ |
| **Proposed lower bound** | $\displaystyle \gg \sqrt n\,\frac{(\ln n)^{3/2}}{\ln\ln n}$ |
| Plasma AI’s examples of unbounded length | $\displaystyle \ll \sqrt n\,\frac{(\ln n)^3}{(\ln\ln n)^2}$ |

The proposed gain is a factor of $\sqrt{\ln n}/\ln\ln n$ in the lower bound. The power of $n$ stays at $1/2$. A gap to the examples remains.

**Scope.** The binary word must be primitive, meaning it is not a repetition of a shorter word. It has exactly $\lfloor n\log_3 2\rfloor$ ones. It uses both of two neighboring Christoffel blocks, either both lower or both upper. Their length and weight vectors have determinant $\pm1$, and both slopes are below $\log_3 2$. Page 1 gives the definitions. The argument has no conclusion for arbitrary parity words and leaves the integer Collatz conjecture open.

## Related work by Muralidhara Subbarao

In [Report I, Theorem 1.1](https://github.com/muralisubbarao2/Collatzs-Conjecture-PlasmaAI-results-extended/blob/f898b0768b14ac7eac11c514b0347a1e08967399/Ram-Collatz-Plasma-I-Signed-Cycles.pdf), Muralidhara Subbarao excludes integer cycles for products of Christoffel words with at least two distinct slopes on the same side of the critical slope, all lower or all upper. Theorem 6.1 gives a quantitative denominator estimate for lower words in terms of the longest block length $L$. [Plasma AI’s L15019](https://github.com/plasma-ai/collatz/blob/e501190a82635e166e47e06e713026508bd8f32d/wiki/theory/g0_cycles/L15019_mixed_christoffel_words/_index.md) treats both conventions and strengthens the asymptotic estimate.

The estimates answer different questions. A single very long block can make the $L$-based estimate stronger. For the more restricted family in L14456(1), this draft asks what can be guaranteed uniformly in the full period $n$, even when every block is short compared with $n$.

## The precise change to Plasma AI’s proof

In [“Two cuts”](https://github.com/plasma-ai/collatz/blob/e501190a82635e166e47e06e713026508bd8f32d/wiki/theory/g0_cycles/L14456_critical_products_and_cancellation/_proof.md#two-cuts), Plasma AI starts the same word at different block boundaries. The resulting integers $A_i$ all share an odd divisor $G$, the cancellation factor in the return fraction. Comparing two cuts cancels the contributions of a common prefix.

The extra freedom is to pair up contributions **differently at each prefix length**. Even when no pair agrees for long, a signed sum such as $A_0+A_1-A_2-A_3$ can cancel several successive terms. A nonzero sum $Z$ gives the bound

$$
q\geq \frac{D\,2^{v_2(Z)}}{|Z|},\qquad D=2^n-3^k,
$$

where $k$ is the number of ones and $v_2(Z)$ counts the factors of two in $Z$.

### A 509-step example

Use blocks of slopes $41/65$ and $29/46$ in the order `aababaabb`. Label the five starts of block `a` from zero. The table counts intervening `b` blocks after each start on the way to the next $p$ occurrences of `a`.

| $p$ | Positive cuts 0 and 1 | Negative cuts 2 and 3 | What survives |
| --- | --- | --- | --- |
| 0 | 0, 0 | 0, 0 | Nothing |
| 1 | 0, 1 | 1, 0 | Nothing |
| 2 | 1, 2 | 1, 2 | Nothing |
| 3 | 2, 2 | 3, 2 | First unmatched term at exponent $3\cdot65+2\cdot46=287$ |

The best integer lower bound from a single difference among the nine block boundaries has **289 bits**. The four-cut sum gives **355 bits**. The exact denominator has **507 bits**. This comparison uses the displayed inequality for both methods.

## How the proof goes beyond the example

1. **Pages 2–3.** If the denominator were small, short integer relations cancelling the first few prefix counts would have to vanish exactly. Separation of exponents then forces those relations to persist for much longer. This bounds the rank of the prefix data.
2. **Page 4.** Recording a count $j$ by a formal power $z^j$ turns the rank bound into a short recurrence. Its monomial solutions have exponents that are affine on residue classes.
3. **Page 5.** A short period would repeat enough gaps to trigger Plasma AI’s two-cut estimate. A long period requires more Fourier frequencies than the recurrence permits.

The [cyclotomic note in the Supercongruence project](https://github.com/rbajaj5/a183068-supercongruence/blob/e6955c6a329a713e7ed7b3f1dca165f587131c90/related-results/QCalculusCyclotomicSupercongruences.md) motivated keeping track of individual orders of roots of unity. Here the orders encode the period of a finite coloring. This is a methodological connection. The proposed denominator bound uses no Apéry or cycle-count supercongruence.

## Reproduce the checks

Run with Python 3.10 or newer and the standard library.

```sh
python3 check_example.py
python3 check_primitive.py
```

- [check_example.py](check_example.py) constructs the rational start, follows the parity rule for all 509 steps, checks the least period and recovers the cut values independently of the search code.
- [check_primitive.py](check_primitive.py) uses the same two slopes. It enumerates primitive cyclic lists of four through eight gaps in $\{0,1,2\}$, keeps critical primitive products and tests both block conventions. It compares disjoint pairs whose prefix multisets agree for $p=0,1,2$.

The search covers 1,304 gap lists in two conventions. Of 11,344 nonzero comparisons with four distinct cuts, 646 improve on the best pair for that case. Counts include both conventions, which give identical statistics. In each convention, 323 improvements occur across 228 of the 1,304 lists. Each case can contribute several comparisons.

To rebuild the PDF, run `pdflatex Critical-Products.tex` twice with a TeX installation that includes Latin Modern.

**Status.** AI-assisted research draft, open for review. The computations check the cancellation mechanism on finite examples. The asymptotic argument has not been formally verified or externally peer reviewed. No priority claim is made.
