<!-- AD-08.42 | plan | L -->
# Coordination Stores (etcd, ZooKeeper, Consul)
`AD-08.42` [Distributed Systems](../../README.md) › Coordination › Coordination Services

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

One small key-value store decides who leads, which machine exists and what the configuration is. It writes every change to five disks and tells everyone who watches. The page follows one key from the flush to 5,000 watchers, compares the three stores call by call, and studies the days when they took everything else down.

**Needs**: [Raft](../../consensus/raft/README.md), [Leases](../leases/README.md). **Leads to**: [Leader Election](../leader-election/README.md), [Service Discovery](../../../system-design/microservice-patterns/service-discovery/README.md), [Control Plane vs Data Plane](../../../system-design/core-trade-offs/control-plane-vs-data-plane/README.md), [Broker Metadata Quorum (KRaft)](../../log-internals/broker-metadata-quorum/README.md), [Static Stability](../../../reliability-performance/resilience-patterns/static-stability/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Data Model -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Data Model</h3></td>
    <td><code>DM-01</code></td><td>etcd Write Path</td><td>The life of one write, with each wait in milliseconds</td></tr>
    <tr><td><code>DM-02</code></td><td>Global Revision</td><td>Why a global counter makes snapshots, watches and locks simple</td></tr>
    <tr><td><code>DM-03</code></td><td>Hierarchical vs Flat Keys</td><td>znodes with children against sorted keys with prefixes</td></tr>
    <tr><td><code>DM-04</code></td><td>Compare-and-Set Transactions</td><td>The transaction that every recipe stands on</td></tr>
    <tr><td><code>DM-05</code></td><td>Log, Snapshots & bbolt File</td><td>Log, snapshot and bbolt file, and how large each gets</td></tr>
    <!-- Watches & Sessions -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Watches & Sessions</h3></td>
    <td><code>WS-06</code></td><td>Resumable Watches</td><td>How a client reconnects without missing one event</td></tr>
    <tr><td><code>WS-07</code></td><td>One-Shot Watches</td><td>What ZooKeeper's clients could miss, and what 3.6 added</td></tr>
    <tr><td><code>WS-08</code></td><td>Watch Fan-Out</td><td>Bytes sent per change, and why one hot key is a broadcast</td></tr>
    <tr><td><code>WS-09</code></td><td>Sessions & Ephemeral Keys</td><td>How a dead client's keys go away, and when a live one's do</td></tr>
    <!-- Read Consistency -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Read Consistency</h3></td>
    <td><code>RC-10</code></td><td>Linearizable & Serializable Reads</td><td>Round trips and staleness for each read mode of the three stores</td></tr>
    <tr><td><code>RC-11</code></td><td>Stale Reads for Discovery</td><td>Discovery that prefers an old answer to none</td></tr>
    <!-- Recipes -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Recipes</h3></td>
    <td><code>RE-12</code></td><td>Lock Recipe</td><td>Create, look, wait on the one before, delete</td></tr>
    <tr><td><code>RE-13</code></td><td>Dynamic Configuration</td><td>A flag from commit to 5,000 processes</td></tr>
    <tr><td><code>RE-14</code></td><td>Service Registration</td><td>Health, TTL and lookup, and what Consul adds</td></tr>
    <!-- Operation -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Operation</h3></td>
    <td><code>OP-15</code></td><td>Cluster Size</td><td>Tolerated losses against write latency, computed</td></tr>
    <tr><td><code>OP-16</code></td><td>Disk Latency Sensitivity</td><td>How a noisy neighbor of the log triggers elections</td></tr>
    <tr><td><code>OP-17</code></td><td>Database Quota & Compaction</td><td>Compaction, defragmentation and the alarm that stops all writes</td></tr>
    <tr><td><code>OP-18</code></td><td>Quorum Loss Recovery</td><td>Restoring from a snapshot, and why revisions must not go back</td></tr>
    <tr><td><code>OP-19</code></td><td>Workload Limits</td><td>Object sizes, write rates and the data that doesn't belong here</td></tr>
    <!-- Comparison -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Comparison</h3></td>
    <td><code>CO-20</code></td><td>etcd, ZooKeeper & Consul</td><td>Protocol, data model, watches, limits and clients in one table</td></tr>
    <tr><td><code>CO-21</code></td><td>Planned Chubby Outages</td><td>Why Google takes its lock service down on purpose</td></tr>
    <tr><td><code>CO-22</code></td><td>Scaling Beyond One etcd</td><td>Splitting events, sharding, and replacing it under very large clusters</td></tr>
    <!-- Failure Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Failure Cases</h3></td>
    <td><code>FC-23</code></td><td>Roblox Outage, 2021</td><td>How one Consul feature and one disk pattern stopped a game in 2021</td></tr>
    <tr><td><code>FC-24</code></td><td>Jepsen on Coordination Stores</td><td>Stale reads and unsafe locks, found and fixed</td></tr>
    <tr><td><code>FC-25</code></td><td>Store Outage Tolerance</td><td>What a data plane must continue to do when the store is gone</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-26</code></td><td>Key Metrics</td><td>Flush time, elections, database size and slow applies, with limits</td></tr>
    <tr><td><code>RF-27</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-28</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Page**: One B+ tree page in a file on one voter
- [L1] **Revision**: One number for each change to the whole store
- [L2] **Key**: A value with versions and maybe a lease
- [L3] **Quorum**: Three flushes before a yes
- [L4] **Watch**: A stream of changes from a known revision
- [L5] **Recipe**: Locks, elections and queues made of small calls
- [L6] **Control plane**: Kubernetes and everything that reacts to it
- [L7] **Company**: The one dependency that all services share

## Reference store
etcd with 5 voters in 3 zones, fsync 0.9 ms p50 and 12 ms p99, 2 GB of data, 5,000 watchers, 1,000 writes/s

## Running example
The key /leader/invoices changes its owner, and 5,000 watchers hear about it
