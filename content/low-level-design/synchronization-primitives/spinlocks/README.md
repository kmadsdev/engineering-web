<!-- HP-05.91 | plan | M -->
# Spinlocks
`HP-05.91` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Synchronization Primitives

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A spinlock burns time so that nobody has to be woken. The page goes from one exchange in a loop to queues of waiters in the Linux kernel that let 100 cores wait without fighting.

**Needs**: [Compare-and-Swap (CAS)](../compare-and-swap/README.md), [Cache Coherence (MESI)](../../../hardware-silicon/memory-hierarchy/cache-coherence/README.md). **Leads to**: [Lock Contention](../../concurrency-challenges/lock-contention/README.md), [Priority Inversion](../../concurrency-challenges/priority-inversion/README.md), [Mutex (Mutual Exclusion)](../mutex/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Spinlock Algorithms -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Spinlock Algorithms</h3></td>
    <td><code>SA-01</code></td><td>Test-and-Set Lock</td><td>How the waiters slow the owner down</td></tr>
    <tr><td><code>SA-02</code></td><td>Test-and-Test-and-Set Lock</td><td>Reading a shared copy until it changes</td></tr>
    <tr><td><code>SA-03</code></td><td>Ticket Lock</td><td>Why taking a number is fair, but everyone watches the same display</td></tr>
    <tr><td><code>SA-04</code></td><td>MCS Lock & qspinlock</td><td>How MCS queues and Linux's 4-byte version work</td></tr>
    <!-- Wait Hints -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Wait Hints</h3></td>
    <td><code>WH-05</code></td><td>pause, yield & isb</td><td>What the instruction tells the core</td></tr>
    <tr><td><code>WH-06</code></td><td>WFE & MWAIT</td><td>WFE and MWAIT, a wait that costs almost nothing</td></tr>
    <!-- Suitable Contexts -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Suitable Contexts</h3></td>
    <td><code>SC-07</code></td><td>Spin vs Sleep Break-Even</td><td>40 ns of waiting against two context switches, computed</td></tr>
    <tr><td><code>SC-08</code></td><td>Interrupt-Disabling Spinlocks</td><td>Why a kernel spinlock must also silence its own core</td></tr>
    <!-- Spinlock Failure Modes -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Spinlock Failure Modes</h3></td>
    <td><code>SF-09</code></td><td>Lock Holder Preemption</td><td>Seven cores spin for a time slice of milliseconds</td></tr>
    <tr><td><code>SF-10</code></td><td>Spinlocks in User Space</td><td>Why Torvalds told game developers not to</td></tr>
    <tr><td><code>SF-11</code></td><td>Paravirtual Spinlocks</td><td>What hypervisors do about lock holders that aren't running</td></tr>
    <tr><td><code>SF-12</code></td><td>Heterogeneous Cores</td><td>How efficiency cores make a fair lock slow</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Spin Lab</td><td>Four locks with 1 to 10 threads on an M1, measured in C</td></tr>
    <tr><td><code>RF-14</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Exchange**: Write 1, look at what was there
- [L1] **Cache line**: Pulled around by everyone who waits
- [L2] **Queue**: Each waiter watches its own word
- [L3] **Kernel**: Where sleeping isn't allowed
- [L4] **Virtual machine**: The owner may not be running at all

## Reference lock
Four versions of one lock, swap, test first, ticket and MCS, on 8 fast cores

## Running example
Eight cores want a list for 40 ns each
