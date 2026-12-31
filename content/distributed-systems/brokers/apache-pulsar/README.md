<!-- AD-08.95 | plan | M -->
# Apache Pulsar
`AD-08.95` [Distributed Systems](../../README.md) › Messaging › Brokers

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A Pulsar broker owns a topic but not its bytes. Those are cut into ledgers and spread over storage nodes, so a broker can die and another takes over without copying anything. The page writes one message to three bookies, moves a topic in seconds, and counts the machines and hops this needs.

**Needs**: [Log-Based Streaming](../../messaging-models/log-based-streaming/README.md), [Quorums (R + W > N)](../../replication-mechanics/quorums/README.md). **Leads to**: [Separation of Compute & Storage](../../../system-design/scaling-techniques/separation-of-compute-storage/README.md), [Consumer Groups](../../messaging-models/consumer-groups/README.md), [Apache Kafka](../apache-kafka/README.md), [Tenant Isolation (Silo, Pool, Bridge)](../../../system-design/multi-tenancy/tenant-isolation/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Storage Layer -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Storage Layer</h3></td>
    <td><code>SL-01</code></td><td>Ensemble, Write & Ack Quorums</td><td>The write path with times, and what the ack quorum risks</td></tr>
    <tr><td><code>SL-02</code></td><td>Journal & Ledger Disks</td><td>Why a bookie flushes in one place and reads from another</td></tr>
    <tr><td><code>SL-03</code></td><td>Entry Striping</td><td>How 5 bookies share one topic</td></tr>
    <!-- Failure Cases -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Failure Cases</h3></td>
    <td><code>FC-04</code></td><td>Topic Ownership Transfer</td><td>B2's topic on B1, second by second</td></tr>
    <tr><td><code>FC-05</code></td><td>Ledger Fencing & Recovery</td><td>How fencing finds the last confirmed entry</td></tr>
    <tr><td><code>FC-06</code></td><td>Bookie Failure</td><td>A new ensemble in the middle of a ledger, and the slow repair</td></tr>
    <tr><td><code>FC-07</code></td><td>Cluster Expansion</td><td>Why new storage helps at once, unlike in Kafka</td></tr>
    <!-- Consumption -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Consumption</h3></td>
    <td><code>CO-08</code></td><td>Subscription Types</td><td>Exclusive, failover, shared and by key, on one topic</td></tr>
    <tr><td><code>CO-09</code></td><td>Cursors & Individual Acks</td><td>Single acknowledgments, and what they cost in metadata</td></tr>
    <tr><td><code>CO-10</code></td><td>Tiered Storage</td><td>Object storage for month-old clicks</td></tr>
    <!-- Comparison -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Comparison</h3></td>
    <td><code>CM-11</code></td><td>Multi-Tenancy & Geo-Replication</td><td>What was built in for Yahoo</td></tr>
    <tr><td><code>CM-12</code></td><td>Pulsar vs Kafka</td><td>Machines, hops, rebalancing and community, compared</td></tr>
    <tr><td><code>CM-13</code></td><td>Operational Complexity</td><td>Failures in brokers, bookies and metadata, and who wakes up</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Entry**: One batch with a ledger and an entry number
- [L1] **Ledger**: An append-only piece that one writer owns
- [L2] **Bookie**: A journal disk and a storage disk
- [L3] **Broker**: Owner, cache and no data
- [L4] **Topic**: A chain of ledgers without a size limit
- [L5] **Platform**: Tenants, namespaces and regions

## Reference cluster
3 brokers, 5 bookies, ensemble 3, write quorum 3, ack quorum 2, clickstream with 64 partitions

## Running example
Click 5,000,000 is written while broker B2, the owner of its topic, dies
