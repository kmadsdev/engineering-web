<!-- AD-07.96 | plan | M -->
# Design a Video Platform (YouTube, Netflix)
`AD-07.96` [System Design](../../README.md) › System Design Practice Problems › Medium System Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is bytes, storage and traffic so large that they decide everything else. The page starts with one segment of 4 s and 2.5 MB and ends with copies placed inside internet providers, and a long tail of videos that nobody watches.

**Needs**: [Adaptive Streaming (HLS, DASH)](../../../networking/other-protocols/adaptive-streaming/README.md), [Content Delivery Networks (CDNs)](../../../networking/proxies-cdns/content-delivery-networks/README.md). **Leads to**: [Encoding Ladders](../../../internet-platforms/video-streaming/encoding-ladders/README.md), [CDN Servers Inside Internet Providers](../../../networking/edge-networks/cdn-servers-inside-internet-providers/README.md), [Playback Quality Metrics](../../../internet-platforms/video-streaming/playback-quality-metrics/README.md), [Design a Live Streaming Platform (Twitch)](../../hard-system-problems/design-a-live-streaming-platform/README.md), [Multipart Uploads](../../../data-storage/object-storage-features/multipart-uploads/README.md), [Design a Global CDN (Cloudflare)](../../infrastructure-platform-problems/design-a-global-cdn/README.md).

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
    <td><code>LE-01</code></td><td>Upload & Storage Volume</td><td>Storage per day in all qualities</td></tr>
    <tr><td><code>LE-02</code></td><td>Playback Traffic</td><td>The average traffic, and why the origin can't serve it</td></tr>
    <!-- Upload Pipeline -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Upload Pipeline</h3></td>
    <td><code>UP-03</code></td><td>Resumable Upload</td><td>Pieces, retries and resuming</td></tr>
    <tr><td><code>UP-04</code></td><td>Chunked Parallel Encoding</td><td>Ten minutes of video in one minute</td></tr>
    <tr><td><code>UP-05</code></td><td>Progressive Availability</td><td>Low quality first, the rest later</td></tr>
    <tr><td><code>UP-06</code></td><td>Processing Job Graph</td><td>Check, cut, encode, thumbnails, rights, and one that fails</td></tr>
    <!-- Playback -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Playback</h3></td>
    <td><code>PL-07</code></td><td>Playback Start Path</td><td>Manifest, first segment, license, in under a second</td></tr>
    <tr><td><code>PL-08</code></td><td>Client Quality Selection</td><td>Who decides about quality, and from which facts</td></tr>
    <tr><td><code>PL-09</code></td><td>Playback Server Steering</td><td>Steering a viewer to one of thousands of servers</td></tr>
    <!-- Popularity Tiers -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Popularity Tiers</h3></td>
    <td><code>PT-10</code></td><td>Codec Choice by Popularity</td><td>Different codecs and copies for different titles</td></tr>
    <tr><td><code>PT-11</code></td><td>Long-Tail Storage</td><td>What to keep of a video that nobody opened in two years</td></tr>
    <tr><td><code>PT-12</code></td><td>Off-Peak Cache Fill</td><td>Netflix places tomorrow's films, YouTube can't</td></tr>
    <!-- Architecture -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Architecture</h3></td>
    <td><code>AR-13</code></td><td>Video Tables, API & Diagram</td><td>Video, rendition, segment, view, with real values</td></tr>
    <tr><td><code>AR-14</code></td><td>View Counting</td><td>Why the number under a video stops for a while</td></tr>
    <tr><td><code>AR-15</code></td><td>Resume Position Writes</td><td>A small write every 10 s from every viewer</td></tr>
    <!-- Failures & Scale -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Failures & Scale</h3></td>
    <td><code>FS-16</code></td><td>YouTube Playback Outage, November 2020</td><td>A site that loads and a player that doesn't</td></tr>
    <tr><td><code>FS-17</code></td><td>Cost per Hour Watched</td><td>Traffic, storage and encoding, computed</td></tr>
    <tr><td><code>FS-18</code></td><td>Netflix Open Connect & YouTube VCU</td><td>Open Connect, own chips, encoding per title</td></tr>
    <tr><td><code>FS-19</code></td><td>ISP Capacity Limits</td><td>When the internet provider is the limit</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-20</code></td><td>Formulas</td><td>Storage, traffic and cost with worked numbers</td></tr>
    <tr><td><code>RF-21</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Segment**: 4 s at 5 Mbit/s is 2.5 MB
- [L1] **Video**: 6 qualities times 150 segments
- [L2] **Job**: A chunk that any machine can encode
- [L3] **Viewer**: A buffer that must not run dry
- [L4] **Title**: 9 views or 90 million
- [L5] **Network**: Hundreds of terabits per second

## Reference platform
500 hours uploaded per minute, 1 B hours watched per day, 6 qualities, segments of 4 s

## Running example
A birthday video of 10 minutes, watched by 9 people, and a music video watched by 90 million
