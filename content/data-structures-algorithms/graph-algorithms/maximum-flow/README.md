<!-- HP-04.53 | plan | M -->
# Maximum Flow
`HP-04.53` [Data Structures & Algorithms](../../README.md) › Algorithms › Graph Algorithms

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Send as much as you can, and keep the right to send some of it back. The page goes from one unit on one pipe to assignment, image editing and capacity planning, tied together by a theorem that turns "how much" into "where's the bottleneck".

**Needs**: [Breadth-First Search (BFS)](../breadth-first-search/README.md), [Graph Representations](../../graphs/graph-representations/README.md). **Leads to**: [Reductions](../../limits-of-computation/reductions/README.md), [Approximation & Heuristics](../../limits-of-computation/approximation-heuristics/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Augmentation & Cuts -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Augmentation & Cuts</h3></td>
    <td><code>AC-01</code></td><td>Augmenting Paths</td><td>The greedy path that blocks, and why a reverse edge is needed, on 4 nodes</td></tr>
    <tr><td><code>AC-02</code></td><td>Residual Graph</td><td>Edge i and its reverse i ^ 1, side by side</td></tr>
    <tr><td><code>AC-03</code></td><td>Max-Flow Min-Cut Theorem</td><td>The proof, and reading the bottleneck from the last search</td></tr>
    <!-- Flow Algorithms -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Flow Algorithms</h3></td>
    <td><code>FA-04</code></td><td>Ford-Fulkerson & Edmonds-Karp</td><td>A million rounds for two paths, and shortest first as the cure</td></tr>
    <tr><td><code>FA-05</code></td><td>Dinic's Algorithm</td><td>Levels, dead ends removed, and √V rounds when all capacities are 1</td></tr>
    <tr><td><code>FA-06</code></td><td>Push-Relabel</td><td>Water that runs downhill, with no paths at all</td></tr>
    <tr><td><code>FA-07</code></td><td>Near-Linear Max Flow</td><td>The 2022 result that settled the theory and changed no library yet</td></tr>
    <!-- Flow Reductions -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Flow Reductions</h3></td>
    <td><code>FR-08</code></td><td>Bipartite Matching</td><td>Riders and drivers, and Hopcroft-Karp for a million pairs</td></tr>
    <tr><td><code>FR-09</code></td><td>Minimum-Cost Flow</td><td>Costs on edges, and prices that prove the answer</td></tr>
    <tr><td><code>FR-10</code></td><td>Project Selection</td><td>A cut that chooses profits and their requirements</td></tr>
    <tr><td><code>FR-11</code></td><td>Image Segmentation</td><td>Cutting foreground from background at the weakest line of pixels</td></tr>
    <tr><td><code>FR-12</code></td><td>Lower Bounds & Multiple Sources</td><td>Turning real rules into a plain network</td></tr>
    <!-- Railways & Backbones -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Railways & Backbones</h3></td>
    <td><code>RB-13</code></td><td>Soviet Rail Network Study</td><td>A secret 1955 cut, and the birth of the theorem</td></tr>
    <tr><td><code>RB-14</code></td><td>Multi-Commodity Flow</td><td>Traffic in a backbone, many kinds of flow, and linear programs</td></tr>
    <tr><td><code>RB-15</code></td><td>Integrality Theorem</td><td>Whole capacities give whole answers, and what fractions cost</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>Max-Flow Algorithm Comparison</td><td>Running time, best graph type and library for 7 methods</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Unit**: One thing on one edge
- [L1] **Residual edge**: The right to change your mind
- [L2] **Augmenting path**: A way that still has room
- [L3] **Cut**: A wall that every unit must cross
- [L4] **Matching**: Riders and drivers, one unit each
- [L5] **Operation**: Backbones, rosters and evacuation plans

## Reference network
10,000 riders and 10,000 drivers with 200,000 possible pairs, and a 6-node pipe network

## Running example
A network of 6 nodes where the first greedy path must be partly undone
