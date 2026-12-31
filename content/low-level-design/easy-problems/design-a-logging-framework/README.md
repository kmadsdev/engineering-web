<!-- HP-05.110 | plan | M -->
# Design a Logging Framework
`HP-05.110` [Low-Level Design](../../README.md) › LLD Practice Problems › Easy Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A logger is called from every line of the code and must cost almost nothing when it's silent. The page goes from one compare on a level to the library flaw that shook the internet in 2021.

**Needs**: [Producer-Consumer Pattern](../../concurrency-patterns/producer-consumer-pattern/README.md), [Chain of Responsibility](../../behavioral-patterns/chain-of-responsibility/README.md). **Leads to**: [Singleton](../../creational-patterns/singleton/README.md), [Decorator](../../structural-patterns/decorator/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Disabled Log Calls -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Disabled Log Calls</h3></td>
    <td><code>DL-01</code></td><td>Level Check Cost</td><td>What a disabled debug line costs</td></tr>
    <tr><td><code>DL-02</code></td><td>Lazy Message Arguments</td><td>Placeholders, lambdas and macros</td></tr>
    <!-- Log Pipeline -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Log Pipeline</h3></td>
    <td><code>LP-03</code></td><td>Logger Hierarchy</td><td>How com.shop.payment inherits its level from a tree of names, cached</td></tr>
    <tr><td><code>LP-04</code></td><td>Appender Additivity</td><td>Additivity and the line that appears twice</td></tr>
    <tr><td><code>LP-05</code></td><td>Filters, Layouts & Appenders</td><td>Three replaceable steps</td></tr>
    <!-- Throughput & Durability -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Throughput & Durability</h3></td>
    <td><code>TD-06</code></td><td>Synchronous vs Asynchronous Appenders</td><td>Lock per line, buffer per thread or a queue</td></tr>
    <tr><td><code>TD-07</code></td><td>Log Queue Overflow</td><td>Wait, drop debug first, or count what was lost</td></tr>
    <tr><td><code>TD-08</code></td><td>Flush on Crash</td><td>What flush, fsync and exit handlers save</td></tr>
    <tr><td><code>TD-09</code></td><td>Interleaved Writes</td><td>Which writes the system keeps whole</td></tr>
    <tr><td><code>TD-10</code></td><td>Log Rotation</td><td>Rename, reopen, and the process that still has the old file</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-11</code></td><td>Logging Framework in Java & Python</td><td>Levels, tree, asynchronous output and rotation</td></tr>
    <tr><td><code>IM-12</code></td><td>Log Call Benchmark</td><td>Nanoseconds per call, off, synchronous and asynchronous</td></tr>
    <!-- Logging Incidents -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Logging Incidents</h3></td>
    <td><code>LI-13</code></td><td>Log4Shell</td><td>How a message became a command in December 2021</td></tr>
    <tr><td><code>LI-14</code></td><td>Secret Redaction</td><td>Redacting before the line is formatted</td></tr>
    <tr><td><code>LI-15</code></td><td>Recursive Logging</td><td>Recursion and storms</td></tr>
    <tr><td><code>LI-16</code></td><td>Runtime Level Changes</td><td>One package, ten minutes, without a restart</td></tr>
    <!-- Evolution -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Evolution</h3></td>
    <td><code>EV-17</code></td><td>Structured Logging</td><td>What structured events ask from the interface</td></tr>
    <tr><td><code>EV-18</code></td><td>Log Shipping</td><td>Where this framework ends and a pipeline begins</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-19</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-20</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Level check**: One load and one compare
- [L1] **Event**: Time, level, logger, message and context
- [L2] **Appender**: Console, file or network
- [L3] **Queue**: Between the program and the disk
- [L4] **File**: Rotated, compressed, deleted
- [L5] **Fleet**: Lines that somebody pays for

## Reference logger
5 levels, a tree of names, 2 outputs, a queue of 8,192 events and files of 100 MB

## Running example
log.debug and log.error from com.shop.payment, while the disk is full
