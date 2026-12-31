<!-- NW-11.24 | plan | M -->
# Quality of Service (QoS)
`NW-11.24` [Networking](../../README.md) › Network Foundations › Routing

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

QoS creates no bandwidth, it only chooses the victims. The page goes from 6 bits in a header to queues that keep a call clear during a backup, and ends at the border where the next network ignores the bits.

**Needs**: [Bandwidth, Latency, Jitter & Packet Loss](../../network-models/bandwidth-latency-jitter-packet-loss/README.md), [IPv4 & IPv6](../../ip-addressing/ipv4-ipv6/README.md). **Leads to**: [Congestion Control (CUBIC, BBR)](../../tcp/congestion-control/README.md), [Wide-Area Links (MPLS, SD-WAN)](../wide-area-links/README.md), [Token Bucket](../../../apis-backend/rate-limiting/token-bucket/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Classification -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Classification</h3></td>
    <td><code>CL-01</code></td><td>DSCP Marking</td><td>EF 46, AF31, CS0 and the values inside the old TOS byte</td></tr>
    <tr><td><code>CL-02</code></td><td>Trust Boundaries</td><td>Trust at the edge, and the laptop that calls everything voice</td></tr>
    <!-- Queueing & Scheduling -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Queueing & Scheduling</h3></td>
    <td><code>QS-03</code></td><td>Queueing Delay by Class</td><td>41 ms in one queue, under 1 ms with two, computed</td></tr>
    <tr><td><code>QS-04</code></td><td>Priority & Fair Queues</td><td>Strict, weighted and deficit round robin, with bytes per turn</td></tr>
    <tr><td><code>QS-05</code></td><td>Class Starvation</td><td>How a priority class without a limit silences the rest</td></tr>
    <tr><td><code>QS-06</code></td><td>Serialization on Slow Links</td><td>Why priority can't recall a packet that already started</td></tr>
    <!-- Active Queue Management -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Active Queue Management</h3></td>
    <td><code>AQ-07</code></td><td>Policing & Shaping</td><td>A bucket that drops against a bucket that delays, on one time axis</td></tr>
    <tr><td><code>AQ-08</code></td><td>Random Early Detection (RED)</td><td>Random early drops that needed five parameters nobody knew</td></tr>
    <tr><td><code>AQ-09</code></td><td>CoDel & fq_codel</td><td>Controlling the time in the queue, 5 ms, instead of its length</td></tr>
    <tr><td><code>AQ-10</code></td><td>ECN Marking</td><td>A bit that says slow down without killing the packet</td></tr>
    <tr><td><code>AQ-11</code></td><td>Low-Latency Service (L4S)</td><td>A second queue for senders that react within one round trip</td></tr>
    <!-- QoS Across Domains -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>QoS Across Domains</h3></td>
    <td><code>QA-12</code></td><td>Interdomain QoS</td><td>Why nobody honors foreign marks, with payment and neutrality rules</td></tr>
    <tr><td><code>QA-13</code></td><td>Data Center Traffic Classes</td><td>Eight queues, storage traffic, and pause that spreads</td></tr>
    <tr><td><code>QA-14</code></td><td>Overprovisioning vs Prioritization</td><td>The load at which each one is cheaper</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>DSCP Table</td><td>Names, bits, decimal values and usual use</td></tr>
    <tr><td><code>RF-16</code></td><td>tc & fq_codel Lab</td><td>A bottleneck in network namespaces, before and after fq_codel</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>RFC 2474, 2475, 8290, 9330 and the CoDel article</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **DSCP**: 6 bits in the second byte of the IP header
- [L1] **Queue**: A list per class in front of the same wire
- [L2] **Scheduler**: The rule that picks the next packet every few microseconds
- [L3] **Link**: Work-conserving, so a class can borrow what others leave
- [L4] **Domain**: Every router inside one company obeys the marks
- [L5] **Border**: The next network erases or ignores them

## Reference uplink
50 Mbit/s with 200 voice packets per second in class EF, one backup without limit, 256 KB of buffer

## Running example
One voice packet of 200 bytes arrives behind 170 full-size backup packets
