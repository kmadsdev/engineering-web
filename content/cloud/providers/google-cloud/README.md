<!-- NW-13.08 | plan | M -->
# Google Cloud (GCP)
`NW-13.08` [Cloud](../../README.md) › Cloud Fundamentals › Providers

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Google sold parts of a system that already existed, so its network is global, its machines move while they run, and its projects hang in a tree. The page starts at a packet on Andromeda and at a VM that changes host without a reboot, and ends at the check on every API call that failed in all regions at once in June 2025.

**Needs**: [Regions & Availability Zones](../../cloud-models/regions-availability-zones/README.md), [Live Migration](../../../operating-systems-virtualization/machine-virtualization/live-migration/README.md). **Leads to**: [Google Cloud Platform / GCP](../../../systems/google-cloud-platform-gcp/README.md), [Warehouse-Scale Computers](../../cloud-internals/warehouse-scale-computers/README.md), [Cloud Warehouses (Snowflake, BigQuery, Redshift)](../../../data-engineering/data-warehousing/cloud-warehouses/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- BigQuery Request Path -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>BigQuery Request Path</h3></td>
    <td><code>BR-01</code></td><td>Access Tokens & Billing Projects</td><td>How the bq command proves who asks and who pays, two separate things</td></tr>
    <tr><td><code>BR-02</code></td><td>BigQuery Slots</td><td>How the job is cut into pieces that read Colossus at the same time</td></tr>
    <tr><td><code>BR-03</code></td><td>Bytes Billed</td><td>Which columns and partitions make the same answer cheap</td></tr>
    <!-- Compute Behavior -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Compute Behavior</h3></td>
    <td><code>CB-04</code></td><td>Custom Machine Types</td><td>What 6 vCPU and 20 GiB cost when no ready size fits</td></tr>
    <tr><td><code>CB-05</code></td><td>Live Migration for Host Maintenance</td><td>How live migration replaced maintenance windows, and who can't use it</td></tr>
    <!-- Global Network -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Global Network</h3></td>
    <td><code>GN-06</code></td><td>Global VPC</td><td>What a global network simplifies, and which mistake it makes possible</td></tr>
    <tr><td><code>GN-07</code></td><td>Network Service Tiers (Premium, Standard)</td><td>What Premium and Standard tier do with a packet leaving Frankfurt</td></tr>
    <tr><td><code>GN-08</code></td><td>Global Anycast Load Balancer</td><td>How the global load balancer takes a connection near the user</td></tr>
    <!-- Resource Hierarchy -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Resource Hierarchy</h3></td>
    <td><code>RH-09</code></td><td>Projects vs Accounts</td><td>What a project isolates and what it shares with its folder</td></tr>
    <tr><td><code>RH-10</code></td><td>Allow & Deny Policies</td><td>Why a grant at the top can't be taken back lower down without a deny policy</td></tr>
    <!-- API Control Plane -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>API Control Plane</h3></td>
    <td><code>AC-11</code></td><td>Service Control</td><td>What checks project, quota and policy on every call, and why it failed everywhere in 2025</td></tr>
    <!-- Google Cloud Discounts -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Google Cloud Discounts</h3></td>
    <td><code>GC-12</code></td><td>Sustained Use Discounts</td><td>How sustained use lowers a price by itself, and how to stack commitments</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>GCP to AWS Terms</td><td>GCP terms for people who think in AWS, and where the translation lies</td></tr>
    <tr><td><code>RF-14</code></td><td>Glossary</td><td>Borg, Colossus, Andromeda, Jupiter, Titanium</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Papers and incident reports behind each claim</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Packet**: Rewritten by a virtual switch on the host
- [L1] **VM**: Moved to another host with a pause below a second
- [L2] **Cell**: A Borg cluster, the unit that software is rolled out to
- [L3] **Region**: Zones on one Jupiter fabric or several
- [L4] **Backbone**: A private network that carries traffic close to the user
- [L5] **Resource tree**: Organization, folder, project, and policies that flow down

## Reference project
marola-analytics, 1 global VPC, 3 regions, 200 VMs, 800 TB in BigQuery

## Running example
One nightly query over 12 TB, from the bq command to Colossus and to a line in the billing export
