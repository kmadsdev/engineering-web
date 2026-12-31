<!-- NW-11.54 | plan | M -->
# WebRTC
`NW-11.54` [Networking](../../README.md) › Network Protocols › Other Protocols

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A call is a stream of small packets that are useless when late. The page follows 20 ms of speech from a microphone through encryption, network and jitter buffer to an ear, and shows how the sender guesses its bandwidth from tiny changes in delay.

**Needs**: [UDP](../../udp-quic/udp/README.md), [NAT Traversal (STUN, TURN, ICE)](../../udp-quic/nat-traversal/README.md). **Leads to**: [Group Call Servers (SFU, MCU)](../../../internet-platforms/telephony-text-messages/group-call-servers/README.md), [Design Video Conferencing (Zoom)](../../../system-design/hard-system-problems/design-video-conferencing/README.md), [Adaptive Streaming (HLS, DASH)](../adaptive-streaming/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Session Setup -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Session Setup</h3></td>
    <td><code>SS-01</code></td><td>SDP Offer & Answer</td><td>An SDP read line by line, from codec numbers to fingerprint</td></tr>
    <tr><td><code>SS-02</code></td><td>Port Multiplexing</td><td>How STUN, DTLS and RTP are told apart by the first byte</td></tr>
    <tr><td><code>SS-03</code></td><td>DTLS-SRTP</td><td>DTLS to SRTP, and what the fingerprint protects</td></tr>
    <tr><td><code>SS-04</code></td><td>Call Setup Time</td><td>Signaling, candidates, DTLS and first frame in ms</td></tr>
    <!-- Audio Transport -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Audio Transport</h3></td>
    <td><code>AT-05</code></td><td>RTP Packet Format</td><td>Sequence number, timestamp and source, with a real packet</td></tr>
    <tr><td><code>AT-06</code></td><td>Jitter Buffer</td><td>How it grows, shrinks, and stretches a vowel to hide it</td></tr>
    <tr><td><code>AT-07</code></td><td>Packet Loss Concealment</td><td>Concealment, error correction or resending, decided by round trip</td></tr>
    <tr><td><code>AT-08</code></td><td>Mouth-to-Ear Delay</td><td>150 ms split over ten stages</td></tr>
    <!-- Video Congestion Control -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Video Congestion Control</h3></td>
    <td><code>VC-09</code></td><td>Delay-Based Bandwidth Estimation</td><td>How arrival times reveal a queue before it drops anything</td></tr>
    <tr><td><code>VC-10</code></td><td>RTCP Feedback</td><td>What the receiver reports, and how often</td></tr>
    <tr><td><code>VC-11</code></td><td>Keyframe Requests</td><td>Why one lost packet can freeze a picture, and what a new start costs</td></tr>
    <tr><td><code>VC-12</code></td><td>Resolution & Frame Rate Adaptation</td><td>Who decides when bandwidth halves</td></tr>
    <!-- Extensions -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Extensions</h3></td>
    <td><code>EX-13</code></td><td>Data Channels</td><td>SCTP inside DTLS, ordered or not, with partial reliability</td></tr>
    <tr><td><code>EX-14</code></td><td>Media Servers</td><td>What changes for keys and bandwidth when an SFU sits in the middle</td></tr>
    <!-- Diagnosis -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Diagnosis</h3></td>
    <td><code>DI-15</code></td><td>getStats Metrics</td><td>Loss, jitter, freeze and round trip, and which one users notice</td></tr>
    <tr><td><code>DI-16</code></td><td>Call Failure Causes</td><td>Relay missing, UDP blocked, one-way audio, echo</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-17</code></td><td>Protocol Stack</td><td>From UDP to the JavaScript object, with one RFC each</td></tr>
    <tr><td><code>RF-18</code></td><td>Sources</td><td>RFC 8825 to 8834, 3550, 8888, the GCC paper and W3C specification</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Sample**: 48,000 per second and channel
- [L1] **RTP packet**: 12 bytes of header for 80 bytes of speech
- [L2] **Jitter buffer**: A few tens of ms that buy smoothness
- [L3] **Bandwidth estimate**: A guess renewed several times per second
- [L4] **Peer connection**: Keys, tracks and one path for everything
- [L5] **Signaling**: Your own server, which the standard leaves open
- [L6] **Service**: Thousands of calls and the relays behind them

## Reference call
Ana in São Paulo and Ben in Recife, 40 ms round trip, Opus at 32 kbit/s, video at 1.5 Mbit/s, 2 % loss for 10 s

## Running example
The word hello, cut into 20 ms packets, of which the third is lost
