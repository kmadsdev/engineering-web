<!-- NW-13.34 | plan | M -->
# Savings Plans & Reserved Capacity
`NW-13.34` [Cloud](../../README.md) › Cloud Cost › FinOps

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A commitment turns an hourly price into a loan: you owe the hour whether you use it or not. The page starts at one hour in which a discount is matched to running machines, one by one, finds the level where the next committed dollar stops paying, and ends at a three-year signature under a private agreement.

**Needs**: [Virtual Machines (EC2, Compute Engine)](../../compute/virtual-machines/README.md), [Cost Allocation & Showback](../cost-allocation-showback/README.md). **Leads to**: [Spot Instances](../spot-instances/README.md), [Rightsizing](../rightsizing/README.md), [Capacity Planning](../../../reliability-performance/performance-practice/capacity-planning/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Commitment Matching -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Commitment Matching</h3></td>
    <td><code>CM-01</code></td><td>Discount Application Order</td><td>In which order discounts are applied, and what is left over</td></tr>
    <tr><td><code>CM-02</code></td><td>Hourly Commitment Expiry</td><td>Why a promise can't be saved for the peak</td></tr>
    <!-- Commitment Sizing -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Commitment Sizing</h3></td>
    <td><code>CS-03</code></td><td>Break-Even Formula for Commitments</td><td>From a discount of 28 % to the hours a machine must run</td></tr>
    <tr><td><code>CS-04</code></td><td>Load Duration Curve</td><td>Finding the level for Marola with 730 hours and two discounts</td></tr>
    <tr><td><code>CS-05</code></td><td>Coverage vs Utilization</td><td>Two percentages that pull apart, and which one to trade away</td></tr>
    <tr><td><code>CS-06</code></td><td>One-Year vs Three-Year Terms</td><td>What the extra discount pays for not knowing the third year</td></tr>
    <!-- Commitment Types -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Commitment Types</h3></td>
    <td><code>CT-07</code></td><td>Spend, Instance & Resource Commitments</td><td>How the three kinds of promise react to a change of processor or region</td></tr>
    <tr><td><code>CT-08</code></td><td>Upfront Payment & Implied Interest</td><td>The interest rate hidden in the all-upfront price</td></tr>
    <tr><td><code>CT-09</code></td><td>On-Demand Capacity Reservations</td><td>Why a capacity reservation guarantees a launch and saves nothing</td></tr>
    <!-- Commitment Portfolio -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Commitment Portfolio</h3></td>
    <td><code>CP-10</code></td><td>Commitment Laddering</td><td>Buying in slices so that never everything ends together</td></tr>
    <tr><td><code>CP-11</code></td><td>Rightsizing Before Commitment</td><td>What happens when the order is reversed</td></tr>
    <tr><td><code>CP-12</code></td><td>Commitments During Migrations</td><td>Which promises can follow, be sold or be lost</td></tr>
    <!-- Enterprise Agreements -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Enterprise Agreements</h3></td>
    <td><code>EA-13</code></td><td>Committed Spend Discounts</td><td>Discount steps, shortfall payments and what a marketplace purchase counts</td></tr>
    <tr><td><code>EA-14</code></td><td>Commitment Shortfall</td><td>A renewal in which the buyer is 20 % below the promise</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Code Lab</td><td>The cheapest commitment for a year of hourly load, with a cost curve</td></tr>
    <tr><td><code>RF-16</code></td><td>Formulas</td><td>Break-even, effective rate, shortfall, implied interest</td></tr>
    <tr><td><code>RF-17</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-18</code></td><td>Sources</td><td>Price pages and terms, with their dates</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Matched hour**: A promise used up by the machines that save the most first
- [L1] **Break-even**: The share of hours a machine must run to deserve a promise
- [L2] **Load curve**: 730 hours sorted from the highest to the lowest
- [L3] **Portfolio**: Several promises that end in different months
- [L4] **Forecast**: Next year's architecture, guessed today
- [L5] **Agreement**: A yearly minimum that covers the whole company

## Reference load
Marola's compute, 6,000 vCPU at night, 12,000 on average, 20,000 at peak, $0.048 per vCPU hour at list

## Running example
The hour from 03:00 to 04:00, when 6,000 vCPU run and 7,500 were promised
