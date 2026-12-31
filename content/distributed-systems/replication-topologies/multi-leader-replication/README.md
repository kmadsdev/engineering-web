<!-- AD-08.45 | plan | M -->
# Multi-Leader Replication
`AD-08.45` [Distributed Systems](../../README.md) › Replication › Replication Topologies

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Virginia and Frankfurt both accept a new price for the same product, and both say yes. 90 ms later each learns that it wasn't alone. The page follows that conflict and its quieter relatives, unique names, counters and deletes, and shows designs that keep two leaders from touching one row.

**Needs**: [Single-Leader Replication](../single-leader-replication/README.md), [Last-Write-Wins](../../conflict-handling/last-write-wins/README.md). **Leads to**: [Conflict-Free Replicated Data Types (CRDTs)](../../conflict-handling/conflict-free-replicated-data-types/README.md), [Geographic Sharding](../../sharding-strategies/geographic-sharding/README.md), [Multi-Region Strategies (Active-Passive, Active-Active)](../../../reliability-performance/disaster-recovery/multi-region-strategies/README.md), [Siblings & Application Merges](../../conflict-handling/siblings-application-merges/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Write Conflicts -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Write Conflicts</h3></td>
    <td><code>WC-01</code></td><td>Update-Update Conflicts</td><td>Both commits and both arrivals, message by message</td></tr>
    <tr><td><code>WC-02</code></td><td>Conflict Rate</td><td>Expected conflicts per day from rate, window and row count</td></tr>
    <tr><td><code>WC-03</code></td><td>Cross-Row Conflicts</td><td>Two users with one name, two doctors off duty</td></tr>
    <tr><td><code>WC-04</code></td><td>Update-Delete Conflicts</td><td>Which one should win, and what comes back from the dead</td></tr>
    <!-- Change Propagation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Change Propagation</h3></td>
    <td><code>CP-05</code></td><td>Origin Tracking</td><td>Origin tags that stop a change from going round forever</td></tr>
    <tr><td><code>CP-06</code></td><td>Replication Topologies</td><td>What one dead node does to each</td></tr>
    <tr><td><code>CP-07</code></td><td>Causality Violations</td><td>How two paths deliver cause after effect</td></tr>
    <!-- Conflict Avoidance -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Conflict Avoidance</h3></td>
    <td><code>CA-08</code></td><td>Home Region per Row</td><td>How routing each customer to one leader removes most conflicts</td></tr>
    <tr><td><code>CA-09</code></td><td>Partitioned Sequences</td><td>Keys that can't collide, and their limits</td></tr>
    <tr><td><code>CA-10</code></td><td>Conflict Resolution Rules</td><td>Newest, by site, by column or by code, with what each loses</td></tr>
    <tr><td><code>CA-11</code></td><td>Schema Changes on Several Leaders</td><td>Why altering a table on two leaders is a project</td></tr>
    <!-- Production -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Production</h3></td>
    <td><code>PR-12</code></td><td>PostgreSQL, MySQL & DynamoDB</td><td>What their multi-leader modes promise and refuse</td></tr>
    <tr><td><code>PR-13</code></td><td>Offline Clients</td><td>Offline apps as thousands of leaders</td></tr>
    <tr><td><code>PR-14</code></td><td>Replication Loops & Silent Divergence</td><td>Reused keys, endless loops and silent divergence</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Formulas & Constants</td><td>Conflict rate with worked numbers</td></tr>
    <tr><td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Row**: One key with two parents
- [L1] **Change**: A write with its place of origin
- [L2] **Pair**: Two leaders that send each other changes
- [L3] **Topology**: Ring, star or everyone to everyone
- [L4] **Region**: Writes at 1 ms instead of 90
- [L5] **Device**: A phone that is its own leader while offline

## Reference pair
leaders in Virginia and Frankfurt, 90 ms apart, 1,000 writes/s each, 10 million rows

## Running example
Product 42 gets the price 19.90 in Virginia and 24.90 in Frankfurt within 90 ms
