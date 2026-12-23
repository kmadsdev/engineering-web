<!-- NW-13.36 | base | M -->
# Data Transfer Costs
`NW-13.36` [Cloud](../../README.md) › Cloud Cost › FinOps

Inside a zone, moving a gigabyte costs nothing. At the last meter before the internet it costs up to nine cents. Between those two stand counters at zone borders, in gateways and in hubs, and one byte can pass four of them. After this page you can put a price on every arrow of an architecture diagram, and say which three arrows to change first.

**Needs**: [Regions & Availability Zones](../../cloud-models/regions-availability-zones/README.md), [Internet & NAT Gateways](../../cloud-networking/internet-nat-gateways/README.md). **Leads to**: [Vendor Lock-In & Portability](../../cloud-models/vendor-lock-in-portability/README.md), [Unit Economics](../unit-economics/README.md), [Content Delivery Networks (CDNs)](../../../networking/proxies-cdns/content-delivery-networks/README.md), [Peering & Transit](../../../networking/routing/peering-transit/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Transfer Pricing Model -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Transfer Pricing Model</h3>
    <h8>What a gigabyte costs, by where it goes</h8></td>
    <td><code>TP-01</code></td><td><a href="#tp-01">Price per Path</a></td><td>Price per GB for nine paths, from the same rack to another continent</td></tr>
    <tr><td><code>TP-02</code></td><td><a href="#tp-02">Bidirectional Inter-Zone Charges</a></td><td>Why a cent between zones is two</td></tr>
    <tr><td><code>TP-03</code></td><td><a href="#tp-03">Stacked Transfer Charges</a></td><td>One log line, four counters, and the place where one change shrinks all of them</td></tr>
    <tr><td><code>TP-04</code></td><td><a href="#tp-04">Free Transfer Exceptions</a></td><td>What is free, and the condition under which it stops being free</td></tr>
    <!-- Transfer Bill Breakdown -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Transfer Bill Breakdown</h3>
    <h8>Marola's $123,360, arrow by arrow</h8></td>
    <td><code>TB-05</code></td><td><a href="#tb-05">Internet Egress Tiers</a></td><td>Pricing 900 TB tier by tier, before and after a CDN</td></tr>
    <tr><td><code>TB-06</code></td><td><a href="#tb-06">Inter-Zone Traffic Sources</a></td><td>Who sends 2.5 PB between zones, and how flow records tell</td></tr>
    <tr><td><code>TB-07</code></td><td><a href="#tb-07">NAT Processing Charges</a></td><td>What remains of the NAT line after two endpoints</td></tr>
    <!-- Transfer Reduction -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Transfer Reduction</h3>
    <h8>Fewer bytes over the border, and what each step costs</h8></td>
    <td><code>TR-08</code></td><td><a href="#tr-08">Zone-Aware Routing</a></td><td>How to keep calls in their zone, and the uneven load that follows</td></tr>
    <tr><td><code>TR-09</code></td><td><a href="#tr-09">Kafka Replication Traffic</a></td><td>How often one gigabyte of events crosses a zone, and four ways to stop it</td></tr>
    <tr><td><code>TR-10</code></td><td><a href="#tr-10">Compression vs CPU Cost</a></td><td>At which level zstd costs more in cores than it saves in bytes</td></tr>
    <tr><td><code>TR-11</code></td><td><a href="#tr-11">Order of Savings</a></td><td>Which three arrows to change first, and why the internet isn't one of them</td></tr>
    <!-- Bandwidth Economics -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Bandwidth Economics</h3>
    <h8>What the byte costs the seller, and who sets the rules</h8></td>
    <td><code>BE-12</code></td><td><a href="#be-12">IP Transit Pricing (95th Percentile)</a></td><td>From a transit price per Mbit/s to cents per GB</td></tr>
    <tr><td><code>BE-13</code></td><td><a href="#be-13">Egress Fees & Competition</a></td><td>What egress prices do to competition, and what changed since 2024</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Prices, terms and sources</h8></td>
    <td><code>RF-14</code></td><td><a href="#rf-14">Transfer Price Table</a></td><td>Paths by provider, each with its date</td></tr>
    <tr><td><code>RF-15</code></td><td><a href="#rf-15">Glossary</a></td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-16</code></td><td><a href="#rf-16">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Byte**: Counted in packets, headers included. 1.4 MB of seat map become 1.45 MB on the wire.
    - Topics: [TP-02](#tp-02), [TR-10](#tr-10)
- [L1] **Border**: Zone, region, internet. The border decides the price, the distance hardly does.
    - Topics: [TP-01](#tp-01), [TP-04](#tp-04)
- [L2] **Processor**: NAT gateways, hubs and endpoints that charge for handling the byte, on top of the border.
    - Topics: [TP-03](#tp-03), [TB-07](#tb-07)
- [L3] **Architecture**: Kafka, service calls and balancers, each an arrow with a volume.
    - Topics: [TB-06](#tb-06), [TR-08](#tr-08), [TR-09](#tr-09)
- [L4] **Bill**: 12 % of Marola's month, and the order in which to reduce it.
    - Topics: [TB-05](#tb-05), [TR-11](#tr-11), [RF-14](#rf-14)
- [L5] **Market**: Transit prices, regulators and the law on leaving.
    - Topics: [BE-12](#be-12), [BE-13](#be-13)

## Conventions
- 1 TB = 1,000 GB in volumes. The price list calls 10,240 GB "10 TB", so tier borders are written in GB.
- "Zone" is an availability zone. A month has 730 hours. Prices are list prices in US dollars, without a negotiated discount.
- Prices of AWS are those of us-east-1, from the list published on December 16, 2026 [[1]](#r1). Other dates are in [RF-14](#rf-14).

## Reference paths
Marola sells tickets: 50 million orders and a bill of $1,000,000 a month. These are its arrows.

| Path | Volume per month | Price per GB | Cost (**calc**, `paths.py`) | Origin of the volume |
|---|---:|---:|---:|---|
| Region to the internet | 900 TB | 0.09 to 0.05 | $48,891 | set |
| Between zones | 2,500 TB | 0.02, both sides | $50,000 | set |
| Through NAT gateways | 450 TB | 0.045 | $20,250 | set |
| Through the hub between VPCs | 60 TB | 0.02 | $1,200 | set |
| Hours: 3 NAT gateways, 80 hub attachments | | 0.045 and 0.05 per hour | $3,019 | set |
| **Together** | | | **$123,360** | calc: `paths.py` prices any list of arrows |

The borders of the tiers lie at 10,240, 51,200 and 153,600 GB. Whoever computes with 10,000, 50,000 and 150,000 gets $48,800 for the internet, $91 too little (**calc**).

## Running example
One seat map of 1.4 MB travels from a bucket to a phone in Lisbon. It needs 967 TCP segments of at most 1,448 bytes. Each carries 52 bytes of IPv4 and TCP headers with timestamps, so the network moves 1.4503 MB, 3.6 % more than the file (**calc**, without TLS records and acknowledgements).

```text
   before                                                    $ per million views (calc)
   bucket --> NAT gateway --> renderer --> seat service --> balancer --> internet --> phone
                 [1]          zone a   [2]   zone b          (free)        [3]
               65.26                  29.01                               72.51        = 166.78

   after
   bucket ----------------------------------------------> CDN edge ----> phone
                       free                                       [4]
                                                       43.51 + 1.00 for requests       =  44.51
```

A million views are 1,450.3 GB. That is multiplied by 0.045 at [1], where the private subnet has no endpoint for the bucket, by 0.01 + 0.01 at [2], where both sides pay, by 0.05 at [3], Marola's last tier, and by 0.03 at [4], the CDN tier in which its volume ends.

With three views per order (**set**), 150 million views cost $25,017 before and $6,677 after. The seat map is JSON. Compressed to a quarter of its size (**set**), it costs $1,782.

<a id="tp-01"></a>
## `TP-01` Price per Path
<!-- Transfer Pricing Model | What a gigabyte costs, by where it goes | Price per GB for nine paths, from the same rack to another continent -->
You can't price a diagram by the thickness of its cables. The provider asks two things about a byte: which border does it cross, and who handles it on the way? Distance matters little. Virginia to Tokyo costs the same as two zones a few kilometers apart.

| # | Path from a machine in us-east-1 | $ per GB | 1 TB | Paid by |
|---:|---|---:|---:|---|
| 1 | same zone, private address | 0 | 0 | nobody |
| 2 | S3 in the same region, through a gateway endpoint | 0 | 0 | nobody |
| 3 | interface endpoint, first PB | 0.01 | $10 | owner of the endpoint |
| 4 | another zone | 0.01 + 0.01 | $20 | sender and receiver |
| 5 | Ohio (us-east-2) | 0.01 | $10 | sender |
| 6 | Ireland, Frankfurt, Tokyo, São Paulo | 0.02 | $20 | sender |
| 7 | another VPC through the hub | 0.02 | $20 | sender |
| 8 | through a NAT gateway, before any border | 0.045 | $45 | owner of the gateway |
| 9 | the internet | 0.09 to 0.05 | $90 to $50 | sender |

- **Another zone costs twice as much as Ohio.** Path 5 is cheaper than path 4.
- **The direction counts.** Virginia to Tokyo is 0.02, Tokyo to Virginia is 0.09. São Paulo to Virginia is 0.138. The region that sends sets the price.
- **Everyday image**: toll stations. You pay at the gate, not by the kilometer.

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)[[4]](#r4)
<!-- deepen: Direct Connect and VPN paths, local zones, IPv6, VPC peering across zones and regions, how a host maps the destination address to a usage type (link 13.19) -->

<a id="tp-02"></a>
## `TP-02` Bidirectional Inter-Zone Charges
<!-- Transfer Pricing Model |  | Why a cent between zones is two -->
The list says $0.01 per GB between zones, and the invoice comes out at twice that. Each machine has its own counter for bytes in and bytes out. A gigabyte from zone a to zone b leaves one counter and enters another, and both report `DataTransfer-Regional-Bytes`.

```text
   zone a, account "shop"                      zone b, account "payments"
   +-----------+     1 GB of packets           +-----------+
   |  sender   | ----------------------------> |  receiver |
   +-----------+                               +-----------+
   out: 1 GB x 0.01                            in: 1 GB x 0.01
   line on the invoice of shop                 line on the invoice of payments
```

- **AWS says it directly**: for each metered resource there are two such line items per transfer.
- **Two teams pay.** The receiver pays for traffic it didn't ask for. That's why a shared service sees its transfer line grow when a client becomes chatty. Dividing it fairly belongs to [Cost Allocation & Showback](../cost-allocation-showback/README.md).
- **Headers**: flow records count the bytes of packets, so small messages weigh more than their content. A payload of 100 bytes with 52 bytes of headers is 52 % larger on the wire (**calc**). The price pages opened for this page don't say if the billed number includes headers. Plan with the wire size, and compare one day of flow records with the usage report.

Sources: [[1]](#r1)[[5]](#r5)[[6]](#r6)
<!-- deepen: real usage report lines for one transfer with both resource IDs, acknowledgements as traffic of their own, TLS record overhead, jumbo frames of 9,001 bytes (header share 0.6 %) -->

<a id="tp-03"></a>
## `TP-03` Stacked Transfer Charges
<!-- Transfer Pricing Model |  | One log line, four counters, and the place where one change shrinks all of them -->
A diagram shows one arrow from "app" to "observability vendor". The bill shows four, because every box on the way has its own meter. Marola sends 10 TB of raw logs a month this way (**set**).

| Step | Counter | $ per GB | 10 TB raw | Compressed 5.11 times in the app |
|---:|---|---:|---:|---:|
| 1 | app in zone a to collector in zone b | 0.020 | $200 | $39 |
| 2 | hub, from the app VPC to the exit VPC | 0.020 | $200 | $39 |
| 3 | NAT gateway in the exit VPC | 0.045 | $450 | $88 |
| 4 | internet, last tier | 0.050 | $500 | $98 |
| | **Together** | **0.135** | **$1,350** | **$264** |

(**calc**, compression from [TR-10](#tr-10).)

- **Compress at the source**, before the first counter. Compressing in the collector leaves step 1 at full size.
- **Remove a box.** If the vendor offers a private endpoint in the region, steps 2 to 4 become one step at 0.01 plus the hours of the endpoint.
- **The hub no longer adds the zone charge.** Since April 1, 2022, traffic between zones is free for the hub, for private endpoints and for the client VPN.

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)[[4]](#r4)[[7]](#r7)
<!-- deepen: the same path drawn packet by packet with address translation, firewall appliances as a fifth counter, a central exit VPC against one NAT per VPC with break-even volume -->

<a id="tp-04"></a>
## `TP-04` Free Transfer Exceptions
<!-- Transfer Pricing Model |  | What is free, and the condition under which it stops being free -->
"Inbound is free" is true at the border and false behind it. Every free path has a condition, and the expensive surprises come from missing it.

| Free | Stops being free when |
|---|---|
| inbound from the internet | the answer comes back through a NAT gateway: 0.045 per GB in both directions |
| same zone | the machines talk over public or elastic addresses: then it's billed like another zone |
| first 100 GB out per month | you count per service or per region: it's one allowance for all of them together |
| S3 to a service in the same region | the path leads through NAT, or the bucket is in another region |
| S3, EC2 and balancers to CloudFront | never for the fetch itself, but the CDN bills the way to the viewer |
| Application Load Balancer across zones | you use a Network Load Balancer with cross-zone balancing: that one pays |
| replication between brokers in managed Kafka | your own clients read and write across zones |
| private endpoints and hub across zones | the processing charge of 0.01 or 0.02 stays |

- **100 GB** at $0.09 is worth $9 a month. For Marola it's worth $5, because it removes gigabytes at the price of the last tier.
- **Azure doesn't charge between zones**, over private or public addresses. Its price list still has a meter for it at $0.01 in each direction, dated January 1, 2021. The documentation is the newer statement. Check your invoice.

Sources: [[1]](#r1)[[2]](#r2)[[7]](#r7)[[8]](#r8)[[9]](#r9)[[10]](#r10)[[11]](#r11)[[12]](#r12)
<!-- deepen: managed databases with a standby in another zone, container registry pulls, managed cluster control planes, public IPv4 address hours, a test per row with the usage type it produces -->

<a id="tb-05"></a>
## `TB-05` Internet Egress Tiers
<!-- Transfer Bill Breakdown | Marola's $123,360, arrow by arrow | Pricing 900 TB tier by tier, before and after a CDN -->
A price of "nine cents" is wrong for a large customer, and "five cents" is wrong for a small one. The tiers work like income tax: each gigabyte is billed at the price of the tier it falls into.

| Tier, GB | Region, $ per GB | GB of Marola | $ | CDN, $ per GB | GB of Marola | $ |
|---|---:|---:|---:|---:|---:|---:|
| 0 to 10,240 | 0.090 | 10,240 | 921.60 | 0.085 | 10,240 | 870.40 |
| to 51,200 | 0.085 | 40,960 | 3,481.60 | 0.080 | 40,960 | 3,276.80 |
| to 153,600 | 0.070 | 102,400 | 7,168.00 | 0.060 | 102,400 | 6,144.00 |
| to 512,000 | 0.050 | 746,400 | 37,320.00 | 0.040 | 358,400 | 14,336.00 |
| above | 0.050 | | | 0.030 | 388,000 | 11,640.00 |
| **900,000** | average 0.0543 | | **48,891.20** | average 0.0403 | | **36,267.20** |

- **The CDN saves $12,624, or 1.4 cents per GB, and then bills requests**: $0.01 per 10,000 over HTTPS in the US. Both are equal at 71 kB per object. Below that, moving traffic to this CDN at list price costs more than it saves.
- **At 200 kB per object** (**set**), 900 TB are 4.5 billion requests for $4,500, and $8,124 remain.
- **What is a gigabyte?** AWS converts stored bytes with 1 GB = 2³⁰ bytes. If transfer is counted the same way, 900 × 10¹² bytes are 838,190 GB and cost $45,801. The unit alone is worth 6 %, so ask.

Sources: [[1]](#r1)[[13]](#r13)[[14]](#r14)
<!-- deepen: the free terabyte of the CDN, flat-rate CDN plans, price classes and expensive continents, hit rate and origin shield, private pricing terms, tiers across a whole organization -->

<a id="tb-06"></a>
## `TB-06` Inter-Zone Traffic Sources
<!-- Transfer Bill Breakdown |  | Who sends 2.5 PB between zones, and how flow records tell -->
The zone line is the largest on Marola's transfer bill, and the invoice doesn't say which conversation caused it. The usage report names a resource, never its partner. Flow records name both addresses, so you join both with the list of subnets and sum the bytes by pair of zones and port.

| Source | TB per month (**set**) | $ | How to recognize it |
|---|---:|---:|---|
| Kafka: producers, replicas, consumers | 900 | 18,000 | port 9092 or 9094 on brokers |
| calls between services | 800 | 16,000 | many pairs, none large |
| self-run database replicas | 500 | 10,000 | few pairs, steady, one direction |
| Network Load Balancer across zones | 300 | 6,000 | one side is an interface of the balancer |
| **Together** | **2,500** | **50,000** | |

- **Filter on one direction** (`flow-direction` = egress). Both interfaces record the same packets, so without the filter every gigabyte counts twice.
- **The records cost money too.** Sample one day, not the year. Their fields belong to [Flow Logs](../../../networking/network-troubleshooting/flow-logs/README.md), and the bytes of a replica to [Geo-Replication](../../../distributed-systems/replication-mechanics/geo-replication/README.md).

Sources: [[1]](#r1)[[5]](#r5)[[6]](#r6)
<!-- deepen: the SQL query, run on generated records in a throwaway cluster, pods behind node addresses, zone IDs against zone names across accounts, price of the records themselves -->

<a id="tb-07"></a>
## `TB-07` NAT Processing Charges
<!-- Transfer Bill Breakdown |  | What remains of the NAT line after two endpoints -->
Private machines reach the provider's own services through the NAT gateway, unless someone gave them another way. So a team that only reads its own bucket pays 4.5 cents per GB for traffic that never leaves the region.

| Destination of 450 TB | TB (**set**) | Through NAT | New path | After |
|---|---:|---:|---|---:|
| S3 | 300 | $13,500 | gateway endpoint: no hourly and no processing charge | $0 |
| container registry | 60 | $2,700 | interface endpoint: 0.01 per GB, 3 zones x about $0.01 x 730 h (**typ**) | $622 |
| the real internet | 90 | $4,050 | stays | $4,050 |
| 3 gateways x 0.045 x 730 h | | $99 | stay | $99 |
| **Together** | **450** | **$20,349** | | **$4,770** |

- **The gateway endpoint is an entry in the route table.** It saves $13,500 a month and changes no code. Check bucket policies that allow only the address of the NAT gateway: after the change, requests arrive with private addresses.
- **A NAT gateway counts both directions.** Downloading 1 GB from the internet costs 0.045, although inbound is free.
- **One gateway for all zones is false economy.** It saves 2 x 0.045 x 730 = $65.70 a month, and adds 0.02 per GB from the other two zones. That's lost above 3.3 TB. How the gateway works, and its ports, is in [Internet & NAT Gateways](../../cloud-networking/internet-nat-gateways/README.md).

Sources: [[2]](#r2)[[4]](#r4)
<!-- deepen: finding destinations with flow records at the gateway, endpoint policies, interface endpoints shared by 80 VPCs, regional NAT gateway, IPv6 exit without NAT -->

<a id="tr-08"></a>
## `TR-08` Zone-Aware Routing
<!-- Transfer Reduction | Fewer bytes over the border, and what each step costs | How to keep calls in their zone, and the uneven load that follows -->
A balancer that picks any of three zones sends two calls out of three across a border. Prefer the own zone, and the charge disappears. But now each zone carries the load of its own callers.

| Zone | Share of callers | Pods | Load per pod, spread evenly | Load per pod, own zone |
|---|---:|---:|---:|---:|
| a | 60 % | 4 | 1.0 | **1.8** |
| b | 20 % | 4 | 1.0 | 0.6 |
| c | 20 % | 4 | 1.0 | 0.6 |

(**calc**: 0.60 ÷ (4 ÷ 12) = 1.8, with shares **set**.)

- **Kubernetes**: `trafficDistribution: PreferSameZone` on the Service. `PreferClose` is its older name and deprecated. It's a preference: without an endpoint in the zone, traffic goes to another one.
- **When does an extra pod pay?** A pod of 4 vCPU costs 4 x 0.048 x 730 = $140.16 a month. That buys 7,008 GB between zones, or 21 Mbit/s all month. If the pod keeps more than that inside the zone, add it.
- **What breaks first**: autoscaling on the average. The mean is 1.0, zone a runs at 1.8, and nobody adds pods. Scale per zone, or spill over above a limit.
- **For Marola**: 1,200 TB of calls, 800 cross. Keeping three quarters of those at home (**set**) saves 600,000 x 0.02 = $12,000.

Sources: [[1]](#r1)[[15]](#r15)
<!-- deepen: Envoy's zone-aware algorithm with its percentages, slow start and retries across zones, loss of a zone with local routing, measurement before and after -->

<a id="tr-09"></a>
## `TR-09` Kafka Replication Traffic
<!-- Transfer Reduction |  | How often one gigabyte of events crosses a zone, and four ways to stop it -->
One gigabyte written to Kafka crosses zone borders almost five times. Producers find the leader in another zone two times out of three, two followers fetch their copy, and each consumer group again reads two thirds across.

| Setup, 3 zones, 3 copies, 3 consumer groups | Produce | Replicate | Consume | GB crossing | $ per GB written |
|---|---:|---:|---:|---:|---:|
| default | 0.67 | 2 | 2.00 | 4.67 | 0.0933 |
| consumers read the copy in their zone | 0.67 | 2 | 0 | 2.67 | 0.0533 |
| the same, producers compress 3 times (**set**) | 0.22 | 0.67 | 0 | 0.89 | 0.0178 |
| managed Kafka, consumers read nearby | 0.67 | free | 0 | 0.67 | 0.0133 + service |
| log in object storage, clients write in their zone | 0 | 0 | 0 | 0 | 0.0013 for requests |

(**calc**: crossing x 0.02. Last row: 250 objects of 4 MB per GB x $0.005 per 1,000 requests.)

- **Reading nearby** came with KIP-392. The broker gets a rack-aware `replica.selector.class`, and the consumer says where it is with `client.rack`. The price is a little delay, because a follower knows a record later than its leader.
- **Object storage as the log** removes the border and adds waiting time: a record is safe only when its object is written. Good for logs and analytics, bad for a payment that waits for the answer.
- **For Marola**: 900 TB ÷ 4.67 = 193 TB written per month. Rows 2 and 3 save $7,714 + $6,857 = $14,571. Kafka itself is in [Apache Kafka](../../../systems/apache-kafka/README.md).

Sources: [[1]](#r1)[[11]](#r11)[[14]](#r14)[[16]](#r16)
<!-- deepen: producer to a leader in its own zone, batch size and compression ratio, delay of follower fetching measured, storage price of three copies against one object -->

<a id="tr-10"></a>
## `TR-10` Compression vs CPU Cost
<!-- Transfer Reduction |  | At which level zstd costs more in cores than it saves in bytes -->
Compression trades core seconds for gigabytes, and the first level is almost free money. A vCPU second costs 0.048 ÷ 3,600 = $0.0000133. Level 1 uses 1.7 of them per GB, 0.002 cents, and saves 79 % of the transfer. Every later level buys less for more.

Measured on one core of an Apple M1 Max, zstd 1.6.0, 41.0 MB of generated JSON log lines in blocks of 1 MiB (`zstd_cost.py`):

| Codec | Ratio | Compress, MB/s | Decompress, MB/s | Total at 0.02 per GB | at 0.05 | at 0.135 |
|---|---:|---:|---:|---:|---:|---:|
| none | 1.00 | | | 2.000 | 5.000 | 13.500 |
| gzip 6 | 4.58 | 57 | 869 | 0.460 | 1.116 | 2.974 |
| zstd 1 | 4.81 | 573 | 1,313 | 0.418 | 1.041 | 2.808 |
| zstd 3 | 4.54 | 379 | 1,328 | 0.444 | 1.104 | 2.976 |
| zstd 6 | 4.91 | 123 | 1,488 | 0.418 | 1.028 | 2.758 |
| zstd 9 | 5.11 | 88 | 1,589 | **0.407** | 0.994 | 2.657 |
| zstd 12 | 5.19 | 50 | 1,645 | 0.412 | **0.991** | 2.629 |
| zstd 15 | 5.25 | 26 | 1,716 | 0.432 | 1.004 | **2.623** |
| zstd 19 | 5.71 | 4 | 1,715 | 0.695 | 1.220 | 2.709 |

Totals are cents per GB of raw logs, compression plus transfer (**calc**).

- **Where it stops paying**: after level 9 between zones, after 12 to the internet, after 15 on the four counters of [TP-03](#tp-03). Level 19 never wins here.
- **A vCPU is often a hardware thread, slower than this core.** At half the speed the best levels become 1, 9 and 12.
- **Why level 3 is worse than 1 here**: a third of each line is a random trace ID, and the generated text repeats in a regular way. Real logs give other ratios. Run the program on yours before you choose.
- **Don't compress twice.** JPEG, video and encrypted data stay the same size, and the CPU is spent anyway.

Sources: [[1]](#r1), `zstd_cost.py`
<!-- deepen: the same on a rented vCPU of each architecture, dictionaries for small messages, batch size against ratio, columnar formats, HTTP content negotiation -->

<a id="tr-11"></a>
## `TR-11` Order of Savings
<!-- Transfer Reduction |  | Which three arrows to change first, and why the internet isn't one of them -->
Everybody looks at the internet arrow first, because its price is the famous one. At Marola it's fourth. The best arrows are those that nobody needs: bytes that take a detour.

| Rank | Change | Saves per month | Work | Risk |
|---:|---|---:|---|---|
| 1 | endpoints for S3 and the registry | $15,578 | route table, one endpoint | bucket policies tied to an address |
| 2 | Kafka: read nearby, compress in the producer | $14,571 | broker and client settings | slightly later reads |
| 3 | service calls prefer their zone | $12,000 | one field per Service, scaling per zone | uneven load |
| 4 | internet traffic through the CDN | $8,124 | cache rules, certificates, tests | wrong content in a cache |

The first three save $42,149: 34 % of transfer and 4.2 % of the whole bill (**calc** from the topics above).

For your own diagram: write the monthly volume on every arrow and multiply by the sum of all counters on its path, not by the last one. Then ask whether the byte must cross at all, whether it can cross once instead of three times, and whether it can be smaller.

<!-- deepen: the same table for a video company and a data platform, a budget alarm per arrow, tests that fail when a new path crosses a zone -->

<a id="be-12"></a>
## `BE-12` IP Transit Pricing (95th Percentile)
<!-- Bandwidth Economics | What the byte costs the seller, and who sets the rules | From a transit price per Mbit/s to cents per GB -->
Networks buy bandwidth like a pipe, by the Mbit/s and month. Clouds sell it like water, by the gigabyte. To compare them you need one conversion and two assumptions, and the assumptions decide the answer.

```text
   1 Mbit/s for a month   10^6 / 8 bytes x 3,600 s x 730 h = 328.5 GB
   price of the pipe      $0.08 per Mbit/s and month (weighted median, 100 Gbit/s ports, Q2 2026)
   full pipe              0.08 / 328.5 = $0.000244 per GB = 0.024 cents
```

| Average use of the pipe | Cents per GB | List price of 5 cents is | List price of 9 cents is |
|---:|---:|---:|---:|
| 100 % | 0.024 | 205 times | 370 times |
| 40 % | 0.061 | **82 times** | 148 times |
| 20 % | 0.122 | 41 times | 74 times |

(**calc**, `paths.py`. Use is an assumption.)

- **"80 times" is right and says little.** The same market price gives 41 or 370, depending on use and tier. Always name both. A comparison by Cloudflare in 2021 assumed 20 % use, and called 20 to 40 % reasonable for AWS. Cloudflare is a competitor.
- **95th percentile**: the seller measures every 5 minutes, drops the highest 5 % of the month, 36 hours, and bills the next value. If Marola's 900 TB follow its daily curve, the average is 2,740 Mbit/s and the 95th percentile 4,531. At $0.08 that's $362 a month, against $48,891.
- **What the $362 leaves out**: a second carrier, routers, optics, protection against attacks, the network between buildings, people. Transit is a lower limit for the seller's cost, and not the cost.
- **The lowest offer** for 100 Gbit/s ports was $0.03 in the same quarter. Prices fell 17 % a year from 2023 to 2026. Large clouds also exchange much of their traffic without transit, see [Peering & Transit](../../../networking/routing/peering-transit/README.md).

Sources: [[1]](#r1)[[17]](#r17)[[18]](#r18)
<!-- deepen: build-it-yourself estimate with two carriers and routers, peering port cost per GB, transit price history, providers that include traffic in the machine price -->

<a id="be-13"></a>
## `BE-13` Egress Fees & Competition
<!-- Bandwidth Economics |  | What egress prices do to competition, and what changed since 2024 -->
Moving 3 PB out of S3 costs Marola about $154,000 at list price (**calc**: 11,571 for the first 153,600 GB + 2,846,400 x 0.05 = 142,320). That's one and a half times its whole storage line of a month, and it makes a second provider expensive before it does any work. Regulators saw the same. The British CMA found in July 2025 that egress fees reduce the ability and the incentive to switch or to use several clouds.

| Date | What applies |
|---|---|
| January 11, 2024 | EU Data Act in force: switching charges may not exceed the provider's direct cost |
| 2024 | AWS, Google and Azure waive the fee for customers who leave |
| September 10, 2025 | Google: transfer between clouds in parallel use at zero, for the EU and the UK, on request |
| September 12, 2025 | the Data Act applies |
| March 2026 | AWS and Microsoft announce lower fees for several clouds, in consultation with the CMA |
| **January 12, 2027** | **no switching charges at all in the EU** (Article 29) |

| | Leaving | Two clouds in parallel |
|---|---|---|
| Data Act | free from January 12, 2027 | at most the cost of the egress (Article 34) |
| AWS | credits on request, worldwide, the account may stay open | reduced rates on request for EU customers |
| Google | free, after an exit notice, for a whole service | zero in EU and UK, metered separately |
| Azure | free, credit on request | at cost for the EU, on request |

- **Leaving and using two are different cases.** January 12 changes the first. It doesn't make daily traffic to another provider free.
- **Nothing is automatic.** In all three clouds you ask first. Whoever starts copying before asking may pay the list price.
- **The fee is rarely the largest cost of leaving.** Rewriting code and moving live data usually cost more, see [Vendor Lock-In & Portability](../../cloud-models/vendor-lock-in-portability/README.md).

Sources: [[8]](#r8)[[19]](#r19)[[20]](#r20)[[21]](#r21)[[22]](#r22)[[23]](#r23)[[24]](#r24)[[25]](#r25)[[26]](#r26)[[27]](#r27)
<!-- deepen: exact conditions and time windows of each exit program, private interconnects between clouds, how the CMA measured the effect, the 2026 rates of AWS and Microsoft for several clouds -->

<a id="rf-14"></a>
## `RF-14` Transfer Price Table
<!-- Reference | Prices, terms and sources | Paths by provider, each with its date -->
| Path, $ per GB | AWS us-east-1 | Azure East US | Google us-central1 |
|---|---|---|---|
| inbound | 0 | 0 | 0 |
| same zone, private address | 0 | 0 | 0 |
| between zones | 0.01 on each side | 0 by documentation, 0.01 on each side in the list | 0.01 per GiB, for the sender |
| to the internet, first tiers | 0.09, 0.085, 0.07, 0.05 | 0.087, 0.083, 0.07, 0.05 | 0.12, 0.11, 0.08 to North America |
| tier borders, GB | 10,240, 51,200, 153,600 | 10,335, 51,295, 153,695 | 1,024, 10,240 (GiB) |
| free per month | 100 GB | 100 GB | 1 GiB |
| cheaper route over the public internet | | 0.08, 0.065, 0.06, 0.04 | Standard Tier |
| NAT processing | 0.045 | not checked | 0.045 per GiB |
| 900,000 GB to the internet, for Google GiB (**calc**) | $48,891 | $48,773 | $72,317 |
| Date | list of December 16, 2026 | read December 22, 2026 | read December 22, 2026 |

The CDN prices of [TB-05](#tb-05) are from the CloudFront list of December 18, 2026.

Sources: [[1]](#r1)[[10]](#r10)[[12]](#r12)[[13]](#r13)[[28]](#r28)[[29]](#r29)
<!-- deepen: Frankfurt, São Paulo and Mumbai as columns, Azure NAT and hub, Google hub and private endpoints -->

<a id="rf-15"></a>
## `RF-15` Glossary
<!-- Reference |  | Terms with an everyday image -->
| Term | Meaning | Everyday image |
|---|---|---|
| Egress | traffic that leaves a border, usually to the internet | leaving a car park: you pay at the exit |
| Processing charge | price per GB for a gateway that handles the byte | the fee of a parcel shop, on top of postage |
| Gateway endpoint | route to S3 without NAT, free | a side door between two shops |
| Transit | access to the whole internet, bought by the Mbit/s | renting a water pipe |
| 95th percentile | the value that 95 % of the 5-minute samples don't exceed | a rent that ignores your busiest day and a half |
| Switching charge | what a provider asks for when you leave | the fee for closing an account |

<a id="rf-16"></a>
## `RF-16` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | AWS, bulk price list "AWSDataTransfer", us-east-1, published 2026-12-16 [link](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AWSDataTransfer/current/us-east-1/index.csv) | `read` |
| <a id="r2"></a>2 | AWS, "Amazon VPC Pricing", NAT gateway and gateway endpoints [link](https://aws.amazon.com/vpc/pricing/) | `read` |
| <a id="r3"></a>3 | AWS, "AWS Transit Gateway pricing" [link](https://aws.amazon.com/transit-gateway/pricing/) | `read` |
| <a id="r4"></a>4 | AWS, "AWS PrivateLink Pricing" [link](https://aws.amazon.com/privatelink/pricing/) | `read` |
| <a id="r5"></a>5 | AWS, "Understanding data transfer charges", Data Exports user guide [link](https://docs.aws.amazon.com/cur/latest/userguide/cur-data-transfers-charges.html) | `read` |
| <a id="r6"></a>6 | AWS, "Flow log records", VPC user guide [link](https://docs.aws.amazon.com/vpc/latest/userguide/flow-log-records.html) | `read` |
| <a id="r7"></a>7 | AWS, "Data Transfer Price Reduction for AWS PrivateLink, AWS Transit Gateway, and AWS Client VPN services", April 7, 2022 [link](https://aws.amazon.com/about-aws/whats-new/2022/04/aws-data-transfer-price-reduction-privatelink-transit-gateway-client-vpn-services/) | `read` |
| <a id="r8"></a>8 | AWS, "EC2 On-Demand Instance Pricing", section Data Transfer [link](https://aws.amazon.com/ec2/pricing/on-demand/) | `read` |
| <a id="r9"></a>9 | AWS, "Elastic Load Balancing FAQs" [link](https://aws.amazon.com/elasticloadbalancing/faqs/) | `read` |
| <a id="r10"></a>10 | Microsoft, "What are Azure availability zones?" [link](https://learn.microsoft.com/en-us/azure/reliability/availability-zones-overview) | `read` |
| <a id="r11"></a>11 | AWS, "Amazon MSK pricing" [link](https://aws.amazon.com/msk/pricing/) | `read` |
| <a id="r12"></a>12 | Microsoft, Azure Retail Prices API, service Bandwidth, region eastus [link](https://prices.azure.com/api/retail/prices?$filter=serviceName%20eq%20'Bandwidth'%20and%20armRegionName%20eq%20'eastus') | `read` |
| <a id="r13"></a>13 | AWS, bulk price list "AmazonCloudFront", published 2026-12-18 [link](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonCloudFront/current/index.csv) | `read` |
| <a id="r14"></a>14 | AWS, "Amazon S3 FAQs" (bytes per GB) and "Amazon S3 pricing" (requests, free paths) [link](https://aws.amazon.com/s3/faqs/) [link](https://aws.amazon.com/s3/pricing/) | `read` |
| <a id="r15"></a>15 | Kubernetes, "Service", section Traffic distribution [link](https://kubernetes.io/docs/concepts/services-networking/service/) | `read` |
| <a id="r16"></a>16 | Apache Kafka, KIP-392 "Allow consumers to fetch from closest replica" [link](https://cwiki.apache.org/confluence/display/KAFKA/KIP-392%3A+Allow+consumers+to+fetch+from+closest+replica) | `read` |
| <a id="r17"></a>17 | TeleGeography, "IP Transit Pricing in 2026: More Competition, More Price Erosion" [link](https://resources.telegeography.com/ip-transit-price-erosion-significant-regional-differences-remain) | `read` |
| <a id="r18"></a>18 | Cloudflare, "AWS's Egregious Egress", July 23, 2021 [link](https://blog.cloudflare.com/aws-egregious-egress/) | `read` |
| <a id="r19"></a>19 | EU Regulation 2023/2854 (Data Act), Article 29, copy of the text [link](https://www.eu-data-act.com/Data_Act_Article_29.html) | `read` |
| <a id="r20"></a>20 | the same, Article 34 [link](https://www.eu-data-act.com/Data_Act_Article_34.html) | `read` |
| <a id="r21"></a>21 | the same, Article 50 [link](https://www.eu-data-act.com/Data_Act_Article_50.html) | `read` |
| <a id="r22"></a>22 | UK Competition and Markets Authority, "Cloud services market investigation: summary of final decision", 2025 [link](https://assets.publishing.service.gov.uk/media/688b20e6ff8c05468cb7b120/summary_of_final_decision.pdf) | `read` |
| <a id="r23"></a>23 | the same authority, "Update on cloud actions, covering March to October 2026" [link](https://assets.publishing.service.gov.uk/media/6ad1cb60e5db84746b4796d1/Update_on_cloud_actions_-_covering_March_to_October_2026.pdf) | `read` |
| <a id="r24"></a>24 | AWS News Blog, "Free data transfer out to internet when moving out of AWS" [link](https://aws.amazon.com/blogs/aws/free-data-transfer-out-to-internet-when-moving-out-of-aws/) | `read` |
| <a id="r25"></a>25 | Google Cloud, "No-cost, multicloud Data Transfer Essentials" and "Applying for free data transfer when exiting" [link](https://cloud.google.com/blog/products/networking/new-for-the-uk-and-eu-no-cost-multicloud-data-transfer-essentials) [link](https://cloud.google.com/exit-cloud) | `read` |
| <a id="r26"></a>26 | Microsoft, "Bandwidth pricing", questions and answers [link](https://azure.microsoft.com/en-us/pricing/details/bandwidth/) | `read` |
| <a id="r27"></a>27 | The Register, "Big clouds scramble as EU Data Act brings new data transfer rules", September 10, 2025 [link](https://www.theregister.com/2025/09/10/big_clouds_scramble_over_eu/) | `read` |
| <a id="r28"></a>28 | Google Cloud, "Network pricing" [link](https://cloud.google.com/vpc/network-pricing) | `read` |
| <a id="r29"></a>29 | Google Cloud, "Cloud NAT pricing" [link](https://cloud.google.com/nat/pricing) | `read` |
