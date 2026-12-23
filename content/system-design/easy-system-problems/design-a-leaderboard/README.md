<!-- AD-07.90 | plan | S -->
# Design a Leaderboard
`AD-07.90` [System Design](../../README.md) › System Design Practice Problems › Easy System Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is rank, a question about everyone's position that an ordinary index can't answer. The page starts with one skip-list node that knows how many players it jumps over and ends with a season of 2 billion players where rank becomes a percentage.

**Needs**: [Skip Lists](../../../data-structures-algorithms/probabilistic-structures/skip-lists/README.md). **Leads to**: [Distributed Caches (Redis, Memcached)](../../cache-operations/distributed-caches/README.md), [Quantile Sketches (t-digest)](../../../data-structures-algorithms/probabilistic-structures/quantile-sketches/README.md), [Segment & Fenwick Trees](../../../data-structures-algorithms/trees/segment-fenwick-trees/README.md), [Matchmaking & Skill Ratings](../../../internet-platforms/multiplayer/matchmaking-skill-ratings/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Rank Queries -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Rank Queries</h3></td>
    <td><code>RQ-01</code></td><td>Rank by COUNT</td><td>Why rank by SQL reads a million rows</td></tr>
    <tr><td><code>RQ-02</code></td><td>Skip List Spans</td><td>How a skip list adds up a rank on its way down</td></tr>
    <tr><td><code>RQ-03</code></td><td>Sorted Set Time & Memory</td><td>Time and memory for one season in Redis</td></tr>
    <!-- Ranking Details -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Ranking Details</h3></td>
    <td><code>RA-04</code></td><td>Tie-Breaking</td><td>Packing time into the score</td></tr>
    <tr><td><code>RA-05</code></td><td>Neighbors by Rank</td><td>One rank, one range, ten names</td></tr>
    <tr><td><code>RA-06</code></td><td>Friend Leaderboards</td><td>200 lookups instead of a board of their own</td></tr>
    <!-- Architecture -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Architecture</h3></td>
    <td><code>AR-07</code></td><td>Score Update Path</td><td>Check, store, rank, notify, with rows and calls</td></tr>
    <tr><td><code>AR-08</code></td><td>Season Reset</td><td>Freezing the board while people still play</td></tr>
    <tr><td><code>AR-09</code></td><td>Cheater Removal</td><td>Removing someone and moving everyone below</td></tr>
    <!-- Scale -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Scale</h3></td>
    <td><code>SC-10</code></td><td>Leaderboard Sharding</td><td>Boards in pieces, and exact ranks only at the top</td></tr>
    <tr><td><code>SC-11</code></td><td>Score Histograms & Approximate Rank</td><td>Rank 1.2 million, give or take 0.1 %</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-12</code></td><td>Code Lab</td><td>A skip list with spans, against SQL</td></tr>
    <tr><td><code>RF-13</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Jump**: A pointer and the number of players it skips
- [L1] **Score**: 8 bytes, with the tie-break packed inside
- [L2] **Set**: 25 M members, about 25 steps
- [L3] **Season**: An end that everyone sees at once
- [L4] **World**: Boards per friend, per country, for all

## Reference game
25 M players per season, 8,000 score updates/s, 20,000 rank reads/s, new season every 4 weeks

## Running example
Player 90 210 scores 4,120 points and moves from rank 1,204,551 to 1,198,003
