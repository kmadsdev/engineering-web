<!-- AD-07.89 | plan | M -->
# Design a Distributed Key-Value Store
`AD-07.89` [System Design](../../README.md) › System Design Practice Problems › Easy System Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is assembly, how partitioning, copies, conflicts and repair fit into one machine room. The page starts with one `put` that reaches three nodes of which one is dead and ends with a cluster that grows from 100 to 130 machines at noon.

**Needs**: [Consistent Hashing](../../../distributed-systems/sharding-strategies/consistent-hashing/README.md), [Quorums (R + W > N)](../../../distributed-systems/replication-mechanics/quorums/README.md), [Leaderless Replication (Dynamo-Style)](../../../distributed-systems/replication-topologies/leaderless-replication/README.md). **Leads to**: [Read Repair & Anti-Entropy](../../../distributed-systems/replication-mechanics/read-repair-anti-entropy/README.md), [Tombstones](../../../data-storage/document-wide-column-engines/tombstones/README.md), [Memtables & SSTables](../../../data-storage/engine-internals/memtables-sstables/README.md), [Key-Value Stores (DynamoDB, ElastiCache)](../../../data-storage/database-families/key-value-stores/README.md), [Design an Object Store (S3)](../../hard-system-problems/design-an-object-store/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Load Estimates -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Load Estimates</h3></td>
    <td><code>LE-01</code></td><td>Data & Load per Node</td><td>From 10 TB and 1 M/s to one machine</td></tr>
    <tr><td><code>LE-02</code></td><td>Consistency Contract</td><td>Always writable against always the latest, chosen first</td></tr>
    <!-- Core Decisions -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Core Decisions</h3></td>
    <td><code>CD-03</code></td><td>Token Ring Placement</td><td>A ring with 256 tokens per node, on a real key</td></tr>
    <tr><td><code>CD-04</code></td><td>Read & Write Quorum Latency</td><td>3 copies, 2 and 2, and the latency of the second fastest</td></tr>
    <tr><td><code>CD-05</code></td><td>Version Conflicts</td><td>Keep both, keep the later, or never let it happen</td></tr>
    <tr><td><code>CD-06</code></td><td>Handoff & Tree Repair</td><td>Notes for it, and the walk through the hash trees later</td></tr>
    <tr><td><code>CD-07</code></td><td>Cluster Membership</td><td>Rumors or a register</td></tr>
    <tr><td><code>CD-08</code></td><td>Storage Engine Choice</td><td>Log, memory table and sorted files, against a B+ tree, for this load</td></tr>
    <!-- Request Flow -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Request Flow</h3></td>
    <td><code>RE-09</code></td><td>Put with a Dead Replica</td><td>Coordinator, three writes, two answers, one note</td></tr>
    <tr><td><code>RE-10</code></td><td>Get with Divergent Versions</td><td>Comparing, answering, repairing on the way</td></tr>
    <!-- Operation & Scale -->
    <tr><td rowspan="7" align="left" valign="middle">
    <h3>Operation & Scale</h3></td>
    <td><code>OS-11</code></td><td>Cluster Expansion</td><td>How much data moves and how fast it may</td></tr>
    <tr><td><code>OS-12</code></td><td>Resurrected Deletes</td><td>A grave that was cleaned too early</td></tr>
    <tr><td><code>OS-13</code></td><td>Store API & Node Diagram</td><td>Four calls, one node drawn from inside</td></tr>
    <tr><td><code>OS-14</code></td><td>Cost per Million Operations</td><td>Disks, memory and three copies</td></tr>
    <tr><td><code>OS-15</code></td><td>Dynamo vs DynamoDB</td><td>What Amazon changed in 15 years and why</td></tr>
    <tr><td><code>OS-16</code></td><td>DynamoDB Outage, 20 September 2015</td><td>How a metadata service drowned in its own members</td></tr>
    <tr><td><code>OS-17</code></td><td>Heat-Based Splits</td><td>Tables of others, admission, and splitting by heat</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-18</code></td><td>Code Lab</td><td>Five processes with quorums, a crash and a repair</td></tr>
    <tr><td><code>RF-19</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Pair**: A key, 1 KB, a version
- [L1] **Node**: 300 GB, an engine and a log
- [L2] **Three copies**: Two answers are enough, or aren't
- [L3] **Ring**: Who owns what, known to everyone
- [L4] **Cluster**: Always one node that is leaving or coming
- [L5] **Promise**: Always writable, or always agreed

## Reference store
100 nodes, 10 TB of data, 3 copies, 1 M operations/s with 90 % reads, p99 under 10 ms

## Running example
`put(cart:4711)` while node 17 is dead, and the `get` that finds two versions an hour later
