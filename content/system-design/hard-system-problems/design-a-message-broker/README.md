<!-- AD-07.116 | plan | M -->
# Design a Message Broker (Kafka)
`AD-07.116` [System Design](../../README.md) › System Design Practice Problems › Hard System Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is a log as the product, where the disk is read and written in one direction and the reader does the remembering. The page starts with one record appended to one file and ends with a cluster where moving data to a new machine is the hardest daily job.

**Needs**: [Log Segments & Offsets](../../../distributed-systems/log-internals/log-segments-offsets/README.md), [In-Sync Replicas & the High Watermark](../../../distributed-systems/log-internals/in-sync-replicas-the-high-watermark/README.md). **Leads to**: [Apache Kafka](../../../distributed-systems/brokers/apache-kafka/README.md), [Apache Pulsar](../../../distributed-systems/brokers/apache-pulsar/README.md), [Consumer Groups](../../../distributed-systems/messaging-models/consumer-groups/README.md), [Separation of Compute & Storage](../../scaling-techniques/separation-of-compute-storage/README.md), [Broker Metadata Quorum (KRaft)](../../../distributed-systems/log-internals/broker-metadata-quorum/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Load Estimates -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Load Estimates</h3></td>
    <td><code>LE-01</code></td><td>Disk & Broker Count</td><td>1 GB/s for 7 days in 3 copies is 1.8 PB</td></tr>
    <tr><td><code>LE-02</code></td><td>Network as First Limit</td><td>In, twice between brokers, three times out</td></tr>
    <tr><td><code>LE-03</code></td><td>Partition Count</td><td>From readers' speed to a number that you can't lower later</td></tr>
    <!-- Storage Decision -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Storage Decision</h3></td>
    <td><code>SD-04</code></td><td>Log or Queue</td><td>One file for all readers, or a state per message</td></tr>
    <tr><td><code>SD-05</code></td><td>Sequential Disk & Page Cache</td><td>Why a slow medium is fast enough here</td></tr>
    <tr><td><code>SD-06</code></td><td>Batching from Producer to Disk</td><td>One format on the wire and on the disk</td></tr>
    <tr><td><code>SD-07</code></td><td>Sparse Offset Index</td><td>Finding record 77,120,004 with two small reads</td></tr>
    <!-- Copies & Promises -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Copies & Promises</h3></td>
    <td><code>CP-08</code></td><td>Acknowledgment Levels</td><td>None, one or all, in milliseconds and in lost records</td></tr>
    <tr><td><code>CP-09</code></td><td>Leader Failure Walkthrough</td><td>What the next leader has, and what it cuts off</td></tr>
    <tr><td><code>CP-10</code></td><td>Reader Positions</td><td>A number kept by the group, and who moves it</td></tr>
    <!-- Architecture -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Architecture</h3></td>
    <td><code>AR-11</code></td><td>Produce & Fetch Path</td><td>One record from client to three readers, with times</td></tr>
    <tr><td><code>AR-12</code></td><td>Broker Protocol</td><td>Three requests, with their fields and real values</td></tr>
    <tr><td><code>AR-13</code></td><td>Broker Cluster Diagram</td><td>Brokers, metadata, clients</td></tr>
    <!-- Operations -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Operations</h3></td>
    <td><code>OP-14</code></td><td>Late Reader & Cold Reads</td><td>Yesterday's data pushes today's out of memory</td></tr>
    <tr><td><code>OP-15</code></td><td>Partition Reassignment</td><td>180 TB to a new machine beside live traffic</td></tr>
    <tr><td><code>OP-16</code></td><td>Tiered & Diskless Storage</td><td>Old segments, or everything, in an object store</td></tr>
    <tr><td><code>OP-17</code></td><td>Tenant Quotas</td><td>One team that writes as much as all others</td></tr>
    <!-- Failures & Scale -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Failures & Scale</h3></td>
    <td><code>FS-18</code></td><td>Unclean Leader Election</td><td>Choosing between silence and lost records</td></tr>
    <tr><td><code>FS-19</code></td><td>Jepsen Kafka Analysis, 2013</td><td>How a shrinking set of copies lost acknowledged writes</td></tr>
    <tr><td><code>FS-20</code></td><td>Cost per Gigabyte Written</td><td>Disks, copies and traffic between zones</td></tr>
    <tr><td><code>FS-21</code></td><td>Trillions of Records per Day</td><td>What LinkedIn published about many clusters</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-22</code></td><td>Code Lab</td><td>A broker in 300 lines, with a kill in the middle</td></tr>
    <tr><td><code>RF-23</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Record**: 1 KB with a key and a position
- [L1] **Batch**: 100 records that travel and rest together
- [L2] **Segment**: A file that only grows
- [L3] **Partition**: An order, an owner, two followers
- [L4] **Broker**: 1,500 partitions and a page cache
- [L5] **Cluster**: Leaders spread, disks full, one machine leaving

## Reference broker
1 GB/s in, 3 GB/s out to 3 readers, 3 copies, 7 days kept, 1.8 PB, records of 1 KB

## Running example
Record 77,120,004 of partition 12, written once, copied twice, and read by three groups, one of them a day late
