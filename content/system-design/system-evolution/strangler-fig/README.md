<!-- AD-07.62 | plan | M -->
# Strangler Fig
`AD-07.62` [System Design](../../README.md) › Service Boundaries › System Evolution

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A fig grows around a tree until the tree isn't needed any more. The page starts with one URL that is answered by new code and ends on the day when a 19 year old core is switched off, a day that most such projects never reach.

**Needs**: [Anti-Corruption Layer](../../domain-driven-design/anti-corruption-layer/README.md). **Leads to**: [Parallel Run (Shadow Traffic)](../parallel-run/README.md), [Branch by Abstraction](../branch-by-abstraction/README.md), [Live Data Migration (Dual Writes)](../live-data-migration/README.md), [Mainframes & COBOL](../../../internet-platforms/enterprise-systems/mainframes-cobol/README.md), [Gateway Routing](../../../apis-backend/api-gateway/gateway-routing/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- First Extraction -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>First Extraction</h3></td>
    <td><code>FE-01</code></td><td>Interception Point</td><td>Proxy, API, screen or event stream in front of the old core</td></tr>
    <tr><td><code>FE-02</code></td><td>Read-Only Route Migration</td><td>One read-only route, step by step</td></tr>
    <tr><td><code>FE-03</code></td><td>Route Rollback</td><td>Why every route keeps its way home</td></tr>
    <!-- Shared Data -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Shared Data</h3></td>
    <td><code>SD-04</code></td><td>Account Write Ownership</td><td>One writer at a time, per slice</td></tr>
    <tr><td><code>SD-05</code></td><td>Bidirectional Synchronization</td><td>Synchronizing both ways, and its three traps</td></tr>
    <!-- Sequencing -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Sequencing</h3></td>
    <td><code>SE-06</code></td><td>Migration Priority</td><td>Ordering 412 transactions</td></tr>
    <tr><td><code>SE-07</code></td><td>Unused Feature Removal</td><td>The 30 % that you can switch off instead of moving</td></tr>
    <tr><td><code>SE-08</code></td><td>Undocumented Behavior</td><td>Finding behavior that no document mentions</td></tr>
    <!-- Completion -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Completion</h3></td>
    <td><code>CO-09</code></td><td>Long-Tail Migration Cost</td><td>Why year five costs as much as years one to three</td></tr>
    <tr><td><code>CO-10</code></td><td>Dual Running Cost</td><td>The double cost, computed per month</td></tr>
    <tr><td><code>CO-11</code></td><td>Legacy Shutdown</td><td>Archive, legal access, and the job that still ran</td></tr>
    <tr><td><code>CO-12</code></td><td>Unfinished Migrations</td><td>How each new architect started a new fig and none finished</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-14</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Route**: Answered by the new system since Tuesday
- [L1] **Facade**: The place where the traffic is divided
- [L2] **Slice**: Behavior, data and users that move together
- [L3] **Bridge**: Two systems that both think they own an account
- [L4] **Curve**: 412 transactions going to zero
- [L5] **Switch**: The power button of the old machine

## Reference bank
Ipê's core, 3 M lines, 412 transactions, 6 M accounts, replaced over 5 years

## Running example
The transaction "show balance", the first of 412 to leave, and "close account", the last
