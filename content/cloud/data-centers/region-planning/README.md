<!-- NW-13.43 | plan | M -->
# Region Planning
`NW-13.43` [Cloud](../../README.md) › Inside a Cloud › Data Centers

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A region is a bet on demand that starts with a piece of land and a letter to a grid operator. The page starts at the megawatt and the liter that a site can promise, compares parcels, orders buildings one by one, and ends in year ten, when the last hall is full. What fails together inside a finished region is at NW-13.03.

**Needs**: [Regions & Availability Zones](../../cloud-models/regions-availability-zones/README.md), [Warehouse-Scale Computers](../../cloud-internals/warehouse-scale-computers/README.md). **Leads to**: [Power Efficiency (PUE)](../power-efficiency/README.md), [Sovereign Clouds](../sovereign-clouds/README.md), [Capacity Planning](../../../reliability-performance/performance-practice/capacity-planning/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Site Selection -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Site Selection</h3></td>
    <td><code>SS-01</code></td><td>Grid Connection Queue</td><td>How long a grid connection takes, and what can be built meanwhile</td></tr>
    <tr><td><code>SS-02</code></td><td>Parcel Scoring</td><td>Scoring land by flood plain, flight path, substation and soil</td></tr>
    <tr><td><code>SS-03</code></td><td>Dark Fiber Routes</td><td>How many separate routes nine buildings need between them</td></tr>
    <tr><td><code>SS-04</code></td><td>Water vs Electricity for Cooling</td><td>What a dry summer does to a site cooled by evaporation</td></tr>
    <!-- Demand Forecasting -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Demand Forecasting</h3></td>
    <td><code>DF-05</code></td><td>Construction Lead Times</td><td>Land, power, shell, servers and chips, each with its own clock</td></tr>
    <tr><td><code>DF-06</code></td><td>Overbuild vs Shortage Cost</td><td>The cost of 28 MW standing empty against customers sent away</td></tr>
    <tr><td><code>DF-07</code></td><td>Anchor Customers</td><td>How a large contract changes the plan and the risk</td></tr>
    <!-- Region Launch -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Region Launch</h3></td>
    <td><code>RL-08</code></td><td>Service Launch Order</td><td>What must run before a database can, and before a function can</td></tr>
    <tr><td><code>RL-09</code></td><td>Minimum Region Size</td><td>How a region with few hosts keeps enough spare for a lost zone</td></tr>
    <tr><td><code>RL-10</code></td><td>Region Bootstrapping</td><td>Circular dependencies when nothing is running yet</td></tr>
    <!-- Region Growth -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Region Growth</h3></td>
    <td><code>RG-11</code></td><td>Phased Construction</td><td>Which building comes next, and what stays empty in each one</td></tr>
    <tr><td><code>RG-12</code></td><td>Hardware Refresh</td><td>Replacing servers of year 3 while new ones still arrive</td></tr>
    <tr><td><code>RG-13</code></td><td>Zone Capacity Exhaustion</td><td>What happens when a zone can't grow, and how customers notice</td></tr>
    <tr><td><code>RG-14</code></td><td>Community Impact & Moratoriums</td><td>Noise, water, taxes and the moratorium in Dublin</td></tr>
    <!-- Customer Region Choice -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Customer Region Choice</h3></td>
    <td><code>CR-15</code></td><td>Region Selection Criteria</td><td>Latency, price, services, law and carbon weighed for one company</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>Planning Sheet</td><td>From forecast vCPU to servers, megawatts, buildings and dollars</td></tr>
    <tr><td><code>RF-17</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-18</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Megawatt**: A promise from the grid, the scarcest input
- [L1] **Parcel**: Flat, dry, and connected by two roads and four fibers
- [L2] **Building**: 28 MW that take about two years
- [L3] **Zone**: A distance chosen against floods and against latency
- [L4] **Region**: Demand, law, tax and a name on a map
- [L5] **Portfolio**: Buildings started for customers who haven't asked yet

## Reference region
REF-R1, 3 zones with 3 buildings each, 252 MW of IT load, 290 MW from the grid, first zone load in year 3, full in year 10

## Running example
The second building of zone B, from a purchase option on a field to its first paying VM
