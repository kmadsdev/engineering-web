<!-- HP-05.31 | plan | M -->
# Separation of Concerns
`HP-05.31` [Low-Level Design](../../README.md) › Design Principles › Coupling & Cohesion

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Some questions can be answered alone, and good structure lets you do that. The page goes from one function that mixes five jobs to concerns such as security that cut through every file.

**Needs**: [High Cohesion & Low Coupling](../high-cohesion-low-coupling/README.md). **Leads to**: [MVC, MVP & MVVM](../../application-patterns/mvc-mvp-mvvm/README.md), [Decorator](../../structural-patterns/decorator/README.md), [Layered Monolith](../../../system-design/single-deployment-styles/layered-monolith/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Concern Extraction -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Concern Extraction</h3></td>
    <td><code>CE-01</code></td><td>Mixed Responsibilities</td><td>Six jobs in 140 lines, and which lines answer which question</td></tr>
    <tr><td><code>CE-02</code></td><td>Functional Core, Imperative Shell</td><td>How pricing becomes testable without a database</td></tr>
    <tr><td><code>CE-03</code></td><td>Dijkstra's Original Definition</td><td>Why he wrote about thinking in 1974, not about folders</td></tr>
    <!-- Cross-Cutting Concerns -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Cross-Cutting Concerns</h3></td>
    <td><code>CC-04</code></td><td>Missing Authorization Checks</td><td>How one forgotten line among 300 handlers becomes a data leak</td></tr>
    <tr><td><code>CC-05</code></td><td>Middleware, Aspects & Decorators</td><td>Three places to weave a concern back in</td></tr>
    <tr><td><code>CC-06</code></td><td>Interceptor Order</td><td>What changes when logging sits outside authentication</td></tr>
    <tr><td><code>CC-07</code></td><td>Aspect Weaving Surprises</td><td>How woven code surprises the person who debugs it</td></tr>
    <!-- Inseparable Concerns -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Inseparable Concerns</h3></td>
    <td><code>IC-08</code></td><td>Performance Across Layers</td><td>Why the N+1 query lives between two clean parts</td></tr>
    <tr><td><code>IC-09</code></td><td>Security Layering</td><td>Why a concern in one box protects only that box</td></tr>
    <!-- Larger Structures -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Larger Structures</h3></td>
    <td><code>LS-10</code></td><td>HTML, CSS & Components</td><td>How the web changed its mind about which concerns to separate</td></tr>
    <tr><td><code>LS-11</code></td><td>Protocol Layering</td><td>What Ethernet, IP, TCP and HTTP gave, and where NAT breaks it</td></tr>
    <tr><td><code>LS-12</code></td><td>Vertical Slices</td><td>Why a small feature shouldn't touch 6 folders</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-14</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Statement**: A log line between two lines of pricing
- [L1] **Function**: Calculation in one place, input and output in another
- [L2] **Layer**: Parsing, rules, storage
- [L3] **Cross-cutting**: Logging, rights and transactions in every file
- [L4] **Protocol stack**: Headers that each layer adds and ignores
- [L5] **Platform**: A sidecar or a kernel that takes a concern away

## Reference handler
createOrder, 140 lines that parse, check rights, price, store, log and send mail

## Running example
One HTTP request for order 1007, traced through the mixed and the separated version
