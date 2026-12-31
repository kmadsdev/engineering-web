<!-- HP-04.07 | plan | M -->
# Reductions
`HP-04.07` [Data Structures & Algorithms](../../README.md) › Complexity › Limits of Computation

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A reduction is a translator that turns one problem's input into another's. The page builds one from a 3-clause formula to a graph, then uses the same tool the other way round, to feed schedules and routes to solvers that took decades to tune.

**Needs**: [P, NP & NP-Completeness](../p-np-np-completeness/README.md). **Leads to**: [Maximum Flow](../../graph-algorithms/maximum-flow/README.md), [Approximation & Heuristics](../approximation-heuristics/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Reduction Construction -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reduction Construction</h3></td>
    <td><code>RC-01</code></td><td>3-SAT to Clique</td><td>Three clauses become 9 vertices, and an edge means "no contradiction"</td></tr>
    <tr><td><code>RC-02</code></td><td>Correctness in Both Directions</td><td>The half that beginners forget, with a broken example</td></tr>
    <tr><td><code>RC-03</code></td><td>Gadgets</td><td>Wires and switches made of vertices</td></tr>
    <!-- Direction of Reduction -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Direction of Reduction</h3></td>
    <td><code>DR-04</code></td><td>Reversed Reductions</td><td>Turning your problem into SAT proves nothing about hardness</td></tr>
    <tr><td><code>DR-05</code></td><td>Bipartite Matching to Flow</td><td>Reducing to something solved, and inheriting its algorithm</td></tr>
    <tr><td><code>DR-06</code></td><td>Self-Reduction</td><td>A yes/no oracle asked n times returns the solution</td></tr>
    <!-- Fine-Grained Complexity -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Fine-Grained Complexity</h3></td>
    <td><code>FG-07</code></td><td>Edit Distance Lower Bound</td><td>Beating n² would break the strong exponential time hypothesis</td></tr>
    <tr><td><code>FG-08</code></td><td>3SUM-Hardness</td><td>Three points on a line, and a family of n² problems</td></tr>
    <tr><td><code>FG-09</code></td><td>Sorting to Convex Hull</td><td>A reduction that carries the n log n bound along</td></tr>
    <!-- Solver Encodings -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Solver Encodings</h3></td>
    <td><code>SE-10</code></td><td>Scheduling as SAT</td><td>Shifts, rest rules and preferences as clauses and integers</td></tr>
    <tr><td><code>SE-11</code></td><td>Encoding Size</td><td>One-hot, order and binary, and the clauses each one costs</td></tr>
    <tr><td><code>SE-12</code></td><td>SMT Solvers</td><td>How compilers, chip tools and cloud policy checks share one kind of engine</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Reduction Map</td><td>From SAT to 12 problems, with the gadget of each</td></tr>
    <tr><td><code>RF-14</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Literal**: One variable or its opposite
- [L1] **Gadget**: A small piece of the target that behaves like a clause
- [L2] **Translation**: A function that runs in polynomial time
- [L3] **Direction**: From known hard to new, or from new to solved
- [L4] **Solver**: SAT, LP and flow engines as a common back end
- [L5] **Theory**: Lower bounds for problems nobody could speed up

## Reference translation
A 3-SAT formula with 3 clauses into a graph with 9 vertices

## Running example
Assigning 5 on-call engineers to 5 shifts, rewritten as a flow problem
