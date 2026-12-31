<!-- HP-05.93 | plan | L -->
# Lock-Free Data Structures
`HP-05.93` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Synchronization Primitives

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Without locks, every intermediate state is visible, so every state must be legal. The page goes from one swing of a head pointer to queues that carry the work of kernels, databases and trading systems.

**Needs**: [Compare-and-Swap (CAS)](../compare-and-swap/README.md), [Atomics & Memory Barriers](../atomics-memory-barriers/README.md). **Leads to**: [Design a Concurrent HashMap](../../concurrency-problems/design-a-concurrent-hashmap/README.md), [Producer-Consumer Pattern](../../concurrency-patterns/producer-consumer-pattern/README.md), [Read-Copy-Update (RCU)](../../../operating-systems-virtualization/kernel-internals/read-copy-update/README.md), [ABA Problem](../../concurrency-challenges/aba-problem/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Progress Guarantees -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Progress Guarantees</h3></td>
    <td><code>PG-01</code></td><td>Thread Suspension</td><td>What the others can still do</td></tr>
    <tr><td><code>PG-02</code></td><td>Obstruction-, Lock- & Wait-Freedom</td><td>Obstruction-free, lock-free and wait-free</td></tr>
    <tr><td><code>PG-03</code></td><td>Tail Latency vs Throughput</td><td>What it does for the slowest 1 % and what for the average</td></tr>
    <!-- Treiber Stack -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Treiber Stack</h3></td>
    <td><code>TS-04</code></td><td>Lock-Free Push</td><td>Treiber's head pointer step by step</td></tr>
    <tr><td><code>TS-05</code></td><td>Lock-Free Pop</td><td>The read that may touch freed memory</td></tr>
    <tr><td><code>TS-06</code></td><td>Elimination Backoff</td><td>Elimination, and when a pair needs no stack at all</td></tr>
    <!-- Lock-Free Queues -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Lock-Free Queues</h3></td>
    <td><code>LF-07</code></td><td>Michael-Scott Queue</td><td>Head, tail and a dummy, so that the list is never empty</td></tr>
    <tr><td><code>LF-08</code></td><td>Lagging Tail & Helping</td><td>How every thread helps to finish the work of another</td></tr>
    <tr><td><code>LF-09</code></td><td>SPSC Ring Buffer</td><td>A ring with two counters and no compare-and-swap</td></tr>
    <tr><td><code>LF-10</code></td><td>MPMC Ring Buffer</td><td>Vyukov's sequence number per slot</td></tr>
    <tr><td><code>LF-11</code></td><td>Fetch-and-Add Queues</td><td>Why modern queues avoid compare-and-swap loops</td></tr>
    <!-- Lock-Free Lists & Maps -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Lock-Free Lists & Maps</h3></td>
    <td><code>LO-12</code></td><td>Harris Linked List</td><td>Harris's mark in the lowest bit of a pointer</td></tr>
    <tr><td><code>LO-13</code></td><td>Concurrent Skip Lists</td><td>Why Java's sorted concurrent map isn't a tree</td></tr>
    <tr><td><code>LO-14</code></td><td>Split-Ordered Lists</td><td>Split-ordered lists in a few lines</td></tr>
    <!-- Safe Memory Reclamation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Safe Memory Reclamation</h3></td>
    <td><code>SM-15</code></td><td>Logical vs Physical Removal</td><td>Why removal and freeing are two events</td></tr>
    <tr><td><code>SM-16</code></td><td>Reclamation Scheme Selection</td><td>Tags, hazard pointers, epochs or a collector</td></tr>
    <tr><td><code>SM-17</code></td><td>Reclamation Stalls</td><td>How one sleeping reader holds back gigabytes of garbage</td></tr>
    <!-- Correctness -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Correctness</h3></td>
    <td><code>CO-18</code></td><td>Linearization Points</td><td>Linearization points of push, pop and an empty dequeue</td></tr>
    <tr><td><code>CO-19</code></td><td>Flawed Published Algorithms</td><td>Algorithms from papers that later turned out to be broken</td></tr>
    <tr><td><code>CO-20</code></td><td>Stress Tests & Linearizability Checkers</td><td>Model checkers, stress tests and history checkers</td></tr>
    <tr><td><code>CO-21</code></td><td>Ordering Annotations</td><td>Where each acquire and release goes in the queue</td></tr>
    <!-- Practical Use -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Practical Use</h3></td>
    <td><code>PU-22</code></td><td>Operation Composition</td><td>What a lock gave you between two calls</td></tr>
    <tr><td><code>PU-23</code></td><td>Concurrent size()</td><td>Counting what never stands still</td></tr>
    <tr><td><code>PU-24</code></td><td>Bounded vs Unbounded Queues</td><td>The question that matters more than locks</td></tr>
    <tr><td><code>PU-25</code></td><td>Lock-Free vs Mutex Benchmark</td><td>Measured with 1 to 10 threads</td></tr>
    <tr><td><code>PU-26</code></td><td>Proven Libraries</td><td>Which libraries to trust, and what review would need</td></tr>
    <!-- Production Queues -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Production Queues</h3></td>
    <td><code>PQ-27</code></td><td>Driver & io_uring Rings</td><td>How drivers and io_uring share two indices with the kernel</td></tr>
    <tr><td><code>PQ-28</code></td><td>LMAX Disruptor</td><td>One writer per variable, and the mechanical reasons</td></tr>
    <tr><td><code>PQ-29</code></td><td>Real-Time Audio Threads</td><td>Where a lock would be heard</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-30</code></td><td>Stack and Queue Lab</td><td>Both structures in C and Java with a stress test and timings</td></tr>
    <tr><td><code>RF-31</code></td><td>Structure Comparison Table</td><td>Progress, order, memory and source for each</td></tr>
    <tr><td><code>RF-32</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-33</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Pointer**: One word that decides what is in the structure
- [L1] **Node**: Filled before it is visible, freed long after it is gone
- [L2] **Step order**: Every pause leaves a legal state
- [L3] **Progress**: Someone, or everyone, always finishes
- [L4] **Structure**: Stack, queue, list, map
- [L5] **Proof**: The instant at which an operation happens
- [L6] **System**: Queues between network card, kernel and program

## Reference structures
A Treiber stack, a Michael-Scott queue and a ring of 1,024 slots, with 8 threads

## Running example
Two threads push 7 and 8 while a third pops, and one of them is paused in the middle
