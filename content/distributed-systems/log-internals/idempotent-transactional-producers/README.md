<!-- AD-08.99 | plan | M -->
# Idempotent & Transactional Producers
`AD-08.99` [Distributed Systems](../../README.md) › Messaging › Log Internals

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

The producer sends batch 7, hears nothing and sends it again. Three numbers in the header tell the broker that it already has it. The same numbers, kept by a coordinator, make writes to many partitions all or nothing. The page follows one read-compute-write step through both, with every request and every marker in the log.

**Needs**: [In-Sync Replicas & the High Watermark](../in-sync-replicas-the-high-watermark/README.md), [At-Least-Once Delivery](../../delivery-guarantees/at-least-once-delivery/README.md). **Leads to**: [Exactly-Once Processing](../../delivery-guarantees/exactly-once-processing/README.md), [Two-Phase Commit (2PC)](../../transaction-protocols/two-phase-commit/README.md), [Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md), [Stateful Operators & Checkpoints](../../../data-engineering/stream-processing/stateful-operators-checkpoints/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Idempotent Producer -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Idempotent Producer</h3></td>
    <td><code>IP-01</code></td><td>Producer ID, Epoch & Sequence</td><td>ID, epoch and sequence in the header, and the broker's check</td></tr>
    <tr><td><code>IP-02</code></td><td>Duplicate Batch Detection</td><td>Accepted, answered and dropped, message by message</td></tr>
    <tr><td><code>IP-03</code></td><td>In-Flight Batches</td><td>How order survives when batch 6 fails and 7 doesn't</td></tr>
    <tr><td><code>IP-04</code></td><td>Producer Restart</td><td>Why a restart ends the protection</td></tr>
    <!-- Transactions -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Transactions</h3></td>
    <td><code>TR-05</code></td><td>Transaction Requests</td><td>Begin, add, write, offsets and commit with their fields</td></tr>
    <tr><td><code>TR-06</code></td><td>Transaction Log</td><td>States on disk, and the instant at which it's decided</td></tr>
    <tr><td><code>TR-07</code></td><td>Commit & Abort Markers</td><td>What a commit writes to each partition</td></tr>
    <tr><td><code>TR-08</code></td><td>Last Stable Offset</td><td>How the last stable offset holds readers back</td></tr>
    <tr><td><code>TR-09</code></td><td>Aborted Records</td><td>How readers skip records that were rolled back</td></tr>
    <!-- Failure Cases -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Failure Cases</h3></td>
    <td><code>FC-10</code></td><td>Transaction Recovery</td><td>Recovery by name, with the epoch raised</td></tr>
    <tr><td><code>FC-11</code></td><td>Zombie Fencing</td><td>Which request refuses it</td></tr>
    <tr><td><code>FC-12</code></td><td>Hanging Transactions</td><td>A partition that nobody can read past, and how 4.0 prevents it</td></tr>
    <tr><td><code>FC-13</code></td><td>Coordinator Failover</td><td>Finishing markers from the log</td></tr>
    <!-- Costs & Comparison -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Costs & Comparison</h3></td>
    <td><code>CC-14</code></td><td>Transaction Overhead</td><td>Overhead for 10 and for 10,000 records per commit, computed</td></tr>
    <tr><td><code>CC-15</code></td><td>Kafka Transactions vs 2PC</td><td>The same roles, and what differs</td></tr>
    <tr><td><code>CC-16</code></td><td>Torn Transactions (Jepsen)</td><td>What Jepsen saw with automatic commits</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-17</code></td><td>Error Codes</td><td>Fenced, out of order, unknown ID and what to do</td></tr>
    <tr><td><code>RF-18</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-19</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Number**: Producer ID, epoch and sequence in each batch
- [L1] **Partition**: The last 5 batches of each producer, remembered
- [L2] **Coordinator**: A broker with a log of transactions
- [L3] **Marker**: A commit or abort record among the data
- [L4] **Reader**: Waits behind the oldest open transaction
- [L5] **Application**: One name that fences its former self

## Reference producer
ID 4711, epoch 3, 5 open batches per partition, transaction totals-1 over 2 partitions and the offsets topic

## Running example
The job reads payment P1, writes a new total and an audit record, and dies before the commit
