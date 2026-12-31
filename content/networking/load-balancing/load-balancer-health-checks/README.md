<!-- NW-11.61 | plan | M -->
# Load Balancer Health Checks
`NW-11.61` [Networking](../../README.md) › Traffic Delivery › Load Balancing

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A health check is a small question whose answer moves all the traffic. The page counts the seconds until a dead server is noticed, asks what the question should test, and ends with fleets that removed themselves because of one shared database.

**Needs**: [Layer 4 vs Layer 7 Balancing](../layer-4-vs-layer-7-balancing/README.md). **Leads to**: [Outlier Ejection](../../service-proxies/outlier-ejection/README.md), [Global Load Balancing (GeoDNS, Anycast)](../global-load-balancing/README.md), [Circuit Breaker](../../../reliability-performance/resilience-patterns/circuit-breaker/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Failure Detection -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Failure Detection</h3></td>
    <td><code>FD-01</code></td><td>Detection Time</td><td>Freeze to removal, and requests lost in between, computed</td></tr>
    <tr><td><code>FD-02</code></td><td>TCP, HTTP & Content Checks</td><td>Three depths of question and the failures each one misses</td></tr>
    <tr><td><code>FD-03</code></td><td>Health Check Traffic</td><td>12 proxies by 40 backends by 5 s, and by 4000 backends</td></tr>
    <tr><td><code>FD-04</code></td><td>Recovery & Flapping</td><td>Two successes, a cold cache, and a server that flaps</td></tr>
    <!-- Check Design -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Check Design</h3></td>
    <td><code>CD-05</code></td><td>Liveness vs Readiness</td><td>Why one restarts and the other only pauses</td></tr>
    <tr><td><code>CD-06</code></td><td>Dependency Checks</td><td>How a deep check turns a small fault into a full outage</td></tr>
    <tr><td><code>CD-07</code></td><td>Overload vs Failure</td><td>A check that waits behind a queue of real work</td></tr>
    <!-- Mass Failures -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Mass Failures</h3></td>
    <td><code>MF-08</code></td><td>Fail Open & Panic Threshold</td><td>Ignoring all checks below 50 % healthy, and why that's sane</td></tr>
    <tr><td><code>MF-09</code></td><td>Cascading Failure</td><td>Load on 40, 30 and 20 servers as each one falls</td></tr>
    <tr><td><code>MF-10</code></td><td>Inconsistent Health Views</td><td>Proxies that see different truths through different cables</td></tr>
    <!-- Planned Removal -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Planned Removal</h3></td>
    <td><code>PR-11</code></td><td>Drain Before Shutdown</td><td>Failing the check first, then waiting, then stopping</td></tr>
    <tr><td><code>PR-12</code></td><td>Site Withdrawal</td><td>The same verdict expressed in BGP or in DNS</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Health Check Settings</td><td>Interval, timeout and thresholds from a wanted detection time</td></tr>
    <tr><td><code>RF-14</code></td><td>Code Lab</td><td>Simulated freezes with the requests lost per setting</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>AWS Builders' Library, SRE chapters, and documentation of three proxies</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Probe**: One small request, or only a SYN
- [L1] **Counter**: Failures in a row, reset by a success
- [L2] **Verdict**: In or out, decided by each proxy alone
- [L3] **Backend**: Alive, ready, busy or half broken
- [L4] **Pool**: Traffic that moves to those who are left
- [L5] **Dependency**: One database behind forty healthy servers
- [L6] **Region**: The same decision for a whole site

## Reference service
40 backends, 12 proxies, a check every 5 s with 2 s timeout, 3 failures to leave, 2 successes to return

## Running example
Backend 17 freezes at 10:00:00 while 2500 requests per second are on their way to it
