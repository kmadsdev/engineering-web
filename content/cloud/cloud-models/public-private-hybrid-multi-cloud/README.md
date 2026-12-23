<!-- NW-13.04 | plan | M -->
# Public, Private, Hybrid & Multi-Cloud
`NW-13.04` [Cloud](../../README.md) › Cloud Fundamentals › Cloud Models

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Every model is a bet about utilization, because an owned server costs the same at 5 % load as at 80 %. The page starts with the hourly cost of one server over five years and climbs to companies that moved out, moved in, or pay for two clouds because of a merger.

**Needs**: [Virtual Machines (EC2, Compute Engine)](../../compute/virtual-machines/README.md). **Leads to**: [Vendor Lock-In & Portability](../vendor-lock-in-portability/README.md), [Hybrid Links (Direct Connect, Site-to-Site VPN)](../../cloud-networking/hybrid-links/README.md), [Unit Economics](../../finops/unit-economics/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Total Cost of Ownership -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Total Cost of Ownership</h3></td>
    <td><code>TC-01</code></td><td>Break-Even Utilization</td><td>At how many busy hours per day the owned server wins</td></tr>
    <tr><td><code>TC-02</code></td><td>Colocation Costs</td><td>Power, transit, spares, people and the refresh in year five</td></tr>
    <tr><td><code>TC-03</code></td><td>Cloud Bursting</td><td>Why bursting sounds cheap and dies on data that lives elsewhere</td></tr>
    <!-- Hybrid Cloud -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Hybrid Cloud</h3></td>
    <td><code>HC-04</code></td><td>Data Placement in Hybrid Systems</td><td>Where the database lives when the application is split</td></tr>
    <tr><td><code>HC-05</code></td><td>On-Premises Cloud Hardware (Outposts, Azure Local)</td><td>What Outposts and Azure Local still need from the parent region</td></tr>
    <tr><td><code>HC-06</code></td><td>Private Cloud Control Plane (OpenStack)</td><td>What it takes to operate OpenStack for one customer</td></tr>
    <!-- Multi-Cloud -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Multi-Cloud</h3></td>
    <td><code>MC-07</code></td><td>Active-Active Across Providers</td><td>The arithmetic of availability when a common layer sits on top</td></tr>
    <tr><td><code>MC-08</code></td><td>Lowest Common Denominator Design</td><td>Which services disappear when everything must run twice</td></tr>
    <tr><td><code>MC-09</code></td><td>Accidental Multi-Cloud</td><td>Mergers, sales deals and one team that needed BigQuery</td></tr>
    <!-- Cloud Migrations & Exits -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Cloud Migrations & Exits</h3></td>
    <td><code>CM-10</code></td><td>Dropbox Leaves S3, 2016</td><td>What the 2016 move saved according to its own stock filing</td></tr>
    <tr><td><code>CM-11</code></td><td>37signals Cloud Exit</td><td>Why steady load made the exit work, and who shouldn't copy it</td></tr>
    <tr><td><code>CM-12</code></td><td>Netflix Cloud Migration</td><td>Why a database corruption in 2008 led to seven years of migration</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Break-Even Formula</td><td>Owned cost per useful vCPU hour, with every input named</td></tr>
    <tr><td><code>RF-14</code></td><td>Glossary</td><td>Colocation, bursting, repatriation, transit</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Server hour**: Purchase price, watts and hands, divided by the hours it works
- [L1] **Rack**: A contract for kilowatts, not for floor space
- [L2] **Cage**: Spare parts, a network, someone who drives there at night
- [L3] **Link**: The line between owned and rented, often the weakest part
- [L4] **Platform**: One way to deploy, or one per cloud
- [L5] **Balance sheet**: Capital spent up front against an invoice each month

## Reference choice
Marola's 12,000 average vCPU, night 6,000, peak 20,000, rented or on 200 owned servers

## Running example
The search cluster, 1,500 vCPU that never sleep, priced in a colocation cage and in REF-R1
