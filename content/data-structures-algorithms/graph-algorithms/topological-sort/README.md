<!-- HP-04.49 | plan | S -->
# Topological Sort
`HP-04.49` [Data Structures & Algorithms](../../README.md) › Algorithms › Graph Algorithms

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Do whatever waits for nothing, cross it off, and look again. The page goes from a counter that reaches zero to build tools and boot systems that start thousands of jobs in a valid order.

**Needs**: [Directed Acyclic Graphs (DAGs)](../../graphs/directed-acyclic-graphs/README.md), [Depth-First Search (DFS)](../depth-first-search/README.md). **Leads to**: [Strongly Connected Components (Tarjan)](../strongly-connected-components/README.md), [Build Caching & Test Selection](../../../devops-platform/continuous-integration/build-caching-test-selection/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Sorting Algorithms -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Sorting Algorithms</h3></td>
    <td><code>SA-01</code></td><td>Kahn's Algorithm</td><td>Counting down to zero, with an array of 40 KB and one pass over the edges</td></tr>
    <tr><td><code>SA-02</code></td><td>Reverse Postorder</td><td>The same order from a depth-first walk, and its proof</td></tr>
    <tr><td><code>SA-03</code></td><td>Deterministic Order</td><td>Queue, stack or heap, and why builds want the same one every time</td></tr>
    <!-- Cyclic Dependencies -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Cyclic Dependencies</h3></td>
    <td><code>CD-04</code></td><td>Cycle Extraction</td><td>The counters that never reach zero, and extracting the circle from them</td></tr>
    <tr><td><code>CD-05</code></td><td>Cycle Error Messages</td><td>Printing a → b → c → a instead of "cycle detected"</td></tr>
    <tr><td><code>CD-06</code></td><td>Cycle Breaking</td><td>How systemd drops a job to finish booting</td></tr>
    <!-- Dependency Scheduling -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Dependency Scheduling</h3></td>
    <td><code>DS-07</code></td><td>Parallel Task Scheduling</td><td>Starting the longest chain first shortens the build</td></tr>
    <tr><td><code>DS-08</code></td><td>Incremental Topological Order</td><td>Repairing an order without sorting all of it</td></tr>
    <tr><td><code>DS-09</code></td><td>Spreadsheet Recalculation</td><td>Recalculating 50 cells of a million, in order</td></tr>
    <!-- Initialization Order -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Initialization Order</h3></td>
    <td><code>IO-10</code></td><td>Schema Migration Order</td><td>Tables and foreign keys, in which order to load and to delete</td></tr>
    <tr><td><code>IO-11</code></td><td>Static Initialization Order</td><td>C++ statics and Go packages, one without an order and one with</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-12</code></td><td>Kahn vs Depth-First Search</td><td>Memory, cycle report, parallelism and stability</td></tr>
    <tr><td><code>RF-13</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Counter**: How many things I still wait for
- [L1] **Ready queue**: Everything whose counter is zero
- [L2] **Order**: One of many that respect every edge
- [L3] **Schedule**: Ready work handed to free workers
- [L4] **Ecosystem**: Builds, boots, migrations and spreadsheets

## Reference graph
10,000 build targets with 60,000 dependencies, and a boot with 200 services

## Running example
Getting dressed with 7 pieces of clothing, then with a rule that makes it impossible
