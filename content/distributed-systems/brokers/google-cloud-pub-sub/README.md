<!-- AD-08.93 | plan | M -->
# Google Cloud Pub/Sub
`AD-08.93` [Distributed Systems](../../README.md) › Messaging › Brokers

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

You publish to a name, not to a partition or a region. Forwarders store the message in several zones, and each subscriber gets it from wherever it is. The page follows one event from a server in São Paulo to a reader in Frankfurt, and switches on order and exactly-once to see what they take away.

**Needs**: [Publish/Subscribe](../../messaging-models/publish-subscribe/README.md), [Log-Based Streaming](../../messaging-models/log-based-streaming/README.md). **Leads to**: [Exactly-Once Processing](../../delivery-guarantees/exactly-once-processing/README.md), [Cloud Warehouses (Snowflake, BigQuery, Redshift)](../../../data-engineering/data-warehousing/cloud-warehouses/README.md), [Message Ordering](../../delivery-guarantees/message-ordering/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Architecture -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Architecture</h3></td>
    <td><code>AR-01</code></td><td>Publish Path</td><td>The publish path with its copies</td></tr>
    <tr><td><code>AR-02</code></td><td>Automatic Load Distribution</td><td>How load is spread without the user's help</td></tr>
    <tr><td><code>AR-03</code></td><td>Cross-Region Delivery</td><td>Which bytes cross the ocean and when</td></tr>
    <tr><td><code>AR-04</code></td><td>Message Storage Policy</td><td>Storage policy, and the region that was refused</td></tr>
    <!-- Subscriptions -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Subscriptions</h3></td>
    <td><code>SU-05</code></td><td>Pull, StreamingPull & Push</td><td>Delay, load and who controls the pace</td></tr>
    <tr><td><code>SU-06</code></td><td>Acknowledgment Deadline</td><td>Deadlines, and the client library that extends them behind your back</td></tr>
    <tr><td><code>SU-07</code></td><td>Flow Control</td><td>Flow control, and a client that dies with 100,000 messages</td></tr>
    <!-- Delivery Options -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Delivery Options</h3></td>
    <td><code>DO-08</code></td><td>Ordering Keys</td><td>1 MB/s per key, and the redelivery that repeats the rest</td></tr>
    <tr><td><code>DO-09</code></td><td>Exactly-Once Subscriptions</td><td>What is promised, inside which region, and at what delay</td></tr>
    <tr><td><code>DO-10</code></td><td>Seek & Snapshots</td><td>Going back in time, or skipping a million messages</td></tr>
    <!-- Comparison -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Comparison</h3></td>
    <td><code>CO-11</code></td><td>Pub/Sub vs Kafka</td><td>Operations, order, replay and cost for the clickstream</td></tr>
    <tr><td><code>CO-12</code></td><td>Throughput Cost</td><td>Bytes in, bytes out and storage, computed</td></tr>
    <tr><td><code>CO-13</code></td><td>Abandoned Subscriptions</td><td>A forgotten subscription and its storage</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Message**: Data, attributes and a server-side ID
- [L1] **Forwarder**: Stores first, says yes second
- [L2] **Subscription**: A cursor and a set of open messages
- [L3] **Stream**: One connection with flow control
- [L4] **Region**: Where the bytes are allowed to rest
- [L5] **Planet**: One topic name everywhere

## Reference topic
clickstream of REF-SHOP, 116,000 events/s at peak, 1 KB each, 3 subscriptions, acknowledgment deadline 10 s

## Running example
A click published in São Paulo and read by an analytics job in Frankfurt
