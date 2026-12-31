<!-- HP-04.46 | plan | M -->
# Randomized Algorithms
`HP-04.46` [Data Structures & Algorithms](../../README.md) › Algorithms › Algorithm Paradigms

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

An opponent who can't predict your choices can't prepare a bad case. The page goes from one random bit and where it comes from to checks that are wrong less often than the hardware, and to data centers that stay balanced by asking two servers instead of all.

**Needs**: [Best, Average & Worst Case](../../asymptotic-analysis/best-average-worst-case/README.md). **Leads to**: [Skip Lists](../../probabilistic-structures/skip-lists/README.md), [Reservoir Sampling](../../math-bits/reservoir-sampling/README.md), [Quicksort & Quickselect](../../sorting-selection/quicksort-quickselect/README.md), [Modular Arithmetic & Primes](../../math-bits/modular-arithmetic-primes/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Random Number Generation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Random Number Generation</h3></td>
    <td><code>RN-01</code></td><td>Pseudorandom vs System Randomness</td><td>A formula for speed, the kernel for secrets</td></tr>
    <tr><td><code>RN-02</code></td><td>Unbiased Bounded Integers</td><td>A number from 0 to 5, why modulo is wrong, and one multiply is almost right</td></tr>
    <tr><td><code>RN-03</code></td><td>V8 Math.random Bug</td><td>The weak generator that made browser ids collide until 2015</td></tr>
    <!-- Las Vegas & Monte Carlo -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Las Vegas & Monte Carlo</h3></td>
    <td><code>LV-04</code></td><td>Las Vegas Algorithms</td><td>Always right, usually fast, with an expected time</td></tr>
    <tr><td><code>LV-05</code></td><td>Monte Carlo Algorithms</td><td>Always fast, usually right, and how repeating kills the error</td></tr>
    <tr><td><code>LV-06</code></td><td>Error vs Hardware Failure Rates</td><td>Comparing 2⁻⁶⁴ with real hardware failure rates</td></tr>
    <!-- Probabilistic Analysis -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Probabilistic Analysis</h3></td>
    <td><code>PA-07</code></td><td>Linearity of Expectation</td><td>Why it works even when events depend on each other</td></tr>
    <tr><td><code>PA-08</code></td><td>Chernoff Bounds</td><td>1000 coins and the chance of 600 heads</td></tr>
    <tr><td><code>PA-09</code></td><td>Balls into Bins</td><td>The fullest of n bins, with one choice and with two</td></tr>
    <!-- Randomized Techniques -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Randomized Techniques</h3></td>
    <td><code>RT-10</code></td><td>Freivalds' Algorithm</td><td>Checking faster than computing, a matrix product in n²</td></tr>
    <tr><td><code>RT-11</code></td><td>Karger's Min-Cut</td><td>Contracting random edges until two vertices remain</td></tr>
    <tr><td><code>RT-12</code></td><td>Randomized Incremental Construction</td><td>Why incremental geometry becomes fast on average</td></tr>
    <tr><td><code>RT-13</code></td><td>Random Projections</td><td>10,000 dimensions squeezed to a few hundred</td></tr>
    <!-- Randomness in Distributed Systems -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Randomness in Distributed Systems</h3></td>
    <td><code>RA-14</code></td><td>Power of Two Choices</td><td>Why a second random server changes log n into log log n</td></tr>
    <tr><td><code>RA-15</code></td><td>Retry Jitter</td><td>Spreading a million retries that would arrive together</td></tr>
    <tr><td><code>RA-16</code></td><td>Reproducible Seeds</td><td>Seeds in logs, and tests that fail only on Tuesdays</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-17</code></td><td>Concentration Bounds</td><td>Markov, Chebyshev and Chernoff on the same question</td></tr>
    <tr><td><code>RF-18</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Random bit**: From noise in the silicon or from a formula
- [L1] **Generator**: 256 bits of state, a nanosecond per number
- [L2] **Trial**: Right with probability 1/2 or better
- [L3] **Repetition**: 64 trials leave one chance in 2⁶⁴
- [L4] **Bound**: Why sums of coins stay near their mean
- [L5] **System**: Load balancing, sampling and retries across a fleet

## Reference generator
xoshiro256++ and the kernel's generator on REF-M, with failure targets of 2⁻⁶⁴

## Running example
Checking the product of two 3 × 3 matrices with a random vector of zeros and ones
