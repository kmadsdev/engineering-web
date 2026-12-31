<!-- NW-11.70 | plan | M -->
# Kernel Bypass (DPDK, XDP)
`NW-11.70` [Networking](../../README.md) › Traffic Delivery › High-Performance Servers

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

At 10 Gbit/s a small packet arrives every 67 ns, and the kernel needs several times that for one. The page counts cycles on each path, drops a flood in the driver, and ends with companies that filter attacks on ordinary servers.

**Needs**: [Kernel Network Stack](../../../operating-systems-virtualization/kernel-internals/kernel-network-stack/README.md), [eBPF](../../../operating-systems-virtualization/kernel-isolation/ebpf/README.md). **Leads to**: [Programmable Data Planes (P4)](../../network-hardware/programmable-data-planes/README.md), [DoS & DDoS Protection](../../../security/web-defenses/dos-ddos-protection/README.md), [Layer 4 vs Layer 7 Balancing](../../load-balancing/layer-4-vs-layer-7-balancing/README.md), [Data Processing Units (DPUs)](../../../hardware-silicon/specialized-chips/data-processing-units/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Packet Budget -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Packet Budget</h3></td>
    <td><code>PB-01</code></td><td>Cycles per Packet</td><td>Cycles per packet at 10, 25 and 100 Gbit/s</td></tr>
    <tr><td><code>PB-02</code></td><td>Kernel Path Cost</td><td>Interrupt, allocation, layers, copy and wake-up in cycles</td></tr>
    <!-- User-Space Drivers (DPDK) -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>User-Space Drivers (DPDK)</h3></td>
    <td><code>US-03</code></td><td>Descriptor Rings</td><td>Who owns a slot, and how one register write hands over 32</td></tr>
    <tr><td><code>US-04</code></td><td>Poll-Mode Drivers</td><td>Giving up interrupts, and a core that is hot when nothing happens</td></tr>
    <tr><td><code>US-05</code></td><td>Huge Pages & Buffer Pools</td><td>Avoiding page-table misses and locks for each packet</td></tr>
    <tr><td><code>US-06</code></td><td>Packet Batching</td><td>Throughput gained, and the microseconds that waiting adds</td></tr>
    <!-- In-Driver Processing (XDP) -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>In-Driver Processing (XDP)</h3></td>
    <td><code>DP-07</code></td><td>XDP Actions</td><td>Pass, drop, send back, redirect and abort before any allocation</td></tr>
    <tr><td><code>DP-08</code></td><td>XDP Packet Filters</td><td>The bounds check that the verifier insists on</td></tr>
    <tr><td><code>DP-09</code></td><td>AF_XDP</td><td>Packets into a program's memory with the driver still in charge</td></tr>
    <!-- Lost Kernel Functions -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Lost Kernel Functions</h3></td>
    <td><code>LK-10</code></td><td>User-Space Protocol Stacks</td><td>Everything that vanished, and who writes it again</td></tr>
    <tr><td><code>LK-11</code></td><td>Observability Loss</td><td>tcpdump, counters and firewalls that see nothing</td></tr>
    <tr><td><code>LK-12</code></td><td>NIC Partitioning</td><td>Splitting traffic between bypass and the normal kernel</td></tr>
    <!-- Use Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Use Cases</h3></td>
    <td><code>UC-13</code></td><td>DDoS Packet Dropping</td><td>Millions of packets per second and core, for four methods</td></tr>
    <tr><td><code>UC-14</code></td><td>Load Balancers & Trading Systems</td><td>Two users with opposite reasons, one rate and one delay</td></tr>
    <tr><td><code>UC-15</code></td><td>Kernel Path Sufficiency</td><td>Sizes and rates at which bypass changes nothing</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>Packet Path Comparison</td><td>iptables, XDP, AF_XDP, DPDK and RDMA in cycles, rate and lost features</td></tr>
    <tr><td><code>RF-17</code></td><td>Code Lab</td><td>The XDP filter with a counter map and a test run</td></tr>
    <tr><td><code>RF-18</code></td><td>Sources</td><td>The XDP paper of 2018, DPDK guides, Cloudflare and Meta engineering posts</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Cycle**: 201 of them per packet, a cache miss takes half
- [L1] **Descriptor**: 16 bytes in a ring that card and program share
- [L2] **Buffer**: Memory that is never freed, only reused
- [L3] **Batch**: 32 packets that share one cost
- [L4] **Core**: One that polls forever at 100 %
- [L5] **Host**: A server that acts as a router, filter or balancer
- [L6] **Edge**: Attacks dropped on every machine at once

## Reference host
One 3 GHz core, one 10 Gbit/s port, 14.88 million packets of 64 bytes per second, 201 cycles for each

## Running example
One UDP packet of 64 bytes that is dropped by a firewall rule, by XDP and by DPDK
