<!-- NW-11.34 | plan | S -->
# Cell Handover
`NW-11.34` [Networking](../../README.md) › Network Foundations › Cellular Networks

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A phone measures its neighbors all the time and the network decides when to move it. The page follows 300 ms on a highway in which one tower hands a phone to another, with packets already on the way to the wrong one.

**Needs**: [Radio Access & Core Networks](../radio-access-core-networks/README.md). **Leads to**: [Connection Migration](../../udp-quic/connection-migration/README.md), [Wi-Fi](../../local-networks/wi-fi/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Handover Decision -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Handover Decision</h3></td>
    <td><code>HD-01</code></td><td>Neighbor Measurements</td><td>Signal strength along the 1200 m, and where the curves cross</td></tr>
    <tr><td><code>HD-02</code></td><td>Hysteresis & Time to Trigger</td><td>How two numbers prevent a phone from bouncing</td></tr>
    <tr><td><code>HD-03</code></td><td>Handover Failure Types</td><td>Three failures and the counters that tell them apart</td></tr>
    <!-- Handover Execution -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Handover Execution</h3></td>
    <td><code>HE-04</code></td><td>Handover Signaling</td><td>Message by message, with the gap in which nothing is received</td></tr>
    <tr><td><code>HE-05</code></td><td>Data Forwarding</td><td>Forwarding, sequence numbers and the end marker</td></tr>
    <tr><td><code>HE-06</code></td><td>Path Switch</td><td>Path switch in the core, after the phone already talks to B</td></tr>
    <!-- Effects & Special Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Effects & Special Cases</h3></td>
    <td><code>ES-07</code></td><td>TCP & Video During Handover</td><td>A jump in delay, a burst, and a congestion window that misreads it</td></tr>
    <tr><td><code>ES-08</code></td><td>High-Speed Rail & Satellite Handover</td><td>Everyone at once, and cells that move at 7.5 km/s</td></tr>
    <tr><td><code>ES-09</code></td><td>Cellular to Wi-Fi</td><td>Why this change breaks the IP address and that one doesn't</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>Handover Types</td><td>Break-before-make, dual active, conditional, with interruption times</td></tr>
    <tr><td><code>RF-11</code></td><td>Sources</td><td>3GPP TS 38.300, 38.331, 36.300 and drive-test studies</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Reference signal**: A known pattern, measured in dBm
- [L1] **Event**: Neighbor better by 3 dB for 160 ms
- [L2] **Command**: A message that names the new cell and its keys
- [L3] **Two sites**: One sends, one waits, both hold packets
- [L4] **Core**: The tunnel is moved to the new site
- [L5] **Train**: A thousand phones that hand over in the same second

## Reference drive
A phone at 120 km/h between sites A and B, 1200 m apart, hysteresis 3 dB, time to trigger 160 ms

## Running example
A video call that crosses the border between A and B at second 18 of the drive
