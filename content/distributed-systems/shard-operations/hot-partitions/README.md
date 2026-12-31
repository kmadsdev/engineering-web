<!-- AD-08.65 | plan | M -->
# Hot Partitions
`AD-08.65` [Distributed Systems](../../README.md) › Sharding › Shard Operations

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A singer sells tickets, and 40 % of all writes go to one key on one shard. Fifteen idle servers can't help, because the key lives in one place. The page finds that key in live traffic, cuts it into ten, and pays for it on every read.

**Needs**: [Choosing a Shard Key](../choosing-a-shard-key/README.md). **Leads to**: [Hot Keys](../../../system-design/cache-operations/hot-keys/README.md), [Design a Flash Sale](../../../system-design/medium-system-problems/design-a-flash-sale/README.md), [Queueing & Utilization](../../../reliability-performance/performance-laws/queueing-utilization/README.md), [Rebalancing & Resharding](../rebalancing-resharding/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Skew -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Skew</h3></td>
    <td><code>SK-01</code></td><td>Hot Shard Symptoms</td><td>What the queue and the errors look like, second by second</td></tr>
    <tr><td><code>SK-02</code></td><td>Zipf Distribution</td><td>How much the top key gets under a Zipf law, computed</td></tr>
    <tr><td><code>SK-03</code></td><td>Hot Rows, Keys & Ranges</td><td>Three causes with three different cures</td></tr>
    <tr><td><code>SK-04</code></td><td>Blast Radius</td><td>Which innocent customers are slow, and how many</td></tr>
    <!-- Detection -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Detection</h3></td>
    <td><code>DE-05</code></td><td>Heavy Hitters (Count-Min Sketch)</td><td>Counting heavy hitters in a few kilobytes</td></tr>
    <tr><td><code>DE-06</code></td><td>Per-Shard Metrics</td><td>Why the dashboard must show the worst shard</td></tr>
    <!-- Mitigation -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Mitigation</h3></td>
    <td><code>MI-07</code></td><td>Key Salting (Write Sharding)</td><td>Salting the counter, and the read that must now ask ten times</td></tr>
    <tr><td><code>MI-08</code></td><td>Salt Count</td><td>Choosing 10 or 100 from write rate and read rate</td></tr>
    <tr><td><code>MI-09</code></td><td>Selective Salting</td><td>A list of special keys instead of salt for all</td></tr>
    <tr><td><code>MI-10</code></td><td>Shard Isolation</td><td>A shard for one key, by split at load</td></tr>
    <tr><td><code>MI-11</code></td><td>Write Aggregation</td><td>Adding up 100 ms in memory and what a crash loses</td></tr>
    <!-- Production -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Production</h3></td>
    <td><code>PR-12</code></td><td>DynamoDB Adaptive Capacity</td><td>What it moves by itself, and the limit per key that stays</td></tr>
    <tr><td><code>PR-13</code></td><td>Discord & Bigtable Hotspots</td><td>Hot spots that teams wrote about</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Formulas & Constants</td><td>Zipf share, queue growth and salt size with worked numbers</td></tr>
    <tr><td><code>RF-15</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Row**: One lock and one place on disk
- [L1] **Key**: The smallest thing a hash can move
- [L2] **Shard**: One CPU, one log and one queue
- [L3] **Traffic**: A few keys with most of the requests
- [L4] **Service**: Everyone on the shard suffers with the star
- [L5] **Event**: A minute that decides the year

## Reference shard
1 of 16, limit 1,000 writes/s per piece, one event key that gets 8,000 writes/s

## Running example
The counter for concert 9 during the first minute of ticket sales
