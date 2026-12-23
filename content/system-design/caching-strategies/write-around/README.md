<!-- AD-07.77 | plan | S -->
# Write-Around
`AD-07.77` [System Design](../../README.md) › Scaling & Caching › Caching Strategies

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Most of what is written is never read again, so why should it push out what is. The page starts with one log line that evicts a popular product and ends with a rule for each table, based on how soon a row is read after it's written.

**Needs**: [Cache-Aside](../cache-aside/README.md). **Leads to**: [Eviction Policies (LRU, LFU, TTL)](../../cache-operations/eviction-policies/README.md), [Write-Through](../write-through/README.md), [Backfills](../../../data-engineering/pipelines/backfills/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Mechanism -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Mechanism</h3></td>
    <td><code>ME-01</code></td><td>Write-to-Read Delay</td><td>Measuring the time from write to first read</td></tr>
    <tr><td><code>ME-02</code></td><td>Stale Entry Removal</td><td>The delete that people forget with this pattern</td></tr>
    <tr><td><code>ME-03</code></td><td>First-Read Miss</td><td>Who that is and whether he notices</td></tr>
    <!-- Decisions -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Decisions</h3></td>
    <td><code>DE-04</code></td><td>Write Policy Comparison</td><td>Around, through, behind, aside, in one table with numbers</td></tr>
    <tr><td><code>DE-05</code></td><td>Bulk Imports & Backfills</td><td>Keeping a night job from emptying the cache</td></tr>
    <tr><td><code>DE-06</code></td><td>Non-Temporal CPU Stores</td><td>Streaming stores that skip the CPU cache for the same reason</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-07</code></td><td>Code Lab</td><td>Hit ratio of two policies on the same trace</td></tr>
    <tr><td><code>RF-08</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Write**: Straight to the store
- [L1] **Old entry**: Removed, or wrong
- [L2] **First read**: Slow, by design
- [L3] **Working set**: Protected from the flood
- [L4] **Policy**: Chosen per table

## Reference app
Folha's documents, 400 writes/s, 5 % of them read within a day, cache of 50 GB

## Running example
Document 77 120, written at 09:00 and opened for the first time in March
