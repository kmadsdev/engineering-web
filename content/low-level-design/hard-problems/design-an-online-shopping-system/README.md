<!-- HP-05.138 | plan | M -->
# Design an Online Shopping System (Amazon)
`HP-05.138` [Low-Level Design](../../README.md) › LLD Practice Problems › Hard Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Everything in a shop may change between the click and the parcel, so an order has to freeze what was agreed. The page goes from one stock counter to a sale with 100 times the orders.

**Needs**: [State Machine Diagrams](../../uml-diagrams/state-machine-diagrams/README.md), [Unit of Work](../../application-patterns/unit-of-work/README.md). **Leads to**: [Design a Digital Wallet](../../medium-problems/design-a-digital-wallet/README.md), [Repository](../../application-patterns/repository/README.md), [Transactional Outbox](../../../distributed-systems/transaction-protocols/transactional-outbox/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Catalogue Model -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Catalogue Model</h3></td>
    <td><code>CM-01</code></td><td>Products and Variants</td><td>One shirt, 5 sizes, 4 colors and 20 things to count</td></tr>
    <tr><td><code>CM-02</code></td><td>Product Attributes</td><td>Volts for kettles and pages for books in one schema</td></tr>
    <tr><td><code>CM-03</code></td><td>Price Validity</td><td>A price with a start, an end and a currency</td></tr>
    <!-- Cart -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Cart</h3></td>
    <td><code>CA-04</code></td><td>Cart Merge</td><td>What happens when a guest with 3 items logs in</td></tr>
    <tr><td><code>CA-05</code></td><td>Price Drift</td><td>Showing the change between cart and checkout</td></tr>
    <!-- Inventory -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Inventory</h3></td>
    <td><code>IN-06</code></td><td>Stock Reservation</td><td>On hand, reserved, available, and the last blue kettle</td></tr>
    <tr><td><code>IN-07</code></td><td>Reservation Timing</td><td>At the cart, at checkout or at payment, and who is disappointed</td></tr>
    <tr><td><code>IN-08</code></td><td>Oversell Policy</td><td>When selling one too many is cheaper than saying no</td></tr>
    <tr><td><code>IN-09</code></td><td>Stock Reconciliation</td><td>What to do when the shelf disagrees with the counter</td></tr>
    <!-- Checkout -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Checkout</h3></td>
    <td><code>CH-10</code></td><td>Order Snapshot</td><td>Why the order copies name, price and address</td></tr>
    <tr><td><code>CH-11</code></td><td>Discount Engine</td><td>Order of voucher, sale and tax, worked through in cents</td></tr>
    <tr><td><code>CH-12</code></td><td>Checkout Idempotency</td><td>A second click that finds the first order</td></tr>
    <tr><td><code>CH-13</code></td><td>Payment Outcome Unknown</td><td>The order that waits for an answer</td></tr>
    <!-- Fulfilment -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Fulfilment</h3></td>
    <td><code>FU-14</code></td><td>Order State Machine</td><td>Lines, parcels and an order that is half delivered</td></tr>
    <tr><td><code>FU-15</code></td><td>Split Shipments</td><td>One order from two warehouses, and what the customer pays</td></tr>
    <tr><td><code>FU-16</code></td><td>Returns and Refunds</td><td>One of two books comes back, with its part of the voucher</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-17</code></td><td>Shop Checkout Implementation</td><td>Cart, stock, order and discounts in Java and SQL</td></tr>
    <tr><td><code>IM-18</code></td><td>Last-Item Test</td><td>100 buyers and 1 kettle</td></tr>
    <!-- Growth -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Growth</h3></td>
    <td><code>GR-19</code></td><td>Flash Sale Contention</td><td>One stock row at 5,000 orders per second, and how to split it</td></tr>
    <tr><td><code>GR-20</code></td><td>Module Boundaries</td><td>Which parts leave the codebase first</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-21</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-22</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Stock counter**: On hand, reserved and free to sell
- [L1] **Cart line**: A wish without a promise
- [L2] **Order line**: A price and a tax that never change again
- [L3] **Shipment**: Part of an order from one warehouse
- [L4] **Shop**: Carts, orders, payments and returns
- [L5] **Sale day**: 100 times the orders for one kettle

## Reference shop
200,000 products, 3 warehouses, 40 orders per minute, one PostgreSQL database

## Running example
A cart with 2 books and the last blue kettle, a 10 % voucher, and a price that changes during checkout
