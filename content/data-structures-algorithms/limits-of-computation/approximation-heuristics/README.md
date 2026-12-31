<!-- HP-04.08 | plan | M -->
# Approximation & Heuristics
`HP-04.08` [Data Structures & Algorithms](../../README.md) › Complexity › Limits of Computation

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

When the best answer costs centuries, a provably good one can cost milliseconds. The page starts with one swap of two edges in a tour and ends with schedulers that pack millions of tasks, always asking how far from the optimum the answer can be.

**Needs**: [P, NP & NP-Completeness](../p-np-np-completeness/README.md), [Greedy Algorithms](../../algorithm-paradigms/greedy-algorithms/README.md). **Leads to**: [Search Pruning](../../optimization/search-pruning/README.md), [Route Optimization](../../../internet-platforms/dispatch-logistics/route-optimization/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Approximation Algorithms -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Approximation Algorithms</h3></td>
    <td><code>AA-01</code></td><td>Vertex Cover 2-Approximation</td><td>A bound from a matching, without knowing the optimum</td></tr>
    <tr><td><code>AA-02</code></td><td>Christofides Algorithm</td><td>A spanning tree plus a matching stays within 1.5 of every metric tour</td></tr>
    <tr><td><code>AA-03</code></td><td>Knapsack FPTAS</td><td>Within 1 % by rounding values, with accuracy and time on one dial</td></tr>
    <tr><td><code>AA-04</code></td><td>LP Relaxation & Rounding</td><td>What a linear program says about an integer answer</td></tr>
    <tr><td><code>AA-05</code></td><td>Inapproximability</td><td>Set cover has no factor better than ln n unless P = NP</td></tr>
    <!-- Local Search -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Local Search</h3></td>
    <td><code>LS-06</code></td><td>2-Opt & Or-Opt</td><td>A delta computed from 4 distances, not from the whole tour</td></tr>
    <tr><td><code>LS-07</code></td><td>Lin-Kernighan</td><td>Deeper chains of swaps that usually end within a few percent</td></tr>
    <tr><td><code>LS-08</code></td><td>Simulated Annealing</td><td>Accepting a worse tour with probability e^(-d/T)</td></tr>
    <tr><td><code>LS-09</code></td><td>Escaping Local Optima</td><td>Restarts, perturbation and tabu lists, instead of the same tour every night</td></tr>
    <!-- Solution Quality -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Solution Quality</h3></td>
    <td><code>SQ-10</code></td><td>Computable Lower Bounds</td><td>1-trees and LP duals, and the gap a solver prints</td></tr>
    <tr><td><code>SQ-11</code></td><td>Optimal TSP Tours</td><td>85,900 cities solved exactly by Concorde, after heuristics had found the tour</td></tr>
    <tr><td><code>SQ-12</code></td><td>Benchmarking Heuristics</td><td>Time to quality curves instead of one lucky run</td></tr>
    <!-- Approximation in Operations -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Approximation in Operations</h3></td>
    <td><code>AO-13</code></td><td>Bin Packing</td><td>First fit decreasing, 11/9 of the optimum, and why schedulers accept worse</td></tr>
    <tr><td><code>AO-14</code></td><td>Plan Stability</td><td>A 1 % better plan that moves every driver is a bad plan</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Approximation Guarantees</td><td>Factor, running time and hardness limit for 10 problems</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Move**: Swap two edges, keep it if the tour gets shorter
- [L1] **Local optimum**: A tour where no single move helps
- [L2] **Bound**: A number the optimum can't beat
- [L3] **Guarantee**: At most 1.5 or 2 times the optimum, proved
- [L4] **Solver**: Bound and solution close in on each other
- [L5] **Operation**: Trucks, clusters and aircraft crews planned every night

## Reference instance
1000 delivery stops in a plane, and 20 jobs for machines with 64 cores

## Running example
A tour of 6 stops, built by nearest neighbor and repaired by 2-opt
