<!-- AD-07.14 | plan | S -->
# Push vs Pull
`AD-07.14` [System Design](../../README.md) › Design Process › Core Trade-offs

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

The same bytes move in both cases, but the side that starts carries the burden of knowing. The page starts with one poll that finds nothing and ends with fleets of 50,000 agents that must not all speak at once.

**Needs**: [Synchronous vs Asynchronous Communication](../synchronous-vs-asynchronous-communication/README.md). **Leads to**: [Fan-Out on Write vs on Read](../fan-out-on-write-vs-on-read/README.md), [Long Polling](../../../apis-backend/push-streaming-styles/long-polling/README.md), [Scraping & Target Discovery](../../../reliability-performance/metrics-systems/scraping-target-discovery/README.md), [Webhooks](../../../apis-backend/push-streaming-styles/webhooks/README.md), [Consumer Groups](../../../distributed-systems/messaging-models/consumer-groups/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Cost of Each Direction -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Cost of Each Direction</h3></td>
    <td><code>CE-01</code></td><td>Empty Polls</td><td>50,000 agents every 30 s against 20 changes per day</td></tr>
    <tr><td><code>CE-02</code></td><td>Receiver Registry</td><td>Addresses, progress and retries per receiver</td></tr>
    <tr><td><code>CE-03</code></td><td>Flow Control</td><td>Why a puller can't be flooded and a pushed one can</td></tr>
    <!-- Hybrids -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Hybrids</h3></td>
    <td><code>HY-04</code></td><td>Long Polling</td><td>How holding the answer removes most empty trips</td></tr>
    <tr><td><code>HY-05</code></td><td>Notify & Fetch</td><td>The mix that most large systems end with</td></tr>
    <!-- Decisions -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Decisions</h3></td>
    <td><code>DE-06</code></td><td>Firewalls, Batteries & Late Joiners</td><td>Facts that decide before taste does</td></tr>
    <tr><td><code>DE-07</code></td><td>Synchronized Polls</td><td>How a restart synchronized every poll in a fleet</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Empty answer**: A poll that finds nothing
- [L1] **Connection**: Kept open to skip the asking
- [L2] **Receiver**: Fed at its own speed, or flooded
- [L3] **Fleet**: Who knows the list of members
- [L4] **Company**: Firewalls that only let one side call

## Reference fleet
50,000 agents that need a new configuration within 30 s, changed 20 times per day

## Running example
One configuration change on its way to 50,000 agents, once pushed and once pulled
