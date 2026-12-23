<!-- AD-07.41 | plan | S -->
# Context Mapping
`AD-07.41` [System Design](../../README.md) › Architecture Styles › Domain-Driven Design

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

An arrow between two systems is also a relation between two teams, and one of them can say no. The page starts with one renamed field and ends with a map that shows a director which team is waiting for whom.

**Needs**: [Bounded Contexts](../bounded-contexts/README.md). **Leads to**: [Anti-Corruption Layer](../anti-corruption-layer/README.md), [Backward Compatibility](../../../apis-backend/contract-design/backward-compatibility/README.md), [Contract-First Design](../../../apis-backend/contract-design/contract-first-design/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Power Relations -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Power Relations</h3></td>
    <td><code>PR-01</code></td><td>Upstream & Downstream</td><td>Who has to react when a field changes</td></tr>
    <tr><td><code>PR-02</code></td><td>Influence Test</td><td>Finding the real power by asking for something small</td></tr>
    <!-- Relationship Patterns -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Relationship Patterns</h3></td>
    <td><code>RP-03</code></td><td>Partnership & Shared Kernel</td><td>Shared kernel and partnership, and what each costs in meetings</td></tr>
    <tr><td><code>RP-04</code></td><td>Customer-Supplier</td><td>Customer and supplier, with tests that the customer writes</td></tr>
    <tr><td><code>RP-05</code></td><td>Conformist & Separate Ways</td><td>Conform, translate or walk away</td></tr>
    <tr><td><code>RP-06</code></td><td>Open Host Service & Published Language</td><td>An open service with a published language</td></tr>
    <!-- Context Map -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Context Map</h3></td>
    <td><code>CM-07</code></td><td>Mapping Workshop</td><td>One afternoon, one wall, no wishes</td></tr>
    <tr><td><code>CM-08</code></td><td>Shared Kernel Growth</td><td>How 12 classes became 400 and tied three teams together</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Field**: Renamed by the side that doesn't depend on you
- [L1] **Relation**: Upstream, downstream, and who can say no
- [L2] **Pattern**: A known way to live with that power
- [L3] **Map**: 9 contexts and 17 arrows with names
- [L4] **Company**: Politics, drawn honestly

## Reference shop
Maré, 9 contexts, 17 relations, 3 outside partners

## Running example
The carrier renames `eta` to `delivery_window`, and four contexts react in four ways
