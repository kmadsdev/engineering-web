<!-- AD-07.33 | plan | M -->
# Peer-to-Peer
`AD-07.33` [System Design](../../README.md) › Architecture Styles › Distributed Styles

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Every new user brings demand, and in this design also supply. The page starts with one 256 KiB piece of a file and its hash and ends with systems that send a build to 100,000 servers faster than any data center link could.

**Needs**: [Consistent Hashing](../../../distributed-systems/sharding-strategies/consistent-hashing/README.md). **Leads to**: [Design a Code Deployment System](../../hard-system-problems/design-a-code-deployment-system/README.md), [NAT Traversal (STUN, TURN, ICE)](../../../networking/udp-quic/nat-traversal/README.md), [Gossip Protocols](../../../distributed-systems/coordination-services/gossip-protocols/README.md), [Merkle Trees](../../../data-structures-algorithms/trees/merkle-trees/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Distribution -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Distribution</h3></td>
    <td><code>DI-01</code></td><td>Swarm Capacity</td><td>4 GB over 1 Gbit/s is 9 hours, over a swarm it's minutes</td></tr>
    <tr><td><code>DI-02</code></td><td>Piece Hashes</td><td>Trusting bytes from someone you don't trust</td></tr>
    <tr><td><code>DI-03</code></td><td>Rarest-First Selection</td><td>Why the common pieces can wait</td></tr>
    <!-- Peer Discovery -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Peer Discovery</h3></td>
    <td><code>PD-04</code></td><td>Trackers</td><td>Trackers, and what a court can switch off</td></tr>
    <tr><td><code>PD-05</code></td><td>Distributed Hash Table (Kademlia)</td><td>How a distributed hash table halves the distance</td></tr>
    <tr><td><code>PD-06</code></td><td>NAT Obstacles</td><td>Peers that can't be called</td></tr>
    <!-- Open Membership -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Open Membership</h3></td>
    <td><code>OM-07</code></td><td>Free Riding & Tit-for-Tat</td><td>Tit for tat and what it really enforces</td></tr>
    <tr><td><code>OM-08</code></td><td>Churn</td><td>How tables survive constant leaving</td></tr>
    <tr><td><code>OM-09</code></td><td>Sybil Attack</td><td>One attacker with many names</td></tr>
    <!-- Applications -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Applications</h3></td>
    <td><code>AP-10</code></td><td>Data Center Image Distribution</td><td>Twitter, Meta and Uber shipping builds and images</td></tr>
    <tr><td><code>AP-11</code></td><td>Calls, Blockchains & Local-First Apps</td><td>What each keeps central after all</td></tr>
    <tr><td><code>AP-12</code></td><td>Skype Supernode Failure, 2010</td><td>How a client bug in 2010 took the network's helpers away</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Code Lab</td><td>Simulate a swarm against a single server</td></tr>
    <tr><td><code>RF-14</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Piece**: 256 KiB and the hash that proves it
- [L1] **Peer**: A machine that will leave soon
- [L2] **Exchange**: I send while you send
- [L3] **Table**: Which peer knows the address of a key
- [L4] **Swarm**: Capacity that grows with demand
- [L5] **Network**: Millions of nodes and no owner

## Reference swarm
One 4 GB file, 1 seed with 1 Gbit/s, 1,000 peers with 50 Mbit/s up

## Running example
Piece 9,214 of the file, from the seed to the last of 1,000 peers
