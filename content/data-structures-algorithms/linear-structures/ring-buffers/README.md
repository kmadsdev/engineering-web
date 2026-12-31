<!-- HP-04.14 | plan | M -->
# Ring Buffers
`HP-04.14` [Data Structures & Algorithms](../../README.md) › Data Structures › Linear Structures

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A ring buffer never allocates, never moves data and never ends, which is why hardware speaks it. The page goes from one masked index to network cards, audio drivers and io_uring, where two sides share memory and never call each other.

**Needs**: [Queues & Deques](../queues-deques/README.md), [Cache Lines & False Sharing](../../../hardware-silicon/memory-hierarchy/cache-lines-false-sharing/README.md). **Leads to**: [Lock-Free Data Structures](../../../low-level-design/synchronization-primitives/lock-free-data-structures/README.md), [Sliding Window](../../coding-patterns/sliding-window/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Index Arithmetic -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Index Arithmetic</h3></td>
    <td><code>IA-01</code></td><td>Power-of-Two Masking</td><td>Why capacity 1024 is faster than capacity 1000</td></tr>
    <tr><td><code>IA-02</code></td><td>Full vs Empty Detection</td><td>A wasted slot, a count, or counters that never wrap to zero</td></tr>
    <tr><td><code>IA-03</code></td><td>Free-Running Counters</td><td>They overflow on purpose, and tail - head is right even after 2³² messages</td></tr>
    <tr><td><code>IA-04</code></td><td>Variable-Size Records</td><td>Padding at the end, or mapping the same pages twice</td></tr>
    <!-- Producer & Consumer -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Producer & Consumer</h3></td>
    <td><code>PC-05</code></td><td>Single-Producer Single-Consumer</td><td>One writer per counter, so no lock is needed</td></tr>
    <tr><td><code>PC-06</code></td><td>Publication Order</td><td>Data first, then the counter, in three lines, with its owner linked</td></tr>
    <tr><td><code>PC-07</code></td><td>Counter Padding</td><td>What sharing 64 bytes costs, and the padding that fixes it</td></tr>
    <tr><td><code>PC-08</code></td><td>Cached Remote Index</td><td>Reading the shared counter once per batch</td></tr>
    <!-- Overflow & Sizing -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Overflow & Sizing</h3></td>
    <td><code>OS-09</code></td><td>Overwrite vs Reject</td><td>Flight recorders keep the end, payment queues keep the beginning</td></tr>
    <tr><td><code>OS-10</code></td><td>Buffer Sizing</td><td>Rate times the longest pause, computed for audio and for 100 Gbit/s</td></tr>
    <tr><td><code>OS-11</code></td><td>Lapped Readers</td><td>Detecting that a lapped slot was overwritten while being read</td></tr>
    <!-- Hardware & Kernel Rings -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Hardware & Kernel Rings</h3></td>
    <td><code>HK-12</code></td><td>Network Card Descriptor Rings</td><td>Ownership bits, doorbells and packets without copies</td></tr>
    <tr><td><code>HK-13</code></td><td>io_uring Rings</td><td>Two rings, 64-byte requests one way and 16-byte results the other</td></tr>
    <tr><td><code>HK-14</code></td><td>LMAX Disruptor</td><td>One ring instead of many queues in a trading system</td></tr>
    <tr><td><code>HK-15</code></td><td>Kernel Trace Buffers</td><td>Rings that must work inside an interrupt</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>Sizing Formulas</td><td>Slots, latency and loss for given rates and pauses</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Mask**: i & 1023, one cycle instead of a division
- [L1] **Slot**: One cache line, one message
- [L2] **Two counters**: Each written by exactly one side
- [L3] **Ring**: Full, empty and everything between
- [L4] **Device**: A network card reads descriptors from the same kind of ring
- [L5] **Kernel**: io_uring, perf and tracing share rings with user space

## Reference ring
1024 slots of 64 bytes, 64 KiB, one producer and one consumer on REF-M

## Running example
An audio callback takes 480 samples every 10 ms while a decoder fills the other side
