<!-- HP-05.98 | plan | M -->
# Lock Contention
`HP-05.98` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Concurrency Challenges

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A lock is a queue with one server, and queues explode before they are full. The page goes from one cache line that changes owners to a service that gets slower with every core you buy.

**Needs**: [Mutex (Mutual Exclusion)](../../synchronization-primitives/mutex/README.md), [Cache Lines & False Sharing](../../../hardware-silicon/memory-hierarchy/cache-lines-false-sharing/README.md). **Leads to**: [Coarse-Grained vs Fine-Grained Locking](../../synchronization-primitives/coarse-grained-vs-fine-grained-locking/README.md), [Lock-Free Data Structures](../../synchronization-primitives/lock-free-data-structures/README.md), [Design a Concurrent HashMap](../../concurrency-problems/design-a-concurrent-hashmap/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Queueing Model -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Queueing Model</h3></td>
    <td><code>QM-01</code></td><td>Lock Utilization</td><td>Why 10 µs at 90,000 requests per second is 90 % busy</td></tr>
    <tr><td><code>QM-02</code></td><td>Waiting Time Curve</td><td>The wait at 50, 80 and 95 % and the cliff behind it</td></tr>
    <tr><td><code>QM-03</code></td><td>Serial Throughput Ceiling</td><td>100,000 per second, whatever you buy</td></tr>
    <!-- Aggravating Factors -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Aggravating Factors</h3></td>
    <td><code>AF-04</code></td><td>Lock Convoys</td><td>How a lock held during one switch gathers all threads</td></tr>
    <tr><td><code>AF-05</code></td><td>Lock Holder Preemption</td><td>A time slice inside a critical section</td></tr>
    <tr><td><code>AF-06</code></td><td>Hidden Library Locks</td><td>malloc, logging, random numbers and class loading</td></tr>
    <tr><td><code>AF-07</code></td><td>False Sharing of Lock Words</td><td>Two locks on one line, and the page that owns the reason</td></tr>
    <!-- Contention Profiling -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Contention Profiling</h3></td>
    <td><code>CP-08</code></td><td>Off-CPU Analysis</td><td>Why the profile looks idle, and what to record instead</td></tr>
    <tr><td><code>CP-09</code></td><td>Hold Time vs Wait Time</td><td>Which of them you can fix</td></tr>
    <tr><td><code>CP-10</code></td><td>Mutex Profiles (pprof, JFR, perf lock)</td><td>Go's mutex profile, JFR and perf lock</td></tr>
    <!-- Contention Reduction -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Contention Reduction</h3></td>
    <td><code>CR-11</code></td><td>Critical Section Shortening</td><td>From 10 µs to 200 ns</td></tr>
    <tr><td><code>CR-12</code></td><td>Data Partitioning</td><td>Splitting by key, by core or by time</td></tr>
    <tr><td><code>CR-13</code></td><td>Flat Combining</td><td>Combining, and why it beats passing the lock</td></tr>
    <tr><td><code>CR-14</code></td><td>Lock-Free Reads</td><td>Snapshots for data that rarely changes</td></tr>
    <!-- Contention Incidents -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Contention Incidents</h3></td>
    <td><code>CI-15</code></td><td>Load Under Lock</td><td>How one slow cache refresh stopped the site</td></tr>
    <tr><td><code>CI-16</code></td><td>Lock Hold Budget</td><td>How a team keeps the fix fixed</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-17</code></td><td>Contention Lab</td><td>Throughput from 1 to 10 threads before and after each fix</td></tr>
    <tr><td><code>RF-18</code></td><td>Queueing Formulas</td><td>Utilization and wait with worked numbers</td></tr>
    <tr><td><code>RF-19</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-20</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Cache line**: The lock word on its way between cores
- [L1] **Hold time**: 10 µs that nobody else can use
- [L2] **Queue**: Waiting time that grows without bound near 100 %
- [L3] **Service**: Idle cores while requests wait
- [L4] **Fleet**: More machines for a problem of one line

## Reference service
16 cores, 40,000 requests per second, one shared map locked for 10 µs per request

## Running example
Traffic grows from 40,000 to 99,000 requests per second, and the wait for the lock from 7 µs to 1 ms
