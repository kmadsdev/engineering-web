<!-- HP-04.34 | plan | M -->
# Skip Lists
`HP-04.34` [Data Structures & Algorithms](../../README.md) › Data Structures › Probabilistic Structures

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Put express lanes above a sorted list and let a coin decide which nodes get them. The page goes from one coin to the sorted sets of Redis and the write buffers of storage engines, where simplicity under concurrency beats a better constant.

**Needs**: [Linked Lists](../../linear-structures/linked-lists/README.md), [Randomized Algorithms](../../algorithm-paradigms/randomized-algorithms/README.md). **Leads to**: [Lock-Free Data Structures](../../../low-level-design/synchronization-primitives/lock-free-data-structures/README.md), [B+ Trees vs LSM Trees](../../../data-storage/engine-internals/b-plus-trees-vs-lsm-trees/README.md), [Self-Balancing Trees (AVL, Red-Black)](../../trees/self-balancing-trees/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Search & Level Structure -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Search & Level Structure</h3></td>
    <td><code>SL-01</code></td><td>Search Path</td><td>Every pointer that the search for 17 reads</td></tr>
    <tr><td><code>SL-02</code></td><td>Random Heights</td><td>Why nobody has to look at the neighbors</td></tr>
    <tr><td><code>SL-03</code></td><td>Expected Path Length</td><td>A proof that walks backwards, from the target to the start</td></tr>
    <tr><td><code>SL-04</code></td><td>Promotion Probability</td><td>One half or one quarter, 2 pointers against 1.33, for almost the same path</td></tr>
    <!-- Insertion & Rank -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Insertion & Rank</h3></td>
    <td><code>IR-05</code></td><td>Predecessor Array</td><td>One per level, collected on the way down</td></tr>
    <tr><td><code>IR-06</code></td><td>Span Counters</td><td>Counting skipped nodes gives the rank in a leaderboard</td></tr>
    <tr><td><code>IR-07</code></td><td>Backward Pointers</td><td>One extra pointer at the bottom, and why Redis wants it</td></tr>
    <!-- Skip Lists vs Trees -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Skip Lists vs Trees</h3></td>
    <td><code>SK-08</code></td><td>Update Locality</td><td>Why writers disturb few pointers, and trees disturb a path</td></tr>
    <tr><td><code>SK-09</code></td><td>Lock-Free Skip Lists</td><td>One compare-and-swap publishes a node, upper lanes may lag</td></tr>
    <tr><td><code>SK-10</code></td><td>Cache Misses per Search</td><td>Where a B-tree node wins by a wide margin</td></tr>
    <tr><td><code>SK-11</code></td><td>Unrolled & Inline Nodes</td><td>Arrays in nodes, and keys inside the tower's allocation</td></tr>
    <!-- Redis, RocksDB & Security -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Redis, RocksDB & Security</h3></td>
    <td><code>RR-12</code></td><td>Redis Sorted Sets</td><td>A hash table and a skip list that share their elements</td></tr>
    <tr><td><code>RR-13</code></td><td>RocksDB MemTable</td><td>Why it lets many threads insert, and how it's flushed</td></tr>
    <tr><td><code>RR-14</code></td><td>Predictable Randomness</td><td>What a predictable generator lets an attacker build</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Skip List vs Red-Black Tree vs B-Tree</td><td>Bytes, misses and range speed at a million keys</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Coin**: Two random bits decide about one more level
- [L1] **Tower**: A node with 1 to 32 forward pointers
- [L2] **Lane**: Every level skips about 4 nodes of the one below
- [L3] **Search**: Right while smaller, else down
- [L4] **Ordered set**: Scores, ranges and ranks
- [L5] **Database**: The in-memory half of a storage engine

## Reference list
1,000,000 entries with p = 1/4, 1.33 pointers per node, at most 32 levels, on REF-M

## Running example
Keys 3, 7, 12, 19 and 26 get heights 1, 3, 1, 2, 1, then 17 is searched and inserted
