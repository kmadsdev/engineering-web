<!-- AD-07.118 | plan | M -->
# Design a Trending Topics Service
`AD-07.118` [System Design](../../README.md) › System Design Practice Problems › Hard System Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is change instead of size, a trend is a term that beats its own past. The page starts with one counter that is allowed to be too high and ends with a list that people try to buy their way into.

**Needs**: [Count-Min Sketch](../../../data-structures-algorithms/probabilistic-structures/count-min-sketch/README.md), [Windowing](../../../data-engineering/stream-processing/windowing/README.md). **Leads to**: [Top-K Elements](../../../data-structures-algorithms/coding-patterns/top-k-elements/README.md), [Outlier Detection](../../../machine-learning/unsupervised-models/outlier-detection/README.md), [Design Search Autocomplete](../../easy-system-problems/design-search-autocomplete/README.md), [HyperLogLog](../../../data-structures-algorithms/probabilistic-structures/hyperloglog/README.md), [Content Moderation](../../../internet-platforms/social-platforms/content-moderation/README.md).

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
    <td><code>LE-01</code></td><td>Term Counter Memory</td><td>40 M terms times windows times cities, exact and approximate</td></tr>
    <!-- Heavy Hitters -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Heavy Hitters</h3></td>
    <td><code>HH-02</code></td><td>Exact Counts or Sketch</td><td>Which mistakes a list of ten can live with</td></tr>
    <tr><td><code>HH-03</code></td><td>Candidate Heap beside the Sketch</td><td>Remembering names that a sketch can't tell you</td></tr>
    <tr><td><code>HH-04</code></td><td>Sliding Window Buckets</td><td>Five minutes as 30 pieces of 10 s</td></tr>
    <tr><td><code>HH-05</code></td><td>Merging Partial Counts</td><td>20 machines, one list, and a term that is eleventh everywhere</td></tr>
    <!-- Trend Scoring -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Trend Scoring</h3></td>
    <td><code>TS-06</code></td><td>Baseline per Term</td><td><code>good morning</code> at 08:00 compared with itself</td></tr>
    <tr><td><code>TS-07</code></td><td>Burst Score</td><td>Surprise as a number, worked out for two terms</td></tr>
    <tr><td><code>TS-08</code></td><td>Minimum Volume & Smoothing</td><td>Why 1 to 10 isn't a trend</td></tr>
    <tr><td><code>TS-09</code></td><td>Trend Decay</td><td>When a story leaves the list</td></tr>
    <!-- Term Quality -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Term Quality</h3></td>
    <td><code>TQ-10</code></td><td>Term Extraction & Grouping</td><td>Five spellings of one event</td></tr>
    <tr><td><code>TQ-11</code></td><td>Distinct Authors</td><td>People instead of posts</td></tr>
    <tr><td><code>TQ-12</code></td><td>Trend Manipulation</td><td>Ephemeral astroturfing, as researchers measured it on Twitter</td></tr>
    <tr><td><code>TQ-13</code></td><td>Blocked Terms & Human Review</td><td>What a public list mustn't show</td></tr>
    <!-- Architecture -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Architecture</h3></td>
    <td><code>AR-14</code></td><td>Mention Processing Path</td><td>From post to list in 60 s, with times</td></tr>
    <tr><td><code>AR-15</code></td><td>Trend API & Window Records</td><td>Rows with real values, one call for everyone</td></tr>
    <tr><td><code>AR-16</code></td><td>Trend Pipeline Diagram</td><td>Extract, count, score, review, publish</td></tr>
    <!-- Failures & Scale -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Failures & Scale</h3></td>
    <td><code>FS-17</code></td><td>Replay after a Pipeline Stop</td><td>An hour of old mentions that looks like a burst</td></tr>
    <tr><td><code>FS-18</code></td><td>Empty Baseline on New Year's Eve</td><td>Everything is unusual at once</td></tr>
    <tr><td><code>FS-19</code></td><td>Cost per City List</td><td>Why cities multiply and terms don't</td></tr>
    <tr><td><code>FS-20</code></td><td>Global & Personal Trends</td><td>What changes with 100 times the events and a list per person</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-21</code></td><td>Code Lab</td><td>Burst detection on a synthetic stream with an attack</td></tr>
    <tr><td><code>RF-22</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Mention**: A term, a place, a second
- [L1] **Sketch**: Counters that may only be too high
- [L2] **Window**: The last five minutes, sliding
- [L3] **Baseline**: What is normal for this term at this hour
- [L4] **City**: A list of ten
- [L5] **Campaign**: 5,000 accounts with one goal

## Reference service
Praça, 500 M events per day, 5,787/s on average, 40 M distinct terms, 10 trends per city, 60 s fresh

## Running example
The word `earthquake`, from 3 mentions per hour to 9,000 in four minutes
