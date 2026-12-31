<!-- HP-04.80 | plan | M -->
# Search Pruning
`HP-04.80` [Data Structures & Algorithms](../../README.md) › Problem Solving › Optimization

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

If the best possible result in a region is worse than what you already have, the region is finished. The page goes from one compare with a bound to chess programs, route planners and search engines that skip most of the documents they could have scored.

**Needs**: [Backtracking](../../algorithm-paradigms/backtracking/README.md). **Leads to**: [Top-K Elements](../../coding-patterns/top-k-elements/README.md), [Self-Play & Tree Search (AlphaGo)](../../../machine-learning/research-directions/self-play-tree-search/README.md), [Approximation & Heuristics](../../limits-of-computation/approximation-heuristics/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Bounding -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Bounding</h3></td>
    <td><code>BO-01</code></td><td>Admissible Bounds</td><td>What a bound must promise, and the answer lost when it doesn't</td></tr>
    <tr><td><code>BO-02</code></td><td>Incumbent Solution</td><td>Why a quick good guess is worth more than a better bound</td></tr>
    <!-- Game Tree Search -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Game Tree Search</h3></td>
    <td><code>GT-03</code></td><td>Alpha-Beta Pruning</td><td>Nine leaves by hand, and the two that don't matter</td></tr>
    <tr><td><code>GT-04</code></td><td>Move Ordering</td><td>From 35⁸ to about 2 × 35⁴ positions if the best move comes first</td></tr>
    <tr><td><code>GT-05</code></td><td>Transposition Tables</td><td>Transposition tables, and hash collisions that lose a game</td></tr>
    <tr><td><code>GT-06</code></td><td>Null-Move Pruning & Reductions</td><td>Cuts without proof, and what modern engines risk</td></tr>
    <!-- Combinatorial Optimization -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Combinatorial Optimization</h3></td>
    <td><code>CO-07</code></td><td>Branch and Bound</td><td>A knapsack with fractional bounds, node by node</td></tr>
    <tr><td><code>CO-08</code></td><td>Optimality Gap</td><td>Upper and lower bound, and stopping at 1 %</td></tr>
    <tr><td><code>CO-09</code></td><td>Symmetric Solutions</td><td>Symmetric answers that make every bound useless</td></tr>
    <!-- Data Skipping -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Data Skipping</h3></td>
    <td><code>DS-10</code></td><td>WAND & Block-Max Scoring</td><td>Documents that can't win, and a threshold that rises</td></tr>
    <tr><td><code>DS-11</code></td><td>Zone Maps</td><td>Minimum and maximum per block, and why sorted data matters</td></tr>
    <tr><td><code>DS-12</code></td><td>Early Abandoning</td><td>Partial sums that already exceed the best</td></tr>
    <!-- Pruning Limits -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Pruning Limits</h3></td>
    <td><code>PL-13</code></td><td>Pruning Failure</td><td>Adversarial order, flat values and the price of checking</td></tr>
    <tr><td><code>PL-14</code></td><td>Parallel Search Anomalies</td><td>Work done before the bound was known, and speed-ups above the core count</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Bounds by Problem</td><td>10 problems with their bound and the share of work it removes</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Bound**: An optimistic promise, cheap to compute
- [L1] **Compare**: Promise against the best so far
- [L2] **Subtree**: Millions of leaves gone in one step
- [L3] **Order**: Good answers first make every later cut deeper
- [L4] **Block**: Highest and lowest value of 128 documents or 100,000 rows
- [L5] **Search engine**: Ten results from millions, mostly unread

## Reference searches
A game tree with 35 moves per position and 8 levels, and 10,000,000 documents for a 3-word query

## Running example
A tree with 9 leaves, where 2 of them never need to be looked at
