<!-- AD-07.113 | plan | M -->
# Design Video Conferencing (Zoom)
`AD-07.113` [System Design](../../README.md) › System Design Practice Problems › Hard System Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is a deadline, a packet that comes late is worth nothing, so nothing waits and little is repeated. The page starts with 20 ms of sound in one packet and ends with a meeting across three continents that is carried by servers forwarding what they never look at.

**Needs**: [WebRTC](../../../networking/other-protocols/webrtc/README.md), [UDP](../../../networking/udp-quic/udp/README.md). **Leads to**: [Group Call Servers (SFU, MCU)](../../../internet-platforms/telephony-text-messages/group-call-servers/README.md), [NAT Traversal (STUN, TURN, ICE)](../../../networking/udp-quic/nat-traversal/README.md), [Bandwidth, Latency, Jitter & Packet Loss](../../../networking/network-models/bandwidth-latency-jitter-packet-loss/README.md), [Design a Live Streaming Platform (Twitch)](../design-a-live-streaming-platform/README.md), [Cascading Failures](../../../reliability-performance/failure-modes/cascading-failures/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Load Estimates -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Load Estimates</h3></td>
    <td><code>LE-01</code></td><td>Mesh, Mixer or Forwarder</td><td>9,900 streams, or 1 and a hot processor, or 2,500 copies</td></tr>
    <tr><td><code>LE-02</code></td><td>Bandwidth per Participant</td><td>25 small tiles and one large speaker, in Mbit/s</td></tr>
    <tr><td><code>LE-03</code></td><td>Mouth-to-Ear Budget</td><td>150 ms divided over camera, network, buffer and speaker</td></tr>
    <!-- Media Path -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Media Path</h3></td>
    <td><code>MP-04</code></td><td>Audio Packet Path</td><td>"Sorry" from Tokyo to Lisbon, with times</td></tr>
    <tr><td><code>MP-05</code></td><td>Simulcast & Scalable Layers</td><td>Three sizes sent, one chosen for each viewer</td></tr>
    <tr><td><code>MP-06</code></td><td>Jitter Buffer</td><td>Waiting 40 ms to hear without holes</td></tr>
    <tr><td><code>MP-07</code></td><td>Loss Recovery</td><td>Repeat, repair or hide, by the time that's left</td></tr>
    <tr><td><code>MP-08</code></td><td>Bandwidth Estimation</td><td>Noticing a full line before packets vanish</td></tr>
    <tr><td><code>MP-09</code></td><td>Active Speaker Selection</td><td>Who is large, and how to stop flickering</td></tr>
    <!-- Signalling & Placement -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Signalling & Placement</h3></td>
    <td><code>SP-10</code></td><td>Join Flow</td><td>From a link to a face in 2 s, with firewalls in between</td></tr>
    <tr><td><code>SP-11</code></td><td>Region & Server Choice</td><td>The first person decides, and the other 99 live with it</td></tr>
    <tr><td><code>SP-12</code></td><td>Cascaded Forwarders</td><td>One copy over the ocean instead of 40</td></tr>
    <tr><td><code>SP-13</code></td><td>Meeting State & API</td><td>Rooms, people and tracks with real values</td></tr>
    <tr><td><code>SP-14</code></td><td>Conferencing Diagram</td><td>Signaling, media, recording, phone</td></tr>
    <!-- Hard Edges -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Hard Edges</h3></td>
    <td><code>HE-15</code></td><td>Forwarder Failure Mid-Call</td><td>40 meetings that move within three seconds</td></tr>
    <tr><td><code>HE-16</code></td><td>End-to-End Encryption with a Forwarder</td><td>What the server still has to read</td></tr>
    <tr><td><code>HE-17</code></td><td>Webinar with 10,000 Viewers</td><td>The size at which a call becomes a broadcast</td></tr>
    <!-- Failures & Scale -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Failures & Scale</h3></td>
    <td><code>FS-18</code></td><td>Zoom Outage, 24 August 2020</td><td>A Monday of lessons and meetings that didn't start</td></tr>
    <tr><td><code>FS-19</code></td><td>Hourly Join Spike</td><td>30 times more joins in one minute, by calendar</td></tr>
    <tr><td><code>FS-20</code></td><td>Cost per Meeting Minute</td><td>Traffic is the bill, computed</td></tr>
    <tr><td><code>FS-21</code></td><td>Pandemic Growth</td><td>10 to 300 million participants per day within months, as Zoom reported</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-22</code></td><td>Formulas</td><td>Streams, bandwidth and delay with worked numbers</td></tr>
    <tr><td><code>RF-23</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Packet**: 20 ms of sound, about 160 bytes
- [L1] **Stream**: A camera in three sizes at once
- [L2] **Forwarder**: Copies packets, understands nothing
- [L3] **Meeting**: 100 in, 2,500 out
- [L4] **Path**: Three regions and a private line
- [L5] **Morning**: 09:00, when everybody meets

## Reference meeting
100 people on 3 continents, 25 tiles visible, 3 video sizes of 150, 500 and 1,500 kbit/s

## Running example
The word "sorry" from Tokyo, cut into packets of 20 ms, heard in Lisbon and São Paulo
