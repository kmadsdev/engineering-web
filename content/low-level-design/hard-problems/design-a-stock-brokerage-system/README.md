<!-- HP-05.139 | plan | L -->
# Design a Stock Brokerage System
`HP-05.139` [Low-Level Design](../../README.md) › LLD Practice Problems › Hard Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A brokerage has two hearts, a book that matches prices and a ledger that must be right to the cent. The page goes from one price level in memory to a morning on which every client trades at once.

**Needs**: [Design a Digital Wallet](../../medium-problems/design-a-digital-wallet/README.md), [Heaps & Priority Queues](../../../data-structures-algorithms/trees/heaps-priority-queues/README.md). **Leads to**: [Lock-Free Data Structures](../../synchronization-primitives/lock-free-data-structures/README.md), [Thread Confinement](../../concurrency-patterns/thread-confinement/README.md), [Event Sourcing](../../../system-design/event-patterns/event-sourcing/README.md), [Design an Online Auction System](../../medium-problems/design-an-online-auction-system/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Order Book -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Order Book</h3></td>
    <td><code>OB-01</code></td><td>Price-Time Priority</td><td>Who trades first at the same price</td></tr>
    <tr><td><code>OB-02</code></td><td>Price Levels</td><td>A sorted map of queues, or an array of ticks</td></tr>
    <tr><td><code>OB-03</code></td><td>Matching Algorithm</td><td>300 at 10.05 against two levels, trade by trade</td></tr>
    <tr><td><code>OB-04</code></td><td>Order Cancellation</td><td>Constant-time removal from the middle of a queue</td></tr>
    <tr><td><code>OB-05</code></td><td>Integer Prices</td><td>Why 10.05 is stored as 1005</td></tr>
    <!-- Order Types -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Order Types</h3></td>
    <td><code>OT-06</code></td><td>Market Orders</td><td>What happens when the book is empty</td></tr>
    <tr><td><code>OT-07</code></td><td>Limit Orders</td><td>The rest that stays in the book</td></tr>
    <tr><td><code>OT-08</code></td><td>Stop Orders</td><td>Orders that wait outside the book for a price</td></tr>
    <tr><td><code>OT-09</code></td><td>Time in Force</td><td>Day, IOC and FOK as rules about the rest</td></tr>
    <tr><td><code>OT-10</code></td><td>Self-Trade Prevention</td><td>A client who meets himself</td></tr>
    <!-- Matching Engine Design -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Matching Engine Design</h3></td>
    <td><code>ME-11</code></td><td>Single-Writer Loop</td><td>Why one thread per book beats eight with a lock</td></tr>
    <tr><td><code>ME-12</code></td><td>Sequenced Input</td><td>One numbered log that every replica can replay</td></tr>
    <tr><td><code>ME-13</code></td><td>Deterministic Replay</td><td>What must never be read inside the engine</td></tr>
    <tr><td><code>ME-14</code></td><td>Latency Budget</td><td>Microseconds per step, measured in the solution</td></tr>
    <!-- Client Accounts -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Client Accounts</h3></td>
    <td><code>CA-15</code></td><td>Buying Power</td><td>Blocking 3,015.00 before the order leaves</td></tr>
    <tr><td><code>CA-16</code></td><td>Partial Fills</td><td>Releasing the 3.50 that was blocked and not spent</td></tr>
    <tr><td><code>CA-17</code></td><td>Positions and Average Cost</td><td>What a client owns and what it cost, worked through</td></tr>
    <tr><td><code>CA-18</code></td><td>Double-Entry Postings</td><td>Four entries for one trade</td></tr>
    <tr><td><code>CA-19</code></td><td>Fee Calculation</td><td>Rounding that must be the same every time</td></tr>
    <!-- Order Life Cycle -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Order Life Cycle</h3></td>
    <td><code>OL-20</code></td><td>Order State Machine</td><td>New, partly filled, filled, canceled, rejected</td></tr>
    <tr><td><code>OL-21</code></td><td>Cancel-Fill Race</td><td>Two messages that cross on the way</td></tr>
    <tr><td><code>OL-22</code></td><td>Client Order Identifiers</td><td>How a repeat after a timeout doesn't buy twice</td></tr>
    <tr><td><code>OL-23</code></td><td>FIX Messages</td><td>One order as real tags and values</td></tr>
    <!-- Outside World -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Outside World</h3></td>
    <td><code>OW-24</code></td><td>Market Data Fan-Out</td><td>Dropping old prices, never old trades</td></tr>
    <tr><td><code>OW-25</code></td><td>Settlement Cycle</td><td>Owning shares today that arrive tomorrow</td></tr>
    <tr><td><code>OW-26</code></td><td>Corporate Actions</td><td>A split that multiplies every position and order</td></tr>
    <tr><td><code>OW-27</code></td><td>Trading Halts</td><td>What each part does when a market stops</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-28</code></td><td>Order Matching Engine Implementation</td><td>Book, engine and accounts in Java and Python</td></tr>
    <tr><td><code>IM-29</code></td><td>Invariant Tests</td><td>A million random orders, no crossed book, no lost share</td></tr>
    <tr><td><code>IM-30</code></td><td>Throughput Measurement</td><td>Orders per second on one core</td></tr>
    <!-- Incidents -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Incidents</h3></td>
    <td><code>IN-31</code></td><td>Knight Capital 2012</td><td>Old code, one missed server and 45 minutes</td></tr>
    <tr><td><code>IN-32</code></td><td>Meme-Stock Halt 2021</td><td>Why a broker ran out of collateral and not of servers</td></tr>
    <!-- Scale -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Scale</h3></td>
    <td><code>SC-33</code></td><td>Symbol Partitioning</td><td>One busy symbol, 2,999 quiet ones</td></tr>
    <tr><td><code>SC-34</code></td><td>Market Open Load</td><td>The first minute as the size of the system</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-35</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-36</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Tick**: The smallest step of a price, as an integer
- [L1] **Order**: A side, a quantity, a limit and a rest
- [L2] **Price level**: Orders in the order they came
- [L3] **Book**: Two sorted sides and a gap between them
- [L4] **Account**: Cash, shares and what is blocked
- [L5] **Broker**: Thousands of books and one ledger
- [L6] **Market**: Exchanges, clearing and settlement

## Reference broker
200,000 clients, 3,000 symbols, and one order book ACME with ticks of 0.01

## Running example
Buy 300 ACME at 10.05 meets sell orders of 100 at 10.03 and 150 at 10.04
