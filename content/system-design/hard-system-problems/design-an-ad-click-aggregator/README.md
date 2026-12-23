<!-- AD-07.110 | plan | M -->
# Design an Ad Click Aggregator
`AD-07.110` [System Design](../../README.md) › System Design Practice Problems › Hard System Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is counting money, a sum that two companies will compare. The page starts with one click that the browser sends twice and ends with a number that was closed on Monday and is still right after an audit in March.

**Needs**: [Exactly-Once Processing](../../../distributed-systems/delivery-guarantees/exactly-once-processing/README.md), [Watermarks & Late Data](../../../data-engineering/stream-processing/watermarks-late-data/README.md). **Leads to**: [Ad Auctions](../../../internet-platforms/online-advertising/ad-auctions/README.md), [Budget Pacing](../../../internet-platforms/online-advertising/budget-pacing/README.md), [Attribution & Measurement](../../../internet-platforms/online-advertising/attribution-measurement/README.md), [Reconciliation](../../../apis-backend/correctness-patterns/reconciliation/README.md), [Real-Time OLAP (ClickHouse, Druid, Pinot)](../../../data-engineering/data-warehousing/real-time-olap/README.md).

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
    <td><code>LE-01</code></td><td>Click Volume & Value</td><td>200 M USD per day, so 0.1 % is 200,000 USD</td></tr>
    <tr><td><code>LE-02</code></td><td>Counter Cardinality</td><td>2 M ads times minutes times countries</td></tr>
    <!-- Exact Counting -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Exact Counting</h3></td>
    <td><code>EC-03</code></td><td>Click ID & Signed Impression</td><td>An ID made with the ad, not with the click</td></tr>
    <tr><td><code>EC-04</code></td><td>Deduplication Window</td><td>Remembering 1 B IDs per day, in bytes and hours</td></tr>
    <tr><td><code>EC-05</code></td><td>Atomic Offset & Result Commit</td><td>One crash between the sum and the position</td></tr>
    <tr><td><code>EC-06</code></td><td>Late Clicks & Closed Minutes</td><td>23:59:58 that arrives at 00:03</td></tr>
    <tr><td><code>EC-07</code></td><td>Hot Ads</td><td>One final, one advertiser, a third of the clicks on one key</td></tr>
    <!-- Stream & Batch Paths -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Stream & Batch Paths</h3></td>
    <td><code>SB-08</code></td><td>Streaming Aggregates</td><td>Per minute within seconds, for screens and budgets</td></tr>
    <tr><td><code>SB-09</code></td><td>Batch Recount</td><td>From raw events every night, and which number wins</td></tr>
    <tr><td><code>SB-10</code></td><td>Reconciliation of Both Counts</td><td>A difference of 0.02 %, and how to find which clicks it is</td></tr>
    <tr><td><code>SB-11</code></td><td>Corrections after Billing</td><td>Credits instead of changed invoices</td></tr>
    <!-- Architecture -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Architecture</h3></td>
    <td><code>AR-12</code></td><td>Click Redirect Path</td><td>Log first, then send the person on, in 50 ms</td></tr>
    <tr><td><code>AR-13</code></td><td>Raw Event & Aggregate Schemas</td><td>Rows with real values</td></tr>
    <tr><td><code>AR-14</code></td><td>Advertiser Query API</td><td>Clicks per hour for 30 days in 200 ms</td></tr>
    <tr><td><code>AR-15</code></td><td>Aggregator Diagram</td><td>Collector, log, stream, batch, store</td></tr>
    <!-- Trust -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Trust</h3></td>
    <td><code>TR-16</code></td><td>Invalid Traffic Filtering</td><td>Bots, double taps, and clicks removed later</td></tr>
    <tr><td><code>TR-17</code></td><td>Budget Overspend</td><td>Ads that run for 40 s after the money is gone</td></tr>
    <!-- Failures & Scale -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Failures & Scale</h3></td>
    <td><code>FS-18</code></td><td>Facebook Video Metrics Error, 2016</td><td>A wrong divisor and two years of numbers too high</td></tr>
    <tr><td><code>FS-19</code></td><td>Collector Outage</td><td>Clicks nobody recorded, and what the invoice says</td></tr>
    <tr><td><code>FS-20</code></td><td>Cost per Million Clicks</td><td>Storage of raw events against their value</td></tr>
    <tr><td><code>FS-21</code></td><td>Impression-Scale Aggregation</td><td>100 B views per day, and sampling that money allows</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-22</code></td><td>Code Lab</td><td>Count a stream with duplicates, late events and a crash</td></tr>
    <tr><td><code>RF-23</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Click**: An ID, an ad, a time, 200 bytes
- [L1] **Duplicate**: The same click with the same ID
- [L2] **Minute**: A sum per ad that isn't final yet
- [L3] **Day**: Closed, billed, corrected
- [L4] **Advertiser**: A budget that must stop in time
- [L5] **Market**: Two companies with two counts

## Reference network
1 B clicks per day, 11,574/s on average, 50,000/s at peak, 0.20 USD per click, 2 M active ads

## Running example
Click `c-7f3a` on ad 881, made at 23:59:58, sent twice, and arriving at 00:03
