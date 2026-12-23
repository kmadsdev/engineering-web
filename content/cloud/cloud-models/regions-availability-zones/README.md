<!-- NW-13.03 | deep | M -->
# Regions & Availability Zones
`NW-13.03` [Cloud](../../README.md) › Cloud Fundamentals › Cloud Models · about 59 minutes

A cloud keeps its computers in groups of buildings. Buildings that shouldn't fail together are called zones, and the zones of one area together are a region. Whoever stores something important decides how many copies there are and how far apart they stand, because a fire takes a house and a flood takes the whole quarter. After this page you can say what really fails together, compute what a second and third zone cost in milliseconds and in dollars, and name the one copy that survives the loss of a region.

**Needs**: [Bandwidth, Latency, Jitter & Packet Loss](../../../networking/network-models/bandwidth-latency-jitter-packet-loss/README.md), [Correlated Failures](../../../reliability-performance/failure-modes/correlated-failures/README.md). **Leads to**: [Region Planning](../../data-centers/region-planning/README.md), [Static Stability](../../../reliability-performance/resilience-patterns/static-stability/README.md), [Multi-Region Strategies (Active-Passive, Active-Active)](../../../reliability-performance/disaster-recovery/multi-region-strategies/README.md), [Data Transfer Costs](../../finops/data-transfer-costs/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 8 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Five Albums, Four Houses</a></td><td>Why a second album in the same house isn't enough</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Night of the Flood</a></td><td>Which album survives a pipe, a fire and a river, and what is lost</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">From Riverside to a Cloud</a></td><td>Which part of a cloud is the house, the quarter and the grandmother</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 15 minutes</td></tr>
    <!-- Fault Domains -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Fault Domains</h3>
    <h8>What fails together</h8></td>
    <td nowrap><code>FD-04</code></td><td><a href="#fd-04">Fault Domains</a></td><td>Which failures stop at a room, a building or a zone, and which don't</td></tr>
    <tr><td nowrap><code>FD-05</code></td><td><a href="#fd-05">Zone Separation Distance</a></td><td>How far apart zones are, in the exact words of three providers</td></tr>
    <!-- Copies & Placement -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Copies & Placement</h3>
    <h8>Wait, or send it later</h8></td>
    <td nowrap><code>CP-06</code></td><td><a href="#cp-06">Synchronous & Asynchronous Copies</a></td><td>What each way costs, and what each way can lose</td></tr>
    <tr><td nowrap><code>CP-07</code></td><td><a href="#cp-07">Multi-Zone Placement</a></td><td>How to put servers, a database and files into several zones</td></tr>
    <!-- What Zones Cost -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>What Zones Cost</h3>
    <h8>The spare beds</h8></td>
    <td nowrap><code>MZ-08</code></td><td><a href="#mz-08">N+1 Zone Capacity</a></td><td>Why 3 zones need 50 % spare and 2 zones need 100 %</td></tr>
    <tr><td nowrap><code>MZ-09</code></td><td><a href="#mz-09">Multi-Zone vs Multi-Region</a></td><td>Which disasters each design survives, and what it costs per month</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 27 minutes</td></tr>
    <!-- Distance & Quorum -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Distance & Quorum</h3>
    <h8>In slow motion</h8></td>
    <td nowrap><code>ZD-10</code></td><td><a href="#zd-10">Two-Zone Commit</a></td><td>What happens between Pay and the green tick, microsecond by microsecond</td></tr>
    <tr><td nowrap><code>ZD-11</code></td><td><a href="#zd-11">Round-Trip Time by Distance</a></td><td>Computed and measured round trips, and how many writes they leave</td></tr>
    <tr><td nowrap><code>ZD-12</code></td><td><a href="#zd-12">Quorum Commit in PostgreSQL</a></td><td>What a real database shows, and what it does when both neighbors are gone</td></tr>
    <tr><td nowrap><code>ZD-13</code></td><td><a href="#zd-13">Zone Names & Zone IDs</a></td><td>Why zone a in one account isn't zone a in the next</td></tr>
    <!-- Losing a Zone -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Losing a Zone</h3>
    <h8>The first seconds</h8></td>
    <td nowrap><code>ZF-14</code></td><td><a href="#zf-14">Failover After a Zone Loss</a></td><td>How B and C find a new leader, and who does it for a PostgreSQL database</td></tr>
    <tr><td nowrap><code>ZF-15</code></td><td><a href="#zf-15">Zonal Shift</a></td><td>How traffic is moved when a zone still answers, but slowly</td></tr>
    <tr><td nowrap><code>ZF-16</code></td><td><a href="#zf-16">Zonal, Regional & Global Control Planes</a></td><td>What still works when the desk is empty, and which desk stands in one region</td></tr>
    <tr><td nowrap><code>ZF-17</code></td><td><a href="#zf-17">Losing Two of Three Zones</a></td><td>Why the second lost zone isn't twice as bad, but the end</td></tr>
    <tr><td nowrap><code>ZF-18</code></td><td><a href="#zf-18">Zone SLA Credits</a></td><td>Which outages the contract pays for, and which it doesn't</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>When the border didn't hold</h8></td>
    <td nowrap><code>RC-19</code></td><td><a href="#rc-19">OVHcloud Strasbourg, March 10, 2021</a></td><td>How one fire took four buildings off the net, and the backups with them</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">Google Paris, April 25, 2023</a></td><td>How water in one of three buildings stopped the desk of a whole region</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">AWS Middle East, March 2026</a></td><td>What happens when zones don't fail one at a time, and data is gone for good</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">AWS Virginia, October 20, 2025</a></td><td>How an empty DNS record stopped a region in which every building was fine</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 7 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Python, no packages</h8></td>
    <td nowrap><code>BY-23</code></td><td><a href="#by-23">Region Simulator in Five Steps</a></td><td>How to write an order to three zones, take one away, and count what's lost</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Exercises</a></td><td>Four questions from a parcel a day to a million disk writes</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Corrections, terms, sources</h8></td>
    <td nowrap><code>RF-25</code></td><td><a href="#rf-25">What People Get Wrong</a></td><td>Seven sentences that sound right, and what's true instead</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Formulas & Glossary</a></td><td>The sums of the page, and its terms with their place in Riverside</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A family, five photo albums and a river. No computer needed.

<a id="id-01"></a>
## `ID-01` Five Albums, Four Houses
<!-- The Idea | A scene | Why a second album in the same house isn't enough -->
Nora takes one photo of her family every day, prints it and glues it into an album in the living room. By last Sunday there were 1,000. If the album burns, they're gone, so she keeps a second one in the bedroom, with the same photos.

One day a pipe bursts above the living room. The first album is soaked, and the second one is fine. So two albums help. But think of a fire. It doesn't stop at the bedroom door. **Two copies in one house are safe from everything that happens to a room, and from nothing that happens to the house.**

So Nora asks two neighbors in her quarter, which is called Riverside. Emil lives three streets away, Lena at the other end. Each keeps an album, and both are close enough for Nora to bring them the photo of the day on the same evening. Her mother, Grandma Ida, lives in the mountains, a day's travel away. She keeps an album too, and gets a parcel every Sunday.

![Three houses by a river. Nora's house holds two albums, Emil's and Lena's one each. Photos go to both neighbors the same evening. In the mountains far away stands Grandma Ida's house with a fifth album, which gets a parcel on Sunday](./figures/riverside.svg)
*Figure 1: Every evening at least one neighbor has the photo of the day, usually both. Ida's album is up to a week behind, and it's the only one that doesn't stand by the river.*

Nora has one more rule. She doesn't go to bed before the new photo is glued in at **two** houses, her own and one more. She doesn't wait for both neighbors, because one of them may be out. As soon as the first one calls and says "it's glued in", she puts the light out. The other one may be a photo behind until the next day. So if Nora's house is ever gone, Emil and Lena first compare their albums, and the longer one counts.

The three houses also have a deal for people. Each family has four members and two spare beds. If one house can't be lived in, two people sleep in each of the others.

<a id="id-02"></a>
## `ID-02` Night of the Flood
<!-- The Idea |  | Which album survives a pipe, a fire and a river, and what is lost -->
It's Thursday. Since Sunday, four photos have been added.

![Four pictures. Nora hands today's photo to both neighbors. Emil says it's glued in and Nora puts the light out. In the night the river floods all three houses and their albums. On Friday Grandma Ida says she has everything up to Sunday](./figures/flood.svg)
*Figure 2: Everybody kept the rules, and three complete albums drown in the same night. What's left is the one that was always a few days behind.*

| What happens | Nora's two albums | Emil | Lena | Ida | Photos lost |
|---|---|---|---|---|---:|
| a pipe bursts in the living room | one is left | safe | safe | safe | 0 |
| Nora's house burns down | both gone | safe | safe | safe | 0 |
| the river floods Riverside | both gone | gone | gone | safe, up to Sunday | 4 |

The flood shows a second thing. On Friday Nora wants to call her mother. The number was on a note on the fridge, and the fridge is under water. **The help was safe. What was needed to reach it wasn't.**

What could Nora do better? She could wait every evening until Ida has the photo, but that takes a day for each photo. Or she could send the parcel more often.

![Three pictures. Since Monday Nora has sent a parcel every evening at nine. The same flood takes the three albums. On Saturday Grandma Ida has all 1,004 photos](./figures/parcel.svg)
*Figure 3: The cure for the flood isn't a third neighbor. It's a parcel that leaves more often, for a house that doesn't stand by the river.*

So there are two kinds of help, and Nora needs both. The neighbors are near, so one of them always has everything. Ida is far, so her album survives what the neighbors' don't.

<a id="id-03"></a>
## `ID-03` From Riverside to a Cloud
<!-- The Idea |  | Which part of a cloud is the house, the quarter and the grandmother -->
Companies that rent out computers have the same problem. Your messages, orders and photos stand on disks, the disks stand in buildings, and buildings burn. So the provider builds several groups of buildings within one area. Each group is a **zone**, and all of them together are a **region**. A shop that rents there can keep a copy in each zone, and one more in a region far away.

![A long row of identical halls behind a fence, beside a country road. In front of each hall stands a gray block with a chimney](./figures/data-center.jpg)
*Figure 4: A data center near Middenmeer in the Netherlands. It looks like a village of its own, and one fire order can switch off everything behind such a fence. Photo: Hay Kranen, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0), [source](https://commons.wikimedia.org/wiki/File:Microsoft_Data_Center_Middenmeer,_the_Netherlands_-_2.jpg). Scaled down.*

![Region R1 with zones A, B and C, one copy in each, labeled with Nora's, Emil's and Lena's house. A dashed arrow called parcels leads to region R2, the mountains, with one copy](./figures/regions.svg)
*Figure 5: The same picture as Riverside. At least two copies inside the region exist before the work counts as done, the copy in the other region follows a little later.*

| Word | In Riverside | In plain words |
|---|---|---|
| **Data center** | a house | one building full of computers |
| **Zone** | the house of one family | one or more buildings that are meant to fail alone |
| **Region** | Riverside | several zones that are near each other |
| **Copy** | an album | the same data once more, in another place |
| **Synchronous** | Nora waits for "it's glued in" | the work is finished only when another copy exists |
| **Asynchronous** | the parcel on Sunday | the copy is made later, nobody waits for it |
| **Fail together** | the albums by the river | what one event takes in the same moment |
| **Spare capacity** | the empty beds | room that's kept free for the day when a zone is gone |

**Where the picture stops being true.** Riverside's houses are streets apart, zones usually kilometers, and yet a photo that takes Nora 20 minutes takes a thousandth of a second. Nora has one photo a day, a shop has dozens of orders every second. And if Nora's house is gone, somebody has to decide who collects the photos from now on. Computers settle that among themselves in seconds: the copies that are left agree on one of them.

**Where you've met it.** When a website says "we are aware of problems in one of our regions", this is the word. When you choose "Frankfurt" or "Ohio" for a game or an online disk, you choose a region. And in March 2021 a fire in Strasbourg took millions of websites off the net in one night. Some of their owners had paid for a backup, and it was in the same building. Level 3 tells [that night](#rc-19).

**In one breath**: a zone is a house and a region is a quarter. If each new photo has to be in two houses of the quarter before the day ends, a fire takes nothing, but a flood takes everything. For the flood you need one copy far away, which is a little behind, and you need its phone number somewhere else than on your own fridge.

How many zones does a shop need, what does each one cost, and what happens in the seconds after one is gone?

# Level 2: How it works
Riverside becomes a cloud region. Instead of one photo a day, it now has to keep up to 32 orders a second.

The shop is **Marola**, a company that sells tickets for concerts. Its programs run on rented computers. The words for this level:

- **Server**: one computer in a data center. A **rack** is a cabinet with about 40 of them.
- **vCPU**: the unit in which computing power is rented, one lane of a processor.
- **Database**: the program that keeps the orders. To **commit** means that it promises: this order is stored and won't be forgotten.
- **Load balancer**: the doorman in front of the servers, who sends each request to one that works.
- **Leader**: the copy of the database that accepts new orders and passes them on. The other copies are its **replicas**. Nora is the leader.
- **Round trip**: the time for a message to another place and its answer. 1 ms is a thousandth of a second.
- **Active region**: a region that serves customers all day. A **backup** region only keeps data, and no shop runs there until somebody starts one.
- **Recovery point** and **recovery time**: how much of the newest data may be lost in a disaster, and how long it takes until the shop works again. For Nora on Friday: four days of photos, and one phone call.

## Reference region
In the last column, **set** is a value chosen for this example, **calc** is computed, and **list** is the provider's price list. In other tables, **typ** marks a typical size that varies.

| Parameter | Value | Origin |
|---|---|---|
| Region R1 | 3 zones A, B, C with 3 buildings each | set |
| Glass fiber between two zones | 60 km, 0.6 ms round trip | set, calc |
| Region R2 | 1,000 km of fiber away, 9.8 ms round trip | set, calc |
| Power for servers | 252 MW, 84 MW per zone | set |
| Marola's need for compute | night 6,000, average 12,000, peak 20,000 vCPU at 15:00 | set |
| Price of compute | $0.048 per vCPU hour = $35.04 per vCPU month | list, calc |
| Compute bill, without any spare | 12,000 x 35.04 = $420,480 a month | calc |
| Orders | 50 million a month, $0.25 of revenue each | set |
| Orders per second | 19.0 on average, 31.7 at the peak, one every 31.5 ms | calc |
| Orders database | 3 copies, one per zone, leader in A, a commit needs 2 copies | set |
| Copy in R2 | the leader sends a parcel of new orders every second | set |
| Writing a record safely to disk | 0.9 ms usually, 12 ms or more for one in 100 | set |
| Traffic between zones | 2.5 PB a month | set |
| Revenue | 50 M x 0.25 / 730 = $17,123 per average hour, $28,539 in the peak hour | calc |
| Database backups | 40 TB kept, 1 TB new per day, made every night at 03:00 | set |
| New leader after a zone loss | 3 s, without a person | set |
| Server of the orders database | 16 vCPU, 4 TB of disk at $0.08 per GB | set, list |
| Marola's whole bill | $1,000,000 a month | set |
| Move to R2 after a region loss | 10 minutes, decided by a person | set |
| Way from seat map to payment | 35 % of the vCPU | set |
| Sold share of each zone | 80 % | set |
| Time that a zone is down | 4 hours a year | set |

A month has 730 hours, 1 TB is 1,000 GB, and 1 PB is 1,000 TB, about a thousand laptop disks. Prices are AWS list prices for us-east-1, in US dollars. The number that decides most is the peak: a zone doesn't wait for an average hour to fail. Every computed table of this page comes from `zones.py`.

<a id="fd-04"></a>
## `FD-04` Fault Domains
<!-- Fault Domains | What fails together | Which failures stop at a room, a building or a zone, and which don't -->
A burst pipe takes a room, a fire a house, a flood a quarter. In a data center the same boxes lie inside each other, and there are more of them. A **fault domain** is everything that one fault takes at once.

![Boxes inside each other. Innermost a server with a dead disk, then a rack with one breaker, a hall with its cooling, a building with its fire risk, a zone with its outside power, and the region with flood, war and bad software](./figures/faults.svg)
*Figure 6: Two copies are only as independent as the smallest box that holds them both.*

| What fails | What goes down | Do the other zones go on? | Example |
|---|---|---|---|
| power supply, breaker (the fuse of a rack) | a server or a rack | yes, and so does the rest of the building | daily work |
| cooling of a hall | the hall, within minutes | yes | |
| fire, water, an order by the fire brigade | the whole building, sometimes its neighbors | yes, if the next zone isn't on the same site | [Strasbourg 2021](#rc-19) |
| a cut fiber | the paths through one trench | yes, if their cables lie in other trenches | |
| replicas placed wrongly | services of the whole region | **no** | [Paris 2023](#rc-20) |
| software or settings of a regional service | that service in all zones | **no** | [Virginia 2025](#rc-22) |
| war, large flood, earthquake | several zones | **no** | [Middle East 2026](#rc-21) |

- **A zone border is made of distance, separate power and separate cooling.** So it stops what is physical and local. It can't stop software, because the same version runs on both sides.
- **The fire brigade is a shared component.** It cuts the power of whole buildings, generators included, and decides when it returns. No second generator helps against that order.
- **How to compute with shared causes** is the subject of [Correlated Failures](../../../reliability-performance/failure-modes/correlated-failures/README.md).

Sources: [[3]](#r3)[[14]](#r14)[[15]](#r15)

<a id="fd-05"></a>
## `FD-05` Zone Separation Distance
<!-- Fault Domains |  | How far apart zones are, in the exact words of three providers -->
Emil's house has to be far enough not to burn with Nora's, and near enough for a walk every evening. Providers solve the same puzzle, and all three large ones keep the zones of a region close, two of them in writing within about 100 km. What they put in writing isn't the same.

| Provider | Distance | Latency | Independence |
|---|---|---|---|
| AWS [[2]](#r2)[[3]](#r3) | "meaningfully distant", up to about 100 km (60 miles) | single-digit milliseconds | one or more data centers with independent power and networking |
| Azure [[4]](#r4) | "typically" several km apart, "usually" within 100 km | aims at a round trip under about 2 ms, for the links alone | independent power, cooling and network, one or more data centers |
| [Google Cloud](../../providers/google-cloud/README.md) [[5]](#r5)[[6]](#r6) | no number | "low-latency" | three or more zones in three or more data centers, **except Stockholm, Osaka and Montreal: three zones in one or two** |

- **Read the third row twice.** In three Google regions, two or even three zones can share one building today. Google writes that it's expanding them to at least three data centers.
- **"Data center" doesn't mean the provider's own house.** Google says that some are leased. In Paris in 2023 the water came from a part of the building that wasn't Google's.
- **Why not 500 km?** They cost 4.9 ms per round trip, eight times Marola's 0.6 ms. Waiting for a second copy would then be a decision for each program instead of a habit. How a provider chooses the places is in [Region Planning](../../data-centers/region-planning/README.md).

Sources: [[2]](#r2)[[3]](#r3)[[4]](#r4)[[5]](#r5)[[6]](#r6)

<a id="cp-06"></a>
## `CP-06` Synchronous & Asynchronous Copies
<!-- Copies & Placement | Wait, or send it later | What each way costs, and what each way can lose -->
Nora waits for Emil and doesn't wait for Ida. Marola's database does the same with every order. The buyer presses *Pay*, and the leader in zone A sends the order to B and C. When the order is on disk in two zones, the buyer sees a green tick. The copy for R2 leaves with the next parcel.

```mermaid
flowchart LR
  P["Buyer presses Pay"] --> A["Leader in zone A<br/>writes to its disk"]
  A -- "at once" --> B["Copy in zone B"]
  A -- "at once" --> C["Copy in zone C"]
  B -- "first answer" --> T["Green tick"]
  C -. "second answer,<br/>nobody waits" .-> T
  A -. "parcel, once<br/>a second" .-> R["Copy in region R2"]
```
*Figure 7: The solid path decides how long the buyer waits. The dotted ones add copies that nobody waits for.*

| | Synchronous | Asynchronous |
|---|---|---|
| The buyer waits for | the second copy | nobody |
| Costs per order | one round trip and one disk write in the other place | nothing |
| Lost if the first place is gone | nothing that was confirmed | what was confirmed since the last parcel |
| If the other place doesn't answer | orders stop, unless another copy can answer | orders go on, the copy falls behind |
| Fits | zones, 0.6 ms | regions, 10 to 200 ms |

- **How much a parcel can lose** is easy to compute: at 31.7 orders a second and one parcel a second, 0.5 s x 31.7 = 16 orders on average, and 32 at worst.
- **Real systems send continuously.** Amazon's Aurora database, for example, names a delay between regions of "typically under a second" [[24]](#r24). Watch that number. When the link is slow, it grows, and so does the loss.
- **A copy isn't a backup.** If somebody deletes the wrong orders, the copies delete them too, 0.3 ms later. Against that helps only an older state that nobody can overwrite.

Sources: [[24]](#r24)

<a id="cp-07"></a>
## `CP-07` Multi-Zone Placement
<!-- Copies & Placement |  | How to put servers, a database and files into several zones -->
Zones don't help by themselves. Somebody has to put the second album into another house, and for each kind of service that's done differently. The first question is always who does it: you, or the provider.

| What you rent | Where it lives | What you do |
|---|---|---|
| a server | one zone | start several, in subnets of different zones, behind a load balancer |
| a disk (block volume) | one zone | make your own copies, or since November 2026 order AWS's multi-zone type, which writes to two zones [[25]](#r25) |
| a managed database | one or several zones, as you choose | switch the multi-zone option on. It's rarely the default |
| files in S3 (AWS's storage for files), standard class; a load balancer | several zones | nothing, the provider spreads them |
| anything in a second region | nowhere, until you create it | everything: copy, key, network, permission |

On AWS your servers live in a private network of your own, called a VPC. It's divided into **subnets**, and each subnet belongs to exactly one zone. So the choice of the zone is made with this command, in its last word:

```bash
aws ec2 create-subnet --vpc-id vpc-0a17 --cidr-block 10.40.0.0/19 --availability-zone-id use1-az4
```

`vpc-0a17` is the name of the network, and `10.40.0.0/19` the range of addresses that this part of it gets. A server that's started in this subnet stands in zone `use1-az4`.

PostgreSQL is a widely used database program. One line in its settings tells it to wait as Nora does: `ANY 1 (b, c)` means "one answer from b or c is enough, no matter which". The leader's own disk is the first copy, and **any one** of the two others is the second [[22]](#r22):

```ini
synchronous_standby_names = 'ANY 1 (b, c)'     # r2 isn't in the list, so nobody waits for it
```

- **Two zones aren't enough.** When a leader is lost, the copies that are left choose a new one, and that needs a **majority**: more than half of all copies, here 2 of 3. Otherwise two halves that can't see each other would both go on. With three copies in two zones, one zone holds two of them. If that one is lost, the last copy can't know if it's alone or cut off, and stops. Three zones are the smallest number in which any one may go.
- **Check it every day.** A copy that was rebuilt after a repair may have landed in the wrong zone. The fifth step of [Build your own](#by-23) is that check.

Sources: [[22]](#r22)[[25]](#r25)

<a id="mz-08"></a>
## `MZ-08` N+1 Zone Capacity
<!-- What Zones Cost | The spare beds | Why 3 zones need 50 % spare and 2 zones need 100 % -->
Twelve people live in three houses with six beds each. If one house is lost, two people move into each of the other two, and every bed is taken. The spare beds are half as many as the people, and they have to be there before the fire.

![Two rows. Above, zones A, B and C each use two parts of 3,333 vCPU and keep one free. Below, zone A is gone and the free parts in B and C carry its load](./figures/spare.svg)
*Figure 8: 20,000 vCPU of work need 30,000 in three zones. Without the free third, two zones would have to do the work of three.*

If one of N zones may vanish, each of the others must carry peak / (N - 1).

| Zones | vCPU per zone at the peak | Total | Spare | Spare held all day, $ per month | Spare that follows the daily load |
|---:|---:|---:|---:|---:|---:|
| 1 | 20,000 | 20,000 | 0 % | 0, and no protection | 0 |
| 2 | 20,000 | 40,000 | 100 % | 700,800 | 420,480 |
| **3** | **10,000** | **30,000** | **50 %** | **350,400** | **210,240** |
| 4 | 6,667 | 26,667 | 33 % | 233,600 | 140,160 |

By hand for 3 zones: 20,000 / 2 = 10,000 vCPU per zone, so 30,000 in total and 10,000 more than needed. 10,000 x $35.04 = $350,400. If the number of servers follows the load, the spare is half of the average: 6,000 x $35.04 = $210,240. AWS runs its own services this way: 50 % extra for three zones, each zone at 66 % of its tested load [[9]](#r9).

**The same afternoon without spare.** Marola runs 6,667 vCPU per zone, all busy.

```text
15:00:00  zone A vanishes, 13,333 vCPU are left for a load of 20,000: 150 %
15:00:10  all traffic goes to B and C, waiting requests pile up without limit
15:01     autoscaling (a program that starts servers when the load grows) asks for 6,667 vCPU = 1,667 servers, and so does every other customer of zone A
15:01     free in B and C: 2 x 20 % of 84 MW = 34 MW. Looking for a place: 80 % of 84 MW = 67 MW
```

The last line counts the servers by the power they need. With 80 % of each zone sold (**set**), the servers of zone A needed 67 MW, and B and C have 34 MW free between them. 34 / 67 is a half: every second server finds a new place, and nobody promises that Marola's are among them.

- **This has happened.** On March 1, 2026, four hours after the first message about a lost zone, AWS wrote that "due to increased demand in the unaffected Availability Zones" customers may wait longer for new servers or must take another type [[10]](#r10). AWS's own advice is not to rely on starting servers when traffic leaves a zone [[11]](#r11).
- **Not everything needs it.** Suppose that everything a buyer needs, from the map of seats to the payment, uses 35 % of the vCPU (**set**). Then a spare for this part alone costs 0.35 x 210,240 = $73,584. Reports and recommendations may wait. That choice saves more than most discounts.

Sources: [[9]](#r9)[[10]](#r10)[[11]](#r11)

<a id="mz-09"></a>
## `MZ-09` Multi-Zone vs Multi-Region
<!-- What Zones Cost |  | Which disasters each design survives, and what it costs per month -->
Neighbors help against a fire, a grandmother against a flood. Most discussions compare three zones with two complete regions, find the second too expensive, and stop. The cheap design in between is missing: three zones, and one backup far away.

| Event | 1 zone | 3 zones | 3 zones + nightly backup in R2 | Two active regions |
|---|---|---|---|---|
| a rack fails | minutes | nobody notices | same | same |
| a zone fails | until it returns | seconds to minutes | same | same |
| a regional service fails | hours | hours | hours | minutes |
| the region is destroyed | **everything lost** | **everything lost** | a day or more to rebuild, orders since the last backup lost | minutes, and the last parcel lost |
| a wrong command deletes data | restore | restore | restore | restore |
| Extra cost per month (**calc**) | 0 | $260,240 | $261,760 | at least $682,240 |

The times are rough (**typ**): they say minutes or hours, not how many.

![Bars of the extra cost per month. One zone 0, three zones 260,240, with a nightly backup in R2 261,760, with a running copy in R2 263,241, two active regions 682,240 dollars](./figures/price.svg)
*Figure 9: The copies that decide if the company still exists can hardly be seen in the bill. Computed by zones.py.*

- **Three zones**: $210,240 of spare, and 2,500,000 GB between zones x $0.02 = $50,000. AWS charges $0.01 per GB on each side.
- **The nightly backup**: 40,000 GB x $0.023 for storage = $920, and 30 days x 1,000 GB x $0.02 for the way there = $600. Together $1,520, which is 0.15 % of Marola's whole bill of $1,000,000.
- **What the backup loses**: it's made every night at 03:00. If the region goes at 15:00, half a day of orders is gone, 821,918 of them. 
- **The running copy**: the parcel every second from the reference table loses 16 orders on average. It needs a database server in R2 day and night: 16 x $35.04 = $561, 4,000 GB x $0.08 = $320 for its disk, and again $600 for the way there. Together $1,481. The bar in the figure contains the nightly backup too, because Marola pays for both: a copy doesn't help against a wrong command, and a backup doesn't help quickly.
- **Two active regions**: each must carry everything alone, so at least the compute is paid twice, $420,480 more. How to run them is in [Multi-Region Strategies](../../../reliability-performance/disaster-recovery/multi-region-strategies/README.md).
- **A part of the traffic buys nothing.** Of the 2.5 PB, 500 TB are database copies, but 800 TB are calls between services that could have stayed at home. [Data Transfer Costs](../../finops/data-transfer-costs/README.md) shows how to keep them there.
- **Law can forbid the cheap answer.** If data may not leave a country that has one region, the backup needs another provider or a building of your own. That was a real problem in the Gulf in 2026 [[13]](#r13).

Now the design is chosen. What happens in the 1.5 ms before the green tick, and in the 3 seconds after a zone is gone?

Sources: [[13]](#r13)

# Level 3: Under the hood
One order on a clock, real distances, real bytes, and four real cases.

<a id="zd-10"></a>
## `ZD-10` Two-Zone Commit
<!-- Distance & Quorum | In slow motion | What happens between Pay and the green tick, microsecond by microsecond -->
Nora gives the photo to both neighbors, the first one calls back, and she puts the light out. Here is the same evening as order 7731. C is the neighbor who's late: its disk needs 12 ms today, which happens once in 100 writes.

![Slow motion in eight steps. The leader in zone A sends order 7731 to B and C. A has it on disk at 0.9 ms, B at 1.194 ms, B's answer arrives at 1.488 ms and the buyer sees the green tick. C follows at 12.294 ms. A parcel leaves for region R2 at 400 ms and is on disk there at 405.8 ms](./figures/commit.svg)
*Figure 10: The tick comes with the second copy, at 1.488 ms. For the next 404 ms the order exists only in one region.*

| ms | Zone A, leader | Zone B | Zone C | Region R2 | Copies |
|---:|---|---|---|---|---:|
| 0.000 | sends the record, starts its own disk write | | | | 0 |
| 0.294 | | arrives, disk write starts | arrives, disk write starts | | 0 |
| 0.900 | **on disk** | | | | 1 |
| 1.194 | | **on disk**, sends "have it" | | | 2 |
| **1.488** | hears B: **green tick** | | | | 2 |
| 12.294 | | | **on disk** | | 3 |
| 400.000 | the parcel of this second leaves | | | | 3 |
| 405.800 | | | | **on disk** | 4 |

By hand: 60 km x 4.9 µs = 0.294 ms one way. Then 0.294 + 0.9 + 0.294 = 1.488 ms. The parcel: 400 + 1,000 km x 4.9 µs + 0.9 = 405.8 ms.

If the buyer had to wait for R2 as well, the tick would come at 4.9 + 0.9 + 4.9 = 10.7 ms. One buyer wouldn't notice that either. The next topic shows who does.

- **The window between tick and parcel is what a flood takes.** It's 404 ms for this order, and up to a second for the unluckiest.
- **Waiting for the faster of two is worth more than fiber.** If the leader waited for one fixed partner, both disks would have to be fast, and 1 - 0.99² = 1.99 % of commits would take 12 ms or more. If either partner is enough, it's 1 - 0.99 x (1 - 0.01²) = 1.01 % (**calc**, for disks that are slow independently).
- **Between 1.194 and 1.488 ms the order is safe and nobody knows it.** If A dies then, the buyer sees an error although the order exists. That's why the button must be safe to press twice.
- **The numbers leave out switches, the network card and the operating system.** Together they add some tens of microseconds and more. The measurements in the next topic contain them.

<a id="zd-11"></a>
## `ZD-11` Round-Trip Time by Distance
<!-- Distance & Quorum |  | Computed and measured round trips, and how many writes they leave -->
Emil can answer the same evening, Ida can't, and no money changes that. Light in glass travels at c divided by 1.468, which is 4.9 µs per kilometer. It's the floor under every network.

![Two lines over the distance. The computed round trip of light in straight glass rises to 118 ms at 12,000 km. The measured round trips between cloud regions lie above it everywhere, 11 ms for Amsterdam to London, 71 ms for Virginia to Ireland, 162 ms for Virginia to Tokyo](./figures/distance.svg)
*Figure 11: Real round trips stay 1.3 to 3.1 times above the light. Blue computed by zones.py, orange measured by Microsoft between Azure regions [[20]](#r20).*

| Between | Straight line, km | Light alone, ms (**calc**) | Measured median, ms [[20]](#r20) | Factor |
|---|---:|---:|---:|---:|
| Amsterdam and London | 357 | 3.5 | 11 | 3.1 |
| Frankfurt and Paris | 477 | 4.7 | 12 | 2.6 |
| Virginia and California | 3,829 | 37.5 | 69 | 1.8 |
| Virginia and Ireland | 5,640 | 55.3 | 71 | 1.3 |
| Virginia and Tokyo | 10,974 | 107.5 | 162 | 1.5 |

The distances are computed between the cities, because Microsoft doesn't publish where the buildings stand. A sea cable is nearly straight. On short ways detours and equipment count more, so the factor is larger.

**Between zones** nobody publishes a distance, but customers measure. In July 2026 an engineer at Classmethod sent small messages between AWS zones for a minute each, with zone IDs written down [[21]](#r21). Doubled to a round trip:

| Pair | Median, ms | 99th percentile, ms | At most this much fiber, km (**calc**) |
|---|---:|---:|---:|
| inside Tokyo's az1 | 0.05 | 0.06 | |
| Tokyo az1 and az2 | 1.21 | 1.34 | 123 |
| Tokyo az1 and az4 | 1.69 | 1.82 | 172 |
| Osaka az1 and az2 | 0.26 | 0.48 | 26 |
| Osaka az2 and az3 | 0.78 | 1.03 | 79 |

By hand for the second row: 1.208 ms / 2 / 4.9 µs = 123 km if the whole time were glass. The 0.05 ms inside one zone are equipment and software, so the real fiber is shorter.

- **"The latency between zones" doesn't exist.** The slowest pair here takes 6.5 times as long as the fastest. And it isn't constant: five months later another engineer of the same company measured 0.55 ms by `ping` between Tokyo's az1 and az2, less than half [[26]](#r26). Different tools, servers and months. The cause isn't known.
- **AWS publishes its own measurements** between and within zones, in Network Manager [[1]](#r1).

**Who suffers from distance?** Not the single order, but everything that happens in sequence. If each write has to wait for the one before, such as sales from the same block of seats, the round trip is the speed limit.

![Bars of writes per second one after another. One zone 1,111, another zone 672, the next region 93, Virginia to Ireland 14](./figures/writes.svg)
*Figure 12: A second zone costs 40 % of the sequential writes, the next region 92 %. Computed by zones.py as 1,000 / (0.9 + round trip).*

By hand for the third bar: 1,000 / (0.9 + 9.8) = 93. Marola's 32 orders a second for all concerts together would fit. But if each of them had to change the same row, such as one counter of free seats, that row would be busy a third of the time (32 of 93), and a sale three times as strong would be more than it can do. A page that asks a database in another zone 20 questions one after the other pays 20 x 0.6 = 12 ms.

Sources: [[1]](#r1)[[20]](#r20)[[21]](#r21)[[26]](#r26)

<a id="zd-12"></a>
## `ZD-12` Quorum Commit in PostgreSQL
<!-- Distance & Quorum |  | What a real database shows, and what it does when both neighbors are gone -->
Now with a real database. `pg_quorum.sh` starts a leader and three replicas of PostgreSQL 17 on one computer. The names `b` and `c` stand for the zones, `r2` for the other region. The leader has the line from [Multi-Zone Placement](#cp-07): `ANY 1 (b, c)`. This is its own list of who has to answer:

```text
 application_name |   state   | sync_state | sent_lsn  | flush_lsn 
------------------+-----------+------------+-----------+-----------
 b                | streaming | quorum     | 0/5026AB0 | 0/5026AB0
 c                | streaming | quorum     | 0/5026AB0 | 0/5026AB0
 r2               | streaming | async      | 0/5026AB0 | 0/5026AB0
```

- **`sync_state`** is the difference between Emil and Ida. `quorum` means that this replica's answer may count. `async` means that nobody waits for it.
- **`sent_lsn` and `flush_lsn`** are positions in the log of changes, in bytes and written in hexadecimal: how far the leader has sent, and how far the replica has it on disk.

Their difference looks like the thing to watch, and it's the wrong one. The script now freezes the receiver of `r2`, as a broken link would, and lets the leader write 24 MB. Then it asks for both numbers:

```sql
SELECT application_name, sync_state,
       pg_wal_lsn_diff(sent_lsn, flush_lsn)               AS on_the_way,
       pg_wal_lsn_diff(pg_current_wal_lsn(), flush_lsn)   AS would_be_lost
FROM pg_stat_replication ORDER BY 1;
```
```text
 application_name | sync_state | on_the_way | would_be_lost 
------------------+------------+------------+---------------
 b                | quorum     |          0 |             0
 c                | quorum     |          0 |             0
 r2               | async      |     128336 |      24106816
```

Only 128 KB are on the way, because the leader can't send more. But 24 MB would be lost with the region. So alarm on the last column, and also when the row of `r2` is missing: a replica that has lost its connection isn't in this list at all.

Then the script stops `c`, and an order still goes through. It stops `b` as well, and the next order hangs. It isn't an error, and there's no time limit:

```text
 alive | wait_event_type | wait_event |           query            
-------+-----------------+------------+----------------------------
 t     | IPC             | SyncRep    | INSERT INTO orders VALUES 
```

Somebody loses patience and cancels the waiting order. This is what the program gets:

```text
WARNING:  canceling wait for synchronous replication due to user request
DETAIL:  The transaction has already committed locally, but might not have been replicated to the standby.
INSERT 0 1
```

**Read the last line again.** It's the answer of a success. The order is visible to everybody, it exists in one zone, and only a warning says so, which most programs never look at. If zone A burns now, the buyer has a green tick and no ticket. So never let a timeout cancel this wait. Refuse new orders instead, or change the rule on purpose and write down when.

Sources: [[22]](#r22)[[23]](#r23). Output of PostgreSQL 17 on an Apple M1 Max. All four run on one computer, so it shows the behavior and no latency.

<a id="zd-13"></a>
## `ZD-13` Zone Names & Zone IDs
<!-- Distance & Quorum |  | Why zone a in one account isn't zone a in the next -->
If every tenant of a new street moved into number 1, number 1 would be full and the rest empty. If customers may pick a zone, most pick "a". So AWS has shuffled the letters per account: your `us-east-1a` and your colleague's can be different buildings. The **zone ID**, such as `use1-az1`, is the same place in every account [[7]](#r7). Azure does the same with logical zone numbers per subscription [[4]](#r4).

This is one entry of the answer to `aws ec2 describe-availability-zones`, from AWS's documentation [[27]](#r27):

```json
{
    "State": "available",
    "OptInStatus": "opt-in-not-required",
    "Messages": [],
    "RegionName": "us-west-2",
    "ZoneName": "us-west-2a",
    "ZoneId": "usw2-az1",
    "GroupName": "us-west-2",
    "NetworkBorderGroup": "us-west-2"
}
```

`ZoneName` is "my neighbor on the left", `ZoneId` is the address. `OptInStatus` is different for small outposts in other cities, called local zones: they appear in the same list only for accounts that switched them on, and they aren't one of the region's independent zones.

```text
account          us-east-1a   us-east-1b   us-east-1c
marola-prod      use1-az4     use1-az1     use1-az6
marola-data      use1-az1     use1-az6     use1-az4      (mapping set for this example)
```

- **What breaks**: Marola's checkout runs in `1a` of one account and reads a cache in `1a` of the other. Every read crosses 60 km and costs $0.01 per GB on each side, and the design that looked like one zone now needs two to be alive.
- **Rule**: placement across accounts, labels of metrics and incident messages use zone IDs. AWS itself wrote `mec1-az2`, not a letter, in March 2026 [[10]](#r10).

Sources: [[4]](#r4)[[7]](#r7)[[10]](#r10)[[27]](#r27)

<a id="zf-14"></a>
## `ZF-14` Failover After a Zone Loss
<!-- Losing a Zone | The first seconds | How B and C find a new leader, and who does it for a PostgreSQL database -->
Nora's house is gone. Who collects the photos now? Emil and Lena can decide it, because they're two of three: whatever the third would say, they're the majority.

```mermaid
sequenceDiagram
  autonumber
  participant A as Zone A<br/>(leader)
  participant B as Zone B
  participant C as Zone C
  A->>B: "I'm alive", every 0.5 s
  A->>C: "I'm alive", every 0.5 s
  Note over A: power off, 0 s
  Note over B: about 2 s:<br/>too much silence
  B->>C: Term 2: my log ends<br/>at 7731. Vote for me
  C->>B: Mine isn't longer.<br/>You have my vote
  Note over B: 2 of 3 votes: leader
  Note over B,C: 3 s: orders are accepted again
```
*Figure 13: Three seconds without orders, and no person involved. The waiting takes longer than the vote. This is the way of databases with a built-in vote.*

1. **Silence isn't proof.** A may be dead, slow or cut off. So B waits for some seconds (**set** to 3 s in all, including the vote). If the wait is too short, a small hiccup of the network costs an election.
2. **The log decides who may lead.** Every confirmed order is in two of three copies. Any two copies that vote therefore include one that has it, and the copy with the longer log wins. That's why nothing is lost.
3. **The old leader has to be locked out.** Each election has a number, the **term**. Once C has voted in term 2, it refuses everything that A still sends from term 1. Without that, an A that was only cut off from B could go on and confirm orders with C, and there would be two leaders.
4. **The programs have to notice.** They hold connections to A, which answer with nothing at all. A time limit on the client and a new lookup of the leader's address belong to the plan. They often take longer than the election.

In 3 seconds at the peak, 3 x 31.7 = 95 orders are refused, and the program in [Build your own](#by-23) counts the same. **Refused isn't lost**: no buyer has a green tick for them, and most press the button again. If zone C is lost instead, no election is needed, and nobody notices. 

**PostgreSQL can't do this alone.** Its documentation says that it doesn't provide the software to notice a failed leader [[32]](#r32). With the setup of [Quorum Commit in PostgreSQL](#zd-12), somebody else has to notice the loss, lock out A, choose the replica with the longer log and make it the leader. That's a program such as Patroni, which keeps its own notes in a small store with a vote, or the provider's managed database [[33]](#r33). That store needs three zones as well.

How such votes work in detail is the subject of [Quorums](../../../distributed-systems/replication-mechanics/quorums/README.md).

Sources: [[32]](#r32)[[33]](#r33)

<a id="zf-15"></a>
## `ZF-15` Zonal Shift
<!-- Losing a Zone |  | How traffic is moved when a zone still answers, but slowly -->
A house that has burnt down is a clear case. A neighbor who opens the door after ten minutes is worse, because everybody still goes there. A dead zone fails its health checks. A slow zone passes them. Then the right move is to take the whole zone out of service first, and to look for the cause later.

With a third of the servers slow, a click that calls several services in random zones is hit far more often than one in three.

| Calls behind one click | 1 | 3 | 5 | 10 |
|---|---:|---:|---:|---:|
| Clicks that touch the slow zone, 1 - (2/3)ⁿ (**calc**) | 33 % | 70 % | 87 % | 98 % |

1. **See it.** Compare the zones with each other and not with a fixed limit: the slowest 1 % of requests per zone, same service, same minute.
2. **Shift.** The load balancer stops using the zone. On AWS, a zonal shift must have an expiry of at most 72 hours, which can be extended [[12]](#r12).
3. **Wait for old connections.** Clients that keep a connection stay in the zone until it closes. AWS speaks of a few minutes or longer [[12]](#r12).
4. **Move the leader.** Until the orders database has a leader in B, every commit still starts in the slow zone.
5. **Shift back in quiet hours.** The caches in the zone are cold by then.

A shift is a deliberate loss of a zone, so it's only safe with the spare of [N+1 Zone Capacity](#mz-08).

Sources: [[12]](#r12)

<a id="zf-16"></a>
## `ZF-16` Zonal, Regional & Global Control Planes
<!-- Losing a Zone |  | What still works when the desk is empty, and which desk stands in one region -->
Ida's album was safe, and her phone number was on the drowned fridge. In a cloud the phone number is the **control plane**: the part that creates and changes things. The **data plane** does the daily work and should go on without it, as the rooms of a hotel stay open when nobody is at the desk. Each service has both, at one of three levels.

| Level | Examples on AWS | Lost with | Where the copies are |
|---|---|---|---|
| zonal | server, subnet, ordinary disk | its zone | nowhere else, that's your job |
| regional | S3, DynamoDB, load balancer, the interface that starts servers | its software, or more zones than it was built for | spread over zones by the provider |
| global | IAM (who may do what), Route 53 (names, DNS), CloudFront | for changes: the region of its control plane | data plane in many places, control plane in one region |

Why is a control plane global at all? Because some things must exist once in the world: a name, an account, a permission. Somebody has to decide who was first, and one place decides fastest. AWS lists where those places are [[8]](#r8).

| Control plane in us-east-1 | In us-west-2 |
|---|---|
| IAM, Organizations, account management, Route 53, CloudFront, its WAF and certificates, Shield Advanced | Global Accelerator, Network Manager, Application Recovery Controller, S3 Multi-Region Access Points |

- **Running is not changing.** With us-east-1 down, IAM still checks requests elsewhere and Route 53 still answers. What fails is creating a role or changing a record.
- **Some names lie.** Creating or deleting an S3 bucket depends on us-east-1 in every region, because bucket names are unique [[8]](#r8).
- **For Marola**: if the plan for losing R1 says "change the DNS record", it needs a desk that may stand in the region that was lost. AWS now offers a standby for Route 53 changes in us-west-2 [[8]](#r8). A health check that already exists needs no change at all. That idea is [Static Stability](../../../reliability-performance/resilience-patterns/static-stability/README.md), and the split itself is [Control Plane vs Data Plane](../../../system-design/core-trade-offs/control-plane-vs-data-plane/README.md).
- **Test**: write down every step of the plan, and next to it the region whose desk it needs. No line may name the region that's gone.

Sources: [[8]](#r8)

<a id="zf-17"></a>
## `ZF-17` Losing Two of Three Zones
<!-- Losing a Zone |  | Why the second lost zone isn't twice as bad, but the end -->
With one house gone, Emil and Lena go on. With two gone, Lena sits alone and doesn't know if the others are dead or only can't be reached. If she went on alone, and Emil did the same, there would be two different albums. So she stops.

**Files have the same edge.** Storage that survives the loss of f of N zones must be able to rebuild everything from the N - f that remain. So it needs at least N / (N - f) times the space.

| Zones that may be lost, of 3 | Least space per byte (**calc**) | Marola's 3 PB of files need |
|---:|---:|---:|
| 0 | 1.0 | 3 PB |
| 1 | 3 / 2 = 1.5 | 4.5 PB |
| 2 | 3 / 1 = 3.0 | 9 PB |

S3 is built for the second row: it's "designed to withstand the total loss of a single Availability Zone" [[10]](#r10). Nobody pays for the third row by default.

**How likely is it?** If each zone were down 4 hours a year (**set**) and all independently, two would be down together for 3 x (4 / 8,760)² x 8,760 h = 20 seconds a year. The real cases below lasted hours and months. They don't come from bad luck twice, they come from one common cause, and the formula has no place for it.

Sources: [[10]](#r10)

<a id="zf-18"></a>
## `ZF-18` Zone SLA Credits
<!-- Losing a Zone |  | Which outages the contract pays for, and which it doesn't -->
An insurance for Nora's house wouldn't bring back a single photo. The contract of a cloud, the [SLA](../../../reliability-performance/reliability-targets/service-level-agreements/README.md) (service level agreement), is less than that: a discount on the next bill. AWS's contract for servers has two promises, both in the version of May 25, 2022 [[18]](#r18). The region promise of 99.99 % counts only minutes in which **all** your servers, in two or more zones, can't be reached from outside. The promise for a single server is 99.5 %. The credit is a share of the server bill, which is $420,480 + 210,240 = $630,720 with the spare for three zones.

| All zones down for | Uptime in the month | Credit | In dollars | Revenue Marola loses |
|---:|---:|---:|---:|---:|
| 4 min | 99.991 % | 0 % | 0 | 1,142 |
| 1 h | 99.863 % | 10 % | 63,072 | 17,123 |
| 8 h | 98.904 % | 30 % | 189,216 | 136,986 |
| 24 h | 96.712 % | 30 % | 189,216 | 410,959 |
| 48 h | 93.425 % | 100 % | 630,720 | 821,918 |

By hand for one hour: 1 - 1 / 730 = 99.863 %, which is below 99.99 % and above 99.0 %, so 10 % of $630,720.

- **It pays nothing for the worst days.** The contract excludes causes outside AWS's reasonable control, force majeure among them, and everything that your own software or actions caused [[18]](#r18). After a flood or a war the credit may be zero. The table holds only for outages that count.
- **Surprise**: for one total hour that counts, the credit is larger than the lost revenue, and for eight hours too: 189,216 / 17,123 = 11 hours. After a whole day Marola pays, and customers who have left aren't in this sum.
- **The likely outage pays almost nothing.** One zone is down for an hour, Marola had no spare, and the shop is unusable at the peak: $28,539 lost. The region promise isn't broken, because servers in B and C can be reached. A single server reached 99.863 %, which is above 99.5 %. What remains is the hour that isn't charged: 6,667 vCPU x 0.048 = $320.
- **A broken control plane pays nothing** under this contract, because running servers keep their connection. Google's contract counts connection and disk access too [[19]](#r19).
- **It must be claimed**, with logs, by the end of the second billing cycle after the incident [[18]](#r18).

Sources: [[18]](#r18)[[19]](#r19)

<a id="rc-19"></a>
## `RC-19` OVHcloud Strasbourg, March 10, 2021
<!-- Real Cases | When the border didn't hold | How one fire took four buildings off the net, and the backups with them -->
**What people saw.** In the night, about 3.6 million websites stopped answering. Some never came back.

**What happened inside.** OVH, a French provider, had four data centers in operation on one site: SBG1 to SBG4. The names look like zones, and they stood next to each other [[14]](#r14).

![One site with four buildings. SBG2 has burnt down. The fire reached SBG1, where 4 of 12 rooms burnt, and was stopped at SBG3 by a fire wall. SBG4 lost its power](./figures/strasbourg.svg)
*Figure 14: Four names, one fence. Fire crossed one border. And because the site had no single switch, cutting the power took hours and hit all four. Schematic, not to scale.*

| Time | From the official report [[14]](#r14) |
|---|---|
| 00:35 | alarm. The fire starts almost at once at batteries and at a power converter, in rooms without automatic extinguishing |
| 00:42 | the fire brigade is called, and arrives at 00:59 |
| 01:13 and 01:28 | OVH switches off the emergency power of SBG2, then of the other three |
| 01:42 | the first floor burns completely, and the way up can't be stopped anymore |
| 01:50 | the grid operator cuts the line to the site from afar, because the site has no general switch within easy reach |
| 03:28 | the last current on the site is gone, 2 h 46 min after the call |
| 10:02 | the fire is out. SBG2 is destroyed, SBG1 has lost 4 of 12 rooms, a wall rated for 2 hours saved SBG3 |

**The cause that matters here.** Why the first device burnt was never fully settled. Why data was lost is clear: copies stood on the same site. Two customers, Bati Courtage and Bluepad, had paid extra for backups. OVH had to tell the first one that they were "stored in the same building" as the server [[28]](#r28). In 2023 a court in Lille ordered OVH to pay the two about €250,000 together. In 2025 the court of appeal in Douai reduced the first of these sums a lot. The contract said "physically isolated", and in the court's reading that means separate, and not far away [[29]](#r29).

**What was changed.** The report doesn't say what OVH rebuilt. The investigators recommend fire-resistant walls and floors between rooms, above all between those that back each other up [[14]](#r14).

**What helps against it.** Ask for the address, not for the word: "isolated", "redundant" and "backup" promise no distance.

**In Riverside**: Nora paid for a second album in a safe place, and it was in the bedroom.

Sources: [[14]](#r14)[[28]](#r28)[[29]](#r29)

<a id="rc-20"></a>
## `RC-20` Google Paris, April 25, 2023
<!-- Real Cases |  | How water in one of three buildings stopped the desk of a whole region -->
**What people saw.** One building in Paris has water damage, and in the whole region `europe-west9` nobody can start or change anything. Consoles show errors even to customers in other countries.

**What happened inside.** The region has three buildings with separate power, cooling and network. Two of them kept running. But the region's control plane keeps its state in Spanner, Google's own database. A regional Spanner has three copies, each meant for another zone [[30]](#r30). Here two of the three stood in the building that lost its power, in two different clusters. Google says so itself [[15]](#r15). A **cluster** is a group of servers with its own network and cooling, so on a list the two looked separate.

![Three buildings. The first, with water, fire and no power, holds copies 1 and 2. The second runs and holds copy 3, which is one of three and no majority. The third runs and holds no copy](./figures/paris.svg)
*Figure 15: Two buildings were healthy and couldn't help, because two of the three copies stood in the third. After Google's report [[15]](#r15).*

| Time, US Pacific | From Google's report [[15]](#r15) |
|---|---|
| April 25, 16:46 | a cooling pipe leaks, in a part of the building that isn't Google's. The water reaches a battery room |
| 19:14 | smoke. By 19:42 one cluster is switched off as a precaution, with 58 % of the servers in zone a |
| 23:04 | the fire marshal orders the power of the building off. **In this minute the region loses its majority** |
| April 26, 03:38 | Google takes the region off the list that global services ask. Consoles elsewhere work again |
| 12:47 | Spanner has a majority again, 13 h 43 min later |
| 14:42 | IAM, which depends on Spanner, is back |

**It wasn't only the desk.** Google also rents out disks with copies in two zones. 79 % of those in the region had one copy in the lost building and a healthy one elsewhere. But which copy counts is written down in Spanner. Without it these disks could only be read, not written [[15]](#r15).

**The value that was the cause**: the building of one copy. For 6 hours and 18 minutes the fire was a problem of one zone, because the wrong copy still had power.

**What was changed.** Google checks the placement of Spanner's copies region by region, and repairs the global calls that failed because one region didn't answer [[15]](#r15).

**What helps against it.** Three copies in three zones is a statement about a plan, and copies are moved later. A daily check that reads the zone of each copy finds it. The program below also shows a hint that nobody would call an alarm: the wrong arrangement is *faster*, because the second copy is so near.

**In Riverside**: Emil's album was standing in Nora's house, and nobody had looked.

Sources: [[15]](#r15)[[30]](#r30)

<a id="rc-21"></a>
## `RC-21` AWS Middle East, March 2026
<!-- Real Cases |  | What happens when zones don't fail one at a time, and data is gone for good -->
**What people saw.** On March 1, 2026, drones hit data centers of AWS in the United Arab Emirates. Less than a day later nobody could start a server in the region. In September AWS said that some data will never come back.

![The number of zones with power over 30 hours. It falls from 3 to 2 after half an hour and to 1 after almost 19 hours. The 18 hours between, with two healthy zones, are marked](./figures/gulf.svg)
*Figure 16: What stood only in the first zone was out of reach within half an hour. For everything else there were 18 hours to copy it out before the second zone went. Times from AWS's status page [[10]](#r10).*

| Time, UTC | What AWS wrote [[10]](#r10) |
|---|---|
| March 1, 12:00 to 12:30 | zone `mec1-az2` is hit. The fire department cuts power and generators. AWS gives both times |
| 12:51 | first message on the status page |
| 13:19 | starting servers in the other zones "should succeed" |
| 16:59 | longer waits there, because of increased demand |
| March 2, 06:46 | a second zone, `mec1-az3`, has lost power. No new servers in the region. Existing ones in `mec1-az1` run on |
| 10:53 | S3 ran normally with one zone lost. With two, "high failure rates" for reading and writing |
| April 30 | the region is "currently unable to reliably support customer applications" |
| September | access to data held only in `mec1-az2` can't be restored. Work on the other two zones goes on [[17]](#r17) |

**Bahrain** is the harder case. A drone hit close to one building in March [[10]](#r10), and a second zone was damaged in April [[16]](#r16). In September AWS wrote that the damage "exceeded what our regional and multi-AZ services are designed to withstand", and that data held only in this region can't be restored [[17]](#r17). Copies in all zones of the region were no protection there.

**The assumption that was the cause**: independence. All zones of a region lie within about 100 km, so they share a weather, a power grid, a government and a war.

**What was changed.** AWS says that it's replacing the damaged infrastructure and will report on Bahrain in early 2027 [[17]](#r17). A change of the design isn't public.

**What helps against it.** One copy in another region, made before the first zone is lost, and tested. For Marola a nightly backup costs $1,520 a month and a running copy $1,481.

**In Riverside**: this is the flood, and it came to one house first.

Sources: [[10]](#r10)[[16]](#r16)[[17]](#r17)

<a id="rc-22"></a>
## `RC-22` AWS Virginia, October 20, 2025
<!-- Real Cases |  | How an empty DNS record stopped a region in which every building was fine -->
**What people saw.** Many well-known apps fail for hours. No fire, no water, all zones have power.

**What happened inside.** DynamoDB, a database that many other AWS services use themselves, has one address for the region. Two copies of a program that keeps this address up to date worked at the same time. A slow one wrote an old plan over the new one, and the other one then deleted that old plan. The address was left empty [[31]](#r31).

```mermaid
flowchart TB
  D["Empty address for<br/>DynamoDB, 23:48"] --> N["Nobody finds<br/>DynamoDB until 02:25"]
  N --> L["The service that starts<br/>servers loses its leases"]
  L --> S["No new servers<br/>until 10:37"]
  S --> H["Network settings<br/>arrive late"]
  H --> B["Load balancers doubt<br/>healthy servers"]
```
*Figure 17: One empty record travels through services that depend on each other. No zone border lies on this way. Times in US Pacific, October 19 and 20.*

A **lease** is a claim on a physical server that runs out if it isn't renewed every few minutes. Renewing it needed DynamoDB. A server without a lease gets no new customers, so when the leases had run out, the region looked full.

**The cause**: two writers without a fresh check of who is newer. From 23:48 to 14:20 the next day it was 14 h 32 min. Running servers went on, and customers with a copy of their table in another region could use it there [[31]](#r31).

**What was changed.** AWS switched this automation off worldwide until the race is repaired, and announced a limit on how much capacity a load balancer may remove at once [[31]](#r31).

**What helps against it.** Not a fourth zone. A second region helps, and before that a design that needs no new servers in the bad hours: the spare of [N+1 Zone Capacity](#mz-08). The whole story is in [AWS DynamoDB Outage (2025)](../../../reliability-performance/outage-case-studies/aws-dynamodb-outage/README.md).

**In Riverside**: all houses stand, and on every street sign in the quarter somebody has painted over the names.

Sources: [[31]](#r31)

# Build your own
A cloud with three zones and a second region, in about 110 lines of Python. It starts with Nora's albums and ends with the mistake of Paris.

<a id="by-23"></a>
## `BY-23` Region Simulator in Five Steps
<!-- Build Your Own | Python, no packages | How to write an order to three zones, take one away, and count what's lost -->
You need Python 3.9 or later (`python3 --version` shows yours). Save the five programs as `step1.py` to `step5.py` in one folder, open a terminal in that folder, and type the line after the `$`. Each step uses the ones before it and shows only what's new.

**Step 1: the albums.** Everything rests on one idea: a copy knows all the places it stands in, from the room to the quarter. An event takes every copy that stands in its place.

```python
"""Step 1: which album survives which night? One photo a day, and today is Thursday."""
ALBUMS = {  # name: (the places it stands in, days between two deliveries)
    "living room": ({"living room", "Nora's house", "Riverside"}, 1),
    "bedroom":     ({"bedroom", "Nora's house", "Riverside"}, 1),
    "Emil":        ({"Emil's house", "Riverside"}, 1),
    "Lena":        ({"Lena's house", "Riverside"}, 1),
    "Grandma Ida": ({"Ida's house", "the mountains"}, 7),
}
SUNDAY, TODAY = 0, 4                    # a parcel leaves every Sunday
def photos(every):                      # 1,000 on Sunday evening, then one a day
    return 1000 + (TODAY - SUNDAY) // every * every

if __name__ == "__main__":
    for night, place in [("burst pipe", "living room"), ("fire", "Nora's house"), ("flood", "Riverside")]:
        left = {name: photos(every) for name, (places, every) in ALBUMS.items() if place not in places}
        lost = photos(1) - max(left.values())
        print(f"{night:10} {len(left)} albums left ({', '.join(left)}), photos lost: {lost}")
```

```text
$ python3 step1.py
burst pipe 4 albums left (bedroom, Emil, Lena, Grandma Ida), photos lost: 0
fire       3 albums left (Emil, Lena, Grandma Ida), photos lost: 0
flood      1 albums left (Grandma Ida), photos lost: 4
```

These are the three rows of the table in [Night of the Flood](#id-02). `set` brackets like `{"bedroom", "Nora's house", "Riverside"}` hold the places, and `place not in places` is the whole theory of fault domains.

**Step 2: milliseconds.** The walk to Emil becomes 60 km of glass, and gluing becomes a disk write. The heart is the last line of `write`: sort the answers by time and take the one with number `need`.

```python
"""Step 2: the same rule in milliseconds. A copy is written, answers, and the leader waits for the second one."""
MS_PER_KM = 0.0049                      # light in glass, one way
FLUSH = 0.9                             # ms until a record is safely on a disk
class Copy:
    def __init__(self, name, zone, region="R1"):
        self.name, self.zone, self.region, self.log = name, zone, region, {}
def one_way(a, b):                      # ms between two copies
    km = 1000 if a.region != b.region else 60 if a.zone != b.zone else 0
    return km * MS_PER_KM
def write(leader, copies, order, now, need, slow=None):
    """Send to everybody at once. Return the moment at which `need` copies have answered."""
    answers = []
    for c in copies:
        flush = 12.0 if c.name == slow else FLUSH
        c.log[order] = now + one_way(leader, c) + flush
        answers.append((c.log[order] + one_way(c, leader), c.name))
    return sorted(answers)[need - 1]

if __name__ == "__main__":
    A, B, C, R2 = Copy("A", "A"), Copy("B", "B"), Copy("C", "C"), Copy("R2", "D", "R2")
    for text, copies, need in [("one zone", [A], 1), ("three zones, wait for 2", [A, B, C], 2),
                               ("three zones, wait for 3", [A, B, C], 3), ("wait for the other region", [A, R2], 2)]:
        ms, who = write(A, copies, 7731, 0.0, need, slow="C")
        print(f"{text:26} green tick after {ms:6.3f} ms, the answer that counted came from {who}")
```

```text
$ python3 step2.py
one zone                   green tick after  0.900 ms, the answer that counted came from A
three zones, wait for 2    green tick after  1.488 ms, the answer that counted came from B
three zones, wait for 3    green tick after 12.588 ms, the answer that counted came from C
wait for the other region  green tick after 10.700 ms, the answer that counted came from R2
```

C is slow in this run. Whoever waits for two copies doesn't notice, and whoever insists on three waits 12.6 ms. The second row is order 7731 from the [slow motion](#zd-10).

**Step 3: take a zone away.** An order comes every 31.5 ms, for 15 minutes. After 10.7 seconds something fails. An order is *lost* if the buyer saw the tick and no copy is left. It's *refused* if it never got a tick.

```python
"""Step 3: take a zone away at the busiest hour and count."""
from step2 import Copy, write
GAP = 31.5                              # ms between two orders at the peak
ELECTION, SWITCH = 3_000, 600_000       # ms: the copies elect a leader; a person decides to move
FAIL, END = 10_700, 900_000             # ms: the failure, and the end of the run
def run(copies, need, dead):
    """dead(copy) is True for every copy that the failure takes. Returns ms per order, lost, refused."""
    confirmed, refused = {}, 0
    left = [c for c in copies if not dead(c)]
    if len(left) <= len(copies) // 2: pause = None      # no majority: nobody may go on
    else: pause = 0 if copies[0] in left else ELECTION  # the leader lives, or a new one is elected
    for n in range(int(END / GAP)):
        now = n * GAP
        if now < FAIL:
            confirmed[n] = write(copies[0], copies, n, now, need)[0] - now
        elif pause is not None and now >= FAIL + pause:
            confirmed[n] = write(left[0], left, n, now, need)[0] - now
        else:
            refused += 1
    lost = [n for n in confirmed if not any(n in c.log for c in left)]
    return confirmed[0], len(lost), refused
def zones():
    return [Copy("A", "A"), Copy("B", "B"), Copy("C", "C")]
def show(text, result):
    print(f"{text:34} {result[0]:5.1f} ms   lost {result[1]:4}   refused {result[2]:6,}")

if __name__ == "__main__":
    show("one copy, zone A gone", run([Copy("A", "A")], 1, lambda c: c.zone == "A"))
    show("three zones, zone A gone", run(zones(), 2, lambda c: c.zone == "A"))
    show("three zones, the region gone", run(zones(), 2, lambda c: c.region == "R1"))
```

```text
$ python3 step3.py
one copy, zone A gone                0.9 ms   lost  340   refused 28,231
three zones, zone A gone             1.5 ms   lost    0   refused     95
three zones, the region gone         1.5 ms   lost  340   refused 28,231
```

By hand: until the failure, 10,700 / 31.5 = 339.7, so orders 0 to 339 were confirmed, which is 340. The election takes 3,000 / 31.5 = 95 orders. In the last row three zones are exactly as good as one: everything is lost, and the shop never comes back.

**Step 4: the second region.** `parcel` is the moment at which the next parcel after the tick leaves. An order is lost if the region goes between its tick and its parcel. Moving to R2 is decided by a person, and takes 10 minutes here (**set**).

```python
"""Step 4: a copy in a second region, by parcel or with every order."""
from step2 import FLUSH, Copy, one_way
from step3 import END, FAIL, GAP, SWITCH, run, show, zones
def run_two_regions(every):
    """Region R1 disappears. every = ms between two parcels to R2, 0 = each order waits for R2."""
    copies, r2 = zones(), Copy("R2", "D", "R2")
    ms = run(copies, 2, lambda c: False)[0]
    far = one_way(copies[0], r2)
    if every == 0:
        ms = max(ms, far + FLUSH + far)
    lost = refused = 0
    for n in range(int(END / GAP)):
        tick = n * GAP + ms             # the buyer sees the green tick
        parcel = tick if every == 0 else -(-tick // every) * every
        if tick < FAIL <= parcel:
            lost += 1                   # it was confirmed, and its parcel never left
        elif FAIL <= tick < FAIL + SWITCH:
            refused += 1
    return ms, lost, refused

if __name__ == "__main__":
    for text, every in [("a parcel every minute", 60_000), ("a parcel every second", 1000), ("R2 answers every order", 0)]:
        show(text, run_two_regions(every))
```

```text
$ python3 step4.py
a parcel every minute                1.5 ms   lost  340   refused 19,048
a parcel every second                1.5 ms   lost   22   refused 19,048
R2 answers every order              10.7 ms   lost    0   refused 19,047
```

The last parcel left at 10,000 ms, so 700 ms of orders are lost: 700 / 31.5 = 22. With one parcel a minute none had left yet, and all 340 are gone. If R2 answers every order, nothing is lost and each tick takes 10.7 ms. The 10 minutes are the same in all three rows: 600,000 / 31.5 = 19,048 orders, give or take one. **A better copy saves data. Only practice saves time.**

**Step 5: break it.** This is Paris. The copies are still called A, B and C, but B was built in A's zone.

```python
"""Step 5, break it: three copies called A, B and C, and B was built in the wrong building."""
from step2 import Copy
from step3 import run, show
def zones_that_stop_us(copies):
    """Every zone whose loss leaves no majority. Has to be empty."""
    majority = len(copies) // 2 + 1
    return [z for z in sorted({c.zone for c in copies}) if sum(c.zone != z for c in copies) < majority]

if __name__ == "__main__":
    wrong = lambda: [Copy("A", "A"), Copy("B", "A"), Copy("C", "C")]
    show("before anything fails", run(wrong(), 2, lambda c: False))
    show("zone C gone", run(wrong(), 2, lambda c: c.zone == "C"))
    show("zone A gone", run(wrong(), 2, lambda c: c.zone == "A"))
    print("zones that stop us:", zones_that_stop_us(wrong()))
```

```text
$ python3 step5.py
before anything fails                0.9 ms   lost    0   refused      0
zone C gone                          0.9 ms   lost    0   refused      0
zone A gone                          0.9 ms   lost    0   refused 28,231
zones that stop us: ['A']
```

Before the failure everything looks fine, and even better: a tick takes 0.9 ms instead of 1.5, because the second copy is next door. Losing zone C does no harm. Losing zone A ends the service for good, although C is healthy and holds every order it was sent. `zones_that_stop_us` finds the mistake on an ordinary day. In a real system it reads the zone ID of each replica once a day and must return an empty list.

What the simulator leaves out: the way between the buyer and the shop, orders that queue behind each other, and copies that fall behind. After the move to R2 it writes to a single copy there, which you wouldn't do for longer than you must.

The folder of this page has two more programs: `zones.py` prints the tables of Level 2 and 3, and `pg_quorum.sh` starts the four PostgreSQL servers.

<a id="by-24"></a>
## `BY-24` Exercises
<!-- Build Your Own |  | Four questions from a parcel a day to a million disk writes -->
Put each answer into the folder of the five steps and run it there.

**1. Easy.** Nora sends a parcel every 7, 3 or 1 days. How many photos does the flood on Thursday take?

<details><summary>Answer</summary>

```python
import step1
for every in (7, 3, 1):
    print(f"a parcel every {every} days: {step1.photos(1) - step1.photos(every)} photos lost")
```
```text
a parcel every 7 days: 4 photos lost
a parcel every 3 days: 1 photos lost
a parcel every 1 days: 0 photos lost
```

With 3 days between parcels the last one left on Wednesday, so Thursday's photo is missing.

</details>

**2. Medium.** Five copies stand in three zones, two in A, two in B, one in C. May any zone fail? What may fail after that? And is there any way to put three copies into only two zones?

<details><summary>Answer</summary>

```python
from itertools import product
from step2 import Copy
from step5 import zones_that_stop_us
five = [Copy(str(i), z) for i, z in enumerate("AABBC")]
print("five copies, 2 + 2 + 1:", zones_that_stop_us(five))
left = [c for c in five if c.zone != "A"]
print(len(left), "left after zone A, 3 are needed")
good = [p for p in product("AB", repeat=3) if not zones_that_stop_us([Copy(z, z) for z in p])]
print("good ways to put three copies into two zones:", good)
```
```text
five copies, 2 + 2 + 1: []
3 left after zone A, 3 are needed
good ways to put three copies into two zones: []
```

Any zone may go. If it's A, exactly the three needed copies are left, and one more dead server stops everything. For two zones there's no good way: one of them always holds the majority.

</details>

**3. Medium.** Step 4 lost 22 orders, because the region went 700 ms after a parcel. How many are lost on average, if it can go at any moment?

<details><summary>Answer</summary>

```python
from step3 import GAP
ticks = [n * GAP + 1.488 for n in range(4000)]
for every in (1000, 4000, 60_000):
    moments = [every + every * i / 500 for i in range(500)]        # the region can go at any moment
    lost = [sum(fail // every * every < t < fail for t in ticks) for fail in moments]
    print(f"parcel every {every:6,} ms: {sum(lost) / 500:6.1f} lost on average, by formula {every / 2 / GAP:6.1f}")
```
```text
parcel every  1,000 ms:   16.0 lost on average, by formula   15.9
parcel every  4,000 ms:   63.8 lost on average, by formula   63.5
parcel every 60,000 ms:  950.7 lost on average, by formula  952.4
```

On average half an interval is lost. For Marola that's 16 orders with one parcel a second, and 952 with one a minute.

</details>

**4. Hard.** One disk write in 100 takes 12 ms. Show with a million commits that waiting for the faster of two partners halves the slow commits, and say why it can't get below 1 %.

<details><summary>Answer</summary>

```python
import random
random.seed(1)
flush = lambda: 12.0 if random.random() < 0.01 else 0.9
N, fixed, either = 1_000_000, 0, 0
for _ in range(N):
    a, b, c = flush(), flush(), flush()
    fixed += max(a, b) > 1                  # A and always B
    either += max(a, min(b, c)) > 1         # A and the faster of B and C
print(f"slow commits: fixed partner {fixed / N:.2%}, the faster of two {either / N:.2%}")
```
```text
slow commits: fixed partner 1.99%, the faster of two 1.01%
```

The formulas in [Two-Zone Commit](#zd-10) say 1.99 % and 1.01 %. The leader's own disk has to be fast in both cases, and it's slow once in 100. To get below that, any two of all three copies would have to be enough, including two without the leader.

</details>

# Reference
Corrections, formulas, terms and sources, to look things up.

<a id="rf-25"></a>
## `RF-25` What People Get Wrong
<!-- Reference | Corrections, terms, sources | Seven sentences that sound right, and what's true instead -->
| People say | True is |
|---|---|
| "We run in three zones, so our data is safe." | From the loss of one zone. In Bahrain several zones were damaged, and data held only in that region couldn't be restored. One copy has to be in another region |
| "We have a backup." | Where? In Strasbourg some stood in the same building |
| "Zone a is zone a." | On AWS and Azure only within one account or subscription. Compare zone IDs |
| "If a zone goes, autoscaling starts new servers." | Everybody else's does too, in the same minute. The spare must already run |
| "Two zones are half as good as three." | They need twice the spare, and can't hold a majority when the wrong one goes |
| "Three zones in three buildings." | Not in three of Google's regions, and nowhere unless you check your own copies |
| "99.99 % means under five minutes of outage a month." | It's the line below which you get a discount. It promises money, not minutes |

<a id="rf-26"></a>
## `RF-26` Formulas & Glossary
<!-- Reference |  | The sums of the page, and its terms with their place in Riverside -->
| To compute | Formula | For Marola |
|---|---|---|
| round trip | 2 x km of fiber x 4.9 µs | 60 km: 0.588 ms |
| commit in two zones | round trip + disk write | 0.588 + 0.9 = 1.488 ms |
| spare for N zones | peak / (N - 1) | 20,000 / 2 = 10,000 vCPU |
| lost with parcels | half the interval x orders per second | 0.5 s x 31.7 = 16 |
| space to survive f of N zones | N / (N - f) | 3 / 2 = 1.5 |
| clicks that touch a slow zone | 1 - (2/3)ⁿ for n calls | 5 calls: 87 % |

| Term | Meaning | In Riverside |
|---|---|---|
| Availability zone | one or more data centers that are meant to fail alone | one family's house |
| Region | several zones within about 100 km, with a control plane of its own | the quarter |
| Zone ID | name of the physical zone, equal in all accounts | the address, not "my neighbor on the left" |
| Fault domain | everything that one fault takes down | the room, the house, the quarter |
| Control plane | the part that creates and changes things | the phone number on the fridge |
| Data plane | the part that does the work, and should run on without the control plane | the albums |
| Quorum | the number of copies that must agree, here 2 of 3 | glued in at two houses |
| N + 1 | one zone more than the load needs | the spare beds |
| Zonal shift | taking a zone out of traffic on purpose | nobody goes to the slow neighbor for now |
| Recovery point | how much of the newest data may be lost | the days since the last parcel |

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | AWS, "What is Infrastructure Performance for AWS Network Manager?", read December 22, 2026 [link](https://docs.aws.amazon.com/network-manager/latest/infrastructure-performance/what-is-nmip.html) | `read` |
| <a id="r2"></a>2 | AWS, "Regions and Availability Zones", read December 22, 2026 [link](https://aws.amazon.com/about-aws/global-infrastructure/regions_az/) | `read` |
| <a id="r3"></a>3 | AWS, *AWS Fault Isolation Boundaries*, "Availability Zones", read December 22, 2026 [link](https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/availability-zones.html) | `read` |
| <a id="r4"></a>4 | Microsoft, "What are availability zones?", read December 22, 2026 [link](https://learn.microsoft.com/en-us/azure/reliability/availability-zones-overview) | `read` |
| <a id="r5"></a>5 | Google Cloud, "Geography and regions", read December 22, 2026 [link](https://docs.cloud.google.com/docs/geography-and-regions) | `read` |
| <a id="r6"></a>6 | Google Cloud, "Regions and zones" (Compute Engine), read December 22, 2026 [link](https://docs.cloud.google.com/compute/docs/regions-zones) | `read` |
| <a id="r7"></a>7 | AWS, "Availability Zone IDs for your AWS resources", read December 22, 2026 [link](https://docs.aws.amazon.com/ram/latest/userguide/working-with-az-ids.html) | `read` |
| <a id="r8"></a>8 | AWS, *AWS Fault Isolation Boundaries*, "Global services", read December 22, 2026 [link](https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/global-services.html) | `read` |
| <a id="r9"></a>9 | Weiss, Furr, "Static stability using Availability Zones", *Amazon Builders' Library* [link](https://aws.amazon.com/builders-library/static-stability-using-availability-zones/) | `read` |
| <a id="r10"></a>10 | AWS Health Dashboard, "Middle East (UAE) Region Availability", entries from March 1, 2026, in the copy kept by awsdown.com, because AWS's own page can't be read without a browser [link](https://awsdown.com/incidents/evt-AWS_MULTIPLE_SERVICES_OPERATIONAL_ISSUE_5E6B8_EF2498889B5) | `read` |
| <a id="r11"></a>11 | AWS, "Zonal autoshift in ARC", read December 22, 2026 [link](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-autoshift.html) | `read` |
| <a id="r12"></a>12 | AWS, "How a zonal shift works", read December 22, 2026 [link](https://docs.aws.amazon.com/r53recovery/latest/dg/arc-zonal-shift.how-it-works.html) | `read` |
| <a id="r13"></a>13 | Wiggers, "AWS Cannot Restore Data Held Only in Damaged Middle East Availability Zones", *InfoQ*, September 2026 [link](https://www.infoq.com/news/2026/09/aws-middle-east-data-loss/) | `read` |
| <a id="r14"></a>14 | BEA-RI, *Rapport d'enquête sur l'incendie au sein du centre de stockage de données OVH situé à Strasbourg (67) le 10 mars 2021*, MTE-BEARI-2022-005, May 2022, archived copy [link](https://web.archive.org/web/2023id_/https://www.igedd.developpement-durable.gouv.fr/IMG/pdf/rapport_ovh_67_vdif_cle01cf13.pdf) | `read` |
| <a id="r15"></a>15 | Google Cloud Service Health, "Multiple Google Cloud services in the europe-west9-a zone are impacted", incident report of June 23, 2023 [link](https://status.cloud.google.com/incidents/dS9ps52MUnxQfyDGPfkY) | `read` |
| <a id="r16"></a>16 | "AWS's war-damaged data centres in Bahrain and UAE still offline", *Developing Telecoms*, September 2026 [link](https://www.developingtelecoms.com/telecom-technology/data-centres-networks/20842-awss-war-damaged-data-centres-in-bahrain-and-uae-still-offline.html.md) | `read` |
| <a id="r17"></a>17 | Swinhoe, "AWS 'unable to restore access' to data centers hit by Iran strikes", *Data Center Dynamics*, September 16, 2026, with AWS's text [link](https://www.datacenterdynamics.com/en/news/aws-unable-to-restore-access-to-data-centers-hit-by-iran-strikes/) | `read` |
| <a id="r18"></a>18 | AWS, "Amazon Compute Service Level Agreement", version of May 25, 2022 [link](https://aws.amazon.com/compute/sla/) | `read` |
| <a id="r19"></a>19 | Google Cloud, "Compute Engine Service Level Agreement", read December 22, 2026 [link](https://cloud.google.com/compute/sla) | `read` |
| <a id="r20"></a>20 | Microsoft, "Azure network round-trip latency statistics", data of July 30, 2026 [link](https://learn.microsoft.com/en-us/azure/networking/azure-network-latency) | `read` |
| <a id="r21"></a>21 | Akiyama, latency between AWS zones in Tokyo and Osaka as percentiles, measured with sockperf (in Japanese), *DevelopersIO* by Classmethod, July 13, 2026 [link](https://dev.classmethod.jp/articles/tokyo-osaka-az-latency/) | `read` |
| <a id="r22"></a>22 | PostgreSQL 17 documentation, "Replication", `synchronous_standby_names` [link](https://www.postgresql.org/docs/17/runtime-config-replication.html) | `read` |
| <a id="r23"></a>23 | PostgreSQL 17 documentation, "Log-Shipping Standby Servers", synchronous replication [link](https://www.postgresql.org/docs/17/warm-standby.html) | `read` |
| <a id="r24"></a>24 | AWS, "Using Amazon Aurora Global Database", read December 22, 2026 [link](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-global-database.html) | `read` |
| <a id="r25"></a>25 | AWS, "Amazon EBS now supports multi-Availability Zone volumes", November 30, 2026 [link](https://aws.amazon.com/about-aws/whats-new/2026/11/ebs-multi-az-volumes/) | `read` |
| <a id="r26"></a>26 | Suzuki, "I Measured the Write Latency (QD1) of Amazon EBS-Backed Multi-AZ Volumes Across Different AZ Pairs", *DevelopersIO* by Classmethod, December 2, 2026 [link](https://dev.classmethod.jp/en/articles/ebs-multi-az-volumes-az-pair-latency/) | `read` |
| <a id="r27"></a>27 | AWS CLI 2.44.7 Command Reference, `describe-availability-zones` [link](https://docs.aws.amazon.com/cli/latest/reference/ec2/describe-availability-zones.html) | `read` |
| <a id="r28"></a>28 | "OVHcloud ordered to pay €250k to two customers who lost data in Strasbourg data center fire", *Data Center Dynamics*, 2023 [link](https://www.datacenterdynamics.com/en/news/ovhcloud-ordered-to-pay-250k-to-two-customers-who-lost-data-in-strasbourg-data-center-fire/) | `read` |
| <a id="r29"></a>29 | "Incendie OVH : La sauvegarde physiquement isolée en question", *Le Monde Informatique*, April 30, 2025 [link](https://www.lemondeinformatique.fr/actualites/lire-incendie-ovh-la-sauvegarde-physiquement-isolee-en-question-96748.html) | `read` |
| <a id="r30"></a>30 | Google Cloud, "Regional, dual-region, and multi-region configurations" (Spanner), read December 22, 2026 [link](https://docs.cloud.google.com/spanner/docs/instance-configurations) | `read` |
| <a id="r31"></a>31 | AWS, "Summary of the Amazon DynamoDB Service Disruption in the Northern Virginia (US-EAST-1) Region", October 2025 [link](https://aws.amazon.com/message/101925/) | `read` |
| <a id="r32"></a>32 | PostgreSQL 17 documentation, "Failover" [link](https://www.postgresql.org/docs/17/warm-standby-failover.html) | `read` |
| <a id="r33"></a>33 | Patroni 5.0.0 documentation, "Replication modes", quorum commit mode [link](https://patroni.readthedocs.io/en/latest/replication_modes.html) | `read` |
