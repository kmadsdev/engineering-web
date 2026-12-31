<!-- NW-11.55 | plan | M -->
# Adaptive Streaming (HLS, DASH)
`NW-11.55` [Networking](../../README.md) › Network Protocols › Other Protocols

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Video on the web is a list of small files and a program that picks among them. The page reads the list, simulates the choice for a phone in a tunnel, and ends with the servers that send most of the evening's internet traffic.

**Needs**: [HTTP/1.1](../../http-versions/http-1-1/README.md), [Bandwidth, Latency, Jitter & Packet Loss](../../network-models/bandwidth-latency-jitter-packet-loss/README.md). **Leads to**: [Encoding Ladders](../../../internet-platforms/video-streaming/encoding-ladders/README.md), [Low-Latency Live Video](../../../internet-platforms/video-streaming/low-latency-live-video/README.md), [Content Delivery Networks (CDNs)](../../proxies-cdns/content-delivery-networks/README.md), [Playback Quality Metrics](../../../internet-platforms/video-streaming/playback-quality-metrics/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Manifests & Segments -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Manifests & Segments</h3></td>
    <td><code>MS-01</code></td><td>HLS Playlists</td><td>Master, media, and the tags a player lives by</td></tr>
    <tr><td><code>MS-02</code></td><td>DASH Manifests</td><td>The same film as templates and timelines in XML</td></tr>
    <tr><td><code>MS-03</code></td><td>Fragmented MP4</td><td>Boxes of fragmented MP4, and one file for both formats</td></tr>
    <tr><td><code>MS-04</code></td><td>Keyframe Alignment</td><td>Why every quality must cut at the same instant</td></tr>
    <!-- Bitrate Adaptation -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Bitrate Adaptation</h3></td>
    <td><code>BA-05</code></td><td>Throughput-Based Adaptation</td><td>Why the last download predicts the next one badly</td></tr>
    <tr><td><code>BA-06</code></td><td>Buffer-Based Adaptation (BOLA)</td><td>Choosing from seconds in stock, with the curve of BOLA</td></tr>
    <tr><td><code>BA-07</code></td><td>Bandwidth Drop Simulation</td><td>40 s at 1 Mbit/s simulated for three algorithms</td></tr>
    <tr><td><code>BA-08</code></td><td>On-Off Traffic Pattern</td><td>How pauses between segments make TCP and the estimate wrong</td></tr>
    <tr><td><code>BA-09</code></td><td>Quality of Experience</td><td>Stall, switch and low quality, weighted against each other</td></tr>
    <!-- Delivery -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Delivery</h3></td>
    <td><code>DE-10</code></td><td>Segment Duration</td><td>2, 4 or 10 s, as start time against compression and requests</td></tr>
    <tr><td><code>DE-11</code></td><td>Streaming over HTTP</td><td>Caches, firewalls and the end of streaming servers</td></tr>
    <tr><td><code>DE-12</code></td><td>Live Edge Latency</td><td>How far behind reality a player sits, and which parts add up to it</td></tr>
    <tr><td><code>DE-13</code></td><td>Live Event Load</td><td>The same new segment requested by all within a second</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>HLS vs DASH</td><td>Lists, containers, encryption and devices</td></tr>
    <tr><td><code>RF-15</code></td><td>Code Lab</td><td>A simulator for the tunnel with throughput and buffer rules</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>RFC 8216, ISO/IEC 23009-1, the BBA and BOLA papers and traffic reports</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Keyframe**: The only place where a player may switch
- [L1] **Segment**: 4 s of film as one HTTP response
- [L2] **Playlist**: Text that names the segments of each quality
- [L3] **Buffer**: Seconds of film ahead, the player's only safety
- [L4] **Decision**: One choice per segment and per viewer
- [L5] **CDN**: The same small files for a million viewers
- [L6] **Evening**: More than half of a provider's traffic

## Reference stream
5 renditions of 0.4, 1.2, 2.5, 5 and 8 Mbit/s, 4 s segments, 30 s of buffer, 10 minutes of film

## Running example
A train passenger whose bandwidth falls from 12 to 1 Mbit/s for 40 s
