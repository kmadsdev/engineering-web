<!-- AD-07.36 | plan | S -->
# Vertical Slice Architecture
`AD-07.36` [System Design](../../README.md) › Architecture Styles › Code Organization Styles

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A feature is one request from the button to the table, so put it in one folder. The page starts with one commit that touches eight directories and ends with a codebase where deleting a feature means deleting a folder.

**Needs**: [Layered Monolith](../../single-deployment-styles/layered-monolith/README.md). **Leads to**: [Modular Monolith](../../single-deployment-styles/modular-monolith/README.md), [CQRS](../../event-patterns/cqrs/README.md), [High Cohesion & Low Coupling](../../../low-level-design/coupling-cohesion/high-cohesion-low-coupling/README.md), [DRY Principle](../../../low-level-design/simplicity/dry-principle/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Slices -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Slices</h3></td>
    <td><code>SL-01</code></td><td>Change Coupling in Git History</td><td>Measuring which files change together</td></tr>
    <tr><td><code>SL-02</code></td><td>Feature Folder</td><td>"Resend an invoice" from request to table</td></tr>
    <tr><td><code>SL-03</code></td><td>Per-Slice Design</td><td>Plain SQL here, a rich model there</td></tr>
    <!-- Shared Code -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Shared Code</h3></td>
    <td><code>SC-04</code></td><td>Duplication vs Wrong Abstraction</td><td>Two similar lines against one wrong abstraction</td></tr>
    <tr><td><code>SC-05</code></td><td>Shared Domain Rules</td><td>Pulling a rule down into the domain</td></tr>
    <!-- Failures -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Failures</h3></td>
    <td><code>FA-06</code></td><td>Divergent Business Rules</td><td>When no slice owned the rule</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-07</code></td><td>Code Lab</td><td>Find files that change together in a git history</td></tr>
    <tr><td><code>RF-08</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Commit**: The files that changed together
- [L1] **Slice**: Request, rule, query and test in one folder
- [L2] **Seam**: What two slices may share
- [L3] **App**: 64 folders named after what users do
- [L4] **Team**: Work in parallel without a merge conflict

## Reference app
Folha's back office, 64 features, one folder each, 9 engineers

## Running example
The feature "resend an invoice", in one folder of 5 files, next to 63 others
