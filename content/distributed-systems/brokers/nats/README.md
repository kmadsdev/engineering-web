<!-- AD-08.94 | plan | M -->
# NATS
`AD-08.94` [Distributed Systems](../../README.md) › Messaging › Brokers

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

PUB, a subject, a length, the bytes. The protocol fits on a page and can be typed by hand. Core NATS forgets a message the moment it's sent on, and JetStream keeps it in a Raft group. The page reads the wire, routes a subject through a cluster, and looks at what survives when the power goes.

**Needs**: [Publish/Subscribe](../../messaging-models/publish-subscribe/README.md). **Leads to**: [Request-Reply Messaging](../../messaging-models/request-reply-messaging/README.md), [At-Most-Once Delivery](../../delivery-guarantees/at-most-once-delivery/README.md), [Raft](../../consensus/raft/README.md), [MQTT](../../../iot-edge/iot-protocols/mqtt/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Core NATS -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Core NATS</h3></td>
    <td><code>CN-01</code></td><td>Text Protocol</td><td>INFO, CONNECT, SUB, PUB, MSG and PING, typed by hand</td></tr>
    <tr><td><code>CN-02</code></td><td>Subjects & Wildcards</td><td>How orders.*.*.paid finds its listeners in a tree</td></tr>
    <tr><td><code>CN-03</code></td><td>Fire-and-Forget Delivery</td><td>Why core NATS stores nothing, and who it suits</td></tr>
    <tr><td><code>CN-04</code></td><td>Slow Consumers</td><td>How the server protects itself from one reader</td></tr>
    <tr><td><code>CN-05</code></td><td>Request-Reply & Queue Groups</td><td>Inboxes, queue groups and the closest responder</td></tr>
    <!-- Clustering -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Clustering</h3></td>
    <td><code>CL-06</code></td><td>Routes, Gateways & Leaf Nodes</td><td>Three kinds of links and the interest sent over them</td></tr>
    <!-- JetStream -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>JetStream</h3></td>
    <td><code>JE-07</code></td><td>Raft-Replicated Streams</td><td>Leader, copies and the acknowledgment</td></tr>
    <tr><td><code>JE-08</code></td><td>JetStream Consumers</td><td>Consumers as state in the server</td></tr>
    <tr><td><code>JE-09</code></td><td>Key-Value & Object Stores</td><td>A key-value store made of a stream</td></tr>
    <tr><td><code>JE-10</code></td><td>sync_interval Default</td><td>The default that loses confirmed messages at power loss</td></tr>
    <tr><td><code>JE-11</code></td><td>Jepsen on NATS, 2025</td><td>Damaged files, lost writes and the answers of the project</td></tr>
    <!-- Comparison -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Comparison</h3></td>
    <td><code>CO-12</code></td><td>NATS vs Kafka vs RabbitMQ</td><td>Size, delay, storage and operations with numbers</td></tr>
    <tr><td><code>CO-13</code></td><td>Accounts & Permissions</td><td>How subjects separate tenants</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Line**: Text that ends with CR and LF
- [L1] **Subject**: Words with dots and two wildcards
- [L2] **Server**: A tree of subjects in memory
- [L3] **Cluster**: Full mesh, one hop at most
- [L4] **Stream**: A Raft group that keeps messages
- [L5] **Edge**: Leaf servers on ships and in shops

## Reference cluster
3 NATS servers, subject orders.br.7001.paid, 1 KB messages, one JetStream stream with 3 copies

## Running example
The message orders.br.7001.paid is sent once and heard by two services and one queue group
