<!-- AD-08.67 | plan | M -->
# Local vs Global Secondary Indexes
`AD-08.67` [Distributed Systems](../../README.md) › Sharding › Shard Operations

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Orders are stored by customer, and now someone searches by status. The index entry can live beside the row or beside its value, and one of the two will be on another server. The page follows one write and one search through both, with shards touched, milliseconds and the moment in which the index is wrong.

**Needs**: [Clustered vs Secondary Indexes](../../../data-storage/index-trade-offs/clustered-vs-secondary-indexes/README.md), [Choosing a Shard Key](../choosing-a-shard-key/README.md). **Leads to**: [Scatter-Gather Queries](../scatter-gather-queries/README.md), [Write Cost of Indexes](../../../data-storage/index-trade-offs/write-cost-of-indexes/README.md), [Two-Phase Commit (2PC)](../../transaction-protocols/two-phase-commit/README.md), [Key-Value Stores (DynamoDB, ElastiCache)](../../../data-storage/database-families/key-value-stores/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Index Placement -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Index Placement</h3></td>
    <td><code>IP-01</code></td><td>Local Index</td><td>Local index, one shard per write and 16 per search</td></tr>
    <tr><td><code>IP-02</code></td><td>Global Index</td><td>Global index, two shards per write and one per search</td></tr>
    <tr><td><code>IP-03</code></td><td>Index Update Path</td><td>Both indexes, message by message</td></tr>
    <tr><td><code>IP-04</code></td><td>Read-Write Break-Even</td><td>Shard visits per second for each, and where they break even</td></tr>
    <!-- Consistency -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Consistency</h3></td>
    <td><code>CO-05</code></td><td>Synchronous vs Asynchronous Index Updates</td><td>A transaction across shards, or an index that lags</td></tr>
    <tr><td><code>CO-06</code></td><td>Stale Index Entries</td><td>An old entry, and the check against the row</td></tr>
    <tr><td><code>CO-07</code></td><td>Global Unique Constraints</td><td>Why one email for one user needs the global kind</td></tr>
    <!-- Practical Limits -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Practical Limits</h3></td>
    <td><code>PL-08</code></td><td>Low-Cardinality Keys</td><td>Five values on 16 shards, and one hot index piece</td></tr>
    <tr><td><code>PL-09</code></td><td>Online Index Backfill</td><td>Backfill, new writes and the order that keeps both right</td></tr>
    <tr><td><code>PL-10</code></td><td>Covering Columns</td><td>Saving the second lookup, paid in storage</td></tr>
    <!-- Production -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Production</h3></td>
    <td><code>PR-11</code></td><td>DynamoDB, CockroachDB, Vitess & Elasticsearch</td><td>Which kind each offers and what it promises</td></tr>
    <tr><td><code>PR-12</code></td><td>Index Write Throttling</td><td>How a throttled index holds back writes to the base</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Formulas & Constants</td><td>Break-even of reads and writes with worked numbers</td></tr>
    <tr><td><code>RF-14</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Entry**: A value that points to a row
- [L1] **Shard**: Index beside the rows, or beside other entries
- [L2] **Write**: One server or two
- [L3] **Search**: Sixteen servers or one
- [L4] **Lag**: Milliseconds in which index and row disagree
- [L5] **Schema**: A decision per query, not per database

## Reference table
orders on 16 shards by customer, index on status and on email, 5,000 writes/s, 2,000 searches/s

## Running example
Order 7001 changes from created to paid and must move inside the index
