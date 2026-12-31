<!-- AD-08.11 | plan | M -->
# Process Pauses
`AD-08.11` [Distributed Systems](../../README.md) › Theory › Failure Models

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A thread checks its lease, gets stopped for 15 s, wakes up and writes as if no time had passed. Between two instructions anything can happen. The page lists what stops a process, from a page fault to a virtual machine move, and shows why only the storage side can defend itself.

**Needs**: [Context Switching](../../../operating-systems-virtualization/processes-scheduling/context-switching/README.md), [Monotonic vs Wall Clocks](../../time-order/monotonic-vs-wall-clocks/README.md). **Leads to**: [Distributed Locks & Fencing Tokens](../../coordination-services/distributed-locks-fencing-tokens/README.md), [Leases](../../coordination-services/leases/README.md), [Tracing Garbage Collection](../../../languages-compilers/runtime-memory/tracing-garbage-collection/README.md), [Live Migration](../../../operating-systems-virtualization/machine-virtualization/live-migration/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Pause Sources -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Pause Sources</h3></td>
    <td><code>PS-01</code></td><td>Check-Then-Act Gap</td><td>Why no if-statement can protect the next line</td></tr>
    <tr><td><code>PS-02</code></td><td>Page Faults & Swap</td><td>How one memory read becomes 10 ms of disk, or 10 s of thrashing</td></tr>
    <tr><td><code>PS-03</code></td><td>Stop-the-World Garbage Collection</td><td>Pause lengths by heap size, and what modern collectors changed</td></tr>
    <tr><td><code>PS-04</code></td><td>CPU Steal & Live Migration</td><td>CPU quotas, noisy hosts and live migration, in measured milliseconds</td></tr>
    <tr><td><code>PS-05</code></td><td>Blocking Log Writes</td><td>How a synchronous disk write in one thread freezes a server</td></tr>
    <!-- Consequences -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Consequences</h3></td>
    <td><code>CO-06</code></td><td>Lease Expiry During a Pause</td><td>Two workers and one file, instant by instant</td></tr>
    <tr><td><code>CO-07</code></td><td>Zombie Leader</td><td>A leader that wakes up two terms later</td></tr>
    <tr><td><code>CO-08</code></td><td>False Failure Detection</td><td>Healthy nodes thrown out because a heartbeat thread slept</td></tr>
    <!-- Mitigation -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Mitigation</h3></td>
    <td><code>MI-09</code></td><td>Fencing Late Writes</td><td>What a fencing token stops that a timer can't</td></tr>
    <tr><td><code>MI-10</code></td><td>Pause Detection</td><td>A thread that measures its own pauses, with code</td></tr>
    <tr><td><code>MI-11</code></td><td>Hard Real-Time Systems</td><td>What hard deadlines cost and who pays</td></tr>
    <tr><td><code>MI-12</code></td><td>HBase Region Server Pauses</td><td>How long collections outlived a ZooKeeper session and led to fenced or lost writes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Pause Table</td><td>Cause, usual length, worst seen, how to detect it</td></tr>
    <tr><td><code>RF-14</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Instruction**: Two of them with an unlimited gap in between
- [L1] **Thread**: Descheduled for 10 ms by its neighbors
- [L2] **Runtime**: A collector that stops every thread
- [L3] **Virtual machine**: Suspended while it's moved or its core is stolen
- [L4] **Lease**: A promise that expired during the sleep
- [L5] **Storage**: The last place that can refuse a late write

## Reference worker
holds a 10 s lease renewed every 3 s, 32 GB heap, paused for 15 s between the check and the write

## Running example
Worker A checks its lease on invoice file 42, sleeps through the expiry, and overwrites worker B's result
