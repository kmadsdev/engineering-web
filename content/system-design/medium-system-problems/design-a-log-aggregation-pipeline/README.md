<!-- AD-07.101 | plan | M -->
# Design a Log Aggregation Pipeline
`AD-07.101` [System Design](../../README.md) › System Design Practice Problems › Medium System Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is data that is written a thousand times more than it's read, so the index can cost more than the answers. The page starts with one line of 300 bytes in a container that is about to die and ends with a bill where three teams produce 80 % of the lines.

**Needs**: [Structured Logs](../../../reliability-performance/telemetry/structured-logs/README.md), [Log-Based Streaming](../../../distributed-systems/messaging-models/log-based-streaming/README.md). **Leads to**: [Inverted Indexes](../../../data-storage/index-types/inverted-indexes/README.md), [Real-Time OLAP (ClickHouse, Druid, Pinot)](../../../data-engineering/data-warehousing/real-time-olap/README.md), [Design a Message Broker (Kafka)](../../hard-system-problems/design-a-message-broker/README.md), [Trace Sampling](../../../reliability-performance/monitoring-practice/trace-sampling/README.md), [Columnar Compression](../../../data-engineering/warehouse-internals/columnar-compression/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Load Estimates -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Load Estimates</h3></td>
    <td><code>LE-01</code></td><td>Ingest Volume</td><td>120 MB/s, 400,000 lines per second, 10.4 TB per day</td></tr>
    <tr><td><code>LE-02</code></td><td>Read-to-Write Ratio of Logs</td><td>How few of the stored lines anyone ever sees</td></tr>
    <!-- Collection -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Collection</h3></td>
    <td><code>CO-03</code></td><td>Log Agent & File Offsets</td><td>Reading a file that rotates while you read it</td></tr>
    <tr><td><code>CO-04</code></td><td>Container Exit & Last Lines</td><td>The lines that explain a crash are the first to be lost</td></tr>
    <tr><td><code>CO-05</code></td><td>Agent Backpressure</td><td>Block the application, fill the disk, or drop</td></tr>
    <tr><td><code>CO-06</code></td><td>Parsing & Redaction</td><td>Card numbers that must never arrive</td></tr>
    <!-- Storage & Search -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Storage & Search</h3></td>
    <td><code>SS-07</code></td><td>Full-Text Index</td><td>Every word findable, and an index as large as the data</td></tr>
    <tr><td><code>SS-08</code></td><td>Label Index with Chunk Scans</td><td>Loki's bet, little index and much reading</td></tr>
    <tr><td><code>SS-09</code></td><td>Columnar Log Storage</td><td>Fields as columns in ClickHouse, and why they shrink</td></tr>
    <tr><td><code>SS-10</code></td><td>Search Cost per Design</td><td>One question asked of all three, in bytes and seconds</td></tr>
    <!-- Architecture -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Architecture</h3></td>
    <td><code>AR-11</code></td><td>Pipeline Diagram</td><td>Agent, buffer, writer, object store, query</td></tr>
    <tr><td><code>AR-12</code></td><td>Log Record Schema</td><td>One line as a row, with real values</td></tr>
    <tr><td><code>AR-13</code></td><td>Hot & Cold Tiers</td><td>Three days fast, 27 days cheap</td></tr>
    <tr><td><code>AR-14</code></td><td>Burst Buffering</td><td>The incident that writes 20 times more, exactly when you need to read</td></tr>
    <!-- Operations & Cost -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Operations & Cost</h3></td>
    <td><code>OC-15</code></td><td>Per-Team Quotas & Sampling</td><td>Keeping all errors and 1 % of the successes</td></tr>
    <tr><td><code>OC-16</code></td><td>Cloudflare Log Loss, 2024</td><td>How an empty configuration set off an overload that lost logs for hours</td></tr>
    <tr><td><code>OC-17</code></td><td>Log Injection Loops</td><td>A pipeline that logs its own errors into itself</td></tr>
    <tr><td><code>OC-18</code></td><td>Cost per Ingested Terabyte</td><td>Traffic, index, storage and queries</td></tr>
    <tr><td><code>OC-19</code></td><td>Petabyte-per-Day Logging</td><td>What changes at 1 PB, with structured events and local search</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-20</code></td><td>Code Lab</td><td>One day of synthetic logs, indexed and scanned</td></tr>
    <tr><td><code>RF-21</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Line**: 300 bytes, written and mostly never read
- [L1] **Agent**: A file, a position, a small buffer
- [L2] **Batch**: 1 MB of lines, squeezed about ten times
- [L3] **Index**: Every word, or only a few labels
- [L4] **Search**: Megabytes read, or terabytes
- [L5] **Bill**: Written by a few, paid by all

## Reference pipeline
2,000 machines at 60 KB/s each, 120 MB/s, 10.4 TB per day, 30 days kept, 200 searches per hour

## Running example
The line "payment declined, order 8412907", from a dying container to a search eleven days later
