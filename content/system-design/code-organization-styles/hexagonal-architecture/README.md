<!-- AD-07.34 | plan | M -->
# Hexagonal Architecture (Ports & Adapters)
`AD-07.34` [System Design](../../README.md) › Architecture Styles › Code Organization Styles

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

The rule "a refund can't exceed the payment" doesn't need PostgreSQL to be true. The page starts with one import line in the wrong direction and ends with a payment provider replaced in nine days, because it was an adapter.

**Needs**: [Dependency Inversion](../../../low-level-design/solid/dependency-inversion/README.md), [Interfaces](../../../low-level-design/building-blocks/interfaces/README.md). **Leads to**: [Clean & Onion Architecture](../clean-onion-architecture/README.md), [Anti-Corruption Layer](../../domain-driven-design/anti-corruption-layer/README.md), [Repository](../../../low-level-design/application-patterns/repository/README.md), [Adapter](../../../low-level-design/structural-patterns/adapter/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Dependency Direction -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Dependency Direction</h3></td>
    <td><code>DD-01</code></td><td>Business Rule in SQL</td><td>A refund limit inside a query, and why it can't be tested</td></tr>
    <tr><td><code>DD-02</code></td><td>Dependency Inversion at the Boundary</td><td>An interface owned by the inside</td></tr>
    <!-- Ports & Adapters -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Ports & Adapters</h3></td>
    <td><code>PA-03</code></td><td>Driving & Driven Ports</td><td>Those who call us and those we call</td></tr>
    <tr><td><code>PA-04</code></td><td>Port Naming</td><td>Why <code>save(row)</code> is a leak and <code>recordRefund</code> isn't</td></tr>
    <tr><td><code>PA-05</code></td><td>Model Translation</td><td>Three shapes of the same refund</td></tr>
    <tr><td><code>PA-06</code></td><td>Error Translation</td><td>Turning a driver's timeout into a business answer</td></tr>
    <tr><td><code>PA-07</code></td><td>Transaction Boundary</td><td>The problem that the drawings leave out</td></tr>
    <!-- Gains -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Gains</h3></td>
    <td><code>GA-08</code></td><td>Test Doubles & Adapter Tests</td><td>Fakes for the outside, and one test per real adapter</td></tr>
    <tr><td><code>GA-09</code></td><td>Provider Replacement</td><td>What had to change and what didn't</td></tr>
    <!-- Costs -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Costs</h3></td>
    <td><code>CO-10</code></td><td>Mapping Overhead</td><td>The price for a small service</td></tr>
    <tr><td><code>CO-11</code></td><td>Single-Implementation Ports</td><td>When the interface is only ceremony</td></tr>
    <tr><td><code>CO-12</code></td><td>Fake vs Real Database</td><td>How 1,200 green tests missed a unique constraint</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Code Lab</td><td>One refund service with a real and a fake adapter</td></tr>
    <tr><td><code>RF-14</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Import**: Which file knows which
- [L1] **Port**: An interface in the words of the business
- [L2] **Adapter**: A translator for one outside thing
- [L3] **Service**: Rules inside, technology outside
- [L4] **Vendor**: Replaced without touching a rule

## Reference service
Maré's refund service, 3,800 lines, 4 ports, 7 adapters, Kotlin

## Running example
One refund of 42.90, called from HTTP, from a queue and from a test, by the same code
