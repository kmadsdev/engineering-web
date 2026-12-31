<!-- NW-13.19 | deep | L -->
# Virtual Private Cloud (VPC)
`NW-13.19` [Cloud](../../README.md) › Cloud Services › Cloud Networking · about 75 minutes

A virtual private cloud is a private network that you rent inside somebody else's data center. Thousands of customers do that on the same machines and cables, many of them with exactly the same addresses, and they never meet. One lookup keeps them apart. After this page you can explain that lookup, plan a network that still fits on the day a zone fails, find out where a packet got lost, and build a small cloud network with real packets yourself.

**Needs**: nothing for Level 1. For Level 2, [Subnetting & CIDR](../../../networking/ip-addressing/subnetting-cidr/README.md) and [Regions & Availability Zones](../../cloud-models/regions-availability-zones/README.md) help. **Leads to**: [Public & Private Subnets](../public-private-subnets/README.md), [Security Groups & Network ACLs](../security-groups-network-acls/README.md), [VPC Peering & Transit Gateways](../vpc-peering-transit-gateways/README.md), [Virtualization Offload (Nitro)](../../cloud-internals/virtualization-offload/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 9 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Two Bosses, One Number</a></td><td>How 200 companies can all have an extension 101</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">One Call Through the Tower</a></td><td>Who looks what up when Iris calls her boss</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">The Boss Moves</a></td><td>Why a correct book and an old note lose a call</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From the Tower to a Cloud</a></td><td>What the desk, the number and the book are in a data center</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 22 minutes</td></tr>
    <!-- Building Blocks -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Building Blocks</h3>
    <h8>What you make, and what the cloud does with it</h8></td>
    <td nowrap><code>BB-05</code></td><td><a href="#bb-05">VPC, Subnets & Zones</a></td><td>What a range is tied to, and which addresses are already gone</td></tr>
    <tr><td nowrap><code>BB-06</code></td><td><a href="#bb-06">Elastic Network Interfaces</a></td><td>Why an address belongs to a thing that outlives its machine</td></tr>
    <tr><td nowrap><code>BB-07</code></td><td><a href="#bb-07">Route Tables & Priority</a></td><td>Who decides whether a packet stays inside, and which line wins</td></tr>
    <tr><td nowrap><code>BB-08</code></td><td><a href="#bb-08">VPC DNS Resolver</a></td><td>Who turns names into addresses, and why one node can run into its limit</td></tr>
    <tr><td nowrap><code>BB-09</code></td><td><a href="#bb-09">Creating a VPC by API</a></td><td>Which seven calls make a network, and what's still missing after them</td></tr>
    <!-- Address Planning -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Address Planning</h3>
    <h8>A decision that outlives most services</h8></td>
    <td nowrap><code>IA-10</code></td><td><a href="#ia-10">VPC Subnet Sizing</a></td><td>Cutting a /16 into nine parts, and the day on which it's too small</td></tr>
    <tr><td nowrap><code>IA-11</code></td><td><a href="#ia-11">Overlapping CIDR Ranges</a></td><td>Two companies merge and both have a 101: ways out, sorted by effort</td></tr>
    <tr><td nowrap><code>IA-12</code></td><td><a href="#ia-12">IPv6 in a VPC</a></td><td>What gets simpler when addresses never run out, and what stays the same</td></tr>
    <tr><td nowrap><code>IA-13</code></td><td><a href="#ia-13">Shared VPC Subnets</a></td><td>A network for each team, or one that's lent to all</td></tr>
    <!-- Operation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Operation</h3>
    <h8>What it costs, and where a packet got lost</h8></td>
    <td nowrap><code>OP-14</code></td><td><a href="#op-14">Costs of a VPC</a></td><td>Which parts are free, and which row grows with traffic</td></tr>
    <tr><td nowrap><code>OP-15</code></td><td><a href="#op-15">Lost Packet Diagnosis</a></td><td>How to follow a lost SYN, cheapest check first, with a real log line</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 33 minutes</td></tr>
    <!-- Packet Path -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Packet Path</h3>
    <h8>One SYN between two zones</h8></td>
    <td nowrap><code>PP-16</code></td><td><a href="#pp-16">First Packet in Slow Motion</a></td><td>What happens in the 604 µs before the database sees the first packet</td></tr>
    <tr><td nowrap><code>PP-17</code></td><td><a href="#pp-17">ARP & DHCP Without Broadcast</a></td><td>Who answers a question to everybody in a network that has no everybody</td></tr>
    <tr><td nowrap><code>PP-18</code></td><td><a href="#pp-18">Encapsulation Headers</a></td><td>Which 50 bytes stand in front of the SYN on the real cable</td></tr>
    <tr><td nowrap><code>PP-19</code></td><td><a href="#pp-19">Receiver-Side Validation</a></td><td>Why the receiver asks again although the sender has looked it up</td></tr>
    <tr><td nowrap><code>PP-20</code></td><td><a href="#pp-20">Jumbo Frames & MTU</a></td><td>Why 9,001 bytes work inside, and why large answers hang elsewhere</td></tr>
    <!-- Mapping Service -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Mapping Service</h3>
    <h8>The book, the notes and what happens when they disagree</h8></td>
    <td nowrap><code>MS-21</code></td><td><a href="#ms-21">Mapping Lookup</a></td><td>Where the truth lives, and who has a copy</td></tr>
    <tr><td nowrap><code>MS-22</code></td><td><a href="#ms-22">Stale Mappings</a></td><td>How many packets go to the old host after a move, for four ways of repair</td></tr>
    <tr><td nowrap><code>MS-23</code></td><td><a href="#ms-23">Mapping Push vs On-Demand</a></td><td>Why a network of 40,000 machines can't tell everybody everything</td></tr>
    <tr><td nowrap><code>MS-24</code></td><td><a href="#ms-24">Slow Path & Flow Cache</a></td><td>Why the first packet of a connection costs more than all the others</td></tr>
    <tr><td nowrap><code>MS-25</code></td><td><a href="#ms-25">Mapping Service Outage</a></td><td>What still works when nobody can answer, and which decision that depends on</td></tr>
    <!-- Interfaces in Depth -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Interfaces in Depth</h3>
    <h8>Addresses that move, run out and get checked</h8></td>
    <td nowrap><code>NI-26</code></td><td><a href="#ni-26">Floating IP Failover</a></td><td>How long a database is gone when its address moves to the standby</td></tr>
    <tr><td nowrap><code>NI-27</code></td><td><a href="#ni-27">Interface Limits per Instance</a></td><td>Why the size of a machine decides how many pods fit</td></tr>
    <tr><td nowrap><code>NI-28</code></td><td><a href="#ni-28">Source/Destination Check</a></td><td>What the check throws away, and which machines need it off</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>The book is gone, empty, late, or out of numbers</h8></td>
    <td nowrap><code>RC-29</code></td><td><a href="#rc-29">Google Cloud, June 2, 2019</a></td><td>How long a network runs without its control plane</td></tr>
    <tr><td nowrap><code>RC-30</code></td><td><a href="#rc-30">Azure East US 2, January 8, 2025</a></td><td>What happens when a cloud loses the index of its mapping</td></tr>
    <tr><td nowrap><code>RC-31</code></td><td><a href="#rc-31">AWS Virginia, October 20, 2025</a></td><td>Why new machines started and couldn't talk to anybody</td></tr>
    <tr><td nowrap><code>RC-32</code></td><td><a href="#rc-32">Neon, May 16, 2025</a></td><td>How 12,273 addresses ran out while a quarter of them was unused</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 8 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Python, no packages</h8></td>
    <td nowrap><code>BY-33</code></td><td><a href="#by-33">Overlay Network in Five Steps</a></td><td>How to write a book, a wrapper, a second look, a move and a rule</td></tr>
    <tr><td nowrap><code>BY-34</code></td><td><a href="#by-34">Exercises</a></td><td>Five tasks from a sum to a translator, with complete answers</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Corrections, limits, terms, sources</h8></td>
    <td nowrap><code>RF-35</code></td><td><a href="#rf-35">What People Get Wrong</a></td><td>Eight sentences that sound right, and what's true instead</td></tr>
    <tr><td nowrap><code>RF-36</code></td><td><a href="#rf-36">Limits & Formulas</a></td><td>The numbers of AWS and the sums of this page</td></tr>
    <tr><td nowrap><code>RF-37</code></td><td><a href="#rf-37">Glossary</a></td><td>Each term with its counterpart in the tower</td></tr>
    <tr><td nowrap><code>RF-38</code></td><td><a href="#rf-38">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
An office tower, a telephone room and two bosses with the same number. No computer needed.

<a id="id-01"></a>
## `ID-01` Two Bosses, One Number
<!-- The Idea | A scene | How 200 companies can all have an extension 101 -->
Harbor Tower has 30 floors with 100 desks each. 200 companies rent desks there. A company that grows takes whatever desk is free, so its people sit all over the building. Every company numbers its phones as it likes, and nearly all of them give 101 to the boss.

At the bakery company, 101 is Rosa. She sits on floor 7, at desk 3. At the law firm, 101 is Mr. Falk. He sits on floor 7 too, at desk 8. Nobody minds. When somebody from the bakery dials 101, they get Rosa. When somebody from the law firm dials 101, they get Mr. Falk.

![Women with headsets sit side by side at a long switchboard, seen from behind. Each has rows of holes and cables in front of her](./figures/operators.jpg)
*Figure 1: Telephone operators in Iowa in 1915. Every call went through a person who looked up where it had to go and plugged in a cable. Look at the rows of holes: each one is a line to one telephone. Photo: Donated by Anamosa Library and Learning Center, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Telephone_operators_at_Weiss_Collection.jpg). Scaled down.*

Harbor Tower still does it like that. Each floor has an attendant who connects the calls of that floor: Nils on floor 2, Piet on floor 7, Edda on floor 9. And in the basement sits Wanda. She has the only complete book: 3,000 lines, one for each desk. A line in it doesn't say "101 is on floor 7". It says "**bakery** 101 is on floor 7, desk 3".

![The tower cut open. Floor 7 with the attendant Piet, Rosa at desk 3 and Mr. Falk at desk 8, both with extension 101. Floor 2 with the attendant Nils and Iris of the bakery. Floor 9 with the attendant Edda. In the basement Wanda with her book](./figures/tower.svg)
*Figure 2: Two people have extension 101 and even sit on the same floor. The book keeps them apart, because every line starts with the company.*

So the number alone means nothing in this building. **Company and number together** mean one desk.

<a id="id-02"></a>
## `ID-02` One Call Through the Tower
<!-- The Idea |  | Who looks what up when Iris calls her boss -->
Iris takes the orders of the bakery. She sits on floor 2, and her extension is 207. She needs to know if there's enough flour, so she dials 101. The call first reaches Nils, the attendant of her floor.

![Four pictures. Nils finds no note for bakery 101. Wanda tells him floor 7, desk 3. Nils announces the call to Piet with company, caller and floor. Piet checks both and lets Rosa's phone ring](./figures/first-call.svg)
*Figure 3: Two questions to Wanda, one from each end, and one announcement between them. Iris notices nothing of it.*

Three things in these pictures matter.

1. **Nils writes the answer down.** His floor calls about 40 different desks, and Wanda's book has 3,000. When Iris calls again after a minute, he looks at his notepad and Wanda isn't asked. Otherwise the whole tower would wait for one person.
2. **Nils says more than Iris did.** Iris only dialed 101. Nils adds which company the line belongs to. Iris can't choose that. She can't pretend to be from the law firm, because Nils knows whose line it is.
3. **Piet looks once more.** Does bakery 207 really sit on floor 2? He asks Wanda once and writes the answer down too. Is there a bakery 101 on his own floor? That he knows himself. Only if both are right does the phone ring.

Some desks also have a rule. Rosa takes calls only from Iris, and not from every phone of the bakery. That rule hangs on Rosa's desk, and Piet reads it last.

<a id="id-03"></a>
## `ID-03` The Boss Moves
<!-- The Idea |  | Why a correct book and an old note lose a call -->
On Monday evening Rosa moves to floor 9. She tells Wanda, and Wanda corrects her book at once.

![Three pictures. On Monday the book is changed from floor 7 to floor 9, but Nils's note still says floor 7. On Tuesday he sends the call to floor 7. Piet answers that there's no bakery 101 here](./figures/moved-desk.svg)
*Figure 4: The book was right the whole time. The call is lost because Nils has a note, and a note is a copy.*

Iris hears a dead line. She tries again and again, and each time Nils trusts his note. At least nothing worse happens. If a new tenant sits at Rosa's old desk now, Piet doesn't let the call through, because the company doesn't match. The recipe stays in the bakery.

What could the tower do?

- **Throw old notes away.** Then Nils asks again after some time, but until then every call is lost.
- **Wanda calls all floors** when somebody moves. That's fast, but the calls of those seconds are lost.
- **The old floor helps.** Piet knows where Rosa went. He passes the call on and tells Nils to correct his note.

![Three pictures. Piet notes that bakery 101 is now on floor 9. When Nils sends a call to floor 7, Piet passes it on and tells him to correct the note. The next call goes straight to floor 9](./figures/cure.svg)
*Figure 5: The best helper is the place where the wrong calls arrive anyway. One detour, and the note is right.*

<a id="id-04"></a>
## `ID-04` From the Tower to a Cloud
<!-- The Idea |  | What the desk, the number and the book are in a data center -->
A company that rents computers in a cloud doesn't get a building of its own. It gets a slice of a big computer here and another slice there, wherever there's room. Next to its slice runs the slice of a stranger. Still, each customer wants one tidy private network, with addresses of its own choice.

So the cloud does what Harbor Tower does. A small program on each computer catches everything that the slices send, looks up "this customer, this address", and sends it to the right computer with the customer's number written on it. The private network that comes out of this is the **virtual private cloud**, VPC for short.

![Two computers joined by one cable. The first carries Iris's machine, the second Rosa's and Mr. Falk's, both with number 101. A switch program on each computer connects them, and a mapping service knows all places](./figures/cloud.svg)
*Figure 6: The same picture as the tower. Each floor is one big computer. Two machines have the number 101 on the same one, and the customer's name keeps them apart.*

| Word | In Harbor Tower | In plain words |
|---|---|---|
| **VPC** | one company with its own numbers | one customer's private network inside the cloud |
| **Private address** | extension 101 | a number that means something only inside one network |
| **Virtual machine** | a rented desk | a slice of a big computer that behaves like a whole one |
| **Host** | a floor | the big computer that carries slices of many customers |
| **Mapping service** | Wanda and her book | knows on which host each address of each customer is |
| **Cached entry** | the line on Nils's notepad | a copy of an answer, quick to read and sometimes old |
| **Wrapping** | "bakery 207, from floor 2, for 101" | the message is put into a second message that names the customer and the two hosts |
| **Security group** | the rule on Rosa's desk | says who may call this machine |
| **Gateway** | the one line to the street | the place where traffic leaves the private network |

**Where the picture stops being true.** Iris announces herself once and then talks as long as she likes. A computer cuts its words into thousands of small packets, and every single one carries the announcement. The floors of the tower are stairs apart, two hosts can be 60 kilometers apart. And Nils and Piet aren't people but programs. Once they have a note, their check takes about a millionth of a second.

**Where you've met it.** At home you have a private network too. Your phone probably has an address such as 192.168.1.20, and so does a phone in the house next door. The two never meet, because each network ends at its own router. A cloud needs the same without a wall between the houses. Nearly every shop, bank or game that runs in a cloud today runs in such a network.

**In one breath**: many customers use the same private addresses on the same cables, because the cloud never looks up an address alone, only customer and address together. The answer says which computer to send to, and the receiving computer checks it again. The answers are copied to where they're needed, and when something moves, an old copy sends packets to the wrong place.

What can you build in such a network, how many addresses do you need, and what happens when two companies with the same numbers merge?

# Level 2: How it works
The bakery grows up. It's now Marola, a shop that sells tickets on the internet, and its network is called `mar-prod`. Iris is the checkout program that takes orders, Rosa is the database that keeps them, and the law firm is any other customer of the same cloud.

These words are needed from here on:

- **Server, client**: a program that waits for requests, and the program that sends them. **API**: the requests that a program accepts, here "make a network" or "move an address".
- **IP address**: four numbers from 0 to 255, such as 10.40.96.15. **Range**: 10.40.0.0/16 means that the first 16 of the 32 bits are fixed. So 10.40 stays, and 2¹⁶ = 65,536 addresses are left. A /24 leaves 256. A **larger number after the slash is a smaller range**. Such a range is also called a CIDR block.
- **Packet**: a piece of data of up to a few thousand bytes, with sender and receiver in front (the **header**). **TCP** makes a connection out of packets, and its first packet is called **SYN**. **Port**: a number that names the program on a machine. The database listens on port 5432.
- **Zone**: one or more data centers that are meant to fail alone. Three of them form a region.
- **Container, pod**: a container is a program packed together with everything it needs. **Kubernetes** is a system that spreads containers over many machines and starts them again when they fail. Its smallest unit is the **pod**, with one or a few containers. Each pod has its own address here, and one machine, then called a **node**, holds many.
- **UDP**: a way to send single packets without making a connection first.
- **Subnet**: a part of the network's range of addresses. On AWS, all machines with addresses of one subnet stand in the same zone.

![The VPC mar-prod with the range 10.40.0.0/16 across zones A, B and C. Each zone holds a public, an application and a data subnet. An internet gateway and a private gateway stand at the edge](./figures/parts.svg)
*Figure 7: One network over three zones. Every subnet lives in exactly one zone. Checkout is in Applications A, the orders database in Data B.*

One request goes through these parts like this:

1. Checkout sends a packet to 10.40.96.15, port 5432.
2. The host under checkout catches it and asks whether checkout may send this (security group).
3. The **route table** of the subnet says where 10.40.96.15 lies: inside this network.
4. The **mapping** says on which host it is.
5. The packet is wrapped, crosses the cables, and is checked and unwrapped by the other host.
6. That host asks whether the database accepts port 5432 from checkout. Then it delivers.

## Reference network
| Parameter | Value | Origin |
|---|---|---|
| VPC `mar-prod` | 10.40.0.0/16, network number 5140 | set |
| Zones and subnets | 3 zones with 3 subnets each: applications /19, data /20, public /24 | set |
| Machines and services | 5,800 interfaces on 1,900 hosts | set |
| Pods | 22,000, each with its own address | set |
| Checkout (Iris) | 10.40.12.7, zone A, on host H1 (floor 2) | set |
| Orders database (Rosa) | 10.40.96.15, zone B, on host H2 (floor 7). Later it moves to H7 (floor 9) | set |
| Another customer (the law firm) | network number 9001, with a machine 10.40.96.15 as well | set |
| Marola's networks in all | 80 VPCs | set |
| Endings that a pod tries for each name | 4: three of the cluster, one of the VPC | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. Limits, defaults and prices are those of Amazon's cloud AWS, read on December 22 and 23, 2026, unless another cloud is named.

<a id="bb-05"></a>
## `BB-05` VPC, Subnets & Zones
<!-- Building Blocks | What you make, and what the cloud does with it | What a range is tied to, and which addresses are already gone -->
A company in the tower first decides which numbers it uses. In a cloud that's the range of the VPC, 10.40.0.0/16. Then the range is cut into **subnets**, and each subnet is put into one zone.

- **On AWS a VPC belongs to a region and a subnet to one zone.** So an address tells you the zone: 10.40.96.15 lies in 10.40.96.0/20, and that's zone B. It can't move to zone A.
- **On Google Cloud** the network is global, and a subnet covers a whole region [[30]](#r30). There an address doesn't tell you the zone.
- **Five addresses of each subnet are taken** on AWS: the first for the network, then the router, the name server, one kept for later, and the last [[19]](#r19). A /24 has 256 - 5 = 251 usable ones, the smallest allowed subnet, a /28, has 16 - 5 = 11.
- **A subnet can't be made larger.** You can only add another one.
- **"Public" isn't a property of the subnet**, but of its route table: a subnet whose traffic may go straight to the internet gateway is called public ([Public & Private Subnets](../public-private-subnets/README.md)).

Sources: [[19]](#r19)[[30]](#r30)

<a id="bb-06"></a>
## `BB-06` Elastic Network Interfaces
<!-- Building Blocks |  | Why an address belongs to a thing that outlives its machine -->
In the tower the number belongs to the person, not to the desk. In a cloud the address belongs to an **interface**, not to the machine. The interface is an entry in the cloud's database: one main address, more if you want, a hardware address (MAC), and its security groups [[17]](#r17).

| What moves | How | Limit |
|---|---|---|
| a whole interface | taken off one machine, put on another | stays in its zone |
| a second address of an interface | given to another interface | stays in its subnet |
| a database behind a name | the name gets another address | clients keep the old answer for a while |

Rosa's move is the second row. What it costs in packets is in [Stale Mappings](#ms-22).

- **Rules hang on the interface.** If the machine is replaced, the address and the rules stay.
- **It isn't endless.** How many interfaces and addresses a machine can carry depends on its size ([Interface Limits per Instance](#ni-27)).

Sources: [[17]](#r17)

<a id="bb-07"></a>
## `BB-07` Route Tables & Priority
<!-- Building Blocks |  | Who decides whether a packet stays inside, and which line wins -->
When Iris dials 101, it's a call inside the company. If she dials 0 first, it goes to the street. In a VPC a small table decides that for each subnet. If you ask AWS for the table of the application subnets, this comes back, shortened to the routes. Only two fields of each line decide: the range on the left, and the target next to it. The table below reads it line by line.

```json
{ "RouteTableId": "rtb-0a40", "VpcId": "vpc-0mar", "Routes": [
  { "DestinationCidrBlock": "10.40.0.0/16",  "GatewayId": "local",             "Origin": "CreateRouteTable",          "State": "active" },
  { "DestinationCidrBlock": "10.0.0.0/8",    "TransitGatewayId": "tgw-0hub",   "Origin": "CreateRoute",               "State": "active" },
  { "DestinationCidrBlock": "172.16.0.0/12", "GatewayId": "vgw-0hamburg",      "Origin": "EnableVgwRoutePropagation", "State": "active" },
  { "DestinationCidrBlock": "0.0.0.0/0",     "NatGatewayId": "nat-0a",         "Origin": "CreateRoute",               "State": "blackhole" } ] }
```

The fields are those of the command `describe-route-tables` [[28]](#r28), the short names are Marola's.

| Line | Means | Fits 10.40.96.15? |
|---|---|---|
| 10.40.0.0/16, `local` | inside this network. It's there from the start | **yes, 16 bits** |
| 10.0.0.0/8, transit gateway | to Marola's other networks. A transit gateway is a hub to which many networks are plugged in, so that they needn't all be connected with each other | yes, 8 bits |
| 172.16.0.0/12, `EnableVgwRoutePropagation` | the warehouse in Hamburg, learned over a private line | no |
| 0.0.0.0/0, NAT gateway | everything else, to the internet. **`blackhole`**: the target was deleted, so these packets vanish | yes, 0 bits |

**The line with the most matching bits wins**, so the packet stays inside. The longest match is the most exact statement: "to Rosa's street" beats "to the whole country". If two lines have the same range, a line made by hand beats a learned one [[15]](#r15).

```mermaid
flowchart LR
    P["packet to<br/>10.40.96.15"] --> L{"fits a line of<br/>the route table?"}
    L -- "no line" --> D["dropped"]
    L -- "longest: local" --> M["ask the mapping:<br/>which host?"]
    L -- "longest: a gateway" --> G["ask the mapping:<br/>which host runs<br/>the gateway?"]
    M --> W["wrap and send"]
    G --> W
```
*Figure 8: Routing decides who should get the packet, the mapping decides where that is. Both happen on the sender's host.*

- **The router is no machine.** Each subnet shows a router at its first address, such as 10.40.0.1. No box stands behind it that could fail or fill up. It's a rule in every host.
- **One exception protects you.** The router in the warehouse tells the cloud by itself which addresses it can reach, and the cloud writes them into the table. That's a **learned** line. One day it says by mistake that 10.40.96.0/20 is in Hamburg. That matches more bits than /16, and by the first rule all packets for the database would go to the warehouse. AWS prevents it: the local line beats every learned one, even one that matches more bits [[22]](#r22). For addresses outside the VPC there's no such protection: there the longer mistake wins.
- **You can overrule the local line on purpose.** A line made by hand for the whole range of one of your subnets, such as 10.40.96.0/20, may send that traffic first to a machine of yours that inspects it, a firewall [[40]](#r40). Level 3 has [an example](#ni-28).
- **Limit**: 500 lines made by hand per table, up to 1,000 on request [[8]](#r8).

Sources: [[8]](#r8)[[15]](#r15)[[22]](#r22)[[28]](#r28)[[40]](#r40)

<a id="bb-08"></a>
## `BB-08` VPC DNS Resolver
<!-- Building Blocks |  | Who turns names into addresses, and why one node can run into its limit -->
Nobody types 10.40.96.15 into a program. Checkout knows the database by its name, `orders-db.mar-prod.internal`, and first has to ask which address belongs to it. The system behind such questions is called DNS, and the program that answers them is the resolver ([DNS Resolution](../../../networking/dns/dns-resolution/README.md)). In a VPC it answers at the base address of the VPC plus two, 10.40.0.2, also reachable at 169.254.169.253 [[16]](#r16). The host takes the question before it reaches any cable.

The host counts too: **1,024 packets per second for each interface**, and this limit can't be raised [[8]](#r8). A machine's questions about itself (169.254.169.254) and about the time use up the same 1,024 [[16]](#r16).

In Kubernetes the limit hits an unexpected place. Pods don't ask the resolver themselves. They ask the cluster's own DNS server, and that one passes on what it can't answer [[38]](#r38). So all outside names of 22,000 pods go through the few nodes on which it runs.

A pod in the group `shop` wants the address of `api.example.com`. It doesn't know whether that's a complete name, so it hangs four known endings behind it, one after another, and tries the bare name last. Three endings belong to the cluster. The fourth, `ec2.internal`, is the one that AWS gives its machines in Virginia [[43]](#r43), and a pod takes it over from its node [[44]](#r44):

| Try | Name that's asked for | Who answers |
|---:|---|---|
| 1 | `api.example.com.shop.svc.cluster.local` | the cluster's server: doesn't exist |
| 2 | `api.example.com.svc.cluster.local` | the cluster's server: doesn't exist |
| 3 | `api.example.com.cluster.local` | the cluster's server: doesn't exist |
| 4 | `api.example.com.ec2.internal` | passed on to the VPC's resolver: doesn't exist |
| 5 | `api.example.com` | passed on to the VPC's resolver: here's the address |

Each name is asked twice, once for an IPv4 and once for an IPv6 address. So tries 4 and 5 send 2 x 2 = 4 packets to the resolver, and the node with the cluster's DNS server reaches its limit at 1,024 / 4 = 256 such lookups per second (**calc**). By default that server remembers an answer for up to 30 s [[45]](#r45), so only the names count that it hasn't just looked up.

- **What it looks like**: random pauses of 5 s, the usual waiting time of the library that asks, in pods all over the cluster. The machines of those pods are fine. The full one is the machine with the DNS server. The driver of its network card counts the packets that were refused, and the counter is called `linklocal_allowance_exceeded` [[42]](#r42).
- **Cure**: more copies of the DNS server on different nodes, a program on each node that remembers answers (a DNS cache), and a dot at the end of outside names (`api.example.com.`). The dot means "this name is complete". No endings are tried, and 4 packets become 2.

Sources: [[8]](#r8)[[16]](#r16)[[38]](#r38)[[42]](#r42)[[43]](#r43)[[44]](#r44)[[45]](#r45)

<a id="bb-09"></a>
## `BB-09` Creating a VPC by API
<!-- Building Blocks |  | Which seven calls make a network, and what's still missing after them -->
A company that moves into the tower fills in a form. In a cloud it's a few API calls, here with `aws`, the program that sends such calls from a command line. They make the network and its first subnet in zone A. The last call names the store for the logs, a folder called `marola-flow-logs` in AWS's file storage S3:

```bash
aws ec2 create-vpc --cidr-block 10.40.0.0/16
aws ec2 create-subnet --vpc-id vpc-0mar --cidr-block 10.40.0.0/19 --availability-zone us-east-1a
aws ec2 create-route-table --vpc-id vpc-0mar
aws ec2 associate-route-table --route-table-id rtb-0a40 --subnet-id subnet-0appsa
aws ec2 create-route --route-table-id rtb-0a40 --destination-cidr-block 0.0.0.0/0 --nat-gateway-id nat-0a
aws ec2 create-security-group --group-name sg-checkout --description "checkout" --vpc-id vpc-0mar
aws ec2 create-flow-logs --resource-type VPC --resource-ids vpc-0mar --traffic-type ALL --max-aggregation-interval 60 \
    --log-destination-type s3 --log-destination arn:aws:s3:::marola-flow-logs
```

These lines weren't run for this page. They show which calls exist and in which order they depend on each other. The first answers with the new network's name, here `vpc-0mar`, and the third with `rtb-0a40`, a route table that already has the local line.

- **Line 5 needs a NAT gateway**, a translator to the internet that lives in a public subnet and costs money ([NAT Gateways](../internet-nat-gateways/README.md)).
- **Without a rule nothing comes in.** A new security group allows all outgoing traffic and no incoming one [[46]](#r46) ([Security Groups & Network ACLs](../security-groups-network-acls/README.md)).
- **The last line is the one that people forget.** `ALL` costs more to store than `REJECT`, but only with `ALL` can you see that a packet left the sender and never arrived ([Lost Packet Diagnosis](#op-15)).
- **In a company, nobody types these.** They stand in a file that a tool applies, so that all 80 networks look the same.

Sources: [[46]](#r46)

<a id="ia-10"></a>
## `IA-10` VPC Subnet Sizing
<!-- Address Planning | A decision that outlives most services | Cutting a /16 into nine parts, and the day on which it's too small -->
Harbor Tower could give every company three-digit numbers, until one hires its 901st employee. The plan for addresses has to be made on the first day, and it has to hold on the worst one.

![A strip of 65,536 addresses. Each zone takes a quarter, with a large block for applications, one half as large for data and a thin line for the public subnet. The last quarter is free](./figures/address-plan.svg)
*Figure 9: The plan of mar-prod. A quarter of each zone's share and the whole last quarter stay free, for a fourth zone or a mistake.*

| Per zone | Zone A | Zone B | Zone C | Usable in each (**calc**) |
|---|---|---|---|---:|
| applications /19 | 10.40.0.0 | 10.40.64.0 | 10.40.128.0 | 2¹³ - 5 = 8,187 |
| data /20 | 10.40.32.0 | 10.40.96.0 | 10.40.160.0 | 2¹² - 5 = 4,091 |
| public /24 | 10.40.48.0 | 10.40.112.0 | 10.40.176.0 | 2⁸ - 5 = 251 |

**Do 22,000 pods fit?** On a normal day 22,000 / 3 = 7,334 per zone, and 8,187 are there. On the day zone A is gone, the same pods share two zones: 22,000 / 2 = 11,000 each. That's 2,813 too many. Marola would lose a zone and then couldn't start its pods in the other two, although thousands of servers stand free.

![Two rising lines. With three zones, 22,000 pods need 7,334 addresses per zone, below the limit of 8,187. With one zone gone they need 11,000. The limit is crossed at 16,374 pods](./figures/pods.svg)
*Figure 10: The plan is full at 16,374 pods, not at 24,561. Between the two it works every day, except on the one that matters. Computed by plan.py.*

```text
$ python3 plan.py
room for applications per zone: 8,187
   pods  3 zones  2 zones
 12,000    4,000    6,000  fits always
 16,374    5,458    8,187  fits always
 22,000    7,334   11,000  only while all zones live
 24,561    8,187   12,281  only while all zones live
with a second range, one /18 per zone: 16,379, enough for 32,758 pods with a zone gone
three /20 as at Neon: 12,273
```

By hand: 2 x 8,187 = 16,374. The table counts pods only. The machines that carry them need addresses there too, so the real limit is lower still.

- **Way out**: a second range just for pods. 100.64.0.0/16 cut into /18 gives 16,379 per zone. Nobody outside has to reach a pod directly, so it's tempting to use the same second range in every VPC. The price: AWS then refuses **peering**, a direct connection between two VPCs, even if only their other ranges would be used [[29]](#r29). They can still meet over a transit gateway, with routes only for the main ranges, and the pods leave through the address of their node. If VPCs must be peered, each needs its own pod range, and 100.64.0.0/10, a block of addresses that nobody uses on the public internet, holds only 64 ranges of /16. Marola has 80 networks.
- **Limits**: a block may be from /16 to /28 [[20]](#r20), 5 blocks per VPC, up to 50 on request, and 200 subnets [[8]](#r8).
- **The last line** of the output is the size at which a real company ran out ([Neon](#rc-32)).

Sources: [[8]](#r8)[[19]](#r19)[[20]](#r20)[[29]](#r29)

<a id="ia-11"></a>
## `IA-11` Overlapping CIDR Ranges
<!-- Address Planning |  | Two companies merge and both have a 101: ways out, sorted by effort -->
The bakery buys a second bakery, and that one has a boss with extension 101 too. As long as the companies were strangers, nobody minded. Now Iris wants to call both.

Marola buys a company whose network is also 10.40.0.0/16. If checkout writes to 10.40.96.15, the local line wins and it reaches its own database, always. A direct connection between the two networks (**peering**) is refused by AWS if the ranges overlap [[29]](#r29).

![Checkout reaches its own orders database under 10.40.96.15. The machine with the same address in the bought company is reached under 100.81.96.15, through a translator](./figures/overlap.svg)
*Figure 11: The cure is a second name for the other side. Everything of the bought company is called 100.81.x.x here, and a translator swaps the first half of the address.*

| Way out | Works when | Effort |
|---|---|---|
| private endpoint for one service | few services, calls in one direction | an hour for each, and a price per hour and GB ([Private Endpoints](../private-endpoints/README.md)) |
| the newer addresses of IPv6 between the two | both sides can speak it. **Not over peering**: AWS refuses it while the IPv4 ranges overlap, even if only IPv6 would cross it [[29]](#r29). A transit gateway doesn't learn the second network's routes by itself either [[41]](#r41) | days to weeks |
| translate both sides to free ranges | many services, for a while | weeks. Logs show translated addresses |
| give one side new addresses | always | months: every rule, and every address that somebody typed into a file |

- **Prevention costs a list.** One table of ranges for the whole company, and never 10.0.0.0/16 or 172.31.0.0/16, which everybody takes from the examples. 10.0.0.0/8 has room for 256 blocks of /16, and Marola's 80 networks already need nearly a third.
- **The exercise** [at the end](#by-34) builds the translator in 12 lines.

Sources: [[20]](#r20)[[29]](#r29)[[41]](#r41)

<a id="ia-12"></a>
## `IA-12` IPv6 in a VPC
<!-- Address Planning |  | What gets simpler when addresses never run out, and what stays the same -->
If every phone in the world had its own number, two bosses could never share one. IPv6 is that idea: its addresses have 128 bits instead of 32, and each VPC gets a range that nobody else has.

| Question | IPv4 | IPv6 |
|---|---|---|
| Addresses in one subnet | 8,187 in a /19 | 2⁶⁴ in a /64 |
| Two companies merge | overlap is likely | these addresses never overlap. But old IPv4 ranges beside them still block a peering |
| Outgoing to the internet | NAT gateway: it replaces the private sender address by a public one, and charges per GB | egress-only gateway: machines inside can start connections, nobody outside can, and no address is changed [[24]](#r24) |
| Mapping, wrapping, checks | as on this page | the same, only the part of the packet with sender and receiver grows from 20 to 40 bytes |

- **A public address isn't an open door.** The rules of the security group and the kind of gateway decide who gets in.
- The addresses themselves are explained in [IPv4 & IPv6](../../../networking/ip-addressing/ipv4-ipv6/README.md).

Sources: [[20]](#r20)[[24]](#r24)

<a id="ia-13"></a>
## `IA-13` Shared VPC Subnets
<!-- Address Planning |  | A network for each team, or one that's lent to all -->
Each team of the bakery could rent its own row of numbers, or the head office rents one large row and lends numbers to the teams. In a cloud the same choice is: one VPC per team, or a few VPCs whose subnets are lent to the accounts of the teams [[21]](#r21).

| | A VPC per team | Shared subnets |
|---|---|---|
| Path between two teams | through a hub, with a price per GB | inside one network |
| Address ranges | one for each, many half empty | few, well filled |
| Who can break the network | each team its own | one team everybody's |
| Limits | for each VPC | all share one set |

**When to take which**: `orders` and `checkout` talk all day and belong in one shared VPC. The finance system with its own auditors gets its own.

Sources: [[21]](#r21)

<a id="op-14"></a>
## `OP-14` Costs of a VPC
<!-- Operation | What it costs, and where a packet got lost | Which parts are free, and which row grows with traffic -->
The numbers of the tower are free, the line to the street isn't. A VPC itself has no price, nor do subnets, route tables and security groups. What costs money stands at its edges.

| Part | Price at AWS in Virginia | At Marola, per month |
|---|---:|---:|
| Traffic between two zones | $0.01 per GB on each side | 2.5 PB = 2,500,000 GB x $0.02 = $50,000 |
| NAT gateway | $0.045 per GB and $0.045 per hour | 450 TB and 3 gateways: $20,349 |
| Hub between networks | $0.02 per GB and $0.05 per hour for each network | 60 TB and 80 networks: $4,120 |
| Public IPv4 address | $0.005 per hour, used or not [[31]](#r31) | $3.65 for each |

By hand for the second row: 450,000 GB x 0.045 + 3 x 0.045 x 730 h = 20,250 + 98.55 = $20,349.

The wrapping has no price at all. The largest row is the distance between zones, and it comes from the design of the programs, not of the network. All these prices are explained in [Data Transfer Costs](../../finops/data-transfer-costs/README.md).

Sources: [[31]](#r31)

<a id="op-15"></a>
## `OP-15` Lost Packet Diagnosis
<!-- Operation |  | How to follow a lost SYN, cheapest check first, with a real log line -->
A dead line in the tower tells Iris nothing: is the number wrong, does Rosa refuse her, or is Nils's note old? A cloud network is just as silent. But **the way a connection fails** already says how far the packet came.

```mermaid
flowchart TD
    A{"What does the<br/>client see?"} -- "refused, at once" --> B["The packet arrived.<br/>No program listens<br/>on that port"]
    A -- "timeout, always" --> C["A rule, a route or<br/>a check dropped it"]
    A -- "timeout, sometimes" --> D["A limit is full,<br/>or one bad target"]
    A -- "connects, then hangs<br/>with large answers" --> E["Packets are too large<br/>for a part of the way"]
    C --> F["read the flow log<br/>of both interfaces"]
```
*Figure 12: Four ways to fail. Only one of them means that the network lost everything.*

A **flow log** is the list that the hosts keep of what they let through and refused. This is a real line from AWS's documentation [[26]](#r26):

```text
2 123456789010 eni-1235b8ca123456789 172.31.9.69 172.31.9.12 49761 3389 6 20 4249 1418530010 1418530070 REJECT OK
```

| Field | Value | Means |
|---|---|---|
| version, account | `2`, `123456789010` | format 2, the customer's number |
| interface | `eni-1235b8ca123456789` | where it was seen |
| source, destination | `172.31.9.69`, `172.31.9.12` | private addresses, so somebody inside the network |
| ports | `49761`, `3389` | 3389 is the remote desktop of Windows |
| protocol | `6` | TCP |
| packets, bytes | `20`, `4249` | in this window |
| start, end | `1418530010`, `1418530070` | seconds since 1970. The window is 60 s, on December 14, 2014 |
| action | **`REJECT`** | a security group or network ACL refused it |
| log status | `OK` | the log itself is complete |

Then go in this order, from seconds to an hour:

1. **Name**: does the client get 10.40.96.15, and not yesterday's address?
2. **Rules of the database**: is port 5432 open for checkout's group?
3. **Route**: which line wins in the tables of **both** subnets? The answer needs a way back.
4. **Network ACL**, the older filter at the edge of the subnet: does it let the answers out? An answer goes to the port from which the client called, and that's a random one between 1,024 and 65,535. This filter doesn't remember who called, so all of them must be open.
5. **Flow logs of both interfaces.** ACCEPT at the sender and no line at the receiver: lost between them. REJECT names the interface that refused.
6. **Record the packets in the target machine.** If the SYN arrives and no answer leaves, it's the machine's own firewall or a full queue.
7. **Only now ask the provider**, with source, target, port and the exact second.

- **Flow logs are late and have gaps.** They collect for up to 10 minutes by default, or 1 minute if you set it. For machines on Nitro, AWS's newer hardware, it's always 1 minute or less [[27]](#r27). And ACCEPT lines exist only if the log was made with `ALL`. They leave out what a host answers itself: questions to Amazon's name server, a machine's questions about its own address (DHCP) and its neighbors' (ARP), and the address 169.254.169.254, where a machine reads facts about itself [[32]](#r32). So the pauses of [the resolver](#bb-08) can't be seen there.
- **One question, two machines**: try the same from a second machine in the same subnet and with the same security group. If that works, steps 2 to 4 are done.
- More fields are explained in [Flow Logs](../../../networking/network-troubleshooting/flow-logs/README.md).

Nils, Piet and Wanda have been polite boxes until now. What exactly stands on the wire, how long does the question to the book take, and what does a cloud do with 1,900 notepads that are all wrong in the same second?

Sources: [[26]](#r26)[[27]](#r27)[[32]](#r32)

# Level 3: Under the hood
Iris's call on a clock, the bytes of Nils's announcement, 1,900 notepads that are wrong in the same second, and four real cases.

The **guest** is the virtual machine with its operating system, the **host** the physical computer with its network card and virtual switch. **Inner** headers are the guest's, **outer** headers the host's.

| Parameter | Value | Origin |
|---|---|---|
| Host H1, H2, H7 (Nils, Piet, Edda) | 172.16.4.21 in zone A, 172.18.9.40 and one more in zone B | set |
| Question to the mapping service | 100 µs: a round trip in the zone and a lookup | typ |
| First packet through all tables of a host (slow path) | 50 µs | set |
| Packet whose result is already stored (fast path) | 1 µs | set |
| Way from host to host | 60 km of glass x 4.9 µs = 294 µs, and 10 µs for cards and switches | set, [[6]](#r6) |
| Packets to the database | 20 per second from each of 1,900 hosts, together 38,000 per second | set |
| Time until a host hears of a moved address | 0.184 s at the median, 0.576 s for the slowest 1 in 100 | set. Google measured these values for programming the host of one machine and the gateways, not 1,900 hosts [[1]](#r1) |
| Life of a cached entry, if nothing refreshes it | 30 s | set |
| Other addresses that one host talks to | 60 | set |
| Checks before the standby takes over, and the API call | 3 x 1 s, then 1 s | set |

AWS has never published the format of its outer header, nor how long its cached entries live. What's known comes from a talk by its engineers in 2013 [[2]](#r2) and is marked so. Where bytes are shown, they're those of the open standard VXLAN.

<a id="pp-16"></a>
## `PP-16` First Packet in Slow Motion
<!-- Packet Path | One SYN between two zones | What happens in the 604 µs before the database sees the first packet -->
Iris dials, Nils asks Wanda, announces the call, and Piet looks once more. Here is the same call as a TCP SYN from 10.40.12.7:41822 to 10.40.96.15:5432. Nobody has written a note yet.

![Slow motion in nine steps. H1 catches the packet, asks the mapping service, stores the answer and the action, and wraps the packet at 150 microseconds. It reaches H2 at 454, H2 asks back and delivers at 604. The answer and all later packets take 306 microseconds](./figures/first-packet.svg)
*Figure 13: Only the first packet asks. After it, both hosts have a note and a finished decision. The times come from times.py.*

| µs | Step | In the tower |
|---:|---|---|
| 0 | checkout sends the SYN, H1 catches it | Iris dials 101 |
| 100 | the mapping service has answered: network 5140, 10.40.96.15 is on H2 | "floor 7, desk 3" |
| 150 | H1 has checked rules and route, stores the result, wraps the packet | the note, and the announcement |
| 454 | the wrapped packet is at H2 | Piet's phone rings |
| 554 | H2 has asked: does 10.40.12.7 of network 5140 live on H1? Yes | "207 on floor 2: yes" |
| **604** | the rules allow it, the database gets the SYN | Rosa's phone rings |
| 910 | the database's answer (SYN-ACK) is at checkout | "Hello?" |
| 1,216 | the third packet (ACK) is at the database, the connection stands | they talk |

```text
$ python3 times.py
SYN
      100 µs  H1 asks the mapping service
      150 µs  H1 decides, stores the action and wraps
      454 µs  the packet reaches H2
      554 µs  H2 asks where the sender lives
      604 µs  H2 checks the rules, unwraps, delivers
SYN-ACK
      605 µs  H2 finds the action and wraps
      909 µs  the packet reaches H1
      910 µs  H1 finds the action, unwraps, delivers
ACK
      911 µs  H1 finds the action and wraps
    1,215 µs  the packet reaches H2
    1,216 µs  H2 finds the action, unwraps, delivers
first packet 604 µs, every later one 306 µs, difference 298 µs
packets  average cost in one host, µs
      1    50.000
     10     5.900
    100     1.490
 10,000     1.005
```

By hand: 100 + 50 + (294 + 10) + 100 + 50 = 604 µs, and 1 + 304 + 1 = 306 µs for every later packet. The last table belongs to [Slow Path & Flow Cache](#ms-24).

- **What's left out**: the time that the two guests need to think, and queues. The 10 µs are the one-way average that Azure measured between two Linux machines over 5 switches, guests' network code included [[6]](#r6), so the 1 µs of each host is counted with a little too much.
- **Distance is nearly everything.** 294 of 306 µs are glass. A faster card doesn't bring zones closer. It helps inside one zone, where the 10 µs are the whole way.
- **The question to the service is the worst part of the first packet**, and it's avoidable: a cloud can write the entries into the hosts before anybody asks ([Mapping Push vs On-Demand](#ms-23)).
- **One connection has its own limit.** On AWS it gets 5 Gbit/s, however large the machines are. Inside one cluster placement group it's 10 [[13]](#r13). With ENA Express, an extra that both machines must support and have switched on, it's up to 25, in most regions between zones too [[47]](#r47). Without the extra, 1 TB between two zones takes at least 8 x 10¹² / 5 x 10⁹ = 1,600 s, 27 minutes. So a backup between zones uses several connections at once.

Sources: [[1]](#r1)[[2]](#r2)[[6]](#r6)[[13]](#r13)[[47]](#r47)

<a id="pp-17"></a>
## `PP-17` ARP & DHCP Without Broadcast
<!-- Packet Path |  | Who answers a question to everybody in a network that has no everybody -->
A new employee in a small office shouts into the room: "Who has 101?" In a tower with 3,000 strangers, somebody has to stop that shout at the door. The guest is that new employee. It believes that it hangs on an ordinary cable (Ethernet) and asks everybody for the hardware address (**MAC**) that belongs to an IP address. The question is called **ARP**. The host catches it and answers itself.

```mermaid
sequenceDiagram
    autonumber
    participant G as Guest checkout
    participant H as Host H1
    participant M as Mapping service
    G->>H: ARP to everybody:<br/>who has 10.40.0.1?
    Note over H: no cable ever<br/>sees this question
    H-->>G: 10.40.0.1 is at<br/>02:00:00:00:0c:01
    G->>H: SYN to that MAC
    H->>M: network 5140,<br/>10.40.96.15?
    M-->>H: host H2
```
*Figure 14: The guest talks to a router that doesn't exist. It asks for the router and not for the database, because 10.40.96.15 lies in another subnet.*

- **AWS showed this in 2013** for two machines in one subnet: the host intercepts the ARP request, asks the mapping service with network and address, and answers in the owner's name. If a host asks for a network of which it runs no machine, the question is denied and an alarm goes off [[2]](#r2).
- **DHCP, the question "what's my address?", works the same way.** The host knows the answer, because the [control plane](../../../system-design/core-trade-offs/control-plane-vs-data-plane/README.md), the part of the cloud that carries out orders, gave it the interface.

**What breaks when old software moves in.** Everything that needs "everybody on this cable":

| Old habit | Needs | In a VPC |
|---|---|---|
| two routers share one address (VRRP, keepalived) | a message to a group, and an ARP reply that nobody asked for | messages from one to one, and an API call that moves the address |
| a cluster finds its members by itself | a message to a group (multicast) | a list of members, or DNS |
| a machine starts from the network | a question to everybody | an image from the cloud |
| listening to all traffic of a cable | a switch that sends everything everywhere | traffic mirroring as a service |

The first row is what people get wrong most often. A machine takes over an address and shouts "10.40.96.15 is me now". Nobody hears it. Only the API can move an address. Multicast exists as an extra of the transit gateway [[23]](#r23).

Sources: [[2]](#r2)[[23]](#r23)

<a id="pp-18"></a>
## `PP-18` Encapsulation Headers
<!-- Packet Path |  | Which 50 bytes stand in front of the SYN on the real cable -->
"Bakery 207, from floor 2, for 101." On the cable, that announcement is 50 bytes long. The host puts the guest's whole packet into a packet of its own, from host to host, and writes the customer's number beside it. The physical network knows hosts and nothing of customers.

![A strip of 124 bytes. The host's part has 50 bytes: Ethernet, IPv4 from H1 to H2, UDP to port 4789 and VXLAN with the number 5140. The guest's 74 bytes follow, with new MAC addresses](./figures/wrapped-syn.svg)
*Figure 15: The switches between the hosts read only the blue part. The yellow 8 bytes hold the bakery's name.*

This is the wrapped SYN as it arrives at H2, built byte by byte by syn.py. H1 has already replaced the two MAC addresses inside by those that the database will see: its own, known from the mapping, and that of its router. From the inner IPv4 header on, everything is as the guest wrote it.

```text
$ python3 syn.py
  0 outer Ethernet 02 aa 00 00 00 01 02 aa 00 00 04 21 08 00
 14 outer IPv4     45 00 00 6e 00 01 40 00 3f 11 d6 1e ac 10 04 15 ac 12 09 28
 34 outer UDP      ca fe 12 b5 00 5a 00 00
 42 VXLAN          08 00 00 00 00 14 14 00
 50 inner Ethernet 02 00 00 00 96 15 02 00 00 00 96 01 08 00
 64 inner IPv4     45 00 00 3c 1d 01 40 00 40 06 9d 55 0a 28 0c 07 0a 28 60 0f
 84 inner TCP      a3 5e 15 38 00 00 77 31 00 00 00 00 a0 02 f5 07 85 7c 00 00
104 TCP options    02 04 23 01 04 02 08 0a 00 00 00 01 00 00 00 00 01 03 03 07
frame 124 bytes, guest sent 74 bytes, added 50
```

| At byte | Bytes | Meaning |
|---:|---|---|
| 26 | `ac 10 04 15`, `ac 12 09 28` | from 172.16.4.21 to 172.18.9.40. A switch on the way sees no more |
| 34 | `ca fe` | the source port is computed from the inner connection, so different connections take different parallel paths [[3]](#r3) |
| 36 | `12 b5` | UDP port 4789: here comes VXLAN |
| 42 | `08` | flag "the network number is valid" |
| **46** | **`00 14 14`** | **0x001414 = 5140, Marola** |
| 76 | `0a 28 0c 07`, `0a 28 60 0f` | 10.40.12.7 to 10.40.96.15, untouched |
| 86 | `15 38` | port 5432 |
| 97 | `02` | flag SYN |

Another customer's packet to the same 10.40.96.15 would carry `00 23 29` at byte 46, which is 9001. 24 bits give room for 2²⁴ = 16.7 million networks.

| System | Outer format |
|---|---|
| VXLAN | fixed 8 bytes with a 24-bit number [[3]](#r3) |
| Geneve | 8 bytes and then options of any kind, so a cloud can send its own facts along [[4]](#r4) |
| Azure | its virtual switch VFP wraps as one action among its rules. The paper names NVGRE and VXLAN [[5]](#r5) |
| Google | hidden behind an interface on purpose, so that the format can change [[1]](#r1) |
| AWS | **not published**. The talk of 2013 shows the content: source host, target host, network, then the guest's frame [[2]](#r2) |

- **Wrapping isn't encrypting.** Whoever holds the cable can read the packet. On AWS, current machine types encrypt the traffic between each other in the card, if both sides are of a supported type [[9]](#r9). A setting of the VPC shows which connections aren't encrypted, and can refuse them [[10]](#r10).
- **How such protocols work in general** is in [Software-Defined & Overlay Networks (VXLAN)](../../../networking/routing/software-defined-overlay-networks/README.md) and [Packet Encapsulation](../../../networking/network-models/packet-encapsulation/README.md).

![A tall rack full of flat servers in a data center. A gray cable runs from each server into thick bundles at the side. Each server has a small blue display](./figures/rack.jpg)
*Figure 16: The back of a rack in the computing center NERSC in California. In a cloud, packets of many customers run through every single one of such cables, and nothing in the cable keeps them apart. Only the three bytes do. The blue displays show the hardware address of each server. Photo: Derrick Coetzee from Berkeley, CA, USA, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Rear_of_rack_at_NERSC_data_center_-_closeup.jpg). Scaled down.*

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)[[4]](#r4)[[5]](#r5)[[9]](#r9)[[10]](#r10)

<a id="pp-19"></a>
## `PP-19` Receiver-Side Validation
<!-- Packet Path |  | Why the receiver asks again although the sender has looked it up -->
Piet doesn't trust Nils. One lookup at the sender isn't enough, because an old note or one lying host could bring a packet to a stranger. So H2 goes through its own list before it unwraps:

1. **Is the sender where the packet comes from?** Does 10.40.12.7 of network 5140 really live on 172.16.4.21? If not: drop, alarm.
2. **Is the target here?** Does this host run 10.40.96.15 of network 5140? If not: drop, or send it on if it has just moved away.
3. **Do the rules of the target allow it?** If not: drop, and say nothing.
4. Unwrap and deliver.

| Mistake or attack | Stopped by |
|---|---|
| a guest invents a source address | its own host, before sending ([Source/Destination Check](#ni-28)) |
| the sender has an old note | check 2 |
| a host claims to run somebody else's machine | check 1, because the mapping service says otherwise |
| the packet carries a wrong customer number | checks 1 and 2: that pair of number and address isn't known here |

- **Check 1 is AWS's**, in the talk of 2013: the receiver asks the mapping service whether the sender is valid at that host. If not, nothing is delivered and an alarm goes off [[2]](#r2).
- **The key is always the pair.** No table on any host is indexed by the address alone. This isn't only a cloud's idea. The VXLAN code of the Linux kernel, which learns hardware addresses instead of IP addresses, has the same pair [[25]](#r25):

```c
struct vxlan_fdb_key {
	u8 eth_addr[ETH_ALEN];
	__be32 vni;
};
```

  The entry that belongs to it holds two times, `updated` and `used`, so that old ones can be thrown out, and the address of the host behind it, `remote_ip`. That's Nils's notepad in C.

- **The receiver's note can be old too.** If checkout moves and H2 still has "checkout: H1", an honest packet from the new host looks like a lie. So a mismatch must lead to a new question before it leads to an alarm. The program in [Build your own](#by-33) does that.

Sources: [[2]](#r2)[[25]](#r25)

<a id="pp-20"></a>
## `PP-20` Jumbo Frames & MTU
<!-- Packet Path |  | Why 9,001 bytes work inside, and why large answers hang elsewhere -->
The office mail takes large envelopes, the street's mailbox has a narrow slot. Inside a VPC a packet may be 9,001 bytes long. On ways that leave it, less is allowed. The largest size is called **MTU**.

| Way | Largest packet, bytes | Data in it (**calc**) | Packets for 1 GB (**calc**) | Share of the 50 bytes (**calc**) |
|---|---:|---:|---:|---:|
| inside the VPC, also between zones | 9,001 | 8,949 | 111,744 | 0.55 % |
| through a transit gateway, or to a peered VPC in another region | 8,500 | 8,448 | 118,371 | 0.58 % |
| internet gateway, VPN | 1,500 | 1,448 | 690,608 | 3.2 % |

By hand: 9,001 - 20 (IP) - 32 (TCP with time stamps) = 8,949, and 10⁹ / 8,949 = 111,744 packets. The limits are in [[11]](#r11) and [[12]](#r12).

- **What breaks**: small packets pass, large ones vanish. The SYN gets through, the connection stands, and the first large query result hangs. The usual cause is a rule that blocks the message "too large, please split" (ICMP), so the sender never learns the limit.
- **In the example**: checkout offers pieces of 8,961 bytes in its SYN (`02 04 23 01` at byte 104). If the database moves behind a transit gateway, that's too much, but the gateway lowers the offer in passing (**MSS clamping**), so new TCP connections are fine [[12]](#r12). In danger are UDP, and connections that were open while the way changed.
- The full story is in [MTU & Fragmentation](../../../networking/network-models/mtu-fragmentation/README.md).

Sources: [[11]](#r11)[[12]](#r12)

<a id="ms-21"></a>
## `MS-21` Mapping Lookup
<!-- Mapping Service | The book, the notes and what happens when they disagree | Where the truth lives, and who has a copy -->
Wanda can't answer 38,000 calls a second for one desk. That's why there are notepads, and why the design of a cloud network is mostly a design of copies: who gets them, when, and what happens when they're old.

```text
key    network 5140, address 10.40.96.15          "bakery, 101"
value  host 172.18.9.40, MAC 02:00:00:00:96:15    "floor 7, desk 3"
       version 7                                  which move this is
```

The version lets a host tell a late message from a new one: whoever has version 8 ignores a 7. This is the general form. No provider has published its record.

| | Cost | How often |
|---|---:|---|
| find the entry in the host's own memory | about 0.1 µs (**typ**) | every packet |
| ask the service | about 100 µs (**typ**) | first packet to an address this host doesn't know |
| write a new place | one replicated write | when something starts, stops or moves |

- **How often would a host ask?** Checkout's host sends 20 packets per second to the database. With one question every 30 s, 1 packet in 600 would wait. A good host asks again shortly before the entry ends, and then none waits.
- **AWS**: "Caching" stands alone on a slide after all the questions [[2]](#r2). How long an entry lives hasn't been published.
- **Azure**: the virtual switch has a layer that turns customer addresses into physical ones, with a directory behind it, following the research network VL2 [[5]](#r5).
- **Google**: a controller writes entries into the hosts, and a gateway takes everything that isn't written yet ([Mapping Push vs On-Demand](#ms-23)).

Sources: [[2]](#r2)[[5]](#r5)

<a id="ms-22"></a>
## `MS-22` Stale Mappings
<!-- Mapping Service |  | How many packets go to the old host after a move, for four ways of repair -->
Rosa moves to floor 9, and in the same second 1,900 notepads are wrong. The packets don't reach a stranger, because Piet checks. But they're lost, or they take a detour. How many depends only on how the news travels.

[mapping.py](mapping.py) lets 1,900 hosts send 20 packets per second each. At t = 0 the database moves from H2 to H7. The program counts what still arrives at H2.

```text
$ python3 mapping.py
same address from network 5140: delivered | from network 9001: dropped
repair                         to the wrong host     lost  expected  last one after
expiry after 30 s                        559,509  559,509   570,000         29.96 s
push                                       8,040    8,040     7,886          0.82 s
redirect by the old host                   1,922        0     1,923          0.45 s
push, old host forwards                    7,672        0     7,886          0.80 s
```

The first line is the check from [Receiver-Side Validation](#pp-19): the same address, once with the bakery's number and once with the law firm's.

![Three curves over the first second after the move. With expiry, 38,000 packets a second keep going to the old host. With push the number falls to nearly nothing in half a second. With redirect it's nearly zero after 200 milliseconds](./figures/stale.svg)
*Figure 17: In this model, push reaches half the hosts after 184 ms. The redirect is faster, because each host is corrected by its own first wrong packet. Waiting for notes to expire looks like doing nothing at all, and takes 30 seconds. Computed by mapping.py.*

| Repair | Packets to the old host, by hand | Result |
|---|---|---:|
| wait until notes expire | hosts x rate x half the life = 1,900 x 20 x 15 s | 570,000 |
| push the news to all hosts | hosts x rate x mean delay = 1,900 x 20 x 0.2075 s | 7,886 |
| the old host corrects each sender | hosts x (1 + rate x round trip) = 1,900 x (1 + 20 x 0.0006) | 1,923 |

The simulation is within 2 % of all three. It says three things.

1. **Expiry alone doesn't work.** For the unluckiest hosts the database is dead for 30 seconds. Shorter lives cost questions: at 1 s, 1,900 hosts ask 1,900 times a second about this one address.
2. **Fast push isn't enough.** A fifth of a second still loses 8,040 packets, and a fifth is optimistic for 1,900 hosts. With the values that Google reported before its improvement, 0.551 s and 3.7 s, the mean would be 0.77 s and the loss 38,000 x 0.77 = 29,000 packets. TCP answers a loss with a pause of 0.2 s or more, and a lost SYN with 1 s.
3. **Forwarding loses nothing.** If H2 sends the packets on for a short time, the last two rows lose 0. Redirect saves detours, push does without the old host's help. Real systems combine them.

- **Google does it like that.** While a running machine is moved, the old host sends arriving packets on to the new one until the other hosts have been told. Google calls it hairpinning. The machine itself stands still for 65 ms at the median and 388 ms for the slowest 1 in 100 [[1]](#r1).
- **If H2 is dead, nobody forwards.** Then only push is left, and here it takes 0.8 s until the last host knows. That's the difference between a planned move and a crash.
- **One mistake no check finds**: the address is given to **another machine of the same customer** while old notes still exist. Then network and address are right, and the wrong machine gets the packet. The cure is a waiting time before an address is used again.
- **What's simplified**: no message is lost here. In a real network a few hosts miss the news, so expiry stays as the last net under push.

Sources: [[1]](#r1)

<a id="ms-23"></a>
## `MS-23` Mapping Push vs On-Demand
<!-- Mapping Service |  | Why a network of 40,000 machines can't tell everybody everything -->
Wanda could print the whole book for every floor each time somebody moves. With 30 floors that's a stack of paper, with 10,000 it's madness. The first way grows with machines x hosts. The second way, asking when needed, makes the first packet wait. Google measured the first and built a third.

| 40,000 machines on 10,000 hosts [[1]](#r1) | Everything to every host | Hoverboard |
|---|---:|---:|
| Entries written | 487 million | 1.5 million |
| Time | 74 s | 1.9 s |
| Peak memory in each part of the control plane | 10 GB | 0.513 GB |

**Hoverboard** is a gateway that knows all addresses. A host sends the first packets of any pair there. Only if a connection gets busy does the controller write a direct entry into the host. It works because traffic is uneven: in the measured cluster, 84 % of the pairs of machines never exchanged a packet in 30 minutes, and 98 % of the flows stayed below 20 kbit/s [[1]](#r1).

- **For Marola**: every address needs an entry, those of the pods too. (5,800 + 22,000) x 1,900 hosts = 52,820,000 entries if everybody knows everything. If each host talks to 60 other addresses, 1,900 x 60 = 114,000 are enough, 0.2 %.
- **When to take which**: push for small networks, because it's simple and no first packet waits. Above some ten thousand machines, on demand or through a gateway.
- **This is why a VPC has a size limit.** AWS counts **network address units**: 64,000 for each VPC, up to 256,000 on request. An address is 1 unit, a load balancer 6 in each zone [[14]](#r14).

Sources: [[1]](#r1)[[14]](#r14)

<a id="ms-24"></a>
## `MS-24` Slow Path & Flow Cache
<!-- Mapping Service |  | Why the first packet of a connection costs more than all the others -->
When Iris stays on the line, Nils doesn't look anything up for her second sentence. A host does the same. Rules, route, mapping and address translation are separate tables. The first packet walks through all of them (**slow path**). The result is stored as one finished action under the five values that name the connection: both addresses, both ports and the protocol. All later packets find it with one lookup (**fast path**).

![A curve that falls from 50 microseconds for a connection of one packet to 5.9 at ten packets and to 1 at ten thousand](./figures/flow-cost.svg)
*Figure 18: Ten packets are enough to make a connection cheap. A connection with a single packet never gets there. Computed as (50 + n - 1) / n, also in times.py.*

By hand for 10 packets: (50 + 9 x 1) / 10 = 5.9 µs.

- **In Azure's cards**, the first packet goes to software, and the rest stays in the card's hardware [[6]](#r6).
- **What breaks**: a program that opens a new connection for each request, and a port scan. Both live on the slow path. Then the limit is new connections per second, long before the cable is full. For checkout the cure is a pool of open connections.
- **A connection can outlive its rule.** Security groups remember connections. That's why an answer needs no rule of its own. It's also why, on AWS, removing a rule doesn't end a remembered connection at once: it goes on until it times out. A network ACL cuts it immediately [[39]](#r39). Details are in [Security Groups & Network ACLs](../security-groups-network-acls/README.md), and the cards in [Virtualization Offload (Nitro)](../../cloud-internals/virtualization-offload/README.md).

Sources: [[6]](#r6)[[39]](#r39)

<a id="ms-25"></a>
## `MS-25` Mapping Service Outage
<!-- Mapping Service |  | What still works when nobody can answer, and which decision that depends on -->
Wanda is ill, and the telephone room is locked. Can Iris still call Rosa? That depends on one rule: does Nils throw a note away when nobody confirms it?

| Nobody answers | Old entries stay valid | Entries end after 30 s |
|---|---|---|
| checkout to database, both unmoved | goes on | **stops within 30 s, everywhere** |
| first packet to an address this host has never asked for | lost | lost |
| new machine, moved address, failover | doesn't work | doesn't work |

- **Keeping the last good state is called fail static.** Andromeda's hosts go on with it if the controllers are gone, and they save it, so that it survives a restart of the switch program. Google tests this regularly [[1]](#r1).
- **The risk is small**, because the receiver checks. An old entry loses packets and doesn't hand them to strangers.
- **For Marola**: during such an outage don't deploy, don't shrink, and don't move addresses. What runs, runs.
- **It has an end.** On June 2, 2019 the static state of one network lasted [a few minutes](#rc-29).
- The general idea is in [Static Stability](../../../reliability-performance/resilience-patterns/static-stability/README.md).

Sources: [[1]](#r1)

<a id="ni-26"></a>
## `NI-26` Floating IP Failover
<!-- Interfaces in Depth | Addresses that move, run out and get checked | How long a database is gone when its address moves to the standby -->
Rosa falls ill, and her deputy on floor 9 takes over her number. That's a common way to replace a dead database: the standby H7 gets the address 10.40.96.15, and the clients change nothing.

| Step after a crash of H2 | Time | Origin |
|---|---:|---|
| 1. the standby misses three checks, one each second | 3 s | set |
| 2. the API call that moves the address | 1 s | set |
| 3. the last of 1,900 hosts has heard of it | 0.8 s | [mapping.py](#ms-22) |
| 4. a client's lost SYN is sent again | up to 1 s | usual in TCP |
| Together | about 6 s | calc |

- **Most of it is deciding, not networking.** Checking more often saves seconds and finds more deaths that were none.
- **The address can't leave its subnet, and the subnet can't leave its zone.** So this helps against a dead machine and not against a dead zone. Between zones, take DNS, a load balancer, or a route for an address outside the VPC's range that points to an interface.
- **Two bosses at once**: if H2 is only cut off, it still thinks that it's the database. Stop it first, then move the address.
- **It needs the control plane at the worst moment.** If its API is slow that day, step 2 takes minutes or longer ([Azure](#rc-30)).

Sources: [[17]](#r17)

<a id="ni-27"></a>
## `NI-27` Interface Limits per Instance
<!-- Interfaces in Depth |  | Why the size of a machine decides how many pods fit -->
A desk has only so many sockets for telephones. Every interface and every address is an entry that the card has to hold, so the number depends on the machine's size. If each pod gets its own address, the network decides how many fit, often before the memory does.

| Type [[7]](#r7) | Processor threads | Interfaces | Addresses on each | Pods: interfaces x (addresses - 1) + 2 (**calc**) |
|---|---:|---:|---:|---:|
| m7i.large | 2 | 3 | 10 | 29 |
| **m7i.xlarge** | **4** | **4** | **15** | **58** |
| m7i.48xlarge | 192 | 15 | 50 | 737 |

By hand for the middle row: 4 x (15 - 1) + 2 = 58. The first address of each interface belongs to the machine, and two system pods need none. The formula is that of Amazon's Kubernetes service [[18]](#r18).

- **Way out**: give an interface blocks of 16 addresses (/28) instead of single ones. A block takes the place of one address, and it counts as one network address unit instead of 16 [[14]](#r14).
- **New price**: a /28 must be free in one piece. A subnet can have 2,000 single free addresses and no free block.
- **Addresses are taken in advance.** So that a pod doesn't wait for the API, each node holds spare ones. They're gone from the subnet, although nobody uses them. That's how [Neon](#rc-32) ran out.

Sources: [[7]](#r7)[[14]](#r14)[[18]](#r18)

<a id="ni-28"></a>
## `NI-28` Source/Destination Check
<!-- Interfaces in Depth |  | What the check throws away, and which machines need it off -->
Nils knows whose line it is, so Iris can't call as somebody else. A host lets a guest send only from its own addresses and gives it only packets for them. That ends forged senders at the source. It also stops every machine whose job is to pass on other people's packets.

```text
checkout 10.40.12.7  ->  firewall machine 10.40.48.9  ->  database 10.40.96.15

arrives at the firewall:  target 10.40.96.15, not 10.40.48.9    check on: dropped, the guest never sees it
leaves the firewall:      source 10.40.12.7,  not 10.40.48.9    check on: dropped
```

By itself this packet would never come by the firewall, because the local line leads straight to the database. A route has to send it there: `10.40.96.0/20` to the firewall's interface in the table of checkout's subnet, and `10.40.0.0/19` to the same interface in the table of the data subnet, for the way back. AWS allows such lines for the whole range of a subnet [[40]](#r40).

- **Turn it off for** a translator, firewall or VPN server that you run yourself, and for some container networks. It's a switch on each interface [[17]](#r17).
- **Leave it on everywhere else.** It costs nothing, and it narrows what a stolen machine can do.

Sources: [[17]](#r17)[[40]](#r40)

<a id="rc-29"></a>
## `RC-29` Google Cloud, June 2, 2019
<!-- Real Cases | The book is gone, empty, late, or out of numbers | How long a network runs without its control plane -->
**What people saw.** On a Sunday, many Google Cloud customers in the Americas lost packets or couldn't reach their machines at all, for between 3 h 19 min and 4 h 25 min depending on the region. YouTube and Google's office programs suffered too [[33]](#r33).

**What happened inside.** The programs that control Google's network run as ordinary jobs on Google's clusters. A maintenance event for one location began at 11:45 Pacific time, and the automation stopped jobs that it should never have stopped, in several locations at once. Among them were the network's control plane and what it needs.

![Timeline. At 11:45 the control plane is stopped. The network runs on for 2 to 4 minutes. Then large parts are withdrawn until 15:19. At 13:01 the cause is found, at 14:03 the new configuration begins to roll out, at 16:10 everything is back](./figures/google-2019.svg)
*Figure 19: The network ran on without its control plane, as planned, but only for minutes. The repair took hours because the configuration was gone too. Times from Google's report.*

| Time | From the report [[33]](#r33) |
|---|---|
| 11:45 | the automation stops the control jobs, in several places |
| 11:47 to 11:49 | users begin to notice. Until then the network "fails static". Then the routes between some locations are withdrawn (by BGP, the protocol in which networks tell each other their routes) |
| 13:01 | the cause is found, the automation is halted. The tools of the engineers had to share the full network with everybody |
| 14:03 | the new configuration begins to roll out. The old one was lost with the stopped jobs and had to be rebuilt |
| 15:19 | capacity starts to come back |
| 16:10 | full service, 4 h 25 min after the start. The head of the report gives 15:40 as the end, its text 16:10 |

**The cause.** Three things together: the control jobs were marked as "may be stopped for maintenance", their clusters were open to a rare kind of maintenance, and a bug let one event reach several locations.

**What was changed.** Google stopped that automation and said it would start it again only with better safeguards. It announced that the control plane will refuse such requests, that it will save its configuration so that it needn't be rebuilt, and that the network will run longer without it.

**The rule from this page**: [fail static](#ms-25). It buys time, and somebody has to know how much. This wasn't the mapping of one customer's addresses but the routes of the network below it, and the same rule holds.

**In Harbor Tower**: somebody sent all telephone staff home for the cleaning of one floor. The calls went on for a few minutes, and Wanda's book had been thrown away with the paper.

Sources: [[33]](#r33)

<a id="rc-30"></a>
## `RC-30` Azure East US 2, January 8, 2025
<!-- Real Cases |  | What happens when a cloud loses the index of its mapping -->
**What people saw.** For two days, machines and databases in one zone of Virginia couldn't be reached, connections broke, and new machines didn't start. Services in other zones failed too [[34]](#r34).

**What happened inside.** Azure has a service called PubSub between those who order changes and the hosts. It hands each host its network configuration, for example where other machines are, and keeps a copy for hosts that restart. To turn on a feature, copies of some of its parts had to be restarted by hand, one after another. They were restarted **at the same time**. The parts lost their majority, and with it the index: the data was there, but nobody could say what lay where.

![Changes flow into a distribution service in zone AZ01. Three of its partitions have lost their index. About 60 percent of the network configurations no longer reach the hosts](./figures/azure-2025.svg)
*Figure 20: With the index of three partitions, about 60 % of the network configurations no longer reached the hosts. Schematic, after Microsoft's report.*

| Time, UTC | From the report [[34]](#r34) |
|---|---|
| January 8, 22:31 | the parts are restarted in parallel. Impact begins |
| 22:44 | monitoring finds it |
| January 9, 00:35 | the backend store is scanned to rebuild the index. The scan takes 5 to 6 hours |
| January 10, 03:36 | the rebuilt files turn out to be insufficient, because a wrong endpoint had been used. Once more from the start |
| January 10, 19:18 | all three parts are whole again |
| January 11, 00:44 | all services report recovery, 50 h 13 min after the start |

**The cause.** One manual step done in parallel instead of in series, and a rebuild that nobody had made fast.

**What helped in the meantime.** Microsoft pointed the hosts of the region to the same service in the other zones. That brought back the lookups, and with them the connections between machines.

**What was changed.** An extra review before changes to this service was reported as done. Announced were: such manual changes only through an automated pipeline, a block on dangerous operations, and a recovery in under two hours.

**The rule from this page**: a mapping service needs a tested way to rebuild itself from the truth, and a time for it ([Mapping Service Outage](#ms-25)). Who was moved or restarted that day lost the network. The report names machines that went through automatic recovery.

**In Harbor Tower**: Wanda's book is there, but the alphabet at its edge has been torn off. It took two days to write a new one, and the first try had the wrong page numbers.

Sources: [[34]](#r34)

<a id="rc-31"></a>
## `RC-31` AWS Virginia, October 20, 2025
<!-- Real Cases |  | Why new machines started and couldn't talk to anybody -->
**What people saw.** In the morning of a long outage, new virtual machines started again. But they had no network yet [[35]](#r35).

**What happened inside.** The outage had begun with a wrong DNS record of the database service DynamoDB ([its own page](../../../reliability-performance/outage-case-studies/aws-dynamodb-outage/README.md)). For hours, orders to start and stop machines piled up. At AWS a system called Network Manager tells the network about each new machine. When starting worked again, it had all the delayed changes to deliver at once.

| Time, Pacific | From the report [[35]](#r35) |
|---|---|
| 5:28 | Network Manager begins to deliver the changes that had piled up |
| 6:21 | it gets slower and slower under the backlog. Machines start without a working network |
| 10:36 | the delivery is at normal speed again, 4 h 15 min later |

**The cause.** A backlog: the more changes waited, the later each new machine was connected. It hit load balancers too. New machines were put into service before the network knew them, so health checks failed although nothing was broken. Healthy machines were taken out and put back, again and again.

**What was changed.** AWS announced a limit on incoming work that depends on the length of the queue.

**The rule from this page**: "the machine runs" and "the hosts know it" are two events ([Stale Mappings](#ms-22)). Normally a fraction of a second lies between them. A program that starts machines should test the connection and not the state "running".

**In Harbor Tower**: a hundred new tenants sit at their desks on Monday morning, and Wanda enters them one by one. Their phones work, but nobody can find them.

Sources: [[35]](#r35)

<a id="rc-32"></a>
## `RC-32` Neon, May 16, 2025
<!-- Real Cases |  | How 12,273 addresses ran out while a quarter of them was unused -->
**What people saw.** Neon runs databases that sleep when nobody uses them. On a Friday, sleeping databases in Virginia couldn't be woken up. Running ones went on. On Monday it happened again, 5.5 hours in all [[36]](#r36).

**What happened inside.** The job that puts idle databases to sleep failed, because its own control database was overloaded. New ones kept coming, about 500 a minute. The number rose quickly from about 5,000 to about 8,100. If none goes to sleep, that takes 3,100 / 500 = 6 minutes (**calc**). Each database is a pod with its own address, in three subnets of size /20, which is 3 x 4,091 = 12,273 addresses. Neon had planned this cluster for 6,000 databases. It had tested 10,000, but not with so much starting and stopping as on that day, so 8,000 should have fitted [[36]](#r36)[[37]](#r37).

![Two columns. Before the outage 5,900 addresses are used, 5,500 reserved but unused and 900 free. During the outage 8,800 are used, 3,400 reserved and about 100 free](./figures/neon-2025.svg)
*Figure 21: The middle part made the plan wrong. Those addresses belonged to machines that had no room for another database. Left column: middle of the ranges that Neon gives for its subnets, right column: Neon's totals. The 100 free ones are too few to be seen [[37]](#r37).*

**The cause.** Each machine keeps addresses in advance, by default at least one whole interface with about 50. It gives them back only if an interface is completely empty. New pods are spread over all interfaces at random, so hardly any was ever empty. Neon's example: a machine with 200 pods that holds 450 addresses [[37]](#r37).

**What was changed.** On Friday Neon lowered the reserve to one address (`WARM_IP_TARGET=1`). That freed addresses at first. But a returned address rests for 30 s before it's used again, and resting ones count as reserve, so soon hardly any pod got one. Setting the reserves to 0 helped. On Monday the step back to 1 caused the second outage. Afterwards Neon said it was doubling its subnets in this region, and proposed a change to the network plugin [[36]](#r36)[[37]](#r37).

**The rule from this page**: plan for [the worst day](#ia-10), count what's **reserved**, not what's used, and test with as much coming and going as on a real day. An alarm on free addresses in each subnet shows it hours before a pod fails.

**In Harbor Tower**: a quarter of all numbers is printed on cards that lie in the drawers of full floors. New tenants get none, and the list says that there are plenty.

Sources: [[36]](#r36)[[37]](#r37)

# Build your own
Harbor Tower in about 110 lines of Python, with real packets on your own computer.

<a id="by-33"></a>
## `BY-33` Overlay Network in Five Steps
<!-- Build Your Own | Python, no packages | How to write a book, a wrapper, a second look, a move and a rule -->
You need Python 3.9 or later (`python3 --version` shows yours). Save the programs as `step1.py` to `step5.py` in one folder, open a terminal there, and type the line after the `$`. Each step uses the ones before it and holds only what's new.

**Step 1: Wanda's book.** The whole idea is in the key of one dictionary: network **and** address.

```python
"""Step 1: Wanda's book. Two companies, the same extension, two different desks."""
BAKERY, LAWYERS = 5140, 9001            # the number of each customer's network
BOOK = {                                # (network, address) -> floor, that is: which host
    (BAKERY,  "10.40.12.7"):  "floor 2",    # Iris, the checkout
    (BAKERY,  "10.40.96.15"): "floor 7",    # Rosa, the orders database
    (LAWYERS, "10.40.96.15"): "floor 7",    # Mr. Falk, same address, even the same host
    (LAWYERS, "10.40.12.7"):  "floor 9",    # his assistant
}

if __name__ == "__main__":
    for network in (BAKERY, LAWYERS):
        for address in ("10.40.12.7", "10.40.96.15"):
            print(network, address, "->", BOOK[network, address])
    print(len(BOOK), "entries,", len({address for _, address in BOOK}), "different addresses")
```

```text
$ python3 step1.py
5140 10.40.12.7 -> floor 2
5140 10.40.96.15 -> floor 7
9001 10.40.12.7 -> floor 9
9001 10.40.96.15 -> floor 7
4 entries, 2 different addresses
```

Four entries, but only two different addresses. With the address alone as the key, two entries would be lost.

**Step 2: floors and real packets.** A **socket** is the end of a line through which a program sends and receives packets, and here each host has one for UDP. All of them live on your computer, at the address 127.0.0.1, so their port numbers play the physical addresses.  `wrap` writes 8 bytes with the customer's number in front, in the same form as VXLAN, the open standard from [Level 3](#pp-18).

```python
"""Step 2: hosts with real UDP sockets. The packet travels inside another packet."""
import socket, struct
from ipaddress import ip_address
from step1 import BAKERY, LAWYERS, BOOK

HOSTS = {}                              # the building: floor -> host

def wrap(network, src, dst, words):     # 8 bytes as in VXLAN, then the guest's own packet
    return struct.pack("!II", 0x08000000, network << 8) + ip_address(src).packed + ip_address(dst).packed + words.encode()

def unwrap(data):
    network = struct.unpack("!II", data[:8])[1] >> 8
    return network, str(ip_address(data[8:12])), str(ip_address(data[12:16])), data[16:].decode()

class Host:
    def __init__(self, floor):
        self.floor, self.desks = floor, {}
        self.wire = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.wire.bind(("127.0.0.1", 0))            # port 0: the system picks a free one
        self.wire.settimeout(2)
        HOSTS[floor] = self
    def send(self, network, src, dst, words):
        floor = BOOK[network, dst]
        self.wire.sendto(wrap(network, src, dst, words), HOSTS[floor].wire.getsockname())
        return HOSTS[floor].receive()
    def receive(self):
        data, sender = self.wire.recvfrom(2048)
        network, src, dst, words = unwrap(data)
        return f"{self.floor}: {self.desks[network, dst]} hears '{words}'"

def building(kind=Host):
    for floor in ("floor 2", "floor 7", "floor 9"): kind(floor)
    HOSTS["floor 2"].desks[BAKERY, "10.40.12.7"] = "Iris"
    HOSTS["floor 7"].desks[BAKERY, "10.40.96.15"] = "Rosa"
    HOSTS["floor 7"].desks[LAWYERS, "10.40.96.15"] = "Mr. Falk"
    HOSTS["floor 9"].desks[LAWYERS, "10.40.12.7"] = "his assistant"
    return HOSTS

if __name__ == "__main__":
    h = building()
    print("on the wire:", wrap(BAKERY, "10.40.12.7", "10.40.96.15", "flour?").hex(" "))
    print(h["floor 2"].send(BAKERY, "10.40.12.7", "10.40.96.15", "flour?"))
    print(h["floor 9"].send(LAWYERS, "10.40.12.7", "10.40.96.15", "the will?"))
```

```text
$ python3 step2.py
on the wire: 08 00 00 00 00 14 14 00 0a 28 0c 07 0a 28 60 0f 66 6c 6f 75 72 3f
floor 7: Rosa hears 'flour?'
floor 7: Mr. Falk hears 'the will?'
```

Look for `00 14 14` in the first line. It's 5140, as in [the real bytes](#pp-18). After the two addresses, `66 6c 6f 75 72 3f` is the word "flour?". Iris and Mr. Falk's assistant have the same address and call the same address on the same host, and each reaches the right person.

**Step 3: the notepad and the second look.** The sender asks the book once. The receiver checks the sender's floor, then whether the target is here.

```python
"""Step 3: a notepad for the sender, and the second look for the receiver."""
from step1 import BAKERY, LAWYERS, BOOK
from step2 import HOSTS, Host, building, wrap, unwrap

class CarefulHost(Host):
    def __init__(self, floor):
        super().__init__(floor)
        self.notes, self.asked = {}, 0
    def where(self, network, address):              # the notepad first, then the book
        if (network, address) not in self.notes:
            self.asked += 1
            self.notes[network, address] = BOOK.get((network, address))
        return self.notes[network, address]
    def send(self, network, src, dst, words):
        if (network, src) not in self.desks: return f"{self.floor}: refused, {src} isn't my guest"
        floor = self.where(network, dst)
        if floor is None: return f"{self.floor}: nobody has {dst} in network {network}"
        self.wire.sendto(wrap(network, src, dst, words), HOSTS[floor].wire.getsockname())
        return HOSTS[floor].receive()
    def receive(self):
        data, sender = self.wire.recvfrom(2048)
        network, src, dst, words = unwrap(data)
        came_from = next(h.floor for h in HOSTS.values() if h.wire.getsockname() == sender)
        if self.where(network, src) != came_from:   # a note can be old: ask once more before the alarm
            self.notes.pop((network, src))
            if self.where(network, src) != came_from: return f"{self.floor}: ALARM, {src} doesn't live on {came_from}"
        if (network, dst) not in self.desks: return self.not_here(network, src, dst, words, came_from)
        return self.deliver(network, src, dst, words)
    def not_here(self, network, src, dst, words, came_from):
        return f"{self.floor}: dropped, no {dst} of network {network} here"
    def deliver(self, network, src, dst, words):
        return f"{self.floor}: {self.desks[network, dst]} hears '{words}'"

if __name__ == "__main__":
    h = building(CarefulHost)
    iris = (BAKERY, "10.40.12.7", "10.40.96.15")
    for words in ("flour?", "sugar?"):
        print(h["floor 2"].send(*iris, words), "| questions to the book:", h["floor 2"].asked)
    print(h["floor 2"].send(BAKERY, "10.40.12.99", "10.40.96.15", "it's me"))       # an invented sender
    h["floor 9"].desks[BAKERY, "10.40.12.7"] = "a thief"                            # a host that lies
    print(h["floor 9"].send(*iris, "the recipe?"))
```

```text
$ python3 step3.py
floor 7: Rosa hears 'flour?' | questions to the book: 1
floor 7: Rosa hears 'sugar?' | questions to the book: 1
floor 2: refused, 10.40.12.99 isn't my guest
floor 7: ALARM, 10.40.12.7 doesn't live on floor 9
```

The second call needs no question. A made-up sender doesn't leave its own floor. And a host that lies about its guest gets past itself, but not past Piet.

**Step 4: Rosa moves.** `move` corrects the book. The note on floor 2 stays old. Start it once without and once with the old floor's help.

```python
"""Step 4: Rosa moves. First nobody helps, then the old floor does."""
import sys
from step1 import BAKERY, LAWYERS, BOOK
from step2 import HOSTS, building
from step3 import CarefulHost

class HelpfulHost(CarefulHost):
    def __init__(self, floor):
        super().__init__(floor)
        self.moved = {}                             # who left this floor, and where to
    def not_here(self, network, src, dst, words, came_from):
        if (network, dst) not in self.moved: return super().not_here(network, src, dst, words, came_from)
        new = self.moved[network, dst]
        HOSTS[came_from].notes[network, dst] = new                      # "correct your note"
        return f"{self.floor}: she's on {new} now | " + HOSTS[new].deliver(network, src, dst, words)

def move(network, address, old, new, helpful):
    HOSTS[new].desks[network, address] = HOSTS[old].desks.pop((network, address))
    BOOK[network, address] = new                    # the book is right at once
    if helpful: HOSTS[old].moved[network, address] = new

if __name__ == "__main__":
    helpful = "helpful" in sys.argv
    h = building(HelpfulHost)
    for call in range(1, 5):
        if call == 2: move(BAKERY, "10.40.96.15", "floor 7", "floor 9", helpful)
        print("call", call, "|", h["floor 2"].send(BAKERY, "10.40.12.7", "10.40.96.15", "flour?"))
    print("the book says", BOOK[BAKERY, "10.40.96.15"], "| the note says", h["floor 2"].notes[BAKERY, "10.40.96.15"])
```

```text
$ python3 step4.py
call 1 | floor 7: Rosa hears 'flour?'
call 2 | floor 7: dropped, no 10.40.96.15 of network 5140 here
call 3 | floor 7: dropped, no 10.40.96.15 of network 5140 here
call 4 | floor 7: dropped, no 10.40.96.15 of network 5140 here
the book says floor 9 | the note says floor 7
```

```text
$ python3 step4.py helpful
call 1 | floor 7: Rosa hears 'flour?'
call 2 | floor 7: she's on floor 9 now | floor 9: Rosa hears 'flour?'
call 3 | floor 9: Rosa hears 'flour?'
call 4 | floor 9: Rosa hears 'flour?'
the book says floor 9 | the note says floor 9
```

Without help, calls 2 to 4 are lost, and the last line shows why: book and note disagree. With help, call 2 takes the detour, and from call 3 on the note is right.

**Step 5: who may call whom.** The rule hangs on the address in its network, so it moves with her.

```python
"""Step 5: who may call whom. The rule belongs to the desk and is checked where it sits."""
from step1 import BAKERY, LAWYERS, BOOK
from step2 import building
from step4 import HelpfulHost, move

RULES = {(BAKERY, "10.40.96.15"): {"10.40.12.7"}}   # only the checkout may call the orders database

class GuardedHost(HelpfulHost):
    def deliver(self, network, src, dst, words):
        allowed = RULES.get((network, dst), set())  # no rule means: nobody
        if src not in allowed: return f"{self.floor}: rejected silently, {src} may not call {dst}"
        return super().deliver(network, src, dst, words)

if __name__ == "__main__":
    BOOK[BAKERY, "10.40.12.8"] = "floor 2"          # a second machine of the bakery, not in the rule
    h = building(GuardedHost)
    h["floor 2"].desks[BAKERY, "10.40.12.8"] = "the website"
    for src in ("10.40.12.7", "10.40.12.8"):
        print(h["floor 2"].send(BAKERY, src, "10.40.96.15", "flour?"))
    move(BAKERY, "10.40.96.15", "floor 7", "floor 9", helpful=True)
    for src in ("10.40.12.7", "10.40.12.8"):        # the rule moves with her
        print(h["floor 2"].send(BAKERY, src, "10.40.96.15", "sugar?"))
```

```text
$ python3 step5.py
floor 7: Rosa hears 'flour?'
floor 7: rejected silently, 10.40.12.8 may not call 10.40.96.15
floor 7: she's on floor 9 now | floor 9: Rosa hears 'sugar?'
floor 9: rejected silently, 10.40.12.8 may not call 10.40.96.15
```

The website of the same bakery is refused, before the move and after it. It gets no answer, only silence. That's why a wrong rule looks like a broken network.

**Break it: leave the number out.** This program turns every customer into number 0 and uses the hosts of step 2, without the second look.

```python
"""Break it: the same building without the customer's number. Every network becomes number 0."""
import step1
step1.BOOK = {(0, address): floor for (_, address), floor in step1.BOOK.items()}    # a later line overwrites an earlier one
from step2 import building
h = building()                                                                      # the hosts of step 2, without a second look
for host in h.values(): host.desks = {(0, address): name for (_, address), name in host.desks.items()}
print("the book now has", len(step1.BOOK), "entries instead of 4")
print(h["floor 2"].send(0, "10.40.12.7", "10.40.96.15", "our secret recipe"))
```

```text
$ python3 broken.py
the book now has 2 entries instead of 4
floor 7: Mr. Falk hears 'our secret recipe'
```

Iris wanted Rosa and told the secret recipe to a lawyer. Nothing crashed, and no log shows an error. This is the failure that the three bytes and the second look exist for.

<a id="by-34"></a>
## `BY-34` Exercises
<!-- Build Your Own |  | Five tasks from a sum to a translator, with complete answers -->
**1.** A VPC has a /18 in each of 3 zones for its pods. How many pods may run if one zone can fail?

<details><summary>Answer</summary>

A /18 has 2¹⁴ - 5 = 16,379 usable addresses. With one zone gone, two are left: 2 x 16,379 = 32,758 pods. With all three zones there'd be room for 49,137, but a third of them couldn't start again on the bad day. If the nodes live in the same subnets, subtract their addresses too.

</details>

**2.** Checkout's flow log says ACCEPT for the SYN to the database. The database's flow log says REJECT for the same packet. Who refused it, and which two things do you look at?

<details><summary>Answer</summary>

The packet left the sender's interface and was refused at the database's interface. So the route and the mapping are fine. Look at the database's security group (is port 5432 open for checkout's group?) and at the incoming rules of the network ACL of the data subnet.

</details>

**3.** Build notes that expire after 5 calls' time, without help from the old floor. Rosa moves at second 7. Which calls are lost?

<details><summary>Answer</summary>

```python
"""Answer 3: notes that expire. Time is a counter: one call per second."""
from step1 import BAKERY, BOOK
from step2 import building
from step3 import CarefulHost
from step4 import move
NOW, LIFE = 0, 5
class ForgetfulHost(CarefulHost):
    def __init__(self, floor):
        super().__init__(floor); self.written = {}
    def where(self, network, address):
        if NOW - self.written.get((network, address), -LIFE) >= LIFE:       # too old, or never written
            self.notes.pop((network, address), None); self.written[network, address] = NOW
        return super().where(network, address)
h = building(ForgetfulHost)
for NOW in range(12):
    if NOW == 7: move(BAKERY, "10.40.96.15", "floor 7", "floor 9", helpful=False)
    print(NOW, h["floor 2"].send(BAKERY, "10.40.12.7", "10.40.96.15", "flour?"), "| asked", h["floor 2"].asked)
```

```text
$ python3 answer3.py
0 floor 7: Rosa hears 'flour?' | asked 1
1 floor 7: Rosa hears 'flour?' | asked 1
2 floor 7: Rosa hears 'flour?' | asked 1
3 floor 7: Rosa hears 'flour?' | asked 1
4 floor 7: Rosa hears 'flour?' | asked 1
5 floor 7: Rosa hears 'flour?' | asked 2
6 floor 7: Rosa hears 'flour?' | asked 2
7 floor 7: dropped, no 10.40.96.15 of network 5140 here | asked 2
8 floor 7: dropped, no 10.40.96.15 of network 5140 here | asked 2
9 floor 7: dropped, no 10.40.96.15 of network 5140 here | asked 2
10 floor 9: Rosa hears 'flour?' | asked 3
11 floor 9: Rosa hears 'flour?' | asked 3
```

The note was written at second 5, so it ends at 10. The calls at 7, 8 and 9 are lost. In the worst case, a move right after a question, all calls of 5 seconds are lost, on average those of 2.5 seconds. The price is one question every 5 seconds, also when nobody moves.

</details>

**4.** Marola (network 5140) and the bought company (network 7300) both use 10.40.0.0/16. Write a translator, so that checkout reaches the other 10.40.96.15, and the answer comes back.

<details><summary>Answer</summary>

```python
"""Answer 4: two companies that both use 10.40.0.0/16 talk through a translator."""
from ipaddress import ip_address, ip_network
REAL = ip_network("10.40.0.0/16")
SEEN_AS = {5140: ip_network("100.80.0.0/16"), 7300: ip_network("100.81.0.0/16")}   # how the other side sees it
def swap(address, old, new):            # keep the last 16 bits, change the first 16
    return str(new[int(ip_address(address)) - int(old[0])])
def translate(src_net, src, dst):       # a packet leaves src_net for an address in the other's range
    dst_net = next(n for n, r in SEEN_AS.items() if ip_address(dst) in r)
    return dst_net, swap(src, REAL, SEEN_AS[src_net]), swap(dst, SEEN_AS[dst_net], REAL)
there = translate(5140, "10.40.12.7", "100.81.96.15")
back = translate(7300, "10.40.96.15", there[1])
print("there:", there)
print("back: ", back)
assert there == (7300, "100.80.12.7", "10.40.96.15") and back == (5140, "100.81.96.15", "10.40.12.7")
```

```text
$ python3 answer4.py
there: (7300, '100.80.12.7', '10.40.96.15')
back:  (5140, '100.81.96.15', '10.40.12.7')
```

Both addresses of each packet change. If only the target changed, the other side would see 10.40.12.7 as the sender and answer to its own machine of that name.

</details>

**5.** Rosa's address is freed and given to another machine of the bakery on floor 7 a second later. Nils still has the old note. Does the second look help? What does?

<details><summary>Answer</summary>

No. Company and extension are right, and the desk is really on floor 7, so Piet lets the call through, to the wrong person of the right company. What helps is time: don't give an address away again until every old note must have ended. With notes that live 30 s, wait more than 30 s. Checkout can protect itself too: it asks for the database's certificate and checks the name in it (TLS), so the wrong machine can't pass as the database. A password doesn't help here. Checkout would hand it to the wrong machine.

</details>

The page's other programs are `mapping.py` (packets after a move), `times.py` (the first packet), `plan.py` (addresses for each zone) and `syn.py` (the bytes).

# Reference
Corrections, limits, terms and sources, to look things up.

<a id="rf-35"></a>
## `RF-35` What People Get Wrong
<!-- Reference | Corrections, limits, terms, sources | Eight sentences that sound right, and what's true instead -->
| People say | True is |
|---|---|
| "Our VPC has its own cables." | Its packets run on the same cables as everybody's. The customer's number and the checks keep them apart |
| "Private means encrypted." | Wrapping hides nothing. Encryption is a separate property of the machine types and their traffic |
| "The router could be the bottleneck." | There's no router box inside a VPC. Gateways at the edge can be one |
| "I'll announce the moved address with ARP." | No other machine hears it. Only an API call moves an address |
| "We use half of our addresses, so there's room." | Count what's reserved, and count it for the day a zone is gone |
| "If the control plane is down, the network is down." | Existing connections usually go on. What can't happen is change |
| "The machine is running, so it's reachable." | The other hosts have to hear of it first. Usually that takes a fraction of a second, on October 20, 2025 it took much longer |
| "With IPv6 everything is open to the internet." | The security group and the kind of gateway still decide |

<a id="rf-36"></a>
## `RF-36` Limits & Formulas
<!-- Reference |  | The numbers of AWS and the sums of this page -->
| Limit at AWS | Value | Can be raised | Source |
|---|---:|---|---|
| Size of an IPv4 block | /16 to /28 | no | [[20]](#r20) |
| IPv4 blocks per VPC | 5 | to 50 | [[8]](#r8) |
| Subnets per VPC | 200 | yes | [[8]](#r8) |
| VPCs per region | 5 | to hundreds | [[8]](#r8) |
| Network address units per VPC | 64,000 | to 256,000 | [[14]](#r14) |
| The same with all peered VPCs of the region | 128,000 | to 512,000 | [[14]](#r14) |
| Lines made by hand per route table | 500 | to 1,000 | [[8]](#r8) |
| Packets to DNS, per interface | 1,024 per second | no | [[8]](#r8)[[16]](#r16) |
| Packet size: inside, transit gateway, internet | 9,001, 8,500, 1,500 | no | [[11]](#r11)[[12]](#r12) |
| One connection | 5 Gbit/s | to 10 in a cluster placement group, to 25 with ENA Express | [[13]](#r13)[[47]](#r47) |

| Quantity | Formula | Marola |
|---|---|---:|
| Usable addresses in a /p | 2^(32 - p) - 5 | /19: 8,187 |
| Pods that survive the loss of one of N zones | (N - 1) x usable addresses per zone | 16,374 |
| Entries if everybody knows everything | addresses x hosts | 52,820,000 |
| Packets to the old host after a move | hosts x rate x mean delay of the news | 7,886 |
| Pods per machine | interfaces x (addresses - 1) + 2 | 58 |
| First packet, one way | question + slow path + way + question + slow path | 604 µs |
| Later packets, one way | way + 2 x fast path | 306 µs |

<a id="rf-37"></a>
## `RF-37` Glossary
<!-- Reference |  | Each term with its counterpart in the tower -->
| Term | Meaning | In Harbor Tower |
|---|---|---|
| VPC | private network of one customer in a cloud | one company with its own numbers |
| Network number (VNI) | says which customer a packet belongs to | "bakery" in the announcement |
| Encapsulation | a packet as the content of another packet | the announcement before the call |
| Mapping | (network, address) to host | a line in Wanda's book |
| Overlay, underlay | the virtual network, and the physical one that carries it | the extensions, and the cables in the walls |
| Elastic network interface | address, MAC and rules as an object that can move | the number that Rosa takes along |
| Control plane | the part that carries out orders, such as "move this address" | Wanda with her pen |
| Fail static | go on with the last known state | Nils keeps his notes while Wanda is ill |
| Hoverboard | gateway that knows all mappings and carries rare traffic | an attendant with a full copy of the book |
| Peering | direct connection between two VPCs | a door between two companies |

<a id="rf-38"></a>
## `RF-38` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Dalton et al., "Andromeda: Performance, Isolation, and Velocity at Scale in Cloud Network Virtualization", *NSDI* 2018 [link](https://www.usenix.org/system/files/conference/nsdi18/nsdi18-dalton.pdf) | `read` |
| <a id="r2"></a>2 | AWS, "A Day in the Life of a Billion Packets" (CPN401), *re:Invent* 2013, text of the slides, archived copy [link](https://web.archive.org/web/2014id_/https://www.slideshare.net/AmazonWebServices/a-day-in-the-life-of-a-billion-packets-cpn401-aws-reinvent-2013) | `read` |
| <a id="r3"></a>3 | Mahalingam et al., RFC 7348, "Virtual eXtensible Local Area Network (VXLAN)", 2014 [link](https://www.rfc-editor.org/rfc/rfc7348.txt) | `read` |
| <a id="r4"></a>4 | Gross, Ganga, Sridhar (eds.), RFC 8926, "Geneve: Generic Network Virtualization Encapsulation", 2020 [link](https://www.rfc-editor.org/rfc/rfc8926.txt) | `read` |
| <a id="r5"></a>5 | Firestone, "VFP: A Virtual Switch Platform for Host SDN in the Public Cloud", *NSDI* 2017 [link](https://www.usenix.org/system/files/conference/nsdi17/nsdi17-firestone.pdf) | `read` |
| <a id="r6"></a>6 | Firestone et al., "Azure Accelerated Networking: SmartNICs in the Public Cloud", *NSDI* 2018 [link](https://www.usenix.org/system/files/conference/nsdi18/nsdi18-firestone.pdf) | `read` |
| <a id="r7"></a>7 | AWS, "Specifications for Amazon EC2 general purpose instances" [link](https://docs.aws.amazon.com/ec2/latest/instancetypes/gp.html) | `read` |
| <a id="r8"></a>8 | AWS, "Amazon VPC quotas" [link](https://docs.aws.amazon.com/vpc/latest/userguide/amazon-vpc-limits.html) | `read` |
| <a id="r9"></a>9 | AWS, "Data protection in Amazon EC2" [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/data-protection.html) | `read` |
| <a id="r10"></a>10 | AWS, "Enforce VPC encryption in transit" [link](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-encryption-controls.html) | `read` |
| <a id="r11"></a>11 | AWS, "Network maximum transmission unit (MTU) for your EC2 instance" [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/network_mtu.html) | `read` |
| <a id="r12"></a>12 | AWS, "AWS Transit Gateway quotas" [link](https://docs.aws.amazon.com/vpc/latest/tgw/transit-gateway-quotas.html) | `read` |
| <a id="r13"></a>13 | AWS, "Amazon EC2 instance network bandwidth" [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-network-bandwidth.html) | `read` |
| <a id="r14"></a>14 | AWS, "Network Address Usage for your VPC" [link](https://docs.aws.amazon.com/vpc/latest/userguide/network-address-usage.html) | `read` |
| <a id="r15"></a>15 | AWS, "How route priority works" [link](https://docs.aws.amazon.com/vpc/latest/userguide/route-tables-priority.html) | `read` |
| <a id="r16"></a>16 | AWS, "Understanding Amazon DNS" [link](https://docs.aws.amazon.com/vpc/latest/userguide/AmazonDNS-concepts.html) | `read` |
| <a id="r17"></a>17 | AWS, "Elastic network interfaces" [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-eni.html) | `read` |
| <a id="r18"></a>18 | AWS, "Choose an optimal Amazon EC2 node instance type" (Amazon EKS) [link](https://docs.aws.amazon.com/eks/latest/userguide/choosing-instance-type.html) | `read` |
| <a id="r19"></a>19 | AWS, "Subnet CIDR blocks" [link](https://docs.aws.amazon.com/vpc/latest/userguide/subnet-sizing.html) | `read` |
| <a id="r20"></a>20 | AWS, "VPC CIDR blocks" [link](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-cidr-blocks.html) | `read` |
| <a id="r21"></a>21 | AWS, "Share your VPC subnets with other accounts" [link](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-sharing.html) | `read` |
| <a id="r22"></a>22 | AWS, "Route tables and AWS Site-to-Site VPN route priority" [link](https://docs.aws.amazon.com/vpn/latest/s2svpn/vpn-route-priority.html) | `read` |
| <a id="r23"></a>23 | AWS, "Multicast in AWS Transit Gateway" [link](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-multicast-overview.html) | `read` |
| <a id="r24"></a>24 | AWS, "Enable outbound IPv6 traffic using an egress-only internet gateway" [link](https://docs.aws.amazon.com/vpc/latest/userguide/egress-only-internet-gateway.html) | `read` |
| <a id="r25"></a>25 | Linux kernel, VXLAN driver, `vxlan_private.h`, version 6.18 [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/drivers/net/vxlan/vxlan_private.h) | `read` |
| <a id="r26"></a>26 | AWS, "Flow log record examples" [link](https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs-records-examples.html) | `read` |
| <a id="r27"></a>27 | AWS, "Flow log records" [link](https://docs.aws.amazon.com/vpc/latest/userguide/flow-log-records.html) | `read` |
| <a id="r28"></a>28 | AWS CLI Command Reference, "describe-route-tables", version 2.44.7 [link](https://docs.aws.amazon.com/cli/latest/reference/ec2/describe-route-tables.html) | `read` |
| <a id="r29"></a>29 | AWS, "How VPC peering connections work" [link](https://docs.aws.amazon.com/vpc/latest/peering/vpc-peering-basics.html) | `read` |
| <a id="r30"></a>30 | Google Cloud, "VPC networks" [link](https://docs.cloud.google.com/vpc/docs/vpc) | `read` |
| <a id="r31"></a>31 | AWS, "Amazon VPC pricing" [link](https://aws.amazon.com/vpc/pricing/) | `read` |
| <a id="r32"></a>32 | AWS, "Flow log limitations" [link](https://docs.aws.amazon.com/vpc/latest/userguide/flow-logs-limitations.html) | `read` |
| <a id="r33"></a>33 | Google Cloud, incident report 19009, June 6, 2019 [link](https://status.cloud.google.com/incident/cloud-networking/19009) | `read` |
| <a id="r34"></a>34 | Microsoft Azure, Post Incident Review PLP3-1W8, "Networking issues impacting Azure Services in East US 2", January 2025, archived copy [link](https://web.archive.org/web/20250301id_/https://azure.status.microsoft/en-us/status/history/) | `read` |
| <a id="r35"></a>35 | AWS, "Summary of the Amazon DynamoDB Service Disruption in the Northern Virginia (US-EAST-1) Region", October 2025 [link](https://aws.amazon.com/message/101925/) | `read` |
| <a id="r36"></a>36 | Sharnoff, Bojin (Neon), "Postmortem: Delayed Start Compute Operations", May 21, 2025 [link](https://neon.com/blog/postmortem-delayed-start-compute-operations) | `read` |
| <a id="r37"></a>37 | Neon, "AWS CNI Lessons from a Production Outage", 2025 [link](https://neon.com/blog/aws-cni-lessons-from-a-production-outage) | `read` |
| <a id="r38"></a>38 | Kubernetes, "DNS for Services and Pods" [link](https://kubernetes.io/docs/concepts/services-networking/dns-pod-service/) | `read` |
| <a id="r39"></a>39 | AWS, "Amazon EC2 security group connection tracking" [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/security-group-connection-tracking.html) | `read` |
| <a id="r40"></a>40 | AWS, "Subnet route tables" [link](https://docs.aws.amazon.com/vpc/latest/userguide/subnet-route-tables.html) | `read` |
| <a id="r41"></a>41 | AWS, "Amazon VPC attachments in AWS Transit Gateway" [link](https://docs.aws.amazon.com/vpc/latest/tgw/tgw-vpc-attachments.html) | `read` |
| <a id="r42"></a>42 | AWS, "Monitor network performance for ENA settings on your EC2 instance" [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/monitoring-network-performance-ena.html) | `read` |
| <a id="r43"></a>43 | AWS, "Hostname types" [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/hostname-types.html) | `read` |
| <a id="r44"></a>44 | Kubernetes, `dns.go` of the kubelet, function `generateSearchesForDNSClusterFirst`, version 1.34.0 [link](https://raw.githubusercontent.com/kubernetes/kubernetes/v1.34.0/pkg/kubelet/network/dns/dns.go) | `read` |
| <a id="r45"></a>45 | Kubernetes, "Customizing DNS Service" [link](https://kubernetes.io/docs/tasks/administer-cluster/dns-custom-nameservers/) | `read` |
| <a id="r46"></a>46 | AWS, "Security group rules" [link](https://docs.aws.amazon.com/vpc/latest/userguide/security-group-rules.html) | `read` |
| <a id="r47"></a>47 | AWS, "Improve network performance between EC2 instances with ENA Express" [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ena-express.html) | `read` |
