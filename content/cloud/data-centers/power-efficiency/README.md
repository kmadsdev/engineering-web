<!-- NW-13.44 | plan | M -->
# Power Efficiency (PUE)
`NW-13.44` [Cloud](../../README.md) › Inside a Cloud › Data Centers

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Every conversion and every fan takes its share before a processor sees any of it. The page follows one kilowatt from a 110 kV line to a 0.8 V rail and out again as warm air, and ends at a building that pays for 282 GWh per year and at claims about green energy that can be checked.

**Needs**: [Rack Power & Cooling](../../../hardware-silicon/server-design/rack-power-cooling/README.md), [Warehouse-Scale Computers](../../cloud-internals/warehouse-scale-computers/README.md). **Leads to**: [Region Planning](../region-planning/README.md), [Custom Cloud Processors (Graviton, Axion, Cobalt)](../../cloud-internals/custom-cloud-processors/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Power Delivery Chain -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Power Delivery Chain</h3></td>
    <td><code>PD-01</code></td><td>Substation Transformers</td><td>Two transformers of 40 MVA, what each loses, and why there are two</td></tr>
    <tr><td><code>PD-02</code></td><td>Conversion Losses</td><td>Multiplying the losses from 110 kV to 0.8 V</td></tr>
    <tr><td><code>PD-03</code></td><td>UPS Efficiency</td><td>What a double-converting UPS costs per year, and what replaced it</td></tr>
    <tr><td><code>PD-04</code></td><td>48-Volt Distribution</td><td>Why losses in a rack fall by a factor of 16 when voltage rises by 4</td></tr>
    <!-- Cooling -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Cooling</h3></td>
    <td><code>CO-05</code></td><td>Supply Air Temperature</td><td>What each degree of warmer supply air saves, and when server fans eat it up</td></tr>
    <tr><td><code>CO-06</code></td><td>Chiller Efficiency (COP)</td><td>Kilowatts of compressor per kilowatt of heat, from 5 to 35 degrees outside</td></tr>
    <tr><td><code>CO-07</code></td><td>Evaporative Cooling & WUE</td><td>Liters per kilowatt-hour against compressor power</td></tr>
    <tr><td><code>CO-08</code></td><td>Direct Liquid Cooling</td><td>Heat that is warm enough to use, or to reject without a chiller</td></tr>
    <tr><td><code>CO-09</code></td><td>London Heat Wave, July 2022</td><td>How a heat wave stopped cooling units and then servers in one zone</td></tr>
    <!-- PUE Measurement -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>PUE Measurement</h3></td>
    <td><code>PM-10</code></td><td>Meter Placement</td><td>How placement of a meter changes the result by hundredths</td></tr>
    <tr><td><code>PM-11</code></td><td>PUE After Server Upgrades</td><td>Why better servers can raise PUE while energy falls</td></tr>
    <tr><td><code>PM-12</code></td><td>Server Fan Accounting</td><td>What the ratio counts as useful although it only moves air</td></tr>
    <!-- Annual Energy & Carbon -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Annual Energy & Carbon</h3></td>
    <td><code>AE-13</code></td><td>Dollar Value of PUE</td><td>What a hundredth of PUE is worth per year for WSC-1</td></tr>
    <tr><td><code>AE-14</code></td><td>Annual vs Hourly Clean Energy Matching</td><td>Yearly certificates against hourly matching</td></tr>
    <tr><td><code>AE-15</code></td><td>Carbon-Aware Scheduling</td><td>Which jobs can wait for a cleaner hour, and how much that shifts</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>Loss Calculator</td><td>The chain as a script, with WSC-1 and an old server room</td></tr>
    <tr><td><code>RF-17</code></td><td>Glossary</td><td>PUE, WUE, CUE, economizer, free cooling</td></tr>
    <tr><td><code>RF-18</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Rail**: 0.8 V at hundreds of amperes, centimeters from the chip
- [L1] **Power supply**: 96 % efficient, but only near half load
- [L2] **Row**: UPS, transfer switch and breaker in line
- [L3] **Cooling loop**: Fans, pumps and sometimes a compressor
- [L4] **Substation**: High voltage in, 32.2 MW
- [L5] **Grid**: Hours with wind and hours with gas
- [L6] **Yearly report**: Energy, water and carbon with footnotes

## Reference building
WSC-1, 28 MW of IT load at a PUE of 1.15, 32.2 MW from the grid, 282 GWh per year

## Running example
One kilowatt that enters the substation, with its losses written down at each door
