<!-- ENG-14.45 | plan | M -->
# SDK Design & Generation
`ENG-14.45` [Backend & APIs](../../README.md) › API Contracts › Developer-Facing APIs

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

For most customers the SDK is the API. Its defaults for time limits, retries and errors run in thousands of companies for years. The page goes from one method call to eight languages that must be released on the day a field is added.

**Needs**: [API Docs (OpenAPI, Swagger)](../../contract-design/api-docs/README.md), [Idempotency](../../correctness-patterns/idempotency/README.md). **Leads to**: [Quickstarts & Upgrade Guides](../quickstarts-upgrade-guides/README.md), [Semantic Versioning](../../../engineering-craft/builds-dependencies/semantic-versioning/README.md), [Supply Chain Security (SBOM, SLSA, Sigstore)](../../../security/secure-development/supply-chain-security/README.md), [Retries with Backoff & Jitter](../../../reliability-performance/resilience-patterns/retries-with-backoff-jitter/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Request Pipeline -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Request Pipeline</h3></td>
    <td><code>RP-01</code></td><td>Added Request Headers</td><td>Seven things between orders.create and the socket</td></tr>
    <tr><td><code>RP-02</code></td><td>Timeout & Retry Defaults</td><td>Which time limit and retry count are safe for a payment</td></tr>
    <tr><td><code>RP-03</code></td><td>Automatic Idempotency Keys</td><td>Why the SDK makes the idempotency key, and where it must not</td></tr>
    <tr><td><code>RP-04</code></td><td>Error Class Hierarchy</td><td>Which classes let a program catch a declined card and nothing else</td></tr>
    <!-- Interface Design -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Interface Design</h3></td>
    <td><code>ID-05</code></td><td>Language Idioms</td><td>Promises, iterators and builders for the same operation</td></tr>
    <tr><td><code>ID-06</code></td><td>Auto-Pagination</td><td>How 400,000 pages become one for statement, and what that hides</td></tr>
    <tr><td><code>ID-07</code></td><td>Unknown Enum Values</td><td>How a typed library handles an enum value it has never seen</td></tr>
    <tr><td><code>ID-08</code></td><td>Undocumented Parameters</td><td>How to send a field that this version doesn't know</td></tr>
    <tr><td><code>ID-09</code></td><td>Dependencies & Bundle Size</td><td>What dependencies and size mean in a browser or a cold start</td></tr>
    <!-- Build & Release -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Build & Release</h3></td>
    <td><code>BR-10</code></td><td>Generated vs Handwritten Code</td><td>Which parts a machine writes well, and which it doesn't</td></tr>
    <tr><td><code>BR-11</code></td><td>Multi-Language Releases</td><td>From merged contract to published packages</td></tr>
    <tr><td><code>BR-12</code></td><td>SDK & API Versions</td><td>Why they are two numbers, and how one pins the other</td></tr>
    <tr><td><code>BR-13</code></td><td>User-Agent Telemetry</td><td>How you learn who still runs the version of 2021</td></tr>
    <tr><td><code>BR-14</code></td><td>Package Signing</td><td>What a stolen publishing key could do to 12,000 companies</td></tr>
    <tr><td><code>BR-15</code></td><td>Failures</td><td>Retries inside retries, a client made per request, a strict enum</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Call**: orders.create with three arguments
- [L1] **Request**: Key, version, idempotency key and agent string added by the library
- [L2] **Default**: 30 s and two retries that nobody ever changes
- [L3] **Type**: An order that knows some of the future
- [L4] **Release**: A package in eight registries
- [L5] **Installed base**: Versions that stay in use for years
- [L6] **Developer**: A first success after five minutes, or none

## Reference SDK
orchard-node and orchard-python, generated from openapi.yaml, with 5 years of versions in use

## Running example
orders.create is called with the old library while the server already has a new status
