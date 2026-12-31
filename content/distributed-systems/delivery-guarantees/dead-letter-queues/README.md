<!-- AD-08.87 | plan | S -->
# Dead-Letter Queues
`AD-08.87` [Distributed Systems](../../README.md) › Messaging › Delivery Guarantees

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

One message crashes every worker that touches it. After five tries it goes to a side queue, the line moves on, and now someone has to look. The page counts what a poison message costs, chooses the number of tries, and returns 40,000 parked messages without breaking the shop again.

**Needs**: [Acknowledgments & Visibility Timeouts](../acknowledgments-visibility-timeouts/README.md). **Leads to**: [Retries with Backoff & Jitter](../../../reliability-performance/resilience-patterns/retries-with-backoff-jitter/README.md), [Symptom-Based Alerts](../../../reliability-performance/monitoring-practice/symptom-based-alerts/README.md), [Message Ordering](../message-ordering/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Isolation -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Isolation</h3></td>
    <td><code>IS-01</code></td><td>Poison Messages</td><td>What a crash loop costs without a limit</td></tr>
    <tr><td><code>IS-02</code></td><td>Transient vs Permanent Errors</td><td>Why a dead database must not fill the side queue</td></tr>
    <tr><td><code>IS-03</code></td><td>Maximum Receive Count</td><td>The number from failure rate and waiting time, computed</td></tr>
    <tr><td><code>IS-04</code></td><td>Failure Metadata</td><td>Error, stack, source, tries and first failure</td></tr>
    <!-- Recovery -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Recovery</h3></td>
    <td><code>RE-05</code></td><td>Redrive</td><td>Sample, fix, replay slowly, and watch</td></tr>
    <tr><td><code>RE-06</code></td><td>Dead-Letter Retention</td><td>Messages that expire unread, and the clock that kept running</td></tr>
    <tr><td><code>RE-07</code></td><td>Ordering Gaps</td><td>What a parked event does to the later ones of its key</td></tr>
    <tr><td><code>RE-08</code></td><td>Dead-Letter Topics (Kafka)</td><td>Why Kafka has no side queue and how consumers build one</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Counter**: Deliveries so far, kept with the message
- [L1] **Message**: Poison, or only unlucky
- [L2] **Side queue**: A place outside the line
- [L3] **Team**: An owner who gets an alert
- [L4] **Return**: Old messages meet new code

## Reference queue
receipts with 5 tries, 30 s between them, side queue kept for 14 days, alert at the first message

## Running example
The receipt for an order whose customer name holds a character that the PDF library rejects
