<!-- NW-11.74 | plan | S -->
# Outlier Ejection
`NW-11.74` [Networking](../../README.md) › Traffic Delivery › Service Proxies

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

One server of forty can pass its health check and fail every tenth request. The page watches five errors in a row turn into 30 s of exile, checks the statistics behind it, and ends with a rule that keeps the proxy from ejecting everybody.

**Needs**: [Load Balancer Health Checks](../../load-balancing/load-balancer-health-checks/README.md), [Balancing Algorithms](../../load-balancing/balancing-algorithms/README.md). **Leads to**: [Circuit Breaker](../../../reliability-performance/resilience-patterns/circuit-breaker/README.md), [Dynamic Proxy Configuration (xDS)](../dynamic-proxy-configuration/README.md), [Retry Storms](../../../reliability-performance/failure-modes/retry-storms/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Detection -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Detection</h3></td>
    <td><code>DE-01</code></td><td>Consecutive Errors</td><td>How long a 30 % failure rate needs to show it, computed</td></tr>
    <tr><td><code>DE-02</code></td><td>Success Rate Outliers</td><td>Mean and deviation of 40 hosts, and the smallest honest sample</td></tr>
    <tr><td><code>DE-03</code></td><td>Error Origin Classification</td><td>Connection errors, own answers and passed-on ones kept apart</td></tr>
    <!-- Ejection -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Ejection</h3></td>
    <td><code>EJ-04</code></td><td>Ejection Time Backoff</td><td>Time out grows with each offense, and shrinks again</td></tr>
    <tr><td><code>EJ-05</code></td><td>Unprobed Return</td><td>What the first requests after exile risk</td></tr>
    <!-- Safeguards -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Safeguards</h3></td>
    <td><code>SA-06</code></td><td>Maximum Ejection Percent</td><td>A bad release on all hosts, and why ejecting them helps nobody</td></tr>
    <tr><td><code>SA-07</code></td><td>Minimum Request Volume</td><td>Services with 1 call per second, for which the numbers mean nothing</td></tr>
    <tr><td><code>SA-08</code></td><td>Health Checks & Circuit Breakers</td><td>Three mechanisms on one failure, and which fires first</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Code Lab</td><td>Requests saved and healthy hosts wronged, for four thresholds</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>Envoy documentation and source, and Google's SRE chapters</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Response**: One 503, or a timeout that counts as one
- [L1] **Counter**: Errors in a row, or a rate per window
- [L2] **Host**: Ejected by one proxy, trusted by the next
- [L3] **Cluster**: At most 4 of 40 out at once
- [L4] **Fleet**: 12 proxies that each learn the hard way
- [L5] **Dependency**: A shared fault that looks like forty bad hosts

## Reference cluster
40 backends, 100 requests per second each and proxy, 5 errors in a row, 10 s interval, 30 s exile, at most 10 %

## Running example
Backend 17 has a broken disk and answers 30 % of its requests with 503
