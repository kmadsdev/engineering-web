<!-- AD-07.87 | plan | S -->
# Design a Pastebin
`AD-07.87` [System Design](../../README.md) › System Design Practice Problems › Easy System Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is the life of a blob, where it lies, what it weighs and how it dies on time. The page starts with 10 KB that don't fit into one database page and ends with 3.6 TB per year that expire without a single slow DELETE.

**Needs**: [Design a URL Shortener](../design-a-url-shortener/README.md). **Leads to**: [Object Storage (S3)](../../../data-storage/files-blocks-objects/object-storage/README.md), [Storage Classes & Lifecycle Rules](../../../data-storage/object-storage-features/storage-classes-lifecycle-rules/README.md), [Table Partitioning](../../../data-storage/query-performance/table-partitioning/README.md), [Claim Check](../../event-patterns/claim-check/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Load Estimates -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Load Estimates</h3></td>
    <td><code>LE-01</code></td><td>Paste Rate & Volume</td><td>Why this is a storage problem and not a traffic problem</td></tr>
    <!-- Blob Storage -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Blob Storage</h3></td>
    <td><code>BS-02</code></td><td>Row vs Object Store</td><td>10 KB, 100 KB and 10 MB, each in both places</td></tr>
    <tr><td><code>BS-03</code></td><td>Two-Step Write & Orphans</td><td>Text first, row second, and orphans</td></tr>
    <tr><td><code>BS-04</code></td><td>Text Compression</td><td>Compressing text before it's stored</td></tr>
    <!-- Expiry -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Expiry</h3></td>
    <td><code>EX-05</code></td><td>Lazy Expiry & Cleanup</td><td>A check when reading, a broom at night</td></tr>
    <tr><td><code>EX-06</code></td><td>Partition Drop & Lifecycle Rules</td><td>Partitions and lifecycle rules instead of a million DELETEs</td></tr>
    <tr><td><code>EX-07</code></td><td>Burn After Reading</td><td>One view exactly, with two readers at once</td></tr>
    <!-- Architecture & Scale -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Architecture & Scale</h3></td>
    <td><code>AS-08</code></td><td>Paste Request Path</td><td>Calls, row, object and cache header with real values</td></tr>
    <tr><td><code>AS-09</code></td><td>Leaked Secrets in Public Pastes</td><td>Leaked keys, scrapers, and addresses that can't be guessed</td></tr>
    <tr><td><code>AS-10</code></td><td>Terabyte-per-Day Pastes</td><td>What changes at 1 TB per day, and what one paste costs</td></tr>
    <!-- Reference -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-11</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Paste**: 10 KB, more than one page of 8 KB
- [L1] **Row**: Title, owner, expiry and a pointer
- [L2] **Blob**: In the table, or in an object store
- [L3] **Expiry**: Not readable now, deleted later
- [L4] **Day**: 1 M born, almost 1 M dying

## Reference service
1 M pastes per day, 10 KB on average, 10 MB at most, 5 reads each, 80 % expire within 30 days

## Running example
A stack trace of 42 KB, pasted at 02:10, read 11 times, gone after 30 days
