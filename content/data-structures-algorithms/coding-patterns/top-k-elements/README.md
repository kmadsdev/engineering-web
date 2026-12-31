<!-- HP-04.70 | plan | M -->
# Top-K Elements
`HP-04.70` [Data Structures & Algorithms](../../README.md) › Problem Solving › Coding Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

To enter the best ten, a value only has to beat the weakest of them, and almost none does. The page goes from one compare against a threshold to search engines and databases that return a first page from billions of candidates.

**Needs**: [Heaps & Priority Queues](../../trees/heaps-priority-queues/README.md), [Quicksort & Quickselect](../../sorting-selection/quicksort-quickselect/README.md). **Leads to**: [K-Way Merge](../k-way-merge/README.md), [Count-Min Sketch](../../probabilistic-structures/count-min-sketch/README.md), [Search Pruning](../../optimization/search-pruning/README.md), [Design a Web Search Engine](../../../system-design/hard-system-problems/design-a-web-search-engine/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Bounded Heap -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Bounded Heap</h3></td>
    <td><code>BH-01</code></td><td>Min-Heap of K</td><td>Why the root is the one to beat</td></tr>
    <tr><td><code>BH-02</code></td><td>Expected Replacements</td><td>About 138, k · ln(n/k) in random order, and the sorted input that ruins it</td></tr>
    <tr><td><code>BH-03</code></td><td>Threshold Filtering</td><td>Why the filter runs at memory speed with SIMD</td></tr>
    <!-- Selection Alternatives -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Selection Alternatives</h3></td>
    <td><code>SA-04</code></td><td>Heap vs Quickselect vs Sort</td><td>Solved for k = 10, 10,000 and half of everything</td></tr>
    <tr><td><code>SA-05</code></td><td>Buffered Selection</td><td>Collect, cut in half, raise the threshold</td></tr>
    <tr><td><code>SA-06</code></td><td>Top-K by Frequency</td><td>Counting first, and when only a sketch fits</td></tr>
    <!-- Top-K Problems -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Top-K Problems</h3></td>
    <td><code>TK-07</code></td><td>K Closest Points</td><td>Taxis by distance without square roots, and a heap of the farthest</td></tr>
    <tr><td><code>TK-08</code></td><td>Top K Frequent Words</td><td>Buckets by count give a linear answer</td></tr>
    <tr><td><code>TK-09</code></td><td>K-th Element of Two Sorted Arrays</td><td>Halving k instead of merging</td></tr>
    <!-- Distributed Top-K -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Distributed Top-K</h3></td>
    <td><code>DT-10</code></td><td>Scatter-Gather</td><td>Ten from every shard, and why k / 100 isn't enough</td></tr>
    <tr><td><code>DT-11</code></td><td>Distributed Frequency Counts</td><td>A global winner that is nobody's local winner</td></tr>
    <tr><td><code>DT-12</code></td><td>Deep Pagination</td><td>Page 1,000 makes every shard keep 10,000 hits</td></tr>
    <!-- Search Engines & Databases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Search Engines & Databases</h3></td>
    <td><code>SE-13</code></td><td>Dynamic Pruning</td><td>How the threshold flows back into the scan</td></tr>
    <tr><td><code>SE-14</code></td><td>ORDER BY with LIMIT</td><td>Why a database's plan changes at one more row</td></tr>
    <!-- Result Stability -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Result Stability</h3></td>
    <td><code>RS-15</code></td><td>Ties & NaN Values</td><td>Two equal scores that swap between pages, and a NaN at the top</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>Selection Cost by K</td><td>Compares, memory and time of 5 methods for 5 values of k</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Threshold**: The weakest of the best, one compare per value
- [L1] **Replacement**: About 138 times in ten million values, after the first ten
- [L2] **Heap or buffer**: k values and nothing more
- [L3] **Partition**: When k is large, split instead of insert
- [L4] **Shard**: Ten from each of 100 machines, merged
- [L5] **Search page**: Ten results out of billions of documents

## Reference job
The best 10 of 10,000,000 scores of 4 bytes, 40 MB, on REF-M

## Running example
The best 3 of 7, 2, 9, 4, 8, 1, 6
