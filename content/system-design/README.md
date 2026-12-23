# System Design
`AD-07` [Engineering Archive](../README.md)

The subjects of System Design. `plan` pages have the structure, `base` pages the facts with their sources. `deep` pages are learning paths that start from zero: a scene from real life, how it works, the deep dive, and something to build.

## Start here
The pages that most others stand on, in the order to read them: [Functional Requirements](requirements/functional-requirements/README.md) → [Back-of-the-Envelope Math](capacity-estimation/back-of-the-envelope-math/README.md) → [Latency Numbers](capacity-estimation/latency-numbers/README.md) → [Access Patterns & Read/Write Ratio](requirements/access-patterns-read-write-ratio/README.md) → [Latency vs Throughput](core-trade-offs/latency-vs-throughput/README.md) → [Synchronous vs Asynchronous Communication](core-trade-offs/synchronous-vs-asynchronous-communication/README.md) → [Bounded Contexts](domain-driven-design/bounded-contexts/README.md) → [Cache-Aside](caching-strategies/cache-aside/README.md) → [Distributed Caches (Redis, Memcached)](cache-operations/distributed-caches/README.md).

```mermaid
flowchart LR
    nAD_07_01(["✓ Functional Requirements"])
    nAD_07_06(["✓ Back-of-the-Envelope Math"])
    nAD_07_07(["✓ Latency Numbers"])
    nAD_07_04(["✓ Access Patterns #amp; Read/Write Ratio"])
    nAD_07_11(["✓ Latency vs Throughput"])
    nAD_07_13(["✓ Synchronous vs Asynchronous Communication"])
    nAD_07_40(["✓ Bounded Contexts"])
    nAD_07_73(["✓ Cache-Aside"])
    nAD_07_85(["✓ Distributed Caches (Redis, Memcached)"])
    nAD_07_01 --> nAD_07_04
    nAD_07_07 --> nAD_07_11
    nAD_07_07 --> nAD_07_13
    nAD_07_04 --> nAD_07_73
    nAD_07_73 --> nAD_07_85
```
*Figure 1: The start pages. An arrow goes from what a page needs to the pages that build on it. A check mark and a rounded box mean a finished learning path.*

## Subjects
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Subject</th>
    <th>What it answers</th>
    <th>Depth</th>
</tr></thead><tbody>
    <!-- Requirements -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Requirements</h3>
    <h8>Design Process</h8></td>
    <td nowrap><code>AD-07.01</code></td><td><a href="requirements/functional-requirements/README.md">Functional Requirements</a></td><td>Which behaviors a design must have, which it refuses, and how to prove each one was built</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-07.02</code></td><td><a href="requirements/non-functional-requirements/README.md">Non-Functional Requirements</a></td><td>Which numbers for speed, uptime, durability and cost decide the architecture, and what each extra nine costs</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-07.03</code></td><td><a href="requirements/constraints-assumptions/README.md">Constraints & Assumptions</a></td><td>What you can't change, what you only believe, and which belief to test before it becomes a wall</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.04</code></td><td><a href="requirements/access-patterns-read-write-ratio/README.md">Access Patterns & Read/Write Ratio</a></td><td>How the list of queries, their frequency and their skew choose the storage before anyone names a database</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-07.05</code></td><td><a href="requirements/core-entities-interfaces/README.md">Core Entities & Interfaces</a></td><td>Which five nouns and which six calls hold a design, before any box is drawn</td><td>plan</td></tr>
    <!-- Capacity Estimation -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Capacity Estimation</h3>
    <h8>Design Process</h8></td>
    <td nowrap><code>AD-07.06</code></td><td><a href="capacity-estimation/back-of-the-envelope-math/README.md">Back-of-the-Envelope Math</a></td><td>Whether a design needs one machine or a thousand, in five minutes and within a factor of three</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-07.07</code></td><td><a href="capacity-estimation/latency-numbers/README.md">Latency Numbers</a></td><td>What one step costs at every distance, from a register to another continent, and which step to remove</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-07.08</code></td><td><a href="capacity-estimation/average-peak-traffic/README.md">Average & Peak Traffic</a></td><td>How much larger the worst minute is than the average, and which peaks to buy, shape or refuse</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.09</code></td><td><a href="capacity-estimation/storage-bandwidth-growth/README.md">Storage & Bandwidth Growth</a></td><td>In which month the disk, the network or the bill hits the wall, and what to do before it</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.10</code></td><td><a href="capacity-estimation/cache-memory-sizing/README.md">Cache & Memory Sizing</a></td><td>How many gigabytes buy which hit ratio, and when the next gigabyte stops paying</td><td>plan</td></tr>
    <!-- Core Trade-offs -->
    <tr><td rowspan="7" align="left" valign="middle">
    <h3>Core Trade-offs</h3>
    <h8>Design Process</h8></td>
    <td nowrap><code>AD-07.11</code></td><td><a href="core-trade-offs/latency-vs-throughput/README.md">Latency vs Throughput</a></td><td>When to make one request faster, and when to make it wait so that a thousand finish sooner</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-07.12</code></td><td><a href="core-trade-offs/stateless-vs-stateful-services/README.md">Stateless vs Stateful Services</a></td><td>Where the memory of a request lives, and what that choice does to deploys, failures and speed</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-07.13</code></td><td><a href="core-trade-offs/synchronous-vs-asynchronous-communication/README.md">Synchronous vs Asynchronous Communication</a></td><td>Which work the caller must wait for, and what you owe the caller when it doesn't</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-07.14</code></td><td><a href="core-trade-offs/push-vs-pull/README.md">Push vs Pull</a></td><td>Who starts the transfer, and therefore who must know the other side's address, speed and progress</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.15</code></td><td><a href="core-trade-offs/fan-out-on-write-vs-on-read/README.md">Fan-Out on Write vs on Read</a></td><td>Whether to do the work when one person posts or when a million people look, and where the line is</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-07.16</code></td><td><a href="core-trade-offs/simplicity-vs-flexibility/README.md">Simplicity vs Flexibility</a></td><td>Which future to pay for today, and how to price an option that you may never use</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.17</code></td><td><a href="core-trade-offs/control-plane-vs-data-plane/README.md">Control Plane vs Data Plane</a></td><td>Which part of a system may be down for an hour without a customer noticing, and how to keep it that way</td><td>deep</td></tr>
    <!-- Architecture Records -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Architecture Records</h3>
    <h8>Design Process</h8></td>
    <td nowrap><code>AD-07.18</code></td><td><a href="architecture-records/c4-model/README.md">C4 Model</a></td><td>Which of four zoom levels a reader needs, so that a diagram answers a question instead of starting ten</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.19</code></td><td><a href="architecture-records/architecture-decision-records/README.md">Architecture Decision Records (ADRs)</a></td><td>How to write a decision so that a stranger in three years knows whether it's still right</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-07.20</code></td><td><a href="architecture-records/quality-attribute-scenarios/README.md">Quality Attribute Scenarios (ATAM)</a></td><td>How to test an architecture on paper, with a room full of people who want different things</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.21</code></td><td><a href="architecture-records/reference-architectures/README.md">Reference Architectures</a></td><td>How to use someone else's drawing without buying someone else's problems</td><td>plan</td></tr>
    <!-- Single-Deployment Styles -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Single-Deployment Styles</h3>
    <h8>Architecture Styles</h8></td>
    <td nowrap><code>AD-07.22</code></td><td><a href="single-deployment-styles/monolith/README.md">Monolith</a></td><td>How far one deployable program carries a company, and which real limit ends it</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-07.23</code></td><td><a href="single-deployment-styles/layered-monolith/README.md">Layered Monolith</a></td><td>What horizontal layers protect you from, and why one new field still touches six files</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.24</code></td><td><a href="single-deployment-styles/modular-monolith/README.md">Modular Monolith</a></td><td>How to get the boundaries of services without the network, and how to stop them from eroding</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-07.25</code></td><td><a href="single-deployment-styles/plug-in-architecture/README.md">Plug-In Architecture (Microkernel)</a></td><td>How strangers can add features to your program without being able to break it</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.26</code></td><td><a href="single-deployment-styles/pipes-filters/README.md">Pipes & Filters</a></td><td>When a chain of small steps with one format beats one program that does it all</td><td>plan</td></tr>
    <!-- Distributed Styles -->
    <tr><td rowspan="7" align="left" valign="middle">
    <h3>Distributed Styles</h3>
    <h8>Architecture Styles</h8></td>
    <td nowrap><code>AD-07.27</code></td><td><a href="distributed-styles/microservices/README.md">Microservices</a></td><td>What a company buys with independent deploys, what it pays per call and per team, and when the trade is good</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-07.28</code></td><td><a href="distributed-styles/serverless/README.md">Serverless</a></td><td>When paying per request beats renting machines, and at which traffic it stops</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.29</code></td><td><a href="distributed-styles/event-driven-architecture/README.md">Event-Driven Architecture</a></td><td>What changes when services announce facts instead of giving orders, and how to still know what happens</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-07.30</code></td><td><a href="distributed-styles/service-oriented-architecture/README.md">Service-Oriented Architecture (SOA)</a></td><td>What the enterprise bus promised, why logic moved into it, and what to do with one that still runs</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.31</code></td><td><a href="distributed-styles/cell-based-architecture/README.md">Cell-Based Architecture</a></td><td>How to cap an outage at 2 % of the customers, and what copying the whole system 50 times costs</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.32</code></td><td><a href="distributed-styles/space-based-architecture/README.md">Space-Based Architecture</a></td><td>How to take the database out of the request path, and what you then lose in a crash</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.33</code></td><td><a href="distributed-styles/peer-to-peer/README.md">Peer-to-Peer</a></td><td>How strangers' machines can carry a service, and who pays when they leave after four minutes</td><td>plan</td></tr>
    <!-- Code Organization Styles -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Code Organization Styles</h3>
    <h8>Architecture Styles</h8></td>
    <td nowrap><code>AD-07.34</code></td><td><a href="code-organization-styles/hexagonal-architecture/README.md">Hexagonal Architecture (Ports & Adapters)</a></td><td>How to keep business rules testable in milliseconds when databases, brokers and vendors keep changing</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.35</code></td><td><a href="code-organization-styles/clean-onion-architecture/README.md">Clean & Onion Architecture</a></td><td>What the circles add to ports and adapters, and how many of them your code really needs</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.36</code></td><td><a href="code-organization-styles/vertical-slice-architecture/README.md">Vertical Slice Architecture</a></td><td>Why code that changes together should sit together, and when copying beats sharing</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.37</code></td><td><a href="code-organization-styles/twelve-factor-app/README.md">Twelve-Factor App</a></td><td>Which twelve habits make a program easy to move, copy and kill, and which aged badly</td><td>plan</td></tr>
    <!-- Domain-Driven Design -->
    <tr><td rowspan="9" align="left" valign="middle">
    <h3>Domain-Driven Design</h3>
    <h8>Architecture Styles</h8></td>
    <td nowrap><code>AD-07.38</code></td><td><a href="domain-driven-design/ubiquitous-language/README.md">Ubiquitous Language</a></td><td>How a wrong word in a meeting becomes a wrong column, and how to make code and people say the same thing</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.39</code></td><td><a href="domain-driven-design/subdomains/README.md">Subdomains (Core, Supporting, Generic)</a></td><td>Which part of the business deserves your best engineers, and which part should be bought by Friday</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.40</code></td><td><a href="domain-driven-design/bounded-contexts/README.md">Bounded Contexts</a></td><td>Where one meaning of a word ends, and why that line is the best place for a wall in code, data and teams</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-07.41</code></td><td><a href="domain-driven-design/context-mapping/README.md">Context Mapping</a></td><td>Which side of an integration has the power, and what the weaker side should do about it</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.42</code></td><td><a href="domain-driven-design/aggregates/README.md">Aggregates</a></td><td>Which rows must change together in one transaction, and why the answer should be as few as possible</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.43</code></td><td><a href="domain-driven-design/entities-value-objects/README.md">Entities & Value Objects</a></td><td>Which things are followed through time, and which are only worth what they contain</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.44</code></td><td><a href="domain-driven-design/domain-events/README.md">Domain Events</a></td><td>Which facts of the business deserve a name, and how one aggregate tells the others without calling them</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.45</code></td><td><a href="domain-driven-design/event-storming/README.md">Event Storming</a></td><td>How twelve people and a paper wall find in one day what documents hide for months</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.46</code></td><td><a href="domain-driven-design/anti-corruption-layer/README.md">Anti-Corruption Layer</a></td><td>How to use a system with a terrible model without letting the model move in</td><td>plan</td></tr>
    <!-- Microservice Patterns -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Microservice Patterns</h3>
    <h8>Service Boundaries</h8></td>
    <td nowrap><code>AD-07.47</code></td><td><a href="microservice-patterns/service-decomposition/README.md">Service Decomposition</a></td><td>Where to cut a system in two, and how to know on paper that the cut is wrong</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-07.48</code></td><td><a href="microservice-patterns/database-per-service/README.md">Database per Service</a></td><td>How to take a shared database apart, and what replaces the join, the foreign key and the transaction</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.49</code></td><td><a href="microservice-patterns/service-discovery/README.md">Service Discovery</a></td><td>How a caller finds an address that is four minutes old, and what happens when it's already dead</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.50</code></td><td><a href="microservice-patterns/api-composition/README.md">API Composition</a></td><td>How to rebuild a join out of five calls, and at which size it can't be done any more</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.51</code></td><td><a href="microservice-patterns/sidecar-ambassador/README.md">Sidecar & Ambassador</a></td><td>When a second process next to yours beats a library, and what it costs per request and per pod</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.52</code></td><td><a href="microservice-patterns/distributed-monolith/README.md">Distributed Monolith</a></td><td>How to measure that your services are one program in disguise, and which bond to cut first</td><td>plan</td></tr>
    <!-- Event Patterns -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Event Patterns</h3>
    <h8>Service Boundaries</h8></td>
    <td nowrap><code>AD-07.53</code></td><td><a href="event-patterns/cqrs/README.md">CQRS</a></td><td>When one table can't serve both the change and the question, and what a second model costs to keep true</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.54</code></td><td><a href="event-patterns/event-sourcing/README.md">Event Sourcing</a></td><td>What you gain by storing every change instead of the last state, and what you must be ready to maintain for ten years</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.55</code></td><td><a href="event-patterns/event-notification-vs-state-transfer/README.md">Event Notification vs State Transfer</a></td><td>Whether an event should ring the bell or carry the furniture</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.56</code></td><td><a href="event-patterns/orchestration-vs-choreography/README.md">Orchestration vs Choreography</a></td><td>Who decides the next step, and where to look when order 8 412 907 has been stuck since Tuesday</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.57</code></td><td><a href="event-patterns/claim-check/README.md">Claim Check</a></td><td>How to send 80 MB through a queue that takes 256 KB, and who cleans up the cloakroom</td><td>plan</td></tr>
    <!-- Multi-Tenancy -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Multi-Tenancy</h3>
    <h8>Service Boundaries</h8></td>
    <td nowrap><code>AD-07.58</code></td><td><a href="multi-tenancy/tenant-isolation/README.md">Tenant Isolation (Silo, Pool, Bridge)</a></td><td>How close two customers may live, and which wall stops one from reading the other's rows</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.59</code></td><td><a href="multi-tenancy/noisy-neighbors/README.md">Noisy Neighbors</a></td><td>How to keep one tenant's import from slowing the other 7,999, when all of them share one queue</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.60</code></td><td><a href="multi-tenancy/tenant-routing/README.md">Tenant Routing</a></td><td>How a request finds the one database that holds its tenant, even while that tenant is moving</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.61</code></td><td><a href="multi-tenancy/per-tenant-limits-metering/README.md">Per-Tenant Limits & Metering</a></td><td>How to count what each customer uses, precisely enough for an invoice and fast enough for a limit</td><td>plan</td></tr>
    <!-- System Evolution -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>System Evolution</h3>
    <h8>Service Boundaries</h8></td>
    <td nowrap><code>AD-07.62</code></td><td><a href="system-evolution/strangler-fig/README.md">Strangler Fig</a></td><td>How to replace a system that can't be switched off, one route at a time, and how to really finish</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.63</code></td><td><a href="system-evolution/branch-by-abstraction/README.md">Branch by Abstraction</a></td><td>How to replace a part that 300 files use, without a branch that lives for three months</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.64</code></td><td><a href="system-evolution/parallel-run/README.md">Parallel Run (Shadow Traffic)</a></td><td>How to prove that new code gives the same answers as the old, on real traffic, before anyone depends on it</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.65</code></td><td><a href="system-evolution/expand-contract/README.md">Expand & Contract</a></td><td>How to rename a column or change an API while old and new code run at the same time</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.66</code></td><td><a href="system-evolution/live-data-migration/README.md">Live Data Migration (Dual Writes)</a></td><td>How to move 4 TB to another database while 2,800 orders per minute arrive, and how to know it's right</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-07.67</code></td><td><a href="system-evolution/deprecation-sunset/README.md">Deprecation & Sunset</a></td><td>How to switch something off while people still use it, and stay on speaking terms with them</td><td>plan</td></tr>
    <!-- Scaling Techniques -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Scaling Techniques</h3>
    <h8>Scaling & Caching</h8></td>
    <td nowrap><code>AD-07.68</code></td><td><a href="scaling-techniques/vertical-vs-horizontal-scaling/README.md">Vertical vs Horizontal Scaling</a></td><td>When a larger machine is the right answer, what ends that road, and what the second machine really changes</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-07.69</code></td><td><a href="scaling-techniques/queue-based-load-leveling/README.md">Queue-Based Load Leveling</a></td><td>How large a buffer must be for a burst, how long it takes to drain, and when a queue only hides the problem</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.70</code></td><td><a href="scaling-techniques/functional-partitioning/README.md">Functional Partitioning</a></td><td>Which tables to move out of a full database first, and how much time that buys before real sharding</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.71</code></td><td><a href="scaling-techniques/static-content-offloading/README.md">Static Content Offloading</a></td><td>How to stop your application servers from being an expensive file server</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.72</code></td><td><a href="scaling-techniques/separation-of-compute-storage/README.md">Separation of Compute & Storage</a></td><td>When data should live away from the processors, now that the network is almost as fast as the disk</td><td>plan</td></tr>
    <!-- Caching Strategies -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Caching Strategies</h3>
    <h8>Scaling & Caching</h8></td>
    <td nowrap><code>AD-07.73</code></td><td><a href="caching-strategies/cache-aside/README.md">Cache-Aside</a></td><td>How to put a cache next to a database without leaving a wrong price in it for a day</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-07.74</code></td><td><a href="caching-strategies/read-through/README.md">Read-Through</a></td><td>What changes when the cache fetches the missing row and your code no longer knows there's a database</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.75</code></td><td><a href="caching-strategies/write-through/README.md">Write-Through</a></td><td>What it costs to update cache and database in one step, and why it still isn't one step</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.76</code></td><td><a href="caching-strategies/write-behind/README.md">Write-Behind</a></td><td>How much faster writes get when the disk hears of them later, and exactly what a crash then takes</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.77</code></td><td><a href="caching-strategies/write-around/README.md">Write-Around</a></td><td>When fresh data should stay out of the cache until somebody asks for it</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.78</code></td><td><a href="caching-strategies/refresh-ahead/README.md">Refresh-Ahead</a></td><td>How to renew a value before it expires, so that no user ever waits for it</td><td>plan</td></tr>
    <!-- Cache Operations -->
    <tr><td rowspan="7" align="left" valign="middle">
    <h3>Cache Operations</h3>
    <h8>Scaling & Caching</h8></td>
    <td nowrap><code>AD-07.79</code></td><td><a href="cache-operations/cache-layers/README.md">Cache Layers</a></td><td>Which of seven caches between a finger and a disk served this byte, and which one served it wrong</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.80</code></td><td><a href="cache-operations/eviction-policies/README.md">Eviction Policies (LRU, LFU, TTL)</a></td><td>Which entry to throw away when memory is full, and how much hit ratio the right choice is worth</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-07.81</code></td><td><a href="cache-operations/cache-invalidation/README.md">Cache Invalidation</a></td><td>How a copy learns that it's wrong, and how to measure how often it doesn't</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-07.82</code></td><td><a href="cache-operations/cache-stampede/README.md">Cache Stampede</a></td><td>Why one expired key can take down a database, and which of four doors keeps the herd out</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-07.83</code></td><td><a href="cache-operations/hot-keys/README.md">Hot Keys</a></td><td>What to do when one key gets more reads than one cache server can answer</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.84</code></td><td><a href="cache-operations/negative-caching/README.md">Negative Caching</a></td><td>How long to remember that something doesn't exist, and what happens when it's born a second later</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.85</code></td><td><a href="cache-operations/distributed-caches/README.md">Distributed Caches (Redis, Memcached)</a></td><td>How a cache of terabytes works inside, how it loses data by design, and how to run it when half the shop depends on it</td><td>deep</td></tr>
    <!-- Easy System Problems -->
    <tr><td rowspan="7" align="left" valign="middle">
    <h3>Easy System Problems</h3>
    <h8>System Design Practice Problems</h8></td>
    <td nowrap><code>AD-07.86</code></td><td><a href="easy-system-problems/design-a-url-shortener/README.md">Design a URL Shortener</a></td><td>How to give 36 billion links a short name without collisions, and answer 35,000 redirects per second</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-07.87</code></td><td><a href="easy-system-problems/design-a-pastebin/README.md">Design a Pastebin</a></td><td>Where to put 10 KB of text, in the row or beside it, and how to delete a million of them per day</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.88</code></td><td><a href="easy-system-problems/design-a-distributed-rate-limiter/README.md">Design a Distributed Rate Limiter</a></td><td>How 200 gateways share one counter, how wrong it may be, and what happens when the counter is gone</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.89</code></td><td><a href="easy-system-problems/design-a-distributed-key-value-store/README.md">Design a Distributed Key-Value Store</a></td><td>Which six decisions turn a hash table into a store on 100 machines that never says no</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.90</code></td><td><a href="easy-system-problems/design-a-leaderboard/README.md">Design a Leaderboard</a></td><td>How to tell 25 million players their exact rank in a millisecond, and when to stop being exact</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.91</code></td><td><a href="easy-system-problems/design-a-notification-service/README.md">Design a Notification Service</a></td><td>How to reach 30 million phones in five minutes, and one person never twice and never at 3 a.m.</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.92</code></td><td><a href="easy-system-problems/design-search-autocomplete/README.md">Design Search Autocomplete</a></td><td>How to finish a word within 100 ms of a keystroke, from 5 million suggestions that change every hour</td><td>plan</td></tr>
    <!-- Medium System Problems -->
    <tr><td rowspan="13" align="left" valign="middle">
    <h3>Medium System Problems</h3>
    <h8>System Design Practice Problems</h8></td>
    <td nowrap><code>AD-07.93</code></td><td><a href="medium-system-problems/design-a-news-feed/README.md">Design a News Feed (X, Instagram)</a></td><td>How 10 million posts a day reach 50 million people in the right order, and what one singer does to the design</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-07.94</code></td><td><a href="medium-system-problems/design-a-chat-app/README.md">Design a Chat App (WhatsApp)</a></td><td>How a message crosses the world in 200 ms, waits for a phone that is off, and never appears twice or out of order</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-07.95</code></td><td><a href="medium-system-problems/design-a-file-sync-service/README.md">Design a File Sync Service (Dropbox)</a></td><td>How a 1 GB file with one changed byte becomes a 4 MB upload, and what two laptops do when both changed it</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.96</code></td><td><a href="medium-system-problems/design-a-video-platform/README.md">Design a Video Platform (YouTube, Netflix)</a></td><td>How 500 hours of video per minute become playable on every phone, and why the traffic bill rules the design</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.97</code></td><td><a href="medium-system-problems/design-a-web-crawler/README.md">Design a Web Crawler</a></td><td>How to fetch 10 billion pages a month without hurting one small server, and how to know what you've seen</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.98</code></td><td><a href="medium-system-problems/design-a-proximity-service/README.md">Design a Proximity Service (Yelp)</a></td><td>How to find the 20 best places within 2 km out of 200 million, when half of them are in a few cities</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.99</code></td><td><a href="medium-system-problems/design-a-distributed-job-scheduler/README.md">Design a Distributed Job Scheduler</a></td><td>How to start a million jobs at the right second, once, although machines die and midnight comes for all</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.100</code></td><td><a href="medium-system-problems/design-a-metrics-alerting-platform/README.md">Design a Metrics & Alerting Platform</a></td><td>How to take in a million measurements per second, and still wake someone up when your own platform is sick</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.101</code></td><td><a href="medium-system-problems/design-a-log-aggregation-pipeline/README.md">Design a Log Aggregation Pipeline</a></td><td>Whether to index 10 TB of logs per day or to scan them, and what each choice costs per question</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.102</code></td><td><a href="medium-system-problems/design-a-discussion-site/README.md">Design a Discussion Site (Reddit)</a></td><td>How to draw a tree of 40,000 comments in the best order while thousands of people vote on it</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.103</code></td><td><a href="medium-system-problems/design-a-dating-app/README.md">Design a Dating App (Tinder)</a></td><td>How to notice a match exactly once when both people swipe in the same 50 ms</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.104</code></td><td><a href="medium-system-problems/design-a-flash-sale/README.md">Design a Flash Sale</a></td><td>How to sell exactly 5,000 phones to 2 million people in one minute, without a 5,001st</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.105</code></td><td><a href="medium-system-problems/design-a-home-rental-marketplace/README.md">Design a Home Rental Marketplace (Airbnb)</a></td><td>How to search 2.5 billion free nights in 300 ms and still never rent the same night twice</td><td>plan</td></tr>
    <!-- Hard System Problems -->
    <tr><td rowspan="14" align="left" valign="middle">
    <h3>Hard System Problems</h3>
    <h8>System Design Practice Problems</h8></td>
    <td nowrap><code>AD-07.106</code></td><td><a href="hard-system-problems/design-a-collaborative-editor/README.md">Design a Collaborative Editor (Google Docs)</a></td><td>How 100 people type into one paragraph without waiting for each other and all end with the same text</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.107</code></td><td><a href="hard-system-problems/design-maps-navigation/README.md">Design Maps & Navigation (Google Maps)</a></td><td>How to answer a route over 2,000 km in milliseconds, when the exact search would visit half a continent</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.108</code></td><td><a href="hard-system-problems/design-a-payment-system/README.md">Design a Payment System (Stripe)</a></td><td>How to charge a card once when the bank's answer never arrives, and prove every cent a year later</td><td>deep</td></tr>
    <tr><td nowrap><code>AD-07.109</code></td><td><a href="hard-system-problems/design-a-stock-exchange/README.md">Design a Stock Exchange</a></td><td>Why the fastest and fairest market runs on one thread, and how it survives the death of its machine</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.110</code></td><td><a href="hard-system-problems/design-an-ad-click-aggregator/README.md">Design an Ad Click Aggregator</a></td><td>How to count a billion clicks per day once each, when every click is money and some arrive tomorrow</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.111</code></td><td><a href="hard-system-problems/design-an-object-store/README.md">Design an Object Store (S3)</a></td><td>How a trillion objects survive two broken disks per day, and what eleven nines really promise</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.112</code></td><td><a href="hard-system-problems/design-a-web-search-engine/README.md">Design a Web Search Engine</a></td><td>How 2,000 machines answer one question together in 200 ms, when one of them is always slow</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.113</code></td><td><a href="hard-system-problems/design-video-conferencing/README.md">Design Video Conferencing (Zoom)</a></td><td>How 100 people see each other within 150 ms, when each phone can only send one picture</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.114</code></td><td><a href="hard-system-problems/design-a-live-streaming-platform/README.md">Design a Live Streaming Platform (Twitch)</a></td><td>How one camera reaches 2 million viewers within 5 s, and what a goal does to every cache at once</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.115</code></td><td><a href="hard-system-problems/design-a-recommendation-feed/README.md">Design a Recommendation Feed (TikTok)</a></td><td>How to choose the next 8 videos out of 200 million within 200 ms, and learn from the swipe a minute later</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.116</code></td><td><a href="hard-system-problems/design-a-message-broker/README.md">Design a Message Broker (Kafka)</a></td><td>How ten machines take in 1 GB/s, keep it for a week and serve it to anyone who comes late</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.117</code></td><td><a href="hard-system-problems/design-an-llm-chat-service/README.md">Design an LLM Chat Service (ChatGPT)</a></td><td>How to serve 200 million messages per day from GPUs that cost dollars per hour, one word at a time</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.118</code></td><td><a href="hard-system-problems/design-a-trending-topics-service/README.md">Design a Trending Topics Service</a></td><td>How to find what is suddenly popular among 40 million terms, when "good morning" always wins by count</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.119</code></td><td><a href="hard-system-problems/design-a-code-deployment-system/README.md">Design a Code Deployment System</a></td><td>How to bring 1 GB to 100,000 machines in minutes, and how to stop when the first hundred are sick</td><td>plan</td></tr>
    <!-- Infrastructure & Platform Problems -->
    <tr><td rowspan="9" align="left" valign="middle">
    <h3>Infrastructure & Platform Problems</h3>
    <h8>System Design Practice Problems</h8></td>
    <td nowrap><code>AD-07.120</code></td><td><a href="infrastructure-platform-problems/design-a-container-orchestrator/README.md">Design a Container Orchestrator (Kubernetes)</a></td><td>How a cluster of 5,000 machines keeps a wish true while machines die, and why nothing in it gives orders</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.121</code></td><td><a href="infrastructure-platform-problems/design-a-global-cdn/README.md">Design a Global CDN (Cloudflare)</a></td><td>How many cities, disks and links serve 100 million requests per second, and how one rule reaches all of them in seconds</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.122</code></td><td><a href="infrastructure-platform-problems/design-a-function-platform/README.md">Design a Function Platform (AWS Lambda)</a></td><td>How to run strangers' code on shared machines within milliseconds, without them seeing each other or paying for silence</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.123</code></td><td><a href="infrastructure-platform-problems/design-a-cloud-data-warehouse/README.md">Design a Cloud Data Warehouse (Snowflake)</a></td><td>How to answer a question over 100 TB in seconds with machines that didn't exist a minute ago</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.124</code></td><td><a href="infrastructure-platform-problems/design-a-git-hosting-service/README.md">Design a Git Hosting Service (GitHub)</a></td><td>How to host 300 million repositories when Git wants a local disk, and what a push must do before it says yes</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.125</code></td><td><a href="infrastructure-platform-problems/design-a-communications-api/README.md">Design a Communications API (Twilio)</a></td><td>How to accept a million messages in a minute when the phone network takes one per second, and still tell the truth about each</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.126</code></td><td><a href="infrastructure-platform-problems/design-a-multi-tenant-store-platform/README.md">Design a Multi-Tenant Store Platform (Shopify)</a></td><td>How 500,000 shops share one platform when one of them sells sneakers to a million people at noon</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.127</code></td><td><a href="infrastructure-platform-problems/design-a-game-distribution-service/README.md">Design a Game Distribution Service (Steam)</a></td><td>How to bring 100 GB to 10 million people on the evening of a release, and 300 MB of patch the week after</td><td>plan</td></tr>
    <tr><td nowrap><code>AD-07.128</code></td><td><a href="infrastructure-platform-problems/design-a-model-sharing-platform/README.md">Design a Model Sharing Platform (Hugging Face)</a></td><td>How to host models of 140 GB that change by 1 %, are loaded by thousands of machines at once, and may contain code</td><td>plan</td></tr>
</tbody></table>
