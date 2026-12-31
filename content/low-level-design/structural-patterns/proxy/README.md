<!-- HP-05.50 | plan | M -->
# Proxy
`HP-05.50` [Low-Level Design](../../README.md) › Design Patterns › Structural Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A proxy looks like the real object and controls access to it. The page goes from a page fault that loads memory on first touch to generated classes that make a method call cross the planet.

**Needs**: [Interfaces](../../building-blocks/interfaces/README.md), [Decorator](../decorator/README.md). **Leads to**: [Repository](../../application-patterns/repository/README.md), [Active Record vs Data Mapper](../../application-patterns/active-record-vs-data-mapper/README.md), [Dependency Injection](../../coupling-cohesion/dependency-injection/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Kinds of Proxy -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Kinds of Proxy</h3></td>
    <td><code>KP-01</code></td><td>Page Faults & mmap</td><td>How mmap loads what you touch</td></tr>
    <tr><td><code>KP-02</code></td><td>Virtual, Remote & Protection Proxies</td><td>Three reasons to intercept, one interface</td></tr>
    <tr><td><code>KP-03</code></td><td>Proxy vs Decorator</td><td>Who decides whether the real call happens at all</td></tr>
    <!-- Proxy Construction -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Proxy Construction</h3></td>
    <td><code>PC-04</code></td><td>Run-Time Class Generation</td><td>How Java and Spring build a subclass per bean</td></tr>
    <tr><td><code>PC-05</code></td><td>final Methods & Subclass Proxies</td><td>Why generated subclasses skip it without a word</td></tr>
    <tr><td><code>PC-06</code></td><td>JavaScript Proxy</td><td>How reading a property records who depends on it</td></tr>
    <tr><td><code>PC-07</code></td><td>Smart Pointers</td><td>Counting owners behind an overloaded arrow</td></tr>
    <!-- Lazy Loading -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Lazy Loading</h3></td>
    <td><code>LL-08</code></td><td>N+1 Queries</td><td>The loop over 100 orders that runs 101 queries</td></tr>
    <tr><td><code>LL-09</code></td><td>LazyInitializationException</td><td>The proxy that outlived its session</td></tr>
    <tr><td><code>LL-10</code></td><td>Proxy Equality</td><td>How equals fails between a proxy and the real object</td></tr>
    <!-- Remote Objects -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Remote Objects</h3></td>
    <td><code>RO-11</code></td><td>Location Transparency</td><td>Two nanoseconds or two milliseconds, and why CORBA and RMI hid it</td></tr>
    <tr><td><code>RO-12</code></td><td>Generated Client Stubs</td><td>What gRPC kept and what it stopped hiding</td></tr>
    <!-- Access Control Proxies -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Access Control Proxies</h3></td>
    <td><code>AC-13</code></td><td>Revocable Proxies</td><td>A proxy that can be switched off</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-14</code></td><td>Lazy Proxy Lab</td><td>A proxy in Python and Java that logs when it loads</td></tr>
    <tr><td><code>RF-15</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Trap**: Hardware that stops at the first touch
- [L1] **Stub**: An object with the same methods and no data
- [L2] **Generated class**: Bytecode written while the program runs
- [L3] **Remote call**: A method that takes 2 ms instead of 2 ns
- [L4] **Framework**: Transactions and rights added at the call border

## Reference proxy
A Hibernate-style Customer proxy with only an id, inside a session with one connection

## Running example
order.customer.name is read three times, inside the session, after it closed, and in a loop of 100 orders
