<!-- AD-07.88 | plan | M -->
# Design a Distributed Rate Limiter
`AD-07.88` [System Design](../../README.md) › System Design Practice Problems › Easy System Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is the price of a shared number, exact and slow or quick and a little wrong. The page starts with two gateways that both read 99 and ends with a million decisions per second in which the error is a chosen percentage.

**Needs**: [Token Bucket](../../../apis-backend/rate-limiting/token-bucket/README.md), [Sliding Window Counter](../../../apis-backend/rate-limiting/sliding-window-counter/README.md). **Leads to**: [429 & Retry-After](../../../apis-backend/rate-limiting/429-retry-after/README.md), [Hot Keys](../../cache-operations/hot-keys/README.md), [Fail Open vs Fail Closed](../../../reliability-performance/resilience-patterns/fail-open-vs-fail-closed/README.md), [Per-Tenant Limits & Metering](../../multi-tenancy/per-tenant-limits-metering/README.md), [Gateway Offloading](../../../apis-backend/api-gateway/gateway-offloading/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Load Estimates -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Load Estimates</h3></td>
    <td><code>LE-01</code></td><td>Decision Rate & Counter Memory</td><td>Time budget, memory for 2 M counters, network</td></tr>
    <tr><td><code>LE-02</code></td><td>Limit Scopes</td><td>A customer's fairness against a server's life</td></tr>
    <!-- Shared Counter -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Shared Counter</h3></td>
    <td><code>SC-03</code></td><td>Check-then-Increment Race</td><td>The race, and the script that ends it</td></tr>
    <tr><td><code>SC-04</code></td><td>Central Counter per Request</td><td>One trip per request, and a store that sees everything</td></tr>
    <tr><td><code>SC-05</code></td><td>Token Leases</td><td>Leases from a central counter and the worst overshoot</td></tr>
    <tr><td><code>SC-06</code></td><td>Periodic Counter Sync</td><td>Syncing every 100 ms, with the error computed</td></tr>
    <tr><td><code>SC-07</code></td><td>Static Limit Division</td><td>Why dividing the limit fails for 60 gateways</td></tr>
    <tr><td><code>SC-08</code></td><td>Key-Owner Routing</td><td>Ownership by hash, and a dead owner</td></tr>
    <!-- Architecture -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Architecture</h3></td>
    <td><code>AR-09</code></td><td>Limiter Request Path</td><td>Key, rule, counter, answer, headers</td></tr>
    <tr><td><code>AR-10</code></td><td>Rule Distribution</td><td>40,000 rules that reach 200 gateways in seconds</td></tr>
    <tr><td><code>AR-11</code></td><td>Limiter Diagram</td><td>Local decision, shared counter, control plane</td></tr>
    <tr><td><code>AR-12</code></td><td>Regional vs Global Limits</td><td>One global limit, or three local ones</td></tr>
    <!-- Failures & Scale -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Failures & Scale</h3></td>
    <td><code>FS-13</code></td><td>Counter Store Outage</td><td>Open, closed, or a local guess</td></tr>
    <tr><td><code>FS-14</code></td><td>Attacker as Hot Key</td><td>An attack that is a hot key in your own store</td></tr>
    <tr><td><code>FS-15</code></td><td>Cloudflare Dashboard Outage, 12 September 2025</td><td>How a dashboard overloaded its own company's API</td></tr>
    <tr><td><code>FS-16</code></td><td>Cost per Million Decisions</td><td>Store, network and added latency</td></tr>
    <tr><td><code>FS-17</code></td><td>Kernel & Edge Counting</td><td>When the counting moves into the kernel and the edge</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-18</code></td><td>Code Lab</td><td>200 gateways, three strategies, overshoot measured</td></tr>
    <tr><td><code>RF-19</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Read and one write**: 99 plus 1, twice
- [L1] **Gateway**: 5,000 decisions per second, 100 µs each
- [L2] **Counter**: 40 bytes for one customer
- [L3] **Fleet**: 200 opinions about the same number
- [L4] **Region**: A counter 115 ms away
- [L5] **Promise**: "At most 100", give or take

## Reference API
200 gateways in 3 regions, 1 M requests/s, 2 M customers, limit of 100 requests/s per customer

## Running example
Customer 4711 sends 180 requests in one second, spread over 60 gateways
