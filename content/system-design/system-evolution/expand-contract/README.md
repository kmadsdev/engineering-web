<!-- AD-07.65 | plan | M -->
# Expand & Contract
`AD-07.65` [System Design](../../README.md) › Service Boundaries › System Evolution

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

During every deploy two versions of your program are alive, and both must be right. The page starts with one column called `name` that must become two and ends with a habit that lets a company change any contract without a maintenance window.

**Needs**: [Rolling Updates](../../../devops-platform/release-strategies/rolling-updates/README.md). **Leads to**: [Live Data Migration (Dual Writes)](../live-data-migration/README.md), [Online Schema Changes](../../../data-storage/day-to-day-operations/online-schema-changes/README.md), [Backward Compatibility](../../../apis-backend/contract-design/backward-compatibility/README.md), [Schema Registry & Evolution](../../../data-engineering/serialization-formats/schema-registry-evolution/README.md), [Deprecation & Sunset](../deprecation-sunset/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Version Coexistence -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Version Coexistence</h3></td>
    <td><code>VC-01</code></td><td>Rolling Deploy Overlap</td><td>Drawing old and new code against old and new schema</td></tr>
    <tr><td><code>VC-02</code></td><td>Breaking Column Rename</td><td><code>ALTER TABLE ... RENAME</code> in front of 12 old instances</td></tr>
    <tr><td><code>VC-03</code></td><td>Compatibility Matrix</td><td>The compatibility table for one change</td></tr>
    <!-- Migration Phases -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Migration Phases</h3></td>
    <td><code>MP-04</code></td><td>Expand (Add Column)</td><td>A nullable column, and the lock that it needs for a moment</td></tr>
    <tr><td><code>MP-05</code></td><td>Dual Write to Both Columns</td><td>Code or trigger, and which one is the truth</td></tr>
    <tr><td><code>MP-06</code></td><td>Backfill Phase</td><td>Filling old rows in batches while both columns are written</td></tr>
    <tr><td><code>MP-07</code></td><td>Read Switch</td><td>The step that you can still take back</td></tr>
    <tr><td><code>MP-08</code></td><td>Contract (Drop Column)</td><td>Waiting for the last reader, and proving that there's none</td></tr>
    <!-- Other Contracts -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Other Contracts</h3></td>
    <td><code>OC-09</code></td><td>Queued Messages</td><td>Old events that arrive after the new code</td></tr>
    <tr><td><code>OC-10</code></td><td>Enum Values & Required Fields</td><td>Small changes that need the full dance</td></tr>
    <tr><td><code>OC-11</code></td><td>Mobile Clients</td><td>A contract phase of two years</td></tr>
    <!-- Discipline -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Discipline</h3></td>
    <td><code>DI-12</code></td><td>Rollback Safety</td><td>Why a rollback decides the order of steps</td></tr>
    <tr><td><code>DI-13</code></td><td>Abandoned Contract Phase</td><td>How 60 dead columns made every query guess</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Code Lab</td><td>The five steps as SQL on a small table with two app versions</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Column**: Read by code that you're about to replace
- [L1] **Deploy**: Six minutes in which two versions live
- [L2] **Phase**: Old and new are both right
- [L3] **Contract**: A column, a message, an endpoint, a file
- [L4] **Company**: Clients you can't deploy

## Reference shop
Maré's table customers, 20 M rows, 24 instances, rolling deploys of 6 minutes, PostgreSQL 17

## Running example
The column `name` becomes `first_name` and `last_name`, in five deploys and no downtime
