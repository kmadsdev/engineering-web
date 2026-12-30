<!-- ENG-14.56 | plan | M -->
# Sliding Window Counter
`ENG-14.56` [Backend & APIs](../../README.md) › Traffic Policy › Rate Limiting

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

An exact limit over the last 60 s needs every timestamp. Two counters and one multiplication come close for a tiny part of the memory. The page goes from that multiplication to an edge network that limits millions of addresses with it.

**Needs**: [Fixed Window Counter](../fixed-window-counter/README.md). **Leads to**: [429 & Retry-After](../429-retry-after/README.md), [Design a Distributed Rate Limiter](../../../system-design/easy-system-problems/design-a-distributed-rate-limiter/README.md), [DoS & DDoS Protection](../../../security/web-defenses/dos-ddos-protection/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Algorithm -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Algorithm</h3></td>
    <td><code>AL-01</code></td><td>Sliding Window Log</td><td>How a sorted set answers how many in the last 60 s, and what it costs</td></tr>
    <tr><td><code>AL-02</code></td><td>Memory Comparison</td><td>Memory for 12,000 busy keys, computed for both</td></tr>
    <tr><td><code>AL-03</code></td><td>Weighted Count</td><td>Second 15 worked out, with 5,000 before and 2,000 now</td></tr>
    <tr><td><code>AL-04</code></td><td>Uniform Arrival Assumption</td><td>What it means to treat the last minute as even</td></tr>
    <!-- Approximation Error -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Approximation Error</h3></td>
    <td><code>AE-05</code></td><td>Worst-Case Error</td><td>Which arrivals let too many through, and which refuse too early</td></tr>
    <tr><td><code>AE-06</code></td><td>Sub-Windows</td><td>What 6 parts of 10 s do to error and memory</td></tr>
    <tr><td><code>AE-07</code></td><td>Measured Error Rate</td><td>How often log and counters disagree on simulated days</td></tr>
    <!-- Distributed Limits -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Distributed Limits</h3></td>
    <td><code>DL-08</code></td><td>Key Colocation</td><td>Why both windows must live on the same shard</td></tr>
    <tr><td><code>DL-09</code></td><td>Asynchronous Count Sync</td><td>What a sync every second lets through at 10,000 requests/s</td></tr>
    <tr><td><code>DL-10</code></td><td>Retry-After Calculation</td><td>Why an honest Retry-After needs a formula here</td></tr>
    <tr><td><code>DL-11</code></td><td>Rate Limiter Comparison</td><td>Bucket, leak, fixed or sliding, by memory, burst and explanation</td></tr>
    <tr><td><code>DL-12</code></td><td>Failures</td><td>Logs that grew on refused requests, keys split over two shards</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Code Lab</td><td>Log against counters on three kinds of traffic, with the error</td></tr>
    <tr><td><code>RF-14</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Weight**: The part of the last minute that still counts
- [L1] **Two counters**: This window and the one before
- [L2] **Log**: One timestamp per request, exact and large
- [L3] **Error**: The gap between assumed and real arrivals
- [L4] **Shared store**: Counts from many machines, added a little late
- [L5] **Edge network**: A limit per address at hundreds of places

## Reference limit
6,000 requests in any 60 s, for 12,000 keys, as a log and as two counters

## Running example
At second 15 of a minute, 5,000 old requests count as 3,750
