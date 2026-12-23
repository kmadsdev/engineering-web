<!-- NW-13.29 | plan | M -->
# Service Quotas
`NW-13.29` [Cloud](../../README.md) › Cloud Services › Accounts & Access

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A quota is the provider's bulkhead with your name on it, and it's checked before any capacity is. The page starts at a bucket of API tokens that refills 20 times per second and at one vCPU counter, and ends at the recovery plan that failed because the second region had the quota of an empty account.

**Needs**: [Token Bucket](../../../apis-backend/rate-limiting/token-bucket/README.md), [Regions & Availability Zones](../../cloud-models/regions-availability-zones/README.md). **Leads to**: [Capacity Planning](../../../reliability-performance/performance-practice/capacity-planning/README.md), [Landing Zones & Account Structure](../landing-zones-account-structure/README.md), [Autoscaling Groups](../../compute/autoscaling-groups/README.md), [Failover Drills](../../../reliability-performance/disaster-recovery/failover-drills/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Quota Types -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Quota Types</h3></td>
    <td><code>QT-01</code></td><td>Rate Quotas vs Resource Quotas</td><td>Why one error goes away by waiting and the other never does</td></tr>
    <tr><td><code>QT-02</code></td><td>API Throttling</td><td>How a monitoring tool uses up the API for the deploy</td></tr>
    <tr><td><code>QT-03</code></td><td>Quota vs Capacity</td><td>Four combinations of allowed and available</td></tr>
    <!-- Purpose of Quotas -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Purpose of Quotas</h3></td>
    <td><code>PQ-04</code></td><td>Noisy Neighbor Protection</td><td>What one account could do to a shared control plane</td></tr>
    <tr><td><code>PQ-05</code></td><td>Soft & Hard Limits</td><td>Which numbers support can change, and which are in the design</td></tr>
    <tr><td><code>PQ-06</code></td><td>New Account Limits</td><td>Why a new account starts almost empty</td></tr>
    <!-- Quota Monitoring -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Quota Monitoring</h3></td>
    <td><code>QM-07</code></td><td>Quota Usage Alarms</td><td>Building an alarm when usage isn't published for every quota</td></tr>
    <tr><td><code>QM-08</code></td><td>Undocumented Limits</td><td>How a load test finds them, and how a thread limit stopped a region in 2020</td></tr>
    <tr><td><code>QM-09</code></td><td>Quota Increase Requests</td><td>What takes minutes, what takes days, and what a sales contact changes</td></tr>
    <!-- Quota Exhaustion -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Quota Exhaustion</h3></td>
    <td><code>QE-10</code></td><td>Standby Region Quotas</td><td>How a standby region fails its first real day</td></tr>
    <tr><td><code>QE-11</code></td><td>Account Sharding</td><td>When the way out is another account, and what that costs</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-12</code></td><td>Quota Inventory</td><td>25 quotas with usage, headroom and owner</td></tr>
    <tr><td><code>RF-13</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-14</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Token**: One API call, gone when it's made
- [L1] **Counter**: vCPUs, addresses, roles in use
- [L2] **Account and region**: The key under which every counter lives
- [L3] **Support case**: A human or a rule who says yes
- [L4] **Provider**: Capacity that must be bought months before
- [L5] **Continuity plan**: Assumptions about numbers nobody looked up

## Reference limits
mar-prod with 20,000 vCPU, 1,000 concurrent functions, 100 describe calls in the bucket

## Running example
Failover to the second region, stopped at instance 64 of 2,000
