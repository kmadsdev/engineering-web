<!-- NW-11.09 | plan | M -->
# Wi-Fi
`NW-11.09` [Networking](../../README.md) › Network Foundations › Local Networks

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Only one device may speak at a time, and nobody can hear a collision while talking. The page goes from a 9 µs slot to a stadium with 50,000 phones, and shows where the advertised speed goes.

**Needs**: [Ethernet & MAC Addresses](../ethernet-mac-addresses/README.md). **Leads to**: [Spectrum & Modulation (CDMA, OFDMA)](../../cellular-networks/spectrum-modulation/README.md), [DHCP](../dhcp/README.md), [Bandwidth, Latency, Jitter & Packet Loss](../../network-models/bandwidth-latency-jitter-packet-loss/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Medium Access -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Medium Access</h3></td>
    <td><code>MA-01</code></td><td>DIFS, Backoff & SIFS</td><td>The microseconds before and after every frame, on a time axis</td></tr>
    <tr><td><code>MA-02</code></td><td>Collision Avoidance (CSMA/CA)</td><td>Its own signal is a billion times louder than the other's</td></tr>
    <tr><td><code>MA-03</code></td><td>Hidden Stations & RTS/CTS</td><td>Two clients that can't hear each other, and what RTS and CTS cost</td></tr>
    <tr><td><code>MA-04</code></td><td>Airtime Fairness</td><td>How one old device at 6 Mbit/s slows everybody down</td></tr>
    <!-- Throughput -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Throughput</h3></td>
    <td><code>TH-05</code></td><td>PHY Rate Calculation</td><td>Width, streams, constellation and coding multiplied to 1201 Mbit/s</td></tr>
    <tr><td><code>TH-06</code></td><td>Frame Aggregation</td><td>Why sending 64 frames after one wait doubles the real speed</td></tr>
    <tr><td><code>TH-07</code></td><td>OFDMA Scheduling</td><td>What the access point gains by scheduling small packets together</td></tr>
    <tr><td><code>TH-08</code></td><td>Multi-Link Operation (Wi-Fi 7)</td><td>One connection over 5 and 6 GHz at once</td></tr>
    <!-- Association & Mobility -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Association & Mobility</h3></td>
    <td><code>AM-09</code></td><td>Association & 4-Way Handshake</td><td>Probe, authentication, association, 4-way handshake and DHCP with timestamps</td></tr>
    <tr><td><code>AM-10</code></td><td>Wi-Fi Roaming</td><td>Who decides to change access points, and why calls drop in the corridor</td></tr>
    <tr><td><code>AM-11</code></td><td>KRACK & FragAttacks</td><td>How replayed handshakes and frame aggregation broke the protection</td></tr>
    <!-- Deployment -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Deployment</h3></td>
    <td><code>DE-12</code></td><td>Channel Planning</td><td>3 clean channels at 2.4 GHz, 25 at 5 GHz, and radar that can take them away</td></tr>
    <tr><td><code>DE-13</code></td><td>Link-Layer Retries</td><td>Up to 7 or more retries by the radio, seen above as jitter</td></tr>
    <tr><td><code>DE-14</code></td><td>High-Density Design</td><td>Clients per cell, power turned down, slow rates switched off</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Wi-Fi Generation Table</td><td>Wi-Fi 4 to 7 with width, streams, constellation and top rate computed</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>IEEE 802.11, Vanhoef's papers and airtime measurements</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Slot**: 9 µs of listening before anyone speaks
- [L1] **Symbol**: 12.8 µs that carry up to 10 bits on each of 980 data tones
- [L2] **Frame**: A header with up to four addresses and an immediate acknowledgment
- [L3] **Airtime**: The only currency, shared by the fast and the slow
- [L4] **Access point**: A radio and a bridge to the wired network
- [L5] **Building**: Channels reused so that neighbors don't hear each other
- [L6] **Stadium**: Tens of thousands of clients and 3 usable bands

## Reference cell
One Wi-Fi 6 access point, 5 GHz, 80 MHz, 2 streams, 1201 Mbit/s link rate, 20 clients

## Running example
One 1500-byte packet from a phone, from waiting for silence to the acknowledgment 16 µs after its end
