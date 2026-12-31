<!-- NW-11.85 | plan | S -->
# Request Timing (curl)
`NW-11.85` [Networking](../../README.md) › Traffic Delivery › Network Troubleshooting

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

curl writes down the time at each step of a request, and the differences point at one team. The page subtracts them for one request over the ocean, shows three ways to be fooled, and turns the command into a graph.

**Needs**: [Three-Way Handshake](../../tcp/three-way-handshake/README.md), [TLS & HTTPS](../../../security/cryptography-in-practice/tls-https/README.md), [DNS Resolution](../../dns/dns-resolution/README.md). **Leads to**: [Packet Captures (tcpdump, Wireshark)](../packet-captures/README.md), [Synthetic & Real User Monitoring](../../../reliability-performance/telemetry/synthetic-real-user-monitoring/README.md), [Distributed Tracing](../../../reliability-performance/telemetry/distributed-tracing/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Timing Phases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Timing Phases</h3></td>
    <td><code>TP-01</code></td><td>Phase Differences</td><td>What each time includes, and the differences for the example</td></tr>
    <tr><td><code>TP-02</code></td><td>Round-Trip Check</td><td>200 ms, 200 ms and 235 ms, predicted before measuring</td></tr>
    <tr><td><code>TP-03</code></td><td>Transfer Time & Slow Start</td><td>Slow start seen in the last number</td></tr>
    <!-- Controlled Tests -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Controlled Tests</h3></td>
    <td><code>CT-04</code></td><td>Warm vs Cold Requests</td><td>Two URLs in one command, and what the second one saves</td></tr>
    <tr><td><code>CT-05</code></td><td>Direct Backend Requests</td><td>One backend by its address, with the right name and certificate</td></tr>
    <tr><td><code>CT-06</code></td><td>HTTP & IP Version Selection</td><td>HTTP/1.1, 2 and 3 on the same path, and 4 against 6</td></tr>
    <!-- Measurement Errors -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Measurement Errors</h3></td>
    <td><code>ME-07</code></td><td>Redirects, Caches & Proxies</td><td>Three things that change what was measured</td></tr>
    <tr><td><code>ME-08</code></td><td>Sample Size & Percentiles</td><td>Median and p95 of 100, and the hour of the day</td></tr>
    <tr><td><code>ME-09</code></td><td>Time to First Byte</td><td>Why it blames the server for the distance</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>Server-Timing Header</td><td>Letting the application add its own numbers</td></tr>
    <tr><td><code>RF-11</code></td><td>Sources</td><td>The curl manual, W3C timing specifications and RFC 9293</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Timestamp**: A clock read when a step ends
- [L1] **Difference**: One step, with one owner
- [L2] **Request**: Cold or warm, which are two different experiments
- [L3] **Series**: A hundred runs, because one is an anecdote
- [L4] **Vantage point**: Your laptop isn't your user
- [L5] **Team**: Network, platform or application, decided in a minute

## Reference path
São Paulo to Frankfurt, 200 ms round trip, https://www.photos.example/photos/42, 200 KB, 35 ms of server work

## Running example
One request with 0.012, 0.212, 0.415, 0.650 and 1.252 s, cold, then warm
