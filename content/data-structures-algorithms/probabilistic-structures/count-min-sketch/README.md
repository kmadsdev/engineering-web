<!-- HP-04.31 | plan | M -->
# Count-Min Sketch
`HP-04.31` [Data Structures & Algorithms](../../README.md) › Data Structures › Probabilistic Structures

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Five small rows of counters, and every item adds one to each of them. The page goes from one increment to the caches and routers that find their heaviest users in a fixed 53 KiB, and shows for whom the numbers are useless.

**Needs**: [Hash Functions](../../hash-based-structures/hash-functions/README.md), [Bloom Filters](../bloom-filters/README.md). **Leads to**: [Top-K Elements](../../coding-patterns/top-k-elements/README.md), [HyperLogLog](../hyperloglog/README.md), [Eviction Policies (LRU, LFU, TTL)](../../../system-design/cache-operations/eviction-policies/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Sketch Mechanics -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Sketch Mechanics</h3></td>
    <td><code>SM-01</code></td><td>Update & Estimate</td><td>Add to five counters, read the smallest, and never be too low</td></tr>
    <tr><td><code>SM-02</code></td><td>Width & Depth</td><td>e/0.001 = 2,719 columns, ln(1/0.01) gives 5 rows</td></tr>
    <tr><td><code>SM-03</code></td><td>Error Bound Proof</td><td>Markov on each row, then 5 independent chances</td></tr>
    <!-- Sketch Refinements -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Sketch Refinements</h3></td>
    <td><code>SR-04</code></td><td>Conservative Update</td><td>Raising only the lowest counter, at the loss of subtraction</td></tr>
    <tr><td><code>SR-05</code></td><td>Count Sketch</td><td>Signs instead of a minimum, and errors that cancel out</td></tr>
    <tr><td><code>SR-06</code></td><td>Counter Aging</td><td>Halving all counters keeps last month's star from winning today</td></tr>
    <!-- Accuracy & Heavy Hitters -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Accuracy & Heavy Hitters</h3></td>
    <td><code>AH-07</code></td><td>Heavy vs Tail Items</td><td>Fine for giants, useless for the tail, as 0.1 % of a billion is a million</td></tr>
    <tr><td><code>AH-08</code></td><td>Heavy Hitter Tracking</td><td>The sketch can answer about a name but can't list names, so a heap helps</td></tr>
    <tr><td><code>AH-09</code></td><td>Space-Saving Algorithm</td><td>1000 slots that keep every item above 0.1 %, guaranteed</td></tr>
    <!-- Caches, Routers & Merging -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Caches, Routers & Merging</h3></td>
    <td><code>CR-10</code></td><td>TinyLFU Admission</td><td>TinyLFU asks a 4-bit sketch who deserves the memory</td></tr>
    <tr><td><code>CR-11</code></td><td>Elephant Flow Detection</td><td>Counting flows at line rate with a few SRAM tables</td></tr>
    <tr><td><code>CR-12</code></td><td>Sketch Merging</td><td>Adding cells, and why all must share the same hashes</td></tr>
    <tr><td><code>CR-13</code></td><td>Collision Attack</td><td>Picking collisions when the seed is public</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Sketch vs Counters vs Sample</td><td>Memory and error for the top 100 of one stream</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Counter**: 4 bytes, or 4 bits when age matters more than size
- [L1] **Row**: One hash, collisions only ever add
- [L2] **Sketch**: The minimum of 5 wrong answers
- [L3] **Heavy hitters**: A small heap beside the counters
- [L4] **Cache or router**: Decides in nanoseconds who is popular
- [L5] **Region**: Sketches from 100 servers added cell by cell

## Reference sketch
5 rows of 2,719 counters of 4 bytes, 53 KiB, over 1,000,000,000 requests

## Running example
A stream of 12 page views goes through 2 rows of 4 counters
