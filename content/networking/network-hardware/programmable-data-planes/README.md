<!-- NW-11.27 | plan | M -->
# Programmable Data Planes (P4)
`NW-11.27` [Networking](../../README.md) › Network Foundations › Network Hardware

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

P4 lets the customer decide which headers a chip understands. The page writes a small balancer in it, fits it into the stages of a pipeline, and ends with why the fastest chip for it was canceled while the idea moved into NICs.

**Needs**: [Switching Chips & Forwarding Tables](../switching-chips-forwarding-tables/README.md). **Leads to**: [Kernel Bypass (DPDK, XDP)](../../high-performance-servers/kernel-bypass/README.md), [Layer 4 vs Layer 7 Balancing](../../load-balancing/layer-4-vs-layer-7-balancing/README.md), [Data Processing Units (DPUs)](../../../hardware-silicon/specialized-chips/data-processing-units/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- P4 Language -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>P4 Language</h3></td>
    <td><code>PL-01</code></td><td>Parser State Machines</td><td>Ethernet to IPv4 to TCP in 20 lines, and the bits it extracts</td></tr>
    <tr><td><code>PL-02</code></td><td>Match-Action Tables</td><td>What the program declares, and what the controller adds later</td></tr>
    <tr><td><code>PL-03</code></td><td>Language Restrictions</td><td>What was removed so that speed can be guaranteed</td></tr>
    <!-- Hardware Mapping -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Hardware Mapping</h3></td>
    <td><code>HM-04</code></td><td>Stage Allocation</td><td>Placing two tables and a register under dependency rules</td></tr>
    <tr><td><code>HM-05</code></td><td>Stateful Registers</td><td>One read and one write per packet, and algorithms that survive it</td></tr>
    <tr><td><code>HM-06</code></td><td>Compiler Resource Limits</td><td>Out of stages, memory or header bits, and the usual tricks</td></tr>
    <!-- Applications -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Applications</h3></td>
    <td><code>AP-07</code></td><td>In-Band Telemetry</td><td>Queue depth and time stamped into the packet by each switch</td></tr>
    <tr><td><code>AP-08</code></td><td>Load Balancing in Switches (SilkRoad)</td><td>Ten million connections in a switch, and the update race</td></tr>
    <tr><td><code>AP-09</code></td><td>In-Network Caching & Consensus</td><td>Research results, and the state limits behind them</td></tr>
    <!-- Ecosystem -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Ecosystem</h3></td>
    <td><code>EC-10</code></td><td>P4Runtime</td><td>Writing tables from outside, with roles and atomic batches</td></tr>
    <tr><td><code>EC-11</code></td><td>Tofino Cancellation</td><td>What a canceled chip in 2023 says about the market</td></tr>
    <tr><td><code>EC-12</code></td><td>P4 vs XDP vs NPL</td><td>The same rule in three languages, with rate and limits</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Code Lab</td><td>The balancer in P4 with a software switch and a test packet</td></tr>
    <tr><td><code>RF-14</code></td><td>Sources</td><td>The P4 paper of 2014, the P4-16 specification, RMT, SilkRoad and INT documents</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Field**: A header slice of any width, 9 bits or 48
- [L1] **Match-action table**: A key, an action and its parameters
- [L2] **Stage**: A slice of memory and arithmetic that runs in parallel
- [L3] **Pipeline**: Parser, stages, deparser, with no loops
- [L4] **Target**: A switch, a NIC, an FPGA or a kernel
- [L5] **Controller**: The program that fills the tables at run time
- [L6] **Network**: Devices that all speak one custom header

## Reference program
A layer 4 balancer in P4-16 with 12 stages, 1 virtual address, 64 backends and 100,000 flows

## Running example
A SYN to 198.51.100.80 passes the parser, one hash, two tables and the deparser
