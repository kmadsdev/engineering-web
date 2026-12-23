<!-- AD-07.83 | plan | M -->
# Hot Keys
`AD-07.83` [System Design](../../README.md) › Scaling & Caching › Cache Operations

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Adding servers doesn't help when all the questions are about the same thing. The page starts with one core that answers for one key and ends with a system that finds the next hot key within seconds, before it has a name.

**Needs**: [Distributed Caches (Redis, Memcached)](../distributed-caches/README.md), [Consistent Hashing](../../../distributed-systems/sharding-strategies/consistent-hashing/README.md). **Leads to**: [Hot Partitions](../../../distributed-systems/shard-operations/hot-partitions/README.md), [Count-Min Sketch](../../../data-structures-algorithms/probabilistic-structures/count-min-sketch/README.md), [Cache Stampede](../cache-stampede/README.md), [Design a Flash Sale](../../medium-system-problems/design-a-flash-sale/README.md), [Cache Lines & False Sharing](../../../hardware-silicon/memory-hierarchy/cache-lines-false-sharing/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Single-Key Limits -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Single-Key Limits</h3></td>
    <td><code>SK-01</code></td><td>Node Throughput Limit</td><td>Where a node ends, core or network</td></tr>
    <tr><td><code>SK-02</code></td><td>Useless Scale-Out</td><td>Why a larger cluster changes nothing</td></tr>
    <tr><td><code>SK-03</code></td><td>Co-Located Keys</td><td>Who else lives on that node</td></tr>
    <!-- Detection -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Detection</h3></td>
    <td><code>DE-04</code></td><td>Sampling Point</td><td>Three places to count, and what each costs</td></tr>
    <tr><td><code>DE-05</code></td><td>Heavy Hitters Sketch</td><td>Counting only what is large, in a few kilobytes</td></tr>
    <tr><td><code>DE-06</code></td><td>Detection Delay</td><td>The delay that you must win</td></tr>
    <!-- Read Mitigations -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Read Mitigations</h3></td>
    <td><code>RM-07</code></td><td>Local Cache with Short TTL</td><td>400,000 becomes 500 when 500 processes remember</td></tr>
    <tr><td><code>RM-08</code></td><td>Key Replication by Suffix</td><td>Copies under different keys and the price of a change</td></tr>
    <tr><td><code>RM-09</code></td><td>Replica Reads</td><td>When a node's copies help</td></tr>
    <!-- Write Mitigations -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Write Mitigations</h3></td>
    <td><code>WM-10</code></td><td>Sharded Counters</td><td>Adding fast, summing later</td></tr>
    <tr><td><code>WM-11</code></td><td>Big Keys</td><td>40 MB in one value and a blocked core</td></tr>
    <!-- Operation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Operation</h3></td>
    <td><code>OP-12</code></td><td>Scheduled Events</td><td>Heating up what you know in advance</td></tr>
    <tr><td><code>OP-13</code></td><td>Hot Key Handling at Twitter, Meta & Redis</td><td>Detection and copies in published systems</td></tr>
    <tr><td><code>OP-14</code></td><td>Shared Configuration Key</td><td>How a feature-flag blob became the hottest key of a company</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Code Lab</td><td>Find the top ten keys of a stream in 4 KB</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Key**: On one node, by the rules of hashing
- [L1] **Core**: Executes one command after the other
- [L2] **Network card**: 3 KB times 400,000 is 9.6 Gbit/s
- [L3] **Node**: Its other two million keys suffer too
- [L4] **Local copy**: The key moves into every caller
- [L5] **Event**: Attention that nobody can schedule

## Reference key
`match:final` at Praça, 400,000 reads/s of 3 KB, 20 Redis nodes, one core per node

## Running example
The score of the final, from 40 reads/s at noon to 400,000 at the penalty
