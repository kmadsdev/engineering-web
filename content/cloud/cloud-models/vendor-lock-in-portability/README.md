<!-- NW-13.05 | plan | M -->
# Vendor Lock-In & Portability
`NW-13.05` [Cloud](../../README.md) › Cloud Fundamentals › Cloud Models

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Lock-in is a switching cost, so it can be estimated like any other cost. The page starts at one API call whose behavior exists at only one provider and at one gigabyte that is billed on the way out, and ends at a contract negotiation where a believable exit is worth a discount.

**Needs**: [Public, Private, Hybrid & Multi-Cloud](../public-private-hybrid-multi-cloud/README.md), [Data Transfer Costs](../../finops/data-transfer-costs/README.md). **Leads to**: [Sovereign Clouds](../../data-centers/sovereign-clouds/README.md), [Savings Plans & Reserved Capacity](../../finops/savings-plans-reserved-capacity/README.md), [Terraform & OpenTofu](../../../devops-platform/provisioning/terraform-opentofu/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Sources of Lock-In -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Sources of Lock-In</h3></td>
    <td><code>SL-01</code></td><td>S3 API Compatibility</td><td>Where S3-compatible stores differ in conditions, listing and errors</td></tr>
    <tr><td><code>SL-02</code></td><td>Data Gravity</td><td>How many days and dollars the bytes need at 10 and 100 Gbit/s</td></tr>
    <tr><td><code>SL-03</code></td><td>IAM Lock-In</td><td>Why authorization is the stickiest layer</td></tr>
    <tr><td><code>SL-04</code></td><td>Remaining Commitments</td><td>What remains to be paid when the last server is gone</td></tr>
    <!-- Exit Cost Estimate -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Exit Cost Estimate</h3></td>
    <td><code>EC-05</code></td><td>Switching Cost per Service</td><td>How to score code, data, operations and skill for 100 services</td></tr>
    <tr><td><code>EC-06</code></td><td>Abstraction Layer Cost</td><td>When an abstraction costs more than the exit it prepares</td></tr>
    <!-- Portable Design -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Portable Design</h3></td>
    <td><code>PD-07</code></td><td>Open Data Formats</td><td>Why Parquet and SQL outlive any wrapper library</td></tr>
    <tr><td><code>PD-08</code></td><td>Container Portability</td><td>What a Kubernetes manifest still assumes about one cloud</td></tr>
    <tr><td><code>PD-09</code></td><td>Dual-Write Migration</td><td>Double writes, backfill, compare, switch, and the way back</td></tr>
    <!-- Regulation & Negotiation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Regulation & Negotiation</h3></td>
    <td><code>RN-10</code></td><td>EU Data Act</td><td>What the law has demanded from providers since September 2025 about switching</td></tr>
    <tr><td><code>RN-11</code></td><td>Exit Option in Renewals</td><td>How a tested exit changes a renewal talk</td></tr>
    <tr><td><code>RN-12</code></td><td>License Changes (VMware, Redis)</td><td>What VMware and Redis users learned about licenses</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Exit Worksheet</td><td>Every input of the estimate with Marola's value</td></tr>
    <tr><td><code>RF-14</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every claim comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **API call**: A signature and an error code that code depends on
- [L1] **Semantics**: What a retry, a condition or an ordering promise means
- [L2] **Byte**: Weight that must cross a wire to leave
- [L3] **Identity**: Roles and policies, which no other cloud can read
- [L4] **Skill**: What 60 engineers know by heart
- [L5] **Contract**: Committed spend that runs until a date

## Reference exit
Marola leaves its provider with 3 PB of objects, 400 TB of disks, 100 services and 1,900 IAM roles

## Running example
The seat reservation, one conditional write in DynamoDB, rebuilt on PostgreSQL
