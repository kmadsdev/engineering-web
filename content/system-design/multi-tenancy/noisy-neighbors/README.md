<!-- AD-07.59 | plan | M -->
# Noisy Neighbors
`AD-07.59` [System Design](../../README.md) › Service Boundaries › Multi-Tenancy

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Sharing is cheap because not everyone needs the machine at once, until one does. The page starts with one worker thread that a single tenant holds for 40 seconds and ends with a fair schedule in which the heavy customer waits behind himself.

**Needs**: [Tenant Isolation (Silo, Pool, Bridge)](../tenant-isolation/README.md). **Leads to**: [Per-Tenant Limits & Metering](../per-tenant-limits-metering/README.md), [Bulkheads](../../../reliability-performance/resilience-patterns/bulkheads/README.md), [Shuffle Sharding](../../../reliability-performance/resilience-patterns/shuffle-sharding/README.md), [Quality of Service (QoS)](../../../networking/routing/quality-of-service/README.md), [Starvation](../../../low-level-design/concurrency-challenges/starvation/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Interference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Interference</h3></td>
    <td><code>IN-01</code></td><td>Bulk Import Delay</td><td>Following the wait of one invoice behind 2 M rows</td></tr>
    <tr><td><code>IN-02</code></td><td>FIFO Unfairness</td><td>One queue, one flood, computed</td></tr>
    <tr><td><code>IN-03</code></td><td>Shared Database Resources</td><td>Buffer cache, locks, autovacuum, connection slots</td></tr>
    <!-- Detection -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Detection</h3></td>
    <td><code>DE-04</code></td><td>Per-Tenant Latency</td><td>Why the average stays green while 7,999 suffer</td></tr>
    <tr><td><code>DE-05</code></td><td>Heavy Tenant Attribution</td><td>Naming the heavy tenant within one minute</td></tr>
    <!-- Fair Scheduling -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Fair Scheduling</h3></td>
    <td><code>FS-06</code></td><td>Per-Tenant Queues</td><td>Taking turns instead of taking numbers</td></tr>
    <tr><td><code>FS-07</code></td><td>Deficit Round Robin</td><td>Deficit round robin with small and huge jobs</td></tr>
    <tr><td><code>FS-08</code></td><td>Max-Min Fairness</td><td>What fair means when needs are different</td></tr>
    <tr><td><code>FS-09</code></td><td>Work-Conserving Shares</td><td>Fast alone, equal together, and how to take it back</td></tr>
    <tr><td><code>FS-10</code></td><td>Database Role & Statement Limits</td><td>Limits by statement, by role and by time</td></tr>
    <!-- Escalation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Escalation</h3></td>
    <td><code>ES-11</code></td><td>Job Chunking</td><td>2 M rows in pieces of 500, each going to the back</td></tr>
    <tr><td><code>ES-12</code></td><td>Dedicated Capacity</td><td>When the heavy tenant should move out</td></tr>
    <tr><td><code>ES-13</code></td><td>Global Throttle Misfire</td><td>How a global throttle punished everyone for one import</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Code Lab</td><td>One queue against fair queues, with waiting times per tenant</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Worker**: Held for 40 s by one tenant
- [L1] **Queue**: First come, first served, and why that's unfair
- [L2] **Share**: What a tenant may take when others want it too
- [L3] **Database**: Buffers, locks and disk that nobody rationed
- [L4] **Metric**: Latency per tenant, not per service
- [L5] **Price**: Fairness that customers can buy

## Reference SaaS
Folha, 8,000 tenants, 64 workers, 1 PostgreSQL, one tenant that imports 2 M rows on Mondays

## Running example
Monday 09:00, tenant 12 sends 2 M rows and tenant 4711 wants to print one invoice
