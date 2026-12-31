<!-- AD-08.81 | plan | M -->
# Priority & Delayed Messages
`AD-08.81` [Distributed Systems](../../README.md) › Messaging › Messaging Models

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A queue has a front and a back. "Before the others" and "not before 09:00" both break that, and each needs another data structure behind the broker. The page goes from one entry in a heap to millions of timers on disk, and keeps the low-priority messages from starving.

**Needs**: [Message Queues](../message-queues/README.md), [Heaps & Priority Queues](../../../data-structures-algorithms/trees/heaps-priority-queues/README.md). **Leads to**: [Design a Distributed Job Scheduler](../../../system-design/medium-system-problems/design-a-distributed-job-scheduler/README.md), [Retries with Backoff & Jitter](../../../reliability-performance/resilience-patterns/retries-with-backoff-jitter/README.md), [Dead-Letter Queues](../../delivery-guarantees/dead-letter-queues/README.md), [Queueing & Utilization](../../../reliability-performance/performance-laws/queueing-utilization/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Priority -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Priority</h3></td>
    <td><code>PR-01</code></td><td>Broker Priority Levels</td><td>How a broker keeps 10 levels, and what already sits with the workers</td></tr>
    <tr><td><code>PR-02</code></td><td>Weighted Queues</td><td>Weighted turns, and why most teams end here</td></tr>
    <tr><td><code>PR-03</code></td><td>Starvation & Aging</td><td>Starvation at 95 % load, computed, and aging against it</td></tr>
    <tr><td><code>PR-04</code></td><td>Priority Budgets</td><td>How priorities lose meaning, and a budget that keeps it</td></tr>
    <!-- Delay -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Delay</h3></td>
    <td><code>DE-05</code></td><td>Delayed Visibility</td><td>How a delay is only a hidden message with a time</td></tr>
    <tr><td><code>DE-06</code></td><td>Timer Structures (Heap, Wheel, Index)</td><td>Cost per insert and per tick for 10 million timers</td></tr>
    <tr><td><code>DE-07</code></td><td>Long Delays</td><td>Hops, tables and outside schedulers</td></tr>
    <tr><td><code>DE-08</code></td><td>TTL-Based Delay</td><td>Why delays by TTL fire late in RabbitMQ</td></tr>
    <tr><td><code>DE-09</code></td><td>Retry Topics</td><td>Retry topics by step, and what they do to order</td></tr>
    <!-- Scale -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Scale</h3></td>
    <td><code>SC-10</code></td><td>Due-Time Spikes</td><td>Spreading the peak, with the delay users accept</td></tr>
    <tr><td><code>SC-11</code></td><td>Cancellation & Rescheduling</td><td>Finding a message that was already handed over</td></tr>
    <tr><td><code>SC-12</code></td><td>Overdue Messages</td><td>Two hours of overdue timers, and which should still be sent</td></tr>
    <!-- Production -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Production</h3></td>
    <td><code>PO-13</code></td><td>SQS, RabbitMQ, Pulsar & Redis Limits</td><td>Longest delay, accuracy and limits</td></tr>
    <tr><td><code>PO-14</code></td><td>Partitioned Timer Services</td><td>Published designs, partitioned by time and shard</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Code Lab</td><td>A timer wheel with 1 million entries</td></tr>
    <tr><td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Entry**: A message with a due time or a rank
- [L1] **Structure**: Heap, wheel or sorted key
- [L2] **Queue**: Several lines in place of one
- [L3] **Worker**: Decides which line to serve next
- [L4] **Broker**: Limits such as 15 minutes or 255 levels
- [L5] **Business**: Millions of promises for 09:00 sharp

## Reference scheduler
10 million pending reminders, 5,000 due per second at 09:00, a 4-level timer wheel with 1 s ticks

## Running example
The reminder for order 7001 must go out in 3 days at 09:00, behind a password reset that can't wait
