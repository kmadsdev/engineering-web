<!-- AD-08.17 | plan | M -->
# Hybrid Logical Clocks
`AD-08.17` [Distributed Systems](../../README.md) › Theory › Time & Order

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A physical clock is readable and wrong. A logical clock is right and unreadable. A hybrid clock puts both in 64 bits. The page walks the update rule event by event, bounds how far it runs ahead, and shows how CockroachDB and MongoDB read snapshots with it.

**Needs**: [Lamport Clocks](../lamport-clocks/README.md), [Clock Skew & NTP](../clock-skew-ntp/README.md). **Leads to**: [Bounded Clock Uncertainty (TrueTime)](../bounded-clock-uncertainty/README.md), [Cross-Shard Commits (Percolator, Spanner)](../../transaction-protocols/cross-shard-commits/README.md), [Distributed SQL (CockroachDB, Spanner, TiDB)](../../../data-storage/relational-engines/distributed-sql/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Timestamp -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Timestamp</h3></td>
    <td><code>TI-01</code></td><td>64-Bit Layout</td><td>Layout, range in years and events per millisecond, computed</td></tr>
    <tr><td><code>TI-02</code></td><td>HLC Update Rule</td><td>Local event, send and receive, on six events with skewed clocks</td></tr>
    <tr><td><code>TI-03</code></td><td>Drift Bound</td><td>The bound by the largest skew, and why the counter stays small</td></tr>
    <tr><td><code>TI-04</code></td><td>Lamport, Vector & Hybrid Clocks</td><td>What 8 bytes prove and what they can't</td></tr>
    <!-- Snapshot Reads -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Snapshot Reads</h3></td>
    <td><code>SR-05</code></td><td>Consistent Snapshots</td><td>Why reading at T gives a causal cut without a coordinator</td></tr>
    <tr><td><code>SR-06</code></td><td>Uncertainty Interval & Read Restarts</td><td>When a read meets a value up to 500 ms in its future and must restart</td></tr>
    <tr><td><code>SR-07</code></td><td>Causal Reverse Anomaly</td><td>The anomaly between two clients that HLC alone allows</td></tr>
    <!-- Operation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Operation</h3></td>
    <td><code>OP-08</code></td><td>Forward Clock Jumps</td><td>How one message drags a whole cluster forward, and the limit that stops it</td></tr>
    <tr><td><code>OP-09</code></td><td>Maximum Clock Offset</td><td>Why a CockroachDB node exits when it sees too much offset</td></tr>
    <tr><td><code>OP-10</code></td><td>HLC in CockroachDB, MongoDB & YugabyteDB</td><td>What each stores and where the settings differ</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-11</code></td><td>Code Lab</td><td>The update rule in 40 lines with a skewed clock</td></tr>
    <tr><td><code>RF-12</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-13</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Bits**: 48 of time and 16 of counting in one integer
- [L1] **Event**: Take the larger of clock and last seen, or add one
- [L2] **Message**: Carries the timestamp and pulls the receiver forward
- [L3] **Snapshot**: One timestamp names one consistent state on all nodes
- [L4] **Database**: Reads restart when two writes are too close to order
- [L5] **Cluster**: A node with a bad clock removes itself

## Reference timestamp
64 bits, 48 for milliseconds and 16 for a counter, 3 nodes at most 500 ms apart

## Running example
Transfer T1 commits on a node whose clock is 80 ms behind the node that read the balance
