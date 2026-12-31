<!-- AD-08.57 | plan | M -->
# Range Partitioning
`AD-08.57` [Distributed Systems](../../README.md) › Sharding › Sharding Strategies

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Keep all keys in order and cut the list when a piece gets too large. Neighbors stay together, so a scan reads one place, and so do all the inserts of today. The page follows one range from its first key through a split at 512 MB to a database with 100,000 of them.

**Needs**: [B-Tree Indexes](../../../data-storage/index-types/b-tree-indexes/README.md). **Leads to**: [Hot Partitions](../../shard-operations/hot-partitions/README.md), [Rebalancing & Resharding](../../shard-operations/rebalancing-resharding/README.md), [Hash Partitioning](../hash-partitioning/README.md), [Distributed SQL (CockroachDB, Spanner, TiDB)](../../../data-storage/relational-engines/distributed-sql/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Key Ranges -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Key Ranges</h3></td>
    <td><code>KR-01</code></td><td>Range Scans</td><td>Why a scan of one customer touches 1 of 4,000 ranges</td></tr>
    <tr><td><code>KR-02</code></td><td>Order-Preserving Key Encoding</td><td>How numbers, dates and pairs become bytes in the right order</td></tr>
    <tr><td><code>KR-03</code></td><td>Range Metadata</td><td>How a small tree of boundaries finds 1 key in 2 TB</td></tr>
    <!-- Splits & Merges -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Splits & Merges</h3></td>
    <td><code>SM-04</code></td><td>Range Split</td><td>Every step, and what clients see while it happens</td></tr>
    <tr><td><code>SM-05</code></td><td>Split Points</td><td>By size, by load or by a key that must stay whole</td></tr>
    <tr><td><code>SM-06</code></td><td>Range Merge</td><td>Why old ranges must be joined, and the race with a split</td></tr>
    <tr><td><code>SM-07</code></td><td>Pre-Splitting</td><td>Why a new table is slow, and how to cut it in advance</td></tr>
    <!-- Hotspots -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Hotspots</h3></td>
    <td><code>HO-08</code></td><td>Sequential Key Hotspot</td><td>What time-ordered keys do to 20 nodes</td></tr>
    <tr><td><code>HO-09</code></td><td>Key Salting & Reversal</td><td>Prefix buckets and reversed parts, with what scans lose</td></tr>
    <!-- Production -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Production</h3></td>
    <td><code>PR-10</code></td><td>Bigtable, CockroachDB, TiKV & FoundationDB</td><td>Piece size, split rule and metadata</td></tr>
    <tr><td><code>PR-11</code></td><td>Range vs Hash Partitioning</td><td>Scans, balance and hot spots compared with numbers</td></tr>
    <tr><td><code>PR-12</code></td><td>Split Storms</td><td>Split storms and metadata that became the bottleneck</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Formulas & Constants</td><td>Ranges, replicas and metadata size with worked numbers</td></tr>
    <tr><td><code>RF-14</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Key**: Bytes that sort in one order
- [L1] **Boundary**: The first key of a piece
- [L2] **Range**: 512 MB that move and replicate together
- [L3] **Meta range**: A table that knows all boundaries
- [L4] **Node**: 600 replicas of ranges
- [L5] **Table**: Terabytes that scan like one file

## Reference table
orders by (customer, time), 2 TB in 4,000 ranges of 512 MB, 3 copies, 20 nodes

## Running example
Range 118 holds customers K to M, gets full, and splits at the key Lima
