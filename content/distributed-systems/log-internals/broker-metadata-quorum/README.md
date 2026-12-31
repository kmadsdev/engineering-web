<!-- AD-08.100 | plan | M -->
# Broker Metadata Quorum (KRaft)
`AD-08.100` [Distributed Systems](../../README.md) › Messaging › Log Internals

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Which broker leads partition 12 is a record in a log that all brokers read. Three controllers keep that log with a Raft in which followers pull. The page follows one leader change from the dead broker to every client, and explains why ZooKeeper had to go.

**Needs**: [Raft](../../consensus/raft/README.md), [Log Segments & Offsets](../log-segments-offsets/README.md). **Leads to**: [Apache Kafka](../../brokers/apache-kafka/README.md), [Coordination Stores (etcd, ZooKeeper, Consul)](../../coordination-services/coordination-stores/README.md), [Control Plane vs Data Plane](../../../system-design/core-trade-offs/control-plane-vs-data-plane/README.md), [State Machine Replication](../../consensus/state-machine-replication/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Metadata Log -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Metadata Log</h3></td>
    <td><code>ML-01</code></td><td>Partition Change Record</td><td>The record, its fields and its place in the topic</td></tr>
    <tr><td><code>ML-02</code></td><td>Metadata Fetch</td><td>How a fetch replaces thousands of update requests</td></tr>
    <tr><td><code>ML-03</code></td><td>Metadata Snapshots</td><td>What a new broker loads before it may serve</td></tr>
    <tr><td><code>ML-04</code></td><td>Controller, Broker & Leader Epochs</td><td>Controller, broker and leader numbers that refuse the past</td></tr>
    <!-- Quorum Protocol -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Quorum Protocol</h3></td>
    <td><code>QP-05</code></td><td>Pull-Based Raft</td><td>How a pull changes votes, commit and timeouts</td></tr>
    <tr><td><code>QP-06</code></td><td>Metadata Log fsync</td><td>Why this log needs fsync when Kafka's data doesn't</td></tr>
    <tr><td><code>QP-07</code></td><td>Dynamic Controller Quorum</td><td>Voters that join and leave without a restart</td></tr>
    <!-- Failover -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Failover</h3></td>
    <td><code>FA-08</code></td><td>Broker Failure Timeline</td><td>Nine seconds, one batch of records and new leaders</td></tr>
    <tr><td><code>FA-09</code></td><td>Controller Failover</td><td>Why the next one starts in memory and not from zero</td></tr>
    <tr><td><code>FA-10</code></td><td>Controller Quorum Loss</td><td>What still works and what can't change</td></tr>
    <!-- ZooKeeper Migration -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>ZooKeeper Migration</h3></td>
    <td><code>ZM-11</code></td><td>Controller-ZooKeeper Divergence</td><td>How controller and ZooKeeper could disagree</td></tr>
    <tr><td><code>ZM-12</code></td><td>Controller Load Time</td><td>Minutes then, seconds now, from published tests</td></tr>
    <tr><td><code>ZM-13</code></td><td>Migration Path</td><td>How a running cluster was moved, and why 3.9 is the last stop</td></tr>
    <tr><td><code>ZM-14</code></td><td>Combined & Isolated Mode</td><td>Controllers on their own machines, or not</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Tools & Metrics</td><td>Reading the quorum's state and the metadata log</td></tr>
    <tr><td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Record**: One change to one partition
- [L1] **Metadata log**: Every change since the last snapshot
- [L2] **Controller**: One active, two ready with the same state
- [L3] **Broker**: A reader that replays what it needs
- [L4] **Client**: Learns the new leader from an error
- [L5] **Cluster**: Millions of partitions without a reload

## Reference quorum
3 controllers in 3 zones, 6 brokers, 200,000 partitions, broker session 9 s, heartbeat 2 s

## Running example
Broker B1 dies at 10:00:00 and partition 12 needs a new leader
