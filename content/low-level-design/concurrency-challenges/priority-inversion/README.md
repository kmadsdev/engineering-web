<!-- HP-05.97 | plan | S -->
# Priority Inversion
`HP-05.97` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Concurrency Challenges

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

The urgent task waits for a lock, its owner waits for a core, and a third task has the core. The page goes from one lock on a spacecraft to phones that stutter for the same reason.

**Needs**: [Mutex (Mutual Exclusion)](../../synchronization-primitives/mutex/README.md), [CPU Scheduling](../../../operating-systems-virtualization/processes-scheduling/cpu-scheduling/README.md). **Leads to**: [Starvation](../starvation/README.md), [Spinlocks](../../synchronization-primitives/spinlocks/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Inversion Mechanics -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Inversion Mechanics</h3></td>
    <td><code>IM-01</code></td><td>Unbounded Priority Inversion</td><td>How a middle task turns the 2 ms into 200</td></tr>
    <tr><td><code>IM-02</code></td><td>Bounded Priority Inversion</td><td>Why two tasks alone are harmless</td></tr>
    <!-- Mars Pathfinder -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Mars Pathfinder</h3></td>
    <td><code>MP-03</code></td><td>Meteorological Task & Information Bus</td><td>What held the lock and what was reset</td></tr>
    <tr><td><code>MP-04</code></td><td>Remote Diagnosis & Patch</td><td>One flag set from Earth, and why the trace had been left in</td></tr>
    <!-- Inversion Remedies -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Inversion Remedies</h3></td>
    <td><code>IR-05</code></td><td>Priority Inheritance</td><td>Inheritance through a chain of locks</td></tr>
    <tr><td><code>IR-06</code></td><td>Priority Ceiling Protocol</td><td>The ceiling, computed for each lock</td></tr>
    <tr><td><code>IR-07</code></td><td>Lock-Free Hand-Over</td><td>Why real-time code prefers queues</td></tr>
    <tr><td><code>IR-08</code></td><td>Lock Ownership Tracking</td><td>An owner, which a semaphore doesn't have</td></tr>
    <!-- Modern Systems -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Modern Systems</h3></td>
    <td><code>MS-09</code></td><td>Quality-of-Service Inversion</td><td>Dropped frames when a phone's main thread waits for a background task</td></tr>
    <tr><td><code>MS-10</code></td><td>Non-Lock Resource Inversion</td><td>Shared queues, disk and memory limits</td></tr>
    <tr><td><code>MS-11</code></td><td>PI Futexes & PREEMPT_RT</td><td>What Linux offers, in two lines</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-12</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-13</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Lock**: Held by the least important task
- [L1] **Core**: Given to the task in the middle
- [L2] **Schedule**: 2 ms that become unbounded
- [L3] **Watchdog**: A timer that restarts the machine
- [L4] **Product**: A spacecraft, a phone, a database

## Reference tasks
High, medium and low on one core, and a lock that low holds for 2 ms

## Running example
Mars Pathfinder in July 1997, from the held lock to the reset by the watchdog
