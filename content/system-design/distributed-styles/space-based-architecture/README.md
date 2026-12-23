<!-- AD-07.32 | plan | S -->
# Space-Based Architecture
`AD-07.32` [System Design](../../README.md) › Architecture Styles › Distributed Styles

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

If the database is the ceiling, answer from memory that every node shares and write to disk later. The page starts with one ticket held in RAM on three nodes and ends with concert sales where a lost minute costs more than a lost machine.

**Needs**: [Stateless vs Stateful Services](../../core-trade-offs/stateless-vs-stateful-services/README.md), [Write-Behind](../../caching-strategies/write-behind/README.md). **Leads to**: [Design a Flash Sale](../../medium-system-problems/design-a-flash-sale/README.md), [Data Locality](../../../distributed-systems/cluster-scheduling/data-locality/README.md), [Distributed Caches (Redis, Memcached)](../../cache-operations/distributed-caches/README.md), [Autoscaling Groups](../../../cloud/compute/autoscaling-groups/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Data Grid -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Data Grid</h3></td>
    <td><code>DG-01</code></td><td>Replicated In-Memory State</td><td>What a sale touches, in microseconds</td></tr>
    <tr><td><code>DG-02</code></td><td>Processing Units</td><td>Code and rows in the same process</td></tr>
    <tr><td><code>DG-03</code></td><td>Asynchronous Persistence</td><td>A write queue and its 900 ms of risk</td></tr>
    <!-- Limits -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Limits</h3></td>
    <td><code>LI-04</code></td><td>Write Conflicts</td><td>Who decides without a database lock</td></tr>
    <tr><td><code>LI-05</code></td><td>Grid Warm-Up</td><td>Starting 12 units from an empty memory</td></tr>
    <tr><td><code>LI-06</code></td><td>Data Loss Window</td><td>What is gone when two of three nodes die</td></tr>
    <!-- Decisions -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Decisions</h3></td>
    <td><code>DE-07</code></td><td>Data Grid vs Cache</td><td>Why most teams need the smaller of the two</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Object**: A seat in RAM, on two or three nodes
- [L1] **Unit**: Code and its share of the data in one process
- [L2] **Grid**: Memory that acts as one store
- [L3] **Writer**: A queue that carries changes to disk
- [L4] **Evening**: 400,000 people, one hour, then silence

## Reference sale
A concert with 60,000 seats, 400,000 buyers, 12 processing units, a grid of 48 GB

## Running example
Seat 14F, sold in the memory of three nodes, 900 ms before the database hears of it
