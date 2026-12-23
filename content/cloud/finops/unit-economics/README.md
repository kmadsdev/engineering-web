<!-- NW-13.37 | plan | M -->
# Unit Economics
`NW-13.37` [Cloud](../../README.md) › Cloud Cost › FinOps

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A bill that doubles is good or bad only when you know what else doubled. The page starts at the cost of one ticket order, service by service, separates what grows with orders from what doesn't, and ends at a gross margin that an investor reads and an engineer can move.

**Needs**: [Cost Allocation & Showback](../cost-allocation-showback/README.md). **Leads to**: [Rightsizing](../rightsizing/README.md), [Per-Tenant Limits & Metering](../../../system-design/multi-tenancy/per-tenant-limits-metering/README.md), [Capacity Planning](../../../reliability-performance/performance-practice/capacity-planning/README.md), [Specialist Clouds (Hetzner, CoreWeave)](../../providers/specialist-clouds/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Cost per Order -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Cost per Order</h3></td>
    <td><code>CP-01</code></td><td>Cost Breakdown by Service</td><td>Compute, data, storage, transfer and the rest for order 88,412,907</td></tr>
    <tr><td><code>CP-02</code></td><td>Conversion Rate & Wasted Requests</td><td>Who pays for 2,000 requests when 97 of 100 visitors leave</td></tr>
    <tr><td><code>CP-03</code></td><td>Fixed, Step & Variable Costs</td><td>Which part of the bill would remain at zero orders</td></tr>
    <!-- Unit Selection -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Unit Selection</h3></td>
    <td><code>US-04</code></td><td>Unit Metric Candidates</td><td>A unit that moves with both cost and value</td></tr>
    <tr><td><code>US-05</code></td><td>Marginal vs Average Cost</td><td>What the next order costs, and why pricing teams ask for that</td></tr>
    <tr><td><code>US-06</code></td><td>Free Tier Cost</td><td>Cost of users who will never pay</td></tr>
    <!-- Tenant Profitability -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Tenant Profitability</h3></td>
    <td><code>TP-07</code></td><td>Per-Tenant Database Cost</td><td>Attributing I/O without slowing the queries down</td></tr>
    <tr><td><code>TP-08</code></td><td>Unprofitable Tenants</td><td>A contract that loses money, found in the 99th percentile</td></tr>
    <!-- Unit Cost Trends -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Unit Cost Trends</h3></td>
    <td><code>UC-09</code></td><td>Economies of Scale</td><td>Which services get cheaper per order at ten times the orders, and which get dearer</td></tr>
    <tr><td><code>UC-10</code></td><td>Feature Cost Forecast</td><td>Seat previews by a model, in dollars per thousand views</td></tr>
    <tr><td><code>UC-11</code></td><td>Engineering Time vs Savings</td><td>When a month of work to save $3,000 per month is a mistake</td></tr>
    <tr><td><code>UC-12</code></td><td>Cloud Share of Gross Margin</td><td>What the cloud does to gross margin, and to what a company is worth</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Unit Sheet</td><td>Every service of Marola with its driver and its cents</td></tr>
    <tr><td><code>RF-14</code></td><td>Formulas</td><td>Unit cost, marginal cost, contribution, payback</td></tr>
    <tr><td><code>RF-15</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Filings and studies behind each comparison</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Request**: Milliseconds, bytes and rows, each with a price
- [L1] **Order**: About 2,000 requests, most of them from people who didn't buy
- [L2] **Customer**: A promoter with 40,000 orders, or with 12
- [L3] **Product line**: A margin of its own
- [L4] **Company**: Cloud as a share of revenue
- [L5] **Investor**: One line above gross profit

## Reference unit
Marola, 50 million orders and $1.0 M of cloud per month, $0.25 of revenue per order

## Running example
Order 88,412,907, two seats for a concert, priced from page view to refund
