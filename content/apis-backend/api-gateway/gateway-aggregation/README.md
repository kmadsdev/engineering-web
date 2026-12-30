<!-- ENG-14.50 | plan | M -->
# Gateway Aggregation
`ENG-14.50` [Backend & APIs](../../README.md) › Traffic Policy › API Gateway

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Aggregation moves the many small calls of a screen from an 80 ms mobile link to a 1 ms data center link, and moves their failures there too. The page goes from five parallel calls to a gateway that has quietly become the largest application of the company.

**Needs**: [Gateway Routing](../gateway-routing/README.md). **Leads to**: [Backend for Frontend (BFF)](../backend-for-frontend/README.md), [API Composition](../../../system-design/microservice-patterns/api-composition/README.md), [Tail Latency (p95, p99)](../../../reliability-performance/performance-laws/tail-latency/README.md), [Graceful Degradation](../../../reliability-performance/resilience-patterns/graceful-degradation/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Fan-Out Economics -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Fan-Out Economics</h3></td>
    <td><code>FO-01</code></td><td>Round-Trip Savings</td><td>5 calls at 80 ms against 1 at 80 ms and 5 at 1 ms</td></tr>
    <tr><td><code>FO-02</code></td><td>Tail Latency Amplification</td><td>Why a slow 1 % per service becomes 4.9 % of the screens</td></tr>
    <tr><td><code>FO-03</code></td><td>Compound Availability</td><td>What is left when every part is needed, and when only two are</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-04</code></td><td>Call Graph & Critical Path</td><td>How the call graph of the screen sets the shortest possible time</td></tr>
    <tr><td><code>IM-05</code></td><td>Timeout Budgets</td><td>How 300 ms are divided between must and may</td></tr>
    <tr><td><code>IM-06</code></td><td>Partial Responses</td><td>How to tell a client that a field is absent and not empty</td></tr>
    <tr><td><code>IM-07</code></td><td>Identity Propagation</td><td>Whose rights each of the five calls uses</td></tr>
    <tr><td><code>IM-08</code></td><td>Fragment Caching</td><td>Which piece lives for a minute and which not at all</td></tr>
    <!-- Ownership -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Ownership</h3></td>
    <td><code>OW-09</code></td><td>Business Logic Creep</td><td>From joining to deciding, in six small commits</td></tr>
    <tr><td><code>OW-10</code></td><td>Gateway vs Service vs GraphQL</td><td>Who should own the join, by number of screens and teams</td></tr>
    <tr><td><code>OW-11</code></td><td>Failures</td><td>One slow part that used up all threads, 5 retries that became 25</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-12</code></td><td>Code Lab</td><td>Five simulated services, with p50 and p99 of the whole screen</td></tr>
    <tr><td><code>RF-13</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-14</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Call**: One request from the gateway to one service
- [L1] **Fan-out**: Five calls that start together
- [L2] **Join**: A wait for the slowest one, or for a limit
- [L3] **Partial answer**: An order without its recommendations
- [L4] **Gateway memory**: Five bodies held for one client
- [L5] **Team**: Those who own code that belongs to nobody

## Reference screen
An order page from 5 services, each with 99.9 % availability and a slow 1 %

## Running example
The recommendation service is down, and ord_7Q2M9KX4 must still appear
