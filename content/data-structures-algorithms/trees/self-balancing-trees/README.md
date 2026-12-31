<!-- HP-04.21 | plan | M -->
# Self-Balancing Trees (AVL, Red-Black)
`HP-04.21` [Data Structures & Algorithms](../../README.md) › Data Structures › Trees

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Rotation changes the shape of a tree without changing its order, and that single trick saves search trees from their input. The page goes from three moved pointers to the Linux scheduler, and to why newer code replaces these trees with fat nodes.

**Needs**: [Binary Search Trees](../binary-search-trees/README.md). **Leads to**: [B-Tree Indexes](../../../data-storage/index-types/b-tree-indexes/README.md), [Skip Lists](../../probabilistic-structures/skip-lists/README.md), [Cache-Friendly Layouts](../../optimization/cache-friendly-layouts/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Tree Rotations -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Tree Rotations</h3></td>
    <td><code>TR-01</code></td><td>Single Rotation</td><td>Why three pointer writes can't break the order</td></tr>
    <tr><td><code>TR-02</code></td><td>Double Rotation</td><td>The zigzag case, where one rotation only mirrors the problem</td></tr>
    <!-- Balance Invariants -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Balance Invariants</h3></td>
    <td><code>BI-03</code></td><td>AVL Trees</td><td>The Fibonacci tree is the thinnest legal one, and gives 1.44 log₂ n</td></tr>
    <tr><td><code>BI-04</code></td><td>Red-Black & 2-3-4 Trees</td><td>Red links glue binary nodes into B-tree nodes</td></tr>
    <tr><td><code>BI-05</code></td><td>Red-Black Insertion</td><td>Recolour upwards, rotate at most twice</td></tr>
    <tr><td><code>BI-06</code></td><td>Red-Black Deletion</td><td>The four cases of a missing black, reduced to one idea</td></tr>
    <tr><td><code>BI-07</code></td><td>AVL vs Red-Black</td><td>Shorter paths against fewer rotations, measured by reads and writes</td></tr>
    <!-- Relaxed Balance -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Relaxed Balance</h3></td>
    <td><code>RB-08</code></td><td>Treaps</td><td>Random priorities give balance in 30 lines of code</td></tr>
    <tr><td><code>RB-09</code></td><td>Weight-Balanced Trees</td><td>Subtree sizes that also answer rank queries</td></tr>
    <tr><td><code>RB-10</code></td><td>Join & Split</td><td>One primitive builds union, intersection and parallel bulk loads</td></tr>
    <!-- Linux Kernel Trees -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Linux Kernel Trees</h3></td>
    <td><code>LK-11</code></td><td>Parent Pointer Tagging</td><td>A color in the lowest pointer bit, and how rb_node fits into 24 bytes</td></tr>
    <tr><td><code>LK-12</code></td><td>Leftmost Node Caching</td><td>Why the scheduler caches one pointer and never searches</td></tr>
    <tr><td><code>LK-13</code></td><td>Maple Tree</td><td>Why memory areas left the red-black tree in version 6.1</td></tr>
    <!-- In-Memory B-Trees -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>In-Memory B-Trees</h3></td>
    <td><code>MB-14</code></td><td>B-Tree vs Binary Tree</td><td>Six lines or twenty misses at a million keys</td></tr>
    <tr><td><code>MB-15</code></td><td>BTreeMap & Abseil B-Tree</td><td>What Rust and Abseil gave up, stable addresses for speed and memory</td></tr>
    <!-- Concurrent Modification -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Concurrent Modification</h3></td>
    <td><code>CM-16</code></td><td>TreeMap Data Race</td><td>Two threads, a half-done rotation and an endless loop</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-17</code></td><td>Balanced Tree Comparison</td><td>Height bound, rotations, bytes per key and who uses it</td></tr>
    <tr><td><code>RF-18</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Color bit**: Hidden in the lowest bit of the parent pointer
- [L1] **Rotation**: Three links change, the order doesn't
- [L2] **Invariant**: Heights differ by 1, or black counts agree
- [L3] **Tree**: 20 levels at best, 28 or 40 at worst
- [L4] **Fat node**: Eleven keys side by side in Rust's map
- [L5] **Kernel**: Runnable tasks, timers and epoll watch lists

## Reference tree
1,000,000 keys in an AVL tree, a red-black tree and an in-memory B-tree on REF-M

## Running example
Keys 1 to 7 arrive in order, and every rotation is drawn
