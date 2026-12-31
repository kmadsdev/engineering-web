<!-- HP-04.13 | plan | M -->
# Queues & Deques
`HP-04.13` [Data Structures & Algorithms](../../README.md) › Data Structures › Linear Structures

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A queue holds work that arrived before someone could do it. The page goes from two indexes in an array to the queues inside browsers, thread pools and network cards, and to the question every one of them must answer when it's full.

**Needs**: [Arrays & Dynamic Arrays](../arrays-dynamic-arrays/README.md). **Leads to**: [Ring Buffers](../ring-buffers/README.md), [Breadth-First Search (BFS)](../../graph-algorithms/breadth-first-search/README.md), [Sliding Window](../../coding-patterns/sliding-window/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Queue Layouts -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Queue Layouts</h3></td>
    <td><code>QL-01</code></td><td>Quadratic Dequeue</td><td>Shifting an array on every removal makes a drain of n items quadratic</td></tr>
    <tr><td><code>QL-02</code></td><td>Circular Array Queue</td><td>Head and tail chase each other, and what growing does to a wrapped queue</td></tr>
    <tr><td><code>QL-03</code></td><td>Block Maps</td><td>std::deque, 512-byte blocks and why addresses stay valid</td></tr>
    <tr><td><code>QL-04</code></td><td>Linked Blocks</td><td>How CPython's deque stores 64 pointers per block</td></tr>
    <!-- Deque Operations -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Deque Operations</h3></td>
    <td><code>DO-05</code></td><td>Work-Stealing Deques</td><td>The owner at one end, the thief at the other</td></tr>
    <tr><td><code>DO-06</code></td><td>Front Insertion</td><td>Retried and urgent work goes to the front, and how that can loop forever</td></tr>
    <tr><td><code>DO-07</code></td><td>Bounded History</td><td>Push at the front, forget at the back</td></tr>
    <!-- Queue Overflow -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Queue Overflow</h3></td>
    <td><code>QO-08</code></td><td>Backpressure</td><td>Three answers to a full queue, and who feels each one</td></tr>
    <tr><td><code>QO-09</code></td><td>Drop Policies</td><td>A video call drops the oldest, a payment refuses the newest</td></tr>
    <tr><td><code>QO-10</code></td><td>Unbounded Queues</td><td>Work that arrives 1 % faster than it's done, computed for a day</td></tr>
    <!-- Queue Scheduling -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Queue Scheduling</h3></td>
    <td><code>QS-11</code></td><td>Shared vs Per-Worker Queues</td><td>The supermarket against the bank, with waiting times</td></tr>
    <tr><td><code>QS-12</code></td><td>Head-of-Line Blocking</td><td>One slow item in front of a thousand fast ones</td></tr>
    <tr><td><code>QS-13</code></td><td>Starvation & Aging</td><td>Why schedulers let old work age upwards</td></tr>
    <!-- Event Loops & Batching -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Event Loops & Batching</h3></td>
    <td><code>EL-14</code></td><td>Microtasks & Macrotasks</td><td>The event loop's queues, and the page that froze</td></tr>
    <tr><td><code>EL-15</code></td><td>Batch Draining</td><td>Taking 64 at a time saves 63 wake-ups</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>Deque Implementations</td><td>Block size, growth rule and iterator guarantees</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Index**: Head and tail, both only move forward
- [L1] **Block**: 512 bytes of neighbors in a chunked deque
- [L2] **Queue**: First in, first out
- [L3] **Deque**: Both ends open, for stealing and for windows
- [L4] **Scheduler**: One queue per worker or one for all
- [L5] **Service**: Arrival rate against service rate

## Reference queue
A deque of 8-byte task pointers with 1024 slots, fed at 1 million tasks per second

## Running example
Seven print jobs arrive, two leave early and one jumps the line
