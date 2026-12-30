<!-- ENG-14.42 | plan | M -->
# Code Generation from Contracts
`ENG-14.42` [Backend & APIs](../../README.md) › API Contracts › Binary Contracts

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A generator turns one contract into types, clients and server stubs, so that a wrong field name fails in the compiler and not at a customer. The page goes from one line of a proto file to a build in which a changed contract rebuilds hundreds of services.

**Needs**: [Field Numbers & the Wire Format](../field-numbers-the-wire-format/README.md). **Leads to**: [SDK Design & Generation](../../developer-facing-apis/sdk-design-generation/README.md), [Breaking-Change Checks](../breaking-change-checks/README.md), [Contract-First Design](../../contract-design/contract-first-design/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Generator Internals -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Generator Internals</h3></td>
    <td><code>GI-01</code></td><td>Descriptors</td><td>What the compiler hands to a plugin, and in which form</td></tr>
    <tr><td><code>GI-02</code></td><td>Generator Plugins</td><td>How to print one class per message</td></tr>
    <tr><td><code>GI-03</code></td><td>Language Mappings</td><td>How int64 and a missing value look in each</td></tr>
    <tr><td><code>GI-04</code></td><td>Server Stubs</td><td>How a new method breaks the build of those who must write it</td></tr>
    <!-- Generated Code Limits -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Generated Code Limits</h3></td>
    <td><code>GC-05</code></td><td>Generated Code Extension</td><td>How to extend a class that is overwritten tomorrow</td></tr>
    <tr><td><code>GC-06</code></td><td>Reserved Word Collisions</td><td>What happens to a field called type, class or default</td></tr>
    <tr><td><code>GC-07</code></td><td>OpenAPI Generators</td><td>Why oneOf and free-form objects give worse code than protobuf does</td></tr>
    <!-- Build Integration -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Build Integration</h3></td>
    <td><code>BI-08</code></td><td>Committed vs Build-Time Output</td><td>What each does to reviews, tools and trust</td></tr>
    <tr><td><code>BI-09</code></td><td>Generator Version Pinning</td><td>How two generator versions make two different files from one contract</td></tr>
    <tr><td><code>BI-10</code></td><td>Change Fan-Out</td><td>What one edited common.proto rebuilds</td></tr>
    <tr><td><code>BI-11</code></td><td>Generated Code vs Reflection</td><td>Code size against start time and speed</td></tr>
    <tr><td><code>BI-12</code></td><td>Failures</td><td>Edited output, runtime and generator that didn't match, int64 in JavaScript</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-14</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Declaration**: int64 total = 4 in a contract
- [L1] **Syntax tree**: The contract as data, after the parser
- [L2] **Plugin**: A program that reads the tree and prints code
- [L3] **Generated file**: Types, stubs and the bytes in between
- [L4] **Build**: A step whose output must be the same everywhere
- [L5] **Repository**: Code that is checked in or made on demand
- [L6] **Company**: One new generator version that touches every service

## Reference contract
orders.proto and openapi.yaml, generated for Go, TypeScript, Java and Python

## Running example
The field total is added once and appears in four languages
