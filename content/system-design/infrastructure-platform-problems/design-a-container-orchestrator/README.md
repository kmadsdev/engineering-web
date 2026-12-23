<!-- AD-07.120 | plan | L -->
# Design a Container Orchestrator (Kubernetes)
`AD-07.120` [System Design](../../README.md) › System Design Practice Problems › Infrastructure & Platform Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is a system made of loops, each compares what is with what should be and does one small step. The page starts with one object in a store, `replicas: 3`, and ends with a control plane that can be gone for an hour while everything keeps running.

**Needs**: [Reconciliation Loops](../../../devops-platform/cluster-architecture/reconciliation-loops/README.md), [Coordination Stores (etcd, ZooKeeper, Consul)](../../../distributed-systems/coordination-services/coordination-stores/README.md), [Control Plane vs Data Plane](../../core-trade-offs/control-plane-vs-data-plane/README.md). **Leads to**: [Cluster Managers (Borg, Mesos)](../../../distributed-systems/cluster-scheduling/cluster-managers/README.md), [API Server, Watches & Informers](../../../devops-platform/kubernetes-internals/api-server-watches-informers/README.md), [Task Placement & Bin Packing](../../../distributed-systems/cluster-scheduling/task-placement-bin-packing/README.md), [Static Stability](../../../reliability-performance/resilience-patterns/static-stability/README.md), [Scheduler Plugins](../../../devops-platform/kubernetes-internals/scheduler-plugins/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Load Estimates -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Load Estimates</h3></td>
    <td><code>LE-01</code></td><td>Object & Watch Volume</td><td>150,000 pods, their changes, and 5,000 listeners</td></tr>
    <tr><td><code>LE-02</code></td><td>Node Heartbeat Load</td><td>5,000 leases every 10 s is 500 writes per second</td></tr>
    <tr><td><code>LE-03</code></td><td>Scheduling Rate</td><td>150,000 pods after a full restart, at 100 per second</td></tr>
    <!-- State Model -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>State Model</h3></td>
    <td><code>SM-04</code></td><td>Desired & Observed State</td><td>Spec and status of one object, with real fields</td></tr>
    <tr><td><code>SM-05</code></td><td>Level-Triggered Reconciliation</td><td>Why a missed event does no harm</td></tr>
    <tr><td><code>SM-06</code></td><td>Optimistic Concurrency on Objects</td><td>Two controllers, one version number</td></tr>
    <tr><td><code>SM-07</code></td><td>Consistent Store</td><td>Why all state sits in one small database</td></tr>
    <tr><td><code>SM-08</code></td><td>Owner References & Garbage Collection</td><td>Deleting a parent, and its orphans</td></tr>
    <!-- Control Plane -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Control Plane</h3></td>
    <td><code>CP-09</code></td><td>API Server as Only Door</td><td>Check, admit, store, tell</td></tr>
    <tr><td><code>CP-10</code></td><td>List & Watch</td><td>A full picture once, then changes, and a client that fell behind</td></tr>
    <tr><td><code>CP-11</code></td><td>Shared Watch Cache</td><td>One stream from the store for 5,000 readers</td></tr>
    <tr><td><code>CP-12</code></td><td>Controller Work Queues</td><td>Merging ten changes of one object into one job</td></tr>
    <tr><td><code>CP-13</code></td><td>Leader Election for Controllers</td><td>One acts, two wait, and 15 s in between</td></tr>
    <!-- Placement -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Placement</h3></td>
    <td><code>PL-14</code></td><td>Filter & Score</td><td>From 5,000 machines to one for this pod</td></tr>
    <tr><td><code>PL-15</code></td><td>Bin Packing or Spreading</td><td>Cheap and full, or safe and half empty</td></tr>
    <tr><td><code>PL-16</code></td><td>Optimistic Binding</td><td>Going on before the store has said yes</td></tr>
    <tr><td><code>PL-17</code></td><td>Preemption</td><td>Who has to leave for a more important pod</td></tr>
    <!-- Node Agent -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Node Agent</h3></td>
    <td><code>NA-18</code></td><td>Pod Start Path</td><td>From binding to a listening port, with times</td></tr>
    <tr><td><code>NA-19</code></td><td>Node Failure Detection</td><td>40 s of silence, five minutes of patience</td></tr>
    <tr><td><code>NA-20</code></td><td>Unreachable but Alive</td><td>Two copies of a pod that may exist only once</td></tr>
    <tr><td><code>NA-21</code></td><td>Service Endpoints Update</td><td>Traffic to a pod that is already gone</td></tr>
    <!-- Architecture -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Architecture</h3></td>
    <td><code>AR-22</code></td><td>Scale-Up Request Path</td><td>From <code>replicas: 5</code> to traffic, through every loop</td></tr>
    <tr><td><code>AR-23</code></td><td>Orchestrator Diagram</td><td>Store, door, loops, agents</td></tr>
    <tr><td><code>AR-24</code></td><td>Multi-Tenant Clusters</td><td>Quotas, and one team's operator that lists everything</td></tr>
    <tr><td><code>AR-25</code></td><td>Cluster Bootstrap</td><td>Starting the thing that starts things</td></tr>
    <!-- Failures & Scale -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Failures & Scale</h3></td>
    <td><code>FS-26</code></td><td>Control Plane Overload by Clients</td><td>An agent on 5,000 nodes that asks at the same second</td></tr>
    <tr><td><code>FS-27</code></td><td>Deleted Namespace</td><td>A right wish by a wrong person, carried out perfectly</td></tr>
    <tr><td><code>FS-28</code></td><td>Borg, Omega & Kubernetes</td><td>What Google wrote about three generations</td></tr>
    <tr><td><code>FS-29</code></td><td>Cost of Idle Capacity</td><td>Requested against used cores, in dollars</td></tr>
    <tr><td><code>FS-30</code></td><td>100,000-Node Clusters</td><td>What AWS and Google replaced to get there</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-31</code></td><td>Formulas</td><td>Heartbeats, watch traffic and start storms with worked numbers</td></tr>
    <tr><td><code>RF-32</code></td><td>Code Lab</td><td>A tiny orchestrator with three loops and nodes that die</td></tr>
    <tr><td><code>RF-33</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-34</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Object**: A wish and a state, with a version
- [L1] **Watch**: A client that hears of every change
- [L2] **Loop**: Compare, do one thing, compare again
- [L3] **Binding**: This pod, that machine
- [L4] **Node**: An agent that keeps promises alone
- [L5] **Control plane**: Memory in one store, brains that can restart
- [L6] **Cluster**: 5,000 nodes, and the first limit is the store
- [L7] **Company**: Many clusters, because one can fail

## Reference cluster
5,000 nodes, 150,000 pods, 300,000 containers, 3 control machines, 1 etcd of 3 members

## Running example
`replicas: 3` becomes `replicas: 5`, and one of the five lands on a machine that dies at night
