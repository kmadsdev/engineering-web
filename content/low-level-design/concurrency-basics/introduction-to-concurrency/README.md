<!-- HP-05.69 | plan | M -->
# Introduction to Concurrency
`HP-05.69` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Concurrency Basics

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

One counter, two threads and a million increments are enough to show every problem of this chapter. The page goes from the three instructions behind count++ to a service that holds 10,000 requests in progress.

**Needs**: [Context Switching](../../../operating-systems-virtualization/processes-scheduling/context-switching/README.md). **Leads to**: [Concurrency vs Parallelism](../concurrency-vs-parallelism/README.md), [Race Conditions & Critical Sections](../race-conditions-critical-sections/README.md), [Processes vs Threads](../processes-vs-threads/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Overlapping Work -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Overlapping Work</h3></td>
    <td><code>OW-01</code></td><td>I/O Wait</td><td>A request that computes for 2 ms and waits for 48</td></tr>
    <tr><td><code>OW-02</code></td><td>In-Flight Requests</td><td>Little's law, from arrival rate and latency to threads</td></tr>
    <!-- Concurrency Bugs -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Concurrency Bugs</h3></td>
    <td><code>CB-03</code></td><td>Lost Updates</td><td>Why count++ is three steps and two increments become one</td></tr>
    <tr><td><code>CB-04</code></td><td>Interleaving Count</td><td>Why two threads of three steps already have twenty orders</td></tr>
    <tr><td><code>CB-05</code></td><td>Stale Reads in Loops</td><td>The loop that never sees stop = true, a bug without any interleaving</td></tr>
    <tr><td><code>CB-06</code></td><td>Heisenbugs</td><td>Why a debugger and a print statement hide the bug</td></tr>
    <!-- Safety Strategies -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Safety Strategies</h3></td>
    <td><code>SS-07</code></td><td>Locking, Confinement, Immutability & Messages</td><td>Every solution in this chapter is one of these</td></tr>
    <tr><td><code>SS-08</code></td><td>Counter Benchmark</td><td>Lock, atomic, one per thread and one owner, timed</td></tr>
    <tr><td><code>SS-09</code></td><td>Shared-State Invariants</td><td>Naming the invariant before choosing the tool</td></tr>
    <!-- Tool Selection -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Tool Selection</h3></td>
    <td><code>TS-10</code></td><td>Synchronization Tool Map</td><td>From a flag to a pipeline</td></tr>
    <tr><td><code>TS-11</code></td><td>Threads, Tasks, Events & Actors</td><td>What your language wants you to use</td></tr>
    <tr><td><code>TS-12</code></td><td>ThreadSanitizer</td><td>What ThreadSanitizer sees that you don't</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Counter Lab</td><td>The lost update in C, Java and Python, with real counts</td></tr>
    <tr><td><code>RF-14</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Instruction**: Load, add, store, with gaps between them
- [L1] **Thread**: A program counter, registers and a stack
- [L2] **Interleaving**: One order among more than anyone can test
- [L3] **Shared object**: The smallest thing that needs a rule
- [L4] **Service**: 10,000 requests, most of them waiting

## Reference program
A page-view counter, run by 1, 2 and 8 threads with 1 million increments each

## Running example
Two threads read 41, both write 42, and one page view is gone
