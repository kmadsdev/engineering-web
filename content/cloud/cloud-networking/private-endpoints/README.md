<!-- NW-13.24 | plan | M -->
# Private Endpoints (PrivateLink)
`NW-13.24` [Cloud](../../README.md) › Cloud Services › Cloud Networking

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A private endpoint is an address in your subnet that belongs to a service somewhere else. The page starts at a DNS name that suddenly answers 10.40.8.23, follows the flow through two translations into a stranger's VPC, and ends at a market where vendors sell to banks because no packet touches the public internet.

**Needs**: [Virtual Private Cloud (VPC)](../virtual-private-cloud/README.md), [DNS Resolution](../../../networking/dns/dns-resolution/README.md), [Security Groups & Network ACLs](../security-groups-network-acls/README.md). **Leads to**: [Data Transfer Costs](../../finops/data-transfer-costs/README.md), [Cloud IAM Roles & Policies](../../accounts-access/cloud-iam-roles-policies/README.md), [Zero Trust](../../../security/core-principles/zero-trust/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Interface Endpoints -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Interface Endpoints</h3></td>
    <td><code>IE-01</code></td><td>Private DNS Names</td><td>How private DNS sends an unchanged client to a local address</td></tr>
    <tr><td><code>IE-02</code></td><td>Endpoint DNS from On-Premises</td><td>Why it works in the cloud and fails from the office</td></tr>
    <tr><td><code>IE-03</code></td><td>Double NAT</td><td>Why overlapping addresses don't matter and the provider can't call back</td></tr>
    <tr><td><code>IE-04</code></td><td>Client Identification (Proxy Protocol)</td><td>How the provider learns the customer when every source address is its own</td></tr>
    <!-- Endpoint Types & Cost -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Endpoint Types & Cost</h3></td>
    <td><code>ET-05</code></td><td>Gateway Endpoints</td><td>How a gateway endpoint works without an interface and without a fee</td></tr>
    <tr><td><code>ET-06</code></td><td>Interface Endpoint Cost</td><td>When three zones times 20 services cost more than the NAT they replace</td></tr>
    <!-- Endpoint Access Control -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Endpoint Access Control</h3></td>
    <td><code>EA-07</code></td><td>Endpoint Policies</td><td>How an endpoint policy stops a stolen key from filling a stranger's bucket</td></tr>
    <tr><td><code>EA-08</code></td><td>Data Perimeters</td><td>Which three conditions together say our people, our networks, our data</td></tr>
    <!-- Endpoint Services -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Endpoint Services</h3></td>
    <td><code>ES-09</code></td><td>Provider-Side Scaling</td><td>Acceptance, zones, quotas and noisy neighbors for the vendor</td></tr>
    <tr><td><code>ES-10</code></td><td>Zone Mismatch</td><td>What the customer sees when zones don't line up</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-11</code></td><td>Endpoint vs NAT Break-Even</td><td>Break-even in GB per month, per service</td></tr>
    <tr><td><code>RF-12</code></td><td>Glossary</td><td>Endpoint, endpoint service, gateway endpoint, Private Service Connect</td></tr>
    <tr><td><code>RF-13</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **DNS answer**: The same name, a private address
- [L1] **Interface**: A local address with a security group in front of it
- [L2] **Flow service**: Translates twice and keeps the pair
- [L3] **Provider**: A load balancer that sees no customer address
- [L4] **Endpoint policy**: Which accounts and actions may pass this door
- [L5] **Market**: Hundreds of customers behind one offer

## Reference endpoint
vpce-orders, 3 interfaces in 3 zones, 1 provider with 400 customers

## Running example
A fraud check at a vendor, called from checkout with no route, no peering and no public address
