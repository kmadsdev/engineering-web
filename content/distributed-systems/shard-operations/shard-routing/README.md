<!-- AD-08.66 | plan | M -->
# Shard Routing
`AD-08.66` [Distributed Systems](../../README.md) › Sharding › Shard Operations

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A query for cart 42 leaves the application. Something has to turn a key into an address, and it can be the client, a proxy or any server in the cluster. The page counts hops for each, then moves the shard and follows the requests that still go to the old place.

**Needs**: [Hash Partitioning](../../sharding-strategies/hash-partitioning/README.md). **Leads to**: [Scatter-Gather Queries](../scatter-gather-queries/README.md), [Tenant Routing](../../../system-design/multi-tenancy/tenant-routing/README.md), [Connection Pooling](../../../data-storage/query-performance/connection-pooling/README.md), [Service Discovery](../../../system-design/microservice-patterns/service-discovery/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Routing Tiers -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Routing Tiers</h3></td>
    <td><code>RT-01</code></td><td>Shard Map</td><td>What it holds, how large it is and who owns the truth</td></tr>
    <tr><td><code>RT-02</code></td><td>Client-Side Routing</td><td>One hop, and a library in every language</td></tr>
    <tr><td><code>RT-03</code></td><td>Proxy Routing</td><td>Two hops, one place to change and one more thing to scale</td></tr>
    <tr><td><code>RT-04</code></td><td>Server-Side Routing</td><td>Forward or redirect, with the average number of hops</td></tr>
    <!-- Stale Maps -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Stale Maps</h3></td>
    <td><code>SM-05</code></td><td>Redirects (MOVED, ASK)</td><td>The wrong server's answer and the retry, message by message</td></tr>
    <tr><td><code>SM-06</code></td><td>Map Epochs</td><td>How both sides learn who is behind</td></tr>
    <tr><td><code>SM-07</code></td><td>Map Refresh Stampede</td><td>The stampede on the map after one move, and the cure</td></tr>
    <tr><td><code>SM-08</code></td><td>Ownership Check</td><td>Writes accepted by a former owner</td></tr>
    <!-- Complex Queries -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Complex Queries</h3></td>
    <td><code>CQ-09</code></td><td>Keyless Queries</td><td>How a router recognizes one and what it does</td></tr>
    <tr><td><code>CQ-10</code></td><td>Multi-Key Requests</td><td>Splitting a batch and joining answers in order</td></tr>
    <tr><td><code>CQ-11</code></td><td>Connection Count</td><td>Connections per shard, computed for 500 clients and 16 servers</td></tr>
    <!-- Production -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Production</h3></td>
    <td><code>PR-12</code></td><td>Vitess, mongos & Redis Clients</td><td>Hops, map refresh and failure of each</td></tr>
    <tr><td><code>PR-13</code></td><td>Proxy Bottlenecks</td><td>Stale maps and proxies that became the bottleneck</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Key**: Hashed to slot 611
- [L1] **Map**: 1,024 slots and an epoch number
- [L2] **Hop**: 0.3 ms for each extra server on the way
- [L3] **Router**: Library, proxy or the servers themselves
- [L4] **Cluster**: A map that changes while it's used
- [L5] **Organization**: One place to change, or 500 clients to update

## Reference cluster
1,024 slots on 16 servers, a map of 16 KB, 500 clients, 0.3 ms per hop inside a zone

## Running example
A read of cart 42 one second after slot 611 has moved from S5 to S12
