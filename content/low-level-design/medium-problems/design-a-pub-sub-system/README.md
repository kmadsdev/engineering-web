<!-- HP-05.119 | plan | M -->
# Design a Pub/Sub System
`HP-05.119` [Low-Level Design](../../README.md) › LLD Practice Problems › Medium Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Publishing must be fast, delivery must be safe, and one of the subscribers is always slow. The page goes from one append to a list to the point where a program should hand over to a real broker.

**Needs**: [Observer](../../behavioral-patterns/observer/README.md), [Producer-Consumer Pattern](../../concurrency-patterns/producer-consumer-pattern/README.md). **Leads to**: [Design a Thread-Safe Blocking Queue](../../concurrency-problems/design-a-thread-safe-blocking-queue/README.md), [Reactive Streams](../../execution-models/reactive-streams/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Message Fan-Out -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Message Fan-Out</h3></td>
    <td><code>MF-01</code></td><td>Subscriber Queues vs Shared Log</td><td>8 copies or 8 cursors</td></tr>
    <tr><td><code>MF-02</code></td><td>Slow Subscribers</td><td>Wait for it, skip it or cut it off</td></tr>
    <tr><td><code>MF-03</code></td><td>Subscription Start Position</td><td>Which message is the first you get</td></tr>
    <tr><td><code>MF-04</code></td><td>Publish Order</td><td>Per topic, per key or not at all</td></tr>
    <!-- Delivery Semantics -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Delivery Semantics</h3></td>
    <td><code>DS-05</code></td><td>At-Most-Once & At-Least-Once Delivery</td><td>What an acknowledgement adds, and what it costs</td></tr>
    <tr><td><code>DS-06</code></td><td>Handler Threading</td><td>Publisher's, one per subscriber or a pool</td></tr>
    <tr><td><code>DS-07</code></td><td>Handler Failures</td><td>Retry, park the message, go on</td></tr>
    <tr><td><code>DS-08</code></td><td>Topic Wildcards</td><td>Matching patterns against 50 topics</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-09</code></td><td>Event Bus in Java & Python</td><td>Log, cursors and a stuck subscriber</td></tr>
    <tr><td><code>IM-10</code></td><td>Loss & Order Tests</td><td>Nothing lost, nothing out of order, with 8 threads</td></tr>
    <!-- Codebase Impact -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Codebase Impact</h3></td>
    <td><code>CI-11</code></td><td>Event Traceability</td><td>Finding the path of an event in 400 handlers</td></tr>
    <tr><td><code>CI-12</code></td><td>Events Inside Transactions</td><td>Told before it was true</td></tr>
    <tr><td><code>CI-13</code></td><td>Message Schema Changes</td><td>Fields that old listeners still read</td></tr>
    <!-- Broker Boundary -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Broker Boundary</h3></td>
    <td><code>BB-14</code></td><td>Message Durability</td><td>What a file adds, and when to stop building</td></tr>
    <tr><td><code>BB-15</code></td><td>Broker Migration Threshold</td><td>The numbers at which a broker takes over</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Slot**: One message at one position
- [L1] **Topic log**: A ring with a rising number
- [L2] **Subscription**: A cursor and a promise
- [L3] **Bus**: Topics, threads and limits
- [L4] **Codebase**: 400 listeners nobody has listed

## Reference bus
1 process, 50 topics, 400 subscribers, 20,000 messages per second, a log of 10,000 per topic

## Running example
Message 7,001 on "prices" reaches 8 subscribers, of which one is stuck
