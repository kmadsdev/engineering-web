<!-- NW-11.22 | plan | M -->
# Software-Defined & Overlay Networks (VXLAN)
`NW-11.22` [Networking](../../README.md) › Network Foundations › Routing

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

An overlay puts the customer's whole frame inside a UDP packet with a 24-bit customer number. The page reads those 50 extra bytes, asks who knows where each machine lives, and ends with a control plane whose loss took a cloud's network down.

**Needs**: [Switches & VLANs](../../local-networks/switches-vlans/README.md), [Packet Encapsulation](../../network-models/packet-encapsulation/README.md). **Leads to**: [Virtual Private Cloud (VPC)](../../../cloud/cloud-networking/virtual-private-cloud/README.md), [Container Networking](../../../devops-platform/container-basics/container-networking/README.md), [Spine-Leaf Topology](../spine-leaf-topology/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Encapsulation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Encapsulation</h3></td>
    <td><code>EC-01</code></td><td>VXLAN Header</td><td>Inner frame, VXLAN, UDP, IP and Ethernet by offset</td></tr>
    <tr><td><code>EC-02</code></td><td>Virtual Network Identifier (VNI)</td><td>Two tenants' pings on one cable, and the 3 bytes that differ</td></tr>
    <tr><td><code>EC-03</code></td><td>Geneve, GRE & NVGRE</td><td>What a variable header buys, and what NICs can offload</td></tr>
    <!-- Overlay Control Plane -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Overlay Control Plane</h3></td>
    <td><code>OC-04</code></td><td>Flood & Learn</td><td>The first design, and why it needs multicast in the underlay</td></tr>
    <tr><td><code>OC-05</code></td><td>EVPN</td><td>MAC addresses announced by BGP, and a machine that moves with a sequence number</td></tr>
    <tr><td><code>OC-06</code></td><td>Centralized Mapping</td><td>Asking a mapping service on first packet, or pushing everything ahead</td></tr>
    <tr><td><code>OC-07</code></td><td>Virtual Machine Mobility</td><td>Who redirects them while the mapping is still wrong</td></tr>
    <!-- Software-Defined Networking -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Software-Defined Networking</h3></td>
    <td><code>SD-08</code></td><td>OpenFlow</td><td>Match and action tables, and why few networks run it as designed</td></tr>
    <tr><td><code>SD-09</code></td><td>Flow Caches in Virtual Switches</td><td>A slow path in software and a cache hit in nanoseconds</td></tr>
    <tr><td><code>SD-10</code></td><td>Overlay Offload</td><td>Why clouds moved the virtual switch onto its own card</td></tr>
    <tr><td><code>SD-11</code></td><td>B4 Wide-Area Network</td><td>How Google filled its long-distance links with a central scheduler</td></tr>
    <!-- Failure & Debugging -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Failure & Debugging</h3></td>
    <td><code>FD-12</code></td><td>Fail-Static Controllers</td><td>Fail static, and how long a network lives without its brain</td></tr>
    <tr><td><code>FD-13</code></td><td>Overlay Packet Capture</td><td>Inner and outer packet in one tcpdump, and which one was dropped</td></tr>
    <tr><td><code>FD-14</code></td><td>Encapsulation Cost</td><td>Throughput and CPU with and without checksum and segmentation offload</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Overlay Comparison</td><td>Header, ID bits, control plane and offload for five formats</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>RFC 7348, 8926, 7432, and the B4 and Andromeda papers</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **VNI**: 24 bits that name a tenant's network
- [L1] **Header**: 8 bytes behind UDP port 4789, 50 bytes of overhead in total
- [L2] **Virtual switch**: A flow cache in the hypervisor that wraps and unwraps
- [L3] **Mapping**: Which virtual machine lives behind which physical address
- [L4] **Controller**: A program that knows the intent and pushes the rules
- [L5] **Underlay**: A plain routed fabric that sees only hosts
- [L6] **Region**: Millions of virtual interfaces, changed every second

## Reference overlay
1000 hypervisors, 50,000 virtual machines, tenants 7001 and 7002 that both use 10.0.0.0/16, 9000-byte underlay

## Running example
Virtual machine 10.0.1.5 of tenant 7001 pings 10.0.2.9 on another host, while tenant 7002 owns the same addresses
