<!-- AD-08.01 | plan | M -->
# Fallacies of Distributed Computing
`AD-08.01` [Distributed Systems](../../README.md) › Theory › Fundamental Limits

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A function call takes a nanosecond and always returns. Replace it with a network call and eight things that were true stop being true. The page takes one line of code, moves the callee 6,500 km away, and measures what each false assumption costs, from a lost packet to a cloud bill.

**Needs**: [Bandwidth, Latency, Jitter & Packet Loss](../../../networking/network-models/bandwidth-latency-jitter-packet-loss/README.md). **Leads to**: [Partial Failure](../../failure-models/partial-failure/README.md), [End-to-End Argument](../end-to-end-argument/README.md), [Timeouts & Deadlines](../../../reliability-performance/resilience-patterns/timeouts-deadlines/README.md), [Latency Numbers](../../../system-design/capacity-estimation/latency-numbers/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Latency & Loss -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Latency & Loss</h3></td>
    <td><code>LL-01</code></td><td>Local vs Remote Calls</td><td>What changes when 1 ns becomes 65 ms and may never return</td></tr>
    <tr><td><code>LL-02</code></td><td>Packet Loss & Network Failures</td><td>What measured loss, cable cuts and switch failures say in a real data center</td></tr>
    <tr><td><code>LL-03</code></td><td>Round-Trip Latency</td><td>Why 200 sequential calls cost 13 s and one batched call costs 65 ms</td></tr>
    <tr><td><code>LL-04</code></td><td>Bandwidth Limits</td><td>How many 2 KB replies fill a 25 Gbit/s port, and what happens at 80 %</td></tr>
    <!-- Path & Ownership -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Path & Ownership</h3></td>
    <td><code>PO-05</code></td><td>Unencrypted Internal Traffic</td><td>What anyone between two services can read when only the edge uses TLS</td></tr>
    <tr><td><code>PO-06</code></td><td>Topology Changes</td><td>What a pinned IP address does on the day a pod moves</td></tr>
    <tr><td><code>PO-07</code></td><td>Multiple Administrators</td><td>Why a firewall idle timeout of 350 s kills a healthy connection pool</td></tr>
    <tr><td><code>PO-08</code></td><td>Transport Cost</td><td>Serialization CPU and cross-zone transfer, computed for 10,000 calls/s</td></tr>
    <tr><td><code>PO-09</code></td><td>Path MTU Differences</td><td>How one path with a smaller MTU drops only the large replies</td></tr>
    <!-- Design & Review -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Design & Review</h3></td>
    <td><code>DR-10</code></td><td>Location Transparency (CORBA, RPC)</td><td>Why CORBA and early RPC failed at hiding the network</td></tr>
    <tr><td><code>DR-11</code></td><td>Later Fallacies (Versions, Clocks, Retries)</td><td>Versions match, clocks agree, a retry is harmless</td></tr>
    <tr><td><code>DR-12</code></td><td>Incidents by Fallacy</td><td>Eight public incidents, each matched to the assumption behind it</td></tr>
    <tr><td><code>DR-13</code></td><td>Design Review Checklist</td><td>What to ask about every arrow in a design diagram</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-15</code></td><td>Timeline</td><td>From Sun in 1994 to service meshes</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Call**: Two instructions and a stack frame, it can't get lost
- [L1] **Packet**: 1,500 bytes that may vanish, wait or arrive twice
- [L2] **Round trip**: 65 ms of light in glass that no engineer can remove
- [L3] **Path**: Switches, NATs and proxies owned by different people
- [L4] **Service**: A caller that has to decide without knowing
- [L5] **Company**: Teams, regions and a bill per gigabyte

## Reference call
getCart(42), 1 ns as a function, 0.6 ms between zones, 65 ms at best between Virginia and Frankfurt, 2 KB reply, 1 packet in 10,000 lost

## Running example
A loop that loads 200 cart items one by one, fast on a laptop and 13 s long across the Atlantic
