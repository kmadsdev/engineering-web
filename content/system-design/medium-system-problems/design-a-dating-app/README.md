<!-- AD-07.103 | plan | M -->
# Design a Dating App (Tinder)
`AD-07.103` [System Design](../../README.md) › System Design Practice Problems › Medium System Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is a relation that needs two sides, and a deck from which everybody must vanish after one look. The page starts with two swipes that cross in the network and ends with cities where the best candidates run out.

**Needs**: [Race Conditions & Critical Sections](../../../low-level-design/concurrency-basics/race-conditions-critical-sections/README.md), [Bloom Filters](../../../data-structures-algorithms/probabilistic-structures/bloom-filters/README.md). **Leads to**: [Design a Proximity Service (Yelp)](../design-a-proximity-service/README.md), [Recommendation Systems](../../../machine-learning/prediction-problems/recommendation-systems/README.md), [Upserts & Conditional Writes](../../../data-storage/sql/upserts-conditional-writes/README.md), [Geographic Sharding](../../../distributed-systems/sharding-strategies/geographic-sharding/README.md).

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
    <td><code>LE-01</code></td><td>Swipe Write Rate</td><td>18,519 per second on average, and Sunday at 21:00</td></tr>
    <tr><td><code>LE-02</code></td><td>Swipe Storage Growth</td><td>1.6 B rows of 24 bytes per day, and which can be forgotten</td></tr>
    <!-- Mutual Match -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Mutual Match</h3></td>
    <td><code>MM-03</code></td><td>Concurrent Swipe Race</td><td>Two readers that both see no match yet</td></tr>
    <tr><td><code>MM-04</code></td><td>Ordered Pair Key</td><td>One row for both people, whoever comes first</td></tr>
    <tr><td><code>MM-05</code></td><td>Atomic Swipe-and-Check</td><td>One script or one conditional write that decides</td></tr>
    <tr><td><code>MM-06</code></td><td>Match Notification</td><td>Telling two people once, one of them offline</td></tr>
    <!-- Deck Building -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Deck Building</h3></td>
    <td><code>DB-07</code></td><td>Candidate Search by Cell & Filter</td><td>Distance, age and wish, in both directions</td></tr>
    <tr><td><code>DB-08</code></td><td>Seen-Profile Exclusion</td><td>12,000 IDs or a filter that sometimes lies</td></tr>
    <tr><td><code>DB-09</code></td><td>Precomputed Decks</td><td>Ready before the app opens, wrong after a move</td></tr>
    <tr><td><code>DB-10</code></td><td>Reciprocal Ranking</td><td>The chance that both say yes, not that one does</td></tr>
    <tr><td><code>DB-11</code></td><td>Attention Inequality</td><td>Keeping a few profiles from getting all the swipes</td></tr>
    <!-- Architecture -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Architecture</h3></td>
    <td><code>AR-12</code></td><td>Swipe Request Path</td><td>From thumb to match screen, with times</td></tr>
    <tr><td><code>AR-13</code></td><td>Swipe, Match & Profile Tables</td><td>Rows with real values and their keys</td></tr>
    <tr><td><code>AR-14</code></td><td>Service Diagram</td><td>Deck, swipe, match, chat, photos</td></tr>
    <tr><td><code>AR-15</code></td><td>Location Privacy</td><td>Showing 3 km without giving away a home</td></tr>
    <!-- Failures & Scale -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Failures & Scale</h3></td>
    <td><code>FS-16</code></td><td>Tinder ARP Cache Exhaustion, 2019</td><td>How their move to Kubernetes hit a kernel table limit</td></tr>
    <tr><td><code>FS-17</code></td><td>Passport & Travel</td><td>A person who is in two cities</td></tr>
    <tr><td><code>FS-18</code></td><td>Cost per Active User</td><td>Photos outweigh swipes, computed</td></tr>
    <tr><td><code>FS-19</code></td><td>Geosharding</td><td>What Tinder published about cutting the world by load</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-20</code></td><td>Code Lab</td><td>Two swipes in all orders, with and without an atomic check</td></tr>
    <tr><td><code>RF-21</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Swipe**: Who, whom, yes or no
- [L1] **Pair**: Two rows that together mean something
- [L2] **Deck**: 100 people never seen before
- [L3] **History**: 12,000 faces one person has judged
- [L4] **City**: Supply and demand, very uneven
- [L5] **Market**: People who leave because it worked

## Reference app
20 M daily users, 1.6 B swipes per day, 30 M matches per day, decks of 100 people within 50 km

## Running example
Ana and Rui, 3 km apart, who swipe right on each other 20 ms apart
