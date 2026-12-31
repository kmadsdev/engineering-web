<!-- AD-08.49 | plan | M -->
# Replication Logs
`AD-08.49` [Distributed Systems](../../README.md) › Replication › Replication Mechanics

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

One UPDATE can travel as 60 bytes of SQL, as 8 KB of a changed page or as two row images. The choice decides about upgrades, disk space and whether the copy is even equal. The page decodes the same change in each format, byte by byte, and matches formats to jobs.

**Needs**: [Write-Ahead Log (WAL)](../../../data-storage/engine-internals/write-ahead-log/README.md), [Single-Leader Replication](../../replication-topologies/single-leader-replication/README.md). **Leads to**: [Change Data Capture (CDC)](../../../data-engineering/pipelines/change-data-capture/README.md), [Major Version Upgrades](../../../data-storage/day-to-day-operations/major-version-upgrades/README.md), [State Machine Replication](../../consensus/state-machine-replication/README.md), [Log Segments & Offsets](../../log-internals/log-segments-offsets/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Log Formats -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Log Formats</h3></td>
    <td><code>LF-01</code></td><td>Statement-Based Replication</td><td>60 bytes that give different results on two servers</td></tr>
    <tr><td><code>LF-02</code></td><td>Physical Replication</td><td>Exact bytes at an exact place, and only for the same version</td></tr>
    <tr><td><code>LF-03</code></td><td>Row-Based (Logical) Replication</td><td>Before and after images, readable by anyone</td></tr>
    <tr><td><code>LF-04</code></td><td>Log Volume</td><td>Log volume of the same UPDATE in every format, measured</td></tr>
    <!-- Record Structure -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Record Structure</h3></td>
    <td><code>RS-05</code></td><td>PostgreSQL WAL Record</td><td>Header, block reference and data, decoded with pg_waldump</td></tr>
    <tr><td><code>RS-06</code></td><td>MySQL Row Event</td><td>Table map, columns and images, decoded with mysqlbinlog</td></tr>
    <tr><td><code>RS-07</code></td><td>Full-Page Images</td><td>A change of 200 bytes that writes 8,192, in two lines and a link</td></tr>
    <!-- Positions -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Positions</h3></td>
    <td><code>PO-08</code></td><td>LSN, Binlog Position & GTID</td><td>What names a point, and which one survives a failover</td></tr>
    <tr><td><code>PO-09</code></td><td>Gaps & Duplicate Transactions</td><td>What a replica does with a transaction it already has</td></tr>
    <!-- Capabilities -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Capabilities</h3></td>
    <td><code>CA-10</code></td><td>Cross-Version Replication</td><td>Why only logical logs cross a major version</td></tr>
    <tr><td><code>CA-11</code></td><td>Replication Filters</td><td>Filters, and foreign keys that point to nothing</td></tr>
    <tr><td><code>CA-12</code></td><td>Logical Replication Limits</td><td>Sequences, schema changes and large objects</td></tr>
    <tr><td><code>CA-13</code></td><td>Change Data Capture Source</td><td>The same log as a source for change capture, in two lines and a link</td></tr>
    <tr><td><code>CA-14</code></td><td>Abandoned Replication Slots</td><td>A forgotten slot that filled the leader's disk, and drift after unsafe statements</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Format Table</td><td>Size, safety, version and filter by format</td></tr>
    <tr><td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Byte**: A field in one log record
- [L1] **Record**: One change with a position
- [L2] **Format**: Statement, page or row
- [L3] **Decoder**: Turns pages back into rows
- [L4] **Replica**: Same version or another one, all tables or some
- [L5] **Ecosystem**: Search, caches and warehouses fed from the same log

## Reference statement
UPDATE of 1,000 rows of 200 bytes in PostgreSQL and MySQL, 8 KB pages, 60 bytes of SQL

## Running example
The statement that adds 1 % interest to 1,000 accounts, as each log writes it
