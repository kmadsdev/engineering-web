<!-- NW-11.26 | plan | L -->
# Switching Chips & Forwarding Tables
`NW-11.26` [Networking](../../README.md) › Network Foundations › Network Hardware

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A CPU waits 100 ns for one read from memory, and in that time a switching chip decides about hundreds of packets. The page goes from a TCAM cell that compares three values at once, through parser, tables and shared buffer, to the few chips that move most of the traffic of the cloud.

**Needs**: [Routing Tables](../../routing/routing-tables/README.md), [Switches & VLANs](../../local-networks/switches-vlans/README.md). **Leads to**: [Programmable Data Planes (P4)](../programmable-data-planes/README.md), [Spine-Leaf Topology](../../routing/spine-leaf-topology/README.md), [Optical Links & Transceivers](../optical-links-transceivers/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Performance Budget -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Performance Budget</h3></td>
    <td><code>PB-01</code></td><td>Packet Rate</td><td>12.8 Tbit/s in 64-byte and 1500-byte packets, computed</td></tr>
    <tr><td><code>PB-02</code></td><td>ASIC vs CPU Forwarding</td><td>One cache miss lasts longer than the whole budget</td></tr>
    <!-- Packet Pipeline -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Packet Pipeline</h3></td>
    <td><code>PP-03</code></td><td>SerDes, Clock Recovery & FEC</td><td>256 serial lanes of 50 Gbit/s, clock recovery and FEC before any logic</td></tr>
    <tr><td><code>PP-04</code></td><td>Packet Parser</td><td>A state machine that finds the headers in the first 128 bytes</td></tr>
    <tr><td><code>PP-05</code></td><td>Match-Action Stages</td><td>Port, VLAN, MAC, route, access list, and the bits they pass along</td></tr>
    <tr><td><code>PP-06</code></td><td>Header Rewriting</td><td>New MACs, TTL, VLAN and tunnel header while the payload waits elsewhere</td></tr>
    <!-- Lookup Memory -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Lookup Memory</h3></td>
    <td><code>LM-07</code></td><td>Exact-Match Hash Tables</td><td>Four-way buckets, collisions, and tables that fill at 90 %</td></tr>
    <tr><td><code>LM-08</code></td><td>TCAM</td><td>Every row compared in one cycle, paid for in area and watts</td></tr>
    <tr><td><code>LM-09</code></td><td>Algorithmic Longest Prefix Match</td><td>How a million routes fit in SRAM with algorithmic tries</td></tr>
    <tr><td><code>LM-10</code></td><td>Unified Forwarding Tables</td><td>One memory carved into hosts, routes or MACs by a boot profile</td></tr>
    <tr><td><code>LM-11</code></td><td>Next-Hop Groups</td><td>Why changing one pointer moves 100,000 routes at once</td></tr>
    <!-- Buffers & Queues -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Buffers & Queues</h3></td>
    <td><code>BQ-12</code></td><td>Shared Packet Buffers</td><td>Cells, dynamic thresholds, and one busy port that takes from all</td></tr>
    <tr><td><code>BQ-13</code></td><td>Buffer Sizing</td><td>What a small buffer asks of TCP</td></tr>
    <tr><td><code>BQ-14</code></td><td>Virtual Output Queues</td><td>How chassis switches avoid blocking at the input</td></tr>
    <tr><td><code>BQ-15</code></td><td>Deep vs Shallow Buffers</td><td>Gigabytes for a long link, megabytes for a rack</td></tr>
    <!-- Switch Software -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Switch Software</h3></td>
    <td><code>SS-16</code></td><td>Switch Abstraction Interface (SAI)</td><td>Kernel route, orchestrator, driver interface, chip, and the lag between</td></tr>
    <tr><td><code>SS-17</code></td><td>Hardware & Software Table Drift</td><td>Packets lost with every protocol healthy</td></tr>
    <tr><td><code>SS-18</code></td><td>Forwarding Table Exhaustion</td><td>What a chip does with route number limit plus one</td></tr>
    <tr><td><code>SS-19</code></td><td>Soft Errors & Parity</td><td>Parity errors in tables, and the packet drop that no counter explains</td></tr>
    <!-- Silicon Market & Telemetry -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Silicon Market & Telemetry</h3></td>
    <td><code>SM-20</code></td><td>Switching Capacity Growth</td><td>From 0.64 to 102.4 Tbit/s, with process, lanes and watts</td></tr>
    <tr><td><code>SM-21</code></td><td>Merchant vs Custom Silicon</td><td>Why clouds buy the same chip and write their own system</td></tr>
    <tr><td><code>SM-22</code></td><td>Mirroring, Sampling & Telemetry</td><td>What a chip can tell about a queue that lasted 50 µs</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-23</code></td><td>Latency Budget</td><td>Nanoseconds from first bit in to first bit out</td></tr>
    <tr><td><code>RF-24</code></td><td>Glossary</td><td>ASIC, SerDes, radix, SAI, cut-through, MMU</td></tr>
    <tr><td><code>RF-25</code></td><td>Sources</td><td>Vendor datasheets, SONiC and SAI documentation, and papers on shared buffers</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **TCAM cell**: A bit that can be 0, 1 or don't care
- [L1] **Table**: Exact, longest-match or wildcard, each in its own memory
- [L2] **Pipeline stage**: One lookup and one action per clock
- [L3] **Buffer**: 64 MB for 12.8 Tbit/s, which is 40 µs
- [L4] **Chip**: Tens of billions of transistors around the serial links
- [L5] **Box**: Chip, small CPU, fans, power and optics
- [L6] **Operating system**: Software that turns routes into table entries
- [L7] **Industry**: A handful of chip families in most clouds

## Reference switch
32 ports of 400 Gbit/s, 12.8 Tbit/s, one chip with 64 MB of shared buffer, 1 RU

## Running example
One 1500-byte packet to 10.20.7.200 that enters port 3 and leaves port 27 about 700 ns later
