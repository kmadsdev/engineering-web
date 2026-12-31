<!-- NW-11.08 | plan | M -->
# Switches & VLANs
`NW-11.08` [Networking](../../README.md) › Network Foundations › Local Networks

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A switch reads who sent each frame and remembers the port. The page goes from one row in that memory to campus networks split by 12-bit numbers, and to the day the memory is full and the switch shouts everything to everyone.

**Needs**: [Ethernet & MAC Addresses](../ethernet-mac-addresses/README.md), [ARP](../arp/README.md). **Leads to**: [Spanning Tree Protocol](../spanning-tree-protocol/README.md), [Software-Defined & Overlay Networks (VXLAN)](../../routing/software-defined-overlay-networks/README.md), [Switching Chips & Forwarding Tables](../../network-hardware/switching-chips-forwarding-tables/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- MAC Learning -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>MAC Learning</h3></td>
    <td><code>ML-01</code></td><td>Learning, Lookup & Flooding</td><td>Three steps per frame, traced with an empty table</td></tr>
    <tr><td><code>ML-02</code></td><td>MAC Aging & Moves</td><td>Why the laptop is unreachable until it speaks</td></tr>
    <tr><td><code>ML-03</code></td><td>MAC Table Hash Collisions</td><td>How a table of 32,768 entries overflows at 80 % load</td></tr>
    <tr><td><code>ML-04</code></td><td>MAC Flooding</td><td>How a small tool turns a switch back into a hub</td></tr>
    <!-- VLANs -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>VLANs</h3></td>
    <td><code>VL-05</code></td><td>802.1Q Tag</td><td>TPID 0x8100, priority, DEI and VLAN ID, bit by bit</td></tr>
    <tr><td><code>VL-06</code></td><td>Access, Trunk & Native VLANs</td><td>Who adds the tag, and what happens to a frame without one</td></tr>
    <tr><td><code>VL-07</code></td><td>Inter-VLAN Routing</td><td>Router on a stick against a switch with virtual interfaces</td></tr>
    <tr><td><code>VL-08</code></td><td>VLAN Double Tagging</td><td>How a second tag jumps to a VLAN it has no right to</td></tr>
    <!-- Switch Capacity -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Switch Capacity</h3></td>
    <td><code>SC-09</code></td><td>Store-and-Forward vs Cut-Through</td><td>12 µs or under 1 µs, and what happens to bad frames</td></tr>
    <tr><td><code>SC-10</code></td><td>Link Aggregation (LACP)</td><td>How LACP makes 2 cables one, and why a single flow stays on one</td></tr>
    <tr><td><code>SC-11</code></td><td>VLAN ID Limit</td><td>Why cloud providers ran out of VLANs and moved to VXLAN</td></tr>
    <!-- Campus Operations -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Campus Operations</h3></td>
    <td><code>CO-12</code></td><td>Broadcast Storms</td><td>Frames per second one minute after somebody closes a loop</td></tr>
    <tr><td><code>CO-13</code></td><td>MAC Table Tracing</td><td>Finding the port of a device from its address, with real output</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Glossary</td><td>Trunk, SVI, hybrid port and other words that vendors use differently</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>IEEE 802.1Q, 802.1AX and vendor table sizes</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Tag**: 4 bytes after the source address, 12 of their bits are the VLAN
- [L1] **Table row**: MAC, VLAN, port and an age of up to 300 s
- [L2] **Port**: Access strips the tag, trunk keeps it
- [L3] **Switch**: One table, shared buffers, no routing
- [L4] **VLAN**: A broadcast domain that isn't tied to a cable
- [L5] **Campus**: Hundreds of switches with the same VLAN plan

## Reference LAN
Two 48-port switches, VLAN 20 for staff and 30 for cameras, one 10 Gbit/s trunk, 32,768 MAC entries

## Running example
A laptop in VLAN 20 is unplugged from switch A and plugged into switch B while a download runs
