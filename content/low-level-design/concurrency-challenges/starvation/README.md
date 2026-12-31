<!-- HP-05.96 | plan | S -->
# Starvation
`HP-05.96` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Concurrency Challenges

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Averages hide the one who never gets a turn. The page goes from a cache line that favors the nearest core to small tenants behind a large one.

**Needs**: [Mutex (Mutual Exclusion)](../../synchronization-primitives/mutex/README.md). **Leads to**: [Priority Inversion](../priority-inversion/README.md), [Reader-Writer Pattern](../../concurrency-patterns/reader-writer-pattern/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Lock Fairness -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Lock Fairness</h3></td>
    <td><code>LF-01</code></td><td>Barging Advantage</td><td>Why the running thread beats the sleeper to the lock</td></tr>
    <tr><td><code>LF-02</code></td><td>Fair Lock Throughput</td><td>Throughput with and without a queue, measured</td></tr>
    <tr><td><code>LF-03</code></td><td>Bounded Unfairness</td><td>Hand over after 1 ms, or once in a while</td></tr>
    <!-- Starvation Cases -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Starvation Cases</h3></td>
    <td><code>SC-04</code></td><td>Writer Starvation</td><td>How preference decides who starves</td></tr>
    <tr><td><code>SC-05</code></td><td>Head-of-Line Blocking</td><td>What a pool of 8 does with 8 reports</td></tr>
    <tr><td><code>SC-06</code></td><td>Priority Aging</td><td>Aging and minimum shares</td></tr>
    <tr><td><code>SC-07</code></td><td>Background Task Starvation</td><td>Background work that must not be last</td></tr>
    <!-- Starvation Metrics -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Starvation Metrics</h3></td>
    <td><code>SM-08</code></td><td>Maximum Wait Time</td><td>Which number shows a starving thread</td></tr>
    <tr><td><code>SM-09</code></td><td>Noisy Neighbors</td><td>A queue per customer instead of one for all</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>Fairness Lab</td><td>Turns per thread under fair and unfair locks in Java</td></tr>
    <tr><td><code>RF-11</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Cache line**: The core that just had it, has it first
- [L1] **Lock**: Newcomers that overtake sleepers
- [L2] **Scheduler**: High priorities that never pause
- [L3] **Pool**: Long tasks in front of short ones
- [L4] **Tenants**: One customer who fills every queue

## Reference lock
An unfair mutex with 8 threads, of which one holds it 10 times longer and returns at once

## Running example
Thread 8 comes back so fast that threads 1 to 7 hardly get a turn
