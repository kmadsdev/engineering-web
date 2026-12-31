<!-- HP-04.66 | plan | S -->
# Fast & Slow Pointers
`HP-04.66` [Data Structures & Algorithms](../../README.md) › Problem Solving › Coding Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

On a circular track the faster runner must meet the slower one. The page goes from two pointers in a broken list to the command line tool that splits large numbers into primes with exactly this race.

**Needs**: [Linked Lists](../../linear-structures/linked-lists/README.md). **Leads to**: [Modular Arithmetic & Primes](../../math-bits/modular-arithmetic-primes/README.md), [Depth-First Search (DFS)](../../graph-algorithms/depth-first-search/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Cycle Detection -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Cycle Detection</h3></td>
    <td><code>CD-01</code></td><td>Floyd's Algorithm</td><td>Why they must meet, the gap closes by one and can't jump over zero</td></tr>
    <tr><td><code>CD-02</code></td><td>Cycle Entrance</td><td>Tail and loop length in one equation, checked on 3 and 5</td></tr>
    <tr><td><code>CD-03</code></td><td>Brent's Algorithm</td><td>One pointer waits at powers of two, and fewer steps are taken</td></tr>
    <!-- Memory Trade-offs -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Memory Trade-offs</h3></td>
    <td><code>MT-04</code></td><td>Pointer Race vs Hash Set</td><td>Constant memory paid with repeated pointer chasing</td></tr>
    <tr><td><code>MT-05</code></td><td>Node Marking</td><td>One bit per node, if you may write to it</td></tr>
    <!-- List & Sequence Problems -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>List & Sequence Problems</h3></td>
    <td><code>LS-06</code></td><td>Middle Node & Palindrome Check</td><td>One pass to the half, reverse, compare and restore</td></tr>
    <tr><td><code>LS-07</code></td><td>Duplicate Number</td><td>An array of n + 1 values read as a linked list</td></tr>
    <tr><td><code>LS-08</code></td><td>Happy Numbers</td><td>Digits squared and summed, and the loop at 4 that never reaches 1</td></tr>
    <!-- Factoring & Randomness -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Factoring & Randomness</h3></td>
    <td><code>FR-09</code></td><td>Pollard's Rho Algorithm</td><td>Factoring 8051 by hand, then 64-bit numbers with about 2¹⁶ steps</td></tr>
    <tr><td><code>FR-10</code></td><td>Generator Period Testing</td><td>How long until a random generator repeats itself</td></tr>
    <!-- Single-Successor Requirement -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Single-Successor Requirement</h3></td>
    <td><code>SS-11</code></td><td>Branching Graphs</td><td>Graphs with branches need a visited set</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-12</code></td><td>Floyd vs Brent vs Hash Set</td><td>Steps, memory and extra results</td></tr>
    <tr><td><code>RF-13</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Step**: next, or any function applied again
- [L1] **Gap**: Grows by one per round, modulo the loop
- [L2] **Meeting**: Proof that a loop exists
- [L3] **Entrance**: Found by a second walk of equal length
- [L4] **Factor**: A loop that is only visible modulo a hidden prime

## Reference chain
A list with a tail of 3 nodes and a loop of 5, and the map x² + 1 mod 8051

## Running example
Nodes A to H, where H points back to D
