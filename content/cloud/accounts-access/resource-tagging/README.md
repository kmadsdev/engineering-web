<!-- NW-13.30 | plan | S -->
# Resource Tagging
`NW-13.30` [Cloud](../../README.md) › Cloud Services › Accounts & Access

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A tag is a key and a value that the platform stores and doesn't understand. The page starts at the 128 and 256 characters of one pair, shows who reads it, from the invoice to an access policy, and ends at a company that needs 95 % of its spend to have an owner by the end of the quarter.

**Needs**: [Landing Zones & Account Structure](../landing-zones-account-structure/README.md). **Leads to**: [Cost Allocation & Showback](../../finops/cost-allocation-showback/README.md), [Attribute-Based Access Control (ABAC)](../../../security/authorization/attribute-based-access-control/README.md), [Reusable Modules](../../../devops-platform/provisioning/reusable-modules/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Tag Schema -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Tag Schema</h3></td>
    <td><code>TS-01</code></td><td>Tag Case & Spelling</td><td>How case and typing errors split one owner into three</td></tr>
    <tr><td><code>TS-02</code></td><td>Mandatory Tag Keys</td><td>Which questions a schema must answer, and which belong in a catalog</td></tr>
    <!-- Tag Consumers -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Tag Consumers</h3></td>
    <td><code>TC-03</code></td><td>Cost Allocation Tags</td><td>Why a tag must be activated first, and what a backfill can't repair</td></tr>
    <tr><td><code>TC-04</code></td><td>Tag Permissions</td><td>What an attacker gains from the right to change tags</td></tr>
    <tr><td><code>TC-05</code></td><td>Expiry Tags & Cleanup Scripts</td><td>Why expiry tags need a dry run and an owner to warn</td></tr>
    <!-- Tag Coverage -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Tag Coverage</h3></td>
    <td><code>TA-06</code></td><td>Tag Enforcement at Creation</td><td>Defaults in templates, refusal at creation, repair afterwards</td></tr>
    <tr><td><code>TA-07</code></td><td>Untaggable Costs</td><td>How support fees, transfer and shared clusters are handled instead</td></tr>
    <tr><td><code>TA-08</code></td><td>Orphaned Resources</td><td>Creation logs, attachments, and the day it's switched off</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Schema and Checks</td><td>Marola's 5 keys with allowed values and a query for gaps</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>Where every claim comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Pair**: A key and a value, both case-sensitive
- [L1] **Resource**: Up to 50 user tags, if the type supports them
- [L2] **Template**: The place where tags are born right or not at all
- [L3] **Reader**: Invoice, policy, script, search
- [L4] **Organization**: A small vocabulary that everyone keeps

## Reference schema
5 keys, 60 accounts, 41,000 resources, 71 % of cost tagged on day one

## Running example
vol-0a4711, a disk without tags that costs $410 per month and belongs to nobody
