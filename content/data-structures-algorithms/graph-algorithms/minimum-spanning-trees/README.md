<!-- HP-04.51 | plan | M -->
# Minimum Spanning Trees (Kruskal, Prim)
`HP-04.51` [Data Structures & Algorithms](../../README.md) › Algorithms › Graph Algorithms

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

To join n places you need n - 1 links, and one simple rule tells which are safe to buy. The page goes from the cheapest edge across a cut to cable networks and clustering, and to what a tree can't give, which is a second way out.

**Needs**: [Disjoint Sets (Union-Find)](../../graphs/disjoint-sets/README.md), [Greedy Algorithms](../../algorithm-paradigms/greedy-algorithms/README.md). **Leads to**: [Approximation & Heuristics](../../limits-of-computation/approximation-heuristics/README.md), [Maximum Flow](../maximum-flow/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Tree Properties -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Tree Properties</h3></td>
    <td><code>TP-01</code></td><td>Cut Property</td><td>Why the cheapest crossing edge is always safe, by swapping</td></tr>
    <tr><td><code>TP-02</code></td><td>Cycle Property</td><td>The most expensive edge of a circle never belongs</td></tr>
    <tr><td><code>TP-03</code></td><td>Tie-Breaking</td><td>Many trees, one total, and how to make the result repeatable</td></tr>
    <!-- MST Algorithms -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>MST Algorithms</h3></td>
    <td><code>MA-04</code></td><td>Kruskal's Algorithm</td><td>Cheapest first, a million edges sorted, and union-find says yes or no</td></tr>
    <tr><td><code>MA-05</code></td><td>Prim's Algorithm</td><td>Growing one piece with a heap, or with a plain array when all pairs exist</td></tr>
    <tr><td><code>MA-06</code></td><td>Borůvka's Algorithm</td><td>All pieces at once, the 1926 plan for Moravia, now the parallel one</td></tr>
    <tr><td><code>MA-07</code></td><td>Filter-Kruskal</td><td>Filtering before sorting, when most edges can't win</td></tr>
    <tr><td><code>MA-08</code></td><td>Linear-Time MST</td><td>Randomly sampled edges and an optimal algorithm of unknown speed</td></tr>
    <!-- Euclidean Point Sets -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Euclidean Point Sets</h3></td>
    <td><code>EP-09</code></td><td>Euclidean MST</td><td>5 billion pairs for 100,000 points, and the neighbors that suffice</td></tr>
    <!-- Tree Queries -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Tree Queries</h3></td>
    <td><code>TQ-10</code></td><td>Bottleneck Paths</td><td>The path in the tree minimizes the worst link</td></tr>
    <tr><td><code>TQ-11</code></td><td>Single-Linkage Clustering</td><td>Its chains, and how HDBSCAN repairs them</td></tr>
    <tr><td><code>TQ-12</code></td><td>MST Verification</td><td>Checking a result faster than computing it</td></tr>
    <!-- Network Design Limits -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Network Design Limits</h3></td>
    <td><code>ND-13</code></td><td>Redundancy</td><td>One cut cable splits a tree, and what ring networks pay for a spare way</td></tr>
    <tr><td><code>ND-14</code></td><td>Steiner Trees</td><td>Extra junctions save up to 13.4 % in the plane and are NP-hard</td></tr>
    <tr><td><code>ND-15</code></td><td>MST vs Shortest Path Tree</td><td>Cheap to build, long to travel, with a 4-node example</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>MST Algorithm Selection</td><td>Sparse, dense, points and many cores</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Edge**: Two ends and a price, 12 bytes
- [L1] **Cut**: Split the places in two, the cheapest crossing edge is safe
- [L2] **Fragment**: A piece of the tree that grows or merges
- [L3] **Tree**: n - 1 edges, no circles, lowest sum
- [L4] **Cluster**: Remove the longest edges and groups appear
- [L5] **Infrastructure**: Cables, pipes and the loops engineers add back

## Reference network
100,000 villages with 1,000,000 possible cables, 12 bytes per edge, on REF-M

## Running example
Six villages and 9 possible cables, bought in three different orders with the same bill
