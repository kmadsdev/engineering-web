<!-- NW-13.02 | plan | S -->
# Shared Responsibility Model
`NW-13.02` [Cloud](../../README.md) › Cloud Fundamentals › Cloud Models

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A provider secures the concrete, the hypervisor and the API, and the customer secures what they ask that API to do. The page starts at one public flag on one bucket and ends at an auditor who wants evidence for both halves.

**Needs**: [IaaS, PaaS, SaaS & FaaS](../iaas-paas-saas-faas/README.md). **Leads to**: [Cloud IAM Roles & Policies](../../accounts-access/cloud-iam-roles-policies/README.md), [Security Misconfiguration](../../../security/web-vulnerabilities/security-misconfiguration/README.md), [Cloud Posture Management (CSPM)](../../../security/hardening/cloud-posture-management/README.md), [SOC 2](../../../security/compliance/soc-2/README.md), [Well-Architected Reviews](../well-architected-reviews/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Responsibility Boundary -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Responsibility Boundary</h3></td>
    <td><code>RB-01</code></td><td>Bucket Security Controls</td><td>Which switches around a single object belong to whom</td></tr>
    <tr><td><code>RB-02</code></td><td>Responsibility by Service Type</td><td>What you stop patching from VM to database to function</td></tr>
    <tr><td><code>RB-03</code></td><td>Shared Controls</td><td>Why encryption, logs and backups fail in the gap between two teams</td></tr>
    <!-- Customer & Provider Breaches -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Customer & Provider Breaches</h3></td>
    <td><code>CP-04</code></td><td>Snowflake Customer Breaches, 2024</td><td>Who was responsible when stolen passwords opened well-run platforms</td></tr>
    <tr><td><code>CP-05</code></td><td>Cross-Tenant Vulnerabilities</td><td>What a cross-tenant bug looks like, and what a customer can still do about it</td></tr>
    <tr><td><code>CP-06</code></td><td>Durability vs Backup</td><td>Why eleven nines don't help against your own delete call</td></tr>
    <!-- Compliance Evidence -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Compliance Evidence</h3></td>
    <td><code>CE-07</code></td><td>Inherited Controls</td><td>What an auditor accepts from the provider's report and what you must show</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every claim comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Policy bit**: One statement decides whether a stranger can read
- [L1] **Resource**: A bucket, a disk, a database with its own switches
- [L2] **Guest**: Kernel and packages, yours on a VM and theirs on a function
- [L3] **Host**: Hypervisor, firmware and disk destruction, never yours
- [L4] **Contract**: The text that says who pays after an incident
- [L5] **Audit**: Two sets of evidence joined into one report

## Reference system
Marola's order export, one bucket, one role, one database and one function in 1 account

## Running example
A CSV with 2 million orders, readable by the whole internet because of one policy statement
