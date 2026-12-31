<!-- AD-08.12 | plan | M -->
# Split Brain
`AD-08.12` [Distributed Systems](../../README.md) › Theory › Failure Models

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Two servers accept writes for the same account, and each is sure that the other is dead. When the network heals there are two histories and one of them must lose. The page follows both histories write by write and compares majority votes, fencing, a third witness and cutting the power.

**Needs**: [Network Partitions](../network-partitions/README.md). **Leads to**: [Failover & Promotion](../../replication-mechanics/failover-promotion/README.md), [Leader Election](../../coordination-services/leader-election/README.md), [Distributed Locks & Fencing Tokens](../../coordination-services/distributed-locks-fencing-tokens/README.md), [Gateway Redundancy (VRRP, HSRP)](../../../networking/network-hardware/gateway-redundancy/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Dual Leaders -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Dual Leaders</h3></td>
    <td><code>DL-01</code></td><td>Two-Node Clusters</td><td>Why 2 nodes can't tell a dead peer from a dead cable</td></tr>
    <tr><td><code>DL-02</code></td><td>Divergent Write Histories</td><td>Every write that P and Q accept, side by side</td></tr>
    <tr><td><code>DL-03</code></td><td>Conflict Count</td><td>40 writes/s times 90 s, and which rows conflict</td></tr>
    <!-- Defenses -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Defenses</h3></td>
    <td><code>DE-04</code></td><td>Quorum Witness (Tiebreaker)</td><td>How a witness without data makes 2 into 3, and what it can't protect</td></tr>
    <tr><td><code>DE-05</code></td><td>Epoch Fencing</td><td>How storage recognizes the older leader and refuses it</td></tr>
    <tr><td><code>DE-06</code></td><td>STONITH (Power Fencing)</td><td>Power fencing, how it's wired and how it fails</td></tr>
    <tr><td><code>DE-07</code></td><td>Demotion Before Promotion</td><td>Why the old leader must stop before the new one starts</td></tr>
    <!-- Incidents -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Incidents</h3></td>
    <td><code>IN-08</code></td><td>Elasticsearch minimum_master_nodes</td><td>How one setting that nobody changed forked indexes</td></tr>
    <tr><td><code>IN-09</code></td><td>STONITH Deathmatch</td><td>Pairs that switched each other off in a loop</td></tr>
    <tr><td><code>IN-10</code></td><td>GitHub Dual Histories, 2018</td><td>43 s of cut, two sets of writes and the count that had to be reconciled</td></tr>
    <!-- Recovery -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Recovery</h3></td>
    <td><code>RE-11</code></td><td>Divergent History Reconciliation</td><td>Discard, replay or merge by hand, with the cost of each</td></tr>
    <tr><td><code>RE-12</code></td><td>Split-Brain Detection</td><td>Metrics that show two leaders within seconds</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Defense Table</td><td>What each method needs, stops and misses</td></tr>
    <tr><td><code>RF-14</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Heartbeat**: A missing packet read as a death
- [L1] **Node**: A server that promotes itself
- [L2] **History**: Two logs that share a past and not a future
- [L3] **Quorum**: A majority that only one side can have
- [L4] **Hardware**: A power switch that ends the argument
- [L5] **Business**: Orders that someone must reconcile by hand

## Reference pair
primary P and standby Q in 2 zones, heartbeat 1 s, promotion after 10 s, 40 writes/s on account data

## Running example
Account 7 pays rent on P and receives a salary on Q during the same 90 s cut
