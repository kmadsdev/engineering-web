<!-- HP-04.74 | plan | S -->
# Grid Traversal
`HP-04.74` [Data Structures & Algorithms](../../README.md) › Problem Solving › Coding Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

In a grid the neighbors are arithmetic, so the graph costs nothing and the layout is everything. The page goes from adding a row width to an index to robots and paint programs that spread over millions of cells.

**Needs**: [Breadth-First Search (BFS)](../../graph-algorithms/breadth-first-search/README.md). **Leads to**: [Shortest Paths (Dijkstra, Bellman-Ford, A*)](../../graph-algorithms/shortest-paths/README.md), [Disjoint Sets (Union-Find)](../../graphs/disjoint-sets/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Implicit Grid Graph -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Implicit Grid Graph</h3></td>
    <td><code>IG-01</code></td><td>Neighbor Offsets</td><td>One number per cell instead of two, and no edge in memory</td></tr>
    <tr><td><code>IG-02</code></td><td>Border Padding</td><td>A wall of 16,388 extra cells saves four compares per step</td></tr>
    <tr><td><code>IG-03</code></td><td>Row-Major Locality</td><td>Up is farther than right, a new line for each row, and blocks that fix it</td></tr>
    <!-- Flood Fill Algorithms -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Flood Fill Algorithms</h3></td>
    <td><code>FF-04</code></td><td>Scanline Flood Fill</td><td>Whole stretches of a row instead of single pixels</td></tr>
    <tr><td><code>FF-05</code></td><td>Bitset Frontiers</td><td>Shift, or, and mask move a wave of 64 cells per step</td></tr>
    <!-- Grid Problems -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Grid Problems</h3></td>
    <td><code>GP-06</code></td><td>Number of Islands</td><td>Two rows in memory are enough for any height</td></tr>
    <tr><td><code>GP-07</code></td><td>0-1 BFS</td><td>Doors that take time, steps of cost 0 and 1, and a queue open at both ends</td></tr>
    <tr><td><code>GP-08</code></td><td>Distance Transform</td><td>The nearest wall for every cell, by many starts at once or two sweeps</td></tr>
    <!-- Robots & Games -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Robots & Games</h3></td>
    <td><code>RG-09</code></td><td>Robot Costmaps</td><td>Obstacles inflated by its radius, updated while it drives</td></tr>
    <tr><td><code>RG-10</code></td><td>Jump Point Search</td><td>How games skip equal paths on uniform maps</td></tr>
    <!-- Grid Pitfalls -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Grid Pitfalls</h3></td>
    <td><code>GR-11</code></td><td>Diagonal Corner Cutting</td><td>Squeezing between two walls that touch</td></tr>
    <tr><td><code>GR-12</code></td><td>Late Visited Marking</td><td>The queue that grew to many times the size of the map</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Traversal Throughput</td><td>Byte queue, run fill and bit rows on the reference grid</td></tr>
    <tr><td><code>RF-14</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Offset**: +1, -1, +width, -width
- [L1] **Border**: A frame of walls that removes four checks
- [L2] **Row**: 64 cells of one line, 64 cells of one register
- [L3] **Wave**: The front that moves outwards
- [L4] **Map**: Costs, regions and safe distances
- [L5] **Robot**: A new plan several times per second

## Reference grid
4096 × 4096 cells of 1 byte, 16 MiB, on REF-M

## Running example
A 5 × 6 warehouse map with shelves, one robot, and doors that take time
