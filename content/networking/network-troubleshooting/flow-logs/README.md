<!-- NW-11.86 | plan | S -->
# Flow Logs
`NW-11.86` [Networking](../../README.md) › Traffic Delivery › Network Troubleshooting

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A flow log keeps who, when and how much, and throws away what was said. The page turns 1284 packets into two lines, corrects the totals for sampling, and finds a stolen database in a table of a billion rows.

**Needs**: [Sockets & Ports](../../tcp/sockets-ports/README.md), [Packet Encapsulation](../../network-models/packet-encapsulation/README.md). **Leads to**: [Security Monitoring (SIEM)](../../../security/detection-response/security-monitoring/README.md), [DoS & DDoS Protection](../../../security/web-defenses/dos-ddos-protection/README.md), [Data Transfer Costs](../../../cloud/finops/data-transfer-costs/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Flow Records -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Flow Records</h3></td>
    <td><code>FR-01</code></td><td>Flow Aggregation</td><td>Key, counters, start, end, and the two timers that close a flow</td></tr>
    <tr><td><code>FR-02</code></td><td>NetFlow & IPFIX Record Format</td><td>48 bytes in version 5, templates in version 9 and IPFIX</td></tr>
    <tr><td><code>FR-03</code></td><td>Cloud Flow Log Format</td><td>ACCEPT, REJECT, and why the refused answer tells so much</td></tr>
    <!-- Sampling -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Sampling</h3></td>
    <td><code>SA-04</code></td><td>Sampling Error</td><td>Estimating bytes, with the error for a large and a small flow</td></tr>
    <tr><td><code>SA-05</code></td><td>Sampling Blind Spots</td><td>Short scans, bursts and the one packet that mattered</td></tr>
    <!-- Flow Analysis -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Flow Analysis</h3></td>
    <td><code>FA-06</code></td><td>Data Exfiltration Search</td><td>From an alarm to host, process and start of the leak, in four queries</td></tr>
    <tr><td><code>FA-07</code></td><td>Service Dependency Mapping</td><td>Drawing dependencies, and the bill per service, from the same rows</td></tr>
    <tr><td><code>FA-08</code></td><td>Log Volume & Cost</td><td>Bytes per record, days kept, and what to aggregate first</td></tr>
    <!-- Reference -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Sources</td><td>RFC 7011, 7012, sFlow version 5, cloud documentation and sampling theory</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Packet**: Counted, measured and forgotten
- [L1] **Flow record**: Two addresses, two ports, bytes, packets and times
- [L2] **Cache**: Open flows in a router's memory, closed by timers
- [L3] **Export**: A template, then records over UDP
- [L4] **Table**: A billion rows per day, partitioned by hour
- [L5] **Investigation**: A question asked three months later

## Reference logs
A router with 400 Gbit/s that samples 1 in 1000, and a cloud network with 1 billion records per day

## Running example
At 02:14 the server 10.30.7.9 sends 38 GB to an address nobody knows
