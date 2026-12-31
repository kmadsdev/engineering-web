<!-- HP-04.43 | plan | M -->
# Greedy Algorithms
`HP-04.43` [Data Structures & Algorithms](../../README.md) › Algorithms › Algorithm Paradigms

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A greedy algorithm never looks back, so it's either perfect or wrong, and tests rarely tell which. The page goes from one swap in a proof to the caches, codes and schedulers that decide in nanoseconds because they don't reconsider.

**Needs**: [Big O, Omega & Theta](../../asymptotic-analysis/big-o-omega-theta/README.md). **Leads to**: [Minimum Spanning Trees (Kruskal, Prim)](../../graph-algorithms/minimum-spanning-trees/README.md), [Dynamic Programming](../dynamic-programming/README.md), [Approximation & Heuristics](../../limits-of-computation/approximation-heuristics/README.md), [Merge Intervals](../../coding-patterns/merge-intervals/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Greedy Correctness -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Greedy Correctness</h3></td>
    <td><code>GC-01</code></td><td>Interval Scheduling</td><td>Earliest end wins, and the inputs that defeat shortest first</td></tr>
    <tr><td><code>GC-02</code></td><td>Exchange Argument</td><td>Turning any optimal plan into the greedy one, step by step</td></tr>
    <tr><td><code>GC-03</code></td><td>Stay-Ahead Proofs</td><td>A second proof style, for schedules</td></tr>
    <tr><td><code>GC-04</code></td><td>Coin Change Counterexample</td><td>Six cents from coins of 1, 3 and 4, and why your own currency works</td></tr>
    <!-- Greedy Structures -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Greedy Structures</h3></td>
    <td><code>GS-05</code></td><td>Matroids</td><td>The structure behind spanning trees, and a test for it</td></tr>
    <tr><td><code>GS-06</code></td><td>Fractional Knapsack</td><td>Why cutting items makes the ratio rule exact</td></tr>
    <tr><td><code>GS-07</code></td><td>Submodular Maximization</td><td>Diminishing returns, and the 1 - 1/e guarantee</td></tr>
    <!-- Scheduling & Refueling -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Scheduling & Refueling</h3></td>
    <td><code>SR-08</code></td><td>Job Sequencing with Deadlines</td><td>Which jobs to drop when all can't be finished</td></tr>
    <tr><td><code>SR-09</code></td><td>Minimum Refueling Stops</td><td>Drive as far as possible, with a heap for regret</td></tr>
    <tr><td><code>SR-10</code></td><td>Minimizing Lateness</td><td>Sorting by deadline, proved by swapping neighbors</td></tr>
    <!-- Greedy in Systems -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Greedy in Systems</h3></td>
    <td><code>GR-11</code></td><td>Sort & Scan Cost</td><td>Where the time goes for a million requests</td></tr>
    <tr><td><code>GR-12</code></td><td>Belady's Algorithm</td><td>Optimal eviction needs the future, and how caches imitate it</td></tr>
    <tr><td><code>GR-13</code></td><td>Online Algorithms</td><td>Ski rental, and never paying more than twice the best</td></tr>
    <!-- Myopic Decisions -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Myopic Decisions</h3></td>
    <td><code>MD-14</code></td><td>Cluster Fragmentation</td><td>A scheduler that fragments its cluster one good choice at a time</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Greedy Rules & Counterexamples</td><td>14 greedy ideas, half of them wrong</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Choice**: One pick, never undone
- [L1] **Swap**: Replacing the optimum's pick with yours costs nothing
- [L2] **Rule**: Earliest end works, shortest first doesn't
- [L3] **Structure**: Matroids, where greedy is always right
- [L4] **Bound**: At least 63 % of the best, for coverage
- [L5] **System**: Cluster schedulers, caches and ad placement

## Reference problem
One meeting room, 1,000,000 requests with start and end, and coin systems

## Running example
Six meetings ask for one room, and three plausible rules give three answers
