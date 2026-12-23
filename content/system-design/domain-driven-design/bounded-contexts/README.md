<!-- AD-07.40 | plan | M -->
# Bounded Contexts
`AD-07.40` [System Design](../../README.md) › Architecture Styles › Domain-Driven Design

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

The class Customer has 83 fields because three departments mean three different things by it. The page starts with that one word and ends with a company where Sales, Billing and Shipping each have a small model that is right for them.

**Needs**: [Ubiquitous Language](../ubiquitous-language/README.md). **Leads to**: [Context Mapping](../context-mapping/README.md), [Service Decomposition](../../microservice-patterns/service-decomposition/README.md), [Aggregates](../aggregates/README.md), [Modular Monolith](../../single-deployment-styles/modular-monolith/README.md), [Master Data Management](../../../data-engineering/data-quality/master-data-management/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Model Conflict -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Model Conflict</h3></td>
    <td><code>MC-01</code></td><td>God Class</td><td>Reading one class and finding three departments in it</td></tr>
    <tr><td><code>MC-02</code></td><td>Conflicting Rules per Department</td><td>A question with a different right answer in Sales and Billing</td></tr>
    <tr><td><code>MC-03</code></td><td>Enterprise-Wide Model</td><td>Why the company-wide Customer fails every time it's tried</td></tr>
    <!-- Boundary Discovery -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Boundary Discovery</h3></td>
    <td><code>BD-04</code></td><td>Linguistic Boundaries</td><td>Listening for the sentence that needs a "for us"</td></tr>
    <tr><td><code>BD-05</code></td><td>Invariants as Boundaries</td><td>Invariants as a better guide than nouns</td></tr>
    <tr><td><code>BD-06</code></td><td>Rate of Change</td><td>Parts that are released weekly and parts that wait for the tax year</td></tr>
    <tr><td><code>BD-07</code></td><td>Misplaced Boundaries</td><td>Cutting by table, by screen and by team of the moment</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-08</code></td><td>Shared Identity, Separate Models</td><td>What Customer 77 031 looks like in each context</td></tr>
    <tr><td><code>IM-09</code></td><td>Boundary Translation</td><td>Which fields cross and who names them</td></tr>
    <tr><td><code>IM-10</code></td><td>Context vs Deployment Unit</td><td>A context isn't a deployment decision</td></tr>
    <!-- Evolution -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Evolution</h3></td>
    <td><code>EV-11</code></td><td>Intentional Duplication</td><td>An address in Shipping and in Billing, and which one is right</td></tr>
    <tr><td><code>EV-12</code></td><td>God Class Decomposition</td><td>Moving one group of fields at a time in a running shop</td></tr>
    <tr><td><code>EV-13</code></td><td>Merging Contexts</td><td>The sign that the line was drawn in the wrong place</td></tr>
    <tr><td><code>EV-14</code></td><td>Cross-Context Delete</td><td>How Sales cleaned up its list and Billing lost its debtors</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Word**: Customer
- [L1] **Class**: 83 fields, of which each reader needs 12
- [L2] **Model**: Words and rules that don't contradict each other
- [L3] **Line**: Where a translation has to happen
- [L4] **Team**: Owner of a model, its code and its data
- [L5] **Company**: A map of meanings

## Reference shop
Maré's class Customer, 83 fields, 6 teams that change it, 4 contexts after the split

## Running example
Customer 77 031, who is a lead to Sales, a debtor to Billing and an address to Shipping
