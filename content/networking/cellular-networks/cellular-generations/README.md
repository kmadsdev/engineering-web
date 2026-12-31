<!-- NW-11.31 | plan | M -->
# Cellular Generations (4G, 5G)
`NW-11.31` [Networking](../../README.md) › Network Foundations › Cellular Networks

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Each generation changed how phones share the air, and each promise was measured in a lab. The page computes the top speed of a 5G carrier from its resource blocks, then explains why the phone in your hand shows a tenth of it.

**Needs**: [Bandwidth, Latency, Jitter & Packet Loss](../../network-models/bandwidth-latency-jitter-packet-loss/README.md). **Leads to**: [Spectrum & Modulation (CDMA, OFDMA)](../spectrum-modulation/README.md), [Radio Access & Core Networks](../radio-access-core-networks/README.md), [Cellular IoT (NB-IoT, LTE-M)](../../../iot-edge/wireless-links/cellular-iot/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Peak Rate -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Peak Rate</h3></td>
    <td><code>PR-01</code></td><td>5G Peak Rate Calculation</td><td>273 blocks, 4 layers, 8 bits and the overhead, multiplied out</td></tr>
    <tr><td><code>PR-02</code></td><td>4G Peak Rate Calculation</td><td>100 blocks, and why more bandwidth did most of the work</td></tr>
    <tr><td><code>PR-03</code></td><td>Peak vs Median Speed</td><td>Distance, load, uplink and layers, removed one by one</td></tr>
    <!-- Generations -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Generations</h3></td>
    <td><code>GE-04</code></td><td>1G to 3G</td><td>Channels, time slots, codes, and voice as the only customer</td></tr>
    <tr><td><code>GE-05</code></td><td>All-IP 4G (LTE)</td><td>One IP network, and calls that had to be rebuilt on top</td></tr>
    <tr><td><code>GE-06</code></td><td>5G Service Classes (eMBB, URLLC, mMTC)</td><td>Broadband, machines and low latency, and which of them arrived</td></tr>
    <tr><td><code>GE-07</code></td><td>Non-Standalone 5G</td><td>A 5G symbol on the screen with a 4G core behind it</td></tr>
    <!-- Latency -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Latency</h3></td>
    <td><code>LA-08</code></td><td>Radio Wake-Up Delay</td><td>Radio wake-up in milliseconds, and why apps batch requests</td></tr>
    <tr><td><code>LA-09</code></td><td>End-to-End 5G Latency</td><td>Radio, core, internet and server on one time axis</td></tr>
    <!-- Operator Decisions -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Operator Decisions</h3></td>
    <td><code>OD-10</code></td><td>Frequency Bands</td><td>700 MHz for reach, 3.5 GHz for capacity, 26 GHz for a stadium</td></tr>
    <tr><td><code>OD-11</code></td><td>Network Slicing & Private 5G</td><td>A reserved share of the radio, and who pays for it</td></tr>
    <tr><td><code>OD-12</code></td><td>2G & 3G Shutdown</td><td>Lifts, cars and payment terminals that go silent</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Generation Table</td><td>Year, access method, bandwidth, slot, peak and typical rate</td></tr>
    <tr><td><code>RF-14</code></td><td>Glossary</td><td>gNB, NSA, carrier aggregation, numerology, mmWave</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>3GPP TS 38.306 and 36.306, ITU-R M.2410 and national speed measurements</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Resource element**: One tone for one symbol, up to 8 bits
- [L1] **Resource block**: 12 tones that are handed out together
- [L2] **Slot**: 1 ms in 4G, 0.5 ms at 3.5 GHz in 5G
- [L3] **Carrier**: 20 or 100 MHz that everyone in the cell shares
- [L4] **Phone**: Several carriers combined, limited by its battery
- [L5] **Operator**: Licenses, masts and two generations at once
- [L6] **Country**: Auctions worth billions, and a switch-off date for the old network

## Reference carriers
4G with 20 MHz at 1.8 GHz and 5G with 100 MHz at 3.5 GHz from the same mast, one phone 400 m away

## Running example
A 50 MB app update downloaded over 3G, 4G and 5G from the same bench
