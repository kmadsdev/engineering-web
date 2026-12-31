<!-- HP-05.144 | plan | S -->
# Print FooBar Alternately
`HP-05.144` [Low-Level Design](../../README.md) › LLD Practice Problems › Concurrency Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Two threads must print foo and bar in strict alternation, which is the smallest hand-over there is. The page goes from one shared bit to the price of waking a sleeping thread 2 million times.

**Needs**: [Semaphores](../../synchronization-primitives/semaphores/README.md), [Signaling Pattern](../../concurrency-patterns/signaling-pattern/README.md). **Leads to**: [Print Zero Even Odd](../print-zero-even-odd/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Turn Taking -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Turn Taking</h3></td>
    <td><code>TT-01</code></td><td>Turn Variable</td><td>The one fact that every solution contains</td></tr>
    <tr><td><code>TT-02</code></td><td>Mutex Alone</td><td>Why a lock gives exclusion and not alternation</td></tr>
    <tr><td><code>TT-03</code></td><td>Lost Turn</td><td>The order of events that makes a wrong solution hang</td></tr>
    <!-- Solutions -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Solutions</h3></td>
    <td><code>SO-04</code></td><td>Semaphore Pair</td><td>Start values 1 and 0, and why they're the whole proof</td></tr>
    <tr><td><code>SO-05</code></td><td>Condition Variable</td><td>One condition, a loop and the turn</td></tr>
    <tr><td><code>SO-06</code></td><td>Atomic Spin</td><td>Fast on two cores, terrible on one</td></tr>
    <tr><td><code>SO-07</code></td><td>Direct Hand-Off</td><td>SynchronousQueue and park with unpark</td></tr>
    <!-- Cost -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Cost</h3></td>
    <td><code>CO-08</code></td><td>Wake-Up Latency</td><td>Microseconds per round for each solution, measured</td></tr>
    <tr><td><code>CO-09</code></td><td>Strict Alternation</td><td>Why this pattern makes two threads slower than one</td></tr>
    <!-- Correctness -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Correctness</h3></td>
    <td><code>CR-10</code></td><td>Order Checking</td><td>Testing 2 million outputs without printing them</td></tr>
    <tr><td><code>CR-11</code></td><td>More Than Two Threads</td><td>Foo, bar, baz and a ring of semaphores</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-12</code></td><td>Complete Solutions</td><td>Java, C and Python, with timings</td></tr>
    <tr><td><code>RF-13</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Turn bit**: Whose turn it is
- [L1] **Hand-over**: One thread wakes the other
- [L2] **Program**: 2 million switches
- [L3] **Real use**: Ping and pong between two sides

## Reference run
Two threads, 1 million rounds each, output foobarfoobar...

## Running example
Thread B arrives first and must not print
