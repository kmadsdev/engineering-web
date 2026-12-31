<!-- HP-05.80 | plan | M -->
# Fork-Join & Work Stealing
`HP-05.80` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Execution Models

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Each worker keeps its own pile of tasks and steals from others when it runs dry. The page goes from the two ends of a deque to the schedulers behind Java streams, Rust's rayon and Go.

**Needs**: [Concurrency vs Parallelism](../../concurrency-basics/concurrency-vs-parallelism/README.md), [Compare-and-Swap (CAS)](../../synchronization-primitives/compare-and-swap/README.md). **Leads to**: [Thread Pool Pattern](../../concurrency-patterns/thread-pool-pattern/README.md), [Multi-Threaded Merge Sort](../../concurrency-problems/multi-threaded-merge-sort/README.md), [User-Space Schedulers (Go, Tokio)](../../../languages-compilers/language-runtimes/user-space-schedulers/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Task Decomposition -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Task Decomposition</h3></td>
    <td><code>TD-01</code></td><td>Static Partitioning</td><td>Why eight equal parts leave 7 workers idle</td></tr>
    <tr><td><code>TD-02</code></td><td>Work & Span</td><td>The two numbers that bound every schedule</td></tr>
    <tr><td><code>TD-03</code></td><td>Sequential Cutoff</td><td>Computing the cutoff from the cost of a task</td></tr>
    <!-- Stealing Mechanics -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Stealing Mechanics</h3></td>
    <td><code>SM-04</code></td><td>Chase-Lev Deque</td><td>Why the owner is cheap and only the last item is contested</td></tr>
    <tr><td><code>SM-05</code></td><td>FIFO Stealing</td><td>Why the far end holds the largest piece</td></tr>
    <tr><td><code>SM-06</code></td><td>Victim Selection</td><td>Random victims, and how often stealing really happens</td></tr>
    <tr><td><code>SM-07</code></td><td>Shared Queue Baseline</td><td>What the same job costs with a single shared list</td></tr>
    <!-- Join Handling -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Join Handling</h3></td>
    <td><code>JH-08</code></td><td>Helping Joins</td><td>How a worker helps with other tasks instead</td></tr>
    <tr><td><code>JH-09</code></td><td>Depth-First Execution</td><td>Why breadth first creates 100 million tasks</td></tr>
    <!-- Work-Stealing Pitfalls -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Work-Stealing Pitfalls</h3></td>
    <td><code>WS-10</code></td><td>Blocking in the Common Pool</td><td>How one stream stops all others in the JVM</td></tr>
    <tr><td><code>WS-11</code></td><td>Parallel Stream Overhead</td><td>Size, splitting, boxing and memory bandwidth</td></tr>
    <tr><td><code>WS-12</code></td><td>Cache Migration</td><td>Why a stolen task starts cold, and what NUMA adds</td></tr>
    <!-- Libraries & Theory -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Libraries & Theory</h3></td>
    <td><code>LT-13</code></td><td>Blumofe-Leiserson Bound</td><td>Expected time of work over P plus span, proved for Cilk</td></tr>
    <tr><td><code>LT-14</code></td><td>rayon, TBB & ForkJoinPool</td><td>Three libraries with one idea and other defaults</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Stealing Lab</td><td>Fixed cuts against ForkJoinPool on the skewed job, in Java</td></tr>
    <tr><td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Deque end**: The owner pushes and pops without an atomic operation, most of the time
- [L1] **Task**: A few hundred nanoseconds of work, not less
- [L2] **Worker**: Newest first from its own pile, oldest first from others
- [L3] **Graph**: Work, span and the best possible speed
- [L4] **Library**: One pool that a whole process shares

## Reference job
Summing a function over 100 million numbers on 8 workers, where 1 % of them take 100 times longer

## Running example
Worker 3 finishes early and steals half of worker 5's range
