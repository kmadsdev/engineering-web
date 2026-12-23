<!-- NW-13.20 | plan | S -->
# Public & Private Subnets
`NW-13.20` [Cloud](../../README.md) › Cloud Services › Cloud Networking

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

No checkbox makes a subnet public. A default route to an internet gateway does. The page starts at the lookup for 0.0.0.0/0, places every part of a ticket shop on one side or the other, and ends at the audit question that every company gets, which machines can the internet reach.

**Needs**: [Virtual Private Cloud (VPC)](../virtual-private-cloud/README.md), [Private Addresses & NAT](../../../networking/ip-addressing/private-addresses-nat/README.md). **Leads to**: [Internet & NAT Gateways](../internet-nat-gateways/README.md), [Security Groups & Network ACLs](../security-groups-network-acls/README.md), [Attack Surface Reduction](../../../security/core-principles/attack-surface-reduction/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Internet Reachability -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Internet Reachability</h3></td>
    <td><code>IR-01</code></td><td>Conditions for Inbound Access</td><td>Route, public address and open rule, and why two aren't enough</td></tr>
    <tr><td><code>IR-02</code></td><td>Outbound-Only Access</td><td>The difference between being reached and reaching</td></tr>
    <tr><td><code>IR-03</code></td><td>Main Route Table</td><td>How a new subnet becomes public without anyone deciding it</td></tr>
    <!-- Subnet Tiers -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Subnet Tiers</h3></td>
    <td><code>ST-04</code></td><td>Load Balancer Subnet Addresses</td><td>Why a full public subnet stops the growth of a managed balancer</td></tr>
    <tr><td><code>ST-05</code></td><td>Isolated Data Subnets</td><td>What a database subnet loses and gains with no way out</td></tr>
    <tr><td><code>ST-06</code></td><td>Tier Address Allocation</td><td>Why the public tier gets a /22 and the applications a /19</td></tr>
    <tr><td><code>ST-07</code></td><td>Bastion Replacement (Session Manager)</td><td>How an outbound agent or an endpoint replaces the machine with port 22</td></tr>
    <!-- Reachability Audit -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Reachability Audit</h3></td>
    <td><code>RA-08</code></td><td>Reachability Analysis</td><td>How reachability analysis finds the path nobody drew</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Address Count</td><td>Usable addresses per prefix length, minus the reserved five</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>Where every claim comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Route**: 0.0.0.0/0 and the target next to it
- [L1] **Address**: A public one, given at launch or never
- [L2] **Subnet**: A range in one zone with one route table
- [L3] **Tier**: Doors, applications, data
- [L4] **Audit**: A list of everything a stranger can reach

## Reference layout
mar-prod, 3 zones with a public /22, a private /19 and a data /22 each

## Running example
The bastion host that became reachable when someone attached the wrong route table
