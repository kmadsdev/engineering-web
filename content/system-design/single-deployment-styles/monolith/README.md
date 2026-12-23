<!-- AD-07.22 | plan | M -->
# Monolith
`AD-07.22` [System Design](../../README.md) › Architecture Styles › Single-Deployment Styles

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A monolith is a function call where others have a network. The page starts with one call of 2 ns and one database transaction and ends with companies that serve millions from one codebase, and with the day the build queue became the bottleneck.

**Leads to**: [Modular Monolith](../modular-monolith/README.md), [Microservices](../../distributed-styles/microservices/README.md), [Merge Queues](../../../devops-platform/continuous-integration/merge-queues/README.md), [Vertical vs Horizontal Scaling](../../scaling-techniques/vertical-vs-horizontal-scaling/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Strengths -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Strengths</h3></td>
    <td><code>ST-01</code></td><td>In-Process Calls</td><td>A call in the process and a call over the network</td></tr>
    <tr><td><code>ST-02</code></td><td>Single-Database Transactions</td><td>The guarantee you miss on the first day without it</td></tr>
    <tr><td><code>ST-03</code></td><td>Stack Traces</td><td>Debugging an order in one place</td></tr>
    <tr><td><code>ST-04</code></td><td>Atomic Refactoring</td><td>Why a rename takes an hour and not a quarter</td></tr>
    <!-- Operation at Scale -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Operation at Scale</h3></td>
    <td><code>OA-05</code></td><td>Cloned Instances</td><td>40 copies of everything to get more of one thing</td></tr>
    <tr><td><code>OA-06</code></td><td>Shared Database Ceiling</td><td>Where the real ceiling is</td></tr>
    <tr><td><code>OA-07</code></td><td>Process Roles</td><td>The same artifact as web server, worker and scheduler</td></tr>
    <!-- Limits -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Limits</h3></td>
    <td><code>LI-08</code></td><td>Merge & Deploy Queue</td><td>Computing when 60 people overwhelm one pipeline</td></tr>
    <tr><td><code>LI-09</code></td><td>Shared Failure Domain</td><td>How an image library stops the checkout</td></tr>
    <tr><td><code>LI-10</code></td><td>Startup, Build & Test Time</td><td>The three clocks that tell the truth</td></tr>
    <tr><td><code>LI-11</code></td><td>Scaling Myths</td><td>"It doesn't scale" and other claims with numbers against them</td></tr>
    <!-- Case Studies -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Case Studies</h3></td>
    <td><code>CS-12</code></td><td>Stack Overflow, Shopify & Basecamp</td><td>What they published about staying in one piece</td></tr>
    <tr><td><code>CS-13</code></td><td>Big-Bang Rewrite</td><td>What leaving old code can cost, with Netscape's lost years as the public case</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-15</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Call**: 2 ns, no timeout, no version
- [L1] **Transaction**: Order, stock and payment change together
- [L2] **Process**: One leak takes everything down
- [L3] **Artifact**: 40 MB that everyone ships together
- [L4] **Queue**: 60 people waiting for the same pipeline
- [L5] **Company**: A decision about people more than about machines

## Reference shop
Maré in 2021, 1 program, 220,000 lines, 14 engineers, 4 servers, 1 PostgreSQL

## Running example
One order in one process and one transaction, then the same order after the team grew to 60
