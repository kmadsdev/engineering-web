<!-- NW-13.27 | plan | M -->
# Landing Zones & Account Structure
`NW-13.27` [Cloud](../../README.md) › Cloud Services › Accounts & Access

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

An account is the only wall in a cloud that is closed by default, for access, quota and invoice at the same time. The page starts at the root user of one empty account and its first ten settings, builds the tree above it, and ends at an organization that creates an account in 15 minutes and closes one without losing data.

**Needs**: [Cloud IAM Roles & Policies](../cloud-iam-roles-policies/README.md). **Leads to**: [Resource Tagging](../resource-tagging/README.md), [Cost Allocation & Showback](../../finops/cost-allocation-showback/README.md), [Policy as Code (OPA, Sentinel)](../../../devops-platform/provisioning/policy-as-code/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Account Isolation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Account Isolation</h3></td>
    <td><code>AC-01</code></td><td>Account Boundary</td><td>Access, quotas and cost by default, and what still leaks through</td></tr>
    <tr><td><code>AC-02</code></td><td>Single-Account Risk</td><td>How a test script ends in production, and what else is shared</td></tr>
    <tr><td><code>AC-03</code></td><td>Code Spaces Breach, 2014</td><td>How one stolen console login ended a company in 12 hours</td></tr>
    <!-- Organization Tree -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Organization Tree</h3></td>
    <td><code>OT-04</code></td><td>Organizational Units</td><td>Why the org chart makes a bad tree</td></tr>
    <tr><td><code>OT-05</code></td><td>Management Account</td><td>Which powers can't be limited there</td></tr>
    <tr><td><code>OT-06</code></td><td>Preventive Guardrails</td><td>Deny statements worth having on the first day</td></tr>
    <!-- Shared Accounts -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Shared Accounts</h3></td>
    <td><code>SA-07</code></td><td>Central Log Archive</td><td>Where audit records go, and who may read them</td></tr>
    <tr><td><code>SA-08</code></td><td>Cross-Account Backups</td><td>Which account survives a stolen administrator</td></tr>
    <tr><td><code>SA-09</code></td><td>Central Network Account</td><td>What the network team shares and what it keeps</td></tr>
    <!-- Account Lifecycle -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Account Lifecycle</h3></td>
    <td><code>AL-10</code></td><td>Account Vending</td><td>Every step from Resale's request to the first deploy</td></tr>
    <tr><td><code>AL-11</code></td><td>Baseline Rollout</td><td>Baseline versions, waves and drift</td></tr>
    <tr><td><code>AL-12</code></td><td>Account Closure</td><td>What must be found, moved and proved before the last click</td></tr>
    <tr><td><code>AL-13</code></td><td>Landing Zone Retrofit</td><td>How a company with 12 grown accounts gets there</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>New Account Checklist</td><td>What to do in an empty account, in order, and why</td></tr>
    <tr><td><code>RF-15</code></td><td>Glossary</td><td>Organization, unit, guardrail, baseline</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every claim comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Root user**: One email address that can close everything
- [L1] **Account**: A wall for access, quotas and cost
- [L2] **Guardrail**: A rule that even the account's administrator can't change
- [L3] **Unit**: A branch of the tree with the same rules
- [L4] **Shared accounts**: Logs, network, security, backups
- [L5] **Organization**: One bill, one directory, one way in

## Reference organization
Marola, 60 accounts, 5 units, 80 VPCs, 1 management account with no workloads

## Running example
A new team, Resale, asks on Monday and deploys to its own account the same day
