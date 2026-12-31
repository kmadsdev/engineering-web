<!-- NW-13.12 | deep | L -->
# Virtual Machines (EC2, Compute Engine)
`NW-13.12` [Cloud](../../README.md) › Cloud Services › Compute · about 79 minutes

A virtual machine is a computer that you rent by the second. It's a slice of a much larger computer in somebody else's building, and its disk usually stands in yet another machine. Nearly every website you use runs on some of them. After this page you can say what happens between the request for a machine and its first piece of work, what you really get for the money, what a neighbor can take from you and what not, and which files are gone when the machine is.

**Needs**: [Regions & Availability Zones](../../cloud-models/regions-availability-zones/README.md). **Leads to**: [Virtualization Offload (Nitro)](../../cloud-internals/virtualization-offload/README.md), [Autoscaling Groups](../autoscaling-groups/README.md), [Virtual Private Cloud (VPC)](../../cloud-networking/virtual-private-cloud/README.md), [Spot Instances](../../finops/spot-instances/README.md), [Block Storage (EBS)](../../../data-storage/files-blocks-objects/block-storage/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">A Room to Work In</a></td><td>Why 18 of the 20 minutes before the first ticket are Irma's own</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Cold Shower, Empty Cupboard</a></td><td>What a neighbor can take, and what's lost when a room is</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">From the Hotel to the Cloud</a></td><td>Which part of a cloud is the room, the reception and the suitcase</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 18 minutes</td></tr>
    <!-- Getting a Machine -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Getting a Machine</h3>
    <h8>Order, set up, give back</h8></td>
    <td nowrap><code>LA-04</code></td><td><a href="#la-04">Launch Request</a></td><td>The five things that every order for a machine must say</td></tr>
    <tr><td nowrap><code>LA-05</code></td><td><a href="#la-05">Images & User Data</a></td><td>What to furnish in advance, and what to do at the first boot</td></tr>
    <tr><td nowrap><code>LA-06</code></td><td><a href="#la-06">Stop, Hibernate & Terminate</a></td><td>What survives each way of leaving, and what goes on costing</td></tr>
    <!-- Types & Disks -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Types & Disks</h3>
    <h8>Which room</h8></td>
    <td nowrap><code>TY-07</code></td><td><a href="#ty-07">Instance Type Names</a></td><td>How to read m6i.xlarge, and why the name tells the price</td></tr>
    <tr><td nowrap><code>TY-08</code></td><td><a href="#ty-08">CPU Credits</a></td><td>How a cheap machine saves up at night, and what happens at 3 in the afternoon</td></tr>
    <tr><td nowrap><code>TY-09</code></td><td><a href="#ty-09">Instance Store & Network Disk</a></td><td>Cupboard or suitcase, for each kind of file</td></tr>
    <!-- Paying & Placing -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Paying & Placing</h3>
    <h8>What it costs</h8></td>
    <td nowrap><code>PR-10</code></td><td><a href="#pr-10">Per-Second Billing</a></td><td>When the clock starts, when it stops, and the minute you always pay</td></tr>
    <tr><td nowrap><code>PR-11</code></td><td><a href="#pr-11">On Demand, Commitment & Spot</a></td><td>Three prices for the same machine, and the hours at which each one wins</td></tr>
    <tr><td nowrap><code>PR-12</code></td><td><a href="#pr-12">Placement Groups & Dedicated Hosts</a></td><td>When to say which building, and what each wish does to the launch</td></tr>
    <tr><td nowrap><code>PR-13</code></td><td><a href="#pr-13">Live Migration & Host Retirement</a></td><td>What the provider does when a host is sick or needs repair</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 39 minutes</td></tr>
    <!-- Launch in Detail -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Launch in Detail</h3>
    <h8>In slow motion</h8></td>
    <td nowrap><code>SL-14</code></td><td><a href="#sl-14">Launch Sequence</a></td><td>What happens in each of the 60 seconds, and who's at work</td></tr>
    <tr><td nowrap><code>SL-15</code></td><td><a href="#sl-15">Boot Time by Image</a></td><td>What somebody measured, and why two images of one system differ by 50 seconds</td></tr>
    <tr><td nowrap><code>SL-16</code></td><td><a href="#sl-16">RunInstances on the Wire</a></td><td>The order as text, the answer as text, and what's not in it</td></tr>
    <tr><td nowrap><code>SL-17</code></td><td><a href="#sl-17">Metadata Requests (IMDSv2)</a></td><td>How a machine reads the sheet on its table, and why it has to ask twice</td></tr>
    <tr><td nowrap><code>SL-18</code></td><td><a href="#sl-18">Cloned Image Identity</a></td><td>What goes wrong when a thousand machines wake up identical</td></tr>
    <tr><td nowrap><code>SL-19</code></td><td><a href="#sl-19">Snapshot Lazy Loading</a></td><td>Why a new disk is slow the first time</td></tr>
    <!-- CPU of the Guest -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>CPU of the Guest</h3>
    <h8>Slices of a processor</h8></td>
    <td nowrap><code>VM-20</code></td><td><a href="#vm-20">VM Exit Cost</a></td><td>When the guest stops, who works then, and what 100,000 exits a second take</td></tr>
    <tr><td nowrap><code>VM-21</code></td><td><a href="#vm-21">vCPUs & Hardware Threads</a></td><td>Why four vCPUs are two cores on one machine and four on another</td></tr>
    <tr><td nowrap><code>VM-22</code></td><td><a href="#vm-22">Steal Time</a></td><td>How a guest finds out that it wanted to run and wasn't allowed to</td></tr>
    <tr><td nowrap><code>VM-23</code></td><td><a href="#vm-23">Latency Beside a Noisy Neighbor</a></td><td>Why losing a fifth of a core doubles the time of a request</td></tr>
    <tr><td nowrap><code>VM-24</code></td><td><a href="#vm-24">CPU & Memory Overcommit</a></td><td>Why a cloud sells some cores twice, and memory only with great care</td></tr>
    <!-- Hosts & Capacity -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Hosts & Capacity</h3>
    <h8>Finding a place</h8></td>
    <td nowrap><code>HO-25</code></td><td><a href="#ho-25">Placement as Bin Packing</a></td><td>Why a hotel with 30 % free rooms has no place for a large family</td></tr>
    <tr><td nowrap><code>HO-26</code></td><td><a href="#ho-26">Insufficient Capacity Errors</a></td><td>Why a launch fails while your limit is fine, and why recovery plans die of it</td></tr>
    <tr><td nowrap><code>HO-27</code></td><td><a href="#ho-27">Baseline & Burst Bandwidth</a></td><td>Why a benchmark of five minutes lies about the network</td></tr>
    <tr><td nowrap><code>HO-28</code></td><td><a href="#ho-28">Variation Between Instances</a></td><td>Why two machines with one name aren't equal, and how to test for it</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Four bad days</h8></td>
    <td nowrap><code>RC-29</code></td><td><a href="#rc-29">AWS Virginia, October 20, 2025</a></td><td>Why launching stayed broken for 11 hours after the cause was gone</td></tr>
    <tr><td nowrap><code>RC-30</code></td><td><a href="#rc-30">Azure Leap Day, February 29, 2012</a></td><td>How a wrong date made healthy servers look broken, one after the other</td></tr>
    <tr><td nowrap><code>RC-31</code></td><td><a href="#rc-31">Capital One, 2019</a></td><td>How one stolen badge led to the data of 106 million people</td></tr>
    <tr><td nowrap><code>RC-32</code></td><td><a href="#rc-32">Netflix Noisy Neighbors, 2024</a></td><td>How a waiting time of 83 microseconds became 131 milliseconds, and who was the neighbor</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 11 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>In five steps</h8></td>
    <td nowrap><code>BY-33</code></td><td><a href="#by-33">Hosts & Slots</a></td><td>A reception in 25 lines, and the first guest that finds no room</td></tr>
    <tr><td nowrap><code>BY-34</code></td><td><a href="#by-34">Metadata & User Data</a></td><td>A sheet for each machine, with a token</td></tr>
    <tr><td nowrap><code>BY-35</code></td><td><a href="#by-35">Life Cycle & Bill</a></td><td>Start, stop and terminate, with a suitcase, a cupboard and a minimum of 60 seconds</td></tr>
    <tr><td nowrap><code>BY-36</code></td><td><a href="#by-36">Break It: Control Plane Failure</a></td><td>Kill the reception, and see who sleeps on</td></tr>
    <tr><td nowrap><code>BY-37</code></td><td><a href="#by-37">Packing Rules</a></td><td>Two rules for the same guests, and the family that finds no house</td></tr>
    <tr><td nowrap><code>BY-38</code></td><td><a href="#by-38">Exercises</a></td><td>Four tasks, from one line to a second machine that shouldn't exist</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Corrections, terms, sources</h8></td>
    <td nowrap><code>RF-39</code></td><td><a href="#rf-39">What People Get Wrong</a></td><td>Eight sentences that sound right, and what's true instead</td></tr>
    <tr><td nowrap><code>RF-40</code></td><td><a href="#rf-40">Commands to Inspect a Guest</a></td><td>What a machine reveals about its host in five minutes</td></tr>
    <tr><td nowrap><code>RF-41</code></td><td><a href="#rf-41">Formulas & Glossary</a></td><td>The sums of the page, and its terms with their place in the hotel</td></tr>
    <tr><td nowrap><code>RF-42</code></td><td><a href="#rf-42">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A hotel, a guest who works in her room, and a neighbor who loves baths. No computer needed.

<a id="id-01"></a>
## `ID-01` A Room to Work In
<!-- The Idea | A scene | Why 18 of the 20 minutes before the first ticket are Irma's own -->
Irma sells tickets for the Circus Volta. The circus moves on every week, and in each town she needs a place with a table and a phone. She could buy a small house in every town. She'd own a hundred houses and use one. So she takes a hotel room, works there for a few days and gives the key back.

![A long hotel corridor with a red patterned carpet. The same dark door repeats on both sides until the end](./figures/corridor.jpg)
*Figure 1: Many rooms behind equal doors, one building. A guest knows their own room and nothing about the others. Photo: Larry D. Moore, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0), [source](https://commons.wikimedia.org/wiki/File:Corridor_Stanley_Hotel_Estes_Park_Colorado_2024.jpg). Scaled down.*

The hotel has several houses in this town. The one at the harbor, Harbor House, has 48 rooms. At the reception sits Pilar, who knows which room is free. In the cellar works Kofi, the caretaker. Only he may open the technical room. There are two places for a guest's things. The cupboard is in the room, one step from the table. The luggage room is in the house next door, and a porter needs a minute to get there.

![Harbor House cut open. Irma in room 204 and Viktor in room 206 hang on the same water heater in the cellar, where Kofi works. Pilar sits at the reception. Room 204 also has a table, a cupboard and a shower. Irma's suitcase stands in the luggage room of the house next door](./figures/hotel.svg)
*Figure 2: What belongs to Irma and what doesn't. The table is hers for these days, the hot water is shared with room 206, and her suitcase isn't in the building at all.*

It's Thursday, 14:00. Irma asks for a small room. Follow the clock:

![Four pictures. At 14:00 Irma asks Pilar for a small room. At 14:02 she gets the key and starts to pay. From 14:05 to 14:15 she sets up table, cash box and price board from her list. At 14:20 she sells the first two tickets](./figures/arrival.svg)
*Figure 3: The hotel needs two minutes. The other 18 are Irma's, and she pays for them.*

A sheet of paper lies on the table in every room. It says "You are in room 204", gives the phone number, and has a badge clipped to it that opens the safe of the circus. Irma's own list says what she has to set up. She sends it ahead with each booking, so that she doesn't forget anything.

Two rules of the hotel are worth remembering:

- **Irma pays for the time from the key until she gives the room back.** It doesn't matter whether she sells tickets or sleeps.
- **The guests don't need the reception.** If Pilar falls ill at midnight, everybody sleeps on, and Irma's phone works in the morning. But nobody new gets a key.

<a id="id-02"></a>
## `ID-02` Cold Shower, Empty Cupboard
<!-- The Idea |  | What a neighbor can take, and what's lost when a room is -->
On Friday two things go wrong, and nobody has done anything wrong.

![Four pictures. On Friday at 18:00 Viktor in room 206 fills a hot bath. At 18:10 only a trickle is left in Irma's shower, and she needs 10 minutes instead of 5. At 22:00 she puts the list with today's 41 names into the cupboard. At 23:00 a pipe has burst, Pilar gives her a room in another house, and the 41 names are gone](./figures/trouble.svg)
*Figure 4: The first trouble comes from what's shared, the second from what's only in the room.*

**The cold shower.** Rooms 204 and 206 are the cheap ones. They hang on one water heater, because two guests seldom need all the hot water at once. Usually that works. When Viktor fills his bath, Irma's shower takes twice as long, and she can't see why. In her room nothing has changed.

**The empty cupboard.** The burst pipe makes room 204 unusable. The hotel has other houses in town, so Irma has a new key within minutes. The porter brings her suitcase, because it never was in this building. What was in the cupboard is gone.

Neither trouble needs a better hotel. It needs another choice:

![Three pictures. Irma takes a room with its own water heater, and Viktor's bath no longer changes her shower of 5 minutes. On Saturday at 22:00 she puts the list with 38 names in the suitcase. After any burst pipe she gets a new key and still has the list](./figures/cure.svg)
*Figure 5: A room with its own heater costs more. The suitcase costs a walk and a small rent, even on days without a room.*

<a id="id-03"></a>
## `ID-03` From the Hotel to the Cloud
<!-- The Idea |  | Which part of a cloud is the room, the reception and the suitcase -->
A shop on the internet has Irma's problem. It needs a computer to work on, today one and on Saturday twenty. So it rents. Companies such as Amazon, Google and Microsoft have halls full of large computers. One program divides each of them into many small ones, and each small one behaves as if it were alone. It has its own memory and its own operating system, the program that starts first and runs all others.

![On the left a program asks the control plane, which is Pilar's reception, for a machine. In the middle a host, which is Harbor House, holds two instances as rooms 204 and 206, the hypervisor as Kofi and local disks as cupboards. A cable leads to another building with the network disk, Irma's suitcase](./figures/cloud.svg)
*Figure 6: The same hotel. A program asks instead of Irma, and the way to the suitcase is a cable.*

| Word | In the hotel | In plain words |
|---|---|---|
| **Host** | the building | the large, real computer |
| **Virtual machine**, or **instance** | a room | a slice of the host that behaves like a whole computer |
| **Instance type** | small room, large room | how much computing power and memory the slice has |
| **Control plane** | Pilar's reception | the programs that find a place, start and stop machines, and write the bill |
| **Hypervisor** | Kofi, the caretaker | the program that keeps the slices apart |
| **Local disk** | the cupboard | fast, and empty after you've moved |
| **Network disk** | the suitcase next door | a little slower, and still there after you've moved |
| **Metadata** | the sheet on the table | what a machine can ask about itself, including its badge |
| **Image** | a room that's furnished in advance | a disk with everything installed, ready to be copied |

**Where the picture stops being true.** Irma's 20 minutes are one minute in the computer, so each of her minutes is three seconds. Nobody brings a key: the whole stay is arranged by programs that talk to each other. And while Irma and Viktor would hear each other through the wall, two machines on one host can't read each other's memory. Keeping them apart is the hypervisor's most important duty. Even the dearer room shares something, though, like the stairs and the front door. So a neighbor can still slow you down a little.

**Where you've met it.** When a shop, a game or a news site opens on your phone, some rented machine has usually answered. When on a busy day a site is slow for a minute and then fast again, new machines may just have finished setting up their tables. And in October 2025 many well-known apps failed for hours because of trouble in one group of Amazon's data centers, on the American east coast. It began with a database that nobody could reach. Then, for most of a day, new machines started badly or not at all. The reception was ill. Machines that were already running stayed healthy. [Level 3 tells that day](#rc-29).

**In one breath**: a virtual machine is a room in a very large computer, and you pay for the time that you have the key. The hotel is quick, and most of the wait is your own setting up. What's in the room goes with the room, so everything that matters belongs in the suitcase next door.

Which rooms are there, what do they cost, and how do you order one?

# Level 2: How it works
Twenty years later nobody calls room 204. The circus and hundreds of theaters sell their tickets through **Marola**, a ticket shop with 50 million orders a month. It has no single room but 3,000 of them on average, and more than that every afternoon. The program that takes the orders is called `checkout`, and one of its machines has the name `i-0c4e`.

Some words before we start:

- **Server**: a computer that waits for requests from others and answers them. A **request** is one such message, for example "two tickets, please".
- **Core**: the part of a processor that works through a program. A large host has about a hundred of them.
- **vCPU**: a virtual processor. It's what a machine sees as "one processor", and mostly it's half a core. [Level 3](#vm-21) shows why.
- **API**: the form in which one program asks another to do something. The reception of a cloud is an API.
- **Region and zone**: a region is a group of data centers in one area, and a zone is a part of it that's meant to fail alone.
- **System disk**: the disk with the operating system, from which a machine starts. It's usually a network disk. **Snapshot**: a copy of a disk at one moment, kept elsewhere.
- **[Bandwidth](../../../networking/network-models/bandwidth-latency-jitter-packet-loss/README.md)**: how much data fits through a cable in a second. Networks count in bits, disks in bytes: 8 Gbit are 1 GB. A **burst** is a short time in which you get more than you've paid for.
- **Card**: a board in the host with a small processor of its own. It does the work for network and disks, so that the main processor stays free for the machines.
- **Load balancer**: a program in front of many equal servers. It hands each request to one that's ready.

![A person asks the control plane with RunInstances. The control plane tells the card of a host to start. The host with 192 vCPUs holds checkout i-0c4e, up to 47 others, a hypervisor and the card. The card fetches blocks from a network disk in the same zone. Buyers come over a load balancer to the card](./figures/parts.svg)
*Figure 7: The control plane is needed to start a machine. Orders and disk blocks go past it, and that's why running machines survive its failure. The idea has a page of its own: [Control Plane vs Data Plane](../../../system-design/core-trade-offs/control-plane-vs-data-plane/README.md).*

The way of one machine and one order:

1. A person or a program asks the **control plane** for a machine of a certain type.
2. The control plane checks the rights and the limits, picks a **host** and tells it to start.
3. The **card** of the host connects the machine with the network and with its disk.
4. The **hypervisor** gives it memory and vCPUs. From now on it costs money.
5. The machine boots, reads its **metadata** and works through its list.
6. The **load balancer** asks "are you ready?" and gets two good answers. Then it sends the first order.

## Reference machine
| Parameter | Value | Origin |
|---|---|---|
| Machine REF-VM | 4 vCPUs, 16 GiB of memory, modeled on AWS's `m6i.xlarge` | set |
| List price | $0.192 per hour in Virginia [[1]](#r1) | set |
| Host | 192 vCPUs, so 48 slots of one REF-VM each | set |
| Launch in the example | 60 s from the request to the first order | set |
| Commitment for a year | 28 % below list, $0.13824 per hour | set |
| Network disk | $0.08 per GB and month | set |
| Month | 730 hours | set |
| Marola | 3,000 REF-VM on average (12,000 vCPUs), 1,500 at night (6,000), 5,000 at the peak (20,000) | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. AWS calls the service EC2, Google calls it Compute Engine, Microsoft says Azure Virtual Machines. The examples use AWS's names, because most reports and documents exist for them.

<a id="la-04"></a>
## `LA-04` Launch Request
<!-- Getting a Machine | Order, set up, give back | The five things that every order for a machine must say -->
Irma told Pilar five things: how large, how furnished, in which wing, who may visit, and which list to lay on the table. The same five are in every order to a cloud.

```bash
aws ec2 run-instances \
    --instance-type m6i.xlarge \
    --image-id ami-0a1b2c3d4e5f60718 \
    --subnet-id subnet-0c40a12 \
    --security-group-ids sg-checkout \
    --iam-instance-profile Name=checkout \
    --user-data file://setup.sh \
    --metadata-options HttpTokens=required \
    --client-token order-7731-checkout
```

| Part | In the hotel | What it decides |
|---|---|---|
| `instance-type` | size of the room | vCPUs, memory, bandwidth and price, always as one package |
| `image-id` | how it's furnished | what's on the disk before the first start |
| `subnet-id` | the wing | the zone and the range of network addresses |
| `security-group-ids` | who may visit | which connections are let in |
| `iam-instance-profile` | the badge | what the machine may do with other services |
| `user-data` | Irma's list | a script that runs at the first boot |
| `metadata-options` | how the sheet may be read | `required` allows only the safer way, see [Metadata Requests](#sl-17) |
| `client-token` | the booking number | the same number twice gives one machine and not two |

The names are examples. In a real account they're longer.

- **The answer comes before the machine.** After about a second you have a name and the state `pending`. Whether it starts, you have to ask again.
- **Send a client token with each order from a program.** If the answer gets lost, the program asks again, and without the token you pay for a second machine that nobody knows. It must be the same token both times. If you leave it out, one is made up at random, so a second request has another one [[2]](#r2).
- **Nobody types this each time.** All of these settings can be stored under a name, as a "launch template". After a change it gets a new version number, and the old one is still there to go back to.

Sources: [[1]](#r1)[[2]](#r2)

<a id="la-05"></a>
## `LA-05` Images & User Data
<!-- Getting a Machine |  | What to furnish in advance, and what to do at the first boot -->
Irma spent ten of her 20 minutes on the list. If the hotel had a room with table, cash box and price board already in it, she'd save them in every town.

- An **image** is a disk that was saved in a finished state. AWS says AMI. Each new machine gets a copy.
- **User data** is a script of at most 16 KB that the machine finds at its first boot and runs [[3]](#r3). A small program in the image, called `cloud-init`, starts together with the operating system, fetches the script and runs it.

![Two bars. With a script at every boot the first order comes after 60 seconds, 30 of them for user data. With a prepared image it comes after 32 seconds, 2 of them for user data](./figures/two-launches.svg)
*Figure 8: The prepared image saves 28 of 60 seconds, all in one place. Set values of the example, added up by launch.py.*

| | Script at every boot | Prepared image |
|---|---|---|
| First order after (**calc**) | 60 s | 32 s |
| A download server is down | no new machine gets ready | nothing happens |
| Two machines, a week apart | may have different versions | are the same |
| A security update | is there at the next launch | needs a new image |
| Work | a script | a build that makes images, tests and deletes them |

**Rule**: put into the image what's the same for all machines and slow to install. Put into user data what differs, such as the name of the environment. And user data isn't a safe: every program on the machine can read it, so no password belongs there.

Sources: [[3]](#r3)

<a id="la-06"></a>
## `LA-06` Stop, Hibernate & Terminate
<!-- Getting a Machine |  | What survives each way of leaving, and what goes on costing -->
Irma can go out for the weekend and leave the suitcase next door, or she can check out for good.

```mermaid
stateDiagram-v2
    state "shutting-down" as shutting_down
    [*] --> pending: launch
    pending --> running: about 6 s
    running --> stopping: stop
    stopping --> stopped
    stopped --> pending: start,<br/>mostly another host
    running --> shutting_down: terminate
    stopped --> terminated: terminate
    shutting_down --> terminated
    terminated --> [*]
```
*Figure 9: Only `running` costs the machine's price, and `stopping` too if it hibernates. The way back from `stopped` goes through `pending`, and that's a new search for a host.*

| | Reboot | Stop, later start | Hibernate, later start | Terminate |
|---|---|---|---|---|
| Machine costs [[4]](#r4) | go on | end | end, once the memory is saved | end |
| Memory | empty | empty | saved to the network disk | gone |
| Network disk | stays, costs | stays, costs | stays, costs | the system disk is deleted by default |
| Local disk [[5]](#r5) | stays | **gone** | **gone** | gone |
| Private address | stays | stays | stays | free for others |
| Host | the same | mostly another | mostly another | none |

- **Hibernate is a stop that remembers.** The whole memory is written to the network disk and read back at the start, so the programs go on where they were. After a plain stop everything starts from zero.
- **A stopped machine isn't free.** A disk of 100 GB costs $8 a month (**calc**, 100 x 0.08) whether anybody uses it or not. Forgotten ones are a classic on every bill.
- **A stopped machine has no place.** Its slot is given to others at once. Starting it is a new launch, and it can fail for the same reasons.
- **"Shutdown" typed inside the machine** stops it by default. With one setting it terminates [[2]](#r2). Know which one you have before you type it.

Sources: [[2]](#r2)[[4]](#r4)[[5]](#r5)

<a id="ty-07"></a>
## `TY-07` Instance Type Names
<!-- Types & Disks | Which room | How to read m6i.xlarge, and why the name tells the price -->
A hotel has single rooms, double rooms and suites. A cloud has hundreds of types, but their names are built from few parts.

| Part of `m6i.xlarge` | Means | Others |
|---|---|---|
| `m` | family: 4 GiB of memory per vCPU | `c` computing with 2 GiB, `r` memory with 8 GiB, `t` cheap with credits, `g` and `p` with graphics processors |
| `6` | sixth generation | newer is mostly faster for a similar price |
| `i` | processor from Intel | `a` AMD, `g` Graviton, AWS's own processor. It speaks another machine language than Intel's, called Arm |
| more letters | extras | `d` with a local disk, `n` with more network |
| `xlarge` | 4 vCPUs | `large` 2, `2xlarge` 8, `4xlarge` 16, and price and memory double each time |

Google writes `n2-standard-4` for a similar machine, Azure `Standard_D4s_v5`. There the last or the middle number is simply the count of vCPUs.

**Which one?** Look at what runs out first. If the processor is at 90 % and half of the memory is empty, take `c`. If the memory is full and the processor sleeps, take `r`. If you don't know, start with `m` and measure for a week. [Rightsizing](../../finops/rightsizing/README.md) has the method.

**Compare by work done, not by vCPU.** These three have 4 vCPUs and 16 GiB each [[1]](#r1):

| Type | $ per hour | Against `m6i` | Cheaper per order as soon as it does more than |
|---|---:|---:|---|
| `m6i.xlarge` | 0.1920 | | |
| `m8g.xlarge` | 0.1795 | -6.5 % | 93.5 % of `m6i`'s orders per second |
| `m7g.xlarge` | 0.1632 | -15.0 % | 85.0 % of them |

By hand: 0.1632 / 0.1920 = 0.85. Only a test with your own program says whether it reaches that. A program in Python or Java usually runs on the two `g` types as it is. One in C or Go was translated into the machine language of one processor, which is called compiling. For another processor it has to be translated again.

Sources: [[1]](#r1)[[6]](#r6)

<a id="ty-08"></a>
## `TY-08` CPU Credits
<!-- Types & Disks |  | How a cheap machine saves up at night, and what happens at 3 in the afternoon -->
Room 204 was cheap because of the shared heater. The `t` types are that room. They're made for machines that mostly wait, so the provider puts more of them on a host than it could serve at full power.

To keep it fair, there are credits. One credit is one vCPU at full power for one minute. A `t3.medium` has 2 vCPUs, earns 24 credits an hour and can save up 576. So it can use 20 % of its two vCPUs forever: 24 / (2 x 60) = 0.20 [[7]](#r7).

![The credit balance over 48 hours. It rises from 192 to 336 until 8:00, falls to zero at 15:00, stays there until 20:00, reaches only 216 the next morning and is empty at 12:30](./figures/credits.svg)
*Figure 10: In standard mode, a machine that's 60 % busy from 8:00 to 20:00 and 5 % at night. The second day starts with less, so it ends earlier. Computed by costs.py.*

By hand for the first day: at 60 % it uses 2 x 60 x 0.6 = 72 credits an hour and earns 24, so it loses 48. The 336 of the morning last 336 / 48 = 7 hours, until 15:00.

What happens at zero depends on one setting:

- **Standard**: the machine is held at 20 %. Work that needs 60 % now piles up. That's the server that's "slow every afternoon, and fine after a night".
- **Unlimited**, the default for `t3` and later: it goes on at full power, and what it can't earn back within a day costs $0.05 per vCPU hour [[8]](#r8). So it borrows credits by day. At night the earned ones first pay back the borrowed ones, and next morning the balance is near zero, not at 216 as in the figure. In all, a day uses 936 credits and earns 576, so 360 are too many. They're 6 vCPU hours, $0.30 a day.

At $0.0416 per hour [[1]](#r1), the machine itself costs $30.37 a month. With the borrowed credits it's 30.37 + 9.12 = $39.49, against $70.08 for an `m6i.large` with the same 2 vCPUs (**calc**). Credits aren't a trick. They fit a load that sleeps a lot, and they're a trap for one that doesn't when nobody watches the balance.

Sources: [[1]](#r1)[[7]](#r7)[[8]](#r8)

<a id="ty-09"></a>
## `TY-09` Instance Store & Network Disk
<!-- Types & Disks |  | Cupboard or suitcase, for each kind of file -->
The cupboard is one step away and goes with the room. The suitcase needs a porter and stays.

| | Local disk (**instance store**) | Network disk (**EBS**, Persistent Disk) |
|---|---|---|
| Where | in the host | on storage servers in the same zone |
| One small read (**typ**) | about 0.1 ms | about 0.5 to 1 ms |
| Reboot | stays | stays |
| Stop, or the host dies | gone | stays |
| Snapshots, growing it later | no | yes |
| Good for | caches, scratch files, copies of what's stored elsewhere | the system, databases, everything that exists once |

- **The local disk survives a reboot and nothing else.** AWS erases every block when the machine stops, hibernates or terminates [[5]](#r5). It's safe to use when its content can be made again.
- **Some databases use the local disk in spite of that**, because it's fast. They keep three copies on three machines, and losing one is a normal day for them.
- **The network disk has a speed limit of the machine too.** An `m6i.xlarge` moves 156 MB/s to its disks all day, and up to 1,250 MB/s in short bursts [[6]](#r6). A faster disk behind it changes nothing.

How the network disk works inside belongs to [Block Storage (EBS)](../../../data-storage/files-blocks-objects/block-storage/README.md).

Sources: [[5]](#r5)[[6]](#r6)

<a id="pr-10"></a>
## `PR-10` Per-Second Billing
<!-- Paying & Placing | What it costs | When the clock starts, when it stops, and the minute you always pay -->
Irma pays from the key until she leaves. A machine costs from `running` until `stopping`, by the second, and at least 60 seconds each time it starts. If it hibernates, `stopping` is billed as well: in that time it writes its memory to the disk [[4]](#r4).

| What happens | Seconds used | Seconds paid | $ for a REF-VM |
|---|---:|---:|---:|
| one hour of work | 3,600 | 3,600 | 0.1920 |
| a job of 10 seconds | 10 | 60 | 0.0032 |
| 60 jobs of 10 seconds, each with its own machine | 600 | 3,600 | 0.1920 |
| the 6 seconds in `pending` | 6 | 0 | 0 |
| our launch, from `running` to the first order, as part of a longer run | 54 | 54 | 0.0029 |

The third row is the surprise. Sixty short jobs cost as much as a machine that runs the whole hour, although they work for only 10 minutes. For such work there are [Functions](../functions/README.md).

The machine is one line of the bill among several. The disk, a public address and data that leaves the region have their own, see [Data Transfer Costs](../../finops/data-transfer-costs/README.md).

Sources: [[4]](#r4)

<a id="pr-11"></a>
## `PR-11` On Demand, Commitment & Spot
<!-- Paying & Placing |  | Three prices for the same machine, and the hours at which each one wins -->
A guest who comes for one night pays the list price. One who books the whole year pays less, also for the nights when the bed is empty. And at midnight the hotel gives its last rooms away cheaply, with one condition: if a full-paying guest arrives, you're out in two minutes.

| | On demand | Commitment for a year | Spot |
|---|---|---|---|
| Price of a REF-VM per hour | $0.192 | $0.138 (set, -28 %) | about $0.079 (-59 %) [[9]](#r9) |
| A month without a break (**calc**) | $140.16 | $100.92 | $57.47 |
| You promise | nothing | to pay for a year | to leave after two minutes' notice [[10]](#r10) |
| Good for | peaks, tests | what runs day and night | work that can start again |

The 59 % are AWS's published average for `m6i.xlarge` in Virginia against on demand, read on December 23, 2026. The same file puts this type into its worst class for interruptions, "more than 20 %" a month. Both change all the time.

![Two lines over the hours of a month. On demand rises from 0 to 140 dollars. The commitment is flat at 101 dollars. They cross at 525.6 hours](./figures/commitment.svg)
*Figure 11: The commitment wins above 72 % of the month. Below, you pay for empty beds. Computed by costs.py.*

By hand: 0.13824 / 0.192 = 0.72, and 0.72 x 730 = 525.6 hours. A machine that runs only from 8 to 20 o'clock has 365 hours and doesn't reach it. [Savings Plans & Reserved Capacity](../../finops/savings-plans-reserved-capacity/README.md) decides this for a whole fleet, and [Spot Instances](../../finops/spot-instances/README.md) shows how to live with two minutes.

Sources: [[9]](#r9)[[10]](#r10)

<a id="pr-12"></a>
## `PR-12` Placement Groups & Dedicated Hosts
<!-- Paying & Placing |  | When to say which building, and what each wish does to the launch -->
Mostly Irma doesn't care which room she gets. Sometimes a group wants to be on one floor, and sometimes a family wants to be spread over several houses.

| Wish | Name at AWS | What you get | What it costs |
|---|---|---|---|
| close together | cluster | less delay, and up to 10 Gbit/s for a single connection instead of 5 [[11]](#r11) | the search for places is harder, launches fail more often |
| far apart | spread | each machine on its own rack, a steel cabinet with its own power and network | at most 7 running ones per zone and group |
| groups apart | partition | up to 7 parts that share no rack | the program has to know the parts |
| the whole building | dedicated host | no other customer, licenses per core | you pay for all slots, used or not |

- **Ask for a cluster in one go.** If you add machines later, or mix types, the free slots nearby may be gone [[12]](#r12).
- **Without any wish nothing is promised.** Two of your machines may share a host. For three copies of a database, take a spread group or three zones.

Sources: [[11]](#r11)[[12]](#r12)

<a id="pr-13"></a>
## `PR-13` Live Migration & Host Retirement
<!-- Paying & Placing |  | What the provider does when a host is sick or needs repair -->
"Please move to another room tonight, this one is being repaired." Hosts break too, and there are two ways to deal with the guests.

**Google moves the machine while it runs.** The memory is copied to a new host while the program works on. In the end the machine is stopped for a moment, the rest is copied, and it goes on there. In 2018 Google reported more than a million such moves a month. The pause was 50 ms in the middle case, and 300 ms or more for one move in a hundred [[13]](#r13). Most machines with a graphics processor can't be moved. They're stopped, with an hour's notice or less [[14]](#r14).

**AWS mostly sends a letter.** If it finds that a host is broken beyond repair, the machine gets a date on which it will be stopped. If its system disk is a network disk, you can stop and start it yourself before that date, and it comes up on another host. Local disks are lost [[15]](#r15).

**What to do today**: make sure that each machine can disappear at any time. If a restart on your own schedule is a problem, the one that comes unannounced will be a bigger one. The mechanism of the move belongs to [Live Migration](../../../operating-systems-virtualization/machine-virtualization/live-migration/README.md).

You now know what to order. But what does a cloud do in those 60 seconds, how can one processor belong to several customers, and what happened on the day when the reception fell ill?

Sources: [[13]](#r13)[[14]](#r14)[[15]](#r15)

# Level 3: Under the hood
One launch on a clock, the bytes of a machine's badge, the moment in which the guest stops and Kofi works, and four real cases.

| For engineers | Value | Origin |
|---|---|---|
| Our machine | `i-0c4e`, private address 10.40.12.7, role `checkout` | set |
| Processor | x86 with two threads per core, 3 GHz | set |
| One VM exit with its work in the hypervisor | 1.5 µs | typ |
| A request to `checkout` | 5 ms of CPU on average, one vCPU 60 % busy | set |
| Linux source code | version 6.18 | |
| Marola at its peak | 31.7 orders per second, 5,000 REF-VM | set |

<a id="sl-14"></a>
## `SL-14` Launch Sequence
<!-- Launch in Detail | In slow motion | What happens in each of the 60 seconds, and who's at work -->
Irma asked at 14:00, had the key at 14:02 and sold the first ticket at 14:20. Here is the same story with `i-0c4e`, one second for every 20 of hers.

![Slow motion in ten steps. The request arrives at second 0, a host is chosen, and the answer goes out at 1. The host has the order at 2, card and disk are connected by 5. At 6 the machine runs and the bill starts. The kernel is up at 15, the script done at 45, the program listens at 51. After two checks the first order arrives at 60](./figures/launch.svg)
*Figure 12: The provider works for 6 seconds. The other 54 are on your side: boot, script, program and checks. Times are set values, added up by launch.py.*

| Second | What happens | Who | Irma's clock |
|---:|---|---|---|
| 0 | the request arrives. Rights and limits are checked, a host with a free slot is chosen | control plane | 14:00, she asks |
| 1 | answer: `i-0c4e`, `pending`, address 10.40.12.7 | control plane | |
| 2 | the host has the order, its card begins to work for this address | host card | |
| 5 | the disk is connected, most of its blocks are still elsewhere | host card | the suitcase is on its way |
| **6** | memory and vCPUs are given, state `running`, **the bill starts** | hypervisor | 14:02, the key |
| 15 | kernel and services are up | guest | 14:05, light and phone |
| 45 | the user data has run: 30 s of downloading and installing | guest | 14:15, her list is done |
| 51 | the program listens | guest | 14:17, the counter is open |
| 55 | first check of the load balancer is good | load balancer | |
| **60** | second check is good, **the first order arrives** | load balancer | 14:20, two tickets |

```text
$ python3 launch.py
seconds   hotel minute  who            what
  0 - 1         0.3     control plane  checks, picks a host, answers 'pending'
  1 - 2         0.7     control plane  sends the order to the host
  2 - 5         1.7     host card      connects network card and disk
  5 - 6         2.0     hypervisor     gives memory and vCPUs, state 'running'
  6 - 15        5.0     guest          boots kernel and services
 15 - 45       15.0     guest          works through the user data
 45 - 51       17.0     guest          starts the checkout program
 51 - 60       20.0     load balancer  two good checks, then the first order
script at boot 60 s, prepared image 32 s
provider 6 s, your side 54 s = 90%
orders that arrive while one machine starts: 1902 or 1014
```

By hand: 1 + 1 + 3 + 1 + 9 + 30 + 6 + 9 = 60. The provider needs 6 of them, so 90 % is yours. The last line of the output is the reason why anybody cares. A new machine helps with the load of a minute later, so 1,902 orders come first.

**Each part can fail, and each failure looks different:**

| Fails at | What you see |
|---|---|
| rights, limits | an error at once: `UnauthorizedOperation`, `VcpuLimitExceeded` [[48]](#r48) |
| search for a host | an error at once: `InsufficientInstanceCapacity`, see [below](#ho-26) |
| card, disk | `pending`, then suddenly `terminated`. The reason stands in the field `StateReason` [[33]](#r33) |
| boot | `running`, but no answer to anything. Only the console output helps |
| user data | `running`, SSH works, the shop doesn't. Look into `/var/log/cloud-init-output.log` |
| checks | everything works, and no order arrives |

- **`running` doesn't mean ready.** It means that the hypervisor has started the first instruction. A program that waits for `running` and then connects fails for 9 seconds or longer.
- **The address is a fiction that the card keeps up.** 10.40.12.7 exists only in Marola's own network, and hundreds of customers may use the same one. The card packs each packet into another one for the real host. How the hosts find each other is the subject of [Virtual Private Cloud (VPC)](../../cloud-networking/virtual-private-cloud/README.md).

Sources: [[33]](#r33)[[48]](#r48)

<a id="sl-15"></a>
## `SL-15` Boot Time by Image
<!-- Launch in Detail |  | What somebody measured, and why two images of one system differ by 50 seconds -->
How long does the light in the room take? In August 2021 Colin Percival, who maintains FreeBSD for EC2, measured it. He launched each image ten times on a `c5.xlarge`, dropped the first and took the median [[16]](#r16).

![Bars of seconds from running to an open SSH port. Clear Linux 1.23, Debian 10.35, Amazon Linux 2 11.09, Ubuntu 20.04 12.04, one Red Hat 8 image 15.27, FreeBSD 13.0 24.13, SUSE 15 24.89, another Red Hat 8 image 65.74](./figures/boots.svg)
*Figure 13: The same type of machine every time. What differs is only the disk. Source: Percival's table [[16]](#r16), eight of its 18 images.*

- **The provider's part was the same for all**: about 1.5 s for the answer and 6.9 s more until `running`, so 8.4 s. Our 6 s are on the friendly side.
- **The boot took from 1.2 to 65.7 s.** The two Red Hat images are the same system. In the slow one, 52 of the seconds passed between the network being up and SSH answering. It was a bug in the image. Red Hat's update of August 25 fixed it, and that's the bar with 15.27 s.
- **The numbers are five years old** and stand here for the spread and not for today's systems. Measure your own image: `systemd-analyze blame` lists the services by time, `cloud-init analyze show` does the same for the steps of `cloud-init`.

`cloud-init` has four stages after it has found out on which cloud it is: **Local** gets the network settings, **Network** and **Config** run its modules, and **Final** runs your script [[20]](#r20). So the user data comes last. If it installs a security agent that everything else needs, everything else waits.

Sources: [[16]](#r16)[[20]](#r20)

<a id="sl-16"></a>
## `SL-16` RunInstances on the Wire
<!-- Launch in Detail |  | The order as text, the answer as text, and what's not in it -->
The command from Level 2 becomes one HTTPS request. Its body is a form like that of a website, here with line breaks for reading:

```http
POST / HTTP/1.1
Host: ec2.us-east-1.amazonaws.com
Content-Type: application/x-www-form-urlencoded; charset=utf-8
Authorization: AWS4-HMAC-SHA256 Credential=.../us-east-1/ec2/aws4_request, ...

Action=RunInstances&Version=2016-11-15
&InstanceType=m6i.xlarge&ImageId=ami-0a1b2c3d4e5f60718&MinCount=1&MaxCount=1
&SubnetId=subnet-0c40a12&SecurityGroupId.1=sg-checkout
&IamInstanceProfile.Name=checkout&MetadataOptions.HttpTokens=required
&ClientToken=order-7731-checkout&UserData=IyEvYmluL2Jhc2gKZG5m...
```

`UserData` is Irma's list in Base64, a way to write any bytes with 64 harmless characters. The script of the example, three commands and the first line, gives:

```text
$ python3 launch.py request
UserData=IyEvYmluL2Jhc2gKZG5mIGluc3RhbGwgLXkgamF2YS0yMS1hbWF6b24tY29ycmV0...
142 bytes, 192 as Base64, limit 16384 before Base64
```

The answer is XML. This is AWS's own sample from the documentation, shortened [[2]](#r2):

```xml
<RunInstancesResponse xmlns="http://ec2.amazonaws.com/doc/2016-11-15/">
  <requestId>d61f4ee4-1e53-4bf8-9cf2-08c5e2f03da4</requestId>
  <instancesSet><item>
    <instanceId>i-05e4d39f17ac88e74</instanceId>
    <instanceState><code>0</code><name>pending</name></instanceState>
    <hypervisor>xen</hypervisor>
    <networkInterfaceSet><item>
      <macAddress>0e:2d:76:a2:bf:d3</macAddress>
      <privateIpAddress>172.31.63.109</privateIpAddress>
```

- **The address is known before the machine exists.** It belongs to the network card, and that one is an entry in a database long before a host is told.
- **`hypervisor` says `xen` also on machines that have none.** AWS's documentation states that the value is used for Xen and for its successor Nitro [[17]](#r17). A field that many programs read can't be changed any more.
- **What's missing is the host.** Neither here nor later does the control plane tell you on which one you are.
- **`MinCount` and `MaxCount` decide about halves.** With 10 and 10 you get ten machines or an error. With 1 and 10 you get what's there.

Sources: [[2]](#r2)[[17]](#r17)

<a id="sl-17"></a>
## `SL-17` Metadata Requests (IMDSv2)
<!-- Launch in Detail |  | How a machine reads the sheet on its table, and why it has to ask twice -->
The sheet on Irma's table lies at one address, the same in every machine of every large cloud: `169.254.169.254`. Google and Microsoft write that neither the question nor the answer leaves the host [[53]](#r53)[[54]](#r54). Amazon says that the address is valid only from the machine itself [[21]](#r21). Each machine gets its own sheet there and no other.

First the machine asks for a token, with the method PUT. Then it shows the token with each question [[18]](#r18):

```http
PUT /latest/api/token HTTP/1.1
Host: 169.254.169.254
X-aws-ec2-metadata-token-ttl-seconds: 21600

HTTP/1.1 200 OK
X-aws-ec2-metadata-token-ttl-seconds: 21600

AQAEAK...==
```
```http
GET /latest/meta-data/iam/security-credentials/checkout HTTP/1.1
Host: 169.254.169.254
X-aws-ec2-metadata-token: AQAEAK...==

HTTP/1.1 200 OK

{ "Code": "Success", "Type": "AWS-HMAC",
  "AccessKeyId": "ASIA...", "SecretAccessKey": "...", "Token": "...",
  "Expiration": "2026-12-23T20:12:44Z" }
```

The second answer is the badge [[51]](#r51). Whoever has these three strings is `checkout`, from any computer in the world, until they expire. Tokens and keys are shortened here.

In the first version, one GET without a token was enough. That's dangerous, because many websites fetch an address for their visitors: a preview of a link, a picture for the profile. If the visitor gives `http://169.254.169.254/...`, the server asks its own table and shows the stranger the badge. This trick is called [Server-Side Request Forgery (SSRF)](../../../security/web-vulnerabilities/server-side-request-forgery/README.md).

```mermaid
sequenceDiagram
    participant S as Stranger
    participant W as Web server<br/>in the machine
    participant M as Metadata<br/>169.254.169.254
    S->>W: show me the picture at<br/>169.254.169.254/...
    W->>M: version 1: GET
    M-->>W: the badge
    W-->>S: the badge
    S->>W: the same again
    W->>M: version 2 required:<br/>GET without a token
    M-->>W: 401 Unauthorized
    W-->>S: an error
```
*Figure 14: The trick works because the server does something for a stranger. Version 2 asks for something that such a server can hardly be talked into: a PUT, and a header of its own.*

There are three fences in version 2 [[19]](#r19):

1. **PUT and a header.** Most tricked servers can only send a GET, and can't add headers.
2. **No `X-Forwarded-For`.** A request with this header came through a proxy, and gets no token.
3. **The answer with the token lives for one hop.** Its packet has a TTL of 1, a counter that every router lowers by one. At zero the packet is thrown away, so the token can't get further than the machine.

**Version 1 isn't gone.** AWS's guide says that by default a machine answers both [[18]](#r18). Then a plain GET still gets the badge, and none of the three fences helps. Only `HttpTokens=required` closes the old door. You set it for a machine, for an image, or as the default for all new machines of your account in a region. That default doesn't change the machines that already run [[46]](#r46).

Some of it comes by itself. Amazon Linux 2023 demands version 2, and AWS announced the same for all types that come out from the middle of 2024 [[45]](#r45). `m6i` is older. So a script that starts one from an old image still opens the old door, unless the script or the account says `required`.

The third fence has a well-known side effect. A container with a network of its own is one hop further, gets no answer, and its program "can't find credentials". AWS allows you to raise the limit to 2 [[18]](#r18), and images that are marked for version 2 start with 2 [[46]](#r46).

**A limit that nobody expects**: metadata, name lookups and the clock share 1,024 packets a second [[21]](#r21). A program that looks up names without a cache can make its own badge unreadable.

Sources: [[18]](#r18)[[19]](#r19)[[21]](#r21)[[45]](#r45)[[46]](#r46)[[51]](#r51)

<a id="sl-18"></a>
## `SL-18` Cloned Image Identity
<!-- Launch in Detail |  | What goes wrong when a thousand machines wake up identical -->
If the hotel copies a furnished room a thousand times, with the same key in the drawer, one guest's key opens all safes. An image is such a copy, so everything secret or unique in it exists a thousand times.

| In the image | What happens in the copies | Cure |
|---|---|---|
| SSH host keys | whoever owns one machine can pretend to be any other | delete before saving, `cloud-init` makes new ones |
| `/etc/machine-id` | logs and addresses of different machines get mixed up | empty the file before saving |
| a saved state of the random generator | the first "random" numbers can be the same | below |
| your own keys, `~/.aws`, shell history | everybody who may use the image has them | a build that starts from a clean image |

`cloud-init` notices that it's in a copy because the metadata shows another instance name than the one it saved. That's why your user data runs once per machine and not at each boot.

**The random generator** is the hardest one, because a machine that's restored from a saved memory never boots and never notices. Linux has had an answer since version 5.18 [[47]](#r47). The hypervisor offers a 16-byte number that changes with each copy. The driver compares it with the last one, and if it's different, it stirs it into the generator [[22]](#r22):

```c
if (!memcmp(old_id, state->this_id, sizeof(old_id)))
        return;
add_vmfork_randomness(state->this_id, sizeof(state->this_id));
```

Between the copy and this call there's a short time in which two machines are the same. A program that keeps keys or counters in its own memory has to take care of itself.

Sources: [[22]](#r22)[[47]](#r47)

<a id="sl-19"></a>
## `SL-19` Snapshot Lazy Loading
<!-- Launch in Detail |  | Why a new disk is slow the first time -->
The porter brings Irma's suitcase in a minute, but it turns out to be nearly empty. Each thing she reaches for has to be fetched from the depot first.

A disk that's made from an image or a snapshot is usable at once. Its blocks are still in the object store and are copied in the background. If the machine reads a block that isn't there yet, it waits for it. AWS says it plainly: the full speed is there only when all blocks have arrived, and the time that takes varies [[23]](#r23).

How long at a promised rate? AWS sells rates between 100 and 300 MiB/s. For a system disk with 8 GiB of data (**calc**):

- 8 x 1,024 MiB / 300 MiB/s = 27 s
- 8 x 1,024 MiB / 100 MiB/s = 82 s

Both are longer than our boot of 9 s, so the boot reads from a disk that isn't there yet. It works because a boot needs only a small part of the data.

- **It hits the database that was restored from a snapshot.** It starts in seconds and is slow for hours, exactly when everybody waits for it. Read the whole disk once before you let customers in, or pay for the rate.
- **It hides in tests.** The second start of the same machine is fast, so nobody finds the slow first one.

Sources: [[23]](#r23)

<a id="vm-20"></a>
## `VM-20` VM Exit Cost
<!-- CPU of the Guest | Slices of a processor | When the guest stops, who works then, and what 100,000 exits a second take -->
Irma does most things herself. But only Kofi may open the technical room. Whenever she needs something from there, she stops, he does it, and she goes on. In a computer this moment is called a **VM exit**.

A program inside a virtual machine isn't translated or watched. Its instructions run directly on the real core, at full speed. The processor itself knows a list of things that a guest may not do. When one of them comes up, it saves the state of the guest, loads that of the hypervisor and jumps into it.

![The guest runs at full speed until 400 ns. The exit takes 150 ns, the hypervisor reads the reason and acts for 1,200 ns, the entry takes 150 ns, then the guest goes on](./figures/exit.svg)
*Figure 15: The guest loses 1,500 ns and doesn't notice. For its program one instruction was very slow. Typical orders of magnitude for a simple exit.*

The switch alone took 3,963 cycles on the processors of 2005 and 784 on those of 2011, measured by engineers of VMware [[24]](#r24). At 3 GHz 784 cycles are 0.26 µs. The rest is software: finding out why, doing it, checking for waiting work.

A hypervisor can be a part of a normal operating system or a small system of its own that does nothing else. KVM is the first kind: it makes Linux a hypervisor. AWS's Nitro hypervisor is a small one that leaves network and disks to the cards [[26]](#r26). The loop below is what Kofi does all day. It's the core of KVM, shortened from `arch/x86/kvm/x86.c` [[25]](#r25):

```c
static int vcpu_run(struct kvm_vcpu *vcpu)
{
        for (;;) {
                if (kvm_vcpu_running(vcpu))
                        r = vcpu_enter_guest(vcpu);   /* back after the next exit */
                else
                        r = vcpu_block(vcpu);         /* the guest has nothing to do */
                if (r <= 0)
                        break;                        /* a program outside must help */
                ...
                if (__xfer_to_guest_mode_work_pending())
                        r = kvm_xfer_to_guest_mode_handle_work(vcpu);
        }
}
```

| Exits per second on one vCPU | Lost time (**calc**, 1.5 µs each) |
|---:|---:|
| 1,000 | 0.15 % |
| 10,000 | 1.5 % |
| 100,000 | 15 % |

So the art is to have few of them:

- **Memory** needs none in normal work. The processor translates addresses in two steps by itself, see [Nested Page Tables](../../../operating-systems-virtualization/machine-virtualization/nested-page-tables/README.md).
- **Network and disk** used to be the main cause. In a modern host the card shows each guest a small card of its own, so data moves between guest and card without the hypervisor [[26]](#r26). [Virtualization Offload (Nitro)](../../cloud-internals/virtualization-offload/README.md) is about that.
- **What's left** are mostly timers, wake-up calls between vCPUs, and a guest that has nothing to do and gives its core back.

![An IBM System/360 Model 40 on display, with a Japanese sign in front. On the right the panel with rows of lamps and switches. On the left two tall frames swing out like doors, covered with thousands of thin yellow wires](./figures/system-360-40.jpg)
*Figure 16: An IBM System/360 Model 40, opened. On a rebuilt machine of this model, IBM's people in Cambridge ran CP-40 in the 1960s. It divided the machine into 14 virtual ones. Look at the wired frames on the left: the processor was made of such parts, and one for translating addresses had to be added to it. Photo: Myra Siason, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0), [source](https://commons.wikimedia.org/wiki/File:IBM_System_360_Model_40_with_open_gates.jpg). Scaled down.*

The idea is older than the internet. CP-40 gave each of its 14 machines 256 KB of memory, and the people who wrote it already separated the guests in much the same way as today [[27]](#r27).

Sources: [[24]](#r24)[[25]](#r25)[[26]](#r26)[[27]](#r27)

<a id="vm-21"></a>
## `VM-21` vCPUs & Hardware Threads
<!-- CPU of the Guest |  | Why four vCPUs are two cores on one machine and four on another -->
A room for four can have four beds or two double beds. Both sleep four people, and not equally well.

A modern x86 core can hold two programs at once and switches between them whenever one waits for memory. Each of the two sides is a **thread**, and a cloud sells each thread as a vCPU. So `m6i.xlarge` has 4 vCPUs on 2 cores [[6]](#r6). On AWS's Arm processors, a vCPU is a whole core.

| | `m6i.xlarge` | `m7g.xlarge` |
|---|---:|---:|
| vCPUs | 4 | 4 |
| Cores | 2 | 4 |
| $ per hour and core (**calc**) | 0.096 | 0.041 |

- **The second thread doesn't double anything.** How much it adds depends on the program: a lot if it waits for memory, hardly anything if it computes all the time.
- **"50 % CPU" on x86 is more than half.** If each core has one busy thread, the system shows 50 %, and the other half of the display holds much less than the first. A load test that ends at 50 % tells you too little.
- **Nobody else is on your core.** AWS states that customers never share a core at the same time, and that small machines get whole pairs of threads [[28]](#r28). That's a question of safety: two threads of one core can spy on each other through the time that things take.

Sources: [[6]](#r6)[[28]](#r28)

<a id="vm-22"></a>
## `VM-22` Steal Time
<!-- CPU of the Guest |  | How a guest finds out that it wanted to run and wasn't allowed to -->
Irma couldn't see Viktor's bath. A guest can't see its neighbor either, but it can ask Kofi: "How long did I have to wait?" The answer is called **steal time**.

At boot the guest gives the hypervisor an address in its own memory, one per vCPU. The hypervisor writes there how many nanoseconds the vCPU was ready and didn't get a core. The page has 64 bytes [[29]](#r29):

![The first 32 of the 64 bytes. Steal in nanoseconds takes bytes 0 to 7, version 8 to 11, flags 12 to 15, preempted is byte 16, the rest is empty](./figures/steal.svg)
*Figure 17: One counter, one version number, one flag. The other bytes are padding, so that the page fills one cache line.*

```text
$ python3 steal.py
0000  00 f2 05 2a 01 00 00 00 2a 00 00 00 00 00 00 00
0010  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
version 42: 5000000000 ns   version 43: None
cpu 81000 0 9000 200000 400 0 600 500
cpu 81550 0 9040 200250 400 0 610 650
user, nice, system, idle, iowait, irq, softirq, steal: [550, 0, 40, 250, 0, 0, 10, 150]
steal 150 of 1000 ticks = 15%
```

Read the bytes: `00 f2 05 2a 01` is the number 0x012a05f200 with the lowest byte first, so 5,000,000,000 ns = 5 s. `2a` is version 42.

**Why a version?** The guest could read while the hypervisor writes. So the hypervisor makes the number odd, writes, and makes it even again. The guest reads version, value, version. If the two differ, or the version is odd, it tries again [[30]](#r30). That's why the output shows `None` for 43.

Linux adds this time up as the eighth number of the `cpu` lines in `/proc/stat`, and `top` shows it as `st`. The output has two such lines, 1,000 ticks apart, and 150 of them are steal: 15 %.

- **Steal counts only while you want to run.** A guest that sleeps loses nothing. So 15 % steal at 60 % work means that others took a fifth of the core: 0.15 / (0.60 + 0.15) = 0.20.
- **At AWS, steal is nearly always your own doing.** The `m`, `c` and `r` types have their cores for themselves [[28]](#r28). Steal shows up on `t` types, above all when the credits are gone and the machine is held back.
- **No steal doesn't mean no neighbor.** The counter knows nothing about the shared cache, the shared memory bus or the network.

Sources: [[28]](#r28)[[29]](#r29)[[30]](#r30)

<a id="vm-23"></a>
## `VM-23` Latency Beside a Noisy Neighbor
<!-- CPU of the Guest |  | Why losing a fifth of a core doubles the time of a request -->
Viktor took part of the hot water, and the shower took twice as long. That sounds like half of the water. In a computer a fifth is enough.

The reason is the line. `checkout` needs 5 ms of CPU for a request, and its vCPU is 60 % busy. So a new request often finds others before it. If somebody takes 20 % of the core, 80 % are left, and 60 % of work fills them much more.

![A curve of mean request time over the share of the core that others take. It starts at 12.5 ms, passes 25 ms at 20 %, 50 ms at 30 % and 100 ms at 35 %. Simulated points lie on it](./figures/neighbor.svg)
*Figure 18: What counts is the free part of the core, and not the lost part. Line and points computed by neighbor.py.*

The curve is a well-known formula for one line at one server, when requests come at random: time = 5 ms / (free part of the core). By hand:

- no neighbor: 5 / (1 - 0.6) = 12.5 ms
- 20 % taken: 5 / (1 - 0.2 - 0.6) = 5 / 0.2 = 25 ms
- 35 % taken: 5 / 0.05 = 100 ms
- 40 % taken: nothing is free, and the line grows without end

```text
$ python3 neighbor.py
taken   steal shown   formula ms   simulated ms   p99 ms   one piece of 40 ms in 200 ms
   0%         0.0%         12.5          12.4          57
   5%         3.2%         14.3          14.2          66
  10%         6.7%         16.7          16.6          77
  15%        10.6%         20.0          20.0          93
  20%        15.0%         25.0          25.1         118   31.3
  25%        20.0%         33.3          33.6         157
  30%        25.7%         50.0          50.4         233
  35%        32.3%        100.0          99.8         439
```

- **`steal shown`** is what `top` in the guest would say. 15 % steal is a doubled response time here, so an alarm at 20 % comes late.
- **The size of the pieces counts as well.** In the last column the same 20 % are taken in one piece of 40 ms, five times a second. The mean rises from 25 to 31.3 ms, because everybody who arrives in the gap waits for its end.
- **The cure is room.** At 30 % load instead of 60 %, a loss of 20 % costs 10 instead of 7.1 ms: 5 / (1 - 0.2 - 0.3) and 5 / (1 - 0.3). Hardly anybody would notice.

What a system with many customers can do against such neighbors belongs to [Noisy Neighbors](../../../system-design/multi-tenancy/noisy-neighbors/README.md). The sum above holds for one vCPU. With four that share one line, the curve stays flat longer and then rises more steeply.

<a id="vm-24"></a>
## `VM-24` CPU & Memory Overcommit
<!-- CPU of the Guest |  | Why a cloud sells some cores twice, and memory only with great care -->
A hotel with 48 rooms can have 10 showers, because nobody showers all day. It can't have 40 beds, because at night everybody sleeps.

Selling more than there is has a name: **overcommit**. Processor time is like the shower. If too many want it, all get slower. Memory is like the bed. If it's full, somebody has to get out: the hypervisor moves pages to a disk, and an access that took 100 ns takes 100,000.

| Offer | Processor | Memory |
|---|---|---|
| AWS `m`, `c`, `r` and other fixed types | reserved for you | reserved for you |
| AWS `t` types | can be overcommitted | can be overcommitted |
| Google, on a host that you rent alone | you choose, up to 2 vCPUs per real thread [[31]](#r31) | not part of that setting |

The first two rows are from AWS's own paper about Nitro [[28]](#r28). "Memory is never oversold in a cloud" is therefore wrong for the `t` types, although AWS doesn't say how often it happens.

**How much is too much?** Google gives a rule for its customers who overcommit a host themselves: a vCPU shouldn't wait more than 20 ms in each second [[31]](#r31). That's 2 %. In the table above, a loss of 5 % already costs 14 % of the response time (14.3 against 12.5 ms).

Sources: [[28]](#r28)[[31]](#r31)

<a id="ho-25"></a>
## `HO-25` Placement as Bin Packing
<!-- Hosts & Capacity | Finding a place | Why a hotel with 30 % free rooms has no place for a large family -->
A family of 24 wants to live in one house. The hotel has 60 houses with 48 rooms each, and 30 % of all rooms are free. That's 864 rooms. Is there a place?

It depends on how Pilar gave out the rooms before. If she always chose the emptiest house, every house is about 70 % full and has 14 free rooms. Nobody has 24. If she filled one house after the other, some are still nearly empty.

![Two lines over the slots in use. If the emptiest host is chosen, all hosts have room for 24 slots up to 40 %, 68 % of them at half full, and none from 60 % on. If the fullest is chosen, the share falls slowly from 70 % to 8 %, and is 28 % at 70 % use](./figures/packing.svg)
*Figure 19: Spreading looks fair and destroys the large places. Computed by packing.py: 60 hosts, small machines of 1 to 8 slots come and go.*

```text
$ python3 packing.py
slots used   emptiest first   fullest first
      30 %           100%             70%
      40 %           100%             58%
      50 %            68%             48%
      60 %             0%             38%
      70 %             0%             28%
      80 %             0%             18%
      85 %             0%             13%
      90 %             0%              8%
```

By hand for the first rule: at 70 % each host has 48 x 0.3 = 14.4 free slots, less than 24. The limit is 1 - 24 / 48 = 50 %, and there the column falls. In the second column, 28 % of 60 hosts are 17. Even at 90 % five hosts have the place.

- **This problem has no quick perfect answer.** Finding the best packing is a famous hard problem, and here nobody even knows who leaves when. So real systems use simple rules, one after the other.
- **Microsoft has published how Azure does it.** Its service Protean first removes the hosts that can't work, then sorts the rest by rules, of which "the fullest that fits" is an important one. It takes about 20 ms per machine and up to 2,000 requests a second in one zone. One percent less waste is worth about $100 million a year to Azure [[32]](#r32).
- **The second rule has its price.** Full hosts mean many of your machines under one roof. That's why you say it if you want them apart ([Placement Groups](#pr-12)).
- **Most machines are small and short-lived**: in the two zones of the study, 87 and 90 % had at most 4 cores, and most lived for minutes [[32]](#r32).

Sources: [[32]](#r32)

<a id="ho-26"></a>
## `HO-26` Insufficient Capacity Errors
<!-- Hosts & Capacity |  | Why a launch fails while your limit is fine, and why recovery plans die of it -->
"I'm sorry, we're full." A higher limit doesn't help against this sentence.

```text
An error occurred (InsufficientInstanceCapacity) when calling the RunInstances
operation (reached max retries: 4). We currently do not have sufficient capacity
in the Availability Zone you requested.
```

That's how AWS quotes it in its help [[49]](#r49). The bracket means that the command line tool had already tried again four times by itself.

There are two numbers, and people mix them up. The **quota** is how much you're allowed to have. The **capacity** is what stands in the hall. The provider raises the first on request, and doesn't tell you the second.

What helps, in the order of what it costs:

1. **Be flexible.** Allow five types instead of one, and all zones. For most programs `m6i`, `m7i`, `m6a` and `m5` are the same.
2. **Ask for less at once**, and again after a few minutes. AWS recommends 15 requests for one machine instead of one request for 15 [[33]](#r33).
3. **Reserve.** A capacity reservation holds the slots for you. It costs the list price by the second from the moment it stands, whether you use it or not. A machine that runs in it isn't paid for twice [[50]](#r50).
4. **Have the machines running.** That's the only one that also works when the control plane is ill.

**The plan that fails first** is "if a zone goes down, we start new machines in the others". Marola has 5,000 machines at its peak, so a third is 1,667. It would ask for them in the same minute as every other customer of the lost zone, and through the same control plane. Whoever has the spare third running needs nobody. This is called [Static Stability](../../../reliability-performance/resilience-patterns/static-stability/README.md), and [Regions & Availability Zones](../../cloud-models/regions-availability-zones/README.md) computes its price for Marola.

Sources: [[33]](#r33)[[49]](#r49)[[50]](#r50)

<a id="ho-27"></a>
## `HO-27` Baseline & Burst Bandwidth
<!-- Hosts & Capacity |  | Why a benchmark of five minutes lies about the network -->
The tap runs strongly for the first minutes, and then Kofi turns it down to what you've paid for.

"Up to 12.5 Gbit/s" stands in the description of `m6i.xlarge`. The table with the small print says 1.562 / 12.5: the first is what it always gets, the second is for a while [[6]](#r6). Between them is a bucket. It fills while you send less than the baseline, and empties while you send more. AWS says that a burst lasts between 5 and 60 minutes, and that it isn't promised even with a full bucket [[11]](#r11).

By hand: a nightly copy of 2 TB is 16,000 Gbit. A test of five minutes shows 12.5 Gbit/s, and somebody plans with it.

| | Sum | Time |
|---|---|---:|
| the plan | 16,000 / 12.5 = 1,280 s | 21 min |
| what happens if the burst lasts 5 minutes | 300 x 12.5 = 3,750 Gbit, then 12,250 / 1.562 = 7,843 s, in all 8,143 s | 2 h 16 min |
| with an empty bucket, right after another copy | 16,000 / 1.562 = 10,243 s | 2 h 51 min |

And that's with many connections side by side. A single one gets at most 5 Gbit/s between machines that aren't in one cluster group [[11]](#r11). Large types can reach 25 with a function called ENA Express, `m6i` from the size `8xlarge` on [[52]](#r52).

**What researchers measured** on a `c5.xlarge` in 2018 and 2019: about 10 Gbit/s for ten minutes, then 1 Gbit/s, and the delay of packets rose by a factor of a hundred. Afterwards the bucket filled by about 1 Gbit each second [[34]](#r34). So it held about (10 - 1) x 600 = 5,400 Gbit, and needs 5,400 s = 90 minutes of rest to be full again (**calc**). The paper itself only speaks of "several minutes", which doesn't fit its own rate. Whoever starts the second test right after the first measures another machine.

**How to see it**: the network driver counts the packets that were held back. `ethtool -S ens5 | grep allowance_exceeded` shows it, and every number above zero is an answer [[35]](#r35).

Sources: [[6]](#r6)[[11]](#r11)[[34]](#r34)[[35]](#r35)[[52]](#r52)

<a id="ho-28"></a>
## `HO-28` Variation Between Instances
<!-- Hosts & Capacity |  | Why two machines with one name aren't equal, and how to test for it -->
Two rooms of the same class have different windows. Two machines of the same type may even have different processors.

Google writes it down. An `n2` with less than 96 vCPUs runs on Intel's Cascade Lake or on its successor Ice Lake. An `e2` runs on one of several processors, from Intel's Broadwell to AMD's Milan [[36]](#r36). If you don't say anything, you get what's there.

- **Say it where you can.** Google has a "minimum CPU platform" for many types. At AWS the name fixes the processor for most types of today.
- **Look what you got**: `lscpu` prints the model.
- **Test ten and not one.** Launch ten machines, run the same minute of work on each, and look at the slowest. With 10 s of boot that's 700 s in all, and 700 / 3,600 x $0.192 = $0.037. If the slowest is far behind, terminate it, and write into your report that you've measured ten.
- **Never compare two versions of your program on two machines.** Run both on the same one, alternating.

Sources: [[36]](#r36)

<a id="rc-29"></a>
## `RC-29` AWS Virginia, October 20, 2025
<!-- Real Cases | Four bad days | Why launching stayed broken for 11 hours after the cause was gone -->
**What people saw.** From 23:48 on October 19, programs in AWS's region in Virginia couldn't reach the database service DynamoDB. The cause was repaired at 2:25, and by 2:40 everybody reached it again. But until 13:50 new machines couldn't be started normally. Machines that ran before were healthy the whole time [[37]](#r37).

![Six rows from 23:48 to 15:00. DynamoDB is back at 2:25. The leases on the hosts run out, then their queue collapses, and they are renewed at 5:28. The network of new machines has a backlog until 10:36. Some load balancers drop healthy servers from 5:30 to 9:36, and their automatic failover is off until 14:09. Launching fails until 5:28 and is throttled until 13:50. Running machines are healthy the whole time](./figures/october.svg)
*Figure 20: The cause ended at 2:25. Launching was normal again at 13:50, and at 14:09 the last emergency measure was taken back. Times are Pacific, from AWS's report.*

**What happened inside.** AWS has a service that looks after all hosts. It holds a **lease** for each of them, a kind of contract with an end. Every few minutes it must check in with the host and renew it. A host without a lease keeps its guests, but gets no new ones.

1. **23:48.** The check needs DynamoDB, and DynamoDB can't be reached. One lease after the other runs out.
2. **2:25.** DynamoDB is back. Now the service wants to renew the leases of all hosts at once. That takes so long that the first attempts time out before they're finished. They're put into the queue again. AWS calls it a congestive collapse: everybody works, and nothing gets done.
3. **Meanwhile** customers who want a new machine hear "insufficient capacity" or "request limit exceeded". Hosts with free slots stand there. They have no lease, so they don't count.
4. **4:14.** There was no written procedure for this state. The engineers slow down the incoming work and restart the service in parts, which clears the queues. At 5:28 all hosts have a lease.
5. **From 5:28** some launches succeed again. But the service that spreads network settings has hours of work to catch up on, and from 6:21 many new machines wait long for their network. That's normal at 10:36.
6. **From 5:30** some load balancers have trouble with their health checks. The system behind them takes new machines into service whose network isn't ready, so checks fail although the servers are fine. The servers are taken out, and visitors get connection errors. At 9:36 the engineers switch off the automatic failover. What's healthy comes back, and the errors end. At 14:09 they switch it on again.
7. **13:50.** The last brakes on launching are off.

The report isn't quite at one with itself. Its summary says that launches failed until 10:36, and that load balancers had errors until 14:09. Its details say that some launches succeeded from 5:28, and that switching off the failover at 9:36 ended the errors. The figure follows the details.

**The arithmetic of the collapse**, with invented numbers, since AWS doesn't give any: 60,000 hosts, 100 renewals a second and a time limit of 300 s. All together need 60,000 / 100 = 600 s. After 300 s 30,000 are done, and the 30,000 that still wait have all timed out and been sent again. The service doesn't know that. It spends the next 300 s on requests that nobody waits for. When it gets to the new ones, they're 300 s old as well. From then on it's always busy, and nothing succeeds. Without the dead requests, all would be done at 600 s. [Build your own](#by-36) has this as a program.

**What was changed.** AWS announced a test that rehearses exactly this recovery, and a brake for the network service that looks at the length of its queue. For load balancers it announced a limit on how much one of them may take out at once [[37]](#r37).

**What Marola learns**: at night it has 1,500 machines, in the afternoon 5,000. On that day it would have needed 3,500 launches in the morning, and got few of them. A shop that has the machines running doesn't need the launches. That alone wasn't enough on that day: whoever stood behind one of the sick load balancers, or needed DynamoDB before 2:40, had failures with healthy machines.

In the hotel: the head office calls every house each few minutes, "are you still there?" The phone was dead for two and a half hours. When it worked again, all houses called at once, nobody got through, and every house counted as closed, with its guests asleep and its rooms free.

The database's side of that night belongs to [AWS DynamoDB Outage](../../../reliability-performance/outage-case-studies/aws-dynamodb-outage/README.md).

Sources: [[37]](#r37)

<a id="rc-30"></a>
## `RC-30` Azure Leap Day, February 29, 2012
<!-- Real Cases |  | How a wrong date made healthy servers look broken, one after the other -->
**What people saw.** On February 28 at 16:00 in Seattle it was midnight in Greenwich, and February 29 began. From that minute new machines in Microsoft's cloud didn't start. In the evening Microsoft switched off all functions for starting and changing machines, worldwide. It had never done that before [[38]](#r38).

**What happened inside.** A small program in each machine, the guest agent, makes a certificate at its first start and shows it to its host. The certificate is valid for a year. The code took today's date and added one to the year. So it asked for a certificate until February 29, 2013, a day that doesn't exist. Making it failed, and the agent stopped.

![Four rows from 16:00 to 19:00. A new machine tries three times for 25 minutes each until 17:15. Its server is fine until then and is marked as broken afterwards. Engineers look for the bug from 17:15 to 18:38. Management functions are on until 18:55](./figures/leap-day.svg)
*Figure 21: Three tries of 25 minutes, then a healthy server counts as broken. Times are Pacific, from Microsoft's report.*

The host waited 25 minutes for the agent, restarted the machine and waited again. After the third time it drew a conclusion: a fresh machine that doesn't answer three times must stand on broken hardware. 3 x 25 = 75 minutes, and at 17:15 the first servers were marked as broken.

Then the self-healing made it worse. The machines of a "broken" server were moved to healthy ones. There they started fresh, made a certificate, failed, and marked the next server. What stopped the avalanche was a limit: when too many servers of a group are broken, the system stops healing and calls a human.

**The second mistake came from haste.** The bug was found at 18:38, and most groups were repaired by the next morning. For seven groups the engineers sent the repair to all servers at the same time. The package contained a network part that didn't fit. At 2:47 every machine in these groups lost its network, also those that had been healthy [[38]](#r38).

**What was changed.** Microsoft announced better tests for mistakes with dates and times, and tools that search the code for them. An agent that can't start should say so at once, instead of staying silent for 75 minutes. All customers of the affected services got 33 % of the month back.

**The rule behind it**: a check that says "broken" needs a second possible answer, "it's me". When many healthy things fail at once in the same way, the cause is what they share. And a repair goes out in steps, above all when everybody is in a hurry.

In the hotel: every new guest gets stuck at the door because of a misprint on the form. After the third one the porter closes the house as unfit to live in, and sends the guests to the next house, with the same form.

Sources: [[38]](#r38)

<a id="rc-31"></a>
## `RC-31` Capital One, 2019
<!-- Real Cases |  | How one stolen badge led to the data of 106 million people -->
**What people saw.** On July 17, 2019, the bank Capital One got an email: some of its data seemed to be on GitHub, a site where programmers share code. The bank found that an intruder had copied the applications of about 100 million people in the United States and 6 million in Canada [[39]](#r39).

**What happened inside**, as the FBI's complaint tells it. The file on GitHub, from April 21, held the address of a server, three commands and a list of more than 700 folders [[44]](#r44):

| Command | What it did | What let it pass |
|---:|---|---|
| 1 | got the keys of a role with a name ending in `WAF-Role` | a firewall that was set up wrongly. Commands from outside reached the server, and it carried them out |
| 2 | listed the names of the bank's folders | the role was allowed to |
| 3 | copied from those that the role could read, among them applications for credit cards | the role was allowed to |

**What isn't public.** The complaint doesn't say how the first command got the keys. AWS wrote to a US senator that it believes in a forged request [[40]](#r40), like the one in [Metadata Requests](#sl-17). It fits, because the badge of a machine lies exactly there, and under version 1 one GET was enough. But AWS added that this wasn't the main cause. It named the firewall, and rights that were "likely broader than intended". How many of the 700 folders the role could read isn't public either.

**The two causes** are the door and the badge. The door was a mistake in one setting. The badge was a decision: the role could list the bank's folders and read some of them. In its normal work it never lists folders, the bank told the investigators [[44]](#r44). Without that right the second command would have failed, and the third would have had no list of names to work with.

**What came after.** AWS brought out version 2 of the metadata service in November 2019 [[45]](#r45), and explained in detail which tricks it stops [[19]](#r19). A supervisor of the US banks fined Capital One $80 million in 2020, because it hadn't assessed the risks well enough before it moved to the cloud, and hadn't corrected that in time [[41]](#r41). The intruder was convicted in 2022. They had taken data of more than 30 organizations, and had used some of the stolen access to compute digital money on new servers [[42]](#r42).

In the hotel: a stranger calls room 204 and asks nicely what's written on the sheet on the table. The badge on it opens the safe, and the safe holds far more than Irma ever needed.

What a role should be able to do belongs to [Cloud IAM](../../accounts-access/cloud-iam-roles-policies/README.md).

Sources: [[19]](#r19)[[39]](#r39)[[40]](#r40)[[41]](#r41)[[42]](#r42)[[44]](#r44)[[45]](#r45)

<a id="rc-32"></a>
## `RC-32` Netflix Noisy Neighbors, 2024
<!-- Real Cases |  | How a waiting time of 83 microseconds became 131 milliseconds, and who was the neighbor -->
**What people saw.** Teams at Netflix reported programs that were sometimes slow for no reason they could find. Netflix rents large machines at AWS and runs many **containers** on each, programs in separate boxes that share one operating system. So the neighbors weren't other customers. They were colleagues.

**What happened inside.** The engineers measured how long a program that's ready has to wait for a core. The kernel of Linux tells it: one moment when a task gets ready, and one when it starts to run. A small program inside the kernel notes both and subtracts. In an example from their article [[43]](#r43):

| Situation | 99 of 100 waits are shorter than |
|---|---:|
| one container alone, plenty of cores | 83.4 µs |
| at 10:35 a second container starts and uses all cores | 131 ms |

131,000 / 83.4 = 1,571 times as long (**calc**). A user waits for that.

**Who was it?** The surprise is in the second measurement. Netflix also notes who takes the core away. It wasn't the second container itself, but mainly processes of the system, probably woken by all the work that it caused [[43]](#r43). If you had thrown out the loudest container without looking, you'd have found nothing out.

**What was changed.** The measurement now belongs to their normal monitoring, with both numbers: how long somebody waits, and who's to blame. One alone misleads, because a container that has used up its own limit also waits, and that's no neighbor's fault.

**The rule behind it**: this waiting time is the steal time of the floor above. Between virtual machines the hypervisor gives out the cores, between containers the kernel does, and in both cases the one who waits sees only that everything got slower.

In the hotel: Irma stands under a cold shower and suspects Viktor. Kofi's water meter shows that the laundry was running, because Viktor had asked for fresh towels.

Sources: [[43]](#r43)

# Build your own
You build a small cloud on your own laptop. The hosts and the machines are ordinary processes, so nothing is really virtual here. What's real is everything around it: finding a place, the sheet on the table, the bill, and what happens when the reception dies. You need Python 3.9 or later. Make a new folder, save each program in it under the name given here, open a terminal in that folder and type the line after the `$`. Later steps use the files of the earlier ones, so keep them all.

<a id="by-33"></a>
## `BY-33` Hosts & Slots
<!-- Build Your Own | In five steps | A reception in 25 lines, and the first guest that finds no room -->
Three houses with eight rooms each, and Pilar takes the first one that fits. This is `step1.py`:

```python
import subprocess, sys

free = {"host-1": 8, "host-2": 8, "host-3": 8}      # free slots on each host
GUEST = "import sys; print('   ', sys.argv[1], 'is awake', flush=True)"

def place(size):
    for host in free:                               # the first host with enough room
        if free[host] >= size:
            free[host] -= size
            return host
    raise RuntimeError("InsufficientInstanceCapacity")

def launch(name, size):
    host = place(size)
    print(f"{name}: {size} slots on {host}, {free[host]} left there", flush=True)
    subprocess.run([sys.executable, "-c", GUEST, name], check=True)

if __name__ == "__main__":
    for name, size in [("checkout", 1), ("search", 4), ("reports", 6), ("archive", 8)]:
        launch(name, size)
    try:
        launch("payroll", 4)
    except RuntimeError as error:
        print("payroll:", error, "| free:", free)
```

```text
$ python3 step1.py
checkout: 1 slots on host-1, 7 left there
    checkout is awake
search: 4 slots on host-1, 3 left there
    search is awake
reports: 6 slots on host-2, 2 left there
    reports is awake
archive: 8 slots on host-3, 0 left there
    archive is awake
payroll: InsufficientInstanceCapacity | free: {'host-1': 3, 'host-2': 2, 'host-3': 0}
```

The last line is the packing problem in its smallest form. 3 + 2 + 0 = 5 slots are free, `payroll` wants 4, and it's sent away.

<a id="by-34"></a>
## `BY-34` Metadata & User Data
<!-- Build Your Own |  | A sheet for each machine, with a token -->
Now each machine gets its own small web server with facts about itself. The machine is a second process that knows only one address, as in the real cloud. This is `step2.py`:

```python
import secrets, subprocess, sys, threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.error import HTTPError
from urllib.request import Request, urlopen

def serve(answer):                                  # answer(method, path, headers, body) -> (status, text)
    class Handler(BaseHTTPRequestHandler):
        def reply(self):
            body = self.rfile.read(int(self.headers.get("Content-Length", 0))).decode()
            status, text = answer(self.command, self.path, self.headers, body)
            self.send_response(status)
            self.send_header("Content-Length", str(len(text)))
            self.end_headers()
            self.wfile.write(text.encode())
        do_GET = do_PUT = do_POST = reply
        def log_message(self, *args): pass
    return HTTPServer(("127.0.0.1", 0), Handler)    # port 0: the system picks a free one

def call(port, path, method="GET", headers={}, body=None):
    request = Request(f"http://127.0.0.1:{port}{path}", method=method, headers=headers,
                      data=None if body is None else body.encode())
    try:
        with urlopen(request, timeout=10) as r:
            return r.status, r.read().decode()
    except HTTPError as e:
        return e.code, e.read().decode()

def sheet(facts):                                   # the metadata service of one machine
    tokens = set()
    def answer(method, path, headers, body):
        if method == "PUT" and path == "/latest/api/token":
            token = secrets.token_hex(8)
            tokens.add(token)
            return 200, token
        if headers.get("X-aws-ec2-metadata-token") not in tokens:
            return 401, "Unauthorized"
        return (200, facts[path]) if path in facts else (404, "Not Found")
    return serve(answer)

def guest(port):                                    # what runs inside the machine at its first boot
    print("  no token:  ", call(port, "/latest/meta-data/instance-id"), flush=True)
    _, token = call(port, "/latest/api/token", "PUT")
    key = {"X-aws-ec2-metadata-token": token}
    print("  with token:", call(port, "/latest/meta-data/instance-id", headers=key), flush=True)
    for line in call(port, "/latest/user-data", headers=key)[1].splitlines():
        print("  my list:   ", line, flush=True)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        guest(int(sys.argv[1]))
    else:
        service = sheet({"/latest/meta-data/instance-id": "i-0c4e",
                         "/latest/user-data": "install checkout\nstart checkout"})
        threading.Thread(target=service.serve_forever, daemon=True).start()
        print("checkout boots", flush=True)
        subprocess.run([sys.executable, __file__, str(service.server_port)], check=True)
```

```text
$ python3 step2.py
checkout boots
  no token:   (401, 'Unauthorized')
  with token: (200, 'i-0c4e')
  my list:    install checkout
  my list:    start checkout
```

- **`serve` is a web server in 15 lines, and `call` is its visitor.** You don't need to know more about them. What matters is `sheet`, which answers, and `guest`, which asks.
- **The first question is refused**, because it comes without a token. That's the 401 from Figure 14.
- **The guest never got its name as an argument.** It asked. So the same image can start as `checkout` or as `search`.

<a id="by-35"></a>
## `BY-35` Life Cycle & Bill
<!-- Build Your Own |  | Start, stop and terminate, with a suitcase, a cupboard and a minimum of 60 seconds -->
`step3.py` gives each machine two folders and a bill. Time is a clock that you turn by hand, so that an hour takes no time.

```python
import pathlib, shutil, tempfile
from step1 import free, place

RATE = 0.192 / 3600                                 # dollars per second and slot

class Machine:
    def __init__(self, name, size, house):
        self.name, self.size, self.state, self.bill, self.seconds = name, size, "new", 0.0, 0
        self.suitcase = pathlib.Path(house, name + "-disk")         # in another building
        self.cupboard = pathlib.Path(house, name + "-cupboard")     # in this room
        self.suitcase.mkdir()
    def start(self):
        self.host = place(self.size)
        self.cupboard.mkdir()                       # always empty
        self.state, self.seconds = "running", 0
    def wait(self, seconds):                        # a clock that you turn by hand
        if self.state == "running":
            self.seconds += seconds
    def due(self):                                  # by the second, but at least a minute
        return max(self.seconds, 60) * self.size * RATE if self.state == "running" else 0
    def leave(self):                                # what stop and terminate share
        self.bill += self.due()
        free[self.host] += self.size
        shutil.rmtree(self.cupboard)
    def stop(self):
        self.leave()
        self.state = "stopped"
    def terminate(self):
        if self.state == "running":
            self.leave()
        shutil.rmtree(self.suitcase)
        self.state = "terminated"
    def show(self, what):
        files = [f"{d.name.split('-')[1]}: {', '.join(p.name for p in d.iterdir()) or 'empty'}"
                 for d in (self.suitcase, self.cupboard) if d.exists()]
        print(f"{what:<22}{self.state:<12}${self.bill + self.due():.4f}  {' | '.join(files)}")

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as house:
        m = Machine("checkout", 1, house)
        m.start()
        (m.suitcase / "orders").write_text("7731")
        (m.cupboard / "today").write_text("41 tickets")
        m.wait(3600); m.show("one hour of work")
        m.stop();     m.show("stop")
        m.wait(3600); m.show("one hour later")
        m.start();    m.show("start")
        m.wait(10);   m.stop(); m.show("stop after 10 s")
        m.terminate(); m.show("terminate")
        assert abs(m.bill - (0.192 + 60 * RATE)) < 1e-12
```

```text
$ python3 step3.py
one hour of work      running     $0.1920  disk: orders | cupboard: today
stop                  stopped     $0.1920  disk: orders
one hour later        stopped     $0.1920  disk: orders
start                 running     $0.1952  disk: orders | cupboard: empty
stop after 10 s       stopped     $0.1952  disk: orders
terminate             terminated  $0.1952
```

Read the last column from top to bottom. The file `orders` is there until `terminate`. The file `today` doesn't survive the first `stop`, and the cupboard comes back empty. In the money column, ten seconds after the second start cost as much as sixty: $0.0032.

<a id="by-36"></a>
## `BY-36` Break It: Control Plane Failure
<!-- Build Your Own |  | Kill the reception, and see who sleeps on -->
Until now everything was one program. `step4.py` takes it apart, as a real cloud does: one process for the control plane, one for each host, and one for each machine. A process is a running program, and one process can start another, its child. Here a machine is the child of its host, and not of the reception.

```python
import json, os, signal, subprocess, sys, threading
from urllib.error import URLError
from step2 import call, serve

def announce(server):                               # tell the parent the port, then work
    threading.Thread(target=lambda: (sys.stdin.read(), os._exit(0)), daemon=True).start()
    print(server.server_port, flush=True)           # the line above: end when the parent is gone
    server.serve_forever()

def child(*args):                                   # start one more process of this file
    p = subprocess.Popen([sys.executable, __file__, *map(str, args)],
                         stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    return p, int(p.stdout.readline())

def guest(name):
    announce(serve(lambda *request: (200, f"{name} sold a ticket")))

def host(slots):                                    # knows its own guests, whoever is at the reception
    guests, running = {}, []
    def answer(method, path, headers, body):
        if method == "POST":
            process, guests[body] = child("guest", body)
            running.append(process)
        return 200, json.dumps({"free": int(slots) - len(guests), "guests": guests})
    announce(serve(answer))

def control(*ports):
    lease = {}                                      # hosts that have checked in, and their state
    def answer(method, path, headers, body):
        if path == "/check-in":
            lease.update({p: json.loads(call(p, "/")[1]) for p in ports})
        if path == "/launch":
            for p in lease:
                if lease[p]["free"]:
                    lease[p] = json.loads(call(p, "/", "POST", body=body)[1])
                    return 200, str(lease[p]["guests"][body])
            return 503, "InsufficientInstanceCapacity"
        return 200, f"{len(lease)} hosts, {sum(len(s['guests']) for s in lease.values())} guests"
    announce(serve(answer))

def main():
    hosts = [child("host", 2) for _ in range(3)]
    ports = [port for _, port in hosts]
    reception, api = child("control", *ports)
    print("1 check-in:  ", call(api, "/check-in")[1])
    shops = [int(call(api, "/launch", "POST", body=n)[1]) for n in ("checkout", "search")]
    print("2 launched:  ", call(api, "/")[1])
    reception.send_signal(signal.SIGKILL); reception.wait()
    print("3 reception is dead")
    print("4 old guests:", [call(p, "/")[1] for p in shops])
    try:
        call(api, "/launch", "POST", body="payroll")
    except URLError:
        print("5 new guest:  connection refused")
    reception, api = child("control", *ports)
    print("6 restarted: ", call(api, "/")[1], "|", *call(api, "/launch", "POST", body="payroll"))
    print("7 check-in:  ", call(api, "/check-in")[1])
    print("8 new guest: ", call(int(call(api, "/launch", "POST", body="payroll")[1]), "/")[1])

if __name__ == "__main__":
    if len(sys.argv) > 1:
        role = globals()[sys.argv[1]]               # guest, host or control
        role(*sys.argv[2:])
    else:
        main()
```

![The program step4.py sends launch requests to the control process, which is killed in line 3. The control process talks to three host processes. The first holds checkout and search, the second gets payroll after line 7, the third is empty](./figures/build.svg)
*Figure 22: The arrows of the control plane end at the hosts. When it's killed, the boxes on the right don't notice.*

```text
$ python3 step4.py
1 check-in:   3 hosts, 0 guests
2 launched:   3 hosts, 2 guests
3 reception is dead
4 old guests: ['checkout sold a ticket', 'search sold a ticket']
5 new guest:  connection refused
6 restarted:  0 hosts, 0 guests | 503 InsufficientInstanceCapacity
7 check-in:   3 hosts, 2 guests
8 new guest:  payroll sold a ticket
```

- **Lines 3 to 5**: the reception is killed with a signal that no program can catch. The guests go on selling. Nobody new gets in.
- **Line 6 is October 2025.** The new reception runs, there are four free slots, and it answers `InsufficientInstanceCapacity`. It hasn't heard of any host yet.
- **Line 7**: the hosts are asked, and they know their guests. The truth was never at the reception. It's where the work is.

**Break it further.** Three hosts check in at once. With 60,000 hosts and a time limit it's another matter. `collapse.py` holds the numbers of the [real case](#rc-29): all hosts ask at second 0, 100 are served per second, and a host gives up after 300 seconds and asks again.

```python
from collections import deque

HOSTS, PER_SECOND, LIMIT = 60_000, 100, 300         # invented numbers

def renew(skip_dead, until):
    """How many hosts have a lease after `until` seconds? All ask at second 0."""
    line, now, done = deque([0] * HOSTS), 0, 0      # in the line: when was it sent
    while line and now < until * PER_SECOND:        # the clock counts hundredths of a second
        sent = line.popleft()
        if now - sent >= LIMIT * PER_SECOND:        # the host has given up on this one
            line.append(sent + LIMIT * PER_SECOND)  # and sent a new one back then
            if skip_dead:
                continue                            # a look at the clock costs nothing
        else:
            done += 1
        now += 1
    return done

if __name__ == "__main__":
    print("after      works on everything   skips what's too old")
    for minutes in (5, 10, 60):
        a, b = (renew(skip, minutes * 60) for skip in (False, True))
        print(f"{minutes:>3} min {a:>18,} {b:>22,}")
```

```text
$ python3 collapse.py
after      works on everything   skips what's too old
  5 min             30,000                 30,000
 10 min             30,000                 60,000
 60 min             30,000                 60,000
```

Look at the first column: 30,000 after five minutes, and still 30,000 after an hour, although the service never rested. The second column has the same speed and one line more, `continue`. A service that looks at the age of a request before it works on it is done after ten minutes.

<a id="by-37"></a>
## `BY-37` Packing Rules
<!-- Build Your Own |  | Two rules for the same guests, and the family that finds no house -->
Last, the question from [Placement as Bin Packing](#ho-25), with 60 hosts and guests who come and go. `step5.py`:

```python
import random, sys

SLOTS = 48                                          # one host of the page: 192 vCPU

def pack(rule, hosts=60, target=0.70, steps=60_000):
    rnd, free, guests = random.Random(7), [SLOTS] * hosts, []
    for _ in range(steps):
        used = 1 - sum(free) / (hosts * SLOTS)
        if used > target:                           # somebody leaves, anybody
            host, size = guests.pop(rnd.randrange(len(guests)))
            free[host] += size
        else:                                       # somebody arrives
            size = rnd.choice([1, 1, 1, 1, 2, 2, 4, 8])
            fits = [h for h in range(hosts) if free[h] >= size]
            if not fits:                            # the error of step 1
                continue
            host = rule(fits, key=lambda h: (free[h], h))
            free[host] -= size
            guests.append((host, size))
    return free

if __name__ == "__main__":
    target = float(sys.argv[1]) / 100 if len(sys.argv) > 1 else 0.70
    for name, rule in [("emptiest host first", max), ("fullest host first", min)]:
        free = pack(rule, target=target)
        big = sum(f >= 24 for f in free)
        print(f"{name:<20} free slots {sum(free):>4} | hosts with room for a 24: {big:>2} of 60")
```

```text
$ python3 step5.py
emptiest host first  free slots  863 | hosts with room for a 24:  0 of 60
fullest host first   free slots  863 | hosts with room for a 24: 17 of 60
```

Both rules have the same number of free slots, 863. `min` and `max` are the whole difference between 17 places for a large machine and none. Try it with 85, too:

```text
$ python3 step5.py 85
emptiest host first  free slots  432 | hosts with room for a 24:  0 of 60
fullest host first   free slots  432 | hosts with room for a 24:  8 of 60
```

<a id="by-38"></a>
## `BY-38` Exercises
<!-- Build Your Own |  | Four tasks, from one line to a second machine that shouldn't exist -->
Each answer is one more file in the same folder, `answer1.py` to `answer4.py`.

**1. Sixty short jobs.** A job needs 10 seconds and runs every minute. Compute with `step3.py` what an hour costs with a new machine for each job, and what one machine for the whole hour costs.

<details><summary>Answer</summary>

```python
import tempfile
from step3 import Machine

with tempfile.TemporaryDirectory() as house:
    job = Machine("job", 1, house)
    for _ in range(60):                             # every minute a machine for 10 seconds of work
        job.start(); job.wait(10); job.stop()
    whole = Machine("whole", 1, house)
    whole.start(); whole.wait(3600); whole.stop()   # one machine that stays the whole hour
    print(f"60 short machines ${job.bill:.4f}, one for the hour ${whole.bill:.4f}")
```

```text
$ python3 answer1.py
60 short machines $0.1920, one for the hour $0.1920
```

The same. Each start is billed with 60 seconds, and 60 x 60 is an hour. Below 60 seconds of work a machine per job is never the cheap way.

</details>

**2. The forgotten disk.** `step3.py` doesn't charge for the suitcase. Add $0.08 per GB and month for a disk of 100 GB. Then use the machine for an hour, stop it and forget it for the rest of the month.

<details><summary>Answer</summary>

```python
import tempfile
from step3 import Machine

class WithDisk(Machine):
    GB, PRICE = 100, 0.08 / (730 * 3600)            # dollars per GB and second
    storage = 0.0
    def wait(self, seconds):
        super().wait(seconds)
        if self.state != "terminated":
            self.storage += self.GB * self.PRICE * seconds

with tempfile.TemporaryDirectory() as house:
    m = WithDisk("checkout", 1, house)
    m.start(); m.wait(3600); m.stop()
    m.wait(729 * 3600)                              # forgotten for the rest of the month
    print(f"machine ${m.bill:.2f}, disk ${m.storage:.2f}")
```

```text
$ python3 answer2.py
machine $0.19, disk $8.00
```

The disk costs 42 times as much as the hour of work. "Stopped" on the list of machines looks like "costs nothing".

</details>

**3. A dead host.** Step 4 kills the reception. Kill a host instead, with three machines running. Who's gone, and why exactly these?

<details><summary>Answer</summary>

```python
import sys
from urllib.error import URLError
import step4
from step4 import call, child

if len(sys.argv) > 1:
    getattr(step4, sys.argv[1])(*sys.argv[2:])
else:
    hosts = [child("host", 2) for _ in range(3)]
    reception, api = child("control", *[port for _, port in hosts])
    call(api, "/check-in")
    names = ["checkout", "search", "payroll"]
    shops = {n: int(call(api, "/launch", "POST", body=n)[1]) for n in names}
    hosts[0][0].kill(); hosts[0][0].wait()          # the machine under the first two
    for name, port in shops.items():
        try:
            print(call(port, "/")[1])
        except (URLError, OSError):
            print(name, "is gone")
```

```text
$ python3 answer3.py
checkout is gone
search is gone
payroll sold a ticket
```

The reception filled the first host first. So `checkout` and `search` were under one roof and went together. That's the price of the rule that packs well, and the reason for spread groups. A second copy of `checkout` on the same host would have helped nobody.

</details>

**4. The answer that got lost.** A program sends a launch, the network breaks before the answer arrives, and the program sends it again. Make sure that this gives one machine and not two.

<details><summary>Answer</summary>

```python
from step1 import free, place

done = {}                                           # token -> what was answered the first time

def launch(token):
    if token not in done:
        done[token] = f"i-{len(done) + 1:04x} on {place(1)}"
    return done[token]

print("first call:   ", launch("order-7731"))
print("sent again:   ", launch("order-7731"))       # the first answer got lost on the way
print("another token:", launch("order-7732"))
print("slots taken:  ", 24 - sum(free.values()))
```

```text
$ python3 answer4.py
first call:    i-0001 on host-1
sent again:    i-0001 on host-1
another token: i-0002 on host-1
slots taken:   2
```

The token is made up by the one who asks, before the first attempt, and stays the same for all repetitions. The reception remembers the answer, and not only that there was one. In a real cloud `done` has to be in a database that survives the reception.

</details>

The other programs next to this page print its tables and graphs: `launch.py` (the 60 seconds), `neighbor.py` (latency), `packing.py` (places for large machines), `costs.py` (prices and credits) and `steal.py` (the 64 bytes).

# Reference
Corrections, commands, terms and sources.

<a id="rf-39"></a>
## `RF-39` What People Get Wrong
<!-- Reference | Corrections, terms, sources | Eight sentences that sound right, and what's true instead -->
| What people say | What's true |
|---|---|
| "The machine is `running`, so it's ready" | The first instruction has run. In our example the first order comes 54 seconds later |
| "A vCPU is a core" | On x86 it's mostly one of two threads of a core, on AWS's Arm types a whole core |
| "Virtual machines are slow, because everything is translated" | Normal instructions run directly on the core. Only exits cost, about 1.5 µs each |
| "My machine is slow, so there's a noisy neighbor" | Fixed types at AWS have their cores and memory for themselves. Look at credits, the bandwidth bucket and your own processes first |
| "Stopped costs nothing" | The disk goes on costing, $8 a month for 100 GB |
| "We have the quota, so we get the machines" | The quota is a permission. Capacity is whether a host is free, and nobody promises it without a reservation |
| "If a zone fails, we launch elsewhere" | In that minute everybody does, through a control plane that may be ill itself |
| "The local disk is safe, it survived the reboot" | It survives a reboot and nothing else. After a stop or a broken host it's empty |

<a id="rf-40"></a>
## `RF-40` Commands to Inspect a Guest
<!-- Reference |  | What a machine reveals about its host in five minutes -->
| Question | Command in a Linux machine |
|---|---|
| Which processor, how many threads per core? | `lscpu` |
| Is somebody taking my core? | `top`, the value `st`, or `vmstat 1`, the last columns |
| Was the network held back? | `ethtool -S ens5 \| grep allowance_exceeded` |
| Who am I? | `TOKEN=$(curl -sX PUT http://169.254.169.254/latest/api/token -H "X-aws-ec2-metadata-token-ttl-seconds: 60")`, then `curl -H "X-aws-ec2-metadata-token: $TOKEN" http://169.254.169.254/latest/meta-data/instance-id` |
| What did my script do? | `cat /var/log/cloud-init-output.log` |
| Where did the boot time go? | `systemd-analyze blame`, `cloud-init analyze show` |
| Which disks are local? | `lsblk -o NAME,SIZE,MODEL`, the model says "Instance Storage" or "Elastic Block Store" |

<a id="rf-41"></a>
## `RF-41` Formulas & Glossary
<!-- Reference |  | The sums of the page, and its terms with their place in the hotel -->
| Question | Formula | On this page |
|---|---|---|
| Price of a run | max(seconds, 60) x price per hour / 3,600 | 10 s cost $0.0032 |
| When does a commitment pay? | hours x list price > 730 x commitment price | from 525.6 hours |
| Credits after h hours | start + h x (earned - vCPUs x 60 x load) | 336 - 7 x 48 = 0 |
| Time lost in exits | exits per second x time per exit | 100,000 x 1.5 µs = 15 % |
| Time of a request | CPU time / (1 - taken - load) | 5 / 0.2 = 25 ms |
| Taken part from steal | steal / (work + steal) | 0.15 / 0.75 = 20 % |
| Last use at which spreading leaves room for size s | 1 - s / slots per host | 1 - 24 / 48 = 50 % |
| Burst time of a full bucket | bucket / (burst - baseline) | 5,400 / 9 = 600 s |

| Term | Meaning | In the hotel |
|---|---|---|
| **AMI, image** | saved disk from which machines are made | furnished room |
| **Capacity reservation** | slots held for you at full price | a room paid for and kept free |
| **cloud-init** | program that sets up a machine at its first boot | Irma with her list |
| **Control plane** | what starts, stops and bills | reception |
| **Host** | the real computer | building |
| **IMDS** | metadata service at 169.254.169.254 | sheet on the table |
| **Instance store** | disk in the host | cupboard |
| **Lease** | permission that ends if it isn't renewed | "are you still there?" every few minutes |
| **Live migration** | moving a machine while it runs | carried to another room asleep |
| **Overcommit** | selling more than there is | 48 rooms, 10 showers |
| **Spot** | cheap, with two minutes' notice | last rooms at midnight |
| **Steal time** | time in which a vCPU was ready and got no core | minutes under a cold shower |
| **VM exit** | the guest stops, the hypervisor works | calling Kofi |

<a id="rf-42"></a>
## `RF-42` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | AWS, price list of EC2 on demand, Linux, US East (N. Virginia), read December 23, 2026 [link](https://b0.p.awsstatic.com/pricing/2.0/meteredUnitMaps/ec2/USD/current/ec2-ondemand-without-sec-sel/US%20East%20(N.%20Virginia)/Linux/index.json) | `read` |
| <a id="r2"></a>2 | AWS, EC2 API Reference, "RunInstances" [link](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_RunInstances.html) | `read` |
| <a id="r3"></a>3 | AWS, EC2 User Guide, user data [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/user-data.html) | `read` |
| <a id="r4"></a>4 | AWS, EC2 User Guide, instance state changes [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-lifecycle.html) | `read` |
| <a id="r5"></a>5 | AWS, EC2 User Guide, data persistence of instance store volumes [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-store-lifetime.html) | `read` |
| <a id="r6"></a>6 | AWS, EC2 Instance Types, specifications of general purpose instances [link](https://docs.aws.amazon.com/ec2/latest/instancetypes/gp.html) | `read` |
| <a id="r7"></a>7 | AWS, EC2 User Guide, CPU credits and baseline [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/burstable-credits-baseline-concepts.html) | `read` |
| <a id="r8"></a>8 | AWS, EC2 User Guide, unlimited mode [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/burstable-performance-instances-unlimited-mode-concepts.html) | `read` |
| <a id="r9"></a>9 | AWS, data file of the Spot Instance Advisor, read December 23, 2026 [link](https://spot-bid-advisor.s3.amazonaws.com/spot-advisor-data.json) | `read` |
| <a id="r10"></a>10 | AWS, EC2 User Guide, spot interruption notices [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-instance-termination-notices.html) | `read` |
| <a id="r11"></a>11 | AWS, EC2 User Guide, network bandwidth [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-network-bandwidth.html) | `read` |
| <a id="r12"></a>12 | AWS, EC2 User Guide, placement strategies [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/placement-strategies.html) | `read` |
| <a id="r13"></a>13 | Ruprecht et al., "VM Live Migration At Scale", VEE 2018 [link](https://dl.acm.org/doi/pdf/10.1145/3186411.3186415) | `read` |
| <a id="r14"></a>14 | Google Cloud, live migration process [link](https://docs.cloud.google.com/compute/docs/instances/live-migration-process) | `read` |
| <a id="r15"></a>15 | AWS, EC2 User Guide, instances scheduled to stop or retire [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/schedevents_actions_retire.html) | `read` |
| <a id="r16"></a>16 | Percival, "EC2 boot time benchmarking", August 12, 2021 [link](https://www.daemonology.net/blog/2021-08-12-EC2-boot-time-benchmarking.html) | `read` |
| <a id="r17"></a>17 | AWS, EC2 API Reference, "Instance" [link](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_Instance.html) | `read` |
| <a id="r18"></a>18 | AWS, EC2 User Guide, Instance Metadata Service [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-service.html) | `read` |
| <a id="r19"></a>19 | AWS Security Blog, "Add defense in depth against open firewalls, reverse proxies, and SSRF vulnerabilities", 2019 [link](https://aws.amazon.com/blogs/security/defense-in-depth-open-firewalls-reverse-proxies-ssrf-vulnerabilities-ec2-instance-metadata-service/) | `read` |
| <a id="r20"></a>20 | cloud-init documentation, boot stages [link](https://docs.cloud-init.io/en/latest/explanation/boot.html) | `read` |
| <a id="r21"></a>21 | AWS, EC2 User Guide, access instance metadata [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instancedata-data-retrieval.html) | `read` |
| <a id="r22"></a>22 | Linux 6.18, `drivers/virt/vmgenid.c` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/drivers/virt/vmgenid.c) | `read` |
| <a id="r23"></a>23 | AWS, EBS User Guide, initialize volumes [link](https://docs.aws.amazon.com/ebs/latest/userguide/initalize-volume.html) | `read` |
| <a id="r24"></a>24 | Agesen et al., "Software Techniques for Avoiding Hardware Virtualization Exits", USENIX ATC 2012 [link](https://www.usenix.org/system/files/conference/atc12/atc12-final158.pdf) | `read` |
| <a id="r25"></a>25 | Linux 6.18, `arch/x86/kvm/x86.c` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/arch/x86/kvm/x86.c) | `read` |
| <a id="r26"></a>26 | AWS, "The Security Design of the AWS Nitro System", components [link](https://docs.aws.amazon.com/whitepapers/latest/security-design-of-aws-nitro-system/the-components-of-the-nitro-system.html) | `read` |
| <a id="r27"></a>27 | Varian, "VM and the VM Community: Past, Present, and Future" [link](https://www.leeandmelindavarian.com/Melinda/neuvm.pdf) | `read` |
| <a id="r28"></a>28 | AWS, "The Security Design of the AWS Nitro System", side channels [link](https://docs.aws.amazon.com/whitepapers/latest/security-design-of-aws-nitro-system/the-ec2-approach-to-preventing-side-channels.html) | `read` |
| <a id="r29"></a>29 | Linux documentation, KVM-specific MSRs [link](https://docs.kernel.org/virt/kvm/x86/msr.html) | `read` |
| <a id="r30"></a>30 | Linux 6.18, `arch/x86/kernel/kvm.c`, `kvm_steal_clock` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/arch/x86/kernel/kvm.c) | `read` |
| <a id="r31"></a>31 | Google Cloud, overcommit CPUs on sole-tenant VMs [link](https://docs.cloud.google.com/compute/docs/nodes/overcommitting-cpus-sole-tenant-vms) | `read` |
| <a id="r32"></a>32 | Hadary et al., "Protean: VM Allocation Service at Scale", OSDI 2020 [link](https://www.usenix.org/system/files/osdi20-hadary.pdf) | `read` |
| <a id="r33"></a>33 | AWS, EC2 User Guide, troubleshoot launch issues [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/troubleshooting-launch.html) | `read` |
| <a id="r34"></a>34 | Uta et al., "Is Big Data Performance Reproducible in Modern Cloud Networks?", NSDI 2020 [link](https://www.usenix.org/system/files/nsdi20-paper-uta.pdf) | `read` |
| <a id="r35"></a>35 | AWS, EC2 User Guide, network performance metrics of the ENA driver [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/monitoring-network-performance-ena.html) | `read` |
| <a id="r36"></a>36 | Google Cloud, CPU platforms [link](https://docs.cloud.google.com/compute/docs/cpu-platforms) | `read` |
| <a id="r37"></a>37 | AWS, "Summary of the Amazon DynamoDB Service Disruption in the Northern Virginia (US-EAST-1) Region", October 2025 [link](https://aws.amazon.com/message/101925/) | `read` |
| <a id="r38"></a>38 | Microsoft, "Summary of Windows Azure Service Disruption on Feb 29th, 2012" [link](https://azure.microsoft.com/en-us/blog/summary-of-windows-azure-service-disruption-on-feb-29th-2012/) | `read` |
| <a id="r39"></a>39 | Krebs, "Capital One Data Theft Impacts 106M People", July 30, 2019 [link](https://krebsonsecurity.com/2019/07/capital-one-data-theft-impacts-106m-people/) | `read` |
| <a id="r40"></a>40 | Snyk, "A Technical Analysis of the Capital One Cloud Misconfiguration Breach", 2019, with AWS's answer to a senator [link](https://snyk.io/blog/a-technical-analysis-of-the-capital-one-cloud-misconfiguration-breach/) | `read` |
| <a id="r41"></a>41 | OCC, "OCC Assesses $80 Million Civil Money Penalty Against Capital One", 2020 [link](https://www.occ.gov/news-issuances/news-releases/2020/nr-occ-2020-101.html) | `read` |
| <a id="r42"></a>42 | US Attorney's Office, Western District of Washington, conviction of June 2022 [link](https://www.justice.gov/usao-wdwa/pr/former-seattle-tech-worker-convicted-wire-fraud-and-computer-intrusions) | `read` |
| <a id="r43"></a>43 | Netflix Technology Blog, "Noisy Neighbor Detection with eBPF", 2024 [link](https://netflixtechblog.com/noisy-neighbor-detection-with-ebpf-64b1f4b3bbdd) | `read` |
| <a id="r44"></a>44 | US District Court, Western District of Washington, criminal complaint MJ19-344 of July 29, 2019, paragraphs 9 to 14 (a scan, read as pictures) [link](https://www.justice.gov/usao-wdwa/press-release/file/1188626/download) | `read` |
| <a id="r45"></a>45 | AWS News Blog, "Amazon EC2 Instance Metadata Service IMDSv2 by default", November 2023 [link](https://aws.amazon.com/blogs/aws/amazon-ec2-instance-metadata-service-imdsv2-by-default/) | `read` |
| <a id="r46"></a>46 | AWS, EC2 User Guide, metadata options for new instances [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-IMDS-new-instances.html) | `read` |
| <a id="r47"></a>47 | Donenfeld, "Random number generator enhancements for Linux 5.17 and 5.18", March 18, 2022 [link](https://www.zx2c4.com/projects/linux-rng-5.17-5.18/) | `read` |
| <a id="r48"></a>48 | AWS, EC2 API Reference, error codes [link](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/errors-overview.html) | `read` |
| <a id="r49"></a>49 | AWS re:Post, "How do I troubleshoot InsufficientInstanceCapacity errors when I start or launch an EC2 instance?" [link](https://repost.aws/knowledge-center/ec2-insufficient-capacity-errors) | `read` |
| <a id="r50"></a>50 | AWS, EC2 User Guide, pricing and billing of capacity reservations [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/capacity-reservations-pricing-billing.html) | `read` |
| <a id="r51"></a>51 | AWS, EC2 User Guide, security credentials from instance metadata [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-metadata-security-credentials.html) | `read` |
| <a id="r52"></a>52 | AWS, EC2 User Guide, ENA Express and its instance types [link](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ena-express.html) | `read` |
| <a id="r53"></a>53 | Google Cloud, About VM metadata, read December 2026 [link](https://docs.cloud.google.com/compute/docs/metadata/overview) | `read` |
| <a id="r54"></a>54 | Microsoft, Azure Instance Metadata Service, read December 2026 [link](https://learn.microsoft.com/en-us/azure/virtual-machines/instance-metadata-service) | `read` |
