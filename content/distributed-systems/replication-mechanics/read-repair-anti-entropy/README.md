<!-- AD-08.52 | plan | M -->
# Read Repair & Anti-Entropy
`AD-08.52` [Distributed Systems](../../README.md) › Replication › Replication Mechanics

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Node B missed one write three weeks ago. Nobody reads that key, so nobody notices, until B is the only copy left. The page repairs that key when it's read, then finds it without a reader by comparing trees of hashes, and counts the disk and network that peace of mind costs.

**Needs**: [Merkle Trees](../../../data-structures-algorithms/trees/merkle-trees/README.md), [Eventual Consistency](../../base/eventual-consistency/README.md). **Leads to**: [Tombstones](../../../data-storage/document-wide-column-engines/tombstones/README.md), [Hinted Handoff & Sloppy Quorums](../hinted-handoff-sloppy-quorums/README.md), [Gossip Protocols](../../coordination-services/gossip-protocols/README.md), [Compaction](../../../data-storage/engine-internals/compaction/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Read Repair -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Read Repair</h3></td>
    <td><code>RR-01</code></td><td>Repair on Read</td><td>A read that finds and fixes the old copy, message by message</td></tr>
    <tr><td><code>RR-02</code></td><td>Blocking & Background Repair</td><td>What blocking repair guarantees and what it costs</td></tr>
    <tr><td><code>RR-03</code></td><td>Cold Data Coverage</td><td>How much stays broken with reads alone, by popularity</td></tr>
    <!-- Anti-Entropy -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Anti-Entropy</h3></td>
    <td><code>AE-04</code></td><td>Merkle Tree Comparison</td><td>Building it, and the bytes it takes to compare two</td></tr>
    <tr><td><code>AE-05</code></td><td>Overstreaming</td><td>Overstreaming, computed from the size of a leaf</td></tr>
    <tr><td><code>AE-06</code></td><td>Full Repair Cost</td><td>Hours, disk load and the effect on normal reads</td></tr>
    <tr><td><code>AE-07</code></td><td>Incremental Repair</td><td>Incremental repair, and the bugs that delayed its trust</td></tr>
    <tr><td><code>AE-08</code></td><td>Set Reconciliation (IBLT, Minisketch)</td><td>Reconciling with sketches in size of the difference</td></tr>
    <!-- Scheduling -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Scheduling</h3></td>
    <td><code>SC-09</code></td><td>gc_grace_seconds Deadline</td><td>Why 10 days is a limit and not a hint</td></tr>
    <tr><td><code>SC-10</code></td><td>Repair Schedule</td><td>How to repair every range once a week</td></tr>
    <!-- Production -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Production</h3></td>
    <td><code>PR-11</code></td><td>Cassandra, DynamoDB & S3</td><td>Who compares what in the background</td></tr>
    <tr><td><code>PR-12</code></td><td>Zombie Data</td><td>Deleted rows that returned after skipped repairs</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Code Lab</td><td>Two trees that find one different row in 100,000</td></tr>
    <tr><td><code>RF-14</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Row**: Three copies, one of them old
- [L1] **Digest**: 16 bytes in place of 2 KB
- [L2] **Leaf**: One hash for thousands of rows
- [L3] **Tree**: A few comparisons that find the bad leaf
- [L4] **Repair run**: Hours of reading on every node
- [L5] **Cluster**: A schedule that must beat the tombstone timer

## Reference replica
1 TB with 1 billion rows of 1 KB, a tree of 2^15 leaves per range, 3 copies, 0.01 % of rows different

## Running example
Cart 42 has eggs on A and C and no eggs on B
