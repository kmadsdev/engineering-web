<!-- AD-08.43 | plan | M -->
# Unique ID Generation (Snowflake, UUIDv7, ULID)
`AD-08.43` [Distributed Systems](../../README.md) › Coordination › Coordination Services

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A counter in one database gives perfect numbers and one bottleneck. 64 or 128 bits, cut in the right places, give unique numbers on every machine at once. The page counts the bits, computes collisions, and shows what an ID does to an index, to privacy and to a clock that runs backwards.

**Needs**: [Monotonic vs Wall Clocks](../../time-order/monotonic-vs-wall-clocks/README.md). **Leads to**: [Primary, Foreign & Surrogate Keys](../../../data-storage/relational-modeling/primary-foreign-surrogate-keys/README.md), [Choosing a Shard Key](../../shard-operations/choosing-a-shard-key/README.md), [B-Tree Indexes](../../../data-storage/index-types/b-tree-indexes/README.md), [Hot Partitions](../../shard-operations/hot-partitions/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- ID Layouts -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>ID Layouts</h3></td>
    <td><code>IL-01</code></td><td>Database Sequences</td><td>Why a sequence is right until the second database</td></tr>
    <tr><td><code>IL-02</code></td><td>Snowflake Layout</td><td>A Snowflake ID decoded, with its 69.7 years and 4,096 per millisecond</td></tr>
    <tr><td><code>IL-03</code></td><td>UUIDv4 Collision Probability</td><td>The chance of one collision in a trillion UUIDv4, computed</td></tr>
    <tr><td><code>IL-04</code></td><td>UUIDv7 & ULID Layout</td><td>Bytes, text form and what orders two IDs of one millisecond</td></tr>
    <!-- Generation -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Generation</h3></td>
    <td><code>GE-05</code></td><td>Worker ID Assignment</td><td>Handing out numbers with leases, and two pods that share one</td></tr>
    <tr><td><code>GE-06</code></td><td>Clock Rollback</td><td>Wait, refuse or borrow from the future</td></tr>
    <tr><td><code>GE-07</code></td><td>Sequence Exhaustion</td><td>What happens to number 4,097 in the same millisecond</td></tr>
    <tr><td><code>GE-08</code></td><td>Block Allocation (Hi/Lo)</td><td>How handing out 1,000 at a time removes the round trip and leaves gaps</td></tr>
    <tr><td><code>GE-09</code></td><td>Globally Ordered IDs</td><td>What Google's and TiDB's timestamp servers cost</td></tr>
    <!-- Side Effects -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Side Effects</h3></td>
    <td><code>SE-10</code></td><td>B-Tree Page Splits</td><td>Page splits and cache misses for v4 against v7</td></tr>
    <tr><td><code>SE-11</code></td><td>Write Hotspots from Sorted Keys</td><td>Why time order sends all inserts to one shard</td></tr>
    <tr><td><code>SE-12</code></td><td>Information Leakage</td><td>Order volume, creation time and machine count from an ID</td></tr>
    <tr><td><code>SE-13</code></td><td>JavaScript Integer Precision</td><td>Why 64-bit IDs must be strings in JSON</td></tr>
    <!-- Production -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Production</h3></td>
    <td><code>PR-14</code></td><td>Twitter, Discord, Instagram & MongoDB IDs</td><td>Four layouts bit by bit</td></tr>
    <tr><td><code>PR-15</code></td><td>Duplicate Worker IDs</td><td>Two processes with one number, and other ways in which unique IDs repeated</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>ID Selection Table</td><td>Size, order, privacy and coordination for each kind</td></tr>
    <tr><td><code>RF-17</code></td><td>Code Lab</td><td>A Snowflake generator that survives a clock step</td></tr>
    <tr><td><code>RF-18</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-19</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Bit field**: Time, worker and counter in one integer
- [L1] **Generator**: One process that never repeats itself
- [L2] **Worker**: A number that no other process may have
- [L3] **Index**: Pages that fill in order or at random
- [L4] **API**: An ID that customers and attackers see
- [L5] **Fleet**: Billions per day for 69 years

## Reference generator
64 bits, 41 for milliseconds, 10 for 1,024 workers, 12 for 4,096 numbers per millisecond

## Running example
Order 7001 gets its ID on worker 17 in the same millisecond as 300 other orders
