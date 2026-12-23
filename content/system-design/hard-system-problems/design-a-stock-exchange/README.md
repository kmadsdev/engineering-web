<!-- AD-07.109 | plan | L -->
# Design a Stock Exchange
`AD-07.109` [System Design](../../README.md) › System Design Practice Problems › Hard System Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is determinism, one ordered input and one thread, so that every copy reaches the same state. The page starts with one order that waits behind another at the same price and ends with a market that must be able to replay its day to a judge.

**Needs**: [State Machine Replication](../../../distributed-systems/consensus/state-machine-replication/README.md), [Ring Buffers](../../../data-structures-algorithms/linear-structures/ring-buffers/README.md). **Leads to**: [Deterministic Simulation Testing](../../../distributed-systems/proving-a-design/deterministic-simulation-testing/README.md), [Kernel Bypass (DPDK, XDP)](../../../networking/high-performance-servers/kernel-bypass/README.md), [Unicast, Multicast & Anycast](../../../networking/ip-addressing/unicast-multicast-anycast/README.md), [Design a Stock Brokerage System](../../../low-level-design/hard-problems/design-a-stock-brokerage-system/README.md), [Event Sourcing](../../event-patterns/event-sourcing/README.md).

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
    <td><code>LE-01</code></td><td>Message Rate & Bursts</td><td>1 M per second at 09:30:00, a trickle at noon</td></tr>
    <tr><td><code>LE-02</code></td><td>Latency Budget in Nanoseconds</td><td>Wire, switch, gateway, sequencer, match, wire</td></tr>
    <tr><td><code>LE-03</code></td><td>Journal Volume per Day</td><td>48 bytes times billions, kept for years</td></tr>
    <!-- Order Book -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Order Book</h3></td>
    <td><code>OB-04</code></td><td>Price-Time Priority</td><td>Who is served first, on a real book</td></tr>
    <tr><td><code>OB-05</code></td><td>Order Book Data Structure</td><td>Levels, queues and an index by order number</td></tr>
    <tr><td><code>OB-06</code></td><td>Matching Algorithm</td><td>One buy order against two sellers, step by step</td></tr>
    <tr><td><code>OB-07</code></td><td>Order Types</td><td>Market, limit, immediate, hidden, and what each asks of the engine</td></tr>
    <tr><td><code>OB-08</code></td><td>Opening & Closing Auction</td><td>One price for everybody who came overnight</td></tr>
    <!-- Sequencer & Engine -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Sequencer & Engine</h3></td>
    <td><code>SE-09</code></td><td>Input Sequencer</td><td>One number per message, and fairness defined by it</td></tr>
    <tr><td><code>SE-10</code></td><td>Single-Threaded Engine</td><td>Why one core beats sixteen with locks</td></tr>
    <tr><td><code>SE-11</code></td><td>Deterministic Execution</td><td>No clock, no random, no map order inside the engine</td></tr>
    <tr><td><code>SE-12</code></td><td>Memory & Garbage Avoidance</td><td>Objects made before 09:30 and used all day</td></tr>
    <tr><td><code>SE-13</code></td><td>Engine Partitioning by Symbol</td><td>8,000 books on 20 threads, and orders that need two</td></tr>
    <!-- Gateways & Feeds -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Gateways & Feeds</h3></td>
    <td><code>GF-14</code></td><td>Pre-Trade Risk Checks</td><td>Refusing an order for a billion within a microsecond</td></tr>
    <tr><td><code>GF-15</code></td><td>Market Data Feed</td><td>Every change to everyone at once by multicast, and lost packets</td></tr>
    <tr><td><code>GF-16</code></td><td>Order Entry Protocol</td><td>Session, heartbeat, and orders canceled when a line drops</td></tr>
    <tr><td><code>GF-17</code></td><td>Cable Length & Fairness</td><td>Equal fiber for all, and a coil of 38 miles at IEX</td></tr>
    <!-- Survival -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Survival</h3></td>
    <td><code>SU-18</code></td><td>Journal & Replay</td><td>From an empty engine to 14:07:33 in a minute</td></tr>
    <tr><td><code>SU-19</code></td><td>Hot Standby by Replicated Input</td><td>Two engines, one input, identical outputs</td></tr>
    <tr><td><code>SU-20</code></td><td>Failover without Lost Trades</td><td>What was promised and not yet written</td></tr>
    <tr><td><code>SU-21</code></td><td>Trading Halts</td><td>Stopping on purpose, and starting again in order</td></tr>
    <!-- Architecture -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Architecture</h3></td>
    <td><code>AR-22</code></td><td>Order Request Path</td><td>One order through every box, in nanoseconds</td></tr>
    <tr><td><code>AR-23</code></td><td>Order, Trade & Execution Messages</td><td>Bytes and fields with real values</td></tr>
    <tr><td><code>AR-24</code></td><td>Exchange Diagram</td><td>Gateways, sequencer, engines, feed, clearing</td></tr>
    <!-- Failures & Scale -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Failures & Scale</h3></td>
    <td><code>FS-25</code></td><td>Nasdaq & the Facebook IPO, 2012</td><td>A loop in the opening auction that never caught up</td></tr>
    <tr><td><code>FS-26</code></td><td>Tokyo Stock Exchange Halt, 2020</td><td>A memory fault, a failover that was switched off, a day without a market</td></tr>
    <tr><td><code>FS-27</code></td><td>Cost per Million Orders</td><td>Few machines, expensive cables</td></tr>
    <tr><td><code>FS-28</code></td><td>Exchange in a Public Cloud</td><td>What changes when nobody controls the cable</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-29</code></td><td>Formulas</td><td>Engine capacity, queueing at the open and replay time</td></tr>
    <tr><td><code>RF-30</code></td><td>Code Lab</td><td>A matching engine that gives the same output twice</td></tr>
    <tr><td><code>RF-31</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-32</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Order**: Side, price, quantity, 48 bytes
- [L1] **Price level**: A queue, first come first served
- [L2] **Book**: Two sorted sides of one symbol
- [L3] **Sequence number**: The only truth about who was first
- [L4] **Thread**: 500 ns per order, no lock, no wait
- [L5] **Site**: Engines, copies, risk checks, feeds
- [L6] **Market**: Everyone sees the same, at the same time
- [L7] **Court**: The day, played again

## Reference exchange
8,000 symbols, 1 M messages/s at peak, 500 ns per order in the engine, 2 sites, open from 09:30 to 16:00

## Running example
A buy order for 100 shares at 10.02, number 48,112,907 of the day, which meets two sellers
