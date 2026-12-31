<!-- HP-04.72 | plan | M -->
# K-Way Merge
`HP-04.72` [Data Structures & Algorithms](../../README.md) › Problem Solving › Coding Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

With two lists you compare two heads, and with a thousand you need a tournament. The page goes from one match between two losers to the storage engines that merge files all day, where one iterator hides a hundred of them.

**Needs**: [Merge Sort](../../sorting-selection/merge-sort/README.md), [Heaps & Priority Queues](../../trees/heaps-priority-queues/README.md). **Leads to**: [External Sorting](../../sorting-selection/external-sorting/README.md), [B+ Trees vs LSM Trees](../../../data-storage/engine-internals/b-plus-trees-vs-lsm-trees/README.md), [Immutable Index Segments](../../../data-storage/text-search-engines/immutable-index-segments/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Tournament Trees -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Tournament Trees</h3></td>
    <td><code>TT-01</code></td><td>Loser Tree</td><td>Why the winner's path needs one compare per level, a heap two</td></tr>
    <tr><td><code>TT-02</code></td><td>Stream Sentinels</td><td>A sentinel larger than everything, and no empty check</td></tr>
    <tr><td><code>TT-03</code></td><td>Worked Example</td><td>Four lists by hand, with every match</td></tr>
    <!-- Fan-In -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Fan-In</h3></td>
    <td><code>FA-04</code></td><td>Binary vs Multiway Merge</td><td>Bytes moved against compares, computed for 100 million entries</td></tr>
    <tr><td><code>FA-05</code></td><td>Linear Scan Merge</td><td>Below 8 streams, predictable work beats a clever tree</td></tr>
    <tr><td><code>FA-06</code></td><td>Prefetcher Stream Limits</td><td>What happens when there are more streams than the hardware tracks</td></tr>
    <tr><td><code>FA-07</code></td><td>Parallel Merge</td><td>Finding equal cuts in all lists by binary search</td></tr>
    <!-- Comparison Reduction -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Comparison Reduction</h3></td>
    <td><code>CR-08</code></td><td>Offset-Value Coding</td><td>Offset-value codes decide most matches with one integer</td></tr>
    <tr><td><code>CR-09</code></td><td>Winner Streaks</td><td>Checking the same stream first</td></tr>
    <!-- Merge Problems -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Merge Problems</h3></td>
    <td><code>MP-10</code></td><td>Log Merging</td><td>One timeline, and clocks that disagree</td></tr>
    <tr><td><code>MP-11</code></td><td>Smallest Covering Range</td><td>A heap and the largest head</td></tr>
    <tr><td><code>MP-12</code></td><td>K-th Smallest in a Sorted Matrix</td><td>Each row is a sorted stream, and k pops give the answer</td></tr>
    <!-- Storage Engine Merges -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Storage Engine Merges</h3></td>
    <td><code>SE-13</code></td><td>Compaction</td><td>How a compaction drops old values and deletions on the way</td></tr>
    <tr><td><code>SE-14</code></td><td>Merging Iterators</td><td>A range read over ten files, and why a short scan can cost more</td></tr>
    <tr><td><code>SE-15</code></td><td>Segment Merging</td><td>How a search engine merges its segments</td></tr>
    <!-- Merge Stability -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Merge Stability</h3></td>
    <td><code>MS-16</code></td><td>Equal-Key Ordering</td><td>Breaking ties by stream age, or losing an update</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-17</code></td><td>Merge Structure Comparison</td><td>Compares and moves for 4, 16, 64 and 1024 streams</td></tr>
    <tr><td><code>RF-18</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Match**: One compare, a winner moves up
- [L1] **Tree of losers**: 4 matches for 16 streams
- [L2] **Cursor**: The head of a stream and the way to its next block
- [L3] **Merge**: One output, in order, never all in memory
- [L4] **Iterator**: A database read that crosses many files
- [L5] **Storage engine**: Files merged in the background, day and night

## Reference merge
16 sorted streams of 16-byte entries, 100,000,000 entries in all, on REF-M

## Running example
Four sorted lists with 3 numbers each become one, match by match
