<!-- AD-07.105 | plan | M -->
# Design a Home Rental Marketplace (Airbnb)
`AD-07.105` [System Design](../../README.md) › System Design Practice Problems › Medium System Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is a range of dates as the thing that is sold, searched loosely and booked strictly. The page starts with one home on one night and ends with a marketplace that holds money for months between two strangers.

**Needs**: [Geospatial Indexes (Geohash, R-Tree, H3)](../../../data-storage/index-types/geospatial-indexes/README.md), [Isolation Levels](../../../data-storage/isolation-locking/isolation-levels/README.md). **Leads to**: [Marketplace Payouts](../../../internet-platforms/money-movement/marketplace-payouts/README.md), [Inventory Reservations](../../../internet-platforms/online-stores/inventory-reservations/README.md), [Payment State Machines](../../../internet-platforms/money-movement/payment-state-machines/README.md), [Design a Hotel Management System](../../../low-level-design/medium-problems/design-a-hotel-management-system/README.md), [Merge Intervals](../../../data-structures-algorithms/coding-patterns/merge-intervals/README.md).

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
    <td><code>LE-01</code></td><td>Inventory Size</td><td>7 M homes times 365 nights is 2.56 B</td></tr>
    <tr><td><code>LE-02</code></td><td>Search-to-Booking Ratio</td><td>23 bookings against 20,000 searches per second</td></tr>
    <!-- Availability Model -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Availability Model</h3></td>
    <td><code>AM-03</code></td><td>Night Rows, Ranges or Bitmaps</td><td>One year of a home in rows, intervals, or 46 bytes</td></tr>
    <tr><td><code>AM-04</code></td><td>Exclusion Constraints</td><td>How PostgreSQL refuses two overlapping ranges by itself</td></tr>
    <tr><td><code>AM-05</code></td><td>Minimum Stay & Gap Nights</td><td>Rules that make a free night unbookable</td></tr>
    <tr><td><code>AM-06</code></td><td>Price per Night</td><td>365 prices per home, and a total for a range</td></tr>
    <!-- Search -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Search</h3></td>
    <td><code>SE-07</code></td><td>Geo & Date Filtering</td><td>Which filter goes first when both are weak</td></tr>
    <tr><td><code>SE-08</code></td><td>Stale Availability in Results</td><td>How often a result is already gone, and when to check again</td></tr>
    <tr><td><code>SE-09</code></td><td>Ranking for Two Sides</td><td>A guest who wants it and a host who'll say yes</td></tr>
    <tr><td><code>SE-10</code></td><td>Map Viewport Queries</td><td>Moving the map as a new search every 200 ms</td></tr>
    <!-- Booking -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Booking</h3></td>
    <td><code>BO-11</code></td><td>Double-Booking Race</td><td>Two families, one flat, 300 ms apart</td></tr>
    <tr><td><code>BO-12</code></td><td>Hold, Pay, Confirm</td><td>A night that is nobody's for ten minutes</td></tr>
    <tr><td><code>BO-13</code></td><td>Payment Escrow & Payouts</td><td>Money held until the day after arrival</td></tr>
    <tr><td><code>BO-14</code></td><td>Calendar Sync with Other Sites</td><td>The same flat sold elsewhere an hour ago</td></tr>
    <!-- Architecture -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Architecture</h3></td>
    <td><code>AR-15</code></td><td>Home, Night & Booking Tables</td><td>Rows with real values, and three calls</td></tr>
    <tr><td><code>AR-16</code></td><td>Booking Request Path</td><td>From search to confirmation, with times</td></tr>
    <tr><td><code>AR-17</code></td><td>Marketplace Diagram</td><td>Search index, booking core, payments, messages</td></tr>
    <!-- Failures & Scale -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Failures & Scale</h3></td>
    <td><code>FS-18</code></td><td>Airbnb Duplicate Payment Prevention</td><td>What they published about retries and their library Orpheus</td></tr>
    <tr><td><code>FS-19</code></td><td>Index Lag on New Year's Eve</td><td>How sold-out homes filled the first page</td></tr>
    <tr><td><code>FS-20</code></td><td>Cost per Booking</td><td>Search is the bill, booking is the income</td></tr>
    <tr><td><code>FS-21</code></td><td>Availability Partitioning</td><td>By home or by region at 700 M homes and rooms</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-22</code></td><td>Code Lab</td><td>Overlapping bookings against an exclusion constraint</td></tr>
    <tr><td><code>RF-23</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Night**: Free, held, or sold
- [L1] **Range**: Four nights that are only useful together
- [L2] **Home**: 365 nights, a price for each
- [L3] **Search**: A place, two dates, 300 results
- [L4] **Booking**: Two people, one contract, money in between
- [L5] **Market**: Homes that exist twice on other sites

## Reference marketplace
7 M homes, 365 bookable nights each, 2 M bookings per day, 20,000 searches/s at peak

## Running example
The flat in Alfama from 12 to 16 June, wanted by two families, one of whom clicks 300 ms later
