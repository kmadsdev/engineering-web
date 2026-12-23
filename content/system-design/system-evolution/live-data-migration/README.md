<!-- AD-07.66 | plan | L -->
# Live Data Migration (Dual Writes)
`AD-07.66` [System Design](../../README.md) › Service Boundaries › System Evolution

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Moving data is easy, moving data that changes is a race with two writers. The page starts with one order that is updated while its old copy is on the way and ends with a cutover of 800 ms, after nine weeks of preparation and with a way back.

**Needs**: [Expand & Contract](../expand-contract/README.md), [Durability (Stays saved)](../../../data-storage/acid/durability/README.md). **Leads to**: [Transactional Outbox](../../../distributed-systems/transaction-protocols/transactional-outbox/README.md), [Change Data Capture (CDC)](../../../data-engineering/pipelines/change-data-capture/README.md), [Rebalancing & Resharding](../../../distributed-systems/shard-operations/rebalancing-resharding/README.md), [Backfills](../../../data-engineering/pipelines/backfills/README.md), [Parallel Run (Shadow Traffic)](../parallel-run/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Write Races -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Write Races</h3></td>
    <td><code>WR-01</code></td><td>Stale Copy Overwrite</td><td>How a stale copy overwrites a new row</td></tr>
    <tr><td><code>WR-02</code></td><td>Dual-Write Data Loss</td><td>Two writes, one crash, no error</td></tr>
    <tr><td><code>WR-03</code></td><td>Write Ordering</td><td>Version, timestamp or log position as the referee</td></tr>
    <!-- Change Capture Options -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Change Capture Options</h3></td>
    <td><code>CC-04</code></td><td>Application Dual Writes</td><td>What it catches and the three cases it can't</td></tr>
    <tr><td><code>CC-05</code></td><td>Log-Based Replication</td><td>Following changes from the database itself</td></tr>
    <tr><td><code>CC-06</code></td><td>Snapshot & Catch-Up</td><td>Joining the copy and the stream without a gap</td></tr>
    <!-- Backfill -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Backfill</h3></td>
    <td><code>BA-07</code></td><td>Batch Size & Throttling</td><td>Rows/s, hours, and a brake tied to replica lag</td></tr>
    <tr><td><code>BA-08</code></td><td>Keyset Iteration</td><td>Why page 900,000 never ends</td></tr>
    <tr><td><code>BA-09</code></td><td>Idempotent Checkpoints</td><td>Checkpoints and writes that can run twice</td></tr>
    <tr><td><code>BA-10</code></td><td>Invalid Legacy Rows</td><td>Values from 2014 that the new schema refuses</td></tr>
    <!-- Verification -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Verification</h3></td>
    <td><code>VE-11</code></td><td>Counts, Checksums & Full Comparison</td><td>Four levels of comparison and what each misses</td></tr>
    <tr><td><code>VE-12</code></td><td>Comparison under Writes</td><td>Reading both sides of a row that is changing</td></tr>
    <tr><td><code>VE-13</code></td><td>Shadow Reads</td><td>Shadow reads and the difference rate that you accept</td></tr>
    <!-- Cutover -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Cutover</h3></td>
    <td><code>CU-14</code></td><td>Write Pause & Switch</td><td>Stop, drain, compare positions, switch, start</td></tr>
    <tr><td><code>CU-15</code></td><td>Forgotten Writers</td><td>The cron job on a machine that nobody listed</td></tr>
    <tr><td><code>CU-16</code></td><td>Sequences, Triggers & Grants</td><td>The things that aren't rows</td></tr>
    <tr><td><code>CU-17</code></td><td>Reverse Replication</td><td>Feeding the old store from the new, for two weeks</td></tr>
    <tr><td><code>CU-18</code></td><td>Phased Cutover by Tenant</td><td>When you can cut over in slices</td></tr>
    <!-- Execution -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Execution</h3></td>
    <td><code>EX-19</code></td><td>Migration Gates</td><td>What must be true before each next step</td></tr>
    <tr><td><code>EX-20</code></td><td>Stripe, Notion & GitHub</td><td>Their steps next to these</td></tr>
    <tr><td><code>EX-21</code></td><td>Dual-Write Cleanup</td><td>The double write that is still there two years later</td></tr>
    <tr><td><code>EX-22</code></td><td>TSB Migration Failure, 2018</td><td>A bank moved over one weekend, and customers locked out for weeks</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-23</code></td><td>Formulas</td><td>Backfill time, catch-up time and error bounds with worked numbers</td></tr>
    <tr><td><code>RF-24</code></td><td>Code Lab</td><td>A migration with a live writer that finds its own lost rows</td></tr>
    <tr><td><code>RF-25</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-26</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Row**: Two copies, one of them older
- [L1] **Race**: Copy and update in the same second
- [L2] **Batch**: 1,000 rows without hurting the shop
- [L3] **Position**: The point in the log where the copy began
- [L4] **Comparison**: Counts, sums, then every row
- [L5] **Cutover**: 800 ms in which nobody may write
- [L6] **Way back**: The new store feeds the old
- [L7] **Program**: Nine weeks, six gates

## Reference shop
Maré's orders, 1.3 B rows, 4 TB, 2,800 orders/min at peak, one PostgreSQL to eight

## Running example
Order 8 412 907, copied at 02:14:07 and changed by its owner at 02:14:07 too
