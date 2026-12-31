<!-- AD-08.75 | plan | L -->
# Cross-Shard Commits (Percolator, Spanner)
`AD-08.75` [Distributed Systems](../../README.md) › Distributed Transactions › Transaction Protocols

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A transfer touches two shards on six machines. Percolator hides the whole commit in one cell of a table, Spanner lets Paxos groups run two-phase commit and waits for its clocks. The page runs the same 100.00 through both, kills the client in the middle, and compares the descendants that run today.

**Needs**: [Two-Phase Commit (2PC)](../two-phase-commit/README.md), [Multi-Version Concurrency Control (MVCC)](../../../data-storage/isolation-locking/multi-version-concurrency-control/README.md), [Raft](../../consensus/raft/README.md), [Paxos & Multi-Paxos](../../consensus/paxos-multi-paxos/README.md). **Leads to**: [Distributed SQL (CockroachDB, Spanner, TiDB)](../../../data-storage/relational-engines/distributed-sql/README.md), [Bounded Clock Uncertainty (TrueTime)](../../time-order/bounded-clock-uncertainty/README.md), [Isolation Levels](../../../data-storage/isolation-locking/isolation-levels/README.md), [Optimistic vs Pessimistic Locking](../../../data-storage/isolation-locking/optimistic-vs-pessimistic-locking/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Problem -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Problem</h3></td>
    <td><code>PR-01</code></td><td>Combined Failure Model</td><td>Which failures 2PC, Raft and MVCC each cover, and the gaps between them</td></tr>
    <tr><td><code>PR-02</code></td><td>Atomicity, Isolation & External Order</td><td>Three separate promises, and who needs the third</td></tr>
    <!-- Percolator -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Percolator</h3></td>
    <td><code>PE-03</code></td><td>Lock, Write & Data Columns</td><td>Data, lock and write, with the bytes for Ana's row</td></tr>
    <tr><td><code>PE-04</code></td><td>Primary Lock</td><td>How one cell becomes the coordinator</td></tr>
    <tr><td><code>PE-05</code></td><td>Percolator Commit</td><td>Prewrite and commit, message by message with times</td></tr>
    <tr><td><code>PE-06</code></td><td>Client Crash Recovery</td><td>How the next reader finishes or removes T1</td></tr>
    <tr><td><code>PE-07</code></td><td>Timestamp Oracle</td><td>How one machine gives out millions of numbers per second</td></tr>
    <tr><td><code>PE-08</code></td><td>Percolator Latency</td><td>What Google accepted for its index and TiDB couldn't</td></tr>
    <!-- Spanner -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Spanner</h3></td>
    <td><code>SP-09</code></td><td>2PC over Paxos Groups</td><td>Two-phase commit where every role is five machines</td></tr>
    <tr><td><code>SP-10</code></td><td>Spanner Commit</td><td>Locks, prepare, commit timestamp and wait, on one time axis</td></tr>
    <tr><td><code>SP-11</code></td><td>Snapshot Reads & Safe Time</td><td>How any replica knows that it's fresh enough</td></tr>
    <tr><td><code>SP-12</code></td><td>External Consistency</td><td>External consistency from clock intervals, in one proof</td></tr>
    <tr><td><code>SP-13</code></td><td>Wound-Wait</td><td>Who gives way when two transfers cross</td></tr>
    <!-- Descendants -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Descendants</h3></td>
    <td><code>DE-14</code></td><td>Parallel Commits (CockroachDB)</td><td>How CockroachDB answers after one round trip, and who finishes the rest</td></tr>
    <tr><td><code>DE-15</code></td><td>Async Commit (TiKV)</td><td>The list in the primary that makes the second phase optional</td></tr>
    <tr><td><code>DE-16</code></td><td>DynamoDB Transactions</td><td>Timestamp order without locks, limited to 100 items</td></tr>
    <tr><td><code>DE-17</code></td><td>Deterministic Ordering (Calvin, FoundationDB)</td><td>Calvin and FoundationDB, sequencers instead of locks</td></tr>
    <tr><td><code>DE-18</code></td><td>Client-Coordinated Transactions</td><td>What HTTP headers and conditional writes can and can't do</td></tr>
    <!-- Costs -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Costs</h3></td>
    <td><code>CO-19</code></td><td>Commit Latency</td><td>One shard, two shards, two regions, for five designs</td></tr>
    <tr><td><code>CO-20</code></td><td>Contention</td><td>Transfers per second on one account in each design</td></tr>
    <tr><td><code>CO-21</code></td><td>Read-Lock Conflicts</td><td>Waiting, pushing and restarting, with the delay for readers</td></tr>
    <tr><td><code>CO-22</code></td><td>Single-Shard Fast Path</td><td>How data layout avoids the whole page</td></tr>
    <!-- Failure Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Failure Cases</h3></td>
    <td><code>FC-23</code></td><td>Jepsen on Distributed SQL</td><td>Anomalies found, and the timestamp behind each</td></tr>
    <tr><td><code>FC-24</code></td><td>Clock Bound Violations</td><td>What each design loses when a clock lies</td></tr>
    <tr><td><code>FC-25</code></td><td>Orphaned Locks</td><td>Stalls after client crashes, and the setting that decides how long</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-26</code></td><td>Comparison Table</td><td>Locking, order, round trips and clock trust by system</td></tr>
    <tr><td><code>RF-27</code></td><td>Code Lab</td><td>Percolator on a dictionary, with the client killed at each step</td></tr>
    <tr><td><code>RF-28</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-29</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Cell**: A lock, a value and a commit record at one timestamp
- [L1] **Timestamp**: A place in one global order
- [L2] **Shard**: A replicated group that can prepare and won't forget
- [L3] **Coordinator**: A row, or a group, instead of one machine
- [L4] **Transaction**: Two shards, one instant
- [L5] **Reader**: A snapshot that never blocks, or almost
- [L6] **Database**: SQL over thousands of shards
- [L7] **Planet**: Regions that agree on the order of commits

## Reference transfer
T1 moves 100.00 from shard 3 to shard 7, 3 replicas each, 0.6 ms between zones, fsync 0.9 ms p50, clock error 4 ms

## Running example
The client that runs T1 dies after it has written both locks
