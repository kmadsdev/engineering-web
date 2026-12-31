<!-- HP-05.104 | plan | M -->
# Reactor & Proactor
`HP-05.104` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Concurrency Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A reactor is told that it can read, a proactor is told that the data is already there. The page goes from one ready socket to the structure of nginx, Netty and io_uring servers.

**Needs**: [Event Loop](../../execution-models/event-loop/README.md), [I/O Multiplexing (select, epoll, kqueue)](../../../operating-systems-virtualization/input-output/io-multiplexing/README.md). **Leads to**: [Asynchronous I/O (io_uring)](../../../operating-systems-virtualization/input-output/asynchronous-io/README.md), [Thread Pool Pattern](../thread-pool-pattern/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Readiness vs Completion -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Readiness vs Completion</h3></td>
    <td><code>RV-01</code></td><td>Event Sequence</td><td>The same echo as two sequences of calls</td></tr>
    <tr><td><code>RV-02</code></td><td>Idle Connection Buffers</td><td>What a proactor must reserve for 10,000 connections, and how it avoids it</td></tr>
    <tr><td><code>RV-03</code></td><td>System Calls per Message</td><td>Counted for both</td></tr>
    <!-- Reactor Components -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Reactor Components</h3></td>
    <td><code>RC-04</code></td><td>Handler Table</td><td>The table in the middle</td></tr>
    <tr><td><code>RC-05</code></td><td>Partial Reads</td><td>Why each connection needs a small state machine</td></tr>
    <tr><td><code>RC-06</code></td><td>Edge- vs Level-Triggered Events</td><td>The read loop that must go on until it's empty</td></tr>
    <tr><td><code>RC-07</code></td><td>Stale Events</td><td>The event for a handler that no longer exists</td></tr>
    <tr><td><code>RC-08</code></td><td>Output Buffers & Slow Peers</td><td>Output buffers that grow</td></tr>
    <!-- Proactor Components -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Proactor Components</h3></td>
    <td><code>PC-09</code></td><td>Buffer Ownership & Cancellation</td><td>Canceling an operation the kernel still works on</td></tr>
    <tr><td><code>PC-10</code></td><td>Completion Order</td><td>Two reads on one socket</td></tr>
    <tr><td><code>PC-11</code></td><td>I/O Completion Ports & io_uring</td><td>Why Linux came to completions 25 years after Windows</td></tr>
    <!-- Multi-Reactor Servers -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Multi-Reactor Servers</h3></td>
    <td><code>MR-12</code></td><td>Acceptor & Worker Groups</td><td>One loop accepts, eight serve, as in Netty</td></tr>
    <tr><td><code>MR-13</code></td><td>Connection Affinity</td><td>Why handlers need no locks</td></tr>
    <tr><td><code>MR-14</code></td><td>Handler Offloading</td><td>Where to send the work, and how the answer comes back</td></tr>
    <!-- Abstraction Layers -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Abstraction Layers</h3></td>
    <td><code>AL-15</code></td><td>libuv & Asio</td><td>What libuv and Asio had to bend</td></tr>
    <tr><td><code>AL-16</code></td><td>Blocking APIs on a Reactor</td><td>How Go and Java's virtual threads hide a reactor</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-17</code></td><td>Echo Lab</td><td>A reactor in 70 lines of Python on kqueue</td></tr>
    <tr><td><code>RF-18</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-19</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Buffer**: Handed over after or before the data arrives
- [L1] **Event**: "Ready" or "done"
- [L2] **Handler**: State kept between two events
- [L3] **Dispatcher**: From event to handler
- [L4] **Server**: One acceptor, several loops
- [L5] **Fleet**: Libraries that hide the difference between systems

## Reference server
An echo server with 10,000 connections and messages of 200 bytes, written both ways

## Running example
One message of 200 bytes that arrives in two packets
