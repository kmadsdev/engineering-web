<!-- AD-07.39 | plan | S -->
# Subdomains (Core, Supporting, Generic)
`AD-07.39` [System Design](../../README.md) › Architecture Styles › Domain-Driven Design

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A company is better than others at one or two things and must be good enough at thirty. The page starts with one engineer's month and ends with a budget that stops spending it on a home-made login.

**Needs**: [Ubiquitous Language](../ubiquitous-language/README.md). **Leads to**: [Bounded Contexts](../bounded-contexts/README.md), [Service Decomposition](../../microservice-patterns/service-decomposition/README.md), [Managed vs Self-Hosted Databases](../../../data-storage/choosing-a-database/managed-vs-self-hosted-databases/README.md), [Enterprise Resource Planning (ERP)](../../../internet-platforms/enterprise-systems/enterprise-resource-planning/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Subdomain Types -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Subdomain Types</h3></td>
    <td><code>ST-01</code></td><td>Core Subdomain</td><td>Finding the core with one question</td></tr>
    <tr><td><code>ST-02</code></td><td>Supporting Subdomain</td><td>The supporting parts and the simplest code that serves them</td></tr>
    <tr><td><code>ST-03</code></td><td>Generic Subdomain</td><td>Login, tax, email, and the price of building them again</td></tr>
    <!-- Investment -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Investment</h3></td>
    <td><code>IN-04</code></td><td>Engineer Allocation</td><td>Comparing where people work with where the money is won</td></tr>
    <tr><td><code>IN-05</code></td><td>Build, Buy or Outsource</td><td>A different answer per kind, with three-year costs</td></tr>
    <tr><td><code>IN-06</code></td><td>Commoditization</td><td>How an advantage turns into a product you can rent</td></tr>
    <!-- Failures -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Failures</h3></td>
    <td><code>FA-07</code></td><td>Custom-Built Commodity</td><td>The best team on the least important problem</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Month**: What one engineer can build or buy
- [L1] **Capability**: Something the business has to be able to do
- [L2] **Three kinds**: Win with it, need it, buy it
- [L3] **Map**: 14 capabilities by value and difficulty
- [L4] **Company**: Money and people that follow the map

## Reference shop
Maré, 14 subdomains, 40 engineers, 9 of them on delivery promises

## Running example
The delivery promise "tomorrow by 12", which wins customers, next to the login page, which doesn't
