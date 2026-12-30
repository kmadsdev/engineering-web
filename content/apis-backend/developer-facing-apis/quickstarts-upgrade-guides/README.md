<!-- ENG-14.48 | plan | S -->
# Quickstarts & Upgrade Guides
`ENG-14.48` [Backend & APIs](../../README.md) › API Contracts › Developer-Facing APIs

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A quickstart wins a developer in five minutes, and an upgrade guide asks the same person for a day of work with no reward. The page goes from one line to copy into a terminal to 41 customers who still run a version from 2016.

**Needs**: [API Versioning (v1, v2, ...)](../../contract-design/api-versioning/README.md), [SDK Design & Generation](../sdk-design-generation/README.md). **Leads to**: [Deprecation & Sunset](../../../system-design/system-evolution/deprecation-sunset/README.md), [Docs as Code](../../../engineering-craft/documentation/docs-as-code/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Quickstart Design -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Quickstart Design</h3></td>
    <td><code>QD-01</code></td><td>Time to First Call</td><td>Which steps stand between a visitor and an id, with seconds for each</td></tr>
    <tr><td><code>QD-02</code></td><td>Tested Code Samples</td><td>How samples are tested like software and filled with the reader's key</td></tr>
    <tr><td><code>QD-03</code></td><td>Quickstart Scope</td><td>Which three facts must wait, and which one can't</td></tr>
    <!-- Upgrade Guides -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Upgrade Guides</h3></td>
    <td><code>UG-04</code></td><td>Personalized Impact Report</td><td>How a guide built from the customer's own requests beats a changelog</td></tr>
    <tr><td><code>UG-05</code></td><td>Change Entry Structure</td><td>Before, after, why and how to check it</td></tr>
    <tr><td><code>UG-06</code></td><td>Per-Request Version Override</td><td>How an override per call lowers the fear</td></tr>
    <tr><td><code>UG-07</code></td><td>Codemods</td><td>What a script can change in a customer's code, and what it can't</td></tr>
    <tr><td><code>UG-08</code></td><td>Migration Outreach</td><td>Which channel reaches the owner of a forgotten server</td></tr>
    <tr><td><code>UG-09</code></td><td>Failures</td><td>A quickstart that used a dead version, a deadline that was moved three times</td></tr>
    <!-- Reference -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Command**: One line that can be copied and works
- [L1] **First success**: An order id on the screen
- [L2] **Integration**: Code that will run for years without its author
- [L3] **Change notice**: Whether this affects me, and until when
- [L4] **Campaign**: Mail, dashboard and calls for those who remain
- [L5] **Business**: Developers who recommend the platform or warn about it

## Reference texts
The first-order guide of Orchard, and the upgrade from 2024-05-01 to 2026-09-15

## Running example
One developer creates an order on day 1 and upgrades the integration two years later
