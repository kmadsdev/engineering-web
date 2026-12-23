<!-- AD-07.08 | plan | M -->
# Average & Peak Traffic
`AD-07.08` [System Design](../../README.md) › Design Process › Capacity Estimation

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Systems die in one minute of the day, and the average of the day doesn't know about it. The page starts with the requests inside one second and ends with a yearly calendar of peaks that a company sells tickets, phones and pizza on.

**Needs**: [Back-of-the-Envelope Math](../back-of-the-envelope-math/README.md). **Leads to**: [Queue-Based Load Leveling](../../scaling-techniques/queue-based-load-leveling/README.md), [Design a Flash Sale](../../medium-system-problems/design-a-flash-sale/README.md), [Capacity Planning](../../../reliability-performance/performance-practice/capacity-planning/README.md), [Queueing & Utilization](../../../reliability-performance/performance-laws/queueing-utilization/README.md), [Pod Autoscaling (HPA, VPA, KEDA)](../../../devops-platform/scheduling-scaling/pod-autoscaling/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Load Shape -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Load Shape</h3></td>
    <td><code>LS-01</code></td><td>Peak Factor</td><td>Average, 95th percentile minute, worst second, and their ratios</td></tr>
    <tr><td><code>LS-02</code></td><td>Poisson Bursts</td><td>How 100 arrivals per second on average become 130 by chance</td></tr>
    <tr><td><code>LS-03</code></td><td>Averaging Window</td><td>Why the same traffic peaks at 1,000 or at 6,000 depending on the chart</td></tr>
    <!-- Peak Sources -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Peak Sources</h3></td>
    <td><code>PS-04</code></td><td>Daily & Weekly Cycles</td><td>Time zones that flatten a global product and not a local one</td></tr>
    <tr><td><code>PS-05</code></td><td>Self-Inflicted Peaks</td><td>Cron at minute zero, push campaigns, clients that wake together</td></tr>
    <tr><td><code>PS-06</code></td><td>External Peaks</td><td>A tweet, a final, a partner's batch job</td></tr>
    <tr><td><code>PS-07</code></td><td>Retry & Cold-Cache Echoes</td><td>Retries and cold caches that arrive after the first wave</td></tr>
    <!-- Peak Handling -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Peak Handling</h3></td>
    <td><code>PH-08</code></td><td>Overprovision, Shape or Shed</td><td>Three answers with their price per peak minute</td></tr>
    <tr><td><code>PH-09</code></td><td>Spreading & Jitter</td><td>Random delays, staggered pushes, waiting rooms</td></tr>
    <tr><td><code>PH-10</code></td><td>Peak Event Rehearsal</td><td>What a shop does in the ten weeks before Black Friday</td></tr>
    <tr><td><code>PH-11</code></td><td>Push Campaign Overload</td><td>How a message to 10 million phones took down its own landing page</td></tr>
    <tr><td><code>PH-12</code></td><td>Coinbase Super Bowl Ad, 2022</td><td>A QR code on television and a landing page that gave up within minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Formulas</td><td>Peak factor and Poisson spread, with worked numbers</td></tr>
    <tr><td><code>RF-14</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Second**: Arrivals that aren't evenly spaced
- [L1] **Minute**: The window that dashboards average away
- [L2] **Day**: Lunch, evening, and the valley at 04:00
- [L3] **Week**: Monday invoices, Friday pizza
- [L4] **Year**: Black Friday, elections, a football final
- [L5] **Fleet**: Capacity paid for 24 hours and used for two

## Reference shop
Maré, 694 orders/min on average, 2,800 at the evening peak, 7,000 on Black Friday

## Running example
Black Friday at 00:00:00, second by second, from the first push notification to the last retry
