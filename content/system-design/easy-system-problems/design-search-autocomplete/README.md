<!-- AD-07.92 | plan | M -->
# Design Search Autocomplete
`AD-07.92` [System Design](../../README.md) › System Design Practice Problems › Easy System Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is answering before the question is finished, with all the work done in advance. The page starts with one tree node that already holds its ten best endings and ends with a system that has to forget a suggestion within minutes.

**Needs**: [Tries](../../../data-structures-algorithms/trees/tries/README.md). **Leads to**: [Query Understanding](../../../internet-platforms/ranking-quality/query-understanding/README.md), [Top-K Elements](../../../data-structures-algorithms/coding-patterns/top-k-elements/README.md), [Design a Trending Topics Service](../../hard-system-problems/design-a-trending-topics-service/README.md), [Search Engines (Elasticsearch, OpenSearch)](../../../data-storage/database-families/search-engines/README.md), [Edit Distance](../../../data-structures-algorithms/text-algorithms/edit-distance/README.md).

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
    <td><code>LE-01</code></td><td>Keystroke Request Rate</td><td>Why typing is six times searching</td></tr>
    <tr><td><code>LE-02</code></td><td>Keystroke Latency Budget</td><td>Network, wait and the 1 ms for the answer</td></tr>
    <!-- Precomputed Suggestions -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Precomputed Suggestions</h3></td>
    <td><code>PS-03</code></td><td>Top-K per Trie Node</td><td>Trading memory for the walk below the prefix</td></tr>
    <tr><td><code>PS-04</code></td><td>Trie vs FST vs Prefix Table</td><td>Tries, automata and a plain table of prefixes, in bytes</td></tr>
    <tr><td><code>PS-05</code></td><td>Popularity with Time Decay</td><td>Counts that fade, and a query that was popular in 2019</td></tr>
    <tr><td><code>PS-06</code></td><td>Short-Prefix Load</td><td>26 answers that carry a quarter of the calls</td></tr>
    <!-- Client Behavior -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Client Behavior</h3></td>
    <td><code>CB-07</code></td><td>Debouncing</td><td>Saving calls without feeling slow</td></tr>
    <tr><td><code>CB-08</code></td><td>Out-of-Order Responses</td><td>Throwing away results that arrive out of order</td></tr>
    <tr><td><code>CB-09</code></td><td>Client-Side Prefix Cache</td><td>Why one answer can serve the next letter</td></tr>
    <!-- Architecture -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Architecture</h3></td>
    <td><code>AR-10</code></td><td>Trie Build Pipeline</td><td>Count, filter, build, ship, swap</td></tr>
    <tr><td><code>AR-11</code></td><td>Fresh Suggestion Overlay</td><td>A small fresh list beside the large old one</td></tr>
    <tr><td><code>AR-12</code></td><td>Autocomplete Diagram & Prefix Rows</td><td>One prefix row with its ten values</td></tr>
    <tr><td><code>AR-13</code></td><td>Typo Tolerance</td><td>One wrong letter and how wide to search</td></tr>
    <!-- Failures & Scale -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Failures & Scale</h3></td>
    <td><code>FS-14</code></td><td>Suggestion Removal & Legal Orders</td><td>Courts, blocklists, and removal in minutes</td></tr>
    <tr><td><code>FS-15</code></td><td>Empty Index Rollout</td><td>The check before a swap</td></tr>
    <tr><td><code>FS-16</code></td><td>Cost per Million Keystrokes</td><td>Memory-bound machines, computed</td></tr>
    <tr><td><code>FS-17</code></td><td>Multi-Language Prefix Sharding</td><td>50 languages, pieces by prefix, and hot letters</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-18</code></td><td>Code Lab</td><td>A trie with top ten per node on 100,000 queries</td></tr>
    <tr><td><code>RF-19</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Keystroke**: 100 ms until the next one
- [L1] **Node**: A prefix and its ten best endings
- [L2] **Tree**: 5 M queries in a few gigabytes
- [L3] **Update**: New counts every hour, new words in minutes
- [L4] **Person**: Their own past before everyone's
- [L5] **Newspaper**: A suggestion that becomes a headline

## Reference search
100 M searches per day, 6 suggestion calls each, 5 M known queries, 10 results, 100 ms

## Running example
The letters `re`, `red`, `red s`, typed in 700 ms, with an earthquake in the news
