<!-- AD-07.67 | plan | S -->
# Deprecation & Sunset
`AD-07.67` [System Design](../../README.md) › Service Boundaries › System Evolution

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Everything you ship is a promise, and ending it is work that nobody plans. The page starts with one request to an old endpoint and the key that sent it and ends with a calendar that switches off one old thing per month.

**Needs**: [Expand & Contract](../expand-contract/README.md). **Leads to**: [API Versioning (v1, v2, ...)](../../../apis-backend/contract-design/api-versioning/README.md), [Backward Compatibility](../../../apis-backend/contract-design/backward-compatibility/README.md), [Quickstarts & Upgrade Guides](../../../apis-backend/developer-facing-apis/quickstarts-upgrade-guides/README.md), [Retention & Deletion](../../../data-engineering/data-governance/retention-deletion/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Usage Discovery -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Usage Discovery</h3></td>
    <td><code>UD-01</code></td><td>Client Identification</td><td>Finding a phone number behind a key</td></tr>
    <tr><td><code>UD-02</code></td><td>Maintenance Cost</td><td>Machines, upgrades and slower features per month</td></tr>
    <!-- Sunset Process -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Sunset Process</h3></td>
    <td><code>SP-03</code></td><td>Deprecation & Sunset Headers</td><td><code>Deprecation</code> and <code>Sunset</code>, and who reads them</td></tr>
    <tr><td><code>SP-04</code></td><td>Assisted Migration</td><td>When writing the customer's patch is the cheapest way</td></tr>
    <tr><td><code>SP-05</code></td><td>Brownouts</td><td>Planned brownouts that find the silent users</td></tr>
    <tr><td><code>SP-06</code></td><td>Last Remaining Clients</td><td>Extend, charge, replace or cut</td></tr>
    <tr><td><code>SP-07</code></td><td>Shutdown & Deletion</td><td>Two dates with a quiet month between them</td></tr>
    <!-- Failures -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Failures</h3></td>
    <td><code>FA-08</code></td><td>Forgotten Internal Client</td><td>How the last user was the company itself</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Request**: An old endpoint, a key, a name behind it
- [L1] **Header**: A date that a program can read
- [L2] **Brownout**: Ten minutes off, on purpose
- [L3] **Tail**: The last nine customers
- [L4] **Portfolio**: What is alive, what it costs, what ends next

## Reference SaaS
Folha's API v1, 1,140 customers in January, 9 in November, off in December

## Running example
The last of 1,140 customers on v1, a machine in a cupboard at a dentist's office
