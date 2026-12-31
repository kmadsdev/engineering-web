<!-- NW-11.01 | plan | S -->
# OSI Model
`NW-11.01` [Networking](../../README.md) › Network Foundations › Network Models

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Seven layers are a way to say who reads which bytes. The page takes one captured frame, gives every byte to the layer that owns it, and ends with the devices, teams and products that are named after a layer number.

**Leads to**: [TCP/IP Model](../tcp-ip-model/README.md), [Packet Encapsulation](../packet-encapsulation/README.md), [Layer 4 vs Layer 7 Balancing](../../load-balancing/layer-4-vs-layer-7-balancing/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Layer Mapping -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Layer Mapping</h3></td>
    <td><code>LM-01</code></td><td>Frame Dissection by Layer</td><td>Which layer owns byte 0, byte 14, byte 34 and byte 54</td></tr>
    <tr><td><code>LM-02</code></td><td>Service Contracts Between Layers</td><td>What layer N may assume about N-1, and what it must not know</td></tr>
    <!-- Limits of the Model -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Limits of the Model</h3></td>
    <td><code>LI-03</code></td><td>Protocols Between Layers (TLS, ARP, MPLS)</td><td>Why TLS, ARP, MPLS and QUIC fit no single layer</td></tr>
    <tr><td><code>LI-04</code></td><td>Layer Violations</td><td>NAT, checksum offload and TCP splitting, and what each one broke later</td></tr>
    <tr><td><code>LI-05</code></td><td>Session & Presentation Layers</td><td>Where session and presentation went after the OSI protocols lost to TCP/IP</td></tr>
    <!-- Layer Numbers in Practice -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Layer Numbers in Practice</h3></td>
    <td><code>LN-06</code></td><td>L3, L4 & L7 Terminology</td><td>How switches, firewalls and balancers got their layer numbers</td></tr>
    <tr><td><code>LN-07</code></td><td>Bottom-Up Fault Isolation</td><td>One command per layer that proves the layer below is fine</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Layer Table</td><td>Unit, address, device and command for every layer</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>ISO/IEC 7498-1, Zimmermann 1980, and the RFCs that ignored it</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Symbol**: A voltage or light level that means one or more bits, layer 1
- [L1] **Frame**: 14 header bytes that only the next device reads, layer 2
- [L2] **Packet**: 20 header bytes that every router reads, layer 3
- [L3] **Segment**: Ports and sequence numbers that only the two ends read, layer 4
- [L4] **Message**: Bytes that only the application understands, layers 5 to 7
- [L5] **Organization**: Switch, network, platform and product teams split along the same lines

## Reference frame
One 571-byte TLS ClientHello frame on Ethernet, IPv4 and TCP, every byte assigned to a layer

## Running example
A page on port 443 doesn't load, and seven commands walk from link light to HTTP status until one layer is guilty
