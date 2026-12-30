<!-- ENG-14.36 | plan | M -->
# Contract-First Design
`ENG-14.36` [Backend & APIs](../../README.md) › API Contracts › Contract Design

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Contract-first means that the interface is agreed, reviewed and mocked before it is built, while a change still costs one edited line. The page goes from one line in a pull request to three teams that build the same feature at once and meet at the end.

**Needs**: [API Docs (OpenAPI, Swagger)](../api-docs/README.md). **Leads to**: [Code Generation from Contracts](../../binary-contracts/code-generation-from-contracts/README.md), [Breaking-Change Checks](../../binary-contracts/breaking-change-checks/README.md), [Contract Tests](../../../engineering-craft/test-levels/contract-tests/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Workflow -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Workflow</h3></td>
    <td><code>WO-01</code></td><td>Cost of Change</td><td>One field changed on paper, in code, after release, in hours</td></tr>
    <tr><td><code>WO-02</code></td><td>Consumer-First Design</td><td>How writing the client code first finds the wrong noun</td></tr>
    <tr><td><code>WO-03</code></td><td>Contract Review</td><td>What reviewers look at, and who has to agree</td></tr>
    <tr><td><code>WO-04</code></td><td>Mock Servers</td><td>How the web team works in week 1 against nothing</td></tr>
    <!-- Contract Enforcement -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Contract Enforcement</h3></td>
    <td><code>CE-05</code></td><td>Generated vs Verified Code</td><td>Two ways to bind code to the contract, and what each misses</td></tr>
    <tr><td><code>CE-06</code></td><td>Contract Drift</td><td>How a handler leaves its contract in five small commits</td></tr>
    <tr><td><code>CE-07</code></td><td>Contract Repositories</td><td>Own repository, one big one or beside the code</td></tr>
    <tr><td><code>CE-08</code></td><td>Internal vs Public Contracts</td><td>Why the promises differ although the file format doesn't</td></tr>
    <!-- Applicability -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Applicability</h3></td>
    <td><code>AP-09</code></td><td>Code-First Development</td><td>Prototypes, single teams and interfaces nobody else calls</td></tr>
    <tr><td><code>AP-10</code></td><td>Parallel Team Delivery</td><td>The same project in both orders, day by day</td></tr>
    <tr><td><code>AP-11</code></td><td>Failures</td><td>Contracts nobody could build, mocks that were kinder than the server</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-12</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-13</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Line**: A field in a contract file, not yet in any code
- [L1] **Pull request**: A design discussion with a diff
- [L2] **Mock**: A server that answers from the examples
- [L3] **Generated types**: Code on both sides that can't drift apart silently
- [L4] **Pipeline**: A build that fails when code and contract differ
- [L5] **Teams**: Three groups that work in parallel
- [L6] **Organization**: A catalog of interfaces with owners

## Reference project
Partial refunds at Orchard, by an API, a web and a mobile team in 3 weeks

## Running example
POST /v1/refunds is changed four times on paper and never in production
