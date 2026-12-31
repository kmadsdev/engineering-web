<!-- AD-08.69 | plan | S -->
# Virtual Nodes
`AD-08.69` [Distributed Systems](../../README.md) › Sharding › Shard Operations

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Six servers with one random point each get shares that differ by a factor of ten. Give each 100 points and luck averages out. The page computes that spread, rebuilds a dead server from many neighbors at once, and explains why Cassandra went from 256 points to 16.

**Needs**: [Consistent Hashing](../../sharding-strategies/consistent-hashing/README.md). **Leads to**: [Rebalancing & Resharding](../rebalancing-resharding/README.md), [Read Repair & Anti-Entropy](../../replication-mechanics/read-repair-anti-entropy/README.md), [Correlated Failures](../../../reliability-performance/failure-modes/correlated-failures/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Token Count -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Token Count</h3></td>
    <td><code>TC-01</code></td><td>Load Variance</td><td>Spread of load for 1, 16 and 256 points, simulated</td></tr>
    <tr><td><code>TC-02</code></td><td>Weighted Nodes</td><td>Points as weights</td></tr>
    <tr><td><code>TC-03</code></td><td>Parallel Rebuild</td><td>Hours with two sources and with five, computed</td></tr>
    <!-- Token Costs -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Token Costs</h3></td>
    <td><code>TO-04</code></td><td>Data Loss Probability</td><td>Why more points raise the chance that some key loses all copies</td></tr>
    <tr><td><code>TO-05</code></td><td>Repair & Metadata Overhead</td><td>What repair and metadata cost at 256 points</td></tr>
    <tr><td><code>TO-06</code></td><td>Cassandra num_tokens (256 to 16)</td><td>Placing points with care instead of by chance</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-07</code></td><td>Code Lab</td><td>Spread and loss chance for each number of points</td></tr>
    <tr><td><code>RF-08</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Token**: One random point on the ring
- [L1] **Share**: A sum of many small arcs
- [L2] **Server**: Points in proportion to its size
- [L3] **Rebuild**: Many small streams instead of one
- [L4] **Cluster**: More combinations of copies that can be lost together

## Reference ring
6 servers of 1 TB, 1, 16 or 256 points each, 3 copies, 50 MB/s per stream

## Running example
Server B with 1 TB dies and is rebuilt from two neighbors or from all five
