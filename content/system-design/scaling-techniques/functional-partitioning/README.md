<!-- AD-07.70 | plan | S -->
# Functional Partitioning
`AD-07.70` [System Design](../../README.md) › Scaling & Caching › Scaling Techniques

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Before you cut one table into pieces, move whole tables to their own machines. The page starts with one table of page views that eats 45 % of the writes and ends with a date, the month in which this trick is used up.

**Needs**: [Vertical vs Horizontal Scaling](../vertical-vs-horizontal-scaling/README.md). **Leads to**: [Database per Service](../../microservice-patterns/database-per-service/README.md), [Choosing a Shard Key](../../../distributed-systems/shard-operations/choosing-a-shard-key/README.md), [Table Partitioning](../../../data-storage/query-performance/table-partitioning/README.md), [Live Data Migration (Dual Writes)](../../system-evolution/live-data-migration/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Table Selection -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Table Selection</h3></td>
    <td><code>TS-01</code></td><td>Load per Table</td><td>Reading 86 tables by writes, reads and size</td></tr>
    <tr><td><code>TS-02</code></td><td>Join Groups</td><td>Finding the lines with the fewest crossings</td></tr>
    <tr><td><code>TS-03</code></td><td>Write-Heavy Side Tables</td><td>Why <code>page_views</code> goes first</td></tr>
    <!-- Table Move -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Table Move</h3></td>
    <td><code>TM-04</code></td><td>Move Sequence</td><td>The order that keeps the shop open</td></tr>
    <tr><td><code>TM-05</code></td><td>Logical before Physical Split</td><td>When a second connection string is all that changes</td></tr>
    <!-- Limits -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Limits</h3></td>
    <td><code>LI-06</code></td><td>Runway after a Split</td><td>60 % growth per year against 45 % relief</td></tr>
    <tr><td><code>LI-07</code></td><td>Indivisible Core Table</td><td>Why <code>orders</code> ends the trick</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Formulas</td><td>Relief and time bought with worked numbers</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Table**: Hot, large and loosely tied
- [L1] **Group**: Tables that join each other
- [L2] **Database**: Relieved, for a while
- [L3] **Date**: When the largest group is full again
- [L4] **Company**: A database per function, then shards per function

## Reference shop
Maré's PostgreSQL 17 at 82 % CPU, 86 tables, growth of 60 % per year

## Running example
The table `page_views`, 45 % of all writes and 0 % of the money, on its way out
