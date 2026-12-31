<!-- NW-11.41 | plan | S -->
# Nagle's Algorithm & Delayed ACKs
`NW-11.41` [Networking](../../README.md) › Transport › TCP

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

One side waits to send until it gets an acknowledgment, and the other waits to acknowledge until it gets more data. The page shows that silence in a capture, and ends with the one line of code that most network libraries now set for you.

**Needs**: [Three-Way Handshake](../three-way-handshake/README.md), [Sockets & Ports](../sockets-ports/README.md). **Leads to**: [Request Timing (curl)](../../network-troubleshooting/request-timing/README.md), [HTTP/1.1](../../http-versions/http-1-1/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Algorithms -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Algorithms</h3></td>
    <td><code>AL-01</code></td><td>Nagle's Algorithm</td><td>What it holds back, and what 1984 looked like without it</td></tr>
    <tr><td><code>AL-02</code></td><td>Delayed Acknowledgments</td><td>Every second segment or a timer, and what that saves</td></tr>
    <tr><td><code>AL-03</code></td><td>Quick ACK Mode</td><td>Why the first packets of a connection don't show the problem</td></tr>
    <!-- Write-Write-Read Stall -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Write-Write-Read Stall</h3></td>
    <td><code>WW-04</code></td><td>40 ms Delay</td><td>Capture of the POST with the gap marked</td></tr>
    <tr><td><code>WW-05</code></td><td>Write Coalescing</td><td>The pattern in code, and the fix by one buffer or writev</td></tr>
    <!-- Socket Options -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Socket Options</h3></td>
    <td><code>SO-06</code></td><td>TCP_NODELAY</td><td>Who sets it by default, and what a loop of tiny writes then costs</td></tr>
    <tr><td><code>SO-07</code></td><td>TCP_CORK & MSG_MORE</td><td>Asking the kernel to wait on purpose</td></tr>
    <tr><td><code>SO-08</code></td><td>Nagle on Delayed ACKs</td><td>Why he blamed the other timer</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Code Lab</td><td>The slow POST and three repairs, timed on loopback</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>RFC 896, 1122, 9293, Linux tcp manual and Nagle's comments</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Keystroke**: 1 byte of data in 41 bytes of packet
- [L1] **Rule**: Small segment only if nothing is unconfirmed
- [L2] **Timer**: 40 ms on Linux, up to 200 ms on others
- [L3] **Write pattern**: Two writes and one read, the shape that triggers it
- [L4] **Service**: A median that jumps by exactly 40 ms
- [L5] **Library**: A default that hides the problem from most engineers

## Reference request
A 200-byte header and a 300-byte body in two writes, 0.2 ms round trip, Linux on both ends

## Running example
One POST that takes 40.4 ms instead of 0.4 ms, packet by packet
