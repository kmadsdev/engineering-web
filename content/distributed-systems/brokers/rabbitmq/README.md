<!-- AD-08.91 | plan | M -->
# RabbitMQ
`AD-08.91` [Distributed Systems](../../README.md) › Messaging › Brokers

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A producer never writes to a queue. It gives a message to an exchange, and rules decide which queues get a copy. One Erlang process per queue then pushes it to whoever has room. The page decodes the frames of one publish, follows it into a replicated queue, and shows what happens when consumers are too slow.

**Needs**: [Message Queues](../../messaging-models/message-queues/README.md), [Raft](../../consensus/raft/README.md). **Leads to**: [Acknowledgments & Visibility Timeouts](../../delivery-guarantees/acknowledgments-visibility-timeouts/README.md), [Priority & Delayed Messages](../../messaging-models/priority-delayed-messages/README.md), [Dead-Letter Queues](../../delivery-guarantees/dead-letter-queues/README.md), [Backpressure](../../../reliability-performance/resilience-patterns/backpressure/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Publishing -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Publishing</h3></td>
    <td><code>PU-01</code></td><td>AMQP 0-9-1 Frames</td><td>The frames of basic.publish, byte by byte</td></tr>
    <tr><td><code>PU-02</code></td><td>Exchange Types</td><td>Direct, topic, fanout and headers, with order.paid.br</td></tr>
    <tr><td><code>PU-03</code></td><td>Unroutable Messages</td><td>Unroutable messages that vanish, and the flag that returns them</td></tr>
    <tr><td><code>PU-04</code></td><td>Publisher Confirms</td><td>When the broker says yes, by queue type</td></tr>
    <!-- Queue Types -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Queue Types</h3></td>
    <td><code>QT-05</code></td><td>Queue Processes</td><td>Why one queue has a ceiling and many queues don't</td></tr>
    <tr><td><code>QT-06</code></td><td>Quorum Queues</td><td>A Raft log per queue, and what stays in memory</td></tr>
    <tr><td><code>QT-07</code></td><td>Classic, Quorum & Stream Queues</td><td>Copies, speed, replay and limits compared</td></tr>
    <tr><td><code>QT-08</code></td><td>Mirrored Queue Removal</td><td>What was wrong with them until version 4</td></tr>
    <!-- Consumption -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Consumption</h3></td>
    <td><code>CO-09</code></td><td>Prefetch (QoS)</td><td>Push with a limit, and the number from work time and round trip</td></tr>
    <tr><td><code>CO-10</code></td><td>Delivery Limit</td><td>How a bad message is stopped after 20 tries</td></tr>
    <tr><td><code>CO-11</code></td><td>Single Active Consumer</td><td>Order with a spare reader</td></tr>
    <!-- Failure Cases -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Failure Cases</h3></td>
    <td><code>FC-12</code></td><td>Memory & Disk Alarms</td><td>How the broker stops all publishers, and who else is hit</td></tr>
    <tr><td><code>FC-13</code></td><td>Queue Backlogs</td><td>What a million waiting messages cost in memory and restart time</td></tr>
    <tr><td><code>FC-14</code></td><td>Partition Handling Modes</td><td>What the minority side does, by handling mode</td></tr>
    <tr><td><code>FC-15</code></td><td>Connection Churn</td><td>One connection per message, and other client mistakes</td></tr>
    <!-- Comparison -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Comparison</h3></td>
    <td><code>CM-16</code></td><td>RabbitMQ vs Kafka</td><td>Routing and jobs against history and volume, in numbers</td></tr>
    <tr><td><code>CM-17</code></td><td>Jepsen on RabbitMQ, 2014</td><td>What Jepsen found in 2014, and what quorum queues changed</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-18</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-19</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Frame**: 7 bytes of header, payload and one end byte
- [L1] **Channel**: A light session inside one connection
- [L2] **Exchange**: A table of rules without storage
- [L3] **Queue**: One Erlang process and its files
- [L4] **Node**: Memory and disk alarms that stop publishers
- [L5] **Cluster**: Raft groups, one per quorum queue

## Reference cluster
3 nodes, RabbitMQ 4, quorum queue receipts with 3 copies, 116 messages/s at peak, prefetch 50

## Running example
The receipt job for order 7001 with the routing key order.paid.br
