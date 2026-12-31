<!-- AD-08.46 | plan | L -->
# Leaderless Replication (Dynamo-Style)
`AD-08.46` [Distributed Systems](../../README.md) › Replication › Replication Topologies

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

There is no leader to lose. The client's write goes to three nodes, two answers are enough, and the third copy gets fixed later by whoever notices. The page follows cart 42 from three disks through dead nodes, stale copies and deletes that come back, up to the clusters that run it on thousands of machines.

**Needs**: [Consistent Hashing](../../sharding-strategies/consistent-hashing/README.md), [Quorums (R + W > N)](../../replication-mechanics/quorums/README.md), [Eventual Consistency](../../base/eventual-consistency/README.md). **Leads to**: [Hinted Handoff & Sloppy Quorums](../../replication-mechanics/hinted-handoff-sloppy-quorums/README.md), [Read Repair & Anti-Entropy](../../replication-mechanics/read-repair-anti-entropy/README.md), [Wide-Column Stores (Cassandra, Bigtable)](../../../data-storage/database-families/wide-column-stores/README.md), [Design a Distributed Key-Value Store](../../../system-design/easy-system-problems/design-a-distributed-key-value-store/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Write Path -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Write Path</h3></td>
    <td><code>WP-01</code></td><td>Coordinator & Preference List</td><td>Coordinator, replica set and the order of the ring</td></tr>
    <tr><td><code>WP-02</code></td><td>Partial Write</td><td>Each message and flush, and the moment the client hears yes</td></tr>
    <tr><td><code>WP-03</code></td><td>Client-Side Responsibilities</td><td>What disappears with the leader, and which decisions move to the client</td></tr>
    <tr><td><code>WP-04</code></td><td>Failed Write Residue</td><td>Why an error doesn't mean that nothing was stored</td></tr>
    <!-- Read Path -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Read Path</h3></td>
    <td><code>RP-05</code></td><td>Digest Reads</td><td>How a read saves bandwidth, with the bytes</td></tr>
    <tr><td><code>RP-06</code></td><td>Divergent Replicas</td><td>How a coordinator decides, returns and repairs</td></tr>
    <tr><td><code>RP-07</code></td><td>Quorum Read Latency</td><td>Read latency as the second-fastest of three, computed</td></tr>
    <tr><td><code>RP-08</code></td><td>Timestamps vs Version Vectors</td><td>Timestamps in Cassandra, versions in Riak</td></tr>
    <!-- Repair -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Repair</h3></td>
    <td><code>RE-09</code></td><td>Repair Mechanisms</td><td>Hints, read repair, tree comparison and streaming, and what each misses</td></tr>
    <tr><td><code>RE-10</code></td><td>Deleted Data Resurrection</td><td>A tombstone, a node off for 11 days and a ghost</td></tr>
    <tr><td><code>RE-11</code></td><td>Node Replacement</td><td>Who sends what to the new machine, with hours for 2 TB</td></tr>
    <tr><td><code>RE-12</code></td><td>Disk Failure</td><td>Half a node that still answers</td></tr>
    <!-- Consistency Limits -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Consistency Limits</h3></td>
    <td><code>CL-13</code></td><td>Quorum Anomalies</td><td>A history of three readers that proves it</td></tr>
    <tr><td><code>CL-14</code></td><td>Lost Updates in Carts</td><td>Two clients that read, add and write the same cart</td></tr>
    <tr><td><code>CL-15</code></td><td>Lightweight Transactions (Paxos)</td><td>What a lightweight transaction costs in round trips</td></tr>
    <tr><td><code>CL-16</code></td><td>Distributed Counters</td><td>Why add one is the hardest request here</td></tr>
    <!-- Capacity -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Capacity</h3></td>
    <td><code>CA-17</code></td><td>Node Count</td><td>Disk, CPU and compaction for 20,000 requests/s</td></tr>
    <tr><td><code>CA-18</code></td><td>Zone Failure Tolerance</td><td>Which consistency levels survive 1 of 3 zones, by counting</td></tr>
    <tr><td><code>CA-19</code></td><td>Wide Partitions & Queue Patterns</td><td>Wide partitions and queues that hurt this design most</td></tr>
    <!-- Comparison -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Comparison</h3></td>
    <td><code>CO-20</code></td><td>Dynamo Paper</td><td>What Amazon needed in 2007 for a cart that never says no</td></tr>
    <tr><td><code>CO-21</code></td><td>Cassandra, ScyllaDB & Riak</td><td>Which parts each kept and replaced</td></tr>
    <tr><td><code>CO-22</code></td><td>DynamoDB vs Dynamo</td><td>Why the service with the name elects leaders with Paxos</td></tr>
    <tr><td><code>CO-23</code></td><td>Leaderless vs Single-Leader</td><td>Availability, latency and operations compared with numbers</td></tr>
    <tr><td><code>CO-24</code></td><td>Jepsen on Cassandra & Riak</td><td>Writes and transactions lost in tests, with the setting behind each</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-25</code></td><td>Code Lab</td><td>Six nodes, one down, with stale reads counted</td></tr>
    <tr><td><code>RF-26</code></td><td>Formulas & Constants</td><td>Overlap, latency and storage with worked numbers</td></tr>
    <tr><td><code>RF-27</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-28</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Cell**: A value with a timestamp or a version
- [L1] **Node**: Accepts any write for its keys, never says it's behind
- [L2] **Coordinator**: The node that happens to get the request
- [L3] **Replica set**: Three of six nodes for each key
- [L4] **Ring**: Every node knows who owns what
- [L5] **Repair**: Four ways for a late copy to catch up
- [L6] **Application**: Carts, sessions and events that accept merges
- [L7] **Fleet**: Thousands of nodes without a special one

## Reference ring
6 nodes in 3 zones, N = 3, W = 2, R = 2, 0.6 ms between zones, 20,000 requests/s, cart of 2 KB

## Running example
Milk goes into cart 42 while node B is down, and a reader finds two different carts
