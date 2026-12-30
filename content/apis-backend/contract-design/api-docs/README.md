<!-- ENG-14.35 | plan | M -->
# API Docs (OpenAPI, Swagger)
`ENG-14.35` [Backend & APIs](../../README.md) › API Contracts › Contract Design

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

An OpenAPI document lists paths, parameters and schemas, and it's only worth something while it's true. The page goes from one schema keyword to a reference site, a generated SDK and an AI agent that all read the same file.

**Needs**: [Resource Modeling & Naming](../resource-modeling-naming/README.md). **Leads to**: [Contract-First Design](../contract-first-design/README.md), [SDK Design & Generation](../../developer-facing-apis/sdk-design-generation/README.md), [Event Contracts (AsyncAPI, CloudEvents)](../event-contracts/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- OpenAPI Document -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>OpenAPI Document</h3></td>
    <td><code>OD-01</code></td><td>Paths, Operations & Components</td><td>How GET /v1/orders/{id} is written, line by line</td></tr>
    <tr><td><code>OD-02</code></td><td>JSON Schema</td><td>What JSON Schema can say about an order, and what it can't</td></tr>
    <tr><td><code>OD-03</code></td><td>oneOf & Discriminators</td><td>How to describe a payment that is a card or a transfer</td></tr>
    <tr><td><code>OD-04</code></td><td>Swagger, OpenAPI 3.0 & 3.1</td><td>Which differences break tools, such as nullable</td></tr>
    <!-- Accuracy -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Accuracy</h3></td>
    <td><code>AC-05</code></td><td>Code-First vs Spec-First</td><td>Which of the two lies first, and how</td></tr>
    <tr><td><code>AC-06</code></td><td>Traffic Validation</td><td>How a proxy finds the undocumented 409</td></tr>
    <tr><td><code>AC-07</code></td><td>Executable Examples</td><td>How an example becomes a test</td></tr>
    <tr><td><code>AC-08</code></td><td>Document Bundling</td><td>How 20 teams edit one document</td></tr>
    <!-- Consumers -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Consumers</h3></td>
    <td><code>CO-09</code></td><td>Reference Pages</td><td>What a developer looks for in the first 30 seconds</td></tr>
    <tr><td><code>CO-10</code></td><td>Undocumented Semantics</td><td>Order of calls, limits, prices and reasons</td></tr>
    <tr><td><code>CO-11</code></td><td>SDK Generators</td><td>What the file must contain before an SDK looks handmade</td></tr>
    <tr><td><code>CO-12</code></td><td>AI Agents</td><td>What descriptions need when a model picks the operation</td></tr>
    <tr><td><code>CO-13</code></td><td>Failures</td><td>Docs two versions behind, a required field that wasn't, a published internal path</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Keyword**: type, required or nullable in one schema
- [L1] **Schema**: The shape of an order with an example
- [L2] **Operation**: A method on a path with every answer it can give
- [L3] **Document**: 140 operations with shared parts
- [L4] **Check**: A test that compares the file with real traffic
- [L5] **Reader**: A developer in the first hour, or an agent choosing a tool
- [L6] **Market**: Integrations that happen or don't because of the docs

## Reference document
openapi.yaml of Orchard with 140 operations and 210 schemas, OpenAPI 3.1

## Running example
total changes from a number to an integer in the code, and the file has to notice
