<!-- NW-11.81 | plan | M -->
# Ping & Traceroute
`NW-11.81` [Networking](../../README.md) › Traffic Delivery › Network Troubleshooting

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Ping times a reply that routers treat as a favor, and traceroute kills packets on purpose to see who reports it. The page reads one real trace from São Paulo to Frankfurt line by line and finds the two lines that mean something.

**Needs**: [ICMP](../../ip-addressing/icmp/README.md), [Routing Tables](../../routing/routing-tables/README.md). **Leads to**: [Packet Captures (tcpdump, Wireshark)](../packet-captures/README.md), [Peering & Transit](../../routing/peering-transit/README.md), [Equal-Cost Multipath (ECMP)](../../routing/equal-cost-multipath/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Probe Mechanics -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Probe Mechanics</h3></td>
    <td><code>PM-01</code></td><td>Echo Round-Trip Time</td><td>From ping's clock to the wire and back, and what adds noise</td></tr>
    <tr><td><code>PM-02</code></td><td>TTL-Expired Probes</td><td>How a trace is made of expired packets, probe by probe</td></tr>
    <tr><td><code>PM-03</code></td><td>UDP, ICMP & TCP Probes</td><td>Three ways to ask, and firewalls that answer only one</td></tr>
    <!-- Trace Interpretation -->
    <tr><td rowspan="7" align="left" valign="middle">
    <h3>Trace Interpretation</h3></td>
    <td><code>TI-04</code></td><td>ICMP Rate-Limited Hops</td><td>Loss that stops at the next line isn't loss</td></tr>
    <tr><td><code>TI-05</code></td><td>Latency Jumps</td><td>An ocean, a queue or a slow way back, and how to tell</td></tr>
    <tr><td><code>TI-06</code></td><td>Unanswered Probes</td><td>Four reasons for silence, and only one is a fault</td></tr>
    <tr><td><code>TI-07</code></td><td>Router Hostnames</td><td>Cities, ports and speeds hidden in reverse DNS</td></tr>
    <tr><td><code>TI-08</code></td><td>Load-Balanced Paths</td><td>Parallel paths mixed into one false road, and fixed ports as a cure</td></tr>
    <tr><td><code>TI-09</code></td><td>MPLS Tunnels in Traces</td><td>Ten routers in one line, and delay that seems to come from nowhere</td></tr>
    <tr><td><code>TI-10</code></td><td>Asymmetric Paths</td><td>Why you need a trace from both ends to blame anyone</td></tr>
    <!-- Long-Running Measurement -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Long-Running Measurement</h3></td>
    <td><code>LR-11</code></td><td>mtr Reports</td><td>Real loss at the last line, with a report a provider accepts</td></tr>
    <tr><td><code>LR-12</code></td><td>Probe Sample Size</td><td>How many probes you need, computed</td></tr>
    <tr><td><code>LR-13</code></td><td>Distributed Probes</td><td>Public probes and looking glasses, and what they cost</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Sample Traces</td><td>Healthy, congested, looping, filtered and rerouted output</td></tr>
    <tr><td><code>RF-15</code></td><td>Code Lab</td><td>A traceroute in 60 lines that keeps its flow constant</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>RFC 792, 1393, 4950, Paris traceroute 2006 and Steenbergen's guide</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **TTL**: One byte that is counted down
- [L1] **Probe**: A packet that is meant to die
- [L2] **Report**: An error message written by a busy processor
- [L3] **Line**: Three times that may come from three roads
- [L4] **Path**: Only the way there, never the way back
- [L5] **Provider**: A ticket that is accepted or closed at once

## Reference trace
São Paulo to Frankfurt, 14 hops, 200 ms, hop 7 answers 60 % of probes, hop 9 is silent, 3 parallel paths

## Running example
A user says Frankfurt is slow, and the trace shows 40 % loss at hop 7 and a jump of 120 ms at hop 8
