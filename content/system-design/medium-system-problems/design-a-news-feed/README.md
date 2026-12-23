<!-- AD-07.93 | plan | L -->
# Design a News Feed (X, Instagram)
`AD-07.93` [System Design](../../README.md) › System Design Practice Problems › Medium System Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is the personal list, millions of different answers to the same question. The page starts with one post ID of 8 bytes in one follower's list and ends with a feed where ranking costs more machines than storage.

**Needs**: [Fan-Out on Write vs on Read](../../core-trade-offs/fan-out-on-write-vs-on-read/README.md), [Distributed Caches (Redis, Memcached)](../../cache-operations/distributed-caches/README.md). **Leads to**: [Feed Ranking](../../../internet-platforms/social-platforms/feed-ranking/README.md), [Social Graph Stores (TAO)](../../../internet-platforms/social-platforms/social-graph-stores/README.md), [Design a Recommendation Feed (TikTok)](../../hard-system-problems/design-a-recommendation-feed/README.md), [Pagination](../../../apis-backend/contract-design/pagination/README.md), [Design a Social Network (Facebook, LinkedIn)](../../../low-level-design/medium-problems/design-a-social-network/README.md), [Design a Discussion Site (Reddit)](../design-a-discussion-site/README.md).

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
    <td><code>LE-01</code></td><td>Post & Feed Open Rates</td><td>The day in numbers, average and evening</td></tr>
    <tr><td><code>LE-02</code></td><td>Push vs Pull Cost</td><td>The two extreme designs priced</td></tr>
    <tr><td><code>LE-03</code></td><td>Timeline Cache Memory</td><td>50 M lists of 800 entries is 640 GB</td></tr>
    <!-- Data Model & API -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Data Model & API</h3></td>
    <td><code>DM-04</code></td><td>Post, Follow & Timeline Tables</td><td>Three tables with real rows, and who owns each</td></tr>
    <tr><td><code>DM-05</code></td><td>Publish & Read API</td><td>Publish, and read from a position</td></tr>
    <tr><td><code>DM-06</code></td><td>Cursor Pagination</td><td>Scrolling while new posts arrive on top</td></tr>
    <!-- Request Flow -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Request Flow</h3></td>
    <td><code>RE-07</code></td><td>Post Write Path</td><td>Upload, row, event, 200 inserts, with times</td></tr>
    <tr><td><code>RE-08</code></td><td>Feed Read Path</td><td>200 ms divided over six steps</td></tr>
    <tr><td><code>RE-09</code></td><td>Feed System Diagram</td><td>Write path, read path, and what may fail quietly</td></tr>
    <!-- Timeline Construction -->
    <tr><td rowspan="8" align="left" valign="middle">
    <h3>Timeline Construction</h3></td>
    <td><code>TC-10</code></td><td>Celebrity Merge</td><td>Merging live posts of a few accounts into prepared lists</td></tr>
    <tr><td><code>TC-11</code></td><td>Inactive User Timelines</td><td>Not writing for 60 % of the accounts, and waking one up</td></tr>
    <tr><td><code>TC-12</code></td><td>Follow & Unfollow Backfill</td><td>Old posts that should appear, and others that should go</td></tr>
    <tr><td><code>TC-13</code></td><td>Visibility Filtering at Read</td><td>Checking at the last moment instead of in every list</td></tr>
    <tr><td><code>TC-14</code></td><td>Ranking Stage</td><td>Where ranking enters, and what it needs within 80 ms</td></tr>
    <tr><td><code>TC-15</code></td><td>Seen-Post Filter</td><td>Remembering 10,000 posts per person in a few kilobytes</td></tr>
    <tr><td><code>TC-16</code></td><td>Like Counters</td><td>400,000 likes and one number that may be late</td></tr>
    <tr><td><code>TC-17</code></td><td>Author Read-Your-Writes</td><td>The one freshness that everybody notices</td></tr>
    <!-- Failures -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Failures</h3></td>
    <td><code>FA-18</code></td><td>Fan-Out Backlog</td><td>What readers see and what to drop</td></tr>
    <tr><td><code>FA-19</code></td><td>Timeline Cache Loss</td><td>Rebuilding one list from the graph, 10,000 at a time</td></tr>
    <tr><td><code>FA-20</code></td><td>Twitter World Cup Outages, 2010</td><td>The World Cup, the failures, and the redesign they published</td></tr>
    <!-- Cost & Scale -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Cost & Scale</h3></td>
    <td><code>CS-21</code></td><td>Feed Cost per User</td><td>Lists, posts, photos, ranking</td></tr>
    <tr><td><code>CS-22</code></td><td>Twitter, Instagram & Facebook Designs</td><td>Lists in Redis, Cassandra, and pull with a graph index</td></tr>
    <tr><td><code>CS-23</code></td><td>Multi-Region Feed</td><td>5 B users, regions, and a second copy of everything</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-24</code></td><td>Formulas</td><td>Fan-out, memory and ranking cost with worked numbers</td></tr>
    <tr><td><code>RF-25</code></td><td>Code Lab</td><td>A feed over a skewed follower graph, pushed, pulled and mixed</td></tr>
    <tr><td><code>RF-26</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-27</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Entry**: 8 bytes of post, 8 bytes of score
- [L1] **Post**: A row, a photo, an author
- [L2] **List**: 800 entries for one person
- [L3] **Open**: Candidates, filter, rank, fill in, 200 ms
- [L4] **Graph**: 10 B follow edges, very uneven
- [L5] **Singer**: 20 M lists that all want the same ID
- [L6] **Product**: What people see first, and why
- [L7] **Budget**: Cents per user and year

## Reference app
Praça, 50 M daily users, 10 M posts and 500 M feed opens per day, 200 followers on average, one singer with 20 M

## Running example
Ana's photo to 200 followers, the singer's photo to 20 million, and Rui, who opens his feed four seconds later
