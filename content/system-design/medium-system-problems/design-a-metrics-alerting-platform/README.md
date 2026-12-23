<!-- AD-07.100 | plan | M -->
# Design a Metrics & Alerting Platform
`AD-07.100` [System Design](../../README.md) › System Design Practice Problems › Medium System Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is watching, a system that has to work best when everything else is broken. The page starts with one sample of 16 bytes that belongs to a series and ends with an alert that fires because the data stopped coming.

**Needs**: [Metrics](../../../reliability-performance/telemetry/metrics/README.md), [Metric Cardinality](../../../reliability-performance/monitoring-practice/metric-cardinality/README.md). **Leads to**: [Time-Series Compression (Gorilla)](../../../reliability-performance/metrics-systems/time-series-compression/README.md), [Long-Term Metric Storage (Thanos, Mimir)](../../../reliability-performance/metrics-systems/long-term-metric-storage/README.md), [Symptom-Based Alerts](../../../reliability-performance/monitoring-practice/symptom-based-alerts/README.md), [Design a Log Aggregation Pipeline](../design-a-log-aggregation-pipeline/README.md), [Time-Series Databases (InfluxDB, TimescaleDB)](../../../data-storage/database-families/time-series-databases/README.md).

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
    <td><code>LE-01</code></td><td>Sample Ingest Rate</td><td>1.4 TB per day raw, about a tenth stored</td></tr>
    <tr><td><code>LE-02</code></td><td>Active Series Memory</td><td>Memory per active series times 10 M</td></tr>
    <!-- Ingestion -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Ingestion</h3></td>
    <td><code>IN-03</code></td><td>Sample Write Path</td><td>One sample through agent, distributor, memory, disk</td></tr>
    <tr><td><code>IN-04</code></td><td>In-Memory Replication</td><td>What dies with a node before the block is written</td></tr>
    <tr><td><code>IN-05</code></td><td>Label Cardinality Explosion</td><td>One team, one user ID, 40 M new series</td></tr>
    <tr><td><code>IN-06</code></td><td>Per-Team Series Limits</td><td>Refusing one so that the others can see</td></tr>
    <!-- Queries -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Queries</h3></td>
    <td><code>QU-07</code></td><td>Dashboard Query Cost</td><td>Series touched, bytes read, and a year in a second</td></tr>
    <tr><td><code>QU-08</code></td><td>Downsampling & Retention</td><td>Keeping less detail with age, and what gets lost</td></tr>
    <tr><td><code>QU-09</code></td><td>Incident Query Load</td><td>Query load during an outage</td></tr>
    <!-- Alerting -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Alerting</h3></td>
    <td><code>AL-10</code></td><td>Fault-to-Page Delay</td><td>Every delay on the way, added up</td></tr>
    <tr><td><code>AL-11</code></td><td>Redundant Alert Evaluators</td><td>Removing double alarms without missing one</td></tr>
    <tr><td><code>AL-12</code></td><td>Absent-Data Alerts</td><td>Rules about data that doesn't arrive</td></tr>
    <tr><td><code>AL-13</code></td><td>Alert Grouping & Silencing</td><td>Grouping, and what a person can read at 3 a.m.</td></tr>
    <!-- Architecture & Scale -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Architecture & Scale</h3></td>
    <td><code>AS-14</code></td><td>Metrics Platform Diagram & Rows</td><td>Write path, read path, rule path</td></tr>
    <tr><td><code>AS-15</code></td><td>Meta-Monitoring</td><td>A small second system in another place</td></tr>
    <tr><td><code>AS-16</code></td><td>Datadog Outage, 8 March 2023</td><td>How an automatic update took the network of a monitoring company</td></tr>
    <tr><td><code>AS-17</code></td><td>Cost per Million Series</td><td>Memory, storage, and the metrics nobody reads</td></tr>
    <tr><td><code>AS-18</code></td><td>Tenant Sharding & Object Storage</td><td>Pieces by team, long-term data in an object store</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-19</code></td><td>Formulas</td><td>Ingest, memory and alarm delay with worked numbers</td></tr>
    <tr><td><code>RF-20</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Sample**: A time and a number, 16 bytes raw
- [L1] **Series**: A name and its labels
- [L2] **Block**: Two hours of one series, squeezed
- [L3] **Rule**: A question asked every 15 s
- [L4] **Alarm**: Grouped, silenced, sent
- [L5] **Outage**: The hour when everybody looks at once

## Reference platform
5,000 machines, 10 M active series, one sample every 10 s, 13 months kept, 4,000 alert rules

## Running example
The p99 of checkout, from a counter in a process to a phone that rings 70 s later
