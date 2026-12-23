<!-- AD-07.61 | plan | M -->
# Per-Tenant Limits & Metering
`AD-07.61` [System Design](../../README.md) › Service Boundaries › Multi-Tenancy

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A limit needs a number now and may be a little wrong, an invoice needs it tomorrow and must be right. The page starts with one API call that adds 1 to two counters and ends with a dispute that is settled from raw records.

**Needs**: [Tenant Isolation (Silo, Pool, Bridge)](../tenant-isolation/README.md), [Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md). **Leads to**: [Subscriptions & Invoicing](../../../internet-platforms/money-movement/subscriptions-invoicing/README.md), [Token Bucket](../../../apis-backend/rate-limiting/token-bucket/README.md), [Cost Allocation & Showback](../../../cloud/finops/cost-allocation-showback/README.md), [Unit Economics](../../../cloud/finops/unit-economics/README.md), [Design an Ad Click Aggregator](../../hard-system-problems/design-an-ad-click-aggregator/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Counters -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Counters</h3></td>
    <td><code>CO-01</code></td><td>Limit Counter vs Billing Meter</td><td>Why one number can't serve both</td></tr>
    <tr><td><code>CO-02</code></td><td>Usage Record</td><td>The fields that make a dispute short</td></tr>
    <tr><td><code>CO-03</code></td><td>Usage Deduplication</td><td>Retries, duplicates and the key that removes them</td></tr>
    <!-- Limits -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Limits</h3></td>
    <td><code>LI-04</code></td><td>Rate, Quota, Concurrency & Size Limits</td><td>Four limits and the resource each protects</td></tr>
    <tr><td><code>LI-05</code></td><td>Plan Entitlements</td><td>Changing a customer's limit without a deploy</td></tr>
    <tr><td><code>LI-06</code></td><td>Soft & Hard Limits</td><td>What happens at 80, 100 and 120 %</td></tr>
    <tr><td><code>LI-07</code></td><td>Fail-Open Cost</td><td>Letting calls through, and the bill for it</td></tr>
    <!-- Billing Pipeline -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Billing Pipeline</h3></td>
    <td><code>BP-08</code></td><td>Usage Rollups</td><td>Rolling up hours without losing the raw ones</td></tr>
    <tr><td><code>BP-09</code></td><td>Late Usage Records</td><td>Usage from January that arrives in February</td></tr>
    <tr><td><code>BP-10</code></td><td>Invoice Reconciliation</td><td>Comparing gateway, meter and invoice</td></tr>
    <tr><td><code>BP-11</code></td><td>Cost-to-Serve</td><td>Database time, storage and traffic per customer</td></tr>
    <!-- Failures -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Failures</h3></td>
    <td><code>FA-12</code></td><td>Unprofitable Free Tier</td><td>One tenant, one unlimited export</td></tr>
    <tr><td><code>FA-13</code></td><td>Double-Billed Retries</td><td>How an SDK doubled a customer's usage</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Call**: Counted twice, for two purposes
- [L1] **Counter**: Fast, close, and allowed to be wrong
- [L2] **Usage record**: ID, tenant, quantity, time
- [L3] **Plan**: Numbers that sales promised
- [L4] **Invoice**: A sum that someone will check
- [L5] **Margin**: What the largest customer really costs

## Reference SaaS
Folha's API, 6,000 calls/s, 3 plans, 10,000 calls per month included, 0.4 cents per extra call

## Running example
Call number 10,001 of tenant 4711, from the gateway to a line of 0.4 cents on an invoice
