<!-- NW-13.36 | deep | M -->
# Data Transfer Costs
`NW-13.36` [Cloud](../../README.md) › Cloud Cost › FinOps · about 55 minutes

In a rented cloud, data costs money when it moves. Inside one building group a gigabyte travels for nothing. On its last step to the internet it costs up to nine cents, and in between it can pass three more counters that nobody drew on the diagram. After this page you can put a price on every arrow of an architecture, find the arrow that's worth changing first, and name the line on the bill that proves it.

**Needs**: [Regions & Availability Zones](../../cloud-models/regions-availability-zones/README.md), [Internet & NAT Gateways](../../cloud-networking/internet-nat-gateways/README.md). **Leads to**: [Vendor Lock-In & Portability](../../cloud-models/vendor-lock-in-portability/README.md), [Unit Economics](../unit-economics/README.md), [Content Delivery Networks (CDNs)](../../../networking/proxies-cdns/content-delivery-networks/README.md), [Peering & Transit](../../../networking/routing/peering-transit/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 7 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">A Hat & Four Counters</a></td><td>How a hat can cost 15.5 cents before it reaches the stage</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Bill After the First Season</a></td><td>Which counter was the expensive one, and three changes that close it</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">From the Storage House to a Cloud</a></td><td>Which part of a cloud is the hall, the van and the gate</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 16 minutes</td></tr>
    <!-- Transfer Prices -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Transfer Prices</h3>
    <h8>What each border costs</h8></td>
    <td nowrap><code>TP-04</code></td><td><a href="#tp-04">Price per Path</a></td><td>Price per GB for nine paths, from the same rack to another continent</td></tr>
    <tr><td nowrap><code>TP-05</code></td><td><a href="#tp-05">Bidirectional Inter-Zone Charges</a></td><td>Why a cent between zones is two</td></tr>
    <tr><td nowrap><code>TP-06</code></td><td><a href="#tp-06">Free Transfer Exceptions</a></td><td>What is free, and the condition under which it stops being free</td></tr>
    <!-- Marola's Bill -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Marola's Bill</h3>
    <h8>Four arrows and what to do about them</h8></td>
    <td nowrap><code>TB-07</code></td><td><a href="#tb-07">Internet Egress Tiers</a></td><td>Pricing 900 TB tier by tier, before and after a CDN</td></tr>
    <tr><td nowrap><code>TB-08</code></td><td><a href="#tb-08">NAT Processing Charges</a></td><td>What remains of the NAT line after two side doors</td></tr>
    <tr><td nowrap><code>TB-09</code></td><td><a href="#tb-09">Zone-Aware Routing</a></td><td>How to keep calls in their zone, and the uneven load that follows</td></tr>
    <tr><td nowrap><code>TB-10</code></td><td><a href="#tb-10">Order of Savings</a></td><td>Five changes, sorted by what each one saves</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 23 minutes</td></tr>
    <!-- Metered Bytes -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Metered Bytes</h3>
    <h8>In slow motion</h8></td>
    <td nowrap><code>MB-11</code></td><td><a href="#mb-11">Path of One Seat Map</a></td><td>What the meters show between the tap on the phone and the finished map</td></tr>
    <tr><td nowrap><code>MB-12</code></td><td><a href="#mb-12">Header & TLS Overhead</a></td><td>How many more bytes travel than the file has, and when that matters</td></tr>
    <tr><td nowrap><code>MB-13</code></td><td><a href="#mb-13">Usage Report Rows</a></td><td>Which rows one hour of seat maps leaves on the bill</td></tr>
    <tr><td nowrap><code>MB-14</code></td><td><a href="#mb-14">Flow Records by Zone Pair</a></td><td>How to find the partner that the bill doesn't name</td></tr>
    <!-- Doors & Sizes -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Doors & Sizes</h3>
    <h8>Fewer crossings, fewer bytes</h8></td>
    <td nowrap><code>KZ-15</code></td><td><a href="#kz-15">Kafka Replication Traffic</a></td><td>How often one gigabyte of events crosses a zone, and four ways to stop it</td></tr>
    <tr><td nowrap><code>KZ-16</code></td><td><a href="#kz-16">Compression vs CPU Cost</a></td><td>At which level packing tighter costs more than it saves</td></tr>
    <!-- Bandwidth Economics -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Bandwidth Economics</h3>
    <h8>What the byte costs the seller</h8></td>
    <td nowrap><code>BE-17</code></td><td><a href="#be-17">IP Transit Pricing (95th Percentile)</a></td><td>From a price per Mbit/s to cents per GB</td></tr>
    <tr><td nowrap><code>BE-18</code></td><td><a href="#be-18">Egress Fees & Switching</a></td><td>What it costs to leave, and what the law changed since 2024</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Van, doors, gate</h8></td>
    <td nowrap><code>RC-19</code></td><td><a href="#rc-19">Geocodio, November 2025</a></td><td>How a free transfer cost $907.53 in one day</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">Grab, 2023</a></td><td>What happened when readers stopped walking to another hall</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">37signals, 2025</a></td><td>How a company carried 5 PB out of the gate, and what the gate would have cost</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 6 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>About 100 lines</h8></td>
    <td nowrap><code>BY-22</code></td><td><a href="#by-22">Transfer Calculator in Four Steps</a></td><td>How to price a diagram and rank its arrows</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Break It</a></td><td>What the bill looks like if you forget the second door</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Exercises</a></td><td>Three questions with answers that ran</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Mistakes, prices, terms, sources</h8></td>
    <td nowrap><code>RF-25</code></td><td><a href="#rf-25">What People Get Wrong</a></td><td>Seven sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Transfer Price Table</a></td><td>The same paths at three providers, each with its date</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Formulas & Glossary</a></td><td>Six sums and nine words</td></tr>
    <tr><td nowrap><code>RF-28</code></td><td><a href="#rf-28">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A storage house, a small theater and one hat. No computer needed.

<a id="id-01"></a>
## `ID-01` A Hat & Four Counters
<!-- The Idea | A scene | How a hat can cost 15.5 cents before it reaches the stage -->
The Lantern Theater has more costumes than room. So Tilda, who looks after them, rents space in a storage house near the stage. The costumes of this season hang in hall A. Older ones lie in boxes in the cellar. In hall B Bruno has his sewing room.

![A long low building with a row of red roller doors, one for each storage unit, beside an empty yard](./figures/storage-units.jpg)
*Figure 1: Storage units. The rent for the space is on the sign. What it costs to carry something out is in the small print. Photo: Mike Mozart, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0), [source](https://commons.wikimedia.org/wiki/File:Storage_Units_%2814764090798%29.jpg). Scaled down.*

Bringing boxes in is free, and the owner even lends a cart. The rest has a price per box. A box that goes out of the gate to the theater costs 9 cents. Between the halls there's a counter at each door: 1 cent when a box leaves hall A, and 1 cent more when it enters hall B. And Tilda has no key to the cellar. For people without a key there's Samir. He fetches the box, drives it around the house in his van, and takes 4.5 cents.

![The storage house cut open. Tilda stands in hall A with the costumes, Bruno in hall B with his sewing. Each hall door costs 1 cent. Below hall A lies the cellar, and Samir's van brings its boxes round for 4.5 cents each. The gate to the theater costs 9 cents](./figures/house.svg)
*Figure 2: Four counters. Two of them stand at the doors between the halls, and one drives a van.*

Each price is only a few cents, so Tilda signs. Then she needs an old hat for the evening, in its box.

![Four pictures with the bill for the hat. Samir drives the box up from the cellar for 4.5 cents. Tilda carries it out of hall A for 1 cent, because the brim is torn. It goes into hall B for 1 more cent, where Bruno mends it. Tilda carries it out of the gate for 9 cents. Together 15.5 cents](./figures/hat.svg)
*Figure 3: Tilda thought of the gate, 9 cents. The hat cost 15.5, because each counter only knows its own door.*

<a id="id-02"></a>
## `ID-02` Bill After the First Season
<!-- The Idea |  | Which counter was the expensive one, and three changes that close it -->
The season has 100 evenings. Before it began, Tilda did her sum: 40 boxes go to the stage every evening, at 9 cents, so $360. The bill says $940.

| Counter | Boxes a day | In 100 days | Price | Bill |
|---|---|---:|---:|---:|
| Samir's van | 40 from the cellar | 4,000 | 4.5 cents | $180 |
| Hall doors | 50 go over to Bruno and back, and in the afternoon once more: 4 ways each | 20,000 | 1 + 1 cent | **$400** |
| Gate, out | 40 to the stage | 4,000 | 9 cents | $360 |
| Gate, in | 40 come home | 4,000 | free | $0 |
| **Together** | | | | **$940** |

**The largest line is the one with the smallest price.** Nobody noticed the doors, because 2 cents are nothing. But 200 times a day somebody walked through them with a box. The gate, which everybody talks about, comes second.

So Tilda takes the plan of the house and writes on every arrow how many boxes go there and what they cost. Then she asks three questions. Does this box have to take this way at all? Does it have to cross the doors? Does it have to be so big?

![Three pictures with the bill of a season. Tilda finds a side door from the cellar to hall A, and the bill falls from 940 to 760 dollars. Bruno moves his sewing room into hall A, and it falls to 360. The costumes are packed flat, two boxes in one, and it falls to 180](./figures/cures.svg)
*Figure 4: One detour, one crossing, one size. What's left is what Tilda wanted to pay for: costumes on the stage.*

There's a fourth idea. The owner has a small room right next to the theater. A box may be carried there for free, and taking it out costs 8.5 cents instead of 9. With 2,000 flat boxes that saves $10 a season. It's still nice to have, because the costume is there in one minute.

<a id="id-03"></a>
## `ID-03` From the Storage House to a Cloud
<!-- The Idea |  | Which part of a cloud is the hall, the van and the gate -->
Companies rent computers and storage in the same way. The provider, for example Amazon, Microsoft or Google, has groups of buildings, and data travels between them and out to your phone. The network itself does the counting, so no box slips through. One box is now one **gigabyte**, about 300 photos from a phone. The prices are Amazon's in its oldest region, and they're the ones that Tilda paid: 4.5, 1 and 1, 9.

![The same picture as a cloud. A storage, the cellar, sends to a gateway, Samir's van, for 4.5 cents. From there the way leads to the drawing program, Tilda's hall, then for 1 plus 1 cent to the seat program, Bruno's hall, and for 9 cents to a phone, the stage](./figures/cloud.svg)
*Figure 5: A ticket shop shows a plan of the seats on a phone. The picture of the plan takes the way of the hat.*

| Word | In the storage house | In plain words |
|---|---|---|
| **Region** | the whole house | a place where a provider has several groups of buildings |
| **Zone** | a hall | one group of buildings inside the region |
| **Data transfer** | a box is carried | bytes go from one computer to another |
| **Egress** | out of the gate | data that leaves the region, usually to the internet |
| **Gateway** | Samir and his van | a machine that passes on data for computers that can't go out by themselves |
| **Bucket** | the cellar | a large, cheap storage for files |
| **Endpoint** | the side door | a direct way from your computers to the bucket |
| **Delivery network** | the small room next to the theater | storage in many cities, close to the people who look at the files |

**Where the picture stops being true.** A box that's carried away is gone from the hall. A file is copied, and the original stays, so the same file can be paid for a million times. Tilda could put everything into one hall. A shop shouldn't, because it wants to go on selling when one zone is dark, and so some doors stay in use for a good reason. And the gate has a discount: the more goes out in a month, the less the next gigabyte costs.

**Where you've met it.** Every film you stream and every photo you scroll past is somebody's egress. When an online disk lets you upload for free and limits your downloads, that's the gate. And when a phone company gives you free calls inside its own network and charges for the others, it has put a counter at a border too.

**In one breath**: in a cloud, bringing data in is free, and carrying it across a border costs a few cents per gigabyte. One file can cross four counters on its way, and each one bills only its own part. So draw the ways, write the amount and the price on each, and first remove the detours.

Which counters does a real cloud have, what does each of them charge, and which one would you change first?

# Level 2: How it works
The theater grows. Now it's Marola, a shop that sells 50 million tickets a month, and instead of 40 boxes an evening it moves millions of gigabytes. These words are enough for this level:

- **Server**: a computer that answers requests. **Service**: a program that runs on several servers and does one job.
- **Byte**: the unit of data, about one letter of text. A kB is 1,000 bytes, a MB a million, a GB (gigabyte) a billion, a TB 1,000 GB, a PB 1,000,000 GB.
- **Request**: one question to a server, for example for one picture.
- **Private network**: the servers of a company can reach each other in it, and the internet can't reach them. At Amazon it's called a VPC.
- **NAT gateway**: lets servers of the private network call out, and brings back the answers. NAT means network address translation. It's Samir.
- **Internet gateway**: the gate itself. It connects the private network with the internet, and the data that leaves through it is egress.
- **Address**: the number under which a server is reached. A private address only works inside the private network, a public one from everywhere.
- **Endpoint**: a direct way from the private network to a service of the provider. A **gateway endpoint** is only an entry in the route table, for the bucket and for one of the databases, and it's free. An **interface endpoint** is an address of its own for most other services, and costs a little per hour and per GB.
- **CDN**: a content delivery network, the delivery network of Level 1. Each city where it keeps copies is an **edge**.
- **[Kafka](../../../distributed-systems/brokers/apache-kafka/README.md)**: a system that passes on streams of messages between programs.
- **Route table**: a list that says which way data takes, by destination.
- **Hub**: a central router that connects many private networks of one company.
- **Meter**: where the provider counts bytes for the bill. It's the counter at the door.

![The parts. The bucket sends through the NAT gateway, number 1, to the renderer in zone a. From there data goes to the seat service in zone b, number 2, and through the internet gateway to a phone in Lisbon, number 3. A dashed way leads from the bucket through an endpoint to the renderer for free. A CDN edge can serve the phone directly, number 4](./figures/parts.svg)
*Figure 6: The numbers are meters. Everything without a number is free.*

The way of one seat map, today:

1. A phone in Lisbon asks for the map of an arena. The request comes in, and inbound is free.
2. The **seat service** in zone b takes it and asks the **renderer** in zone a, a program that draws maps.
3. The renderer loads the data from the **bucket**. It's in the same region, but the only route leads through the **NAT gateway**. Meter 1.
4. The finished map goes back from zone a to zone b. Meter 2 counts twice, once at each side.
5. It leaves the region for Lisbon. Meter 3.

## Reference shop
These are the arrows of Marola in a month. The prices are list prices of Amazon Web Services (AWS) in Virginia, the region us-east-1.

| Arrow | Volume per month | Price per GB | Cost, calc | Origin of the volume |
|---|---:|---:|---:|---|
| Region to the internet | 900 TB | 0.09 falling to 0.05 | $48,891 | set |
| Between zones | 2,500 TB | 0.01 on each side | $50,000 | set |
| Through NAT gateways | 450 TB | 0.045 | $20,250 | set |
| Through the hub | 60 TB | 0.02 | $1,200 | set |
| Hours: 3 NAT gateways, 80 connections to the hub | 730 h | 0.045 and 0.05 per hour | $3,019 | set |
| **Together** | | | **$123,360** | |
| Seat map | 1.4 MB, 150 million views | | | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. A month has 730 hours. Marola's whole cloud bill is $1,000,000, so transfer is 12 % of it.

![Bars. Internet 48,891 dollars, Kafka 18,000, service calls 16,000, NAT to the bucket 13,500, database replicas 10,000, network balancer 6,000, and four smaller ones](./figures/bill.svg)
*Figure 7: The internet is the longest bar, but the four arrows between zones together are longer: 18,000 + 16,000 + 10,000 + 6,000 = 50,000. Computed by build/step2.py.*

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)

<a id="tp-04"></a>
## `TP-04` Price per Path
<!-- Transfer Prices | What each border costs | Price per GB for nine paths, from the same rack to another continent -->
In the storage house the price didn't depend on how far a box was carried, only on the doors. A cloud works the same way. The provider asks two things about a byte: which border does it cross, and who handles it on the way?

![Bars in cents per GB: same zone 0, bucket in the same region 0, Ohio 1, another zone 2, Tokyo 2, another network by hub 2, through NAT 4.5, internet above 150 TB 5, internet in the first 10 TB 9](./figures/price.svg)
*Figure 8: The next zone, a few kilometers away, costs as much as Tokyo and twice as much as Ohio. Source: price list of AWS, December 16, 2026 [[1]](#r1).*

| # | Path from a server in us-east-1 | $ per GB | 1 TB | Who pays |
|---:|---|---:|---:|---|
| 1 | same zone, private address | 0 | 0 | nobody |
| 2 | bucket in the same region, through a gateway endpoint | 0 | 0 | nobody |
| 3 | another AWS service, through an interface endpoint | 0.01 | $10 | owner of the endpoint, plus hours |
| 4 | Ohio (us-east-2) | 0.01 | $10 | sender |
| 5 | another zone | 0.01 + 0.01 | $20 | each side its half |
| 6 | Ireland, Frankfurt, Tokyo, São Paulo | 0.02 | $20 | sender |
| 7 | another private network, through the hub | 0.02 | $20 | sender |
| 8 | through a NAT gateway, before any border | 0.045 | $45 | owner of the gateway, plus hours |
| 9 | the internet | 0.09 to 0.05 | $90 to $50 | sender |

- **The direction counts.** Virginia to Tokyo is 0.02, Tokyo to Virginia is 0.09. The region that sends sets the price.
- **Prices add up along the way.** Lines 5, 8 and 9 together are the hat: 0.02 + 0.045 + 0.09 = $0.155 per GB. For Marola the gate is already at 5 cents, so its next gigabyte costs $0.115 on this way.

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)[[4]](#r4)

<a id="tp-05"></a>
## `TP-05` Bidirectional Inter-Zone Charges
<!-- Transfer Prices |  | Why a cent between zones is two -->
Tilda's box was counted at the door of hall A and again at the door of hall B. AWS does the same. The list says $0.01 per GB, and the bill comes out at twice that, because each server has its own meter for bytes in and bytes out.

```mermaid
flowchart LR
    A["Renderer, zone a<br/>meter: 1 GB out, $0.01"] -->|"1 GB"| B["Seat service, zone b<br/>meter: 1 GB in, $0.01"]
```
*Figure 9: One gigabyte crosses one border, and two meters count it. Together that's 2 cents.*

- **AWS says it directly**: for each metered resource you see two such lines for a transfer inside the region, one for each direction.
- **Two teams pay.** If the servers belong to different accounts, each side finds its cent on its own bill. The receiver pays for traffic that it may not have asked for. How to divide that fairly is the subject of [Cost Allocation & Showback](../cost-allocation-showback/README.md).
- **It isn't the same everywhere.** Google charges 1 cent per GiB, to the sender alone. Microsoft's documentation says that traffic between zones is free, while its price list still has a meter for it. [RF-26](#rf-26) has the comparison.

Sources: [[1]](#r1)[[5]](#r5)[[10]](#r10)[[12]](#r12)[[28]](#r28)

<a id="tp-06"></a>
## `TP-06` Free Transfer Exceptions
<!-- Transfer Prices |  | What is free, and the condition under which it stops being free -->
"Bringing in is free" was true at the gate, and Samir still took his 4.5 cents behind it. Every free way has a condition. The expensive surprises come from missing it.

| Free | Stops being free when |
|---|---|
| inbound from the internet | it comes in through a NAT gateway: 0.045 per GB, in both directions |
| same zone | the servers use public addresses to talk: then it's billed like another zone |
| first 100 GB out per month | you count per service or region: it's one allowance for all of them. Only Amazon's CDN has its own: 1 TB and 10 million requests |
| bucket to a server in the same region | the route leads through NAT, or the bucket is in another region |
| bucket or server to Amazon's CDN | never for this step, but the CDN bills the way to the viewer |
| Application Load Balancer, which spreads requests over zones | you use the Network Load Balancer across zones: that one pays |
| copies between the servers of Amazon's managed Kafka | your own programs read and write across zones |
| hub and interface endpoints across zones, since April 2022 | their processing charge of 0.02 or 0.01 stays |

A load balancer is a service that spreads requests over servers. Kafka gets its own topic in Level 3.

Sources: [[1]](#r1)[[2]](#r2)[[7]](#r7)[[8]](#r8)[[9]](#r9)[[11]](#r11)[[14]](#r14)[[42]](#r42)

<a id="tb-07"></a>
## `TB-07` Internet Egress Tiers
<!-- Marola's Bill | Four arrows and what to do about them | Pricing 900 TB tier by tier, before and after a CDN -->
The gate gets cheaper with volume, but only for the next box and not for those before it. It works like income tax: each gigabyte costs what its tier says. So "nine cents" is wrong for a large customer, and "five cents" is wrong for a small one.

![Four falling curves of the average price per GB over the monthly volume. Google starts at 11 cents, AWS and Azure near 9 and lie on each other, the CDN of AWS falls lowest. At 900 TB AWS is marked with 5.43 cents](./figures/tiers.svg)
*Figure 10: The average falls slowly, because the expensive first tiers stay in it. Computed by paths.py from the price lists of December 2026.*

| Tier, GB | Region, $ per GB | GB of Marola | $ | CDN, $ per GB | GB of Marola | $ |
|---|---:|---:|---:|---:|---:|---:|
| 0 to 10,240 | 0.090 | 10,240 | 921.60 | 0.085 | 10,240 | 870.40 |
| to 51,200 | 0.085 | 40,960 | 3,481.60 | 0.080 | 40,960 | 3,276.80 |
| to 153,600 | 0.070 | 102,400 | 7,168.00 | 0.060 | 102,400 | 6,144.00 |
| to 512,000 | 0.050 | 358,400 | 17,920.00 | 0.040 | 358,400 | 14,336.00 |
| above | 0.050 | 388,000 | 19,400.00 | 0.030 | 388,000 | 11,640.00 |
| **900,000** | average 0.0543 | | **48,891.20** | average 0.0403 | | **36,267.20** |

- **The CDN is cheaper per GB, but it also bills requests**: $1 per million over HTTPS for viewers in the US, $1.20 in Europe. This page counts all of Marola's at the US price. If all were in Europe, it would be $900 a month more. At 71 kB per file both ways cost the same. Below that size, moving traffic to this CDN at list price costs more than it saves. Marola's files have 200 kB on average (set), so $4,500 of the $12,624 go into requests, and $8,124 remain. The free terabyte and the free requests of the CDN are left out. They're worth less than $100.
- **There are also fixed prices without a meter.** Amazon's CDN sells monthly plans, and the largest listed one ends at 600 TB. Marola is too big for it.
- **What is a gigabyte?** It can mean a billion bytes (10⁹), or 1,073,741,824 (2³⁰, a round number for computers), which is 7 % more. AWS uses the larger one for stored bytes. If transfer is counted the same way, Marola's 900 x 10¹² bytes are 838,190 GB and cost $45,801. This page takes 1 GB as 10⁹ bytes, the careful side.
- **Nobody large pays the list.** Above some hundred terabytes a month you can negotiate. Those prices aren't public.

Sources: [[1]](#r1)[[12]](#r12)[[13]](#r13)[[14]](#r14)[[28]](#r28)[[42]](#r42)[[43]](#r43)

<a id="tb-08"></a>
## `TB-08` NAT Processing Charges
<!-- Marola's Bill |  | What remains of the NAT line after two side doors -->
Samir drove boxes around the house because nobody had unlocked the side door. In a new private network it's the same: servers reach even the provider's own services through the NAT gateway, until somebody adds another route. A team that only reads its own bucket then pays 4.5 cents per GB for data that never leaves the region.

| Destination | TB (set) | Through NAT | New way | After |
|---|---:|---:|---|---:|
| Bucket | 300 | $13,500 | gateway endpoint: no charge per GB, none per hour | $0 |
| Queue service, which hands jobs from one program to the next | 60 | $2,700 | interface endpoint: 0.01 per GB, 3 zones x about $0.01 x 730 h | $622 |
| The real internet | 90 | $4,050 | stays | $4,050 |
| 3 gateways x 0.045 x 730 h | | $99 | stay | $99 |
| **Together** | **450** | **$20,349** | | **$4,770** |

The side door is one command, and it puts one entry into the route table:

```bash
aws ec2 create-vpc-endpoint --vpc-id vpc-0a17c3 --service-name com.amazonaws.us-east-1.s3 \
    --route-table-ids rtb-0a41 rtb-0b41 rtb-0c41
```

It says: give the private network `vpc-0a17c3` a direct way to the bucket service, called `s3` at AWS, and write it into these three route tables, one for each zone. The programs change nothing.

- **Connections that are open break off.** The routes switch at once. Transfers that are running aren't resumed. Do it when nothing important runs, and test that your programs connect again.
- **Look at the bucket's rules first.** If one of them allows only the address of the NAT gateway, requests are refused after the change, because now they come from private addresses.
- **It works for buckets of the same region**, and only from inside this private network. A server in another network or office can't use it.
- **Program images come from a bucket too.** Before a server can start a program, it loads the program as a file from a store, the registry. AWS's registry keeps these files in S3. So the free endpoint takes most of those bytes as well.
- **An interface endpoint has hours.** 3 x 0.01 x 730 = $21.90 a month, and it saves 0.045 - 0.01 = 0.035 per GB. So it pays from 21.90 / 0.035 = 626 GB a month (calc).

Sources: [[2]](#r2)[[4]](#r4)[[38]](#r38)[[40]](#r40)

<a id="tb-09"></a>
## `TB-09` Zone-Aware Routing
<!-- Marola's Bill |  | How to keep calls in their zone, and the uneven load that follows -->
Bruno's move into hall A closed both doors. For services it means: ask a copy of the service in your own zone. A balancer that picks any of three zones sends two calls out of three across a border. If it prefers its own zone, the charge disappears. But now each zone carries the load of its own callers.

![Bars per zone. With any zone all pods have load 1.0. With the own zone first, pods in zone a have 1.8 and those in b and c 0.6](./figures/zones.svg)
*Figure 11: The mean is still 1.0, and zone a is close to breaking. The shares of the callers are set, the sum by hand is below.*

By hand, for zone a: 60 % of the callers meet 4 of 12 pods, so 0.60 / (4 / 12) = 1.8. A pod is one running copy of a service. In Kubernetes, the system that starts pods and spreads calls over them, it's one line:

```yaml
kind: Service
spec:
  trafficDistribution: PreferSameZone    # older name: PreferClose
```

- **It's a preference.** If the zone has no healthy pod, the call goes to another zone.
- **What breaks first is the automatic scaling**, the program that starts more pods when they're busy. It looks at the average, sees 1.0, and adds nobody while zone a runs at 1.8. Scale each zone by itself.
- **When does an extra pod pay?** Clouds rent out computing power in units called vCPU, often half a core of a processor. One costs about $0.048 an hour. A pod with 4 of them costs 4 x 0.048 x 730 h = $140.16 a month. That buys 140.16 / 0.02 = 7,008 GB between zones, a steady 21 million bits a second (Mbit/s, 8 bits are a byte). If the pod keeps more than that at home, add it.
- **For Marola**: 800 TB of calls cross. Keeping three quarters of them at home (set) saves 600,000 x 0.02 = $12,000 a month.

Sources: [[1]](#r1)[[15]](#r15)

<a id="tb-10"></a>
## `TB-10` Order of Savings
<!-- Marola's Bill |  | Five changes, sorted by what each one saves -->
Everybody looks at the gate first, because its price is the famous one. Tilda's order was better: first the detour, then the doors, then the size, and the room next to the theater last. Marola's diagram gives the same order.

![Pillars. Today 123,360 dollars. Endpoints save 15,578, Kafka 14,571, calls in the zone 12,000, compressed seat maps 8,158, the CDN 4,861. After that 68,192 remain](./figures/waterfall.svg)
*Figure 12: The first three changes don't touch the internet at all. Computed by build/step3.py.*

| Change | Saves per month | Work | What can go wrong |
|---|---:|---|---|
| 1. Endpoints for bucket and queue | $15,578 | route table, one endpoint | open connections break once, bucket rules tied to an address |
| 2. Kafka: read nearby, compress ([KZ-15](#kz-15)) | $14,571 | settings of servers and programs | messages arrive slightly later |
| 3. Calls prefer their zone | $12,000 | one line per service, scaling per zone | uneven load |
| 4. Compress the seat maps | $8,158 | a setting of the web server | processor time, see [KZ-16](#kz-16) |
| 5. Internet through the CDN | $4,861 | rules for the cache, tests | old content on phones |

Together $55,168, which is 45 % of the transfer bill and 5.5 % of the whole bill. Number 4 by hand: 150 million maps of 1.4 MB, or 1.4503 MB with the address labels on each packet ([MB-12](#mb-12)), are 217,543 GB. Shrunk to a quarter (set), 163,157 GB fewer go out at 0.05.

- **The order changes the sums.** Alone, the CDN would save $8,124. After compression fewer gigabytes are left to save on, so it's $4,861.
- **Not on the list: the copies of the database, $10,000.** They're why Marola goes on selling when a zone is dark. That arrow is worth its money, see [Regions & Availability Zones](../../cloud-models/regions-availability-zones/README.md).
- **For your own system**: write the monthly volume on every arrow and multiply it by the sum of all meters on its way, not by the last one. Then ask Tilda's three questions.

We've trusted the list so far. What does the provider really count, where does it write it down, and how do you find the arrow when the bill only says "2,500,000 GB, regional"?

Sources: [[1]](#r1)[[2]](#r2)[[4]](#r4)[[13]](#r13)

# Level 3: Under the hood
One seat map with a clock and a meter, the rows it leaves on the bill, and the reasons behind the prices.

<a id="mb-11"></a>
## `MB-11` Path of One Seat Map
<!-- Metered Bytes | In slow motion | What the meters show between the tap on the phone and the finished map -->
The hat went up from the cellar with Samir, through door A, through door B, and out of the gate. Here is the same way with a seat map of 1.4 MB. The times are **set**, the sums are computed.

| Set for this run | Value |
|---|---|
| One way between Virginia and Lisbon | 45 ms |
| A call there and back | 0.25 ms inside a zone, 0.75 ms between zones |
| Bucket, until the first byte | 30 ms |
| Links inside the region, the phone's link | 5 Gbit/s, 50 Mbit/s |
| Drawing the map | 20 ms |

![Slow motion in nine steps. The phone's request reaches zone b at 45 ms and zone a at 45.38 ms. The bucket sends from 75.38 ms. At the NAT gateway the meter jumps to 65.26 dollars per million views, at the zone border to 94.27, and at the region's edge to 166.78. The phone has the map at 377.44 ms](./figures/journey.svg)
*Figure 13: The meter runs for 23 ms in the middle, while the phone still waits. Computed by journey.py.*

| ms | What happens | Meter, $ per million views |
|---:|---|---:|
| 0.00 | the phone asks | 0 |
| 45.00 | the request is in zone b, inbound is free | 0 |
| 45.38 | the renderer in zone a has it and asks the bucket | 0 |
| 75.38 | the bucket starts to send, inside the region that's free | 0 |
| 77.70 | the bytes are through the **NAT gateway** | + 65.26 |
| 97.70 | the map is drawn | 65.26 |
| 100.39 | **out of zone a, into zone b** | + 14.50 + 14.50 |
| 100.39 | the first bytes **leave the region** | + 72.51 |
| 377.44 | the phone has the whole map | **166.78** |

By hand: 1.4503 MB x 1 million = 1,450.3 GB. Times 0.045 is 65.26, times 0.01 is 14.50, times 0.05 is 72.51. The network waits for the last byte of the file at each station. Real programs pass on the first bytes earlier, which changes the clock and not the meter. The program adds before it rounds, so a sum of the rounded rows can miss it by a cent.

If the CDN has the map at its edge in Lisbon, the same phone sees this:

| ms | What happens | Meter |
|---:|---|---:|
| 5.00 | the request reaches the edge, which has the map | + 43.51 for the bytes, + 1.20 for a million requests at the price of Europe |
| 242.05 | the phone has the whole map | **44.71** |

- **The detour costs more time than you'd guess, and more money than time.** Going back to Virginia costs this phone 135 ms, and the meter 122 dollars per million.
- **The first viewer pays the long way.** The CDN has to get the map once. If each map is seen thousands of times, that share is lost in the rounding. If each is seen twice, it isn't.

Sources: [[1]](#r1)[[2]](#r2)[[13]](#r13)

<a id="mb-12"></a>
## `MB-12` Header & TLS Overhead
<!-- Metered Bytes |  | How many more bytes travel than the file has, and when that matters -->
Tilda's hat weighs 100 grams and its box 300. The box is counted. On a network each packet carries at most 1,448 bytes of content behind 52 bytes of headers: 20 for the address (IPv4) and 32 for the order of the packets (TCP with time stamps). Encryption (TLS 1.3) adds 22 bytes for each record of up to 16,384 bytes.

| Content of a message | On the wire | More |
|---:|---:|---:|
| 100 bytes | 174 | 74 % |
| 1,000 bytes | 1,074 | 7.4 % |
| 16,000 bytes | 16,646 | 4.0 % |
| 1.4 MB | 1,452,280 | 3.7 % |

(**calc**, `journey.py`, without the confirmations that travel back.)

- **Small messages are the expensive ones.** 100 bytes from one service to another travel as 174. Ten of them sent together make 1,074 instead of 1,740. What devices send in from the internet is free, so there it matters only on a way with a processing charge.
- **Inside the cloud, packets can be larger**, up to 9,001 bytes on AWS. Then headers are 0.6 % of the content instead of 3.6 %. On the way to the internet it's 1,500 again.
- **Does the bill count the headers?** The price pages that were opened for this page don't say it. Plan with the wire size, and compare one day of your own flow records with the bill.

<a id="mb-13"></a>
## `MB-13` Usage Report Rows
<!-- Metered Bytes |  | Which rows one hour of seat maps leaves on the bill -->
Tilda's bill had one line per counter. AWS's Cost and Usage Report has one row per meter and hour. On average 298 GB of seat maps pass each hour, and if one renderer and one seat server did it all, these rows would appear. The column names and usage types are AWS's, the amounts are Marola's:

```text
line_item_usage_start_date  line_item_usage_type          line_item_resource_id   usage_amount  unblended_rate  unblended_cost
2026-12-22 15:00            NatGateway-Bytes              ...natgateway/nat-0a41         298.0           0.045           13.41
2026-12-22 15:00            DataTransfer-Regional-Bytes   i-0re4d (renderer)             298.0           0.010            2.98
2026-12-22 15:00            DataTransfer-Regional-Bytes   i-0b17e (seat service)         298.0           0.010            2.98
2026-12-22 15:00            DataTransfer-Out-Bytes        i-0b17e (seat service)         298.0           0.050           14.90
```

(The last three names begin with `line_item_` too.) The four rows are the four counters of the hat: 13.41 + 2.98 + 2.98 + 14.90 = $34.27 for this hour. Over 730 hours that's 150 million views at $166.78 per million.

| Usage type | Which arrow it was |
|---|---|
| `DataTransfer-Regional-Bytes` | between zones, one row for each side |
| `DataTransfer-Out-Bytes` | to the internet |
| `USE1-USE2-AWS-Out-Bytes` | Virginia to Ohio. The receiver has a row `USE2-USE1-AWS-In-Bytes` at no charge |
| `NatGateway-Bytes`, `NatGateway-Hours` | through the NAT gateway, and its hours |

In other regions a prefix stands in front, such as `USE2-DataTransfer-Regional-Bytes` for Ohio. No prefix means Virginia.

**The rows never name the partner.** The second and third row are the two ends of one arrow, and nothing on them says so. Since autumn 2026 AWS can at least split a NAT gateway by its callers. This is the sample from its guide, one hour with 22 GB at an example price of $0.05 [[35]](#r35):

| Row | `ResourceId` | `UnblendedCost` | `SplitCost` | `SplitUsage` |
|---|---|---:|---:|---:|
| NAT gateway | `...natgateway/nat-0123456789abcdef0` | 1.10 | 0 | |
| Instance 1 | `i-1234567890abcdef0` | 0 | 0.25 | 5 |
| Instance 2 | `i-abcdef01234567890` | 0 | 0.75 | 15 |
| Unattributed | `...natgateway/nat-0123456789abcdef0` | 0 | 0.10 | 2 |

- **Add one of the two cost columns, never both.** Otherwise the 1.10 counts twice.
- **An empty resource is no error.** AWS's own column description says that the field can be blank for data transfer. Then the usage type is all you have.
- **A quick test for the side door**: compare `NatGateway-Bytes` with `DataTransfer-In-Bytes` plus `DataTransfer-Out-Bytes`. If the first is much larger, the gateway is busy with AWS's own services and not with the internet.

Sources: [[5]](#r5)[[35]](#r35)[[36]](#r36)[[39]](#r39)

<a id="mb-14"></a>
## `MB-14` Flow Records by Zone Pair
<!-- Metered Bytes |  | How to find the partner that the bill doesn't name -->
Tilda stood at the door for a day and wrote down who came through. The cloud's version is a flow record: a line for each conversation that a network card had in about a minute. Two samples from AWS's guide [[37]](#r37):

```text
2 123456789010 eni-1235b8ca123456789 172.31.16.139 172.31.16.21 20641 22 6 20 4249 1418530010 1418530070 ACCEPT OK

- eni-1235b8ca123456789 10.0.1.5 10.0.0.220 10.0.1.5 203.0.113.5
```

The first has the standard fields: version, account, network card, from, to, port from, port to, protocol 6 (TCP), **20 packets, 4,249 bytes**, start, end, decision, status. The second was written at a NAT gateway with chosen fields: machine, card, `srcaddr`, `dstaddr`, `pkt-srcaddr`, `pkt-dstaddr`. The packet goes to the gateway's address 10.0.0.220, but its real destination is 203.0.113.5 on the internet. That's the pair that finds detours.

Addresses alone don't say "zone". A list of the subnets does, because each subnet lies in one zone. So join the records with that list twice, once for each end. `flows.py` builds a small month of Marola, 1 MB for each TB, and asks:

```text
$ python3 flows.py
SELECT MIN(srcport, dstport) AS port, SUM(bytes) / 1e6 AS tb
FROM flow
JOIN subnet s ON s.prefix = rtrim(srcaddr, '0123456789')
JOIN subnet d ON d.prefix = rtrim(dstaddr, '0123456789')
WHERE s.zone <> d.zone AND "flow-direction" = 'egress'
GROUP BY 1 ORDER BY 2 DESC

port 9092     900 TB  $ 18,000  Kafka
port 8080     800 TB  $ 16,000  service calls
port 5432     500 TB  $ 10,000  database replicas
port 443      300 TB  $  6,000  network balancer
together     2500 TB  $ 50,000
without the filter on the direction: 5,000 TB
by dstport alone the four services would show 244 TB of 2,500
```

- **A conversation has two directions.** A request goes to port 8080, and the answer comes from port 8080 to a random high port of the caller. The answers are most of the bytes. So the query takes the smaller of the two ports, which is the service's as long as the random ones begin at 32,768, the usual setting of Linux. By the destination port alone it would see only a small part, as the last line shows.
- **The filter on `flow-direction` isn't a detail.** Both network cards record the same bytes. Without it every gigabyte is there twice. It's the same doubling as on the bill, so 5,000 TB x 0.01 is right and 5,000 x 0.02 is wrong.
- **The port names the conversation**: 9092 is Kafka, 5432 is PostgreSQL. In a cluster many services share 8080, so there you need the address of the pod.
- **To find a missing side door**, take the records of the gateway's own network card and group them by `pkt-src-aws-service` and `pkt-dst-aws-service`. If `S3`, the name of AWS's bucket service, stands at the top, the endpoint is missing.
- **The records cost money too.** Take one normal day and not the whole year. Their fields belong to [Flow Logs](../../../networking/network-troubleshooting/flow-logs/README.md).

Sources: [[6]](#r6)[[37]](#r37)

<a id="kz-15"></a>
## `KZ-15` Kafka Replication Traffic
<!-- Doors & Sizes | Fewer crossings, fewer bytes | How often one gigabyte of events crosses a zone, and four ways to stop it -->
Imagine that each costume needs a copy in the other halls, and three people want to see it, each in a hall of their own choice. That's Kafka. A program writes a message to the **leader**, one server that's responsible for it. Two more servers in the other zones fetch a copy. Then groups of readers fetch it as well, by default all from the leader.

![Stacked bars of gigabytes over a border for each gigabyte written. Default 4.67: producers 0.67, copies 2, readers 2. Reading nearby 2.67. With compression 0.89](./figures/kafka.svg)
*Figure 14: With three groups of readers, reading crosses as often as copying. And it's the part that nobody needs. Computed from the table below.*

By hand, for 3 zones: a writer sits in another zone than its leader two times out of three, 0.67. Two copies cross, 2. Each of 3 groups reads two thirds from elsewhere, 3 x 0.67 = 2. Together 4.67 GB, or 9.3 cents for each gigabyte written.

| Setup | Write | Copy | Read | GB crossing | $ per GB written |
|---|---:|---:|---:|---:|---:|
| default | 0.67 | 2 | 2 | 4.67 | 0.0933 |
| readers take the copy in their zone | 0.67 | 2 | 0 | 2.67 | 0.0533 |
| the same, writers compress 3 times (set) | 0.22 | 0.67 | 0 | 0.89 | 0.0178 |
| Amazon's managed Kafka, read nearby | 0.67 | free | 0 | 0.67 | 0.0133 + service |
| messages kept in a bucket, everybody in the own zone | 0 | 0 | 0 | 0 | 0.0013 for requests |

- **Three settings** make the second row. Each server says in which zone it is (`broker.rack`) and gets a selector that compares zones (`replica.selector.class` with the value `org.apache.kafka.common.replica.RackAwareReplicaSelector`). Each reader says where it is (`client.rack`), with the same word. At AWS use zone IDs such as `use1-az1`: the name us-east-1a can mean another place in another account.
- **The price is time.** A copy hears of a message later than its leader. [Grab measured](#rc-20) up to half a second.
- **The bucket version** waits until an object is written before a message counts as safe. That's fine for logs and bad for a payment. The row assumes objects of 4 MB: 250 for each GB, at $0.005 per 1,000 writes.
- **For Marola**: 900 TB / 4.67 = 193 TB written per month. Rows two and three save $7,714 + $6,857 = $14,571. Kafka itself is in [Apache Kafka](../../../systems/apache-kafka/README.md).

Sources: [[1]](#r1)[[11]](#r11)[[14]](#r14)[[16]](#r16)[[31]](#r31)

<a id="kz-16"></a>
## `KZ-16` Compression vs CPU Cost
<!-- Doors & Sizes |  | At which level packing tighter costs more than it saves -->
Two hats fit in one box, if somebody takes the time to pack them. The time isn't free either. A vCPU costs $0.048 an hour, so a second costs 0.0013 cents. The question is how many of those seconds a smaller gigabyte is worth.

It depends on how many counters come after the packing. Marola sends 10 TB of log lines a month to a company that watches its systems (set). The line in the diagram is one arrow, and the bill has four:

| Counter | $ per GB | 10 TB raw | Packed 5.11 times |
|---|---:|---:|---:|
| from zone a to a collector in zone b | 0.020 | $200 | $39 |
| hub, to the network with the exit | 0.020 | $200 | $39 |
| NAT gateway | 0.045 | $450 | $88 |
| internet, last tier | 0.050 | $500 | $98 |
| **Together** | **0.135** | **$1,350** | **$264** |

Pack in the program that writes the lines, before the first counter. If the collector does it, the first line stays at $200. Now the measurement, on one core of an Apple M1 Max, with 41 MB of generated log lines:

```text
$ python3 zstd_cost.py
41.0 MB of log lines in 40 blocks of 1 MiB, one thread, zstd 1.6.0
codec     ratio  comp MB/s  decomp MB/s
gzip 6    4.576       58.6        865.4
zstd -5   2.616      871.8       1665.9
zstd 1    4.812      574.3       1306.8
zstd 3    4.542      375.2       1332.5
zstd 6    4.913      119.7       1486.4
zstd 9    5.109       84.0       1580.2
zstd 12   5.188       47.7       1592.8
zstd 15   5.250       20.5       1691.0
zstd 19   5.709        3.7       1680.5

total cents per GB of raw logs: CPU + transfer, a vCPU as fast as this core / half as fast
codec       $0.02/GB        $0.05/GB        $0.135/GB
none      2.000/ 2.000    5.000/ 5.000   13.500/13.500
gzip 6    0.460/ 0.483    1.115/ 1.138    2.973/ 2.996
zstd -5   0.766/ 0.768    1.913/ 1.914    5.162/ 5.163
zstd 1    0.418/ 0.420    1.041/ 1.044    2.808/ 2.810
zstd 3    0.444/ 0.447    1.104/ 1.108    2.976/ 2.979
zstd 6    0.418/ 0.429    1.029/ 1.040    2.759/ 2.770
zstd 9    0.407/ 0.423    0.994/ 1.010    2.658/ 2.674
zstd 12   0.413/ 0.441    0.992/ 1.020    2.630/ 2.658
zstd 15   0.446/ 0.511    1.018/ 1.083    2.637/ 2.702
zstd 19   0.708/ 1.065    1.233/ 1.590    2.722/ 3.079
```

Each pair of totals is for a core as fast as this one, and for one half as fast, as a rented one may be.

- **The first level is almost free money.** Level 1 of zstd, a common packing method, takes about 2 seconds for a gigabyte. That's 0.002 to 0.003 cents, and it removes 79 % of the bytes.
- **After about level 9 it hardly pays.** Between zones, at 2 cents, level 9 wins on the fast core, and on the slow one level 1 is as good. With four counters, at 13.5 cents, the best is level 12. A few thousandths of a cent are less than the difference between two runs, so read it as a region and not as a point. Level 19 never wins.
- **Level 3 packs worse than level 1 here.** A third of each line is a random number, and the rest repeats regularly because it's generated. Real lines give other ratios, so run the program on yours.
- **Don't pack twice.** JPEG photos, films and encrypted data don't get smaller. [Step 4](#by-22) shows it.

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)

<a id="be-17"></a>
## `BE-17` IP Transit Pricing (95th Percentile)
<!-- Bandwidth Economics | What the byte costs the seller | From a price per Mbit/s to cents per GB -->
What does the owner of the storage house pay for the street? Networks buy bandwidth like a pipe: a price per Mbit/s and month, however much flows. That's called **transit**. Clouds sell it like water, by the gigabyte. To compare the two you need one conversion and an assumption, and the assumption decides the answer.

![At night on a street in Manhattan lies a heap of thin black cable, about waist high. Two workers with helmets and safety vests feed it into a manhole beside a truck](./figures/cable.jpg)
*Figure 15: One cable with 1,728 glass fibers goes under a street in Manhattan. The expensive part is the street and the people, and it's the same for one gigabyte or a million. Photo: Stealth Communications, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:Stealth_Fiber_Crew_installing_fiber_cable_underneath_the_streets_of_Manhattan.jpg). Scaled down.*

```text
1 Mbit/s for a month   10^6 / 8 bytes x 3,600 s x 730 h = 328.5 GB
price of the pipe      $0.08 per Mbit/s and month: weighted median, 100 Gbit/s ports, key cities, Q2 2026
full pipe              0.08 / 328.5 = $0.000244 per GB = 0.024 cents
```

| Average use of the pipe | Cents per GB | List price of 5 cents is | List price of 9 cents is |
|---:|---:|---:|---:|
| 100 % | 0.024 | 205 times | 370 times |
| 40 % | 0.061 | 82 times | 148 times |
| 20 % | 0.122 | 41 times | 74 times |

So "80 times" and "370 times" can both be right. Always ask for the use and the tier. Cloudflare published such a comparison in 2021 and assumed 20 %, the low end of what it called reasonable. It sells a competing service.

The seller of transit doesn't bill the average. Every five minutes it notes the speed. At the end of the month it strikes out the highest 5 % of the notes, 36 hours, and the next one is the bill: the **95th percentile**.

![The day of Marola's traffic, low at three in the night, high at three in the afternoon. A line at 2.74 Gbit/s marks the average, another at 4.53 what's billed](./figures/p95.svg)
*Figure 16: The bill follows the busy hours and not the volume. Computed by paths.py from Marola's daily curve.*

By hand: 4,531 Mbit/s x $0.08 = $362 a month, for the same 900 TB that cost $48,891 at the gate. What the $362 leaves out is a second carrier, routers, optics, protection against attacks, the network between the buildings, and people. Transit is a lower limit for the seller's cost, not the cost. What AWS really pays isn't public.

How networks exchange traffic without paying each other is in [Peering & Transit](../../../networking/routing/peering-transit/README.md).

Sources: [[1]](#r1)[[17]](#r17)[[18]](#r18)

<a id="be-18"></a>
## `BE-18` Egress Fees & Switching
<!-- Bandwidth Economics |  | What it costs to leave, and what the law changed since 2024 -->
Suppose Tilda wants to move to another storage house. All boxes go through the gate once, at 9 cents. For a company with 3 PB in a bucket that's about $154,000 at list price: 11,571 for the first 153,600 GB, and 2,846,400 x 0.05 = 142,320. It has to be paid before the new place does any work. The British competition authority found in July 2025 that such fees reduce the ability and the incentive to switch, or to use several clouds.

| Date | What applies |
|---|---|
| January 11, 2024 | the EU Data Act is in force. Its Article 29 names this day as the start of the time in which switching charges may not exceed the provider's direct cost |
| 2024 | AWS, Google and Azure waive the fee for customers who leave |
| September 10, 2025 | Google: transfer between clouds used in parallel at no cost, in the EU and the UK, on request |
| September 12, 2025 | the Data Act applies, so the cap can be enforced |
| March 2026 | AWS and Microsoft announce lower fees for using several clouds, in talks with the British authority. In October it lists transfer at cost for customers in the UK as done |
| **January 12, 2027** | **no switching charges at all in the EU** (Article 29) |

| | Leaving | Two clouds in parallel |
|---|---|---|
| Data Act | free from January 12, 2027 | at most the cost of the egress (Article 34) |
| AWS | credits on request, worldwide, for all data or for all data of one service. The account may stay open, the data there has to be deleted. Outside the EU 180 days to finish (October 2026) | on request, reduced rates for EU customers and at cost for UK customers |
| Google | free after an exit notice, for a whole service | free in the EU and the UK, metered separately |
| Azure | free, as a credit on request | at cost for the EU and the UK, on request |

- **Leaving and using two are different cases.** January 12 changes the first. Daily traffic to another provider stays on the bill.
- **Nothing is automatic.** You ask first, and AWS wants to know two months before the first byte leaves. Whoever starts copying before asking may pay the list price.
- **The ban has limits.** Services that were built for a single customer are exempt (Article 31). And what a contract asks for ending early isn't a switching charge.
- **The fee is rarely the largest cost of leaving.** Programs have to change and live data has to move, see [Vendor Lock-In & Portability](../../cloud-models/vendor-lock-in-portability/README.md).

Sources: [[8]](#r8)[[19]](#r19)[[20]](#r20)[[21]](#r21)[[22]](#r22)[[23]](#r23)[[24]](#r24)[[25]](#r25)[[26]](#r26)[[27]](#r27)[[41]](#r41)

<a id="rc-19"></a>
## `RC-19` Geocodio, November 2025
<!-- Real Cases | Van, doors, gate | How a free transfer cost $907.53 in one day -->
**What people saw.** Geocodio turns addresses into map positions. Mathias Hansen, who wrote the report, had begun to copy large files to servers at AWS by way of a bucket. Before that he had checked the prices: inbound is free, and between a bucket and a server of the same region too. A few days later an automatic alarm reported 20,167.32 GB of NAT gateway traffic in a single day.

**What happened inside.** The servers stood in a private network, and its only route to the bucket led through the NAT gateway. The transfer was free, as he had read. The gateway in between charged for every byte it handled.

![Two rows. In November 2025 the bucket sends through the NAT gateway to the servers for 907.53 dollars. After the fix it sends through a gateway endpoint for nothing](./figures/geocodio.svg)
*Figure 17: Same bucket, same servers, same bytes. Only the box in the middle is another one.*

By hand: 20,167.32 x 0.045 = $907.53. At that pace a month would have cost $27,226.

**The cause** was a missing entry in the route table. **What was changed**: they added the gateway endpoint, and then checked all their private networks for the same gap. On January 7, 2026 the company added that AWS had refunded the whole amount.

- **The price page wasn't wrong, the diagram was.** The question isn't "what does bucket to server cost", but "through which boxes does it go".
- **The alarm saved the rest.** It looks for spending that's unusual for this account, which finds a new arrow. A fixed monthly limit would have found it later.

In the storage house: the way from the cellar to the hall was free, and Samir drove every box around the building.

Sources: [[2]](#r2)[[30]](#r30)

<a id="rc-20"></a>
## `RC-20` Grab, 2023
<!-- Real Cases |  | What happened when readers stopped walking to another hall -->
**What people saw.** Grab, a company for rides and deliveries in Southeast Asia, runs Kafka for all its services. Each message has three copies in three zones. The team found that traffic between zones was **half of the total cost** of the platform.

**What happened inside.** By default every reader fetches from the leader. With three zones, two thirds of the reading crosses a border, while a complete copy lies next door.

![Two boxes. Before, the leader in zone 1 sends to the copy in zone 2 and also to the reader in zone 2, both paid. After, the reader takes the message from the copy in its own zone for free](./figures/grab.svg)
*Figure 18: The copy has to cross anyway. The reader only has to ask the right one.*

**What was changed.** Kafka lets readers fetch from a copy. The report names version 2.3 for it, and the part in which the server picks the copy came with 2.4. Grab upgraded to 3.1, turned on the selector (the servers knew their zones already), and set `client.rack` in the shared library that its programs use. After three months the traffic between zones was 25 % below the average of December, with a stable volume of reading.

**What it cost.** Messages took up to 500 ms longer from writer to reader. The most urgent streams still read from the leader. And the load became uneven: a server in a zone with many readers now has more to do, so the team now measures the spread and can move readers to another zone.

What does 25 % say? In the sum of [KZ-15](#kz-15), writing and copying are 2.67, and each group of readers adds 0.67. If all readers had moved, a fall of 25 % would mean 0.67g / (2.67 + 0.67g) = 0.25, so g = 1.33 groups per message (calc). But the report says that most of the crossing was reading, because one stream has many readers. Then 25 % means that less than half of the reading had moved. That fits: the change reached the programs step by step, the urgent streams stayed with the leader, and at the end the team was still asking others to join.

In the storage house: Bruno had the same hat in his own hall, and still walked to hall A to look at it.

Sources: [[16]](#r16)[[31]](#r31)[[44]](#r44)

<a id="rc-21"></a>
## `RC-21` 37signals, 2025
<!-- Real Cases |  | How a company carried 5 PB out of the gate, and what the gate would have cost -->
**What people saw.** 37signals makes the programs Basecamp and HEY. It paid just under $1.5 million a year for files in Amazon's buckets. The contract ended on June 30, 2025, and after that each day of delay would have cost about $5,000.

**What happened inside.** There were about 10 PB, half of them second copies, so about 5 PB in 5 billion files had to go out. At list price that's 11,571 + (5,000,000 - 153,600) x 0.05 = $253,891 (calc). The company reported a waiver of $250,000.

**What was changed.** They bought storage for 18 PB for $1.5 million, asked AWS for the free exit, and got it: "It took a while to get it approved, but in the end we got it." AWS gives the money back as credits, if everything is out by the end of a window. The window was then about 60 days, and they negotiated 90. Their data center set up a line of 100 Gbit/s, and everything was copied in less than 10 days without an interruption for users. They had thought that the line was theirs alone. It was shared, and above about 80 Gbit/s the copying caused errors in other systems.

![Bars. 5 PB over a full line take 46.3 days at 10 Gbit/s, 11.6 days at 40 and 4.6 days at 100](./figures/exit.svg)
*Figure 19: The window decides the line you need. At 10 Gbit/s, half the 90 days are gone before the first check. Source: computed by hand below.*

By hand: 5 x 10¹⁵ x 8 bits / 10¹¹ per second = 400,000 s = 4.6 days. Less than 10 days means that the line was at least 46 % full on average.

- **The fee was two months of the old bill.** 253,891 / 125,000 a month = 2.0. It could delay a decision, and it wouldn't have changed this one: they expect to save $1.3 million a year.
- **Files aren't gigabytes.** With 5 billion files, a rate limit on requests and the time to list everything mattered as much as the line.

In the storage house: Tilda moved out through the gate, and the owner gave her the 9 cents back for each box, because she had asked before the first one and left none behind.

Sources: [[24]](#r24)[[32]](#r32)[[33]](#r33)[[34]](#r34)

# Build your own
A calculator that prices a diagram, finds the arrow that's worth changing, and shows which bytes shrink. Python 3.9 or later, nothing to install.

<a id="by-22"></a>
## `BY-22` Transfer Calculator in Four Steps
<!-- Build Your Own | About 100 lines | How to price a diagram and rank its arrows -->
**Step 1: a price on every arrow.** An arrow has a name, a kind and an amount. Save this as `step1.py`:

```python
# Step 1: a price on every arrow. One box of the theater is one gigabyte of a cloud.
PRICE = {"van": .045, "doors": .01 + .01, "gate": .09, "in": 0}   # dollars per box

season = [("cellar to hall A", "van", 40 * 100),                  # boxes a day x days
          ("hall A to Bruno and back", "doors", 50 * 4 * 100),
          ("out to the stage", "gate", 40 * 100),
          ("back from the stage", "in", 40 * 100)]

def bill(arrows):
    return [(name, units, units * PRICE[kind]) for name, kind, units in arrows]

if __name__ == "__main__":
    for name, units, cost in bill(season):
        print(f"{name:<26}{units:>7,} boxes  ${cost:>4.0f}")
    print(f"{'the season':<40} ${sum(row[2] for row in bill(season)):>4.0f}")
    hat = PRICE["van"] + PRICE["doors"] + PRICE["gate"]
    print(f"one hat, cellar to stage: {hat * 100:.1f} cents")
    assert round(hat, 3) == .155
```

```text
$ python3 step1.py
cellar to hall A            4,000 boxes  $ 180
hall A to Bruno and back   20,000 boxes  $ 400
out to the stage            4,000 boxes  $ 360
back from the stage         4,000 boxes  $   0
the season                               $ 940
one hat, cellar to stage: 15.5 cents
```

That's Tilda's bill, and her surprise: the doors cost more than the gate.

**Step 2: volume discounts.** Save each step in the same folder under its number, because later ones import earlier ones: `step2.py`, `step3.py`, `step4.py`. The gate gets cheaper tier by tier, so one multiplication isn't enough. `tiers` goes through the table and takes from each tier what falls into it.

```python
# Step 2: the same for a company. The gate gets cheaper with volume, tier by tier.
INF = float("inf")
GATE = [(10_240, .09), (51_200, .085), (153_600, .07), (INF, .05)]     # up to so many GB, $ per GB
CDN = [(10_240, .085), (51_200, .08), (153_600, .06), (512_000, .04), (1_048_576, .03), (INF, .025)]
FLAT = {"zones": .02, "nat": .045, "hub": .02, "endpoint": .01, "free": 0}

marola = {"internet": ("gate", 900_000), "Kafka": ("zones", 900_000), "service calls": ("zones", 800_000),
          "database replicas": ("zones", 500_000), "network balancer": ("zones", 300_000),
          "NAT to the bucket": ("nat", 300_000), "NAT to the queue": ("nat", 60_000),
          "NAT to the internet": ("nat", 90_000), "hub between networks": ("hub", 60_000)}
HOURS = 3 * .045 * 730 + 80 * .05 * 730                                # 3 NAT gateways, 80 hub connections

def tiers(gb, table):
    cost = low = 0
    for high, price in table:
        cost += max(0, min(gb, high) - low) * price
        low = high
    return cost

def cost(kind, gb):
    if kind == "gate": return tiers(gb, GATE)
    if kind == "cdn": return tiers(gb, CDN)
    return gb * FLAT[kind]

def total(arrows):
    return sum(cost(*arrow) for arrow in arrows.values()) + HOURS

if __name__ == "__main__":
    for name, arrow in sorted(marola.items(), key=lambda a: -cost(*a[1])):
        print(f"{name:<22}{arrow[1] / 1000:>5.0f} TB  ${cost(*arrow):>7,.0f}")
    print(f"{'hours of the gateways':<30}  ${HOURS:>7,.0f}\n{'a month':<30}  ${total(marola):>7,.0f}")
    assert round(tiers(900_000, GATE), 2) == 921.60 + 3481.60 + 7168 + 37320    # by hand
```

```text
$ python3 step2.py
internet                900 TB  $ 48,891
Kafka                   900 TB  $ 18,000
service calls           800 TB  $ 16,000
NAT to the bucket       300 TB  $ 13,500
database replicas       500 TB  $ 10,000
network balancer        300 TB  $  6,000
NAT to the internet      90 TB  $  4,050
NAT to the queue         60 TB  $  2,700
hub between networks     60 TB  $  1,200
hours of the gateways           $  3,019
a month                         $123,360
```

The `assert` at the end is the table of [TB-07](#tb-07), added by hand. If you change a price, it tells you.

**Step 3: what if?** Each change replaces one arrow, and then the whole diagram is priced again. That's safer than adding up savings, because changes that touch the same arrow share what's left.

```python
# Step 3: change one thing after the other and price the whole diagram again.
from step2 import marola, total

now = dict(marola)
SEATMAPS = 150e6 * 1.450284e-3                          # 150 million views, GB on the wire

def endpoints():
    now["NAT to the bucket"] = ("free", 300_000)
    now["NAT to the queue"] = ("endpoint", 60_000)
    return 3 * .01 * 730                                # hours of the queue's endpoint in 3 zones

def kafka():                                            # 3 zones: writers 2/3, copies 2, readers 3 x 2/3
    written = 900_000 / (2/3 + 2 + 3 * 2/3)
    now["Kafka"] = ("zones", written * (2/3 + 2) / 3)

def same_zone():                                        # three quarters of the calls that cross stay at home
    now["service calls"] = ("zones", 800_000 / 4)

def smaller():                                          # seat maps shrink to a quarter
    kind, gb = now["internet"]
    now["internet"] = (kind, gb - SEATMAPS * 3 / 4)

def cdn():                                              # 4.5 billion requests at $1 per million
    now["internet"] = ("cdn", now["internet"][1])
    return 4_500

if __name__ == "__main__":
    extra, before = 0, total(now)
    print(f"{'today':<30}{'':>17}${before:>8,.0f}")
    for name, change in [("open the endpoints", endpoints), ("Kafka: read nearby, compress", kafka),
                         ("calls stay in their zone", same_zone), ("compress the seat maps", smaller),
                         ("CDN for the internet", cdn)]:
        extra += change() or 0
        after = total(now) + extra
        print(f"{name:<30} saves ${before - after:>7,.0f}  ${after:>8,.0f}")
        before = after
```

```text
$ python3 step3.py
today                                          $ 123,360
open the endpoints             saves $ 15,578  $ 107,782
Kafka: read nearby, compress   saves $ 14,571  $  93,210
calls stay in their zone       saves $ 12,000  $  81,210
compress the seat maps         saves $  8,158  $  73,052
CDN for the internet           saves $  4,861  $  68,192
```

Swap `smaller` and `cdn` in the list and run it again. Now the CDN saves $8,124 and the compression $4,895. The two amounts change, their sum of $13,019 doesn't, and the last line is the same. So the saving of one change depends on its place in the list, and only the end is a fact.

**Step 4: which bytes shrink?** It packs a seat map of 20,000 invented seats, and every other file whose name you write after `step4.py`.

```python
# Step 4: which bytes shrink? A seat map of 20,000 seats, and any files you name: python3 step4.py photo.jpg
import json, pathlib, random, sys, zlib
random.seed(36)
seats = [{"id": i, "row": i // 50, "seat": i % 50 + 1, "x": random.randrange(10_000), "y": random.randrange(10_000),
          "price": random.choice([45, 60, 90]), "free": random.random() < .4} for i in range(20_000)]
files = {"seat map, JSON": json.dumps(seats).encode()}
files.update((pathlib.Path(name).name, pathlib.Path(name).read_bytes()) for name in sys.argv[1:])

if __name__ == "__main__":
    for name, data in files.items():
        small = zlib.compress(data, 6)                  # the method inside gzip
        again = zlib.compress(small, 6)
        print(f"{name}: {len(data):,} bytes, packed {len(small):,} ({len(data) / len(small):.2f} times smaller), packed twice {len(again):,}")
```

```text
$ python3 step4.py
seat map, JSON: 1,747,195 bytes, packed 254,731 (6.86 times smaller), packed twice 250,949
```

The names of the fields repeat 20,000 times, so the map shrinks to a seventh. The bill above reckoned with a quarter, the careful side, because real maps hold more than invented numbers. The second round takes off only 1.5 % more.

Now give it a photo: `python3 step4.py photo.jpg`. The one from the top of this page has 325,969 bytes, and 325,793 after packing. A JPEG is packed already. So send text packed, and leave photos alone.

<a id="by-23"></a>
## `BY-23` Break It
<!-- Build Your Own |  | What the bill looks like if you forget the second door -->
The commonest mistake in such a sum is to read "$0.01 per GB between zones" and stop there.

```python
# Break it: forget the second door, and the bill between zones is half of the real one.
import step2
right = step2.total(step2.marola)
step2.FLAT["zones"] = .01                      # the price as it stands in the list, for one side
wrong = step2.total(step2.marola)
print(f"both sides ${right:,.0f}, one side ${wrong:,.0f}: ${right - wrong:,.0f} a month are missing on paper")
assert round(right - wrong) == 2_500_000 * .01
```

```text
$ python3 break_it.py
both sides $123,360, one side $98,360: $25,000 a month are missing on paper
```

By hand: 2,500,000 GB x 0.01 = $25,000, a fifth of the whole transfer bill. You notice it when the bill comes. So before you trust a calculator, let it price one hour that you already have on a bill.

**Measure it on your own system.** If you have a cloud account, take one day of `DataTransfer-Regional-Bytes`, divide it by two, and compare it with the flow records of the same day.

<a id="by-24"></a>
## `BY-24` Exercises
<!-- Build Your Own |  | Three questions with answers that ran -->
**1.** A backup of 2,000 GB is written every night. Should it go to the next zone or to Ohio, if only transfer counts?

<details><summary>Answer</summary>

```python
# Exercise 1: a backup of 2,000 GB a night. Next zone or Ohio?
gb = 2_000 * 30
print(f"next zone ${gb * .02:,.0f} a month, Ohio ${gb * .01:,.0f}")
```

```text
$ python3 ex1.py
next zone $1,200 a month, Ohio $600
```

Ohio is cheaper and also farther from the same flood. It's slower to restore from, and storage costs come on top in both cases.
</details>

**2.** Somebody proposes one NAT gateway for all three zones, to save the hours of the other two. From which volume on is that a loss?

<details><summary>Answer</summary>

```python
# Exercise 2: one NAT gateway for three zones, or one in each?
saved = 2 * .045 * 730                      # two gateways less, all hours of a month
print(f"saves ${saved:.2f} in hours, costs $0.02 per GB from the other two zones: equal at {saved / .02:,.0f} GB")
for gb in 1_000, 3_285, 300_000:            # GB a month from the other two zones
    print(f"{gb:>8,} GB: one gateway ${gb * .02 - saved:>+9,.2f} against three")
```

```text
$ python3 ex2.py
saves $65.70 in hours, costs $0.02 per GB from the other two zones: equal at 3,285 GB
   1,000 GB: one gateway $   -45.70 against three
   3,285 GB: one gateway $    +0.00 against three
 300,000 GB: one gateway $+5,934.30 against three
```

A steady 10 Mbit/s are 3,285 GB a month, so almost every real system is above it. And with one gateway, the loss of its zone takes the way out from all three.
</details>

**3.** At which file size does the CDN begin to pay for Marola, and what does it save for seat maps of 1,400 kB?

<details><summary>Answer</summary>

```python
# Exercise 3: from which file size on does the CDN pay, per request and per gigabyte?
from step2 import CDN, GATE, tiers
gb = 900_000
per_gb = (tiers(gb, GATE) - tiers(gb, CDN)) / gb
print(f"the CDN saves ${per_gb:.5f} per GB and costs $0.000001 per request")
for kb in 20, 71, 200, 1_400:
    requests = gb * 1e6 / kb
    print(f"{kb:>6,} kB per file: {requests / 1e9:>5.1f} billion requests, saves ${per_gb * gb - requests * 1e-6:>8,.0f} a month")
```

```text
$ python3 ex3.py
the CDN saves $0.01403 per GB and costs $0.000001 per request
    20 kB per file:  45.0 billion requests, saves $ -32,376 a month
    71 kB per file:  12.7 billion requests, saves $     -52 a month
   200 kB per file:   4.5 billion requests, saves $   8,124 a month
 1,400 kB per file:   0.6 billion requests, saves $  11,981 a month
```

At 71 kB the saving is almost zero, and for small icons the CDN costs more than it saves. For large files the requests hardly count. It may still be right for small files, because it's faster.
</details>

The other programs of this page: `paths.py` (all price lists, the 95th percentile), `journey.py` (slow motion and headers), `flows.py` (flow records), `zstd_cost.py` (compression, needs Python 3.14).

# Reference
What people get wrong, the prices of three providers side by side, the formulas, and the sources.

<a id="rf-25"></a>
## `RF-25` What People Get Wrong
<!-- Reference | Mistakes, prices, terms, sources | Seven sentences that sound right -->
| People say | It's rather like this |
|---|---|
| "Transfer inside the region is free" | only inside a zone. Between zones it's 2 cents per GB on AWS, a cent at each side |
| "The bucket is free from our servers" | the transfer is. A NAT gateway on the way takes 4.5 cents, and that was Geocodio's $907.53 |
| "Egress to the internet is our problem" | at Marola the four arrows between zones cost more, at 2 cents against 9 to 5 |
| "We pay nine cents" | for the first 10,240 GB of a month. Marola's average is 5.4 |
| "A CDN always saves" | not for small files: below 71 kB the requests cost more than the bytes save, at Marola's volume and list price |
| "One NAT gateway is cheaper than three" | below 3,285 GB a month from the other two zones |
| "Now that the EU forbids the fee, traffic to a second cloud is free" | the ban is for leaving. Parallel use may still cost what it costs the provider |

<a id="rf-26"></a>
## `RF-26` Transfer Price Table
<!-- Reference |  | The same paths at three providers, each with its date -->
| Path, $ per GB | AWS us-east-1 | Azure East US | Google us-central1 |
|---|---|---|---|
| inbound | 0 | 0 | 0 |
| same zone, private address | 0 | 0 | 0 |
| between zones | 0.01 on each side | 0 in the documentation, 0.01 on each side in the list | 0.01 per GiB, for the sender |
| to the internet, tiers | 0.09, 0.085, 0.07, 0.05 | 0.087, 0.083, 0.07, 0.05 | 0.12, 0.11, 0.08 to North America |
| tier borders, GB | 10,240, 51,200, 153,600 | 10,335, 51,295, 153,695 | 1,024, 10,240 (GiB) |
| free per month | 100 GB | 100 GB | 1 GiB |
| cheaper way over the public internet | | 0.08, 0.065, 0.06, 0.04 | Standard Tier |
| NAT processing | 0.045 | 0.045 | 0.045 per GiB |
| 900 TB to the internet (calc) | $48,891 | $48,773 | $72,317 |
| Date | list of December 16, 2026 | read December 22, 2026 | read December 22, 2026 |

A GiB is 2³⁰ bytes. The last sum takes Marola's 900,000 units as GB or GiB, as each list does. The free 100 GB are left out for AWS, they'd save $5. The prices of the CDN are from the list of December 18, 2026.

Sources: [[1]](#r1)[[10]](#r10)[[12]](#r12)[[13]](#r13)[[28]](#r28)[[29]](#r29)[[45]](#r45)

<a id="rf-27"></a>
## `RF-27` Formulas & Glossary
<!-- Reference |  | Six sums and nine words -->
| Question | Formula | Marola |
|---|---|---|
| Cost of an arrow | volume x sum of all meters on its way | 1,450.3 GB x 0.115 = $166.78 |
| Traffic between 3 zones with a random choice | 2/3 of all calls | 1,200 TB of calls, 800 cross |
| Kafka, GB crossing per GB written | 2/3 + 2 + 2/3 x groups of readers | 4.67 with 3 |
| When an extra pod pays | its price / 0.02 | 7,008 GB a month |
| When a CDN pays | price of a request / saving per GB | 71 kB per file |
| Transit, cents per GB | 100 x price per Mbit/s and month / (328.5 x use) | 100 x 0.08 / (328.5 x 0.4) = 0.061 |

| Term | Meaning |
|---|---|
| Egress | traffic that leaves, usually the region towards the internet |
| Processing charge | a price per GB for a gateway that handles the byte, on top of transfer |
| Gateway endpoint | an entry in the route table that leads to a bucket without NAT, free |
| Interface endpoint | a private address for a service, with a price per hour and per GB |
| Tier | a range of the monthly volume with its own price |
| Usage type | the code on the bill that says which meter counted |
| Flow record | a line about one conversation of a network card |
| Transit, 95th percentile | access to the whole internet by the Mbit/s, billed without the busiest 36 hours of a month |
| Switching charge | what a provider asks for when a customer leaves |

<a id="rf-28"></a>
## `RF-28` Sources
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
| <a id="r19"></a>19 | EU Regulation 2023/2854 (Data Act), Articles 29 and 31, copy of the text [link](https://www.eu-data-act.com/Data_Act_Article_29.html) [link](https://www.eu-data-act.com/Data_Act_Article_31.html) | `read` |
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
| <a id="r30"></a>30 | Geocodio (Mathias Hansen), "The $1,000 AWS mistake", November 18, 2025, updated January 7, 2026 [link](https://www.geocod.io/code-and-coordinates/2025-11-18-the-1000-aws-mistake) | `read` |
| <a id="r31"></a>31 | Grab, "Zero traffic cost for Kafka consumers", July 7, 2023 [link](https://engineering.grab.com/zero-traffic-cost) | `read` |
| <a id="r32"></a>32 | David Heinemeier Hansson, "It's five grand a day to miss our S3 exit", March 26, 2025 [link](https://world.hey.com/dhh/it-s-five-grand-a-day-to-miss-our-s3-exit-b8293563) | `read` |
| <a id="r33"></a>33 | The Register, "37signals is completing its on-prem move, deleting its AWS account to save millions", May 9, 2025 [link](https://www.theregister.com/2025/05/09/37signals_cloud_repatriation_storage_savings) | `read` |
| <a id="r34"></a>34 | 37signals, "Moving Mountains of Data off S3", conversation with Jeremy Daer, with transcript [link](https://dev.37signals.com/moving-mountains-of-data-off-s3/) | `read` |
| <a id="r35"></a>35 | AWS, "Example of split cost allocation data for networking", read December 23, 2026 [link](https://docs.aws.amazon.com/cur/latest/userguide/example-split-cost-allocation-data-networking.html) | `read` |
| <a id="r36"></a>36 | AWS, "Line item columns", Cost and Usage Report 2.0, read December 23, 2026 [link](https://docs.aws.amazon.com/cur/latest/userguide/table-dictionary-cur2-line-item.html) | `read` |
| <a id="r37"></a>37 | AWS, "Flow log record examples", VPC user guide, read December 23, 2026 [link](https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs-records-examples.html) | `read` |
| <a id="r38"></a>38 | AWS, "Gateway endpoints for Amazon S3", read December 23, 2026 [link](https://docs.aws.amazon.com/vpc/latest/privatelink/vpc-endpoints-s3.html) | `read` |
| <a id="r39"></a>39 | AWS re:Post, "How to figure out whether NAT Gateway processing charge is due to internet bound traffic or within AWS?" [link](https://www.repost.aws/articles/ARVW_A6TwLT12XTXWdjdlgJQ/how-to-figure-out-whether-nat-gateway-processing-charge-is-due-to-internet-bound-traffic-or-within-aws) | `read` |
| <a id="r40"></a>40 | AWS, "Amazon ECR interface VPC endpoints", read December 23, 2026 [link](https://docs.aws.amazon.com/AmazonECR/latest/userguide/vpc-endpoints.html) | `read` |
| <a id="r41"></a>41 | AWS, "Amazon EC2 FAQs", questions about free data transfer when leaving AWS, read December 23, 2026 [link](https://aws.amazon.com/ec2/faqs/) | `read` |
| <a id="r42"></a>42 | AWS, "Amazon CloudFront pay-as-you-go pricing", free tier, read December 23, 2026 [link](https://aws.amazon.com/cloudfront/pricing/pay-as-you-go/) | `read` |
| <a id="r43"></a>43 | AWS, "Amazon CloudFront CDN pricing", flat-rate plans, read December 23, 2026 [link](https://aws.amazon.com/cloudfront/pricing/) | `read` |
| <a id="r44"></a>44 | Apache Kafka, release notes 2.3.0 (KAFKA-8365) and 2.4.0 (KAFKA-8443) [link](https://archive.apache.org/dist/kafka/2.3.0/RELEASE_NOTES.html) [link](https://archive.apache.org/dist/kafka/2.4.0/RELEASE_NOTES.html) | `read` |
| <a id="r45"></a>45 | Microsoft, Azure Retail Prices API, service NAT Gateway, read December 23, 2026 [link](https://prices.azure.com/api/retail/prices?$filter=serviceName%20eq%20'NAT%20Gateway') | `read` |
