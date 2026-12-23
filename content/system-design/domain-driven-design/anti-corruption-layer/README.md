<!-- AD-07.46 | plan | S -->
# Anti-Corruption Layer
`AD-07.46` [System Design](../../README.md) › Architecture Styles › Domain-Driven Design

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

The old core returns status "07", and within a year "07" is in 200 files. The page starts with that one code and ends with the layer that let a bank replace its core while the new services noticed nothing.

**Needs**: [Bounded Contexts](../bounded-contexts/README.md), [Adapter](../../../low-level-design/structural-patterns/adapter/README.md). **Leads to**: [Strangler Fig](../../system-evolution/strangler-fig/README.md), [Mainframes & COBOL](../../../internet-platforms/enterprise-systems/mainframes-cobol/README.md), [System Integration (iPaaS, EDI)](../../../internet-platforms/enterprise-systems/system-integration/README.md), [Context Mapping](../context-mapping/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Model Leakage -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Model Leakage</h3></td>
    <td><code>ML-01</code></td><td>Status Code Leakage</td><td>How a foreign model spreads through copy and paste</td></tr>
    <tr><td><code>ML-02</code></td><td>Units, Nulls & Time Semantics</td><td>Their units, their nulls, their idea of time</td></tr>
    <!-- Layer Design -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Layer Design</h3></td>
    <td><code>LD-03</code></td><td>Client, Translator & Facade</td><td>Three jobs, kept apart</td></tr>
    <tr><td><code>LD-04</code></td><td>Code Mapping & Unknown Values</td><td>Mapping with a rule for the unknown one</td></tr>
    <tr><td><code>LD-05</code></td><td>Library or Service Placement</td><td>In your process, or as a service that all teams share</td></tr>
    <tr><td><code>LD-06</code></td><td>Recorded Contract Tests</td><td>Knowing when the other side has changed</td></tr>
    <!-- Costs -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Costs</h3></td>
    <td><code>CO-07</code></td><td>Latency & Ownership Cost</td><td>What the layer costs in time and in people</td></tr>
    <tr><td><code>CO-08</code></td><td>Business Logic in the Translator</td><td>How business rules moved into the translator</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Code**: "07" at byte 114
- [L1] **Mapping**: From a code to a word with a meaning
- [L2] **Layer**: Facade, translator, client
- [L3] **Border**: Their model there, ours here
- [L4] **Migration**: The other side is replaced behind the wall

## Reference bank
Ipê's new app in front of a 19 year old core, 312 status codes, fixed-width records

## Running example
The status "07" of one account, from byte 114 of a record to the words "blocked by court order"
