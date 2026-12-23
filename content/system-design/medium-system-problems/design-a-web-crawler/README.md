<!-- AD-07.97 | plan | M -->
# Design a Web Crawler
`AD-07.97` [System Design](../../README.md) › System Design Practice Problems › Medium System Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is politeness, a system that must be fast in total and slow towards each. The page starts with one URL that waits 10 s for its turn and ends with a frontier of 100 billion addresses that is mostly rubbish and partly a trap.

**Needs**: [Bloom Filters](../../../data-structures-algorithms/probabilistic-structures/bloom-filters/README.md), [DNS Resolution](../../../networking/dns/dns-resolution/README.md). **Leads to**: [Crawl Scheduling & Politeness](../../../internet-platforms/crawling-index-building/crawl-scheduling-politeness/README.md), [Near-Duplicate Pages (SimHash)](../../../internet-platforms/crawling-index-building/near-duplicate-pages/README.md), [Design a Web Search Engine](../../hard-system-problems/design-a-web-search-engine/README.md), [Heaps & Priority Queues](../../../data-structures-algorithms/trees/heaps-priority-queues/README.md), [Breadth-First Search (BFS)](../../../data-structures-algorithms/graph-algorithms/breadth-first-search/README.md).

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
    <td><code>LE-01</code></td><td>Fetch Rate & Bandwidth</td><td>3.1 Gbit/s, 1 PB per month, and how many are waiting at once</td></tr>
    <tr><td><code>LE-02</code></td><td>Open Connections per Machine</td><td>60 machines, 100,000 open connections, idle processors</td></tr>
    <!-- URL Frontier -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>URL Frontier</h3></td>
    <td><code>UF-03</code></td><td>Priority & Politeness Queues</td><td>Two levels, one for importance and one for politeness</td></tr>
    <tr><td><code>UF-04</code></td><td>Next-Fetch-Time Heap</td><td>A heap of 200 M times</td></tr>
    <tr><td><code>UF-05</code></td><td>Frontier Storage</td><td>What stays in memory and what goes to disk</td></tr>
    <tr><td><code>UF-06</code></td><td>Host-to-Machine Hashing</td><td>Why hashing by host keeps you polite</td></tr>
    <!-- Deduplication -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Deduplication</h3></td>
    <td><code>DE-07</code></td><td>URL Canonicalization</td><td>Rules that make addresses equal</td></tr>
    <tr><td><code>DE-08</code></td><td>Seen-URL Bloom Filter</td><td>Bits per address, and the pages you miss</td></tr>
    <tr><td><code>DE-09</code></td><td>Near-Duplicate Content</td><td>Same text under another address, and when to stop fetching it</td></tr>
    <!-- Fetching -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Fetching</h3></td>
    <td><code>FE-10</code></td><td>Page Fetch Path</td><td>DNS, robots.txt, bytes, links, next visit</td></tr>
    <tr><td><code>FE-11</code></td><td>DNS Resolution at Scale</td><td>When DNS becomes the bottleneck</td></tr>
    <tr><td><code>FE-12</code></td><td>JavaScript Rendering</td><td>What a real browser costs per page</td></tr>
    <tr><td><code>FE-13</code></td><td>Recrawl Frequency</td><td>How often to visit a page that changes yearly</td></tr>
    <!-- Crawler Hazards -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Crawler Hazards</h3></td>
    <td><code>CH-14</code></td><td>Spider Traps</td><td>Sites that make pages for ever</td></tr>
    <tr><td><code>CH-15</code></td><td>Slow & Malicious Servers</td><td>Limits on time, size and redirects</td></tr>
    <tr><td><code>CH-16</code></td><td>Read the Docs Crawler Abuse, 2024</td><td>One crawler took 73 TB of archives from one site in a month, as the site reported</td></tr>
    <!-- Architecture & Scale -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Architecture & Scale</h3></td>
    <td><code>AS-17</code></td><td>URL, Host & Page Records</td><td>Address, host and page records with real values</td></tr>
    <tr><td><code>AS-18</code></td><td>Crawler Machine Loss</td><td>Its 3 M hosts and what was in flight</td></tr>
    <tr><td><code>AS-19</code></td><td>Cost per Million Pages</td><td>Traffic, storage and processors</td></tr>
    <tr><td><code>AS-20</code></td><td>Geographic & Selective Crawling</td><td>Crawling near the hosts, and choosing instead of taking all</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-21</code></td><td>Code Lab</td><td>A polite crawler against a small local web with a trap</td></tr>
    <tr><td><code>RF-22</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **URL**: Written in five ways, meaning one page
- [L1] **Host**: A small machine that you mustn't wake up
- [L2] **Fetch**: Name, connection, robots.txt, bytes
- [L3] **Frontier**: What to fetch, and when it's allowed
- [L4] **Machine**: 3 M hosts that belong to it alone
- [L5] **Web**: Infinite, repeated, and partly hostile

## Reference crawler
10 B pages per month, 100 KB each, 200 M hosts, at most 1 page per host every 10 s, 60 machines

## Running example
The page `/recipes/bread` on a baker's small server, found, delayed, fetched and visited again
