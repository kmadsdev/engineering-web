<!-- HP-04.73 | plan | S -->
# Subsets & Permutations
`HP-04.73` [Data Structures & Algorithms](../../README.md) › Problem Solving › Coding Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Every number from 0 to 2ⁿ - 1 is a subset, and every order has a next one. The page goes from a counter that switches bits to a scanner that visits all IPv4 addresses in random order without remembering a single one.

**Needs**: [Combinatorics](../../math-bits/combinatorics/README.md), [Bit Manipulation](../../math-bits/bit-manipulation/README.md). **Leads to**: [Backtracking](../../algorithm-paradigms/backtracking/README.md), [Dynamic Programming](../../algorithm-paradigms/dynamic-programming/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Subset Enumeration -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Subset Enumeration</h3></td>
    <td><code>SE-01</code></td><td>Binary Counting</td><td>Every number from 0 to 15 is a subset</td></tr>
    <tr><td><code>SE-02</code></td><td>Submask Enumeration</td><td>(s - 1) & m walks only subsets of a subset, and all pairs cost 3ⁿ</td></tr>
    <tr><td><code>SE-03</code></td><td>Gosper's Hack</td><td>Exactly k bits, the next number with the same count of ones</td></tr>
    <tr><td><code>SE-04</code></td><td>Gray Codes</td><td>One change at a time updates a sum instead of recomputing it</td></tr>
    <!-- Permutation Enumeration -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Permutation Enumeration</h3></td>
    <td><code>PE-05</code></td><td>Next Permutation</td><td>Swap, reverse, and duplicates handled for free</td></tr>
    <tr><td><code>PE-06</code></td><td>Factorial Number System</td><td>Position 1,000,000 directly, with orders numbered in factorial digits</td></tr>
    <!-- Random Permutations -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Random Permutations</h3></td>
    <td><code>RP-07</code></td><td>Fisher-Yates Shuffle</td><td>Why the range must shrink, and 27 paths can't fill 6 orders evenly</td></tr>
    <tr><td><code>RP-08</code></td><td>Browser Ballot Shuffle Bug</td><td>A random comparator in 2010 put one browser in the wrong place</td></tr>
    <tr><td><code>RP-09</code></td><td>Seed Entropy</td><td>A deck of cards needs 226 bits, and a 32-bit seed reaches almost no order</td></tr>
    <!-- Memoryless Permutations -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Memoryless Permutations</h3></td>
    <td><code>MP-10</code></td><td>Cyclic Group Scanning</td><td>Every IPv4 address in random order, by powers modulo a prime above 2³²</td></tr>
    <tr><td><code>MP-11</code></td><td>Feistel Permutations</td><td>A small cipher as a permutation of a billion training row numbers</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-12</code></td><td>Feasible Sizes</td><td>Largest n for all subsets and all orders in 1 s, 1 h and 1 day</td></tr>
    <tr><td><code>RF-13</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Bit**: In or out
- [L1] **Mask**: A subset in one register
- [L2] **Successor**: The next order, by one swap and one reversal
- [L3] **Shuffle**: Each of n! orders equally likely
- [L4] **Permutation as a formula**: A random order that needs no memory
- [L5] **Scan**: Every address of the internet, once

## Reference set
{A, B, C, D}, 16 subsets and 24 orders, and the 2³² addresses of IPv4

## Running example
All 16 selections and the first 6 of 24 orders of four letters
