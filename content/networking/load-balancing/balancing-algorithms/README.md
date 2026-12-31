<!-- NW-11.60 | plan | M -->
# Balancing Algorithms
`NW-11.60` [Networking](../../README.md) › Traffic Delivery › Load Balancing

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

The next request has to go somewhere, and the balancer's knowledge is always a little old. The page places a million requests by six rules, compares the longest queues, and ends with a server that fails fast and swallows the traffic of the fleet.

**Needs**: [Layer 4 vs Layer 7 Balancing](../layer-4-vs-layer-7-balancing/README.md), [Queueing & Utilization](../../../reliability-performance/performance-laws/queueing-utilization/README.md). **Leads to**: [Consistent Hashing](../../../distributed-systems/sharding-strategies/consistent-hashing/README.md), [Outlier Ejection](../../service-proxies/outlier-ejection/README.md), [Tail Latency (p95, p99)](../../../reliability-performance/performance-laws/tail-latency/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Static Algorithms -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Static Algorithms</h3></td>
    <td><code>SA-01</code></td><td>Round Robin</td><td>Perfect counts, and why backend 17 still drowns</td></tr>
    <tr><td><code>SA-02</code></td><td>Smooth Weighted Round Robin</td><td>Spreading 5, 1, 1 without bursts, computed step by step</td></tr>
    <tr><td><code>SA-03</code></td><td>Random Selection</td><td>How far the unluckiest of 40 is from the average</td></tr>
    <!-- Load-Aware Algorithms -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Load-Aware Algorithms</h3></td>
    <td><code>LA-04</code></td><td>Least Requests</td><td>Why requests in flight beat connections, and beat CPU graphs</td></tr>
    <tr><td><code>LA-05</code></td><td>Power of Two Choices</td><td>Longest queue with 1, 2 and 3 looks, from theory and simulation</td></tr>
    <tr><td><code>LA-06</code></td><td>Latency-Based Balancing (EWMA)</td><td>Moving averages with decay, and how they treat a cold server</td></tr>
    <tr><td><code>LA-07</code></td><td>Stale Load Information</td><td>Why 12 proxies that all see the same idle server attack it together</td></tr>
    <!-- Affinity Algorithms -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Affinity Algorithms</h3></td>
    <td><code>AA-08</code></td><td>Maglev Hashing</td><td>65,537 slots filled by permutations, and moves when one leaves</td></tr>
    <tr><td><code>AA-09</code></td><td>Consistent Hashing with Bounded Loads</td><td>A hash ring with a limit, for one key that is too popular</td></tr>
    <!-- Production Behaviour -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Production Behaviour</h3></td>
    <td><code>PB-10</code></td><td>Slow Start</td><td>Cold caches and compilers, and a ramp over 30 s</td></tr>
    <tr><td><code>PB-11</code></td><td>Fast-Failing Backends</td><td>A broken server that answers errors in 1 ms and wins every comparison</td></tr>
    <tr><td><code>PB-12</code></td><td>Subsetting</td><td>Why 12 proxies shouldn't all connect to 4000 backends</td></tr>
    <tr><td><code>PB-13</code></td><td>Zone-Aware Routing</td><td>Staying local for cost, and spilling over at the right moment</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Algorithm Comparison</td><td>Longest queue and p99 of each algorithm for the reference service</td></tr>
    <tr><td><code>RF-15</code></td><td>Code Lab</td><td>The simulator behind every number on this page</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Mitzenmacher 2001, the Maglev paper, Google's SRE chapters and proxy source</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Counter**: Requests in flight per backend, one integer
- [L1] **Choice**: An index computed in well under a microsecond
- [L2] **Queue**: What a bad choice adds to
- [L3] **Proxy**: One of 12, each with its own partial view
- [L4] **Backend**: A machine that is slower than its twins today
- [L5] **Fleet**: A longest queue that decides the p99

## Reference service
40 backends, 100,000 requests per second, 5 ms on average, 12 proxies that don't talk to each other

## Running example
Requests 1 to 100, placed by each algorithm while backend 17 is ten times slower
