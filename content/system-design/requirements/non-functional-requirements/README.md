<!-- AD-07.02 | plan | M -->
# Non-Functional Requirements
`AD-07.02` [System Design](../../README.md) › Design Process › Requirements

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Two systems with the same features can cost 4,000 or 400,000 dollars a month, and the difference is written in these numbers. The page goes from the 300 ms one shopper waits to the budget line that a finance director signs.

**Needs**: [Functional Requirements](../functional-requirements/README.md). **Leads to**: [Quality Attribute Scenarios (ATAM)](../../architecture-records/quality-attribute-scenarios/README.md), [Service Level Objectives (SLOs)](../../../reliability-performance/reliability-targets/service-level-objectives/README.md), [Availability Math](../../../reliability-performance/reliability-targets/availability-math/README.md), [Tail Latency (p95, p99)](../../../reliability-performance/performance-laws/tail-latency/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Measurable Targets -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Measurable Targets</h3></td>
    <td><code>MT-01</code></td><td>Perceived Latency</td><td>Where 100 ms, 1 s and 10 s come from</td></tr>
    <tr><td><code>MT-02</code></td><td>Target, Window & Condition</td><td>Why "99.9 %" without a window means nothing</td></tr>
    <tr><td><code>MT-03</code></td><td>Percentiles vs Averages</td><td>How a 40 ms average hides a 3 s checkout</td></tr>
    <!-- Core Targets -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Core Targets</h3></td>
    <td><code>CT-04</code></td><td>Latency Budget</td><td>How 300 ms is split over five services and a database</td></tr>
    <tr><td><code>CT-05</code></td><td>Availability in Minutes</td><td>99.95 % is 21.6 minutes per month of 30 days, and who spends them</td></tr>
    <tr><td><code>CT-06</code></td><td>Durability vs Availability</td><td>Why losing an order and delaying an order are different promises</td></tr>
    <tr><td><code>CT-07</code></td><td>Tolerable Staleness</td><td>Stock that is 5 s old against a price that is 5 s old</td></tr>
    <tr><td><code>CT-08</code></td><td>Throughput Horizon</td><td>2,800 orders/min in which year</td></tr>
    <tr><td><code>CT-09</code></td><td>Cost per Order</td><td>The number that vetoes the elegant design</td></tr>
    <!-- Design Impact -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Design Impact</h3></td>
    <td><code>DI-10</code></td><td>Targets vs Design Options</td><td>A table of targets and the options each removes</td></tr>
    <tr><td><code>DI-11</code></td><td>Cost of an Extra Nine</td><td>What changes between 99.9 % and 99.99 %, in machines and in people</td></tr>
    <tr><td><code>DI-12</code></td><td>Conflicting Targets</td><td>Strong consistency across regions within 50 ms, and the speed of light</td></tr>
    <!-- Failures -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Failures</h3></td>
    <td><code>FA-13</code></td><td>Unmeasured Target</td><td>How a team defended 99.99 % for a year without a counter behind it</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Formulas</td><td>Serial and parallel availability, budgets, with worked numbers</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Wait**: A shopper looks at a spinner for 300 ms
- [L1] **Percentile**: 1 in 100 requests is slower than the target
- [L2] **Service**: Its share of the latency and of the failures
- [L3] **Chain**: Five services at 99.95 % give 99.75 %
- [L4] **Region**: What is still true when a zone is gone
- [L5] **Contract**: The number that costs money when it's missed

## Reference shop
Maré, checkout in 300 ms at p99, 99.95 % per month, 0 lost orders, 2,800 orders/min at peak

## Running example
The checkout target "fast and reliable" becomes six numbers, and two of them remove a design from the table
