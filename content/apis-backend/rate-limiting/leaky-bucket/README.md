<!-- ENG-14.54 | plan | M -->
# Leaky Bucket
`ENG-14.54` [Backend & APIs](../../README.md) › Traffic Policy › Rate Limiting

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Two different machines share this name. One is a queue that lets requests out at a fixed pace, the other only measures and refuses. The page goes from a drop every 10 ms to GCRA, which came from telephone networks and needs one number per customer.

**Needs**: [Token Bucket](../token-bucket/README.md). **Leads to**: [Fixed Window Counter](../fixed-window-counter/README.md), [Queue-Based Load Leveling](../../../system-design/scaling-techniques/queue-based-load-leveling/README.md), [Quality of Service (QoS)](../../../networking/routing/quality-of-service/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Variants -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Variants</h3></td>
    <td><code>VA-01</code></td><td>Leaky Bucket as a Queue</td><td>How 50 requests leave in 490 ms, and what the client feels meanwhile</td></tr>
    <tr><td><code>VA-02</code></td><td>Leaky Bucket as a Meter</td><td>Why the refusing form gives the same answers as a token bucket</td></tr>
    <tr><td><code>VA-03</code></td><td>Terminology</td><td>How RFCs, textbooks and NGINX use the word</td></tr>
    <!-- GCRA -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>GCRA</h3></td>
    <td><code>GC-04</code></td><td>Theoretical Arrival Time</td><td>Emission interval, tolerance and the theoretical arrival time</td></tr>
    <tr><td><code>GC-05</code></td><td>Token Bucket Equivalence</td><td>How 199 × 10 ms of tolerance equals a bucket of 200</td></tr>
    <tr><td><code>GC-06</code></td><td>Retry Time & Remaining Quota</td><td>How retry time and remaining calls fall out of one subtraction</td></tr>
    <tr><td><code>GC-07</code></td><td>ATM Origins</td><td>Why a telephone standard solved this decades earlier</td></tr>
    <!-- Traffic Shaping -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Traffic Shaping</h3></td>
    <td><code>TS-08</code></td><td>NGINX burst & nodelay</td><td>What three settings do to the same 50 requests</td></tr>
    <tr><td><code>TS-09</code></td><td>Queue Overflow</td><td>Why waiting longer than the client does is wasted work</td></tr>
    <tr><td><code>TS-10</code></td><td>Downstream Protection</td><td>How to keep 8 workers together under 100/s</td></tr>
    <tr><td><code>TS-11</code></td><td>Packet Pacing</td><td>Where the same even flow sits inside a network card and TCP</td></tr>
    <tr><td><code>TS-12</code></td><td>Failures</td><td>Queues that hid an overload, delays that ran into time limits</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Code Lab</td><td>Queue, meter and GCRA on the same arrivals</td></tr>
    <tr><td><code>RF-14</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Drop**: One request every 10 ms
- [L1] **Queue**: A line with an end, held in memory
- [L2] **Meter**: A level that falls with time and refuses at the rim
- [L3] **One timestamp**: The time at which the next request would be on time
- [L4] **Proxy**: A delay or a refusal, chosen by one word in a config
- [L5] **Downstream**: A bank or an old system that falls over at 101

## Reference flow
100 requests/s, so one every 10 ms, for a bank that accepts no bursts

## Running example
50 payments arrive in the same millisecond, and the last one waits 490 ms
