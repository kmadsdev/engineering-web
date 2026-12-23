<!-- AD-07.126 | plan | M -->
# Design a Multi-Tenant Store Platform (Shopify)
`AD-07.126` [System Design](../../README.md) › System Design Practice Problems › Infrastructure & Platform Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is a tenant as the unit of everything, storage, failure, movement and price. The page starts with one `shop_id` in front of every row and ends on Black Friday, when the platform's peak is the sum of everyone's peaks.

**Needs**: [Tenant Isolation (Silo, Pool, Bridge)](../../multi-tenancy/tenant-isolation/README.md), [Tenant Routing](../../multi-tenancy/tenant-routing/README.md). **Leads to**: [Noisy Neighbors](../../multi-tenancy/noisy-neighbors/README.md), [Design a Flash Sale](../../medium-system-problems/design-a-flash-sale/README.md), [App Marketplaces for Stores](../../../internet-platforms/online-stores/app-marketplaces-for-stores/README.md), [Cell-Based Architecture](../../distributed-styles/cell-based-architecture/README.md), [Product Catalogs & Variants](../../../internet-platforms/online-stores/product-catalogs-variants/README.md).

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
    <td><code>LE-01</code></td><td>Orders per Pod</td><td>23 per second over all shops, and what one drop adds</td></tr>
    <tr><td><code>LE-02</code></td><td>Shop Size Skew</td><td>The median shop against the top 0.1 %</td></tr>
    <!-- Tenant Layout -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Tenant Layout</h3></td>
    <td><code>TL-03</code></td><td>Shop-Keyed Schema</td><td>Tables with real rows, and an index that begins with the shop</td></tr>
    <tr><td><code>TL-04</code></td><td>Pod Contents</td><td>What each pod owns, and what all share</td></tr>
    <tr><td><code>TL-05</code></td><td>Domain-to-Pod Routing</td><td>From <code>kicks.example</code> to a database, in microseconds</td></tr>
    <tr><td><code>TL-06</code></td><td>Shop Migration between Pods</td><td>Copy, follow, lock for seconds, switch</td></tr>
    <tr><td><code>TL-07</code></td><td>Pod Balancing</td><td>Which shop to move, before it hurts</td></tr>
    <!-- Storefront -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Storefront</h3></td>
    <td><code>ST-08</code></td><td>Storefront Request Path</td><td>A product page and a checkout, with times</td></tr>
    <tr><td><code>ST-09</code></td><td>Merchant Theme Execution</td><td>Strangers' templates on your machines, with limits</td></tr>
    <tr><td><code>ST-10</code></td><td>Storefront Cache per Shop</td><td>90 % from memory, and a price change</td></tr>
    <tr><td><code>ST-11</code></td><td>Merchant Domains & Certificates</td><td>500,000 names that expire every few weeks</td></tr>
    <!-- Peak Protection -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Peak Protection</h3></td>
    <td><code>PP-12</code></td><td>Drop Isolation</td><td>One shop's million visitors, and its 4,999 neighbors</td></tr>
    <tr><td><code>PP-13</code></td><td>Checkout Throttle</td><td>A waiting page that keeps the carts</td></tr>
    <tr><td><code>PP-14</code></td><td>Oversell Policy per Shop</td><td>Whose choice it is to sell what isn't there</td></tr>
    <!-- Extensions & Data -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Extensions & Data</h3></td>
    <td><code>ED-15</code></td><td>App Platform Limits</td><td>12,000 integrations that call for 500,000 shops</td></tr>
    <tr><td><code>ED-16</code></td><td>Cross-Shop Queries</td><td>"Orders of all shops" without touching 100 databases</td></tr>
    <tr><td><code>ED-17</code></td><td>Shop Data Export & Deletion</td><td>Leaving with everything, and being forgotten</td></tr>
    <!-- Architecture -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Architecture</h3></td>
    <td><code>AR-18</code></td><td>Store Platform API</td><td>Four calls with a shop in each</td></tr>
    <tr><td><code>AR-19</code></td><td>Store Platform Diagram</td><td>Edge, router, pods, shared services</td></tr>
    <!-- Failures & Scale -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Failures & Scale</h3></td>
    <td><code>FS-20</code></td><td>Pod Failover</td><td>5,000 shops that move to another region in a minute</td></tr>
    <tr><td><code>FS-21</code></td><td>Shopify Cyber Monday Login Outage, 2025</td><td>Shops that sold while their owners couldn't get in</td></tr>
    <tr><td><code>FS-22</code></td><td>Cost per Shop</td><td>What a sleeping shop costs, and what a large one brings</td></tr>
    <tr><td><code>FS-23</code></td><td>Black Friday Load Tests</td><td>What Shopify published about rehearsing for months</td></tr>
    <tr><td><code>FS-24</code></td><td>Fifty-Million-Shop Platform</td><td>Pods by the thousand, and what stops being shared</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-25</code></td><td>Code Lab</td><td>Place skewed shops into pods, then move the worst one</td></tr>
    <tr><td><code>RF-26</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Row**: `shop_id` first in every key
- [L1] **Shop**: A domain, a theme, a stock, an owner
- [L2] **Pod**: 5,000 shops with their own database and cache
- [L3] **Drop**: A shop that becomes the largest on the platform
- [L4] **Move**: A shop that changes pods and never closes
- [L5] **Season**: Everybody's best day at the same time

## Reference platform
Orchard with 500,000 shops in 100 pods, 5,000 per pod, 2 M orders on a normal day = 23/s, 10 times more on Black Friday, 12,000 integrations

## Running example
The shop `kicks.example`, 40 orders per day, and 90,000 in the ten minutes after a drop
