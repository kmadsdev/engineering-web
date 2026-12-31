<!-- HP-04.41 | plan | M -->
# Divide & Conquer
`HP-04.41` [Data Structures & Algorithms](../../README.md) › Algorithms › Algorithm Paradigms

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Splitting work saves nothing by itself, the saving hides in how the pieces are joined. The page goes from a product of two digits to signal processing and clusters, following the one clever step in each algorithm.

**Needs**: [Recursion](../recursion/README.md), [Recurrences & the Master Theorem](../../asymptotic-analysis/recurrences-the-master-theorem/README.md). **Leads to**: [Merge Sort](../../sorting-selection/merge-sort/README.md), [Quicksort & Quickselect](../../sorting-selection/quicksort-quickselect/README.md), [Dynamic Programming](../dynamic-programming/README.md), [Fork-Join & Work Stealing](../../../low-level-design/execution-models/fork-join-work-stealing/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Subproblem Savings -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Subproblem Savings</h3></td>
    <td><code>SS-01</code></td><td>Halving Quadratic Work</td><td>Half the pairs vanish, unless the join brings them back</td></tr>
    <tr><td><code>SS-02</code></td><td>Karatsuba Multiplication</td><td>1234 × 5678 with three products, and every intermediate number</td></tr>
    <tr><td><code>SS-03</code></td><td>Closest Pair of Points</td><td>Why the strip in the middle needs only a handful of checks</td></tr>
    <tr><td><code>SS-04</code></td><td>Maximum Subarray</td><td>n log n by halves, and why a single scan beats it</td></tr>
    <!-- Transforms & Matrix Products -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Transforms & Matrix Products</h3></td>
    <td><code>TM-05</code></td><td>Fast Fourier Transform</td><td>Splitting into even and odd turns n² into n log n</td></tr>
    <tr><td><code>TM-06</code></td><td>Polynomial Multiplication</td><td>Why a million-digit product goes through values at chosen points</td></tr>
    <tr><td><code>TM-07</code></td><td>Strassen's Algorithm</td><td>One or two levels in practice, then the ordinary kernel</td></tr>
    <!-- Recursion & Hardware -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Recursion & Hardware</h3></td>
    <td><code>RH-08</code></td><td>Recursion Cutoffs</td><td>Where Python and GMP leave the schoolbook method</td></tr>
    <tr><td><code>RH-09</code></td><td>Cache-Oblivious Algorithms</td><td>Recursive matrix transpose fits every cache without knowing its size</td></tr>
    <tr><td><code>RH-10</code></td><td>Parallel Speed-Up</td><td>Why a serial join of n steps caps the speed-up near log n</td></tr>
    <!-- Signals, Clusters & Debugging -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Signals, Clusters & Debugging</h3></td>
    <td><code>SC-11</code></td><td>Signal Processing</td><td>Where the transform runs billions of times a day</td></tr>
    <tr><td><code>SC-12</code></td><td>MapReduce</td><td>An aggregate that has brackets can be split over 1000 machines</td></tr>
    <tr><td><code>SC-13</code></td><td>Bisection</td><td>10 steps for 1000 commits, and flaky tests that spoil it</td></tr>
    <!-- Unsuitable Problems -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Unsuitable Problems</h3></td>
    <td><code>UP-14</code></td><td>Overlapping Subproblems</td><td>Solving the same half twice is where dynamic programming starts</td></tr>
    <tr><td><code>UP-15</code></td><td>Unbalanced Splits</td><td>A split of 1 and n - 1 is only a loop</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>Divide & Conquer Algorithms</td><td>Split, join and total cost of 12 algorithms</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Digit product**: One multiply instruction for 64 bits
- [L1] **Split**: Pieces that don't need each other
- [L2] **Join**: The step where the saving is made or lost
- [L3] **Cutoff**: Where the simple method takes over
- [L4] **Cores**: Independent pieces run side by side
- [L5] **Cluster**: The same shape over thousands of machines

## Reference problems
Two numbers of 1,000,000 digits, and 1,000,000 points in a plane

## Running example
1234 × 5678 with three multiplications of half the size
