<!-- NW-13.17 | plan | M -->
# Autoscaling Groups
`NW-13.17` [Cloud](../../README.md) › Cloud Services › Compute

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

An autoscaling group is a control loop with a slow sensor and a slow actuator. The page starts at one CPU sample that waits for the end of its minute, adds up every delay until the first request reaches a new machine, and ends at a ticket sale at 10:00 that no loop can catch and at the monthly bill for being ready.

**Needs**: [Virtual Machines (EC2, Compute Engine)](../virtual-machines/README.md), [Queueing & Utilization](../../../reliability-performance/performance-laws/queueing-utilization/README.md), [Load Balancer Health Checks](../../../networking/load-balancing/load-balancer-health-checks/README.md). **Leads to**: [Pod Autoscaling (HPA, VPA, KEDA)](../../../devops-platform/scheduling-scaling/pod-autoscaling/README.md), [Spot Instances](../../finops/spot-instances/README.md), [Capacity Planning](../../../reliability-performance/performance-practice/capacity-planning/README.md), [Service Quotas](../../accounts-access/service-quotas/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Scaling Control Loop -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Scaling Control Loop</h3></td>
    <td><code>SC-01</code></td><td>Scale-Out Lag</td><td>Adding metric, alarm, launch, boot, warm-up and health check for checkout</td></tr>
    <tr><td><code>SC-02</code></td><td>Target Tracking</td><td>The proportional rule of target tracking, with rounding and limits</td></tr>
    <tr><td><code>SC-03</code></td><td>Scale-In Damping</td><td>Why shrinking is damped more than growing</td></tr>
    <tr><td><code>SC-04</code></td><td>Oscillation</td><td>How a loop with a long delay overshoots, shown on a simulated morning</td></tr>
    <!-- Scaling Metrics -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Scaling Metrics</h3></td>
    <td><code>SM-05</code></td><td>Request Count & Queue Age Metrics</td><td>When requests per target or age of the oldest message predicts better</td></tr>
    <tr><td><code>SM-06</code></td><td>Dependency-Bound CPU</td><td>What happens when a dependency is slow and CPU falls</td></tr>
    <!-- Proactive Scaling -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Proactive Scaling</h3></td>
    <td><code>PS-07</code></td><td>Scheduled & Predictive Scaling</td><td>Scheduled minimums against forecasts for a load that's in the calendar</td></tr>
    <tr><td><code>PS-08</code></td><td>Warm Pools</td><td>What a warm pool saves in seconds and costs in dollars</td></tr>
    <tr><td><code>PS-09</code></td><td>Capacity Headroom</td><td>How many idle instances replace 4 minutes of waiting</td></tr>
    <!-- Fleet Changes -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Fleet Changes</h3></td>
    <td><code>FC-10</code></td><td>Termination Policies</td><td>Termination policies, zone balance and protection for long jobs</td></tr>
    <tr><td><code>FC-11</code></td><td>Lifecycle Hooks & Connection Draining</td><td>The hook between the decision and the end of a machine</td></tr>
    <tr><td><code>FC-12</code></td><td>Instance Refresh</td><td>How an instance refresh keeps enough of them alive</td></tr>
    <tr><td><code>FC-13</code></td><td>Mixed Instances Policy</td><td>Why a mixed list survives when a pool is empty</td></tr>
    <!-- Health Checks & Scaling Ceilings -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Health Checks & Scaling Ceilings</h3></td>
    <td><code>HC-14</code></td><td>Deep Health Checks</td><td>How a database blip empties a whole group</td></tr>
    <tr><td><code>HC-15</code></td><td>Downstream Scaling Limits</td><td>Quota, free addresses or database connections end before the maximum</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>Code Lab</td><td>A 60-line simulation of the loop with its delays and three policies</td></tr>
    <tr><td><code>RF-17</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-18</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Sample**: One CPU reading, averaged over a minute before anyone sees it
- [L1] **Alarm**: Several periods that must agree
- [L2] **Decision**: A ratio that turns a metric into a number of machines
- [L3] **Machine**: Two to six minutes until it is useful
- [L4] **Group**: A wanted number, a minimum, a maximum and three zones
- [L5] **Provider pool**: Someone else may take the last free host
- [L6] **Sale day**: Money lost per minute of queue

## Reference group
checkout, 40 to 260 instances of REF-VM in 3 zones, 220 requests per second each at 60 % CPU

## Running example
A concert goes on sale at 10:00 and traffic grows 5 times in 90 seconds
