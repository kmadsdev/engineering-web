<!-- HP-04.05 | plan | M -->
# Recurrences & the Master Theorem
`HP-04.05` [Data Structures & Algorithms](../../README.md) › Complexity › Asymptotic Analysis

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A recursive algorithm describes its cost with an equation that contains itself. The page unrolls that equation into a tree, reads the answer from its widest level, and ends with matrix kernels that stop recursing at the size of a cache.

**Needs**: [Big O, Omega & Theta](../big-o-omega-theta/README.md), [Recursion](../../algorithm-paradigms/recursion/README.md). **Leads to**: [Divide & Conquer](../../algorithm-paradigms/divide-conquer/README.md), [Merge Sort](../../sorting-selection/merge-sort/README.md), [Fork-Join & Work Stealing](../../../low-level-design/execution-models/fork-join-work-stealing/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Recursion Trees -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Recursion Trees</h3></td>
    <td><code>RT-01</code></td><td>Work per Level</td><td>20 levels of a million, why merge sort does the same work on each</td></tr>
    <tr><td><code>RT-02</code></td><td>Root-Heavy vs Leaf-Heavy Trees</td><td>Three shapes, and which one your algorithm has</td></tr>
    <!-- Solving Recurrences -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Solving Recurrences</h3></td>
    <td><code>SR-03</code></td><td>Master Theorem Cases</td><td>Comparing f(n) with n^(log_b a), each with a worked algorithm</td></tr>
    <tr><td><code>SR-04</code></td><td>Master Theorem Gaps</td><td>n / log n falls into the gap between two cases</td></tr>
    <tr><td><code>SR-05</code></td><td>Akra-Bazzi Method</td><td>Uneven splits, where pieces of n/5 and 7n/10 still give linear time</td></tr>
    <tr><td><code>SR-06</code></td><td>Substitution Method</td><td>Guess and prove by induction, and the lost constant that makes a proof false</td></tr>
    <tr><td><code>SR-07</code></td><td>Subtract-and-Conquer Recurrences</td><td>T(n - 1) gives n² or 2ⁿ, never a logarithm</td></tr>
    <!-- Classic Recurrences -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Classic Recurrences</h3></td>
    <td><code>CR-08</code></td><td>Karatsuba Multiplication</td><td>Three multiplications instead of four give an exponent of 1.585</td></tr>
    <tr><td><code>CR-09</code></td><td>Strassen's Algorithm</td><td>Seven products instead of eight, an exponent of 2.807, and its price in memory</td></tr>
    <tr><td><code>CR-10</code></td><td>Quicksort's Recurrence</td><td>An average over all splits instead of two equal halves</td></tr>
    <!-- Recursion on Hardware -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Recursion on Hardware</h3></td>
    <td><code>RO-11</code></td><td>Base Case Cutoff</td><td>A cutoff changes no exponent and can halve the time</td></tr>
    <tr><td><code>RO-12</code></td><td>Cache Miss Recurrences</td><td>The levels that fit in cache cost nothing</td></tr>
    <tr><td><code>RO-13</code></td><td>Work & Span</td><td>The recurrence that tells how many cores can help</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Solved Recurrences</td><td>Equation, tree shape, answer and algorithm for 12 recurrences</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Call**: One stack frame and a compare for the base case
- [L1] **Node**: Work done outside the recursive calls
- [L2] **Tree level**: a^i nodes of size n/b^i
- [L3] **Tree**: Root-heavy, leaf-heavy or even
- [L4] **Exponent**: log_b a, the number that decides
- [L5] **Kernel**: A recursion that ends when the block fits in L1

## Reference recurrence
T(n) = 2T(n/2) + n for n = 1,048,576, next to Karatsuba and Strassen

## Running example
Merge sort of 8 keys drawn as a tree, then the same drawing for a = 3 and a = 7
