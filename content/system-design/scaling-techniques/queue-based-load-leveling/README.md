<!-- AD-07.69 | plan | M -->
# Queue-Based Load Leveling
`AD-07.69` [System Design](../../README.md) › Scaling & Caching › Scaling Techniques

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A queue turns a peak into a wait. The page starts with one PDF job that arrives while all workers are busy and ends with a sizing sheet, arrivals, workers, drain time and age limit, that says when a buffer saves you and when it lies to you.

**Needs**: [Average & Peak Traffic](../../capacity-estimation/average-peak-traffic/README.md), [Message Queues](../../../distributed-systems/messaging-models/message-queues/README.md). **Leads to**: [Backpressure](../../../reliability-performance/resilience-patterns/backpressure/README.md), [Little's Law](../../../reliability-performance/performance-laws/littles-law/README.md), [Load Shedding](../../../reliability-performance/resilience-patterns/load-shedding/README.md), [Pod Autoscaling (HPA, VPA, KEDA)](../../../devops-platform/scheduling-scaling/pod-autoscaling/README.md), [Priority & Delayed Messages](../../../distributed-systems/messaging-models/priority-delayed-messages/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Burst Absorption -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Burst Absorption</h3></td>
    <td><code>BA-01</code></td><td>Arrival vs Service Rate</td><td>Drawing 100 seconds and the hour after it</td></tr>
    <tr><td><code>BA-02</code></td><td>Backlog & Longest Wait</td><td>Backlog and longest wait, computed</td></tr>
    <tr><td><code>BA-03</code></td><td>Drain Time</td><td>Why 60 workers with 40 jobs/s arriving need 70 minutes</td></tr>
    <!-- Sizing -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Sizing</h3></td>
    <td><code>SI-04</code></td><td>Worker Count for a Deadline</td><td>From "within two hours" to a number</td></tr>
    <tr><td><code>SI-05</code></td><td>Queue Capacity</td><td>Messages, bytes and limits of the broker</td></tr>
    <tr><td><code>SI-06</code></td><td>Worker Autoscaling Limits</td><td>How fast they come, and the database that they then crush</td></tr>
    <tr><td><code>SI-07</code></td><td>Interactive & Batch Lanes</td><td>A person who waits against a batch that doesn't</td></tr>
    <!-- Limits -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Limits</h3></td>
    <td><code>LI-08</code></td><td>Sustained Overload</td><td>65 per second into 60, for a week</td></tr>
    <tr><td><code>LI-09</code></td><td>Expired Work</td><td>Dropping jobs that nobody waits for any more</td></tr>
    <tr><td><code>LI-10</code></td><td>LIFO under Overload</td><td>Serving someone well instead of everyone badly</td></tr>
    <tr><td><code>LI-11</code></td><td>Queue Age Alarm</td><td>The one alarm that means something</td></tr>
    <tr><td><code>LI-12</code></td><td>Hidden Backlog</td><td>How fast answers at the front hid a dying back</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Formulas</td><td>Backlog, drain time and worker count with worked numbers</td></tr>
    <tr><td><code>RF-14</code></td><td>Code Lab</td><td>Simulate the 1st of the month with 60, 90 and 200 workers</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Job**: 1 s of work, and a wait before it
- [L1] **Second**: 900 come, 60 leave
- [L2] **Backlog**: 84,000 jobs and what they weigh
- [L3] **Deadline**: The age at which a job is worthless
- [L4] **Month**: Workers paid for the average
- [L5] **Promise**: "Within two hours", and how to keep it

## Reference SaaS
Folha's invoice PDFs, 40 jobs/s on average, 900/s on the 1st of the month, 60 workers at 1 job/s

## Running example
The 1st of the month at 08:00, 90,000 invoices in 100 seconds, and the last PDF at 09:12
