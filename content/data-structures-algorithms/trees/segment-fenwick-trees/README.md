<!-- HP-04.24 | plan | M -->
# Segment & Fenwick Trees
`HP-04.24` [Data Structures & Algorithms](../../README.md) › Data Structures › Trees

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Prefix sums answer in one step but break at every update, and an array updates in one step but answers slowly. These trees split the difference, from one trick with the lowest set bit to live leaderboards with a hundred million players.

**Needs**: [Prefix Sums](../../coding-patterns/prefix-sums/README.md), [Binary Trees & Traversals](../binary-trees-traversals/README.md). **Leads to**: [Sweep Line](../../coding-patterns/sweep-line/README.md), [Computational Geometry](../../math-bits/computational-geometry/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Fenwick Trees -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Fenwick Trees</h3></td>
    <td><code>FT-01</code></td><td>Lowest-Set-Bit Ranges</td><td>Why slot 12 covers 4 counters, the value of its lowest set bit</td></tr>
    <tr><td><code>FT-02</code></td><td>Point Update & Prefix Query</td><td>Two loops of 3 lines, one adds the bit, one removes it</td></tr>
    <tr><td><code>FT-03</code></td><td>Order-Statistic Query</td><td>Finding the k-th player by powers of two, without binary search</td></tr>
    <tr><td><code>FT-04</code></td><td>Cumulative Frequency Tables</td><td>Why it was invented, Peter Fenwick's 1994 tables for arithmetic coding</td></tr>
    <!-- Segment Trees -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Segment Trees</h3></td>
    <td><code>ST-05</code></td><td>Associative Operations</td><td>Sum, minimum or any rule with brackets, and nothing else is required</td></tr>
    <tr><td><code>ST-06</code></td><td>Bottom-Up Segment Trees</td><td>Leaves at n, parents at i / 2, and no recursion</td></tr>
    <tr><td><code>ST-07</code></td><td>Lazy Propagation</td><td>Adding 5 to a million counters by touching 40 nodes</td></tr>
    <tr><td><code>ST-08</code></td><td>Persistent Segment Trees</td><td>Old versions for 20 new nodes each</td></tr>
    <!-- Performance & Alternatives -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Performance & Alternatives</h3></td>
    <td><code>PA-09</code></td><td>Cache Set Conflicts</td><td>Powers of two collide in a Fenwick tree, and a small offset fixes it</td></tr>
    <tr><td><code>PA-10</code></td><td>Square-Root Decomposition</td><td>Blocks of √n, and why a simple two-level table often wins</td></tr>
    <tr><td><code>PA-11</code></td><td>SIMD Wide Nodes</td><td>A sum in 2 or 3 misses instead of 20 steps</td></tr>
    <tr><td><code>PA-12</code></td><td>Sparse Tables</td><td>Minimum in 2 reads, when nothing changes</td></tr>
    <!-- Rank & Trace Analytics -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Rank & Trace Analytics</h3></td>
    <td><code>RT-13</code></td><td>Leaderboard Ranking</td><td>100 million players in buckets and shards, with an honest "top 3 %"</td></tr>
    <tr><td><code>RT-14</code></td><td>Reuse Distance</td><td>How a trace becomes a cache hit-rate curve</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Range Query Structures</td><td>Update, query and memory of 6 options</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Lowest set bit**: i & -i, two instructions
- [L1] **Partial sum**: One slot covers 1, 2, 4 or 8 counters
- [L2] **Query**: At most 20 slots for a million counters
- [L3] **Range update**: A note left on a node for later
- [L4] **Structure**: Minimum, maximum, sum or any rule with brackets
- [L5] **Service**: Ranks and histograms that change while people look

## Reference array
1,048,576 counters of 8 bytes, half updates and half range queries, on REF-M

## Running example
A leaderboard with 8 score buckets, one player moves up and asks for the new rank
