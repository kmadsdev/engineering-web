<!-- ENG-14.51 | plan | S -->
# Gateway Offloading
`ENG-14.51` [Backend & APIs](../../README.md) › Traffic Policy › API Gateway

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Forty services shouldn't each verify keys, count requests and compress answers, so the gateway does it, and becomes something all of them trust. The page goes from one signature check to the question of who is to blame when a request gets past the door.

**Needs**: [Gateway Routing](../gateway-routing/README.md). **Leads to**: [Token Bucket](../../rate-limiting/token-bucket/README.md), [Middleware & Interceptors](../../request-handling/middleware-interceptors/README.md), [TLS Termination & Session Resumption](../../../networking/high-performance-servers/tls-termination-session-resumption/README.md), [Zero Trust](../../../security/core-principles/zero-trust/README.md), [Fail Open vs Fail Closed](../../../reliability-performance/resilience-patterns/fail-open-vs-fail-closed/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Offloaded Functions -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Offloaded Functions</h3></td>
    <td><code>OF-01</code></td><td>Centralized Work</td><td>CPU for 10,000 checks/s at one door against in 40 services</td></tr>
    <tr><td><code>OF-02</code></td><td>Check Order</td><td>Why size and rate come before cryptography</td></tr>
    <tr><td><code>OF-03</code></td><td>Identity Propagation</td><td>How the service learns who calls, and why a plain header isn't enough</td></tr>
    <!-- Service Responsibilities -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Service Responsibilities</h3></td>
    <td><code>SR-04</code></td><td>Object-Level Authorization</td><td>Why only the order service knows whose ord_7Q2M9KX4 is</td></tr>
    <tr><td><code>SR-05</code></td><td>Gateway Bypass</td><td>What an internal caller can do when services trust blindly</td></tr>
    <tr><td><code>SR-06</code></td><td>Auth Service Outage</td><td>Whether to refuse everybody or let everybody in</td></tr>
    <tr><td><code>SR-07</code></td><td>Failures</td><td>An identity field a client could set, one new rule that stopped all 40</td></tr>
    <!-- Reference -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Check**: One key looked up or one signature verified
- [L1] **Order**: A chain that refuses the cheapest way first
- [L2] **Identity**: A signed statement about the caller for those behind
- [L3] **Service**: Code that no longer has to know what a key is
- [L4] **Trust border**: The network where that statement is believed
- [L5] **Organization**: One team that can stop 40 others

## Reference gateway
Key check, rate limit, size limit and access log for 40 services, 8 instances

## Running example
One request reaches the order service without passing the gateway
