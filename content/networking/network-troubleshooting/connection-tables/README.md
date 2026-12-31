<!-- NW-11.84 | plan | S -->
# Connection Tables (ss, netstat)
`NW-11.84` [Networking](../../README.md) › Traffic Delivery › Network Troubleshooting

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Before you capture packets, the kernel can already tell you who is waiting for whom. The page reads two columns whose meaning changes with the state, then the 40 numbers behind one socket, and diagnoses a server at three in the morning.

**Needs**: [Connection States & TIME_WAIT](../../tcp/connection-states-time-wait/README.md), [Flow Control](../../tcp/flow-control/README.md). **Leads to**: [Packet Captures (tcpdump, Wireshark)](../packet-captures/README.md), [Worker Processes & Accept Queues](../../high-performance-servers/worker-processes-accept-queues/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Queue Columns -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Queue Columns</h3></td>
    <td><code>QC-01</code></td><td>Recv-Q & Send-Q</td><td>Bytes on a connection, connections on a listener</td></tr>
    <tr><td><code>QC-02</code></td><td>Slow Side Diagnosis</td><td>Four combinations of both queues, with the guilty side</td></tr>
    <!-- Socket Details -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Socket Details</h3></td>
    <td><code>SD-03</code></td><td>ss -ti Fields</td><td>Round trip, window, retransmissions and rates of the slow client</td></tr>
    <tr><td><code>SD-04</code></td><td>Send Limit Counters</td><td>rwnd_limited, sndbuf_limited and app_limited as shares of time</td></tr>
    <!-- Host Diagnosis -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Host Diagnosis</h3></td>
    <td><code>HD-05</code></td><td>Connection State Counts</td><td>9000 in CLOSE_WAIT and 9000 in TIME_WAIT, and only one is a fault</td></tr>
    <tr><td><code>HD-06</code></td><td>Kernel Counter Rates</td><td>Overflows, retransmissions and resets as rates from nstat</td></tr>
    <tr><td><code>HD-07</code></td><td>Socket Owner Lookup</td><td>Finding the code that owns a leaked socket</td></tr>
    <!-- Limits of ss -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Limits of ss</h3></td>
    <td><code>LS-08</code></td><td>Snapshot & Namespace Limits</td><td>Snapshots, namespaces, and a listing that slows a busy host</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>ss Field Table</td><td>Every field of ss -ti with unit and healthy range</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>The ss manual, kernel tcp_info and SNMP counter documentation</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Queue counter**: Bytes that somebody hasn't read or confirmed
- [L1] **Socket**: One line, and 40 numbers for those who ask
- [L2] **State**: 11 piles, of which some may be high and some never
- [L3] **Process**: Who forgot to close
- [L4] **Host**: Counters since boot that only make sense as differences
- [L5] **Fleet**: The same table from 500 machines, sampled

## Reference server
198.51.100.80 with 18,412 connections, a listener with backlog 511, one slow client at 200 ms

## Running example
03:10, the site is slow, and ss is the first command
