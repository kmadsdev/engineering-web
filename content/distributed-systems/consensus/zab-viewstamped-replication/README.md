<!-- AD-08.34 | plan | M -->
# Zab & Viewstamped Replication
`AD-08.34` [Distributed Systems](../../README.md) › Coordination › Consensus

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

ZooKeeper's protocol numbers every change with an epoch and a counter in 64 bits. Viewstamped Replication kept its promises in the memory of other machines instead of on disk. The page runs one write and one leader crash through both, then lays them beside Raft and Paxos.

**Needs**: [Raft](../raft/README.md), [Paxos & Multi-Paxos](../paxos-multi-paxos/README.md). **Leads to**: [State Machine Replication](../state-machine-replication/README.md), [Coordination Stores (etcd, ZooKeeper, Consul)](../../coordination-services/coordination-stores/README.md), [Deterministic Simulation Testing](../../proving-a-design/deterministic-simulation-testing/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Zab -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Zab</h3></td>
    <td><code>ZA-01</code></td><td>zxid (Epoch, Counter)</td><td>How a zxid splits, and what happens after 4 billion changes</td></tr>
    <tr><td><code>ZA-02</code></td><td>Primary Order</td><td>Why a primary sends results, and the order that forces</td></tr>
    <tr><td><code>ZA-03</code></td><td>Zab Phases</td><td>The three phases with their messages</td></tr>
    <tr><td><code>ZA-04</code></td><td>Uncommitted Proposals</td><td>Which leader keeps 0x700000051 and which drops it</td></tr>
    <tr><td><code>ZA-05</code></td><td>FIFO Channels</td><td>What ordered channels save and what they hide</td></tr>
    <!-- Viewstamped Replication -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Viewstamped Replication</h3></td>
    <td><code>VR-06</code></td><td>View Numbers & Primary Selection</td><td>Election without a vote, by round robin</td></tr>
    <tr><td><code>VR-07</code></td><td>View Change</td><td>How the best log is found among 3 of 5</td></tr>
    <tr><td><code>VR-08</code></td><td>Diskless Recovery</td><td>Recovery with a nonce, and the case where it loses data</td></tr>
    <!-- Comparison -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Comparison</h3></td>
    <td><code>CO-09</code></td><td>Terminology Map</td><td>Epoch, view, term and ballot in one table</td></tr>
    <tr><td><code>CO-10</code></td><td>Leader Eligibility</td><td>Any node that catches up, or only one that already has everything</td></tr>
    <tr><td><code>CO-11</code></td><td>Round Trips & Flushes</td><td>A write and a leader change in each protocol</td></tr>
    <tr><td><code>CO-12</code></td><td>Production Users</td><td>ZooKeeper and TigerBeetle, and what they changed</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-14</code></td><td>Timeline</td><td>1988 to today</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every claim comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Number**: An epoch and a counter in one integer
- [L1] **Proposal**: One change, sent in order and acknowledged
- [L2] **View**: One leader and the followers that accepted it
- [L3] **Recovery**: Agreement on history before anything new
- [L4] **Service**: ZooKeeper under Hadoop and older Kafka
- [L5] **Family**: Four protocols with one common core

## Reference cluster
5 servers, zxid of 32 epoch bits and 32 counter bits, tick 2 s, fsync 0.9 ms p50

## Running example
Leader L crashes after it proposed zxid 0x700000051 to one follower
