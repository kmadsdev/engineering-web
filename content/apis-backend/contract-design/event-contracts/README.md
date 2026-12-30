<!-- ENG-14.40 | plan | M -->
# Event Contracts (AsyncAPI, CloudEvents)
`ENG-14.40` [Backend & APIs](../../README.md) › API Contracts › Contract Design

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

An event has no caller waiting for it, so a wrong one is discovered days later by a team the author has never met. The page goes from four required attributes on one message to a catalog of events across a company.

**Needs**: [Backward Compatibility](../backward-compatibility/README.md), [Publish/Subscribe](../../../distributed-systems/messaging-models/publish-subscribe/README.md). **Leads to**: [Schema Registry & Evolution](../../../data-engineering/serialization-formats/schema-registry-evolution/README.md), [Event Notification vs State Transfer](../../../system-design/event-patterns/event-notification-vs-state-transfer/README.md), [Webhooks](../../push-streaming-styles/webhooks/README.md), [Data Contracts](../../../data-engineering/data-quality/data-contracts/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- CloudEvents Envelope -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>CloudEvents Envelope</h3></td>
    <td><code>CE-01</code></td><td>Required Attributes</td><td>How id plus source makes a duplicate recognizable</td></tr>
    <tr><td><code>CE-02</code></td><td>Binary & Structured Modes</td><td>Where the attributes go in HTTP, Kafka and a file</td></tr>
    <tr><td><code>CE-03</code></td><td>Time, Subject & Trace</td><td>Which optional attributes save an incident at night</td></tr>
    <tr><td><code>CE-04</code></td><td>Attribute-Based Routing</td><td>What a broker may read without opening the payload</td></tr>
    <!-- Payload Design -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Payload Design</h3></td>
    <td><code>PD-05</code></td><td>Thin Events vs Full State</td><td>order.paid with 3 fields against the whole order</td></tr>
    <tr><td><code>PD-06</code></td><td>Event Naming & Granularity</td><td>Why order.updated makes seven teams guess</td></tr>
    <tr><td><code>PD-07</code></td><td>Personal Data</td><td>What can't be taken back once it is in an archive</td></tr>
    <!-- Contract & Evolution -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Contract & Evolution</h3></td>
    <td><code>CO-08</code></td><td>AsyncAPI Document</td><td>Channels, operations and messages for order.paid</td></tr>
    <tr><td><code>CO-09</code></td><td>Send & Receive Operations</td><td>Whose view the document describes, and how version 2 confused it</td></tr>
    <tr><td><code>CO-10</code></td><td>Event Versioning</td><td>New field, new type or new topic, and who pays</td></tr>
    <tr><td><code>CO-11</code></td><td>Consumer Discovery</td><td>How to change something that nobody admits to reading</td></tr>
    <tr><td><code>CO-12</code></td><td>Schema Validation Points</td><td>What a schema check does in the producer, the broker and the build</td></tr>
    <tr><td><code>CO-13</code></td><td>Failures</td><td>A field renamed on Friday, amounts in euros read as cents</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Attribute**: id, source, specversion and type
- [L1] **Envelope**: Facts for routers, apart from the facts for the business
- [L2] **Payload**: The order itself, under a schema
- [L3] **Channel**: A topic with an address and rules for order
- [L4] **Schema check**: A gate that refuses what a reader can't read
- [L5] **Archive**: Events of 2021 that somebody will read in 2027
- [L6] **Company**: A map of who tells what to whom

## Reference event
order.paid version 3 as a CloudEvent, read by 7 teams from one topic

## Running example
The order team adds a currency to order.paid, and the finance team reads it a week later
