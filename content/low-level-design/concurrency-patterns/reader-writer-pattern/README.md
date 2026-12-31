<!-- HP-05.103 | plan | M -->
# Reader-Writer Pattern
`HP-05.103` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Concurrency Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Letting readers in together sounds free, but each reader still writes to the lock. The page goes from a counter in one cache line to configuration that a million reads per second never lock at all.

**Needs**: [Mutex (Mutual Exclusion)](../../synchronization-primitives/mutex/README.md), [Cache Lines & False Sharing](../../../hardware-silicon/memory-hierarchy/cache-lines-false-sharing/README.md). **Leads to**: [Read-Copy-Update (RCU)](../../../operating-systems-virtualization/kernel-internals/read-copy-update/README.md), [Immutable Objects](../../building-blocks/immutable-objects/README.md), [Design a Thread-Safe Cache with TTL](../../concurrency-problems/design-a-thread-safe-cache-with-ttl/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Read-Write Lock Mechanics -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Read-Write Lock Mechanics</h3></td>
    <td><code>RW-01</code></td><td>Reader Count & Writer Bit</td><td>Reader count and writer bit step by step</td></tr>
    <tr><td><code>RW-02</code></td><td>Reader Counter Contention</td><td>Why 8 readers can be slower than a mutex</td></tr>
    <tr><td><code>RW-03</code></td><td>Critical Section Length</td><td>Why reads of 100 ns are too short to share, measured</td></tr>
    <!-- Preference Policies -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Preference Policies</h3></td>
    <td><code>PP-04</code></td><td>Reader, Writer & Fair Preference</td><td>What each preference does to the 10 writes</td></tr>
    <tr><td><code>PP-05</code></td><td>Recursive Read Deadlock</td><td>The deadlock with a waiting writer in between</td></tr>
    <tr><td><code>PP-06</code></td><td>Lock Upgrade & Downgrade</td><td>Why upgrades are forbidden and downgrades aren't</td></tr>
    <!-- Read-Optimised Alternatives -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Read-Optimised Alternatives</h3></td>
    <td><code>RO-07</code></td><td>Copy-on-Write Snapshots</td><td>Copy 5,000 entries, swap one pointer</td></tr>
    <tr><td><code>RO-08</code></td><td>Sequence Locks & StampedLock</td><td>Sequence numbers and Java's StampedLock</td></tr>
    <tr><td><code>RO-09</code></td><td>Per-Core Reader Locks</td><td>Cheap reads paid by an expensive write</td></tr>
    <tr><td><code>RO-10</code></td><td>Read-Copy-Update (RCU)</td><td>What RCU gives, in two lines</td></tr>
    <!-- Selection Criteria -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Selection Criteria</h3></td>
    <td><code>SC-11</code></td><td>Read-Write Ratio</td><td>A decision by ratio and length</td></tr>
    <tr><td><code>SC-12</code></td><td>Staleness Tolerance</td><td>The question behind every snapshot</td></tr>
    <tr><td><code>SC-13</code></td><td>Multi-Version Reads</td><td>Why readers don't block writers there</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Reader Lab</td><td>Mutex, read-write lock, StampedLock and snapshot from 1 to 10 threads</td></tr>
    <tr><td><code>RF-15</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Reader count**: A shared number that every reader changes
- [L1] **Lock**: Many readers or one writer
- [L2] **Snapshot**: One pointer to an unchanging table
- [L3] **Service**: Configuration read by every request
- [L4] **Kernel**: Readers that leave no trace at all

## Reference data
A routing table of 5,000 entries, 1 million reads of 100 ns and 10 writes per second

## Running example
A new route is written while 8 threads are reading
