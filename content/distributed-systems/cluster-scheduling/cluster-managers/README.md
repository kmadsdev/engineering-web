<!-- AD-08.101 | plan | L -->
# Cluster Managers (Borg, Mesos)
`AD-08.101` [Distributed Systems](../../README.md) › Cluster Management › Cluster Scheduling

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A user asks for 200 copies of a program with 2 cores each and never learns where they run. Something must pick machines, start processes, notice deaths and give the unused half of each request to someone else. The page starts at one process with a limit, builds the manager around it, compares Borg, Omega and Mesos as three answers to one question, and ends with the money in each percent of use.

**Needs**: [Control Groups (cgroups)](../../../operating-systems-virtualization/kernel-isolation/control-groups/README.md), [State Machine Replication](../../consensus/state-machine-replication/README.md). **Leads to**: [Task Placement & Bin Packing](../task-placement-bin-packing/README.md), [Priorities & Preemption](../priorities-preemption/README.md), [Design a Container Orchestrator (Kubernetes)](../../../system-design/infrastructure-platform-problems/design-a-container-orchestrator/README.md), [Capacity Planning](../../../reliability-performance/performance-practice/capacity-planning/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Tasks & Machines -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Tasks & Machines</h3></td>
    <td><code>TM-01</code></td><td>CPU & Memory Limits</td><td>What a limit means to the kernel, and what happens at 4.1 GB</td></tr>
    <tr><td><code>TM-02</code></td><td>Task States</td><td>States from pending to dead, and every arrow between them</td></tr>
    <tr><td><code>TM-03</code></td><td>Machine Agent (Borglet)</td><td>What it does when the master is silent</td></tr>
    <tr><td><code>TM-04</code></td><td>Job Specification</td><td>A job file, and why it says what and not how</td></tr>
    <!-- Control Plane -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Control Plane</h3></td>
    <td><code>CP-05</code></td><td>Reconciliation Loop</td><td>The loop that compares both forever</td></tr>
    <tr><td><code>CP-06</code></td><td>Replicated Master State</td><td>What is stored, and how a new master starts</td></tr>
    <tr><td><code>CP-07</code></td><td>Master Outage</td><td>Why running tasks must not notice</td></tr>
    <tr><td><code>CP-08</code></td><td>Agent Polling</td><td>Polls, link shards and bytes per second, computed</td></tr>
    <!-- Scheduling -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Scheduling</h3></td>
    <td><code>SC-09</code></td><td>Feasibility & Scoring</td><td>Two passes over the machines, with a link to packing</td></tr>
    <tr><td><code>SC-10</code></td><td>Scheduler Throughput</td><td>Caching, equal tasks and looking at a sample only</td></tr>
    <tr><td><code>SC-11</code></td><td>Rack Failure</td><td>40 machines, their tasks and the queue that follows</td></tr>
    <tr><td><code>SC-12</code></td><td>Rolling Updates</td><td>How many may be down at once</td></tr>
    <!-- Architectures -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Architectures</h3></td>
    <td><code>AR-13</code></td><td>Borg</td><td>One queue, one brain and why it lasted</td></tr>
    <tr><td><code>AR-14</code></td><td>Mesos</td><td>Offers to frameworks, and the framework that waits forever</td></tr>
    <tr><td><code>AR-15</code></td><td>Omega</td><td>Shared state, many schedulers and conflicts, with their measured rate</td></tr>
    <tr><td><code>AR-16</code></td><td>Sparrow & Hawk</td><td>Sampling for tasks of 100 ms</td></tr>
    <tr><td><code>AR-17</code></td><td>YARN, Nomad, Twine & Kubernetes</td><td>Where today's systems sit between the three</td></tr>
    <!-- Utilization -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Utilization</h3></td>
    <td><code>UT-18</code></td><td>Request-Usage Gap</td><td>The gap between request and use in published traces</td></tr>
    <tr><td><code>UT-19</code></td><td>Resource Reclamation</td><td>How reclaimed resources run batch work, and who gets killed</td></tr>
    <tr><td><code>UT-20</code></td><td>Workload Mixing</td><td>How many more machines separate cells would need</td></tr>
    <tr><td><code>UT-21</code></td><td>Dominant Resource Fairness</td><td>Dominant resources, for a CPU-heavy and a memory-heavy team</td></tr>
    <tr><td><code>UT-22</code></td><td>Quota vs Capacity</td><td>Why an approved job can still wait</td></tr>
    <tr><td><code>UT-23</code></td><td>Value of Utilization</td><td>What 6,400 cores are worth in a year, computed</td></tr>
    <!-- Failure Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Failure Cases</h3></td>
    <td><code>FC-24</code></td><td>Interference</td><td>Cache, memory bandwidth and the limits that don't cover them</td></tr>
    <tr><td><code>FC-25</code></td><td>Cell-Wide Configuration Errors</td><td>Wrong configuration at fleet speed</td></tr>
    <tr><td><code>FC-26</code></td><td>Mass Restarts</td><td>Thousands of tasks that start and load at the same moment</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-27</code></td><td>Comparison Table</td><td>Architecture, scale and owner of eight systems</td></tr>
    <tr><td><code>RF-28</code></td><td>Glossary</td><td>Borg words, Mesos words and Kubernetes words</td></tr>
    <tr><td><code>RF-29</code></td><td>Timeline</td><td>From batch systems to Borg in 2015 and AI clusters</td></tr>
    <tr><td><code>RF-30</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Process**: A program with a CPU share and a memory limit
- [L1] **Task**: One copy with a name, a state and a machine
- [L2] **Machine**: An agent that starts, watches and kills
- [L3] **Job**: 200 equal tasks with one wish
- [L4] **Scheduler**: Finds room in milliseconds
- [L5] **Master**: Five copies of the cell's desired state
- [L6] **Cell**: 10,000 machines behind one address
- [L7] **Company**: Millions of cores shared by all teams

## Reference cell
10,000 machines of 64 cores and 256 GB (640,000 cores), 60 % of cores for services, the rest for batch

## Running example
Job checkout, 200 tasks of 2 cores and 4 GB, on the day a rack with 40 machines loses power
