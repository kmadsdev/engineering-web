<!-- HP-05.39 | plan | S -->
# Factory Method
`HP-05.39` [Low-Level Design](../../README.md) › Design Patterns › Creational Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A constructor call fixes the class at compile time, and sometimes only the running program knows it. The page goes from allocating an unknown size to a registry that turns a string into an object.

**Needs**: [Interfaces](../../building-blocks/interfaces/README.md), [Polymorphism](../../four-pillars/polymorphism/README.md). **Leads to**: [Abstract Factory](../abstract-factory/README.md), [Builder](../builder/README.md), [Dependency Injection](../../coupling-cohesion/dependency-injection/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Constructor Limits -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Constructor Limits</h3></td>
    <td><code>CL-01</code></td><td>Named Constructors</td><td>Names, cached results and other types</td></tr>
    <tr><td><code>CL-02</code></td><td>Static Factory Methods</td><td>How Boolean.valueOf avoids creating an object at all</td></tr>
    <tr><td><code>CL-03</code></td><td>Factory Method vs Static Factory</td><td>The overridden method of 1994 and the static function of today</td></tr>
    <!-- Run-Time Class Selection -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Run-Time Class Selection</h3></td>
    <td><code>RT-04</code></td><td>Creation by Name</td><td>Switch, map or reflection for the scheme in a URL</td></tr>
    <tr><td><code>RT-05</code></td><td>Driver Registration</td><td>How database/sql and JDBC find what you never mention</td></tr>
    <tr><td><code>RT-06</code></td><td>Static Initializer Elimination</td><td>Why linkers drop registrations they think are unused</td></tr>
    <!-- Factory Misuse -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Factory Misuse</h3></td>
    <td><code>FM-07</code></td><td>Redundant Factories</td><td>InstantiatorFactory and others that create the only class there is</td></tr>
    <tr><td><code>FM-08</code></td><td>Insecure Deserialization</td><td>How deserializers became remote code execution</td></tr>
    <tr><td><code>FM-09</code></td><td>Asynchronous Creation</td><td>When creation needs the network and may fail</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-10</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-11</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Allocation**: The size must be known, so someone must know the class
- [L1] **Constructor**: Can't have a name, can't return an old object, can't return a subclass
- [L2] **Function**: Returns an interface and hides the choice
- [L3] **Registry**: A table from name to creator
- [L4] **Ecosystem**: Drivers that announce themselves

## Reference call
open(url), which returns a connection for https, s3, file or a scheme added by a plugin

## Running example
open("s3://photos/7.jpg") finds, builds and returns an S3 connection
