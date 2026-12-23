<!-- AD-07.30 | plan | S -->
# Service-Oriented Architecture (SOA)
`AD-07.30` [System Design](../../README.md) › Architecture Styles › Distributed Styles

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Ten years before microservices, companies already cut systems into services and put a smart bus between them. The page starts with one SOAP message and ends in a bank where the bus is the only place that knows how a loan works.

**Needs**: [Microservices](../microservices/README.md). **Leads to**: [SOAP](../../../apis-backend/request-response-styles/soap/README.md), [System Integration (iPaaS, EDI)](../../../internet-platforms/enterprise-systems/system-integration/README.md), [Strangler Fig](../../system-evolution/strangler-fig/README.md), [Anti-Corruption Layer](../../domain-driven-design/anti-corruption-layer/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Origins -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Origins</h3></td>
    <td><code>OR-01</code></td><td>Service Reuse & Catalogs</td><td>The idea of a catalog of services</td></tr>
    <tr><td><code>OR-02</code></td><td>Enterprise Service Bus (ESB)</td><td>A loan request on its way through the bus</td></tr>
    <!-- Failures -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Failures</h3></td>
    <td><code>FA-03</code></td><td>Business Logic in the Bus</td><td>How rules moved to a place without tests</td></tr>
    <tr><td><code>FA-04</code></td><td>Canonical Data Model</td><td>Why the canonical format satisfied nobody</td></tr>
    <tr><td><code>FA-05</code></td><td>Central Team Bottleneck</td><td>The bus team as a queue</td></tr>
    <!-- Migration -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Migration</h3></td>
    <td><code>MI-06</code></td><td>SOA vs Microservices</td><td>What changed is data, deploys and who owns the pipe</td></tr>
    <tr><td><code>MI-07</code></td><td>ESB Decommissioning</td><td>Moving 900 mappings to their owners, one route at a time</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Timeline</td><td>From CORBA to the last bus upgrade</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Envelope**: XML with headers that the bus reads
- [L1] **Mapping**: A field renamed between two systems
- [L2] **Bus**: Routing, rules, transformation, and a queue of tickets
- [L3] **Canonical model**: One "customer" for everybody
- [L4] **Bank**: 140 services and one bottleneck of five people

## Reference bank
Ipê, 1 enterprise bus, 140 services, 900 message transformations, 5 specialists

## Running example
One loan request as a SOAP envelope, changed four times inside the bus
