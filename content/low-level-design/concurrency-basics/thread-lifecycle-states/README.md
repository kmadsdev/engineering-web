<!-- HP-05.72 | plan | S -->
# Thread Lifecycle & States
`HP-05.72` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Concurrency Basics

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Most of a thread's life is waiting, and its state tells you for what. The page goes from the first stack page to reading a dump of 400 threads during an outage.

**Needs**: [Processes vs Threads](../processes-vs-threads/README.md). **Leads to**: [Thread Pool Pattern](../../concurrency-patterns/thread-pool-pattern/README.md), [Structured Concurrency](../../execution-models/structured-concurrency/README.md), [Lock Contention](../../concurrency-challenges/lock-contention/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Creation & Completion -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Creation & Completion</h3></td>
    <td><code>CC-01</code></td><td>Thread Start</td><td>Stack, kernel task and the first instruction</td></tr>
    <tr><td><code>CC-02</code></td><td>Java Thread States</td><td>Which kernel state hides behind each one</td></tr>
    <tr><td><code>CC-03</code></td><td>RUNNABLE State</td><td>Why a thread in a socket read looks busy</td></tr>
    <tr><td><code>CC-04</code></td><td>Joinable & Detached Threads</td><td>What a finished thread still occupies</td></tr>
    <!-- Thread Termination -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Thread Termination</h3></td>
    <td><code>TT-05</code></td><td>Thread.stop</td><td>What a thread killed inside a critical section leaves behind</td></tr>
    <tr><td><code>TT-06</code></td><td>Interruption</td><td>The flag, the exception and the line that swallows both</td></tr>
    <tr><td><code>TT-07</code></td><td>Graceful Shutdown</td><td>Draining 400 threads before SIGKILL</td></tr>
    <!-- Thread Dumps -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Thread Dumps</h3></td>
    <td><code>TD-08</code></td><td>Lock Owner Analysis</td><td>How to find who holds the lock that twelve threads want</td></tr>
    <tr><td><code>TD-09</code></td><td>Uninterruptible Sleep (State D)</td><td>A thread that not even kill -9 removes</td></tr>
    <tr><td><code>TD-10</code></td><td>Uncaught Exceptions</td><td>Threads that die without telling anyone</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-11</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-12</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Stack**: A reserved range, touched page by page
- [L1] **Kernel state**: Running, sleeping or uninterruptible
- [L2] **Language state**: Six states in Java that map onto the kernel's
- [L3] **Dump**: One line per thread that explains an outage
- [L4] **Shutdown**: 400 threads that must end within 30 s

## Reference process
A Java service with 400 threads, of which 380 wait, 12 are blocked and 8 run

## Running example
Thread http-17, from start() to join(), with one interrupt on the way
