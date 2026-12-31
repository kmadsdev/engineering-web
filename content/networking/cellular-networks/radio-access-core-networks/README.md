<!-- NW-11.33 | plan | M -->
# Radio Access & Core Networks
`NW-11.33` [Networking](../../README.md) › Network Foundations › Cellular Networks

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A phone's packet crosses a radio, a tunnel and a set of servers that know who pays. The page opens that tunnel byte by byte and ends with nationwide outages that began with one expired certificate or one flood of registrations.

**Needs**: [Cellular Generations (4G, 5G)](../cellular-generations/README.md). **Leads to**: [Cell Handover](../cell-handover/README.md), [Private Addresses & NAT](../../ip-addressing/private-addresses-nat/README.md), [Phone Networks (SIP, PSTN)](../../../internet-platforms/telephony-text-messages/phone-networks/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Radio Access Network -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Radio Access Network</h3></td>
    <td><code>RA-01</code></td><td>Radio, Distributed & Central Unit</td><td>How the base station was cut in three, and the delay each cut allows</td></tr>
    <tr><td><code>RA-02</code></td><td>Radio Protocol Stack</td><td>SDAP, PDCP, RLC, MAC, and who retransmits what</td></tr>
    <tr><td><code>RA-03</code></td><td>Open RAN</td><td>Splitting the box between vendors, and the interface that makes it hard</td></tr>
    <!-- Registration -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Registration</h3></td>
    <td><code>RE-04</code></td><td>Attach & Registration</td><td>Search, access, registration and session, with a time for each</td></tr>
    <tr><td><code>RE-05</code></td><td>SIM Authentication</td><td>Challenge and response from a shared key, and how 5G hides the identity</td></tr>
    <tr><td><code>RE-06</code></td><td>Paging</td><td>How the network finds a sleeping phone among 20,000 sites</td></tr>
    <!-- User Plane -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>User Plane</h3></td>
    <td><code>UP-07</code></td><td>GTP-U Tunnels</td><td>The tunnel ID that says whose packet this is</td></tr>
    <tr><td><code>UP-08</code></td><td>IP Address Anchoring</td><td>Why a phone keeps its address while it drives</td></tr>
    <tr><td><code>UP-09</code></td><td>Local Breakout</td><td>Core in one city, internet in another, and 30 ms of detour</td></tr>
    <!-- Core Network -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Core Network</h3></td>
    <td><code>CN-10</code></td><td>Service-Based Architecture</td><td>AMF, SMF, UPF and friends, and what 5G borrowed from the web</td></tr>
    <tr><td><code>CN-11</code></td><td>Roaming</td><td>Home and visited network, signaling firewalls and the old SS7 trust</td></tr>
    <!-- Outages -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Outages</h3></td>
    <td><code>OU-12</code></td><td>O2 & SoftBank Outages, December 2018</td><td>One expired certificate in a core node, tens of millions offline</td></tr>
    <tr><td><code>OU-13</code></td><td>Signaling Storms</td><td>When every phone registers again at the same time</td></tr>
    <tr><td><code>OU-14</code></td><td>Emergency Calls</td><td>What must still work when the core doesn't</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>4G & 5G Function Names</td><td>MME to AMF, HSS to UDM, and what moved</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>3GPP TS 23.501, 23.502, 38.401, 29.281 and regulators' outage reports</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **SIM**: A secret key that never leaves the chip
- [L1] **Radio unit**: Antennas and amplifiers on the mast
- [L2] **Baseband**: The scheduler that decides every half millisecond
- [L3] **Tunnel**: GTP-U on UDP port 2152, one per session
- [L4] **User plane**: The gateway where the phone gets its IP address
- [L5] **Control plane**: Servers for mobility, sessions, policy and subscribers
- [L6] **Operator**: Tens of thousands of sites and one database everybody needs
- [L7] **Country**: Emergency calls, payments and trains on the same core

## Reference operator
30 million subscribers, 20,000 sites, 4 core locations, 5G standalone, one phone with IMSI 724-99-0000000001

## Running example
A phone leaves airplane mode, registers, opens a session and loads photos.example
