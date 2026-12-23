<!-- AD-07.63 | plan | S -->
# Branch by Abstraction
`AD-07.63` [System Design](../../README.md) › Service Boundaries › System Evolution

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Put a wall in front of the old part, build the new one behind the same wall, and change over while everyone keeps shipping. The page starts with one direct call to a library and ends with 300 callers that never noticed.

**Needs**: [Interfaces](../../../low-level-design/building-blocks/interfaces/README.md). **Leads to**: [Feature Flags](../../../devops-platform/release-strategies/feature-flags/README.md), [Strangler Fig](../strangler-fig/README.md), [Parallel Run (Shadow Traffic)](../parallel-run/README.md), [Bridge](../../../low-level-design/structural-patterns/bridge/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Procedure -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Procedure</h3></td>
    <td><code>PR-01</code></td><td>Long-Lived Branch Cost</td><td>25 merges per day times 12 weeks of conflicts</td></tr>
    <tr><td><code>PR-02</code></td><td>Abstraction Seam</td><td>Making it from what callers need</td></tr>
    <tr><td><code>PR-03</code></td><td>Parallel Implementations</td><td>Building the new part in the open, switched off</td></tr>
    <tr><td><code>PR-04</code></td><td>Caller Migration</td><td>By file, by user, by percentage</td></tr>
    <tr><td><code>PR-05</code></td><td>Abstraction Removal</td><td>The step that everyone forgets</td></tr>
    <!-- Alternatives -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Alternatives</h3></td>
    <td><code>AL-06</code></td><td>Branch by Abstraction vs Strangler Fig</td><td>What makes it different from a strangler</td></tr>
    <!-- Failures -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Failures</h3></td>
    <td><code>FA-07</code></td><td>Legacy-Shaped Interface</td><td>How the new engine inherited the old engine's limits</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Call**: Direct, to something you want to lose
- [L1] **Seam**: An interface that both can satisfy
- [L2] **Toggle**: Old for 99 %, new for 1 %
- [L3] **Main branch**: Always shippable, during all five weeks
- [L4] **Cleanup**: The wall goes when the old part is gone

## Reference shop
Maré replaces its search client, 300 call sites, 26 engineers, 25 merges per day

## Running example
The call `solr.query(...)` in the category page, one of 300, over five weeks
