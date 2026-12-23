<!-- AD-07.114 | plan | M -->
# Design a Live Streaming Platform (Twitch)
`AD-07.114` [System Design](../../README.md) › System Design Practice Problems › Hard System Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is a crowd in step, millions who want the same two seconds of video in the same second. The page starts with one segment that is requested before it exists and ends with a final where the internet providers are the limit.

**Needs**: [Adaptive Streaming (HLS, DASH)](../../../networking/other-protocols/adaptive-streaming/README.md), [Request Coalescing](../../../reliability-performance/performance-practice/request-coalescing/README.md). **Leads to**: [Low-Latency Live Video](../../../internet-platforms/video-streaming/low-latency-live-video/README.md), [Origin Shielding](../../../networking/proxies-cdns/origin-shielding/README.md), [Design a Chat App (WhatsApp)](../../medium-system-problems/design-a-chat-app/README.md), [Encoding Ladders](../../../internet-platforms/video-streaming/encoding-ladders/README.md), [CDN Servers Inside Internet Providers](../../../networking/edge-networks/cdn-servers-inside-internet-providers/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Load Estimates -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Load Estimates</h3></td>
    <td><code>LE-01</code></td><td>Peak Egress</td><td>2 M viewers at 5 Mbit/s is 10 Tbit/s for one channel</td></tr>
    <tr><td><code>LE-02</code></td><td>Transcoding Fleet Size</td><td>100,000 channels in five qualities, or only the watched ones</td></tr>
    <!-- Live Path -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Live Path</h3></td>
    <td><code>LP-03</code></td><td>Ingest & Stream Keys</td><td>The nearest entrance, and a home line that drops</td></tr>
    <tr><td><code>LP-04</code></td><td>Real-Time Transcoding</td><td>A machine that may never be slower than reality</td></tr>
    <tr><td><code>LP-05</code></td><td>Segment & Playlist Packaging</td><td>A file that grows while it's being read</td></tr>
    <tr><td><code>LP-06</code></td><td>Glass-to-Glass Delay</td><td>5 s, divided over seven places</td></tr>
    <tr><td><code>LP-07</code></td><td>Chunked Low-Latency Delivery</td><td>Sending a segment before it's finished</td></tr>
    <!-- Synchronized Crowd -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Synchronized Crowd</h3></td>
    <td><code>SC-08</code></td><td>Live Edge Request Collapse</td><td>20,000 requests for a file that doesn't exist yet</td></tr>
    <tr><td><code>SC-09</code></td><td>Mid-Tier Cache Tree</td><td>From one origin to 2 M viewers in three steps</td></tr>
    <tr><td><code>SC-10</code></td><td>Follow Notifications & Arrival Spike</td><td>A star goes live, and 300,000 come in a minute</td></tr>
    <tr><td><code>SC-11</code></td><td>Viewer Counting</td><td>2 M, give or take, every few seconds</td></tr>
    <!-- Live Chat -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Live Chat</h3></td>
    <td><code>LC-12</code></td><td>Chat Fan-Out for Large Channels</td><td>500 messages per second that nobody can read</td></tr>
    <tr><td><code>LC-13</code></td><td>Chat Sampling & Slow Mode</td><td>Showing each viewer a part</td></tr>
    <tr><td><code>LC-14</code></td><td>Moderation in Seconds</td><td>Removing what 2 M already have on screen</td></tr>
    <!-- Architecture -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Architecture</h3></td>
    <td><code>AR-15</code></td><td>Stream Request Path</td><td>From camera to phone, with times</td></tr>
    <tr><td><code>AR-16</code></td><td>Channel, Stream & Segment Records</td><td>Rows and calls with real values</td></tr>
    <tr><td><code>AR-17</code></td><td>Live Platform Diagram</td><td>Video path and chat path, kept apart</td></tr>
    <tr><td><code>AR-18</code></td><td>Recording to On-Demand</td><td>The same segments, an hour later</td></tr>
    <!-- Failures & Scale -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Failures & Scale</h3></td>
    <td><code>FS-19</code></td><td>Transcoder Loss Mid-Stream</td><td>A two-second hole, and a second encoder in step</td></tr>
    <tr><td><code>FS-20</code></td><td>Netflix Tyson-Paul Fight, 2024</td><td>65 million streams at once, and the buffering they admitted</td></tr>
    <tr><td><code>FS-21</code></td><td>Cost per Viewer-Hour</td><td>Traffic against advertising</td></tr>
    <tr><td><code>FS-22</code></td><td>Hundred-Million-Viewer Events</td><td>Capacity booked by country, and quality lowered on purpose</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-23</code></td><td>Formulas</td><td>Egress, fan-out and delay with worked numbers</td></tr>
    <tr><td><code>RF-24</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Frame**: 33 ms of a game, not repeatable
- [L1] **Segment**: 2 s that everyone wants at once
- [L2] **Channel**: One in, five qualities out
- [L3] **Edge**: 20,000 viewers, one copy
- [L4] **Chat**: 2 M readers of a waterfall
- [L5] **Final**: 10 Tbit/s, for two hours

## Reference platform
100,000 live channels, 10 M viewers, the largest channel 2 M, 5 Mbit/s, 5 s behind reality

## Running example
A goal at 20:14:31 in one camera, and the neighbor who shouts before you see it
