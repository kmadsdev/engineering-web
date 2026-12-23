<!-- AD-07.102 | plan | M -->
# Design a Discussion Site (Reddit)
`AD-07.102` [System Design](../../README.md) › System Design Practice Problems › Medium System Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is a shared list whose order changes with every vote, the opposite of a personal feed. The page starts with one vote that moves a comment above its neighbor and ends with a front page that is a competition between age and points.

**Needs**: [Binary Trees & Traversals](../../../data-structures-algorithms/trees/binary-trees-traversals/README.md), [Hot Keys](../../cache-operations/hot-keys/README.md). **Leads to**: [Design a News Feed (X, Instagram)](../design-a-news-feed/README.md), [Content Moderation](../../../internet-platforms/social-platforms/content-moderation/README.md), [Views & Materialized Views](../../../data-storage/sql/views-materialized-views/README.md), [Design Stack Overflow](../../../low-level-design/easy-problems/design-stack-overflow/README.md), [Pagination](../../../apis-backend/contract-design/pagination/README.md).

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
    <td><code>LE-01</code></td><td>Votes, Comments & Reads per Second</td><td>579 votes, 58 comments, and the evening of a final</td></tr>
    <tr><td><code>LE-02</code></td><td>Read Skew by Thread</td><td>The ten threads with a third of the traffic</td></tr>
    <!-- Comment Trees -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Comment Trees</h3></td>
    <td><code>CT-03</code></td><td>Adjacency List</td><td>A parent per row, and a query per level</td></tr>
    <tr><td><code>CT-04</code></td><td>Materialized Path & Closure Table</td><td>Whole branches in one read, and what a move costs</td></tr>
    <tr><td><code>CT-05</code></td><td>Tree Pruning & "Load More"</td><td>Choosing 200 of 40,000 and a stable way to the rest</td></tr>
    <tr><td><code>CT-06</code></td><td>Deleted Parents</td><td>Removing a comment that has 300 answers</td></tr>
    <!-- Votes & Ranking -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Votes & Ranking</h3></td>
    <td><code>VR-07</code></td><td>Vote Uniqueness</td><td>Upsert, change of mind, and a double tap</td></tr>
    <tr><td><code>VR-08</code></td><td>Vote Counters</td><td>Exact in a log, close enough on the screen</td></tr>
    <tr><td><code>VR-09</code></td><td>Hot Score</td><td>Reddit's published formula, worked out for two posts</td></tr>
    <tr><td><code>VR-10</code></td><td>Wilson Score for Comments</td><td>Why 9 of 10 beats 60 of 100</td></tr>
    <tr><td><code>VR-11</code></td><td>Precomputed Listings</td><td>A sorted list per community, changed by every vote</td></tr>
    <tr><td><code>VR-12</code></td><td>Vote Manipulation & Fuzzing</td><td>Hiding from a ring of bots that they were caught</td></tr>
    <!-- Architecture -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Architecture</h3></td>
    <td><code>AR-13</code></td><td>Vote Request Path</td><td>From tap to changed order, with times</td></tr>
    <tr><td><code>AR-14</code></td><td>Tables & API</td><td>Post, comment, vote and listing with real rows</td></tr>
    <tr><td><code>AR-15</code></td><td>Site Diagram</td><td>Listings, trees, votes and search</td></tr>
    <!-- Failures & Scale -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Failures & Scale</h3></td>
    <td><code>FS-16</code></td><td>Live Event Threads</td><td>40,000 comments in two hours on one key</td></tr>
    <tr><td><code>FS-17</code></td><td>Reddit Pi Day Outage, 2023</td><td>314 minutes after a cluster upgrade, and a forgotten label</td></tr>
    <tr><td><code>FS-18</code></td><td>Cost per Thousand Page Views</td><td>What caching for logged-out readers saves</td></tr>
    <tr><td><code>FS-19</code></td><td>Vote Partitioning at 5 B per Day</td><td>Queues per thread and counters in pieces</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-20</code></td><td>Code Lab</td><td>Rank and prune a synthetic tree of 40,000 comments</td></tr>
    <tr><td><code>RF-21</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Vote**: Up, down, or taken back
- [L1] **Comment**: A parent, a path, a score
- [L2] **Tree**: 40,000 nodes, of which 200 are shown
- [L3] **Ranking**: Points against age
- [L4] **Community**: Its own front page and rules
- [L5] **Site**: Everybody reads the same hot list

## Reference site
60 M daily users, 50 M votes and 5 M comments per day, one thread with 40,000 comments

## Running example
The comment "source?", its 2,300 votes, and its place in a tree of 40,000
