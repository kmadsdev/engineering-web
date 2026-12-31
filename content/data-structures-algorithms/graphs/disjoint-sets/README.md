<!-- HP-04.29 | plan | M -->
# Disjoint Sets (Union-Find)
`HP-04.29` [Data Structures & Algorithms](../../README.md) › Data Structures › Graphs

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Every element points to a boss, and the boss of all bosses names the group. The page goes from an array of 4-byte parents to image labeling and network clusters, and to one of the strangest functions that ever came out of a running time.

**Needs**: [Arrays & Dynamic Arrays](../../linear-structures/arrays-dynamic-arrays/README.md), [Amortized Analysis](../../asymptotic-analysis/amortized-analysis/README.md). **Leads to**: [Minimum Spanning Trees (Kruskal, Prim)](../../graph-algorithms/minimum-spanning-trees/README.md), [Grid Traversal](../../coding-patterns/grid-traversal/README.md), [Strongly Connected Components (Tarjan)](../../graph-algorithms/strongly-connected-components/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Parent Forest -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Parent Forest</h3></td>
    <td><code>PF-01</code></td><td>Parent Array</td><td>Find is a loop of one load, union is one store</td></tr>
    <tr><td><code>PF-02</code></td><td>Naive Union</td><td>Without rules the forest becomes a list, n²/2 steps for n bad unions</td></tr>
    <!-- Union & Find Heuristics -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Union & Find Heuristics</h3></td>
    <td><code>UF-03</code></td><td>Union by Size</td><td>Why depth can't exceed log₂ n</td></tr>
    <tr><td><code>UF-04</code></td><td>Path Compression</td><td>Full compression, halving and splitting, in 1 to 3 lines</td></tr>
    <tr><td><code>UF-05</code></td><td>Negative Size Encoding</td><td>One array instead of two</td></tr>
    <!-- Complexity Bound -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Complexity Bound</h3></td>
    <td><code>CB-06</code></td><td>Inverse Ackermann Function</td><td>At most 4 for any input that fits in this universe</td></tr>
    <tr><td><code>CB-07</code></td><td>Tarjan's Lower Bound</td><td>The lower bound that Tarjan proved, and what it means</td></tr>
    <!-- Union-Find on Hardware -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Union-Find on Hardware</h3></td>
    <td><code>UN-08</code></td><td>Cache Misses per Find</td><td>Random unions over 4 MB, and over 4 GB</td></tr>
    <tr><td><code>UN-09</code></td><td>Concurrent Union-Find</td><td>A single compare-and-swap per union, always from high to low</td></tr>
    <!-- Union-Find Extensions -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Union-Find Extensions</h3></td>
    <td><code>UI-10</code></td><td>Weighted Union-Find</td><td>Tracking "is 3 heavier than" along the path</td></tr>
    <tr><td><code>UI-11</code></td><td>Rollback</td><td>Undoing unions instead of compressing paths, for offline problems with deletions</td></tr>
    <tr><td><code>UI-12</code></td><td>Edge Deletion</td><td>What to use when edges disappear</td></tr>
    <!-- Labeling, Identity & Types -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Labeling, Identity & Types</h3></td>
    <td><code>LI-13</code></td><td>Connected-Component Labeling</td><td>Two passes, with equivalent labels merged between them</td></tr>
    <tr><td><code>LI-14</code></td><td>Identity Resolution</td><td>One person with five accounts, and the bad match that merged thousands</td></tr>
    <tr><td><code>LI-15</code></td><td>Type Inference</td><td>A compiler that merges type variables</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>Union-Find Variants</td><td>Depth and time of 6 variants on the same million unions</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Parent index**: 4 bytes per element, nothing else
- [L1] **Path**: Hops to the root, each a possible miss
- [L2] **Two rules**: Attach the smaller, flatten the path
- [L3] **Forest**: Depth that hardly ever passes 2
- [L4] **Component**: Groups in graphs, images and identities
- [L5] **Pipeline**: Billions of records joined into people or clusters

## Reference forest
1,000,000 elements in an array of 4-byte parents, 4 MB, on REF-M

## Running example
Eight accounts merge into families, one shared phone number at a time
