<!-- AD-07.09 | plan | S -->
# Storage & Bandwidth Growth
`AD-07.09` [System Design](../../README.md) › Design Process › Capacity Estimation

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Traffic goes up and down, storage only goes up. The page starts with the bytes that one order leaves behind and ends at the date on which a table no longer fits the largest machine you can rent.

**Needs**: [Back-of-the-Envelope Math](../back-of-the-envelope-math/README.md). **Leads to**: [Table Partitioning](../../../data-storage/query-performance/table-partitioning/README.md), [Storage Classes & Lifecycle Rules](../../../data-storage/object-storage-features/storage-classes-lifecycle-rules/README.md), [Data Transfer Costs](../../../cloud/finops/data-transfer-costs/README.md), [Retention & Deletion](../../../data-engineering/data-governance/retention-deletion/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Bytes per Order -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Bytes per Order</h3></td>
    <td><code>BP-01</code></td><td>Row Size with Overhead</td><td>Headers, padding, indexes and empty space</td></tr>
    <tr><td><code>BP-02</code></td><td>Replication Factor of Copies</td><td>From 1.2 GB per day to what is really stored</td></tr>
    <tr><td><code>BP-03</code></td><td>Log Volume</td><td>Why the description of a sale is larger than the sale</td></tr>
    <!-- Projection -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Projection</h3></td>
    <td><code>PR-04</code></td><td>Linear vs Quadratic Growth</td><td>Constant traffic grows storage linearly, growing traffic squares it</td></tr>
    <tr><td><code>PR-05</code></td><td>Time to Full</td><td>Solving for the date instead of the size</td></tr>
    <tr><td><code>PR-06</code></td><td>Egress Volume</td><td>When moving data costs more than keeping it</td></tr>
    <!-- Growth Control -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Growth Control</h3></td>
    <td><code>GC-07</code></td><td>Expiry, Archive, Compression & Rollups</td><td>What each saves and what each makes impossible</td></tr>
    <tr><td><code>GC-08</code></td><td>Unbounded Tables</td><td>How a 40 TB events table was nobody's decision</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Formulas</td><td>Growth equations with worked numbers</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Row**: 1.2 KB of data, 0.7 KB of indexes
- [L1] **Day**: 1.2 GB of new order rows
- [L2] **Copy**: Replicas, backups, the warehouse, the logs
- [L3] **Decade**: A line that never bends down
- [L4] **Bill**: Bytes at rest against bytes moved

## Reference shop
Maré, 1 M orders per day, 1.2 KB per order with its lines and address, 3 copies, 7 years of legal retention

## Running example
One order of 1.2 KB, multiplied by indexes, replicas, backups and seven years
