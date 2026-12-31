<!-- HP-05.88 | plan | S -->
# Try-Lock & Timed Locking
`HP-05.88` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Synchronization Primitives

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A lock that may say no turns an endless wait into a decision. The page goes from a single failed compare-and-swap to requests that would rather fail in 50 ms than hang for ever.

**Needs**: [Mutex (Mutual Exclusion)](../mutex/README.md). **Leads to**: [Deadlock](../../concurrency-challenges/deadlock/README.md), [Livelock](../../concurrency-challenges/livelock/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Non-Blocking Acquisition -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Non-Blocking Acquisition</h3></td>
    <td><code>NB-01</code></td><td>tryLock Semantics</td><td>What try costs and what it doesn't promise</td></tr>
    <tr><td><code>NB-02</code></td><td>Single Refresher</td><td>How one thread refreshes while 199 serve the old value</td></tr>
    <tr><td><code>NB-03</code></td><td>Try-and-Back-Off Locking</td><td>How to back out of a transfer and start again</td></tr>
    <!-- Lock Timeouts -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Lock Timeouts</h3></td>
    <td><code>LT-04</code></td><td>Waiter Cancellation</td><td>Why giving up is harder to build than waiting</td></tr>
    <tr><td><code>LT-05</code></td><td>Deadline Budget</td><td>50 ms per lock or per request, and how four waits miss a deadline</td></tr>
    <tr><td><code>LT-06</code></td><td>Masked Deadlocks</td><td>An error at 3 a.m. instead of a hang</td></tr>
    <tr><td><code>LT-07</code></td><td>tryLock & Fair Locks</td><td>How it overtakes threads in a fair lock</td></tr>
    <!-- Try-Lock Pitfalls -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Try-Lock Pitfalls</h3></td>
    <td><code>TL-08</code></td><td>Unowned Unlock</td><td>The finally block one line too high</td></tr>
    <tr><td><code>TL-09</code></td><td>Synchronized Retries</td><td>Where giving up turns into a livelock</td></tr>
    <tr><td><code>TL-10</code></td><td>PostgreSQL lock_timeout</td><td>The setting that keeps a migration from stopping a site</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-11</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-12</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **One attempt**: Swap once, report the answer
- [L1] **Timer**: A sleep with an end
- [L2] **Plan B**: Old value, other work or an error
- [L3] **Retry**: Back off, release and try again
- [L4] **Request**: A deadline that covers all its locks

## Reference operation
A cache refresh that only one of 200 threads should do, and a transfer over two locks

## Running example
199 threads find the refresh taken and serve the old value
