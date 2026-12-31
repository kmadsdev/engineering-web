<!-- HP-05.36 | plan | M -->
# Dependency Injection
`HP-05.36` [Low-Level Design](../../README.md) › Design Principles › Coupling & Cohesion

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

An object that receives its helpers can be tested and rewired, one that creates them can't. The page goes from one constructor argument to containers that sort a graph of 2,000 objects at start-up.

**Needs**: [Dependency Inversion](../../solid/dependency-inversion/README.md). **Leads to**: [Factory Method](../../creational-patterns/factory-method/README.md), [Singleton](../../creational-patterns/singleton/README.md), [Test Doubles (Mocks, Stubs, Fakes)](../../../engineering-craft/test-techniques/test-doubles/README.md), [Proxy](../../structural-patterns/proxy/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Injection Styles -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Injection Styles</h3></td>
    <td><code>IS-01</code></td><td>Hard-Coded Construction</td><td>What a class hides when it calls new to create its own clock</td></tr>
    <tr><td><code>IS-02</code></td><td>Constructor, Setter & Parameter Injection</td><td>Which one makes a half-built object impossible</td></tr>
    <tr><td><code>IS-03</code></td><td>Service Locator</td><td>Why asking a registry is a hidden global</td></tr>
    <!-- Manual Wiring -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Manual Wiring</h3></td>
    <td><code>MW-04</code></td><td>Composition Root</td><td>38 lines of main that show the whole program</td></tr>
    <tr><td><code>MW-05</code></td><td>Shutdown Order</td><td>Who shuts the pool down after the last request</td></tr>
    <!-- DI Containers -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>DI Containers</h3></td>
    <td><code>DC-06</code></td><td>Bean Graph Resolution</td><td>What Spring does with 2,000 definitions</td></tr>
    <tr><td><code>DC-07</code></td><td>Compile-Time Injection (Dagger, Wire)</td><td>How Dagger and Wire find a missing part before the start</td></tr>
    <tr><td><code>DC-08</code></td><td>Circular Dependencies</td><td>What containers do about A needs B needs A</td></tr>
    <tr><td><code>DC-09</code></td><td>Container Proxies</td><td>Why @Transactional is ignored on a call to yourself</td></tr>
    <!-- Object Scopes -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Object Scopes</h3></td>
    <td><code>OS-10</code></td><td>Captive Dependencies</td><td>How a request object in a singleton showed one user's data to another</td></tr>
    <tr><td><code>OS-11</code></td><td>Singleton, Request & Thread Scopes</td><td>How lifetimes nest and which nesting is a bug</td></tr>
    <!-- Large Applications -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Large Applications</h3></td>
    <td><code>LA-12</code></td><td>Container Start-Up Time</td><td>Where the time goes, and what ahead-of-time wiring saves</td></tr>
    <tr><td><code>LA-13</code></td><td>Wiring Visibility</td><td>Debugging a graph that no file shows</td></tr>
    <tr><td><code>LA-14</code></td><td>Constructor Over-Injection</td><td>What eleven arguments tell you about the class</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Container Lab</td><td>A container in 60 lines with cycle detection</td></tr>
    <tr><td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Argument**: A pointer handed over instead of fetched
- [L1] **Constructor**: A list of what this object can't live without
- [L2] **Main**: One place where all parts meet
- [L3] **Container**: A graph sorted so that parts come before their users
- [L4] **Fleet**: Start-up time paid on every deploy and every scale-out

## Reference program
An order service with 38 components, a pool of 20 connections and 3 request-scoped objects

## Running example
Start-up of the order service, from an empty heap to the first request
