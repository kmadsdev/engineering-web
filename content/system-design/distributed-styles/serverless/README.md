<!-- AD-07.28 | plan | M -->
# Serverless
`AD-07.28` [System Design](../../README.md) › Architecture Styles › Distributed Styles

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Serverless sells idle time back to you. The page starts with one function that runs for 120 ms and is billed for them and ends at the monthly volume where a plain server is cheaper, computed for three shapes of traffic.

**Needs**: [Stateless vs Stateful Services](../../core-trade-offs/stateless-vs-stateful-services/README.md). **Leads to**: [Cold Starts](../../../cloud/compute/cold-starts/README.md), [Design a Function Platform (AWS Lambda)](../../infrastructure-platform-problems/design-a-function-platform/README.md), [Functions (Lambda, Cloud Run Functions)](../../../cloud/compute/functions/README.md), [Serverless Databases](../../../data-storage/cloud-native-databases/serverless-databases/README.md), [Unit Economics](../../../cloud/finops/unit-economics/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Architecture -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Architecture</h3></td>
    <td><code>AR-01</code></td><td>Managed Responsibilities</td><td>What the platform owns and what stays your problem</td></tr>
    <tr><td><code>AR-02</code></td><td>Event-Triggered Design</td><td>How a design changes when every step is started by something</td></tr>
    <tr><td><code>AR-03</code></td><td>Concurrency per Instance</td><td>How 300 requests at once need 300 database connections</td></tr>
    <!-- Cost Curve -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Cost Curve</h3></td>
    <td><code>CC-04</code></td><td>Pay per Use</td><td>One PDF, computed to the dollar</td></tr>
    <tr><td><code>CC-05</code></td><td>Break-Even Volume</td><td>Functions against a server, for steady, daily and bursty traffic</td></tr>
    <tr><td><code>CC-06</code></td><td>Idle Wait Cost</td><td>What an 800 ms call to a partner costs inside a function</td></tr>
    <tr><td><code>CC-07</code></td><td>Cost over Volume</td><td>Cost per PDF at 3 M, 30 M and 300 M runs per month</td></tr>
    <!-- Design Constraints -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Design Constraints</h3></td>
    <td><code>DC-08</code></td><td>Managed Service Integration</td><td>When the queue, the timer and the store do the work</td></tr>
    <tr><td><code>DC-09</code></td><td>Database Connection Exhaustion</td><td>Why relational connections run out first</td></tr>
    <tr><td><code>DC-10</code></td><td>Platform Limits</td><td>Duration, payload, memory, concurrency</td></tr>
    <!-- Other Serverless Services -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Other Serverless Services</h3></td>
    <td><code>OS-11</code></td><td>Scale-to-Zero Databases & Containers</td><td>What "scales to zero" means for each</td></tr>
    <tr><td><code>OS-12</code></td><td>Recursive Invocation</td><td>How a loop over an upload bucket made a five-digit bill</td></tr>
    <tr><td><code>OS-13</code></td><td>Shared Concurrency Limit</td><td>How a batch job starved the checkout in the same account</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Code Lab</td><td>Find the crossing point for your own traffic</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Invocation**: 120 ms of someone else's machine
- [L1] **Sandbox**: One request at a time, frozen in between
- [L2] **Event**: An upload, a timer, a message, a row
- [L3] **Account**: A concurrency limit shared by everyone
- [L4] **Bill**: Zero at night, painful at full load
- [L5] **Architecture**: Functions glued by managed services

## Reference app
Folha's contract export to PDF, 512 MB, 120 ms per run, 3 M runs per month in bursts

## Running example
One PDF at 03:00, from a sleeping system to a finished file and a bill of a few millionths of a dollar
