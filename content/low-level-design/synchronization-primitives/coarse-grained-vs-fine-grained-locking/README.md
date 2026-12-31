<!-- HP-05.86 | plan | S -->
# Coarse-Grained vs Fine-Grained Locking
`HP-05.86` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Synchronization Primitives

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

One lock is easy to reason about, a thousand locks are fast until two of them are needed at once. The page goes from a lock per list node to kernels that spent ten years removing one big lock.

**Needs**: [Mutex (Mutual Exclusion)](../mutex/README.md). **Leads to**: [Lock Contention](../../concurrency-challenges/lock-contention/README.md), [Deadlock](../../concurrency-challenges/deadlock/README.md), [Design a Concurrent HashMap](../../concurrency-problems/design-a-concurrent-hashmap/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Coarse-Grained Locking -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Coarse-Grained Locking</h3></td>
    <td><code>CG-01</code></td><td>Lock Utilization</td><td>Share of time in the lock times threads</td></tr>
    <tr><td><code>CG-02</code></td><td>Whole-Structure Atomicity</td><td>Audits, resizes and invariants across accounts</td></tr>
    <!-- Fine-Grained Locking -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Fine-Grained Locking</h3></td>
    <td><code>FG-03</code></td><td>Lock Striping</td><td>How likely two of 8 threads meet on 64 stripes, computed</td></tr>
    <tr><td><code>FG-04</code></td><td>Two-Lock Transfers</td><td>Order by account number, and why</td></tr>
    <tr><td><code>FG-05</code></td><td>Consistent Audits</td><td>How to sum 10,000 accounts that keep moving</td></tr>
    <tr><td><code>FG-06</code></td><td>Hand-over-Hand Locking</td><td>Walking a list with two locks at a time</td></tr>
    <tr><td><code>FG-07</code></td><td>False Sharing Between Locks</td><td>Neighbors in one cache line undo the gain</td></tr>
    <!-- Lock Refactoring -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Lock Refactoring</h3></td>
    <td><code>LR-08</code></td><td>Big Kernel Lock Removal</td><td>How Linux did it in ten years without stopping</td></tr>
    <tr><td><code>LR-09</code></td><td>Lock Splitting Order</td><td>Measure, shorten, then split</td></tr>
    <tr><td><code>LR-10</code></td><td>Database Lock Granularity</td><td>Intention locks and escalation in one line each</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-11</code></td><td>Stripe Lab</td><td>1, 64 and 10,000 locks with 1 to 8 threads, measured</td></tr>
    <tr><td><code>RF-12</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Node**: A lock beside a 16-byte item
- [L1] **Stripe**: 64 locks for 10,000 items
- [L2] **Structure**: One lock around everything
- [L3] **Operation**: The transfer that needs two, the audit that needs all
- [L4] **Kernel**: The Big Kernel Lock and its long end

## Reference structure
A bank with 10,000 accounts under 1, 64 or 10,000 locks, and 8 threads

## Running example
A transfer from account 17 to 9,004 while an audit sums all accounts
