<!-- NW-13.10 | plan | M -->
# Microsoft Azure
`NW-13.10` [Cloud](../../README.md) › Cloud Fundamentals › Providers

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Every change in Azure is a PUT of a JSON document to Resource Manager, signed by a token from Entra ID. The page follows one such PUT to the host that runs the new machine, and ends at the enterprises whose licenses and directories chose the cloud for them.

**Needs**: [Regions & Availability Zones](../../cloud-models/regions-availability-zones/README.md). **Leads to**: [Hybrid Identity (Entra ID, Active Directory)](../../accounts-access/hybrid-identity/README.md), [Virtualization Offload (Nitro)](../../cloud-internals/virtualization-offload/README.md), [Microsoft](../../../companies/microsoft/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Azure Resource Manager -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Azure Resource Manager</h3></td>
    <td><code>AR-01</code></td><td>Resource Manager PUT Requests</td><td>How a wanted state travels, and what 201 and 202 oblige the client to do</td></tr>
    <tr><td><code>AR-02</code></td><td>Resource Groups</td><td>What a resource group is for, and the delete that proves it</td></tr>
    <tr><td><code>AR-03</code></td><td>Entra Roles vs Azure Roles</td><td>Why a Global Administrator can't read a blob, until they press one button</td></tr>
    <!-- Azure Placement -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Azure Placement</h3></td>
    <td><code>AP-04</code></td><td>Availability Sets & Fault Domains</td><td>What availability sets promise that zones don't</td></tr>
    <tr><td><code>AP-05</code></td><td>Region Pairs</td><td>What a paired region promises, and why newer regions have none</td></tr>
    <!-- Azure Outages -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Azure Outages</h3></td>
    <td><code>AO-06</code></td><td>South Central US Outage, September 2018</td><td>Why storage engineers chose data over a fast return</td></tr>
    <tr><td><code>AO-07</code></td><td>WAN Router Outage, January 2023</td><td>How one change made every router recompute its paths</td></tr>
    <!-- Licensing & Billing -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Licensing & Billing</h3></td>
    <td><code>LB-08</code></td><td>Azure Hybrid Benefit</td><td>How Hybrid Benefit changes a VM price, and why rivals complain</td></tr>
    <tr><td><code>LB-09</code></td><td>Meter IDs & Price Sheets</td><td>How one VM hour finds its negotiated price on the invoice</td></tr>
    <tr><td><code>LB-10</code></td><td>Azure Arc</td><td>How Arc gives a machine in another building an Azure resource ID</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-11</code></td><td>Azure to AWS Terms</td><td>Azure terms for people who think in AWS</td></tr>
    <tr><td><code>RF-12</code></td><td>Glossary</td><td>Tenant, subscription, scope, stamp, fabric controller</td></tr>
    <tr><td><code>RF-13</code></td><td>Sources</td><td>Papers and incident reviews behind each claim</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Token**: Proof from the directory, about an hour long
- [L1] **PUT**: A JSON document with the wanted state
- [L2] **Resource provider**: The service that owns one type of resource
- [L3] **Host**: Hyper-V with an FPGA or ASIC next to the network port
- [L4] **Subscription**: Quotas and an invoice
- [L5] **Tenant**: One directory above everything
- [L6] **Enterprise agreement**: A three-year contract that also contains Office

## Reference tenant
marola.example, 1 directory, 4 subscriptions, 60 resource groups, 300 VMs in West Europe

## Running example
One az vm create for the finance team, from the login token to the meter ID on the invoice
