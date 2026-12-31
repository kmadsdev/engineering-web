<!-- HP-05.99 | plan | M -->
# ABA Problem
`HP-05.99` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Concurrency Challenges

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A compare-and-swap compares bits, and bits come back when memory is reused. The page goes from one recycled address to the reclamation schemes that every serious lock-free library is built on.

**Needs**: [Compare-and-Swap (CAS)](../../synchronization-primitives/compare-and-swap/README.md). **Leads to**: [Memory Allocators (jemalloc, mimalloc)](../../../languages-compilers/runtime-memory/memory-allocators/README.md), [Read-Copy-Update (RCU)](../../../operating-systems-virtualization/kernel-internals/read-copy-update/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Address Reuse -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Address Reuse</h3></td>
    <td><code>AR-01</code></td><td>ABA Interleaving</td><td>Eleven steps to a broken stack, both threads with real addresses</td></tr>
    <tr><td><code>AR-02</code></td><td>Allocator Reuse Order</td><td>The allocator returns the newest block first</td></tr>
    <tr><td><code>AR-03</code></td><td>Recurring Counters & Indices</td><td>Counters, indices and states that come back</td></tr>
    <tr><td><code>AR-04</code></td><td>Garbage-Collected Languages</td><td>Why Java rarely has the problem, and the node pool that brings it back</td></tr>
    <!-- Change Detection -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Change Detection</h3></td>
    <td><code>CD-05</code></td><td>Tagged Pointers</td><td>A counter in 16 bytes or 16 spare bits, and how long until it wraps</td></tr>
    <tr><td><code>CD-06</code></td><td>LL/SC Immunity</td><td>Why ARM's pair is immune and what compilers do with that</td></tr>
    <!-- Safe Memory Reclamation -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Safe Memory Reclamation</h3></td>
    <td><code>SM-07</code></td><td>Hazard Pointers</td><td>Announce what you read, check again, then use it</td></tr>
    <tr><td><code>SM-08</code></td><td>Epoch-Based Reclamation</td><td>Free it when everyone has moved on twice</td></tr>
    <tr><td><code>SM-09</code></td><td>Stalled Readers</td><td>Bounded garbage against unbounded, computed for 8 threads</td></tr>
    <tr><td><code>SM-10</code></td><td>Reference Counts</td><td>Why the obvious cure needs two words</td></tr>
    <tr><td><code>SM-11</code></td><td>Reclamation Read Cost</td><td>Fence, store and nothing, measured</td></tr>
    <!-- ABA Outside Memory -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>ABA Outside Memory</h3></td>
    <td><code>AO-12</code></td><td>Recurring Row Status</td><td>The same bug with rows, and the version column</td></tr>
    <tr><td><code>AO-13</code></td><td>Process Id Reuse</td><td>How a kill hits the wrong process</td></tr>
    <tr><td><code>AO-14</code></td><td>std::hazard_pointer</td><td>What reached C++26</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>ABA Lab</td><td>A stack broken on purpose in C, then saved by a tag</td></tr>
    <tr><td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Address**: The same 8 bytes for another node
- [L1] **Swap**: Succeeds although the world is different
- [L2] **Structure**: A stack that now points at freed memory
- [L3] **Reclamation**: Rules for when memory may be used again
- [L4] **Library**: A cost per read that every user pays

## Reference stack
Nodes A, B and C at real addresses, and an allocator that reuses the last freed one

## Running example
Thread 1 is paused in pop, A leaves, B leaves, A returns, and the swap succeeds
