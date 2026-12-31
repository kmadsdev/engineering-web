<!-- HP-05.84 | plan | S -->
# Semaphores
`HP-05.84` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Synchronization Primitives

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A semaphore is a counter that can't go below zero, and a wait for those who come too late. The page goes from one atomic decrement to the limit that keeps a service from flooding its database.

**Needs**: [Compare-and-Swap (CAS)](../compare-and-swap/README.md). **Leads to**: [Object Pool](../../creational-patterns/object-pool/README.md), [Signaling Pattern](../../concurrency-patterns/signaling-pattern/README.md), [Producer-Consumer Pattern](../../concurrency-patterns/producer-consumer-pattern/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Semaphore Semantics -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Semaphore Semantics</h3></td>
    <td><code>SS-01</code></td><td>P & V Operations</td><td>Decrement, sleep and wake step by step</td></tr>
    <tr><td><code>SS-02</code></td><td>Stored Signals</td><td>Why a post before any wait isn't lost, unlike with a condition variable</td></tr>
    <tr><td><code>SS-03</code></td><td>Semaphore vs Mutex</td><td>Permits have no owner, and what a semaphore of 1 breaks</td></tr>
    <!-- Permit Count -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Permit Count</h3></td>
    <td><code>PC-04</code></td><td>Throughput Limit</td><td>Why 20 permits at 100 ms allow 200 requests per second</td></tr>
    <tr><td><code>PC-05</code></td><td>Acquire Timeouts</td><td>What a caller should see at request 21</td></tr>
    <tr><td><code>PC-06</code></td><td>Weighted Permits</td><td>One large upload that counts as ten</td></tr>
    <!-- Permit Bugs -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Permit Bugs</h3></td>
    <td><code>PB-07</code></td><td>Permit Leaks</td><td>How 20 become 19 and then 0</td></tr>
    <tr><td><code>PB-08</code></td><td>Double Release</td><td>How a limit of 20 becomes 21</td></tr>
    <tr><td><code>PB-09</code></td><td>Multi-Permit Deadlock</td><td>Deadlock with a counter</td></tr>
    <!-- Related Limits -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Related Limits</h3></td>
    <td><code>RL-10</code></td><td>Semaphores vs Rate Limiters</td><td>At once against per second</td></tr>
    <tr><td><code>RL-11</code></td><td>POSIX Named Semaphores</td><td>Semaphores between processes, and what a crash leaves behind</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-12</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-13</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Counter**: Decrement if above zero, in one atomic step
- [L1] **Queue**: Those who found zero
- [L2] **Permit**: Has no owner and can be returned by anyone
- [L3] **Service**: A bulkhead in front of each partner
- [L4] **History**: Dijkstra's P and V in 1965

## Reference limit
20 permits in front of a payment partner that answers in 100 ms

## Running example
Request 21 arrives, waits 15 ms and gets the permit of request 4
