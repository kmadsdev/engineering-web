<!-- AD-08.50 | plan | S -->
# Replication Lag
`AD-08.50` [Distributed Systems](../../README.md) › Replication › Replication Mechanics

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A follower is behind by bytes that didn't arrive, bytes not yet flushed and bytes not yet applied. Each has another cause and another cure. The page separates them with one query and follows a lag that grows from 200 ms to 40 minutes after one batch job.

**Needs**: [Single-Leader Replication](../../replication-topologies/single-leader-replication/README.md). **Leads to**: [Read-Your-Writes](../../consistency-models/read-your-writes/README.md), [Monotonic Reads](../../consistency-models/monotonic-reads/README.md), [Failover & Promotion](../failover-promotion/README.md), [Queueing & Utilization](../../../reliability-performance/performance-laws/queueing-utilization/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Lag Components -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Lag Components</h3></td>
    <td><code>LC-01</code></td><td>Send, Flush & Replay Lag</td><td>Which part is network, disk and CPU, with the query</td></tr>
    <tr><td><code>LC-02</code></td><td>Time vs Byte Lag</td><td>Why time since last replay shows 1 hour on an idle database</td></tr>
    <tr><td><code>LC-03</code></td><td>Catch-Up Time</td><td>How long 60 GB of backlog takes at 25 MB/s in and 10 MB/s arriving</td></tr>
    <!-- Causes -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Causes</h3></td>
    <td><code>CA-04</code></td><td>Bulk Deletes</td><td>The batch job, minute by minute, and the version in small steps</td></tr>
    <tr><td><code>CA-05</code></td><td>Replay Bottleneck</td><td>When replay can't use the machine</td></tr>
    <tr><td><code>CA-06</code></td><td>Long-Running Replica Queries</td><td>A long query on the follower</td></tr>
    <!-- Mitigation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Mitigation</h3></td>
    <td><code>MI-07</code></td><td>Replica Removal Threshold</td><td>A limit that doesn't empty the whole pool</td></tr>
    <tr><td><code>MI-08</code></td><td>Writer Throttling</td><td>How large sites make batch jobs watch the lag</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Record**: Flushed on L, not yet applied on F1
- [L1] **Queue**: Bytes between two positions
- [L2] **Rate**: Arrival against replay
- [L3] **Follower**: Reads that are as old as the queue
- [L4] **Service**: Users who see yesterday, failovers that lose today

## Reference follower
F1 at 0.6 ms from L, 10 MB/s of log, replay limit 25 MB/s, 200 ms behind on average

## Running example
A nightly DELETE of 20 million rows leaves F1 40 minutes behind
