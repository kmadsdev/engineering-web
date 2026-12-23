<!-- AD-07.27 | plan | L -->
# Microservices
`AD-07.27` [System Design](../../README.md) › Architecture Styles › Distributed Styles

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Microservices solve a problem of people and pay for it with a problem of machines. The page starts with one function call that becomes a network call, 250,000 times slower, and ends with a company of 40 teams that deploy 200 times a day, or with one of 8 people that shouldn't have started.

**Needs**: [Modular Monolith](../../single-deployment-styles/modular-monolith/README.md), [Fallacies of Distributed Computing](../../../distributed-systems/fundamental-limits/fallacies-of-distributed-computing/README.md). **Leads to**: [Service Decomposition](../../microservice-patterns/service-decomposition/README.md), [Database per Service](../../microservice-patterns/database-per-service/README.md), [Distributed Monolith](../../microservice-patterns/distributed-monolith/README.md), [Cell-Based Architecture](../cell-based-architecture/README.md), [Platform as a Product](../../../devops-platform/internal-platforms/platform-as-a-product/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Network Boundary -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Network Boundary</h3></td>
    <td><code>NB-01</code></td><td>Cost of a Network Call</td><td>What serialization, kernel, network and queue add</td></tr>
    <tr><td><code>NB-02</code></td><td>Unknown Outcome</td><td>Yes, no, and silence</td></tr>
    <tr><td><code>NB-03</code></td><td>Call Chain Latency & Availability</td><td>Latency added up and availability multiplied</td></tr>
    <!-- Service Definition -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Service Definition</h3></td>
    <td><code>SD-04</code></td><td>Service Ownership</td><td>The four things that must move together</td></tr>
    <tr><td><code>SD-05</code></td><td>Service Size</td><td>Lines of code against the number of reasons to change</td></tr>
    <tr><td><code>SD-06</code></td><td>Independent Deployability</td><td>The one property that everything else serves</td></tr>
    <!-- Gains -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Gains</h3></td>
    <td><code>GA-07</code></td><td>Parallel Delivery</td><td>40 engineers, one pipeline against twelve</td></tr>
    <tr><td><code>GA-08</code></td><td>Independent Scaling</td><td>Memory for search, cores for images, care for payments</td></tr>
    <tr><td><code>GA-09</code></td><td>Fault Isolation</td><td>What still works when recommendations are down</td></tr>
    <tr><td><code>GA-10</code></td><td>Conway's Law</td><td>Teams shape systems, systems shape teams</td></tr>
    <!-- Costs -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Costs</h3></td>
    <td><code>CO-11</code></td><td>Platform Overhead</td><td>Pipelines, discovery, tracing, secrets, and the people who run them</td></tr>
    <tr><td><code>CO-12</code></td><td>Serialization Overhead</td><td>Cores spent on encoding and decoding instead of on orders</td></tr>
    <tr><td><code>CO-13</code></td><td>Cross-Service Queries</td><td>Sales by category, across four databases</td></tr>
    <tr><td><code>CO-14</code></td><td>Cross-Service Changes</td><td>When a feature doesn't respect the walls</td></tr>
    <tr><td><code>CO-15</code></td><td>Contract & Integration Testing</td><td>Contracts, fakes, and the environment that never works</td></tr>
    <!-- Operation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Operation</h3></td>
    <td><code>OP-16</code></td><td>Cross-Service Debugging</td><td>Which trace, log and metric a night shift needs</td></tr>
    <tr><td><code>OP-17</code></td><td>Version Skew</td><td>Old and new alive for an hour, or for a year</td></tr>
    <tr><td><code>OP-18</code></td><td>Service Retirement</td><td>Owners who left and services that nobody dares to stop</td></tr>
    <!-- Decisions -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Decisions</h3></td>
    <td><code>DE-19</code></td><td>Small Teams</td><td>The arithmetic that says no</td></tr>
    <tr><td><code>DE-20</code></td><td>Adoption Signals</td><td>Measured waiting, not discomfort</td></tr>
    <tr><td><code>DE-21</code></td><td>Amazon, Netflix & Uber</td><td>Including the parts they took back</td></tr>
    <tr><td><code>DE-22</code></td><td>Segment & Prime Video Reversals</td><td>Segment and Prime Video's monitoring, and what was really wrong</td></tr>
    <tr><td><code>DE-23</code></td><td>Lockstep Library Upgrade</td><td>How twelve independent services deployed together for three weeks</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-24</code></td><td>Formulas</td><td>Chain availability, latency and platform cost with worked numbers</td></tr>
    <tr><td><code>RF-25</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-26</code></td><td>Timeline</td><td>From service orientation to today</td></tr>
    <tr><td><code>RF-27</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Call**: 2 ns becomes 500 µs and can fail halfway
- [L1] **Service**: A program, its data, its alarm, its owner
- [L2] **Order**: Seven services that must agree in the end
- [L3] **Team**: Two pizzas, two services, one pager
- [L4] **Platform**: What twelve services need and one didn't
- [L5] **Deploy**: On Tuesday, without asking anyone
- [L6] **Company**: An organization chart made of processes

## Reference shop
Maré, 12 services, 40 engineers in 6 teams, 1 M orders/day, 2,800/min at peak, PostgreSQL 17

## Running example
One order through 7 of the 12 services, with every hop, copy and owner written down
