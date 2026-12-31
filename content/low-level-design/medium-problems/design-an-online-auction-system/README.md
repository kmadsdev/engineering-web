<!-- HP-05.122 | plan | M -->
# Design an Online Auction System
`HP-05.122` [Low-Level Design](../../README.md) › LLD Practice Problems › Medium Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

An auction is one number that only rises, and a deadline that everybody attacks. The page goes from one conditional update to a million people watching the same item.

**Needs**: [Compare-and-Swap (CAS)](../../synchronization-primitives/compare-and-swap/README.md), [State Machine Diagrams](../../uml-diagrams/state-machine-diagrams/README.md). **Leads to**: [Design a Stock Brokerage System](../../hard-problems/design-a-stock-brokerage-system/README.md), [Design a Ticket Booking System (Movies, Concerts)](../../hard-problems/design-a-ticket-booking-system/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Auction Closing -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Auction Closing</h3></td>
    <td><code>AC-01</code></td><td>Last-Second Bids</td><td>Arrival, order and the moment of closing</td></tr>
    <tr><td><code>AC-02</code></td><td>Bid-Close Race</td><td>One lock or one conditional write that decides both</td></tr>
    <tr><td><code>AC-03</code></td><td>Bid Sniping</td><td>Why people wait, and what an extension of 2 minutes changes</td></tr>
    <!-- Bidding Rules -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Bidding Rules</h3></td>
    <td><code>BR-04</code></td><td>Proxy Bidding</td><td>How the proxy raises 50 to 81, step by step</td></tr>
    <tr><td><code>BR-05</code></td><td>Tied Maximum Bids</td><td>Ties and the price</td></tr>
    <tr><td><code>BR-06</code></td><td>Reserve Price</td><td>A secret that the page must not leak</td></tr>
    <tr><td><code>BR-07</code></td><td>Bid Retraction</td><td>When it's allowed, and what the price does then</td></tr>
    <tr><td><code>BR-08</code></td><td>Second-Price Auctions</td><td>Why it makes honest bidding the best choice</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-09</code></td><td>Auction in Java & SQL</td><td>Bids, proxy and closing with a clock you control</td></tr>
    <tr><td><code>IM-10</code></td><td>Concurrent Bidding Test</td><td>A test for one winner and a rising price</td></tr>
    <!-- Operations -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Operations</h3></td>
    <td><code>OP-11</code></td><td>Scheduled Closing</td><td>A queue by end time, and what happens after a restart</td></tr>
    <tr><td><code>OP-12</code></td><td>Non-Paying Winners</td><td>Second chance and its rules</td></tr>
    <tr><td><code>OP-13</code></td><td>Shill Bidding</td><td>Patterns that give shills away</td></tr>
    <tr><td><code>OP-14</code></td><td>Price Fan-Out</td><td>Reading 100,000 times for each bid</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-15</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-16</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Price**: One number that never falls
- [L1] **Bid**: A maximum, a time and a bidder
- [L2] **Auction**: Open, extended, closed, paid
- [L3] **Clock**: The server's, and nobody else's
- [L4] **Site**: One famous item and a million quiet ones

## Reference auction
A camera that starts at 50.00 euros, steps of 1.00, 3 bidders with maxima of 80, 95 and 95

## Running example
Two maximum bids of 95.00 arrive in the last 200 ms
