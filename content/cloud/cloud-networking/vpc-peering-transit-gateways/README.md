<!-- NW-13.23 | plan | M -->
# VPC Peering & Transit Gateways
`NW-13.23` [Cloud](../../README.md) › Cloud Services › Cloud Networking

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Peering adds one more mapping to the lookup on the host, a transit gateway adds a router in the middle. The page starts at one route that points to another VPC, counts the lines of a mesh with 80 corners, and ends at a company network where production, development and a bought company meet under rules.

**Needs**: [Virtual Private Cloud (VPC)](../virtual-private-cloud/README.md), [Routing Tables](../../../networking/routing/routing-tables/README.md). **Leads to**: [Hybrid Links (Direct Connect, Site-to-Site VPN)](../hybrid-links/README.md), [Private Endpoints (PrivateLink)](../private-endpoints/README.md), [Landing Zones & Account Structure](../../accounts-access/landing-zones-account-structure/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- VPC Peering -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>VPC Peering</h3></td>
    <td><code>VP-01</code></td><td>Peered Packet Forwarding</td><td>What peering changes on the host, and why it adds no hop</td></tr>
    <tr><td><code>VP-02</code></td><td>Non-Transitive Peering</td><td>Why routes don't pass through a peered VPC, and why that's wanted</td></tr>
    <tr><td><code>VP-03</code></td><td>Full Mesh Growth</td><td>Where the mesh ends, by lines, routes and quotas</td></tr>
    <!-- Transit Gateway -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Transit Gateway</h3></td>
    <td><code>TG-04</code></td><td>Route Table Association & Propagation</td><td>How association and propagation separate dev from prod</td></tr>
    <tr><td><code>TG-05</code></td><td>Appliance Mode & Symmetric Routing</td><td>Why replies return in another zone and get dropped</td></tr>
    <tr><td><code>TG-06</code></td><td>Propagated Default Routes</td><td>How one attachment can pull the traffic of 80 networks</td></tr>
    <tr><td><code>TG-07</code></td><td>Transit Gateway Bandwidth Limits</td><td>Which limits hold per zone, per attachment and per flow</td></tr>
    <tr><td><code>TG-08</code></td><td>Inter-Region Peering</td><td>What changes with distance, and what can't be referenced anymore</td></tr>
    <!-- Topology Choice -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Topology Choice</h3></td>
    <td><code>TC-09</code></td><td>Hub, Mesh & Shared Subnets</td><td>Marola's 80 VPCs costed three ways</td></tr>
    <tr><td><code>TC-10</code></td><td>Peering vs Private Endpoints</td><td>When a private endpoint should replace the route</td></tr>
    <tr><td><code>TC-11</code></td><td>Mergers with Overlapping Addresses</td><td>How two overlapping networks talk during the first 100 days</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-12</code></td><td>Mesh Arithmetic</td><td>Links, routes and dollars as the number of VPCs grows</td></tr>
    <tr><td><code>RF-13</code></td><td>Glossary</td><td>Attachment, association, propagation, blackhole route</td></tr>
    <tr><td><code>RF-14</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Route entry**: A prefix and a target in another account
- [L1] **Peering**: Two address spaces in one lookup, no box between
- [L2] **Attachment**: An interface per zone that feeds a shared router
- [L3] **Route domain**: A table that decides who sees whom
- [L4] **Region pair**: A backbone link with distance and a price
- [L5] **Estate**: All networks a company owns or has bought

## Reference estate
80 VPCs in 2 regions, 3 route domains, 60 TB per month between them

## Running example
The analytics VPC wants to read from orders, and must not reach payments through it
