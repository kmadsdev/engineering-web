<!-- AD-08.82 | plan | S -->
# At-Most-Once Delivery
`AD-08.82` [Distributed Systems](../../README.md) › Messaging › Delivery Guarantees

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Move the bookmark first, then do the work. If the process dies in between, that message is gone and nobody will be told. The page is about the order of two lines of code, how much is lost when they stand this way, and the data that doesn't mind.

**Needs**: [Two Generals Problem](../../fundamental-limits/two-generals-problem/README.md). **Leads to**: [At-Least-Once Delivery](../at-least-once-delivery/README.md), [NATS](../../brokers/nats/README.md), [UDP](../../../networking/udp-quic/udp/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Commit Before Processing -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Commit Before Processing</h3></td>
    <td><code>CB-01</code></td><td>Crash Between Commit & Processing</td><td>The crash between them, and what is never processed</td></tr>
    <tr><td><code>CB-02</code></td><td>Loss Rate</td><td>Loss per day from batch size and crash rate, computed</td></tr>
    <tr><td><code>CB-03</code></td><td>Unacknowledged Sends (acks=0, UDP)</td><td>The same choice on the sending side</td></tr>
    <tr><td><code>CB-04</code></td><td>Auto-Commit Loss</td><td>Automatic commits that turn a careful consumer into this one</td></tr>
    <!-- Usage -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Usage</h3></td>
    <td><code>US-05</code></td><td>Superseded Data</td><td>Metrics, positions and typing indicators</td></tr>
    <tr><td><code>US-06</code></td><td>Short-Lived Data</td><td>Voice, prices and one-time codes that have expired</td></tr>
    <tr><td><code>US-07</code></td><td>Loss Detection</td><td>Sequence numbers that at least tell you what is missing</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Line order**: Commit first, work second
- [L1] **Message**: Sent once and forgotten
- [L2] **Crash**: A gap as long as one batch
- [L3] **Stream**: A few missing values among 86 million
- [L4] **Decision**: Data that is replaced by the next message

## Reference stream
1,000 temperature readings/s, one consumer crash per day, 500 records taken at once

## Running example
A crash after the commit loses 500 readings of one fridge sensor fleet
