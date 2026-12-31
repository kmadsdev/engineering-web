<!-- HP-04.52 | plan | M -->
# Strongly Connected Components (Tarjan)
`HP-04.52` [Data Structures & Algorithms](../../README.md) › Algorithms › Graph Algorithms

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Two pages belong together if you can click from each to the other and back. The page goes from a low number on a stack to the shape of the web, circular imports and services that can only start if the other one runs.

**Needs**: [Depth-First Search (DFS)](../depth-first-search/README.md). **Leads to**: [Directed Acyclic Graphs (DAGs)](../../graphs/directed-acyclic-graphs/README.md), [Topological Sort](../topological-sort/README.md), [Deadlock](../../../low-level-design/concurrency-challenges/deadlock/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Tarjan's Algorithm -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Tarjan's Algorithm</h3></td>
    <td><code>TS-01</code></td><td>Low-Links</td><td>What the number promises, and the vertex where a component closes</td></tr>
    <tr><td><code>TS-02</code></td><td>On-Stack Check</td><td>An edge to a finished component must not count</td></tr>
    <tr><td><code>TS-03</code></td><td>Worked Example</td><td>Numbers, stack and pops for eight services</td></tr>
    <tr><td><code>TS-04</code></td><td>Iterative Tarjan</td><td>An explicit stack, and Pearce's version with less memory</td></tr>
    <!-- Alternative SCC Algorithms -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Alternative SCC Algorithms</h3></td>
    <td><code>AS-05</code></td><td>Kosaraju's Algorithm</td><td>Two walks and a reversed graph, easier to prove, twice the traffic</td></tr>
    <tr><td><code>AS-06</code></td><td>Parallel SCC</td><td>Forward and backward reach from one pivot, and trimming the easy ones</td></tr>
    <!-- Condensed Graphs -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Condensed Graphs</h3></td>
    <td><code>CG-07</code></td><td>Condensation Graph</td><td>Always acyclic, and already in reverse topological order</td></tr>
    <tr><td><code>CG-08</code></td><td>2-SAT</td><td>Implications, and why x and not-x in one knot means impossible</td></tr>
    <tr><td><code>CG-09</code></td><td>Loop & Call Graph Analysis</td><td>How compilers find what repeats, and analyses that run per knot</td></tr>
    <!-- SCCs in Real Graphs -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>SCCs in Real Graphs</h3></td>
    <td><code>SR-10</code></td><td>Circular Imports</td><td>Undefined at start, fine later, and which edge to cut</td></tr>
    <tr><td><code>SR-11</code></td><td>Service Startup Deadlock</td><td>The cold start that no order can solve</td></tr>
    <tr><td><code>SR-12</code></td><td>Fraud Rings</td><td>Money that comes back, and why size alone isn't fraud</td></tr>
    <tr><td><code>SR-13</code></td><td>Bow-Tie Web Structure</td><td>A study of 200 million pages found 28 % in the core, in 2000</td></tr>
    <!-- Dynamic Graphs -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Dynamic Graphs</h3></td>
    <td><code>DG-14</code></td><td>Incremental SCC</td><td>Keeping components up to date while edges arrive</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Tarjan vs Kosaraju vs Gabow</td><td>Passes, memory and output order</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Number**: The order of discovery, 4 bytes
- [L1] **Low-link**: The oldest open vertex you can get back to
- [L2] **Stack**: Vertices whose knot isn't settled yet
- [L3] **Component**: A knot in which everyone reaches everyone
- [L4] **Condensed graph**: Knots as points, and no circles left
- [L5] **Web**: A core, pages that lead in and pages that lead out

## Reference graph
1,000,000 modules, 16,000,000 imports, 12 bytes of state per vertex, on REF-M

## Running example
Eight services call each other, and three knots appear
