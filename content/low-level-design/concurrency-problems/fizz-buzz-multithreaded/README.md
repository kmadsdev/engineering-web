<!-- HP-05.146 | plan | S -->
# Fizz Buzz Multithreaded
`HP-05.146` [Low-Level Design](../../README.md) › LLD Practice Problems › Concurrency Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Four threads each watch for their kind of number, and only one of them may move the counter. The page goes from a predicate per thread to the question of why anybody would do this with four threads.

**Needs**: [Condition Variables](../../synchronization-primitives/condition-variables/README.md). **Leads to**: [Building H2O Molecule](../building-h2o-molecule/README.md), [Actor Model](../../execution-models/actor-model/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Predicates -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Predicates</h3></td>
    <td><code>PR-01</code></td><td>Disjoint Conditions</td><td>Why exactly one of four predicates is true for each number</td></tr>
    <tr><td><code>PR-02</code></td><td>Shared Exit Condition</td><td>How four threads learn that 15 was the last</td></tr>
    <!-- Solutions -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Solutions</h3></td>
    <td><code>SO-03</code></td><td>Broadcast Loop</td><td>One lock, one condition and 3 useless wake-ups per number</td></tr>
    <tr><td><code>SO-04</code></td><td>Dispatcher with Semaphores</td><td>The number thread that wakes the right one</td></tr>
    <tr><td><code>SO-05</code></td><td>Cyclic Barrier</td><td>All four meet at each number</td></tr>
    <tr><td><code>SO-06</code></td><td>Single-Threaded Version</td><td>The honest baseline, measured against the others</td></tr>
    <!-- Faults -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Faults</h3></td>
    <td><code>FA-07</code></td><td>Missed Final Wake-Up</td><td>Three threads that sleep for ever after 15</td></tr>
    <tr><td><code>FA-08</code></td><td>Check Outside the Lock</td><td>A counter that moved between question and print</td></tr>
    <!-- Cost -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Cost</h3></td>
    <td><code>CO-09</code></td><td>Wake-Ups per Number</td><td>Counted for the three solutions</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>Complete Solutions</td><td>Java and Python, with output and counts</td></tr>
    <tr><td><code>RF-11</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Counter**: One number under one lock
- [L1] **Predicate**: Each thread's own question
- [L2] **Broadcast**: Everyone looks, one acts
- [L3] **Dispatcher**: One thread that knows who is next

## Reference run
n = 15, threads fizz, buzz, fizzbuzz and number

## Running example
The counter is 15, three threads wake up, and one of them may print
