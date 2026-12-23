<!-- NW-13.39 | plan | L -->
# Warehouse-Scale Computers
`NW-13.39` [Cloud](../../README.md) › Inside a Cloud › Cloud Internals

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

In a warehouse-scale computer the disk is a rack away, the bus is a fabric and something is always broken. The page starts at one server and the watts it draws at 30 % load, builds rack, row and hall with the bandwidth that connects them, and ends at the monthly cost of a building, where one percent of utilization is worth more than most optimizations.

**Needs**: [Spine-Leaf Topology](../../../networking/routing/spine-leaf-topology/README.md), [Rack Power & Cooling](../../../hardware-silicon/server-design/rack-power-cooling/README.md), [Tail Latency (p95, p99)](../../../reliability-performance/performance-laws/tail-latency/README.md). **Leads to**: [Power Efficiency (PUE)](../../data-centers/power-efficiency/README.md), [Region Planning](../../data-centers/region-planning/README.md), [Virtualization Offload (Nitro)](../virtualization-offload/README.md), [Correlated Failures](../../../reliability-performance/failure-modes/correlated-failures/README.md), [Google Cloud (GCP)](../../providers/google-cloud/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Storage & Latency Hierarchy -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Storage & Latency Hierarchy</h3></td>
    <td><code>SL-01</code></td><td>Latency Hierarchy</td><td>The table every engineer quotes, recomputed for WSC-1</td></tr>
    <tr><td><code>SL-02</code></td><td>Bandwidth Hierarchy</td><td>How bandwidth thins out from DRAM to the other hall</td></tr>
    <tr><td><code>SL-03</code></td><td>Server Power at Partial Load</td><td>Where 500 W go, and why idle isn't free</td></tr>
    <!-- Data Center Network -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Data Center Network</h3></td>
    <td><code>DC-04</code></td><td>Bisection Bandwidth</td><td>Cutting WSC-1 in half and counting the cables</td></tr>
    <tr><td><code>DC-05</code></td><td>Clos Topology</td><td>Counting switches, cables and optics of a Clos for WSC-1, at 1 to 1 and 3 to 1</td></tr>
    <tr><td><code>DC-06</code></td><td>Optical Circuit Switching</td><td>Optical circuits that change the topology of a running fabric</td></tr>
    <tr><td><code>DC-07</code></td><td>Storage Disaggregation</td><td>What makes a disk in another rack as good as a local one</td></tr>
    <!-- Hardware Failures -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Hardware Failures</h3></td>
    <td><code>HF-08</code></td><td>Annual Failure Rates</td><td>Expected disk, server, rack, switch and power failures, computed</td></tr>
    <tr><td><code>HF-09</code></td><td>Failure Domains & Replica Placement</td><td>Spreading replicas over the domains that fail together</td></tr>
    <tr><td><code>HF-10</code></td><td>Corrupt Execution Errors</td><td>Processor cores that miscalculate, and how a fleet finds them</td></tr>
    <tr><td><code>HF-11</code></td><td>Tail at Scale</td><td>What 1 slow server in 100 does to a query over 900</td></tr>
    <!-- Cluster Scheduling & Utilization -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Cluster Scheduling & Utilization</h3></td>
    <td><code>CS-12</code></td><td>Borg Scheduler</td><td>What a scheduler for 10,000 machines trades for utilization</td></tr>
    <tr><td><code>CS-13</code></td><td>Batch & Service Colocation</td><td>How search and nightly jobs share a server without hurting p99</td></tr>
    <tr><td><code>CS-14</code></td><td>Stranded Resources</td><td>CPU that can't be sold because the memory next to it is gone</td></tr>
    <tr><td><code>CS-15</code></td><td>Data Center Tax</td><td>A quarter of all cycles for copying, compressing, hashing and calls</td></tr>
    <tr><td><code>CS-16</code></td><td>Fleet-Wide Profiling</td><td>How sampling a few machines at a time shows where a building's cycles go</td></tr>
    <!-- Power Provisioning -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Power Provisioning</h3></td>
    <td><code>PP-17</code></td><td>Power Oversubscription</td><td>How much power can be oversold, and what happens at the limit</td></tr>
    <tr><td><code>PP-18</code></td><td>Power Capping</td><td>Milliseconds to minutes between an overload and an open breaker</td></tr>
    <tr><td><code>PP-19</code></td><td>Accelerator Rack Density</td><td>What 130 kW racks do to a hall made for 20 kW</td></tr>
    <!-- Building Economics -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Building Economics</h3></td>
    <td><code>BE-20</code></td><td>Cost per Watt</td><td>Construction, power and servers per month for WSC-1</td></tr>
    <tr><td><code>BE-21</code></td><td>Value of Utilization</td><td>What one percent more utilization is worth here, compared with a faster library</td></tr>
    <tr><td><code>BE-22</code></td><td>Server Lifetime</td><td>What longer life changes in failures, energy and reported profit</td></tr>
    <tr><td><code>BE-23</code></td><td>Building Size</td><td>Why size pays, and where it stops</td></tr>
    <!-- Reference -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-24</code></td><td>Code Lab</td><td>A year of failures and a cost model for WSC-1, with their output</td></tr>
    <tr><td><code>RF-25</code></td><td>Formulas</td><td>Bisection, tail at scale, cost per server month, energy proportionality</td></tr>
    <tr><td><code>RF-26</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-27</code></td><td>Timeline</td><td>From machine rooms to warehouses to AI halls</td></tr>
    <tr><td><code>RF-28</code></td><td>Sources</td><td>Books, papers and filings behind each number</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **DRAM row**: 100 ns away, or a thousand times that through a network stack
- [L1] **Server**: 500 W, of which too many are spent on waiting
- [L2] **Rack**: 40 servers, one switch, one shared fate
- [L3] **Fabric**: Any server to any server, at a price per bit
- [L4] **Cluster**: Tens of thousands of machines under one scheduler
- [L5] **Building**: 28 MW, and a part that breaks about every hour
- [L6] **Fleet**: Buildings that carry each other's work
- [L7] **Balance sheet**: Steel for 15 years, servers for 5 or 6

## Reference building
WSC-1, 56,000 servers of 500 W, 1,400 racks of 20 kW, 28 MW of IT load, built for 15 years

## Running example
One search for a ticket that touches 900 servers in 120 ms, while 6 of them are broken
