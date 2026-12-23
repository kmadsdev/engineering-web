<!-- AD-07.122 | plan | L -->
# Design a Function Platform (AWS Lambda)
`AD-07.122` [System Design](../../README.md) › System Design Practice Problems › Infrastructure & Platform Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is placement in milliseconds, a scheduler that decides a million times per second about machines full of strangers. The page starts with one slot of 256 MB on one host and ends with a platform that guesses a minute ahead who will call.

**Needs**: [MicroVMs](../../../operating-systems-virtualization/machine-virtualization/microvms/README.md), [Serverless](../../distributed-styles/serverless/README.md). **Leads to**: [Cold Starts](../../../cloud/compute/cold-starts/README.md), [Functions (Lambda, Cloud Run Functions)](../../../cloud/compute/functions/README.md), [Sandboxing (gVisor, Firecracker)](../../../security/hardening/sandboxing/README.md), [Task Placement & Bin Packing](../../../distributed-systems/cluster-scheduling/task-placement-bin-packing/README.md), [Cell-Based Architecture](../../distributed-styles/cell-based-architecture/README.md).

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
    <td><code>LE-01</code></td><td>Concurrent Slots</td><td>1 M calls per second times 100 ms is 100,000</td></tr>
    <tr><td><code>LE-02</code></td><td>Host Count & Memory</td><td>25.6 TB of busy memory, and how much sits warm for nothing</td></tr>
    <tr><td><code>LE-03</code></td><td>Placement Decisions per Second</td><td>Reusing a slot against finding a new one</td></tr>
    <!-- Isolation -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Isolation</h3></td>
    <td><code>IS-04</code></td><td>Isolation Boundary Choice</td><td>Process, container, small machine or isolate, by risk and by milliseconds</td></tr>
    <tr><td><code>IS-05</code></td><td>MicroVM Density</td><td>A thousand kernels on one host, and what each weighs</td></tr>
    <tr><td><code>IS-06</code></td><td>Shared Host Resources</td><td>Processor shares, disk and network for strangers</td></tr>
    <tr><td><code>IS-07</code></td><td>Side Channels & Tenant Reuse</td><td>Why a slot is never given to another customer</td></tr>
    <!-- Placement -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Placement</h3></td>
    <td><code>PL-08</code></td><td>Slot Lookup & Reuse</td><td>Finding a warm one before making a new one</td></tr>
    <tr><td><code>PL-09</code></td><td>Worker Assignment</td><td>Many customers per host, few hosts per customer</td></tr>
    <tr><td><code>PL-10</code></td><td>Overcommit & Work Diversity</td><td>Why strangers together are smoother than one large customer</td></tr>
    <tr><td><code>PL-11</code></td><td>Demand Prediction & Warm Pools</td><td>Slots made before they're needed</td></tr>
    <tr><td><code>PL-12</code></td><td>Placement across Zones</td><td>Losing a third and still having room</td></tr>
    <tr><td><code>PL-13</code></td><td>Host Retirement</td><td>A lifetime of hours, and calls that are still running</td></tr>
    <!-- Code Delivery -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Code Delivery</h3></td>
    <td><code>CD-14</code></td><td>Image Chunking & Lazy Load</td><td>Starting from 10 GB of which 5 % is read</td></tr>
    <tr><td><code>CD-15</code></td><td>Chunk Deduplication across Customers</td><td>The same base in a million images, encrypted</td></tr>
    <tr><td><code>CD-16</code></td><td>Snapshot Restore</td><td>Waking a copy, and random numbers that repeat</td></tr>
    <!-- Invocation Services -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Invocation Services</h3></td>
    <td><code>IN-17</code></td><td>Synchronous & Queued Entry</td><td>Two doors to the same slots, with different promises when no slot is free</td></tr>
    <tr><td><code>IN-18</code></td><td>Concurrency Accounting</td><td>A limit per customer, counted within milliseconds</td></tr>
    <tr><td><code>IN-19</code></td><td>Poller Fleet</td><td>Machines that read queues on behalf of customers</td></tr>
    <tr><td><code>IN-20</code></td><td>Metering per Millisecond</td><td>86 B calls per day that end on invoices</td></tr>
    <!-- Architecture -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Architecture</h3></td>
    <td><code>AR-21</code></td><td>Placement Request Path</td><td>From a call to a slot, warm and new, with times</td></tr>
    <tr><td><code>AR-22</code></td><td>Function, Version & Slot Records</td><td>Rows with real values</td></tr>
    <tr><td><code>AR-23</code></td><td>Function Platform Diagram</td><td>Front, assignment, placement, workers, code store</td></tr>
    <tr><td><code>AR-24</code></td><td>Function Platform API</td><td>Create, publish, invoke, with limits</td></tr>
    <!-- Failures & Scale -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Failures & Scale</h3></td>
    <td><code>FS-25</code></td><td>Lambda Outage, 13 June 2023</td><td>A cell that reached a capacity never reached before</td></tr>
    <tr><td><code>FS-26</code></td><td>Burst Starvation</td><td>One customer's 3,000 slots, and another's first call</td></tr>
    <tr><td><code>FS-27</code></td><td>Cache Outage in Code Delivery</td><td>Every start is slow, so more starts are needed</td></tr>
    <tr><td><code>FS-28</code></td><td>Cost per Million Invocations</td><td>Busy, warm and empty memory</td></tr>
    <tr><td><code>FS-29</code></td><td>Hundred-Million-Slot Platform</td><td>Cells, zones and prediction at 100 times the calls</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-30</code></td><td>Formulas</td><td>Slots, density and warm pool size with worked numbers</td></tr>
    <tr><td><code>RF-31</code></td><td>Code Lab</td><td>Simulate placement with bursts and three keep-warm rules</td></tr>
    <tr><td><code>RF-32</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-33</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Slot**: 256 MB that belong to one function for a while
- [L1] **Small machine**: A kernel of its own for each stranger
- [L2] **Host**: A thousand customers that never meet
- [L3] **Placement**: A decision within a few milliseconds
- [L4] **Burst**: 0 to 3,000 in a second
- [L5] **Tenant**: A share that nobody else can take
- [L6] **Zone**: Slots that vanish together
- [L7] **Market**: Idle time that the platform pays for

## Reference platform
1 M functions, 1 M invocations/s, 100 ms each, 100,000 busy slots of 256 MB, 3 zones

## Running example
A function that slept for nine days and is then called 3,000 times within one second
