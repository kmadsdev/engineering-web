<!-- AD-08.41 | plan | M -->
# Gossip Protocols
`AD-08.41` [Distributed Systems](../../README.md) › Coordination › Coordination Services

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

One node learns something and tells three random others, who do the same. After a few seconds the last of a thousand has heard it, and no one was in charge. The page counts rounds and bytes, follows one membership change through SWIM, and ends with the day a single bit spread through Amazon S3.

**Needs**: [Failure Detectors & Heartbeats](../failure-detectors-heartbeats/README.md). **Leads to**: [Read Repair & Anti-Entropy](../../replication-mechanics/read-repair-anti-entropy/README.md), [Coordination Stores (etcd, ZooKeeper, Consul)](../coordination-stores/README.md), [Service Discovery](../../../system-design/microservice-patterns/service-discovery/README.md), [Peer-to-Peer](../../../system-design/distributed-styles/peer-to-peer/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Dissemination -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Dissemination</h3></td>
    <td><code>DI-01</code></td><td>Rumor Mongering</td><td>Rounds until 1,000 nodes know, computed and simulated</td></tr>
    <tr><td><code>DI-02</code></td><td>Push, Pull & Push-Pull</td><td>Why pushing is slow at the end and pulling fixes it</td></tr>
    <tr><td><code>DI-03</code></td><td>Rumor Termination</td><td>How a rumor dies before everyone is bored, and who misses it</td></tr>
    <tr><td><code>DI-04</code></td><td>Full-State vs Delta Gossip</td><td>Bytes per node per second for both</td></tr>
    <!-- SWIM Membership -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>SWIM Membership</h3></td>
    <td><code>SM-05</code></td><td>Probe Messages</td><td>The message types and fields of one probe period</td></tr>
    <tr><td><code>SM-06</code></td><td>Piggybacked Updates</td><td>How membership costs no packets of its own</td></tr>
    <tr><td><code>SM-07</code></td><td>Incarnation Numbers</td><td>How a higher incarnation number beats a false death</td></tr>
    <tr><td><code>SM-08</code></td><td>Join & Leave</td><td>Seeds, and why goodbye is a different message than death</td></tr>
    <!-- Limits -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Limits</h3></td>
    <td><code>LI-09</code></td><td>Decisions Unfit for Gossip</td><td>What must never be decided by gossip</td></tr>
    <tr><td><code>LI-10</code></td><td>Amazon S3 Outage, 2008</td><td>Corrupt state that spread for hours in 2008, and why restarts didn't help</td></tr>
    <tr><td><code>LI-11</code></td><td>Zone-Aware & WAN Gossip</td><td>Biased peers and separate pools for traffic between regions</td></tr>
    <tr><td><code>LI-12</code></td><td>Scaling Limits</td><td>Where the per-node cost stops being constant</td></tr>
    <!-- Production -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Production</h3></td>
    <td><code>PR-13</code></td><td>Gossip in Cassandra, Consul & Redis Cluster</td><td>What each gossips and how often</td></tr>
    <tr><td><code>PR-14</code></td><td>Ghost Nodes</td><td>Dead members that return from old state</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Code Lab</td><td>Epidemic simulation with loss</td></tr>
    <tr><td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Rumor**: A fact with a version
- [L1] **Packet**: A few dozen facts in 1,400 bytes
- [L2] **Round**: Everyone tells three others
- [L3] **Epidemic**: Doubling, then a long tail
- [L4] **Membership**: A list that nobody owns
- [L5] **Fleet**: Limits of flat gossip and the split into groups

## Reference cluster
1,000 nodes, 1 round per second, 3 random peers per round, 1,400-byte packets, 1 % loss

## Running example
The news that cart-17 is dead travels from one node to the other 999
