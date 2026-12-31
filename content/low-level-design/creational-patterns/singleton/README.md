<!-- HP-05.38 | plan | S -->
# Singleton
`HP-05.38` [Low-Level Design](../../README.md) › Design Patterns › Creational Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Singleton mixes a sound need, one instance, with a harmful one, reachable from everywhere. The page goes from the hidden guard byte of a C++ static to fleets where "one" was never true.

**Needs**: [Classes & Objects](../../building-blocks/classes-objects/README.md). **Leads to**: [Double-Checked Locking](../../concurrency-patterns/double-checked-locking/README.md), [Dependency Injection](../../coupling-cohesion/dependency-injection/README.md), [Leases](../../../distributed-systems/coordination-services/leases/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Single Instance Creation -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Single Instance Creation</h3></td>
    <td><code>SI-01</code></td><td>Thread-Safe Static Initialization</td><td>What C++11 generates to initialize once</td></tr>
    <tr><td><code>SI-02</code></td><td>Holder Idiom & Enum Singleton</td><td>How class loading does the locking for you</td></tr>
    <tr><td><code>SI-03</code></td><td>sync.Once & Python Modules</td><td>Languages where the pattern is a line</td></tr>
    <tr><td><code>SI-04</code></td><td>Duplicate Instances</td><td>How fork, class loaders, shared libraries and deserialization break the promise</td></tr>
    <!-- Global State Cost -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Global State Cost</h3></td>
    <td><code>GS-05</code></td><td>Test Order Dependence</td><td>How hidden state links two files that never import each other</td></tr>
    <tr><td><code>GS-06</code></td><td>Hidden Dependencies</td><td>200 classes whose needs are invisible</td></tr>
    <tr><td><code>GS-07</code></td><td>Static Destruction Order</td><td>Crashes at exit because static objects die in an unknown order</td></tr>
    <!-- Alternatives to Singleton -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Alternatives to Singleton</h3></td>
    <td><code>AT-08</code></td><td>Single Instance by Wiring</td><td>One instance as a decision of main</td></tr>
    <tr><td><code>AT-09</code></td><td>Multi-Tenancy</td><td>What happens when "one per process" turns into "one per customer"</td></tr>
    <tr><td><code>AT-10</code></td><td>Cluster-Wide Singletons</td><td>Why that needs an election and a lease</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-11</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-12</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Guard byte**: A flag that the compiler checks before a static is used
- [L1] **Class loader**: The JVM runs an initializer once, under a lock
- [L2] **Process**: One heap, one instance
- [L3] **Test run**: State that leaks from one test to the next
- [L4] **Fleet**: 300 processes, 300 "single" objects

## Reference object
Metrics registry that 200 classes call and that must exist once per process

## Running example
Two threads ask for the registry in the same microsecond, before it exists
