<!-- AD-08.102 | plan | M -->
# Task Placement & Bin Packing
`AD-08.102` [Distributed Systems](../../README.md) › Cluster Management › Cluster Scheduling

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

One machine has 3 cores and no memory left, another has memory and no cores. Together they have room for a task that fits on neither. The page places five tasks by hand under three rules, counts stranded cores over a cell, and adds the wishes that make the puzzle harder: spread, hardware and neighbors.

**Needs**: [Cluster Managers (Borg, Mesos)](../cluster-managers/README.md). **Leads to**: [Priorities & Preemption](../priorities-preemption/README.md), [Affinity, Taints & Topology Spread](../../../devops-platform/scheduling-scaling/affinity-taints-topology-spread/README.md), [Capacity Planning](../../../reliability-performance/performance-practice/capacity-planning/README.md), [Gang Scheduling](../gang-scheduling/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Packing Rules -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Packing Rules</h3></td>
    <td><code>PR-01</code></td><td>Resource Stranding</td><td>How cores and memory get stranded</td></tr>
    <tr><td><code>PR-02</code></td><td>First Fit, Best Fit & Spread</td><td>First fit, best fit and spread on the same five tasks</td></tr>
    <tr><td><code>PR-03</code></td><td>Multi-Dimensional Packing</td><td>Why the best machine depends on the shape of the request</td></tr>
    <tr><td><code>PR-04</code></td><td>NP-Hardness & Heuristics</td><td>Why the exact solution is out of reach, and how close simple rules get</td></tr>
    <!-- Constraints -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Constraints</h3></td>
    <td><code>CO-05</code></td><td>Failure Domain Spreading</td><td>Spreading 200 tasks, and what it costs in packing</td></tr>
    <tr><td><code>CO-06</code></td><td>Hardware Constraints</td><td>Filters that shrink 10,000 machines to 50</td></tr>
    <tr><td><code>CO-07</code></td><td>Affinity & Anti-Affinity</td><td>Attraction and repulsion, and the queue they cause</td></tr>
    <!-- Fleet Dynamics -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Fleet Dynamics</h3></td>
    <td><code>FD-08</code></td><td>Fragmentation</td><td>How a well-packed cell decays in a week, simulated</td></tr>
    <tr><td><code>FD-09</code></td><td>Defragmentation</td><td>Repacking, its gain and its disruption</td></tr>
    <tr><td><code>FD-10</code></td><td>Large-Task Reservation</td><td>Order of the queue, and room kept free for giants</td></tr>
    <tr><td><code>FD-11</code></td><td>Overcommitment</td><td>Packing by request or by use, and the risk of the second</td></tr>
    <!-- Evaluation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Evaluation</h3></td>
    <td><code>EV-12</code></td><td>Cell Compaction</td><td>Compaction as a fair way to compare rules</td></tr>
    <tr><td><code>EV-13</code></td><td>Solver-Based & Learned Schedulers</td><td>Solvers and models, and where they're used</td></tr>
    <tr><td><code>EV-14</code></td><td>Blast Radius of Dense Packing</td><td>A machine lost with the whole service on it</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Code Lab</td><td>Three rules on 1,000 machines, with stranded cores</td></tr>
    <tr><td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Request**: A small vector of cores, memory and more
- [L1] **Machine**: A box with several sizes at once
- [L2] **Rule**: A filter and a score
- [L3] **Placement**: One choice that can't be taken back cheaply
- [L4] **Cell**: Stranded cores that nobody can use
- [L5] **Budget**: Machines bought because of bad packing

## Reference machine
64 cores and 256 GB, tasks of 2 cores + 4 GB, 8 cores + 64 GB and 1 core + 16 GB, 10,000 machines

## Running example
Five tasks and three half-full machines, placed by first fit, best fit and spread
