<!-- AD-07.115 | plan | M -->
# Design a Recommendation Feed (TikTok)
`AD-07.115` [System Design](../../README.md) › System Design Practice Problems › Hard System Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is the loop, what is shown becomes what is learned. The page starts with one person who watches 4 s of a video and swipes and ends with a system that must spend views on unknown videos in order to stay good.

**Needs**: [Recommendation Systems](../../../machine-learning/prediction-problems/recommendation-systems/README.md), [Vector Indexes (HNSW, IVF)](../../../data-storage/index-types/vector-indexes/README.md). **Leads to**: [Feed Ranking](../../../internet-platforms/social-platforms/feed-ranking/README.md), [Feature Stores](../../../machine-learning/model-lifecycle/feature-stores/README.md), [Multi-Armed Bandits](../../../machine-learning/experimentation/multi-armed-bandits/README.md), [Model Feedback Loops](../../../machine-learning/models-in-production/model-feedback-loops/README.md), [Design a Video Platform (YouTube, Netflix)](../../medium-system-problems/design-a-video-platform/README.md).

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
    <td><code>LE-01</code></td><td>Video & Ranking Rates</td><td>231,000 videos shown per second, 14 M scored</td></tr>
    <tr><td><code>LE-02</code></td><td>Ranking Compute Budget</td><td>Microseconds per candidate, and machines per million people</td></tr>
    <!-- Recommendation Funnel -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Recommendation Funnel</h3></td>
    <td><code>RE-03</code></td><td>Candidate Sources</td><td>Similar, followed, popular, nearby and new, merged</td></tr>
    <tr><td><code>RE-04</code></td><td>Vector Retrieval</td><td>The nearest thousand of 200 M videos in 10 ms</td></tr>
    <tr><td><code>RE-05</code></td><td>Multi-Objective Ranking</td><td>Watch time, likes, shares and regret in one number</td></tr>
    <tr><td><code>RE-06</code></td><td>Reranking for Variety</td><td>Never three dance videos in a row</td></tr>
    <tr><td><code>RE-07</code></td><td>Already-Seen Filter</td><td>70,000 videos per person and year that mustn't return</td></tr>
    <!-- Learning Loop -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Learning Loop</h3></td>
    <td><code>LL-08</code></td><td>Watch Events as Labels</td><td>What a swipe at 4 s means for a video of 9 or 60</td></tr>
    <tr><td><code>LL-09</code></td><td>Online Training</td><td>From a swipe to a changed model in minutes, as ByteDance published</td></tr>
    <tr><td><code>LL-10</code></td><td>Features at Request Time</td><td>The last 20 swipes, readable within 5 ms</td></tr>
    <tr><td><code>LL-11</code></td><td>Cold Start for New Videos</td><td>Views spent on the unknown</td></tr>
    <tr><td><code>LL-12</code></td><td>Popularity Feedback Loop</td><td>How a small lead becomes everything</td></tr>
    <!-- Architecture -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Architecture</h3></td>
    <td><code>AR-13</code></td><td>Feed Request Path</td><td>From swipe to the next 8, with times</td></tr>
    <tr><td><code>AR-14</code></td><td>Client Prefetch & Abandoned Videos</td><td>Playing at once, and paying for unseen bytes</td></tr>
    <tr><td><code>AR-15</code></td><td>Event, Feature & Candidate Records</td><td>Rows with real values</td></tr>
    <tr><td><code>AR-16</code></td><td>Recommendation Diagram</td><td>Serving path, event path, training path</td></tr>
    <tr><td><code>AR-17</code></td><td>Fallback Feeds</td><td>What to show when the ranker is late</td></tr>
    <!-- Failures & Scale -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Failures & Scale</h3></td>
    <td><code>FS-18</code></td><td>Facebook Feed Ranking Bug, 2022</td><td>Bad posts pushed up instead of down for months, as reported</td></tr>
    <tr><td><code>FS-19</code></td><td>Experiment Interference</td><td>Two tests that change the same loop</td></tr>
    <tr><td><code>FS-20</code></td><td>Cost per Feed Hour</td><td>Ranking against traffic, computed</td></tr>
    <tr><td><code>FS-21</code></td><td>Billion-User Embedding Tables</td><td>Terabytes of vectors split over machines</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-22</code></td><td>Code Lab</td><td>A small two-stage recommender with a feedback loop</td></tr>
    <tr><td><code>RF-23</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Swipe**: 4.1 s watched of 15, a strong opinion
- [L1] **Vector**: A person or a video as a few hundred numbers
- [L2] **Request**: 200 M to 500 to 8
- [L3] **Hour**: What the model learns from today
- [L4] **New video**: 300 views to prove itself
- [L5] **Loop**: Shown because liked, liked because shown

## Reference feed
100 M daily users, 200 videos each per day, 200 M candidates, 8 per request, 500 ranked, 200 ms

## Running example
A video about sourdough by a new account, from 0 views to 4 million, and one viewer who never bakes
