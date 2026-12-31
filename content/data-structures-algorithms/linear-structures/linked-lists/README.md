<!-- HP-04.11 | plan | M -->
# Linked Lists
`HP-04.11` [Data Structures & Algorithms](../../README.md) › Data Structures › Linear Structures

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A linked list replaces position with a pointer, and the processor can't guess where a pointer leads. The page goes from one dependent load to the Linux kernel, where lists run through almost every object because nothing has to be allocated to join one.

**Needs**: [Arrays & Dynamic Arrays](../arrays-dynamic-arrays/README.md). **Leads to**: [Fast & Slow Pointers](../../coding-patterns/fast-slow-pointers/README.md), [Skip Lists](../../probabilistic-structures/skip-lists/README.md), [Design an LRU Cache](../../../low-level-design/medium-problems/design-an-lru-cache/README.md), [Lock-Free Data Structures](../../../low-level-design/synchronization-primitives/lock-free-data-structures/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Pointer Chasing -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Pointer Chasing</h3></td>
    <td><code>PC-01</code></td><td>Dependent Loads</td><td>The next address comes from the last load, so out-of-order execution can't help</td></tr>
    <tr><td><code>PC-02</code></td><td>Traversal Cost</td><td>A million nodes against an array, up to 100 ns per element when shuffled</td></tr>
    <tr><td><code>PC-03</code></td><td>Memory Overhead per Node</td><td>What 8 bytes of payload cost with links, header and alignment</td></tr>
    <!-- List Variants -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>List Variants</h3></td>
    <td><code>LV-04</code></td><td>Indirect Pointers</td><td>A pointer to a pointer deletes from a singly linked list without a special case</td></tr>
    <tr><td><code>LV-05</code></td><td>Sentinel Nodes</td><td>Why circular lists with a dummy head need four branches less</td></tr>
    <tr><td><code>LV-06</code></td><td>hlist</td><td>The kernel's hlist saves 8 bytes per bucket head</td></tr>
    <tr><td><code>LV-07</code></td><td>Unrolled Linked Lists</td><td>Unrolled lists give the cache line back its job</td></tr>
    <!-- Intrusive Lists -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Intrusive Lists</h3></td>
    <td><code>IL-08</code></td><td>container_of</td><td>From a link back to its object with a subtraction</td></tr>
    <tr><td><code>IL-09</code></td><td>Multi-List Membership</td><td>Why a process can be on its parent's list and a wait queue</td></tr>
    <tr><td><code>IL-10</code></td><td>List Splicing</td><td>Moving 10,000 waiters by changing 4 pointers</td></tr>
    <!-- List Hazards -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>List Hazards</h3></td>
    <td><code>LH-11</code></td><td>RCU List Deletion</td><td>What removing a node under active readers needs, in three lines</td></tr>
    <tr><td><code>LH-12</code></td><td>Unlink Exploit</td><td>Two forged pointers became an arbitrary write, until glibc checked them</td></tr>
    <tr><td><code>LH-13</code></td><td>Software Prefetching</td><td>Why it made lists slower, and Linux removed it from its macros in 2011</td></tr>
    <!-- List Use Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>List Use Cases</h3></td>
    <td><code>LU-14</code></td><td>Stable Addresses</td><td>When a list still wins, with constant splice and no allocation</td></tr>
    <tr><td><code>LU-15</code></td><td>Order Books & LRU Lists</td><td>Two production designs that need removal from the middle</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>List vs Vector</td><td>Measured crossover for insert, delete and scan</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Load**: The next address is known only when this load returns
- [L1] **Node**: 8 bytes of data carried by 16 bytes of links and the allocator's header
- [L2] **List**: Constant-time splice, linear search
- [L3] **Intrusive link**: The pointers live inside the object itself
- [L4] **Cache**: Hash map plus list makes an LRU
- [L5] **Kernel**: One object on five lists at once

## Reference list
1,000,000 nodes of 8-byte values plus 2 pointers on REF-M, shuffled in memory

## Running example
A task leaves the run queue and joins a wait queue without an allocation
