<!-- AD-07.112 | plan | L -->
# Design a Web Search Engine
`AD-07.112` [System Design](../../README.md) › System Design Practice Problems › Hard System Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is one question that needs the whole fleet, so the slowest machine sets the speed. The page starts with one word and the list of pages that contain it and ends with an index that is rebuilt while 50,000 people per second search in it.

**Needs**: [Inverted Indexes](../../../data-storage/index-types/inverted-indexes/README.md), [Scatter-Gather Queries](../../../distributed-systems/shard-operations/scatter-gather-queries/README.md), [Tail Latency (p95, p99)](../../../reliability-performance/performance-laws/tail-latency/README.md). **Leads to**: [Document vs Term Partitioning](../../../internet-platforms/crawling-index-building/document-vs-term-partitioning/README.md), [Learning to Rank](../../../internet-platforms/ranking-quality/learning-to-rank/README.md), [Index Tiers & Freshness](../../../internet-platforms/crawling-index-building/index-tiers-freshness/README.md), [Hedged Requests](../../../reliability-performance/resilience-patterns/hedged-requests/README.md), [Design a Web Crawler](../../medium-system-problems/design-a-web-crawler/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Load Estimates -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Load Estimates</h3></td>
    <td><code>LE-01</code></td><td>Text & Index Size</td><td>200 TB of text, and how much of it the lists take</td></tr>
    <tr><td><code>LE-02</code></td><td>Machines from Queries</td><td>50,000 queries times 2,000 shards is 100 M small searches per second</td></tr>
    <tr><td><code>LE-03</code></td><td>200 ms Latency Budget</td><td>Network, understanding, fan-out, ranking, snippets</td></tr>
    <!-- Index -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Index</h3></td>
    <td><code>IN-04</code></td><td>Posting Lists & Skips</td><td>Meeting <code>cheap</code> and <code>lisbon</code> without reading all of <code>cheap</code></td></tr>
    <tr><td><code>IN-05</code></td><td>Document-Partitioned Shards</td><td>Why each machine holds whole pages and not whole words</td></tr>
    <tr><td><code>IN-06</code></td><td>Index in Memory</td><td>What moving it from disk to RAM changed at Google</td></tr>
    <tr><td><code>IN-07</code></td><td>Index Tiers</td><td>The 10 % of pages that answer most questions</td></tr>
    <tr><td><code>IN-08</code></td><td>Fresh Index beside the Main Index</td><td>News from four minutes ago</td></tr>
    <tr><td><code>IN-09</code></td><td>Index Rollout</td><td>2,000 shards change to version 812 while people search</td></tr>
    <!-- Query Serving -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Query Serving</h3></td>
    <td><code>QS-10</code></td><td>Search Request Path</td><td>From Enter to ten results, with times</td></tr>
    <tr><td><code>QS-11</code></td><td>Scatter-Gather Tree</td><td>Root, 45 parents, 2,000 leaves</td></tr>
    <tr><td><code>QS-12</code></td><td>Straggling Shards</td><td>Answering with 1,994 of 2,000, and saying nothing</td></tr>
    <tr><td><code>QS-13</code></td><td>Early Termination</td><td>Stopping when no better page can come</td></tr>
    <tr><td><code>QS-14</code></td><td>Result Cache</td><td>Which share of today's questions was asked an hour ago</td></tr>
    <tr><td><code>QS-15</code></td><td>Snippets</td><td>The two lines of text, made for this question</td></tr>
    <!-- Ranking -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Ranking</h3></td>
    <td><code>RA-16</code></td><td>Ranking Funnel</td><td>Millions, thousands, hundreds, ten, and the cost of each step</td></tr>
    <tr><td><code>RA-17</code></td><td>Ranking Signals</td><td>Words, links, age and place, by cost and by the funnel step that can pay it</td></tr>
    <tr><td><code>RA-18</code></td><td>Semantic Retrieval beside Keywords</td><td>Two ways to find candidates, merged</td></tr>
    <!-- Architecture -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Architecture</h3></td>
    <td><code>AR-19</code></td><td>Search Engine Diagram</td><td>Crawl, build, serve, log</td></tr>
    <tr><td><code>AR-20</code></td><td>Document & Posting Records</td><td>Bytes with real values</td></tr>
    <tr><td><code>AR-21</code></td><td>Replica Layout</td><td>How many copies of 2,000 shards the queries need</td></tr>
    <!-- Failures & Scale -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Failures & Scale</h3></td>
    <td><code>FS-22</code></td><td>Google "This Site May Harm" Error, 2009</td><td>One slash in a list, and the whole web marked as dangerous</td></tr>
    <tr><td><code>FS-23</code></td><td>Query of Death</td><td>One question that kills every machine it reaches</td></tr>
    <tr><td><code>FS-24</code></td><td>Cost per Thousand Queries</td><td>Machines, memory and the ranking model</td></tr>
    <tr><td><code>FS-25</code></td><td>Google & Bing Published Designs</td><td>From one paper in 1998 to signatures of bits</td></tr>
    <tr><td><code>FS-26</code></td><td>Trillion-Page Index</td><td>What to leave out at 100 times the web</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-27</code></td><td>Formulas</td><td>Shards, replicas and the chance of a slow leaf with worked numbers</td></tr>
    <tr><td><code>RF-28</code></td><td>Code Lab</td><td>A small index over 100,000 texts, in 8 shards with one slow</td></tr>
    <tr><td><code>RF-29</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-30</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Posting**: A page number and a position, about a byte
- [L1] **List**: Every page with the word `red`
- [L2] **Shard**: 5 M pages on one machine
- [L3] **Query**: 2,000 questions, one answer
- [L4] **Tier**: The best pages first, the rest if needed
- [L5] **Funnel**: Billions to ten in four steps
- [L6] **Index build**: Days of work beside the living one
- [L7] **Web**: Written by people who want to be first

## Reference engine
10 B pages, 20 KB of text each, 50,000 queries/s at peak, 2,000 index shards, 200 ms

## Running example
The query `cheap red shoes lisbon`, from Enter to ten results, over 2,000 machines
