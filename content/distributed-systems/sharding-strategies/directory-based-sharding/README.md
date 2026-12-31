<!-- AD-08.61 | plan | S -->
# Directory-Based Sharding
`AD-08.61` [Distributed Systems](../../README.md) › Sharding › Sharding Strategies

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

One row says that customer 42 lives on shard 9. It costs a lookup, and in return any customer can move at any time for any reason. The page sizes that table, caches it, and shows how to move one tenant while old copies of the row still circulate.

**Needs**: [Hash Partitioning](../hash-partitioning/README.md). **Leads to**: [Shard Routing](../../shard-operations/shard-routing/README.md), [Tenant Routing](../../../system-design/multi-tenancy/tenant-routing/README.md), [Tenant Isolation (Silo, Pool, Bridge)](../../../system-design/multi-tenancy/tenant-isolation/README.md), [Cell-Based Architecture](../../../system-design/distributed-styles/cell-based-architecture/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Lookup Table -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Lookup Table</h3></td>
    <td><code>LT-01</code></td><td>Directory Size</td><td>Size and load of the table, and why it fits everywhere</td></tr>
    <tr><td><code>LT-02</code></td><td>Placement Policies</td><td>Placement by size, country, plan or version</td></tr>
    <tr><td><code>LT-03</code></td><td>Lookup Latency</td><td>What it adds in milliseconds with and without a cache</td></tr>
    <!-- Consistency -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Consistency</h3></td>
    <td><code>CO-04</code></td><td>Tenant Move</td><td>Copy, block, switch and clean up, with the row's version</td></tr>
    <tr><td><code>CO-05</code></td><td>Stale Directory Entries</td><td>How shard 9 says "not here" instead of answering wrongly</td></tr>
    <tr><td><code>CO-06</code></td><td>Directory Availability</td><td>Copies, static files and what works when it's gone</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-07</code></td><td>Directory Sharding Users</td><td>Bigtable metadata, Vitess vindexes, Slack and object stores</td></tr>
    <tr><td><code>RF-08</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Row**: A customer and a shard number
- [L1] **Table**: Small enough for the memory of every router
- [L2] **Cache**: A copy that may be wrong after a move
- [L3] **Move**: One customer with a version number
- [L4] **Business**: Large customers, regions and contracts as placement rules

## Reference directory
10 million customers, 24 bytes per row (240 MB), 16 shards, 100,000 lookups/s, 99.9 % from cache

## Running example
Customer 42 outgrows shard 9 and moves to a shard of her own
