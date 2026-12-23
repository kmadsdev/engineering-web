<!-- NW-13.01 | plan | S -->
# IaaS, PaaS, SaaS & FaaS
`NW-13.01` [Cloud](../../README.md) › Cloud Fundamentals › Cloud Models

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

The four names mark where a contract cuts the same stack of machine, kernel, runtime and code. The page starts at one HTTP request that needs 40 ms of a processor, prices it under each cut, and ends at a company that has to decide how many people it employs to run what it could rent.

**Needs**: [Hypervisors](../../../operating-systems-virtualization/machine-virtualization/hypervisors/README.md). **Leads to**: [Virtual Machines (EC2, Compute Engine)](../../compute/virtual-machines/README.md), [Functions (Lambda, Cloud Run Functions)](../../compute/functions/README.md), [Shared Responsibility Model](../shared-responsibility-model/README.md), [AWS](../../providers/aws/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Layers of the Stack -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Layers of the Stack</h3></td>
    <td><code>LS-01</code></td><td>Root Access by Layer</td><td>At which layer root access ends in each model</td></tr>
    <tr><td><code>LS-02</code></td><td>Billing Units</td><td>How the unit on the meter decides who pays for idle time</td></tr>
    <!-- Service Models Compared -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Service Models Compared</h3></td>
    <td><code>SM-03</code></td><td>Break-Even Request Rate</td><td>Where the function stops being the cheap answer</td></tr>
    <tr><td><code>SM-04</code></td><td>Patch Responsibility</td><td>Who reboots what when a kernel bug is published on a Tuesday</td></tr>
    <tr><td><code>SM-05</code></td><td>Platform Limits</td><td>Time, memory, disk and connection caps that come with each cut</td></tr>
    <!-- Service Model Choice -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Service Model Choice</h3></td>
    <td><code>SE-06</code></td><td>Hybrid Service Models</td><td>Why Fargate, Cloud Run and Aurora Serverless fit none of the four names</td></tr>
    <tr><td><code>SE-07</code></td><td>Staff Cost</td><td>How many engineer hours a managed database has to save to pay for itself</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Glossary</td><td>The four names and their younger relatives</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **CPU millisecond**: The work itself, the same 40 ms under every model
- [L1] **Process**: Something has to start it, patch it and restart it
- [L2] **Machine**: Idle or busy, it is billed by the second
- [L3] **Service contract**: The line below which you can't log in
- [L4] **Team**: Hours per month spent on patches, upgrades and pagers
- [L5] **Company**: A budget split between salaries and invoices

## Reference workload
One API, 40 ms of CPU and 512 MB per request, at 1, 100 and 5,000 requests per second

## Running example
One request to an invoice API, served from a rented machine, a platform, a function and a finished product
