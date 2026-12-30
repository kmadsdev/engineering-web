<!-- ENG-14.49 | plan | M -->
# Gateway Routing
`ENG-14.49` [Backend & APIs](../../README.md) › Traffic Policy › API Gateway

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A gateway reads the start of a request, finds the first matching rule and hands it to a service the client has never heard of. The page goes from the comparison of two path prefixes to a routing change that takes down a whole public API.

**Needs**: [Forward vs Reverse Proxy](../../../networking/proxies-cdns/forward-vs-reverse-proxy/README.md). **Leads to**: [Gateway Offloading](../gateway-offloading/README.md), [Gateway Aggregation](../gateway-aggregation/README.md), [Ingress & Gateway API](../../../devops-platform/cluster-networking-storage/ingress-gateway-api/README.md), [Strangler Fig](../../../system-design/system-evolution/strangler-fig/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Route Matching -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Route Matching</h3></td>
    <td><code>RM-01</code></td><td>Match Criteria</td><td>Host, path, method and header, and why the body is a bad idea</td></tr>
    <tr><td><code>RM-02</code></td><td>Match Precedence</td><td>How three products choose between two rules that both fit</td></tr>
    <tr><td><code>RM-03</code></td><td>Radix Trees vs Regular Expressions</td><td>What 320 rules cost per request with regular expressions and without</td></tr>
    <tr><td><code>RM-04</code></td><td>Path Normalization</td><td>How %2e%2e and double slashes reach a service past a rule</td></tr>
    <!-- Forwarding -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Forwarding</h3></td>
    <td><code>FO-05</code></td><td>Path Rewriting</td><td>Which part of the path a service should see, and what then breaks its links</td></tr>
    <tr><td><code>FO-06</code></td><td>Weighted Traffic Splits</td><td>How to split by customer and not by request</td></tr>
    <tr><td><code>FO-07</code></td><td>Version, Region & Tenant Routing</td><td>What the gateway must know about a key to choose</td></tr>
    <tr><td><code>FO-08</code></td><td>Default Routes</td><td>Why the default route is the most dangerous line of the table</td></tr>
    <!-- Route Operations -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Route Operations</h3></td>
    <td><code>RO-09</code></td><td>Route Propagation</td><td>How long two versions answer at the same time</td></tr>
    <tr><td><code>RO-10</code></td><td>Route Ownership</td><td>How 25 teams edit one table without blocking each other</td></tr>
    <tr><td><code>RO-11</code></td><td>Route Tests</td><td>How a list of URLs and expected services catches a wrong order</td></tr>
    <tr><td><code>RO-12</code></td><td>Gateway Latency & Availability</td><td>What the gateway adds in time, and what happens when it's gone</td></tr>
    <tr><td><code>RO-13</code></td><td>Failures</td><td>A prefix that swallowed another, a rule that worked in one region</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Path segment**: A piece of text between two slashes
- [L1] **Rule**: Host, path, method and header, with a target
- [L2] **Match structure**: A tree that finds one of 320 rules in microseconds
- [L3] **Upstream**: A group of instances behind a name
- [L4] **Configuration**: A table that changes many times a day
- [L5] **Gateway fleet**: 8 machines that should agree on the table
- [L6] **Whole API**: One door for every customer

## Reference gateway
8 instances in 2 regions, 320 routes to 40 services, 10,000 requests/s at peak

## Running example
/v1/orders moves from the old monolith to a new service, 1 % at a time
