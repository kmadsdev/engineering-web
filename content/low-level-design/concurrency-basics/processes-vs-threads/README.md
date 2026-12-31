<!-- HP-05.71 | plan | M -->
# Processes vs Threads
`HP-05.71` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Concurrency Basics

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A thread shares everything with its siblings, a process almost nothing, and both choices have a price. The page goes from one flag in clone() to browsers that give every site its own process.

**Needs**: [Process Creation (fork, exec)](../../../operating-systems-virtualization/processes-scheduling/process-creation/README.md), [Context Switching](../../../operating-systems-virtualization/processes-scheduling/context-switching/README.md). **Leads to**: [Thread Lifecycle & States](../thread-lifecycle-states/README.md), [Virtual Threads & Coroutines](../../execution-models/virtual-threads-coroutines/README.md), [Inter-Process Communication](../../../operating-systems-virtualization/processes-scheduling/inter-process-communication/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Shared Resources -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Shared Resources</h3></td>
    <td><code>SR-01</code></td><td>Per-Process & Per-Thread State</td><td>Memory, files, signals, stack, registers</td></tr>
    <tr><td><code>SR-02</code></td><td>clone() Flags</td><td>How Linux builds both from the same call</td></tr>
    <tr><td><code>SR-03</code></td><td>Copy-on-Write Memory Sharing</td><td>200 MB once or 64 times, and what copy-on-write saves</td></tr>
    <!-- Creation & Communication Cost -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Creation & Communication Cost</h3></td>
    <td><code>CC-04</code></td><td>Creation Time</td><td>Thread, fork and fork plus exec, measured</td></tr>
    <tr><td><code>CC-05</code></td><td>Data Transfer Between Workers</td><td>Pointer, pipe, socket and shared memory</td></tr>
    <tr><td><code>CC-06</code></td><td>Thread & Process Limits</td><td>Stacks, kernel memory and the limits set by the system</td></tr>
    <!-- Fault Isolation -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Fault Isolation</h3></td>
    <td><code>FI-07</code></td><td>Crash Blast Radius</td><td>One corrupt image and a segfault that takes 63 innocent requests along</td></tr>
    <tr><td><code>FI-08</code></td><td>Thread Termination</td><td>Why no language offers it any more</td></tr>
    <tr><td><code>FI-09</code></td><td>fork in Multithreaded Programs</td><td>How the child inherits a lock that nobody holds</td></tr>
    <tr><td><code>FI-10</code></td><td>Amazon Kinesis Outage 2020</td><td>How new servers exhausted a thread limit on all old ones</td></tr>
    <!-- Real Architectures -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Real Architectures</h3></td>
    <td><code>RA-11</code></td><td>PostgreSQL Processes & MySQL Threads</td><td>Two databases and 1,000 connections</td></tr>
    <tr><td><code>RA-12</code></td><td>Chrome Site Isolation</td><td>What the memory buys after Spectre</td></tr>
    <tr><td><code>RA-13</code></td><td>Python multiprocessing</td><td>Why processes were the only way to use 8 cores</td></tr>
    <tr><td><code>RA-14</code></td><td>Prefork Servers</td><td>How far to go before another machine is the better process</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Creation and Hand-Over Lab</td><td>Programs in C and Python with their timings</td></tr>
    <tr><td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Page table**: Shared by threads, separate for processes
- [L1] **Creation**: One system call with other flags
- [L2] **Switch**: With or without a change of address space
- [L3] **Crash**: One request or all of them
- [L4] **Security**: A border that the hardware enforces
- [L5] **Service**: Memory, restarts and deploys of 64 workers

## Reference server
An image server with 64 workers, once as threads and once as processes, 200 MB of shared tables

## Running example
One corrupt image crashes a worker, and we count who is affected
