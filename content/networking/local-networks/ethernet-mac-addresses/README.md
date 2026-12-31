<!-- NW-11.06 | deep | M -->
# Ethernet & MAC Addresses
`NW-11.06` [Networking](../../README.md) › Network Foundations › Local Networks · about 69 minutes

Ethernet carries a message over the last few meters: from the box in the corner to exactly one of the machines in the room. It finds that machine by a name that every network card has, the MAC address, which says who the card is and not where. After this page you can read a frame byte by byte, say what a switch does with it, find a cable that damages one frame in a thousand, and explain why ten thousand machines don't belong in one Ethernet.

**Needs**: [Packet Encapsulation](../../network-models/packet-encapsulation/README.md). **Leads to**: [ARP](../arp/README.md), [Switches & VLANs](../switches-vlans/README.md), [Spanning Tree Protocol](../spanning-tree-protocol/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 10 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Party Line</a></td><td>How a call finds one farm when all ten hear it</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Two Callers at Once</a></td><td>What ten farms do when two people crank at the same moment</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">The Cabinet in the Village</a></td><td>How a box learns where everybody lives, without being told</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Ethernet</a></td><td>The same road in the office, and in your home</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 15 minutes</td></tr>
    <!-- Frames & Names -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Frames & Names</h3>
    <h8>What travels, and to whom</h8></td>
    <td nowrap><code>FR-05</code></td><td><a href="#fr-05">Ethernet Frame</a></td><td>Which fields a frame has, and why the destination comes first</td></tr>
    <tr><td nowrap><code>FR-06</code></td><td><a href="#fr-06">MAC Address</a></td><td>Who hands out the names, and what two bits of the first byte say</td></tr>
    <tr><td nowrap><code>FR-07</code></td><td><a href="#fr-07">Unicast, Multicast & Broadcast</a></td><td>Which frames a network card keeps, and when it keeps all</td></tr>
    <!-- The Switch -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Switch</h3>
    <h8>A box that learns</h8></td>
    <td nowrap><code>SW-08</code></td><td><a href="#sw-08">MAC Learning</a></td><td>How a switch fills its table, and what it does when a name is missing</td></tr>
    <tr><td nowrap><code>SW-09</code></td><td><a href="#sw-09">Broadcast Domain</a></td><td>Why ten thousand machines don't belong in one Ethernet</td></tr>
    <tr><td nowrap><code>SW-10</code></td><td><a href="#sw-10">Link Speeds & Duplex</a></td><td>What two ends of a cable agree on, and what happens when one of them is told not to</td></tr>
    <tr><td nowrap><code>SW-11</code></td><td><a href="#sw-11">Interface & Table Commands</a></td><td>Where to look up your own name, your speed and a switch's table</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 34 minutes</td></tr>
    <!-- On the Wire -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>On the Wire</h3>
    <h8>One frame, slowly</h8></td>
    <td nowrap><code>WI-12</code></td><td><a href="#wi-12">Store-and-Forward Switching</a></td><td>Where 26.6 µs go when a frame crosses a switch that knows nobody</td></tr>
    <tr><td nowrap><code>WI-13</code></td><td><a href="#wi-13">Preamble & Interframe Gap</a></td><td>How a receiver finds the first bit in a stream of voltages</td></tr>
    <tr><td nowrap><code>WI-14</code></td><td><a href="#wi-14">Frame Bytes</a></td><td>A real frame from its first to its last byte</td></tr>
    <!-- Damage -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Damage</h3>
    <h8>What the check sees</h8></td>
    <td nowrap><code>CK-15</code></td><td><a href="#ck-15">CRC-32</a></td><td>Which errors the check value finds, and which it misses</td></tr>
    <tr><td nowrap><code>CK-16</code></td><td><a href="#ck-16">CRC Errors & Bad Cables</a></td><td>How to find the cable that loses one frame in a thousand</td></tr>
    <!-- The Shared Wire -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>The Shared Wire</h3>
    <h8>Why 64 bytes</h8></td>
    <td nowrap><code>CD-17</code></td><td><a href="#cd-17">CSMA/CD & Minimum Frame Size</a></td><td>How a cable of 1982 set a size that we still pad to</td></tr>
    <tr><td nowrap><code>CD-18</code></td><td><a href="#cd-18">Exponential Backoff</a></td><td>How stations that never speak to each other share a wire</td></tr>
    <!-- The Table -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Table</h3>
    <h8>Who lives where</h8></td>
    <td nowrap><code>TA-19</code></td><td><a href="#ta-19">MAC Table</a></td><td>How Linux stores the notebook, and what happens when it's full</td></tr>
    <tr><td nowrap><code>TA-20</code></td><td><a href="#ta-20">Broadcast Storm</a></td><td>How one cable too many fills a network with a single question</td></tr>
    <tr><td nowrap><code>TA-21</code></td><td><a href="#ta-21">Duplicate & Random MAC Addresses</a></td><td>How likely two equal names are, and what they look like</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>It happened</h8></td>
    <td nowrap><code>RC-22</code></td><td><a href="#rc-22">GitHub: The Switches That Couldn't Learn</a></td><td>Why a network was full although nothing was in a loop</td></tr>
    <tr><td nowrap><code>RC-23</code></td><td><a href="#rc-23">Phones: A New Name for Every Network</a></td><td>Why phones invent names, and how they were recognized all the same</td></tr>
    <tr><td nowrap><code>RC-24</code></td><td><a href="#rc-24">Flannel: Two Programs Name One Card</a></td><td>How an update of systemd cut the traffic between machines</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 9 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Python</h8></td>
    <td nowrap><code>BY-25</code></td><td><a href="#by-25">A Shared Wire</a></td><td>From a shout in the room to a frame with a check value</td></tr>
    <tr><td nowrap><code>BY-26</code></td><td><a href="#by-26">A Learning Switch</a></td><td>Thirty lines that do what the box under your desk does</td></tr>
    <tr><td nowrap><code>BY-27</code></td><td><a href="#by-27">Exercises</a></td><td>Five tasks from reading bytes to protecting the table</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 1 minute</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td nowrap><code>RF-28</code></td><td><a href="#rf-28">What People Get Wrong</a></td><td>Eight sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-29</code></td><td><a href="#rf-29">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A mountain road with ten farms and one telephone wire. No computer needed.

<a id="id-01"></a>
## `ID-01` Party Line
<!-- The Idea | A scene | How a call finds one farm when all ten hear it -->
Ten farms lie along a mountain road, and the telephone company has put up a single wire for all of them. When somebody turns the crank of their telephone, the bell rings on all ten farms.

![Ten farms along a road, all hanging on one wire. Ingeborg at farm 3 cranks long long short. The bell rings everywhere, and only Halvard at farm 8 gets up](./figures/road.svg)
*Figure 1: Everybody hears every ring. The ring itself says who's meant.*

So each farm has a ring of its own. Halvard's is long long short, Ingeborg's is short long long. With rings of two or three signals there are twelve different ones, enough for ten farms. Ingeborg turns the crank: long, long, short. Ten bells ring, nine people stay in their chairs, and Halvard gets up.

Three things follow from this, and all three come back in the computer:

- **A ring says who, not where.** When farm 10 falls empty, Ingeborg moves there, takes her telephone along and keeps her ring. Nobody has to learn anything new.
- **Everybody can listen.** Ursel at farm 5 often does. She only has to pick up although it isn't her ring.
- **There's one ring for all.** A single very long one means: everybody, please pick up. "Who has the number of the vet?" is a question of this kind.

Such shared wires really existed, and were called party lines. The telephone companies asked for good manners on them.

![A drawn advertisement: a woman with a telephone, behind her neighbors building a barn, and the words "a party line is like a barn raising"](./figures/party-line-ad.jpg)
*Figure 2: An advertisement of 1948 that asks the subscribers of a party line to be courteous about their shared telephone line. Unknown author, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Party_line_telephone_etiquette.jpg).*

![An open wooden wall telephone: a bell box with a crank on the right side, magnets inside, two large batteries below](./figures/magneto-telephone.jpg)
*Figure 3: An opened wall telephone from 1917. The crank on its side turns a small generator between the magnets, and that rings the bells on the wire. Unknown author, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Magneto_wall_telephone_1917_open.jpg). Scaled down.*

<a id="id-02"></a>
## `ID-02` Two Callers at Once
<!-- The Idea |  | What ten farms do when two people crank at the same moment -->
One wire carries one call. So everybody follows a rule before they crank: pick up and listen. If somebody's talking, wait.

That isn't enough. Ingeborg and Halvard can both listen, both hear nothing, and both start to crank.

![Four pictures. Both listen and hear nothing. Both crank, and the wire carries noise. Ingeborg rolls a one, Halvard a three. After one minute Ingeborg calls, and Halvard hears it and waits](./figures/two-at-once.svg)
*Figure 4: Listening first prevents most collisions. The die settles the rest.*

Now there's only noise on the wire. Both notice it, both stop, and each rolls a die for the minutes to wait. If both waited the same time, they'd collide again. If they do roll the same number, the next round has a die with more sides.

One more rule only makes sense on a very long road. Imagine one so long that a ring needs a whole second to reach the farm at the other end. Then the rule is: **nobody may ring for less than two seconds.**

![Three pictures. At second 0 Ingeborg rings for half a second and hangs up. At second 1 her ring meets Halvard's, and there is noise at his farm. At second 2 the noise arrives at her farm, where nobody listens anymore](./figures/too-short.svg)
*Figure 5: One second there, one second back. Whoever rings for a shorter time never learns that it went wrong.*

Halvard may start in the last moment before her ring arrives. The noise then needs another second to come back to her. If she's still cranking, she notices and tries again. If she has hung up, she believes that his bell rang properly.

<a id="id-03"></a>
## `ID-03` The Cabinet in the Village
<!-- The Idea |  | How a box learns where everybody lives, without being told -->
Years later the wire is busy all day. The company builds something better: each farm gets a wire of its own, and all ten end in a cabinet in the village. Every caller now cranks their own ring first and then the ring of the person they want.

Nobody tells the cabinet who lives where. It finds out by itself.

![Four pictures of a cabinet with ten wires and a notebook. A ring comes in on wire 3 and is written down as Ingeborg. Halvard isn't in the notebook, so it rings on the nine other wires. Halvard answers on wire 8, which is written down. The next call goes from wire 3 to wire 8 only](./figures/cabinet.svg)
*Figure 6: The cabinet learns from the caller, never from the person who's called. What it doesn't know, it rings everywhere. Blue is where a ring comes in, orange where it goes out.*

The first call to Halvard still wakes nine farms. After his answer, no call between the two bothers anybody else, and Ursel hears nothing of it. Two other farms can talk at the same time, because they have wires of their own.

The notebook also forgets. A line that hasn't been used for a while is crossed out, because people move and nobody reports it. When Ingeborg moves to farm 10, her first call from there corrects her line.

One thing hasn't become better. **The ring for all still wakes all.** On a road with ten farms that's fine. In a town with ten thousand houses, somebody asks for the vet every moment, and every bell in town rings.

<a id="id-04"></a>
## `ID-04` Ethernet
<!-- The Idea |  | The same road in the office, and in your home -->
Nearly every office has such a road, and so does the box in the corner at home. Its rules are called Ethernet, and they're about fifty years old.

![A laptop on port 3, a tablet on port 5, a gateway on port 1 and a printer on port 8 around a switch. Its table has a line for each. A frame from the laptop leaves on port 8 only](./figures/office.svg)
*Figure 7: The laptop is Ingeborg, the printer is Halvard, and the switch is the cabinet with its notebook. The laptop's message leaves the switch on one port only.*

When the laptop prints a page, it cuts the page into pieces and puts the printer's name in front of each. The box in the middle reads the name, looks into its notebook and passes the piece on to one cable. The name of the laptop ends in `53:10` and that of the printer in `53:20`.

| Word | In the scene | In plain words |
|---|---|---|
| **Ethernet** | the rules of the road | how machines in one building share cables and address each other |
| **MAC address** | the ring of a farm | the name of a network card, 12 characters such as `00:00:5e:00:53:10` |
| **Frame** | one ring with its message | a piece of data with a destination name, a sender name and a check at its end |
| **Broadcast** | the very long ring | a frame for everybody |
| **Collision** | two crank, and there's only noise | two frames on one wire at the same time, both lost |
| **Switch** | the cabinet | a box with many sockets that passes each frame on to the right cable |
| **Port** | one of its wires | one socket of the switch |
| **Flooding** | ringing on all other wires | what a switch does with a name that it doesn't know |

**Where the picture stops being true**

- No real road is so long that a ring needs a second. Signals on a wire are hundreds of thousands of times faster than sound. Computers are so fast that even this tiny delay counts for them.
- The cabinet connects two people for a whole call. A switch passes on single messages, each one by itself, and up to millions of them in a second.
- Ingeborg keeps her ring when she buys a new telephone. A computer's name belongs to its network card, so a new card has a new name. And phones today invent a new name for each network.

**Where you've met it**: the box with the blinking lights at home is a switch, usually with a router and a radio in the same case. The cable behind a television is Ethernet. Wireless networks use the same kind of names. When a hotel asks for the "physical address" of your console, it means the MAC address.

**In one breath**: Every network card has a name that says who it is, but not where. A switch learns where each name lives by looking at who sends, and passes a message on to that one cable. If it doesn't know the name, or if the message is for everybody, everybody gets it, and that's why such a network has to stay small.

What does such a message look like, who hands out the names, and what exactly does the box do when a name is missing?

# Level 2: How it works
The road becomes an office. Instead of a call every few minutes, a cable now carries up to 81,000 full frames a second, or 1.5 million small ones.

These words come up from here on:

- A **bit** is a 0 or a 1, a **byte** is 8 bits. **Hexadecimal** (hex) writes a byte with two characters from 0 to f: `ff` is 255, eight ones.
- **1 Gbit/s** is a billion bits per second. A **microsecond** (µs) is a millionth of a second, a **nanosecond** (ns) a thousandth of that. At 1 Gbit/s a bit takes 1 ns.
- A **network card** connects a machine to the cable or the radio. A **station** is any machine with one.
- An **IP address** such as `10.20.0.20` says in which network a machine is, and is used across the whole internet. The **gateway** is the machine that leads out of the local network. More in [IPv4 & IPv6](../../ip-addressing/ipv4-ipv6/README.md).
- A **packet** is what a program's data travels in across the internet. Inside a building it lies in a frame, as a letter lies in a mail bag.

The way of one frame through the office:

1. The laptop wants to send to `10.20.0.20`. That's in its own network, so the frame is for the printer itself. Otherwise it would be for the gateway ([Subnetting & CIDR](../../ip-addressing/subnetting-cidr/README.md), [Routing Tables](../../routing/routing-tables/README.md)).
2. It needs the MAC address for this IP address. If it doesn't know it, it asks everybody: "who has 10.20.0.20?" That's [ARP](../arp/README.md).
3. Its network card puts destination, sender and type in front of the data and a check value behind it.
4. The switch receives the frame on port 3, checks it, learns the sender, and looks up the destination.
5. It sends the frame out on port 8.
6. The printer's card compares the destination with its own name, checks the value at the end, and hands the data over.

## Reference office

| Thing | Value | Origin |
|---|---|---|
| Laptop | `00:00:5e:00:53:10`, IP 10.20.0.10, port 3 | set |
| Printer | `00:00:5e:00:53:20`, IP 10.20.0.20, port 8 | set |
| Gateway | `00:00:5e:00:53:01`, IP 10.20.0.1, port 1 | set |
| In all | 10 machines on a switch with 16 ports of 1 Gbit/s | set |
| Table of the switch | 4,096 lines, as in a small office switch | [[14]](#r14) |
| A line is forgotten after | 300 s without a frame from that sender, the default of Linux | [[8]](#r8) |
| Decision of the switch | 2 µs | set |
| Cables | 20 m each, 0.1 µs | calc: 5 ns per meter |
| Full frame | 1,518 bytes, with preamble and gap 1,538 byte times = 12.3 µs | calc |
| Smallest frame | 64 bytes, with preamble and gap 84 byte times = 0.672 µs | calc |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. Addresses that begin with `00:00:5e:00:53` are reserved for documentation, so they belong to no real machine [[3]](#r3).

<a id="fr-05"></a>
## `FR-05` Ethernet Frame
<!-- Frames & Names | What travels, and to whom | Which fields a frame has, and why the destination comes first -->
A frame is a ring with its message: first for whom, then from whom, then what it is, then the message, then a check.

![A strip: preamble 8 bytes, destination 6, source 6, type 2, data 46 to 1,500, check value 4, gap 12. The first and the last are drawn with broken lines](./figures/frame.svg)
*Figure 8: The five solid blocks are the frame, 64 to 1,518 bytes. The preamble and the gap are only on the cable. No program ever sees them. Widths aren't to scale.*

| Part | Bytes | What it's for |
|---|---:|---|
| Preamble and start mark | 8 | wakes the receiver, and says where the first bit is |
| Destination | 6 | who should keep the frame. It comes first, so that a card or switch can decide early |
| Source | 6 | who sent it. The switch learns from it |
| Type | 2 | what's in the data: `0800` is IPv4, `86dd` is IPv6, `0806` is ARP |
| Data | 46 to 1,500 | mostly one IP packet. Less than 46 bytes are filled up with zeros |
| Check value | 4 | tells whether a bit was changed on the way (FCS, frame check sequence) |
| Gap | 12 | silence before the next frame |

**The check value** is a number that the sender computes from all the bytes before it. The receiver computes it again. If one bit has changed, the two numbers differ, and the frame is thrown away. How it's computed is in [CRC-32](#ck-15).

The type field has a second meaning. In an older format, the same two bytes held the length of the data. Both can exist side by side, because no length is above 1,500 and no type is below 1,536 (`0600` in hex). Some control messages of switches still use the old form [[1]](#r1)[[3]](#r3).

Between source and type a switch can put four more bytes, the **VLAN tag**: `8100`, and then the number of a virtual network. Such a frame has up to 1,522 bytes. What it's for is in [Switches & VLANs](../switches-vlans/README.md).

A receiver can't tell filling from data. A packet of 28 bytes arrives as 46, and only the length inside the packet says where it ends. IP has such a field, and the standard for IP over Ethernet says that the filling isn't part of the packet [[6]](#r6).

How much of the cable is left for data at each size is computed in [Packet Encapsulation](../../network-models/packet-encapsulation/README.md). Why 1,500 is the limit, and what happens above it, is in [MTU & Fragmentation](../../network-models/mtu-fragmentation/README.md).

<a id="fr-06"></a>
## `FR-06` MAC Address
<!-- Frames & Names |  | Who hands out the names, and what two bits of the first byte say -->
Ten farmers can agree on ten rings. Billions of network cards can't, so somebody has to hand out the names.

That's the IEEE, the engineering association that also writes the Ethernet standard. It sells blocks. A manufacturer buys the first 24 bits, and counts through the other 24 itself: 16.8 million cards per block. There are smaller blocks for smaller companies, with a million or 4,096 addresses [[4]](#r4).

![The address 00:00:5e:00:53:10, split into 24 bits for the buyer of the block and 24 bits counted by the buyer. Below it four first bytes with their bits: 00 one machine from the factory, 02 one machine set locally, 01 a group from a standard, ff everybody](./figures/address.svg)
*Figure 9: The last two bits of the first byte say what kind of name it is. A look at the second character is enough: 2, 6, a or e means that a program chose this name.*

- **The last bit of the first byte**: 0 is one machine, 1 is a group.
- **The bit before it**: 0 is a name from a bought block, 1 is a name that somebody set locally. A virtual machine, a container or a phone that wants privacy invents a name of this kind.

On December 30, 2026 the public list of the large blocks had 40,805 entries [[5]](#r5). That's 40,805 × 16.8 million = 685 billion names, 1 % of the 70.4 trillion that exist with both bits at 0. They won't run out soon.

**The name proves nothing.** Every operating system lets its administrator set another one, and the frame carries whatever the sender writes. A list of permitted MAC addresses keeps honest people in order, and stops nobody who listens for a minute and copies one.

The IEEE itself says that it tries to avoid assigning a block twice, and doesn't guarantee it [[4]](#r4).

<a id="fr-07"></a>
## `FR-07` Unicast, Multicast & Broadcast
<!-- Frames & Names |  | Which frames a network card keeps, and when it keeps all -->
A bell rings, and each farm decides whether to get up. In a computer the network card decides, before the processor hears of it.

| The frame is for | Destination | Who keeps it |
|---|---|---|
| one machine (unicast) | `00:00:5e:00:53:20` | the card with this name |
| a group (multicast) | `33:33:00:00:00:01` | cards that were told to listen for it. This one means all machines with IPv6 |
| everybody (broadcast) | `ff:ff:ff:ff:ff:ff` | every card |

A card can also be told to keep everything. That's called promiscuous mode, and it's Ursel who picks up at every ring. `tcpdump` and Wireshark turn it on ([Packet Captures](../../network-troubleshooting/packet-captures/README.md)). Behind a switch it shows less than people expect: frames between two others don't arrive at Ursel's port at all. What does arrive are broadcasts, frames for groups (a simple switch sends them everywhere), and frames whose destination the switch doesn't know.

That isn't protection. The switch keeps strangers' frames away because it saves work, and somebody who fills its table gets them again (see [MAC Table](#ta-19)). What must stay secret is encrypted.

<a id="sw-08"></a>
## `SW-08` MAC Learning
<!-- The Switch | A box that learns | How a switch fills its table, and what it does when a name is missing -->
The cabinet looks at the caller to learn, and at the called person to decide. A switch does the same with two fields of each frame: **it learns from the source and forwards by the destination.**

```mermaid
flowchart TB
    A["Frame arrives on port 3"] --> B{"Check value<br/>fits?"}
    B -- no --> X["Throw it away,<br/>count an error"]
    B -- yes --> L["Note: source is at port 3,<br/>seen just now"]
    L --> C{"Destination<br/>is one machine<br/>in the table?"}
    C -- "yes, port 8" --> F["Send it out on port 8"]
    C -- "yes, port 3" --> N["Do nothing:<br/>it's already there"]
    C -- "no, or a group" --> G["Flood: all ports<br/>except 3"]
```
*Figure 10: Everything that a simple switch does. No step asks the sender, and no step tells anybody that something went wrong.*

What follows from these few rules:

- **It works without any setup.** Plug it in, and after the first answer it knows both sides.
- **A machine that moves is found again with its first frame** from the new port. If the switch sees that the cable at the old port was pulled, it forgets the names there at once and floods until then. Linux does it this way [[7]](#r7)[[29]](#r29). But often the old cable stays plugged in: the machine was behind a second switch, a virtual machine moves to another host, a phone changes its access point. Then frames for it still go to the old port and are lost, and nobody reports that.
- **A machine that's silent for 300 s is forgotten.** That's a usual default, and many switches let you change it. Frames for it are flooded until it speaks again. For a machine that only receives, that's a real problem (exercise 4).
- **Flooding is no error**, so nobody is told. It's the normal answer to a missing line. It becomes a problem when lines are missing all the time, as at GitHub in [2012](#rc-22).

In daily life the first frame between two machines is rarely flooded because of a missing line. ARP comes first: its question is a broadcast that teaches the switch where the laptop is, and the answer teaches it where the printer is.

Large switches limit groups as well, and divide one box into several separate Ethernets. That's in [Switches & VLANs](../switches-vlans/README.md).

<a id="sw-09"></a>
## `SW-09` Broadcast Domain
<!-- The Switch |  | Why ten thousand machines don't belong in one Ethernet -->
The ring for all wakes all, with a cabinet or without. Everything that a broadcast reaches is one **broadcast domain**. More switches make it larger. Only a router ends it, because a router doesn't pass frames on.

How many broadcasts are there? Researchers at Carnegie Mellon counted in August 2004, on a network where 2,456 machines sent ARP questions. One machine received 89 questions a second on average, and 1,150 in the busiest second. They expect that the number grows in step with the machines [[15]](#r15).

![Two straight lines over the number of machines. The busiest second rises from 23 at 50 machines over the measured 1,150 at 2,456 to 4,682 at 10,000. The average reaches 362](./figures/broadcasts.svg)
*Figure 11: What each machine has to listen to. The two green rings at 2,456 machines were measured, the lines continue them in proportion. Computed by `sums.py broadcast`.*

```text
$ python3 sums.py broadcast
machines   mean/s   peak/s   peak in Mbit/s (84 bytes each)
      10      0.4        5       0.00
      50      1.8       23       0.02
     254      9.2      119       0.08
   2,456     89.0    1,150       0.77
  10,000    362.4    4,682       3.15
```

One row by hand: 1,150 / 2,456 = 0.468 questions per machine in the busiest second. Times 10,000 = 4,682.

For a cable of 1 Gbit/s, 3.15 Mbit/s are nothing. The trouble lies elsewhere:

- **On the radio.** Wireless networks send a broadcast at a low speed, so that the farthest device hears it. At 6 Mbit/s (typ) the 64 bytes alone take 85 µs, and 4,682 of them occupy 40 % of every second ([Wi-Fi](../wi-fi/README.md)).
- **In the tables.** Names have no order, so each switch needs one line per machine. For IP addresses one line covers a whole network, and about a million lines (typ) cover the whole internet ([Routing Tables](../../routing/routing-tables/README.md)).
- **In an accident.** A cable too many, or one machine that goes mad, hits everybody in the same broadcast domain ([Broadcast Storm](#ta-20)).

So companies cut their network into pieces of some hundred machines, with a router between them. The usual piece has 254 addresses. In the busiest second that's 119 questions.

Large data centers go further and use IP routes down to each rack. The IETF, which writes the internet's standards, has collected the problems of large Ethernets, from ARP on routers to the size of the tables in switches [[27]](#r27).

<a id="sw-10"></a>
## `SW-10` Link Speeds & Duplex
<!-- The Switch |  | What two ends of a cable agree on, and what happens when one of them is told not to -->
On the shared wire one farm spoke at a time. A cable between a machine and a switch has only two ends, and since the days of twisted pairs both can send at the same time. That's called **full duplex**. With it there are no collisions, and nobody has to listen first.

When a cable is plugged in, both ends tell each other what they can do, and take the fastest common way. That's **autonegotiation**. Some glass fiber kinds, such as 25GBASE-SR, don't have it, and there both ends are set to the same values [[32]](#r32). An office cable has eight thin wires, twisted into four pairs. For now the first column is enough: the faster kinds use more pairs, or more signal levels, at the same time.

| Speed | Usual kind | What travels on the cable |
|---|---|---|
| 10 Mbit/s | 10BASE-T | one pair per direction, two voltages |
| 100 Mbit/s | 100BASE-TX | one pair per direction, three voltages. Two of the four pairs aren't used |
| 1 Gbit/s | 1000BASE-T | all four pairs in both directions at once. 125 million steps per second with 2 bits each, five voltages: 4 × 125 × 2 = 1,000 |
| 25 Gbit/s | 25GBASE-SR | one glass fiber per direction. 66 bits carry 64, so 25.78 billion bits per second |
| 400 Gbit/s | 400GBASE-DR4 | four fibers per direction with 100 Gbit/s each, four levels of light |

Sources: pairs and levels up to 1 Gbit/s from the data sheet of such a chip [[17]](#r17), 25 Gbit/s [[33]](#r33) (25 × 66 / 64 = 25.78), 400 Gbit/s [[34]](#r34).

The frame has stayed the same from 10 Mbit/s to 800 Gbit/s. Only its time changes:

```text
$ python3 sums.py speeds
speed          1,518 bytes      64 bytes   512 bits   frames/s, smallest
10 Mbit/s      1,230.40 us      67.20 us   51.20 us             14,881
100 Mbit/s       123.04 us       6.72 us    5.12 us            148,810
1 Gbit/s          12.30 us     672.00 ns  512.00 ns          1,488,095
10 Gbit/s          1.23 us      67.20 ns   51.20 ns         14,880,952
25 Gbit/s        492.16 ns      26.88 ns   20.48 ns         37,202,381
100 Gbit/s       123.04 ns       6.72 ns    5.12 ns        148,809,524
400 Gbit/s        30.76 ns       1.68 ns    1.28 ns        595,238,095
800 Gbit/s        15.38 ns       0.84 ns    0.64 ns      1,190,476,190
```

**The classic accident** is a well-meant setting. Somebody switches autonegotiation off on one end and writes "100 Mbit/s, full duplex". The other end hears no offer. It can recognize the speed from the signal, but not the duplex, and has to assume **half duplex**: one at a time, as on the old wire [[1]](#r1). Now one end sends whenever it likes, and the other takes that for a collision and stops. A ping works, because it's alone on the cable. A large download crawls. The signs are *late collisions* on the half side [[35]](#r35) and check errors on the full side, where they're never normal [[31]](#r31). The cure is to leave autonegotiation on at both ends, or to fix the same values on both.

<a id="sw-11"></a>
## `SW-11` Interface & Table Commands
<!-- The Switch |  | Where to look up your own name, your speed and a switch's table -->
Everything on this page can be seen on a real machine.

| Question | Linux | Mac |
|---|---|---|
| What's my name? | `ip link show eth0` | `ifconfig en0`, the line `ether` |
| Which speed and duplex? | `ethtool eth0` | `ifconfig en0`, the line `media` |
| Were frames damaged? | `ip -s -s link show eth0`, `ethtool -S eth0` | `netstat -I en0`, the column `Ierrs` |
| Which names does the switch know? | `bridge fdb show` (if Linux itself is the switch) | |

A line of `bridge fdb show` for the laptop looks like this (composed for the reference office, not recorded):

```text
00:00:5e:00:53:10 dev port3 master br0
```

It says: this name lives behind `port3` of the switch `br0`. A company's switch has the same table under another command, often `show mac address-table`.

**Set nothing by hand without its counterpart.** `ethtool -s eth0 speed 100 duplex full autoneg off` is the accident of the previous topic in one line, and typed over the network it can cut your own connection.

Now the frame, the names and the box are clear. But why 64 bytes, why twelve bytes of silence, which damage does the check value miss, and how can one frame bring down a whole office?

# Level 3: Under the hood
First one frame from the laptop's cable to the printer's, then the bits and the check value, then the old shared wire that set the sizes, then the table and what happens when it's wrong.

<a id="wi-12"></a>
## `WI-12` Store-and-Forward Switching
<!-- On the Wire | One frame, slowly | Where 26.6 µs go when a frame crosses a switch that knows nobody -->
This is the comic of the cabinet again, with real times. The switch was switched off for a moment, so its table is empty. The laptop still knows the printer's address and sends a full frame.

![Eight steps. The frame from the laptop arrives at the switch, which notes port 3, floods it to nine ports, learns port 8 from the printer's reply, and sends the second frame to port 8 only](./figures/switching.svg)
*Figure 12: Two frames and a reply. The table has its second line after 37.29 µs, and from then on eight machines hear nothing. Times from `journey.py`.*

| Time | What happens |
|---:|---|
| 0.00 µs | The laptop starts to send 1,518 bytes to `…53:20` |
| 12.31 µs | The last bit is in the switch. The check value fits. `…53:10` came in on port 3: noted |
| 14.31 µs | `…53:20` isn't in the table. The frame goes out on all other ports |
| 26.62 µs | The printer has the whole frame and keeps it. Eight others throw it away |
| 36.62 µs | The program on the printer replies with a short frame of 64 bytes |
| 37.29 µs | The switch has it, and learns that `…53:20` is at port 8 |
| 39.97 µs | The reply went out on port 3 only. The laptop has it and sends frame 2 |
| 66.58 µs | Frame 2 took port 8 only |

```text
$ python3 journey.py
part          bytes   from us     to us
preamble          7     0.000     0.056
start mark        1     0.056     0.064
destination       6     0.064     0.112
source            6     0.112     0.160
type              2     0.160     0.176
data           1500     0.176    12.176
check value       4    12.176    12.208
gap              12    12.208    12.304

frame 1, laptop to printer: starts   0.00, stored  12.31, goes out  14.31, complete at  26.62 us
reply, printer to laptop  : starts  36.62, stored  37.29, goes out  39.29, complete at  39.97 us
frame 2, laptop to printer: starts  39.97, stored  52.28, goes out  54.28, complete at  66.58 us
One frame: 26.62 us through the switch, 12.41 us on a direct cable of 40 m
A switch that starts after the first 14 bytes: 2.28 us from first bit in to first bit out
```

The reply is an ordinary frame, for example an acknowledgment of TCP: 40 bytes, filled up to 46. **Ethernet itself never confirms anything.** The switch learns from this frame as from any other, and if the printer had nothing to say, its line would stay empty.

By hand: preamble and frame are 1,526 bytes = 12,208 bits = 12.208 µs at 1 Gbit/s. The frame travels twice, because the switch first takes it in completely: 2 × (12.208 + 0.1) + 2 = 26.62 µs.

A switch that waits for the whole frame is called **store and forward**. It can check the frame before it passes it on. A **cut-through** switch starts as soon as it knows the destination and the type, here after 2.28 µs instead of 14.31. This is why the destination comes first. The price: when the check value arrives at the end, the beginning is already gone, so a damaged frame can travel on to the next switch. Some switches for data centers let you choose between the two [[31]](#r31). Also a cut-through switch has to store a frame if the way out is busy, or faster than the way in.

What the table leaves out: if port 8 is sending something else, the frame waits in a queue. In a full network this wait is longer than everything above, and it's where frames get lost ([Bandwidth, Latency, Jitter & Packet Loss](../../network-models/bandwidth-latency-jitter-packet-loss/README.md)).

<a id="wi-13"></a>
## `WI-13` Preamble & Interframe Gap
<!-- On the Wire |  | How a receiver finds the first bit in a stream of voltages -->
Before the ring comes a crackle that says: now. A receiver has to know when each bit begins, and its own clock runs slightly differently from the sender's.

```text
bytes          55 55 55 55 55 55 55 d5 | ff ff ff ff ff ff 00 00 ...
on the cable   10101010 (seven times) 10101011 | 11111111 ...
                                            ^^ the next bit is the first of the destination
```

- **Seven bytes `55`.** Ethernet sends the lowest bit of each byte first, so `55` = 01010101 appears on the cable as 10101010. Such a regular change is ideal for setting a clock. It doesn't matter if the first few bits get lost.
- **One byte `d5`.** On the cable it's 10101011. The two ones in a row are the mark: the next bit is the first one of the destination.
- **Twelve bytes of silence** after the frame, 96 bits. They gave the old receivers time to get ready again. In 1982, at 10 Mbit/s, that was 9.6 µs [[2]](#r2), and today it's 96 ns at 1 Gbit/s.

The faster kinds don't need the preamble for the clock anymore, because their signal never stops: between frames they send a code for "nothing". The eight bytes stayed all the same, so that a frame looks alike at every speed.

Preamble and gap cost 20 bytes per frame, whatever its size. For 1,518 bytes that's 1.3 % of the cable, for 64 bytes 24 %. That sets the largest number of small frames: 10⁹ / (84 × 8) = 1,488,095 per second at 1 Gbit/s. A test standard of 1999 gives 14,880 for 10 Mbit/s [[28]](#r28).

<a id="wi-14"></a>
## `WI-14` Frame Bytes
<!-- On the Wire |  | A real frame from its first to its last byte -->
Here is the ring for all, "who has the number of the vet?", as 64 bytes. The laptop asks who has 10.20.0.20.

![Two rows of blocks. Destination six times ff, source 00 00 5e 00 53 10, type 08 06, 28 bytes of data, 18 bytes of filling, check value cc 3e 53 6a](./figures/question.svg)
*Figure 13: The question itself needs 28 bytes. 18 zeros fill the frame up to its smallest size. Computed by `frame.py`.*

```text
$ python3 frame.py
  0  destination: everybody    6  ff ff ff ff ff ff
  6  source: the laptop        6  00 00 5e 00 53 10
 12  type: ARP                 2  08 06
 14  data: the question       28  00 01 08 00 06 04 00 01 00 00 5e 00 53 10 0a 14 00 0a 00 00 00 00 00 00 0a 14 00 14
 42  filling                  18  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
 60  check value               4  cc 3e 53 6a
64 bytes, and 8 before and 12 after them on the wire: 672 ns at 1 Gbit/s
first byte 00: written 00000000, on the wire 00000000  one machine  from the factory
first byte ff: written 11111111, on the wire 11111111  group        set locally
first byte 01: written 00000001, on the wire 10000000  group        from the factory
first byte 02: written 00000010, on the wire 01000000  one machine  set locally
first byte da: written 11011010, on the wire 01011011  one machine  set locally
```

- **Bytes 0 to 5**: `ff` six times, so everybody.
- **Bytes 6 to 11**: the sender. Every switch on the way learns the laptop from it.
- **Bytes 12 and 13**: `08 06`, 2,054 in decimal. It's above 1,536, so it's a type and not a length.
- **Bytes 14 to 41**: the question of ARP, with the laptop's IP address `0a 14 00 0a` = 10.20.0.10 and the wanted one `0a 14 00 14` = 10.20.0.20. The fields are explained in [ARP](../arp/README.md).
- **Bytes 42 to 59**: filling.
- **Bytes 60 to 63**: the check value.

The lower half of the output shows the two special bits on the cable. The lowest bit goes first, so **the very first bit after the start mark says whether the frame is for one or for a group.** The second one says who set the name. That explains their odd place at the end of the first byte: on paper they're last, on the wire they're first.

When you capture this frame with `tcpdump`, you usually see 60 bytes at the receiver and only 42 at the sender. The card adds the filling and the check value after `tcpdump` has looked, and the receiving card removes the check value. Linux has these sizes as constants: `ETH_ZLEN` is 60, `ETH_FRAME_LEN` 1,514, both without the check value [[11]](#r11).

<a id="ck-15"></a>
## `CK-15` CRC-32
<!-- Damage | What the check sees | Which errors the check value finds, and which it misses -->
The caller says at the end: "that was twelve words". If the listener counts eleven, they throw the message away. A sum of words would miss two swapped words, so Ethernet computes something better: a **CRC**, a cyclic redundancy check.

It treats all bits of the frame as one huge number, divides by a fixed 33-bit number, and sends the rest of 32 bits along. The division has no carries, only XOR: the result of two bits is 1 if they differ. Small enough for paper: the message is 1101, and the fixed number has 4 bits, 1011. So the rest has 3 bits, and three zeros are put behind the message first.

```text
1101 000
1011        the first bit is 1: XOR with 1011
 110 0
 101 1      1 again
  11 10
  10 11     1 again
   1 010
   1 011    1 again
     001    the rest. Sent: 1101 001
```

The receiver divides 1101001 in the same way and gets 000. If one bit flips on the way, a rest remains. Ethernet does it with 33 bits instead of 4, one step per bit, cheap in hardware. It adds two twists: the first 32 bits are inverted before the division, so that missing or extra zeros at the front are noticed, and the rest is inverted before it's sent [[2]](#r2). That's why the code starts with `FFFFFFFF` and ends with it. It also takes the lowest bit of each byte first, as the cable does, so the fixed number appears mirrored, as `EDB88320`:

```python
def crc32(data):
    rest = 0xFFFFFFFF
    for byte in data:
        rest ^= byte
        for _ in range(8):
            rest = rest >> 1 ^ (0xEDB88320 if rest & 1 else 0)
    return rest ^ 0xFFFFFFFF
```

The receiver divides as well. If its rest differs from the four bytes at the end, the frame is thrown away. The sender isn't told. Only a higher layer such as TCP notices that something is missing.

Which errors get through? The program `crc.py` tries it on a frame of 1,518 bytes:

```text
$ python3 crc.py
1 wrong bit : 0 of 12,144 places missed
2 wrong bits: none missed
3 wrong bits: none missed in this frame, the first at a distance of 91,639 bits
burst of up to 32 bits: 0 of 20,000 missed
4 wrong bits: the closest that are missed lie at (0, 2215, 2866, 3006)
   flipped in the frame: bytes [1042, 1059, 1141, 1417], frame changed: True, check value fits: True
```

- **One, two or three wrong bits** are always seen in a frame of this size, wherever they are. This isn't luck. An error looks the same to the division wherever it stands in the frame, so the program can hold one wrong bit at place 0 and test all others against it. It goes through the distances from the shortest up, so its first hit is the closest one. Three wrong bits first go unseen when they're spread over 91,639 bits, eleven kilobytes. That's one reason why frames much larger than 9,000 bytes aren't used.
- **A burst** of up to 32 bits in a row, as a spark causes, is always seen. The program tries 20,000. That alone proves nothing, but the division does: such an error is a number of at most 32 bits, shorter than the fixed one of 33, so it always leaves a rest.
- **Four wrong bits can get through**, if they lie in exactly the right places. The closest ones lie within 3,007 bits: the program tried every set of four that lies closer together, and all were seen.
- **Anything larger and random** gets through once in 2³² = 4.3 billion times.

![A frame as a strip with four red marks at bytes 1,042, 1,059, 1,141 and 1,417](./figures/unseen.svg)
*Figure 14: These four flipped bits turn the frame into another one with the same check value. No switch and no card notices. Found by `crc.py`.*

The check value protects one cable, not the whole way. A router removes the frame and builds a new one, and damage inside the router gets a fresh, correct check value. What the other two checks on the way catch is in [Packet Encapsulation](../../network-models/packet-encapsulation/README.md#pa-13).

<a id="ck-16"></a>
## `CK-16` CRC Errors & Bad Cables
<!-- Damage |  | How to find the cable that loses one frame in a thousand -->
A fault of this kind can take a whole day: everything works, only the backup to Frankfurt crawls. The office printer is fast, `ping` shows nothing, and all lights are green.

One frame in a thousand is lost on the laptop's cable. Here's what that means:

```text
$ python3 sums.py cable
1 frame in 1,000 is lost: 1 wrong bit in 12,144,000 = 8.2e-08, allowed 1.0e-10, 823 times as many
a good cable at the limit: 1 frame in 823,452 is lost
full load: 81,274 frames/s, about 81 of them damaged
printer in the office, 0.5 ms: at most 901.2 Mbit/s for one connection
Frankfurt, 200 ms: at most 2.3 Mbit/s for one connection
```

- **The cable is about 820 times worse than allowed.** 1000BASE-T is built for at most one wrong bit in 10¹⁰ [[36]](#r36). A cable exactly at this limit loses one full frame in 823,000.
- **Nearby nobody notices.** With a round trip of 0.5 ms, a connection repairs a loss so fast that it still reaches 901 Mbit/s.
- **Far away it's a disaster.** With 200 ms to Frankfurt the same loss leaves 2.3 Mbit/s. For a simple sender (Reno), the rate is about 1.22 × 11,680 bits / (round trip × √loss), here 1.22 × 11,680 / (0.2 s × 0.0316) = 2.3 Mbit/s. CUBIC, the default of Linux, gets 3.3 at this loss ([Bandwidth, Latency, Jitter & Packet Loss](../../network-models/bandwidth-latency-jitter-packet-loss/README.md)).

So the complaint is "the internet is slow", and the cause lies under the desk. A counter shows it.

![A laptop sends 1,000 frames over a damaged cable. Port 3 of the switch counts one CRC error. The printer behind it receives 999 frames and counts none](./figures/counters.svg)
*Figure 15: The error is counted where the damaged cable ends, on the receiving side. The sender and everybody behind the switch show zero.*

| Counter in Linux | What it means | Look at |
|---|---|---|
| `rx_crc_errors` | the check value didn't fit | cable, plug, socket, glass fiber, duplex |
| `rx_length_errors` | dropped, because the length is invalid | a different limit for the largest frame |
| `rx_missed_errors` | the frame was fine, but the machine had no room for it | too little buffer or processor time, not the cable |
| `rx_dropped` | received and not processed, for example for lack of memory or because nobody wants this protocol | mostly harmless in small numbers |
| `collisions`, `tx_window_errors` | collisions, and those that came too late | half duplex on a cable where nobody expects it |

Meanings from the documentation of the kernel [[13]](#r13). `ethtool -S` shows more, with names that differ from card to card.

**How to search**: read the counters on both ends of each cable, wait ten minutes under load, read them again. Only a rising number counts, because old errors stay in the counter. The port with rising CRC errors is at the end of the bad cable. Change the cable, then the socket, then the port. If the counter rises on many ports of a cut-through switch at once, the damage comes from further away and was only passed on [[31]](#r31).

**Why it worked at 100 Mbit/s.** That speed uses only two of the four pairs. It makes as many steps per second, 125 million, but between three voltages instead of five, so they're easier to tell apart [[17]](#r17). A damaged third pair does no harm there. If a pair is missing altogether, two gigabit cards first agree on 1 Gbit/s and then can't start. Some chips fall back to 100 Mbit/s after a few attempts: one maker calls it *speed optimization* or *downshift*, with four failed attempts by default [[17]](#r17). A machine that runs at 100 Mbit/s where 1,000 is expected therefore often has a broken cable.

<a id="cd-17"></a>
## `CD-17` CSMA/CD & Minimum Frame Size
<!-- The Shared Wire | Why 64 bytes | How a cable of 1982 set a size that we still pad to -->
"Nobody may ring for less than two seconds." The computers on the old shared cable had the same rule, for the same reason: a sender only notices a collision while it's still sending.

The method has a long name: carrier sense (listen first), multiple access (many on one wire), collision detection. **CSMA/CD.**

The worst case has two stations at the two ends of the longest network:

![Two vertical lines. A's first bit reaches B at 23.2 µs. B has just started and sends a jam. The noise is back at A at 46.4 µs. A sends 512 bits, until 51.2 µs](./figures/smallest.svg)
*Figure 16: This is the long road with the two farms. The noise is back after 464 bit times. With 512 bits, A is still sending then, and learns of the collision.*

1. A starts. Its first bit travels.
2. Just before it arrives, B listens, hears nothing and starts too.
3. B notices the collision at once, and sends 32 to 48 more bits as a **jam**, so that everybody notices.
4. The noise reaches A one round trip after its start.

The specification of 1982 allows 464 bit times for this round trip and adds the longest jam of 48. The sum is the **slot time**: 464 + 48 = 512 bits = 64 bytes [[2]](#r2). Why add the jam? So that even the longest scrap that a collision leaves behind is shorter than the smallest frame. A receiver can throw away anything shorter without asking. At 10 Mbit/s that's 51.2 µs. A frame of at least 64 bytes is still being sent when the news arrives. If the collision comes later than that, something is wrong: the cable is too long, or one side doesn't follow the rules. That's a *late collision*.

The rule and the cable length hang together. At ten times the speed, the same 64 bytes last a tenth of the time, so the network may only be a tenth as long. At 1 Gbit/s, 512 bits last 0.512 µs. Even with nothing but cable in between, 5 ns per meter and there and back, that allows 51 meters. So the standard stretched the slot to 4,096 bits for this speed, with a tail behind short frames [[37]](#r37). Hardly anybody built such a shared network, because switches and full duplex had already taken over. From 10 Gbit/s on, half duplex doesn't exist anymore [[1]](#r1).

Today a switch and full duplex make collisions impossible, and nobody needs the 64 bytes anymore. They stayed, because every card and switch expects them.

<a id="cd-18"></a>
## `CD-18` Exponential Backoff
<!-- The Shared Wire |  | How stations that never speak to each other share a wire -->
After a collision, each rolls a die. After the next one, the die gets twice as many sides. So the waiting grows with the crowd, although nobody knows how large the crowd is.

The rule of 1982: after the nth collision of the same frame, wait a random number of slots from 0 to 2ᵏ − 1, where k is n, at most 10. After 16 attempts give up and report an error [[2]](#r2).

```text
$ python3 step3.py 10
   0.00 ms  noise from 10 stations: 1 waits 0, 2 waits 1, 3 waits 0, 4 waits 1, 5 waits 1, 6 waits 0, 7 waits 0, 8 waits 0, 9 waits 0, 10 waits 1
   0.05 ms  noise from 6 stations: 1 waits 2, 3 waits 0, 6 waits 1, 7 waits 2, 8 waits 2, 9 waits 1
   0.10 ms  noise from 5 stations: 2 waits 0, 3 waits 4, 4 waits 1, 5 waits 0, 10 waits 2
   0.15 ms  noise from 4 stations: 2 waits 4, 5 waits 3, 6 waits 2, 9 waits 4
   0.20 ms  noise from 4 stations: 1 waits 4, 4 waits 5, 7 waits 1, 8 waits 5
   0.26 ms  station 10 has the wire, try 3
   1.48 ms  noise from 9 stations: 1 waits 12, 2 waits 7, 3 waits 5, 4 waits 7, 5 waits 15, 6 waits 8, 7 waits 2, 8 waits 9, 9 waits 0
   1.54 ms  station 9 has the wire, try 5
   2.76 ms  noise from 8 stations: 1 waits 18, 2 waits 19, 3 waits 12, 4 waits 26, 5 waits 27, 6 waits 18, 7 waits 27, 8 waits 28
   3.43 ms  station 3 has the wire, try 6
   4.66 ms  noise from 7 stations: 1 waits 20, 2 waits 29, 4 waits 39, 5 waits 33, 6 waits 5, 7 waits 10, 8 waits 5
   4.97 ms  noise from 2 stations: 6 waits 118, 8 waits 71
   5.22 ms  station 7 has the wire, try 7
   6.45 ms  noise from 3 stations: 1 waits 120, 2 waits 87, 5 waits 37
   6.71 ms  station 4 has the wire, try 7
   8.40 ms  station 5 has the wire, try 8
   9.63 ms  station 8 has the wire, try 8
  10.96 ms  station 2 has the wire, try 8
  12.19 ms  station 6 has the wire, try 8
  13.41 ms  station 1 has the wire, try 8
done after 14.64 ms with 10 collisions. Without any: 12.29 ms
```

Ten stations want to start at the same moment. After ten collisions all ten frames are through, in 14.64 ms instead of 12.29. A collision costs one slot of 51.2 µs, a full frame 24 of them, and that's why the loss is small.

How good is it when everybody always wants to send? Robert Metcalfe and David Boggs, who built the first Ethernet at Xerox, gave a formula in 1976. Their network had 100 stations on a kilometer of cable with 3 Mbit/s, and addresses of 8 bits, so there was room for 256 [[16]](#r16). In their model, each of Q stations tries with the probability 1/Q in every slot. A slot succeeds if exactly one tries: A = (1 − 1/Q)^(Q−1). On average (1 − A)/A slots pass before that.

![Two lines and two rows of dots. Frames of 1,518 bytes keep over 90 % at any number of stations. For 64 bytes the formula falls to 37 %, while the real rule stays above 85 % up to 20 stations and falls to 41 % at 100](./figures/share.svg)
*Figure 17: Large frames keep more than 90 % of the wire even with 100 stations. Small ones lose more than half. Lines: the formula of 1976 with slots of 512 bits. Dots: the real rule, simulated by `share.py`.*

```text
$ python3 share.py
stations      64 bytes          512 bytes         1518 bytes
           formula   run    formula   run    formula   run
       1    100.0% 100.0%    100.0% 100.0%    100.0% 100.0%
       2     50.0%  99.2%     88.9%  99.4%     96.0%  99.4%
       3     44.4%  98.2%     86.5%  98.7%     95.0%  98.8%
       5     41.0%  96.9%     84.7%  97.5%     94.3%  97.8%
      10     38.7%  93.4%     83.5%  94.7%     93.8%  96.0%
      20     37.7%  85.9%     82.9%  90.4%     93.5%  94.1%
      50     37.2%  63.3%     82.6%  82.6%     93.3%  92.4%
     100     37.0%  41.4%     82.4%  77.8%     93.3%  90.8%
2 stations, 1,518 bytes: the longest row of frames from one station is 247 of 3,000 (middle of 5 runs)
10 stations, 1,518 bytes: the longest row of frames from one station is 86 of 3,000 (middle of 5 runs)
100 stations, 1,518 bytes: the longest row of frames from one station is 11 of 3,000 (middle of 5 runs)
By hand, 100 stations, 64 bytes: A = 0.99^99 = 0.370, waiting (1 - A) / A = 1.70 slots, share 1 / (1 + 1.70) = 37.0%
```

The real rule beats the formula with few stations, and that has an ugly reason. The winner of a collision starts its next frame with a small die, while the loser still holds a large one. So the winner wins again. With two stations, one of them sends 247 full frames in a row before the other gets a turn. The wire is busy, but it isn't fair. This is known as the **capture effect**.

With 100 stations the real rule falls behind the formula for large frames, 90.8 against 93.3 %, because each new frame begins with a die of two sides again and first has to learn how crowded it is. The simulation leaves out preamble and gap.

The idea outlived the wire. Programs that call an overloaded server wait exponentially longer and add a random part, for the same reason.

<a id="ta-19"></a>
## `TA-19` MAC Table
<!-- The Table | Who lives where | How Linux stores the notebook, and what happens when it's full -->
The notebook must be read for every frame: at 1 Gbit/s up to 1.5 million times a second per port. So it's a hash table: a computation on the address gives the place at once, without searching.

In Linux, the key of a line has 8 bytes: the MAC address with 6, and the number of the virtual network (VLAN) with 2 [[9]](#r9). The line holds the port, the time of the last frame from this sender, and some flags. Learning is one function. This is its heart in version 6.18, shortened, with comments added for this page [[7]](#r7):

```c
fdb = fdb_find_rcu(&br->fdb_hash_tbl, addr, vid);      /* addr: the SOURCE of the frame */
if (likely(fdb)) {
        if (unlikely(test_bit(BR_FDB_LOCAL, &fdb->flags)))
                br_warn(br, "received packet on %s with own address as source address ...");
        else {
                if (now != fdb->updated)
                        fdb->updated = now;            /* seen again: the 300 s start anew */
                if (unlikely(source != READ_ONCE(fdb->dst)))
                        WRITE_ONCE(fdb->dst, source);  /* other port than before: moved */
        }
} else
        fdb_create(br, source, addr, vid, flags);      /* new */
```

- **The last one to speak is believed.** There's no question back and no proof. That makes moving easy, and it's the weakness behind every topic that follows.
- **The warning about its own address** means that a frame which this machine sent has come back, or that somebody has the same address. In practice it's often the first sign of a loop.
- **300 s** is the default life [[8]](#r8). When the layout of the network has just changed, Linux uses 15 s instead, so that old lines disappear quickly [[7]](#r7).

**When the table is full**, new names aren't learned, and frames for them are flooded. Ursel can cause that on purpose. Her machine at port 5 invents 5,000 senders in a moment:

```text
$ python3 step4.py full
   0 s  port 3  10 -> 20  goes to 9 ports: [1, 2, 4, 5, 6, 7, 8, 9, 10] unknown, so everywhere
   0 s  port 8  20 -> 10  goes to port 3                             learned from the first frame
   1 s  port 3  10 -> 20  goes to port 8                             learned from the answer
        4096 entries, the table is full
   3 s  port 1  01 -> 20  goes to port 8                             learned before the flood of names
   4 s  port 8  20 -> 01  goes to 9 ports: [1, 2, 3, 4, 5, 6, 7, 9, 10] no room for the gateway: port 5 reads along
```

The frames between printer and laptop still take the direct way. But the gateway hadn't spoken yet and finds no room, so everything for it now passes Ursel too. The attack is old and needs no skill. The cure is a limit of names per port, which managed switches call *port security* (exercise 5 builds it). It has a price: a wireless access point or a computer with virtual machines rightly shows many names on one port, and a tight limit cuts them off. The Linux bridge can limit the learned lines too, but as a total for the whole bridge. If the attacker uses it up, the others aren't learned [[7]](#r7).

The box itself is small. The one in the picture has 4 K lines and buffers 1.5 Mbit, room for 123 full frames [[14]](#r14).

How a large switch looks up hundreds of thousands of names in a few nanoseconds is in [Switching Chips & Forwarding Tables](../../network-hardware/switching-chips-forwarding-tables/README.md).

![A small black switch with six yellow and gray cables, and a tiny computer lying on top of it](./figures/small-switch.jpg)
*Figure 18: A small switch with a Raspberry Pi 4 on top. The label on its front says TL-SG108E: eight sockets, and a table for 4 K names, as in the reference office. Photo: RAIL P ( RAIL.PHOTOGRAPHY ), [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Raspberry_Pi_4_on_a_network_switch.jpg). Scaled down.*

<a id="ta-20"></a>
## `TA-20` Broadcast Storm
<!-- The Table |  | How one cable too many fills a network with a single question -->
Somebody finds a loose cable under a desk and plugs its other end into the nearest socket. Now two switches are connected by two cables. Or one switch is connected to itself.

On the road, a call ends when somebody hangs up. A frame has no end of its own. An IP packet carries a number that every router lowers by one until it's 0 ([IPv4 & IPv6](../../ip-addressing/ipv4-ipv6/README.md)). **The Ethernet frame has no such number.** The switches do exactly what they should: a broadcast goes out on all ports except the one it came from. So it comes back on the other cable, and goes round again.

![A laptop asks one question. Switch A sends it to B over cable 1, B sends it back over cable 2, and at every pass each machine at B gets a copy](./figures/loop.svg)
*Figure 19: One of the two copies. The other starts on cable 2 and circles the opposite way. At every pass, the machines get another copy.*

```text
$ python3 storm.py
one hop 2.676 us, one frame occupies 0.672 us, full wire 1,488,095 frames/s
two cables    frames/s for each machine at B   it can take   load of a cable
  1 broadcasts            373,700                  373,700           12.6%
  2 broadcasts            747,300                  747,300           25.1%
  3 broadcasts          1,120,700                1,120,700           37.7%
  4 broadcasts          1,494,000                1,488,095           50.2%
  6 broadcasts          2,240,100                1,488,095           75.3%
  8 broadcasts          2,972,400                1,488,095           99.9%
 12 broadcasts          2,972,400                1,488,095           99.9%
by hand: a copy is back after 2 x 2.676 = 5.352 us, so it passes 186,846 times a second
two copies circle: 373,692/s at every machine (25.1% of its cable), one of them in each cable and direction (12.6%)
three cables, one broadcast
from   0.0 us  load of a cable  40.0%,    0 copies on the way or waiting
from   6.7 us  load of a cable  60.0%,   12 copies on the way or waiting
from  13.4 us  load of a cable 100.0%,   42 copies on the way or waiting
from  20.2 us  load of a cable 100.0%,  102 copies on the way or waiting
from  26.9 us  load of a cable 100.0%,  162 copies on the way or waiting
from  33.6 us  load of a cable 100.0%,  222 copies on the way or waiting
from  40.3 us  load of a cable 100.0%,  282 copies on the way or waiting
from  47.0 us  load of a cable 100.0%,  342 copies on the way or waiting
from  53.8 us  load of a cable 100.0%,  402 copies on the way or waiting
from  60.5 us  load of a cable 100.0%,  462 copies on the way or waiting
```

By hand, with two cables: a small frame needs 0.576 µs onto the cable, 0.1 µs along it and 2 µs in the switch, so 2.676 µs per hop. After two hops, 5.352 µs, it's back, so one copy passes 186,846 times a second. But two copies are on the way, because switch A put one on each cable, and they circle in opposite directions. **One single question therefore arrives at every machine about 373,700 times a second**, a quarter of what its cable can carry. Between the switches, each direction of a cable carries only one of the two copies, an eighth. And the question doesn't go away when the next one comes.

![Two lines over the number of broadcasts. The cable of every machine is full after 4, the cable between the switches after 8. Simulated dots lie on the second line](./figures/storm.svg)
*Figure 20: Every broadcast since the mistake is still there. After four of them, each machine's own cable is full. Computed and simulated by `storm.py`.*

At the rate counted in 2004, the ten machines of the office ask 0.36 questions a second on average ([Broadcast Domain](#sw-09)). So every cable is full about 4 / 0.36 = 11 seconds after the click of the plug. With fifty machines it takes 4 / 1.8 = 2.2 seconds. With three cables it doesn't even need a second question. Each copy turns into two at every hop, and one frame fills the cables within 14 µs.

The storm also destroys the notebook. The circling copies still carry the laptop's name as sender, and they arrive on the cable between the switches. So switch A believes that the laptop lives there. In the program, the two cables have the numbers 101 and 102:

```text
$ python3 step5.py 2
pass 1:    2 copies on the way, switch A believes that the laptop is at its own port 1
pass 2:    2 copies on the way, switch A believes that the laptop is at its own port 1
pass 3:    2 copies on the way, switch A believes that the laptop is at cable 101, which is wrong
pass 4:    2 copies on the way, switch A believes that the laptop is at cable 101, which is wrong
pass 5:    2 copies on the way, switch A believes that the laptop is at cable 101, which is wrong
pass 6:    2 copies on the way, switch A believes that the laptop is at cable 101, which is wrong
pass 7:    2 copies on the way, switch A believes that the laptop is at cable 101, which is wrong
pass 8:    2 copies on the way, switch A believes that the laptop is at cable 101, which is wrong
Stopped by the program. The switches would go on.
```

Even frames that aren't broadcasts now go astray. A name that keeps changing its port is called **MAC flapping**, and switches report it in their logs. It's the most useful line of the whole incident: it names two ports, and the loop is between them.

**What prevents it**

- **[Spanning Tree Protocol](../spanning-tree-protocol/README.md)**: the switches talk to each other, find the extra ways and block them. If a cable breaks, a blocked one is opened. The Linux bridge has it switched off by default [[10]](#r10).
- **Storm control**: a port passes on only so many broadcasts per second. It doesn't end the loop, but it leaves room to work. The limit has to lie above what's normal: at the rate of 2004, 119 in the busiest second for 254 machines.
- **Smaller broadcast domains**: the accident stays in one piece.
- **Routing instead of switching** between the racks. Several cables are then wanted, and all of them carry traffic.

**What to do when it happens**: pull the cables between the switches one after the other, until the lights calm down. Remote access is no help, since it runs over the same network.

<a id="ta-21"></a>
## `TA-21` Duplicate & Random MAC Addresses
<!-- The Table |  | How likely two equal names are, and what they look like -->
Two farms with the same ring, and both get up. In a switched network it's worse: only one of them gets the answer, and it's always the one that spoke last.

```text
$ python3 step4.py twins
   0 s  port 3  10 -> 01  goes to 9 ports: [1, 2, 4, 5, 6, 7, 8, 9, 10] the real laptop asks
   5 s  port 4  10 -> 01  goes to 9 ports: [1, 2, 3, 5, 6, 7, 8, 9, 10] its twin asks
   6 s  port 1  01 -> 10  goes to port 4                             the answer to both
  10 s  port 3  10 -> 01  goes to port 1                             the real laptop asks
  15 s  port 4  10 -> 01  goes to port 1                             its twin asks
  16 s  port 1  01 -> 10  goes to port 4                             the answer to both
```

Both machines can send. But the switch corrects its line with each frame, so all answers go to the twin that sent last. The user says "the network drops every few seconds", and changing the cable doesn't help.

Where twins come from:

- **Copies.** Somebody copies a virtual machine with its settings, and the name is one of them.
- **Chance.** Whoever rolls a name has to roll enough bits. The library libvirt keeps the first three bytes and rolls the other 24 bits [[26]](#r26). Linux itself rolls all 48 and then sets the two special ones, so 46 remain [[12]](#r12).

```text
$ python3 sums.py names
machines   24 random bits   46 random bits
      50         0.0073%      0.0000000%
   1,000         2.9334%      0.0000007%
  10,000        94.9204%      0.0000710%
24 bits: 16,777,216 names, 46 bits: 70,368,744,177,664, 48 bits: 281,474,976,710,656
```

By hand: 1,000 machines make 1,000 × 999 / 2 = 499,500 pairs. Divided by 16.8 million names that's 0.0298 expected twins, so a chance of 2.9 %. With 10,000 machines in one Ethernet it's 95 %. With 46 bits it's one in 1.4 million. Twins only do harm inside the same broadcast domain, so many small networks help here too. Good management software also remembers which names it has handed out.

<a id="rc-22"></a>
## `RC-22` GitHub: The Switches That Couldn't Learn
<!-- Real Cases | It happened | Why a network was full although nothing was in a loop -->
**What people saw.** On Friday, November 30, 2012, GitHub was slow or returned errors for the whole day, and it was completely gone for 18 minutes [[18]](#r18).

**What had been changed.** Until then each switch was connected to those in the neighboring racks, one after the other. GitHub built a tree instead: a pair of aggregation switches at the top, and below them two switches in each server cabinet, called A and B.

| When | What happened |
|---|---|
| Thursday, November 29 | The B switches are moved to the new network. Small hiccups, otherwise as planned |
| Friday morning | The A switches follow. At the last one, a wrong setting creates a loop. The switches notice it and block links, as they should. It's repaired quickly |
| after that | The network stays slow. All links between cabinets and aggregation are full. The team suspects a broadcast storm |
| most of the day | They check every port for a loop. When they unplug single links, a second wrong setting switches off the redundant ones as well. During this work comes the 18-minute outage |
| Friday night | Five hours with the maker of the switches. They find that the aggregation switches lack many MAC addresses |
| Saturday, 6:00 Pacific time | Some processes on these switches are restarted. They learn again, and everything is back to normal |

**What happened inside.** The aggregation switches didn't learn a considerable part of the names. The report puts it down to a bug. Every frame for a missing name was flooded to all cabinets, and only one of them needed it.

![One frame from server 1 reaches the aggregation switch, where the address is missing. Four copies leave it. One goes to the right cabinet, the others are thrown away there](./figures/github.svg)
*Figure 21: The same picture as the cabinet's first call, but for every call. The number of cabinets is chosen for the drawing, the report doesn't give it.*

**The cause** was a fault in the switches' software. The maker found it with the collected data, and a repair was announced for the next week or so. Name and model aren't in the report.

**What GitHub announced**: a copy of the network for tests, more monitoring, exercises for incidents, and calling the maker at the first sign of trouble. They wrote that they had fixed on the idea of a loop, and that this blinded them to other causes.

**How to tell the two apart.** Both fill all links. In a storm the frames are broadcasts, and the same few come again and again. In a flood from missing names they're ordinary frames for single machines, each one new, and they arrive at ports where the addressee doesn't live. One capture at an idle port shows which it is. Then compare the number of lines in the table with the number of machines.

In the language of the road: the cabinet in the village had lost its pencil, so it rang everywhere, and all day long people searched for two wires that touched.

<a id="rc-23"></a>
## `RC-23` Phones: A New Name for Every Network
<!-- Real Cases |  | Why phones invent names, and how they were recognized all the same -->
**What people saw.** A phone with Wi-Fi switched on asks again and again which networks are near. Each question carried its name from the factory. Whoever put receivers in a shop or a city could follow a phone from street to street, without its owner ever connecting to anything.

**What the makers did.** Phones began to use invented names while they searched. A study of March 2017 by Jeremy Martin and others looked at how well that worked. The authors had collected 2.6 million different names in the air, and 1.39 million of them were random ones [[19]](#r19). That doesn't mean that half of the phones did it, and the authors say so: one phone can leave behind thousands of random names.

**What was wrong.** They could see through the random names of about 96 % of the Android phones:

- Some phones sent frames with their real name in between.
- The content of the questions betrayed them. Which fields a phone sends, and in which order, is nearly a fingerprint.
- As soon as a phone connected to a network, it used its real name again.
- With a method of their own, which provoked an answer to the real name, they could track every device that they tested, whatever its maker.

**What was changed since.** Phones now also use an invented name when they connect:

| | Name per network | When it changes |
|---|---|---|
| Apple, since iOS 14 | yes, by default | since iOS 18: networks with WPA2 or better keep one name (*Fixed*). For open or weakly protected ones it changes every 2 weeks (*Rotating*) [[20]](#r20) |
| Android, since version 10 | yes, by default | it stays until the phone is reset to its factory state. Version 12 and later can change it from connection to connection in some cases, for example if an app asks for it [[21]](#r21) |

The IETF has compared the systems, also Debian Linux and Windows 10, with tests from 2021 [[22]](#r22).

**What it breaks.** Everything that uses the name as an identity: lists of permitted devices, the hotel login that recognizes you, parental controls, fixed addresses from [DHCP](../dhcp/README.md), and any count of visitors. The study is the reason to be careful in the other direction as well: a random name alone doesn't make a phone invisible.

In the language of the road: Halvard now has a different ring in every village. Ursel recognized him all the same for a long time, by the way he turned the crank.

<a id="rc-24"></a>
## `RC-24` Flannel: Two Programs Name One Card
<!-- Real Cases |  | How an update of systemd cut the traffic between machines -->
**What people saw.** Flannel connects the containers of a Kubernetes cluster across machines. On July 3, 2019 a user reported that with systemd 242 all traffic between containers on different machines was lost [[23]](#r23).

**What happened inside.** On each machine, flannel creates a virtual network card called `flannel.1` and tells the other machines its MAC address. They send their frames to this name ([VXLAN](../../routing/software-defined-overlay-networks/README.md)). Then a second program gave the card another name.

```mermaid
sequenceDiagram
    participant F as flannel
    participant C as card flannel.1<br/>on machine 2
    participant S as systemd-udevd
    participant M as machine 1
    F->>C: create, name …c6:a4
    F->>M: machine 2 is …c6:a4
    S->>C: new default:<br/>name …ea:7a
    M->>C: frame for …c6:a4
    Note over C: That isn't me.<br/>Thrown away
```
*Figure 22: The values are from the report: the card had `d6:02:e3:df:ea:7a`, while machine 1 still held `5e:89:db:49:c6:a4`. The order of the last two steps is what the report describes, its times aren't given.*

Look at the first bytes. `d6` is 11010110 and `5e` is 01011110. Both end in 10: one machine, set locally. Both names were rolled or computed, and neither is wrong. They only don't agree.

**The cause** was a changed default. Version 242 of systemd extended its rule `MACAddressPolicy=persistent` to bridges, tunnels and similar cards, so that they get the same name after each restart. The release notes say so in their first entry [[25]](#r25).

**What was changed.** Since version 0.15.1, with a change merged in October 2021, flannel chooses the name before it creates the card [[38]](#r38). systemd leaves a card alone that was created with a name [[24]](#r24). Until then users could set the policy to `none` for these cards. How many clusters were hit isn't public.

In the language of the road: Ingeborg had told everybody her ring, and at night the telephone company changed the bell.

**Two lessons from the three cases.** The network believes a name without asking. So a missing line (GitHub) or a changed name (flannel) shows up as slowness or silence, not as an error message at the sender. And whatever stays the same, a name or only the way of asking, lets others recognize a device (phones).

# Build your own
A wire on which everybody hears everything, real frames with a check value, collisions, and then a switch that learns. Python 3.9 or later, nothing to install. Nothing is really sent, so you need no special rights.

<a id="by-25"></a>
## `BY-25` A Shared Wire
<!-- Build Your Own | Python | From a shout in the room to a frame with a check value -->
Put all files in one folder. The first is the party line in fifteen lines.

```python
# Step 1: one wire, and everybody hears everything. Run: python3 step1.py
EVERYBODY = "ff:ff:ff:ff:ff:ff"
STATIONS = {"laptop": "00:00:5e:00:53:10", "printer": "00:00:5e:00:53:20", "tablet": "00:00:5e:00:53:30"}

def shout(sender, to, text):
    print(f"{sender} sends to {to}: {text}")
    for name, own in STATIONS.items():
        if name != sender:
            print(f"   {name:8} hears it and", "keeps it" if to in (own, EVERYBODY) else "throws it away")

if __name__ == "__main__":
    shout("laptop", STATIONS["printer"], "print page 1")
    shout("laptop", EVERYBODY, "who has 10.20.0.20?")
```

```text
$ python3 step1.py
laptop sends to 00:00:5e:00:53:20: print page 1
   printer  hears it and keeps it
   tablet   hears it and throws it away
laptop sends to ff:ff:ff:ff:ff:ff: who has 10.20.0.20?
   printer  hears it and keeps it
   tablet   hears it and keeps it
```

The second step makes a real frame out of it: names as 6 bytes, the type, filling up to 46 bytes, and the check value. `crc32` is the division on paper from [CRC-32](#ck-15), bit by bit: any flipped bit changes the rest.

```python
# Step 2: a real frame, with filling and check value. Run: python3 step2.py, or python3 step2.py damage
import sys
from step1 import STATIONS, EVERYBODY

def mac(text):
    parts = text.split(":")
    if len(parts) != 6 or any(len(p) != 2 for p in parts):
        raise ValueError(f"not a MAC address: {text!r}")
    return bytes.fromhex("".join(parts))

def crc32(data):
    rest = 0xFFFFFFFF
    for byte in data:
        rest ^= byte
        for _ in range(8):
            rest = rest >> 1 ^ (0xEDB88320 if rest & 1 else 0)
    return rest ^ 0xFFFFFFFF

def build(to, sender, kind, data):
    if len(data) > 1500:
        raise ValueError(f"{len(data)} bytes don't fit, 1500 is the limit")
    body = mac(to) + mac(sender) + kind.to_bytes(2, "big") + data.ljust(46, b"\0")
    return body + crc32(body).to_bytes(4, "little")

def read(frame):
    if not 64 <= len(frame) <= 1518:
        raise ValueError(f"length {len(frame)}")
    if crc32(frame[:-4]).to_bytes(4, "little") != frame[-4:]:
        raise ValueError("check value doesn't fit")
    return frame[0:6].hex(":"), frame[6:12].hex(":"), int.from_bytes(frame[12:14], "big"), frame[14:-4]

if __name__ == "__main__":
    frame = build(STATIONS["printer"], STATIONS["laptop"], 0x88B5, b"print page 1")   # 0x88b5: free for experiments
    if sys.argv[1:] == ["damage"]:
        frame = frame[:20] + bytes([frame[20] ^ 0b00000100]) + frame[21:]
    print(len(frame), "bytes:", frame.hex(" ", 2))
    try:
        to, sender, kind, data = read(frame)
        print(f"to {to}, from {sender}, type {kind:04x}, {len(data)} bytes, text {data.rstrip(bytes(1))}")
    except ValueError as why:
        print("thrown away:", why)
```

```text
$ python3 step2.py
64 bytes: 0000 5e00 5320 0000 5e00 5310 88b5 7072 696e 7420 7061 6765 2031 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 5ded a113
to 00:00:5e:00:53:20, from 00:00:5e:00:53:10, type 88b5, 46 bytes, text b'print page 1'
```

Compare the first 14 bytes with the table of [Frame Bytes](#wi-14). The text needs 12 bytes, the rest up to 46 is filling. **Break it**: flip one bit on the way.

```text
$ python3 step2.py damage
64 bytes: 0000 5e00 5320 0000 5e00 5310 88b5 7072 696e 7420 7461 6765 2031 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 0000 5ded a113
thrown away: check value doesn't fit
```

`7061` has become `7461`, "page" would be "tage". The receiver throws the frame away, and nobody tells the sender.

The third step is the shared wire with its rule for collisions.

```python
# Step 3: two who start at the same moment. Run: python3 step3.py, or python3 step3.py 10
import random, sys
SLOT = 51.2                                    # microseconds: 512 bits at 10 Mbit/s
FRAME = 24                                     # slots that a frame of 1,518 bytes occupies, rounded up

def share_wire(count, seed=4, show=print):
    dice = random.Random(seed)
    ready = {n: 0 for n in range(1, count + 1)}  # the slot in which each one wants to start
    tries = dict.fromkeys(ready, 0)
    now = collisions = 0
    while ready:
        now = max(now, min(ready.values()))
        start = [n for n, slot in ready.items() if slot <= now]
        for n in start:
            tries[n] += 1
        if len(start) == 1:
            show(f"{now * SLOT / 1000:7.2f} ms  station {start[0]} has the wire, try {tries[start[0]]}")
            del ready[start[0]]
            now += FRAME
            continue
        collisions += 1
        now += 1
        for n in start:
            if tries[n] == 16:
                show(f"station {n} gives up")
                del ready[n]
            else:
                ready[n] = now + dice.randrange(2 ** min(tries[n], 10))
        waits = ", ".join(f"{n} waits {ready[n] - now}" for n in start if n in ready)
        show(f"{(now - 1) * SLOT / 1000:7.2f} ms  noise from {len(start)} stations: {waits}")
    return now * SLOT / 1000, collisions

if __name__ == "__main__":
    count = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    if not 1 <= count <= 1024:
        sys.exit("1 to 1024 stations")
    end, noise = share_wire(count)
    print(f"done after {end:.2f} ms with {noise} collisions. Without any: {count * FRAME * SLOT / 1000:.2f} ms")
```

```text
$ python3 step3.py
   0.00 ms  noise from 2 stations: 1 waits 0, 2 waits 1
   0.05 ms  station 1 has the wire, try 2
   1.28 ms  station 2 has the wire, try 2
done after 2.51 ms with 1 collisions. Without any: 2.46 ms
```

Run it with 10 for the crowd of [Exponential Backoff](#cd-18), or with 100.

<a id="by-26"></a>
## `BY-26` A Learning Switch
<!-- Build Your Own |  | Thirty lines that do what the box under your desk does -->
The switch checks, forgets, learns, looks up and floods, in this order. `receive` returns the ports on which the frame leaves.

```python
# Step 4: the switch. It learns from senders. Run: python3 step4.py, or with: move, silence, twins, full
import sys
from step2 import build, read, STATIONS, EVERYBODY
LAPTOP, PRINTER, GATEWAY = STATIONS["laptop"], STATIONS["printer"], "00:00:5e:00:53:01"

class Switch:
    def __init__(self, ports, room=4096, life=300):
        self.ports, self.room, self.life, self.table = ports, room, life, {}

    def receive(self, port, frame, now=0):
        """Returns the ports on which the frame goes out."""
        try:
            to, sender, _, _ = read(frame)
        except ValueError:
            return []                                      # damaged: thrown away here
        if int(sender[:2], 16) & 1:
            return []                                      # a group can't be a sender
        self.table = {m: e for m, e in self.table.items() if now - e[1] < self.life}
        if sender in self.table or len(self.table) < self.room:
            self.table[sender] = (port, now)               # learn, or move, or refresh
        if to in self.table:
            out = self.table[to][0]
            return [] if out == port else [out]
        return [p for p in self.ports if p != port]        # unknown, or for everybody: flood

def say(switch, now, port, sender, to, what):
    out = switch.receive(port, build(to, sender, 0x88B5, b"x"), now)
    where = "nowhere" if not out else f"port {out[0]}" if len(out) == 1 else f"{len(out)} ports: {out}"
    print(f"{now:4} s  port {port}  {sender[-2:]} -> {to[-2:]}  goes to {where:34} {what}")
    return out

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "talk"
    s = Switch(range(1, 11))
    if mode != "twins":
        say(s, 0, 3, LAPTOP, PRINTER, "unknown, so everywhere")
        say(s, 0, 8, PRINTER, LAPTOP, "learned from the first frame")
        say(s, 1, 3, LAPTOP, PRINTER, "learned from the answer")
    if mode == "move":                                     # the laptop moves from the small switch at port 3 to port 10
        say(s, 9, 8, PRINTER, LAPTOP, "LOST: port 3 is up, but the laptop is gone")
        say(s, 10, 10, LAPTOP, EVERYBODY, "its first word at the new place")
        say(s, 11, 8, PRINTER, LAPTOP, "found again")
    elif mode == "silence":
        say(s, 300, 3, LAPTOP, PRINTER, "the entry is 300 s old: gone")
    elif mode == "twins":                                  # a second machine with the laptop's address at port 4
        for second in range(0, 20, 10):
            say(s, second, 3, LAPTOP, GATEWAY, "the real laptop asks")
            say(s, second + 5, 4, LAPTOP, GATEWAY, "its twin asks")
            say(s, second + 6, 1, GATEWAY, LAPTOP, "the answer to both")
    elif mode == "full":                                   # Ursel, at port 5, invents 5,000 senders
        for n in range(5000):
            s.receive(5, build(EVERYBODY, "02:00:00:00:" + n.to_bytes(2, "big").hex(":"), 0x88B5, b""), 2)
        print(f"        {len(s.table)} entries, the table is full")
        say(s, 3, 1, GATEWAY, PRINTER, "learned before the flood of names")
        say(s, 4, 8, PRINTER, GATEWAY, "no room for the gateway: port 5 reads along")
    elif mode != "talk":
        sys.exit("modes: move, silence, twins, full")
```

```text
$ python3 step4.py
   0 s  port 3  10 -> 20  goes to 9 ports: [1, 2, 4, 5, 6, 7, 8, 9, 10] unknown, so everywhere
   0 s  port 8  20 -> 10  goes to port 3                             learned from the first frame
   1 s  port 3  10 -> 20  goes to port 8                             learned from the answer
```

That's the cabinet's comic, line by line. Now let the laptop move from port 3 to port 10. It was connected there through a second small switch, so the cable at port 3 stays plugged in and the big switch notices nothing:

```text
$ python3 step4.py move
   0 s  port 3  10 -> 20  goes to 9 ports: [1, 2, 4, 5, 6, 7, 8, 9, 10] unknown, so everywhere
   0 s  port 8  20 -> 10  goes to port 3                             learned from the first frame
   1 s  port 3  10 -> 20  goes to port 8                             learned from the answer
   9 s  port 8  20 -> 10  goes to port 3                             LOST: port 3 is up, but the laptop is gone
  10 s  port 10  10 -> ff  goes to 9 ports: [1, 2, 3, 4, 5, 6, 7, 8, 9] its first word at the new place
  11 s  port 8  20 -> 10  goes to port 10                            found again
```

After 9 seconds a frame is lost, because the switch still believes in port 3. The first word from the new place repairs it. That's why systems that move virtual machines let the new host send a frame in their name at once. The modes `silence`, `twins` and `full` show the other cases.

**Break it properly**: connect two of these switches with more than one cable.

```python
# Step 5: two switches and too many cables. Run: python3 step5.py 1, or 2, or 3
import sys
from step4 import Switch, build, LAPTOP, EVERYBODY

def passes(cables, limit=8):
    """One broadcast enters switch A. Yields the copies on the cables, and frames per machine, pass by pass."""
    links = list(range(101, 101 + cables))
    a, b = Switch([1, 2] + links), Switch([1, 2] + links)
    frame = build(EVERYBODY, LAPTOP, 0x88B5, b"who has 10.20.0.20?")
    flying = [("B", p) for p in a.receive(1, frame) if p > 100]
    for number in range(1, limit + 1):
        if not flying:
            return
        yield number, len(flying), a.table[LAPTOP][0]
        landed, flying = flying, []
        for side, port in landed:
            switch, other = (b, "A") if side == "B" else (a, "B")
            flying += [(other, p) for p in switch.receive(port, frame) if p > 100]

if __name__ == "__main__":
    cables = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    if not 1 <= cables <= 4:
        sys.exit("1 to 4 cables")
    for number, copies, port in passes(cables):
        place = "its own port 1" if port == 1 else f"cable {port}, which is wrong"
        print(f"pass {number}: {copies:4} copies on the way, switch A believes that the laptop is at {place}")
    print("The broadcast has ended." if cables == 1 else "Stopped by the program. The switches would go on.")
```

```text
$ python3 step5.py 1
pass 1:    1 copies on the way, switch A believes that the laptop is at its own port 1
The broadcast has ended.
```

```text
$ python3 step5.py 3
pass 1:    3 copies on the way, switch A believes that the laptop is at its own port 1
pass 2:    6 copies on the way, switch A believes that the laptop is at its own port 1
pass 3:   12 copies on the way, switch A believes that the laptop is at cable 102, which is wrong
pass 4:   24 copies on the way, switch A believes that the laptop is at cable 102, which is wrong
pass 5:   48 copies on the way, switch A believes that the laptop is at cable 102, which is wrong
pass 6:   96 copies on the way, switch A believes that the laptop is at cable 102, which is wrong
pass 7:  192 copies on the way, switch A believes that the laptop is at cable 102, which is wrong
pass 8:  384 copies on the way, switch A believes that the laptop is at cable 102, which is wrong
Stopped by the program. The switches would go on.
```

With one cable the question ends after one pass. With three, the copies double at every pass: 3, 6, 12. The program stops after eight. Real switches stop when the cables are full, and then they throw away everybody's frames.

What the toy leaves out: ports have no speed here, so nothing queues and nothing is lost. `storm.py` adds the time. To send real frames you'd need a raw socket and administrator rights.

<a id="by-27"></a>
## `BY-27` Exercises
<!-- Build Your Own |  | Five tasks from reading bytes to protecting the table -->
**1.** A frame begins with `33 33 00 00 00 01 00 00 5e 00 53 20 86 dd`. For whom is it, from whom, and what's in it?

<details><summary>Answer</summary>

```text
$ python3 answers.py 1
to 33:33:00:00:00:01: first byte 00110011, group True, set locally True
from 00:00:5e:00:53:20: the printer True, type 86dd: IPv6
```

`33` is 00110011. The last bit is 1, so it's a group, and the bit before it is 1 as well. Names with `33:33` in front are the groups of IPv6 [[3]](#r3), and `…00:01` is the group of all machines. The printer says something to all of them.

</details>

**2.** A company rolls the last 24 bits of the names of its virtual machines. From how many machines in one Ethernet on is a pair of twins more likely than not?

<details><summary>Answer</summary>

```text
$ python3 answers.py 2
1,000 machines: 2.9%. One chance in two from 4,824 machines on
```

That's far fewer than the 16.8 million names, because every new machine can collide with each earlier one. A quick estimate: 1.18 × √(16.8 million) = 4,800.

</details>

**3.** Two switches are connected by three cables, and nothing limits them. How many copies of one broadcast are on the way at pass 10? What would help that every IP packet has and a frame doesn't?

<details><summary>Answer</summary>

```text
$ python3 answers.py 3
three cables, pass 10: 1,536 copies, by formula 3 x 2^9 = 1,536
```

Three copies at pass 1, and doubled nine times. A field that every switch lowers by one would end it, as the hop limit does in IP. With a limit of 64, the count would still reach 3 × 2⁶³ copies if the cables had room for them. So it would end the circling, but not prevent the storm.

</details>

**4.** A log server sits at port 8. The laptop sends it a line every second. The server only receives and never answers. What does the switch do after five minutes, and what helps?

<details><summary>Answer</summary>

```text
$ python3 answers.py 4
log server silent: 3,301 of 3,600 seconds flooded to all ports
log server one frame every 60 s: 0 of 3,600 seconds flooded to all ports
```

The switch learns from senders only. The server's line is 300 seconds old at second 300, and from then on each log line goes to all machines: 3,600 − 299 = 3,301 times in the hour. It helps if the server sends anything at all more often than every 300 seconds. A fixed line in the switch works as well, until somebody moves the server to another port.

</details>

**5.** Protect the switch from Ursel: no port may bring more than three names. Drop the frames of further senders.

<details><summary>Answer</summary>

```python
class Guarded(Switch):
    """At most `limit` senders per port. More of them are dropped, not learned."""
    limit = 3
    def receive(self, port, frame, now=0):
        sender = frame[6:12].hex(":")
        known = [m for m, (p, seen) in self.table.items() if p == port and now - seen < self.life]
        if sender not in known and len(known) >= self.limit:
            return []
        return super().receive(port, frame, now)
```

```text
$ python3 answers.py 5
Switch    4096 entries, printer to gateway goes to [1, 2, 3, 4, 5, 6, 7, 9, 10]
Guarded      5 entries, printer to gateway goes to [1]
```

The unprotected switch has a full table and floods the printer's frames for the gateway to port 5 as well. The guarded one has five lines: three of Ursel's invented names, the gateway and the printer. The frame goes to port 1 only. In this form, a port with a wireless access point would be cut off after its third phone.

</details>

All answers come from one program. It needs the files of steps 1, 2, 4 and 5 in the same folder:

<details><summary>answers.py</summary>

```python
# The answers to the exercises, computed. Run: python3 answers.py 1 (to 5)
import math, sys
from step2 import build, STATIONS, EVERYBODY
from step4 import Switch, LAPTOP, PRINTER, GATEWAY
from step5 import passes

def one():
    head = bytes.fromhex("33 33 00 00 00 01 00 00 5e 00 53 20 86 dd")
    first = head[0]
    print(f"to {head[:6].hex(':')}: first byte {first:08b}, group {bool(first & 1)}, set locally {bool(first & 2)}")
    print(f"from {head[6:12].hex(':')}: the printer {head[6:12].hex(':') == PRINTER}, type {head[12:].hex()}: IPv6")

def two():
    n = 1
    while -math.expm1(-n * (n - 1) / 2 / 2 ** 24) < 0.5:
        n += 1
    print(f"1,000 machines: {-math.expm1(-1000 * 999 / 2 / 2 ** 24):.1%}. One chance in two from {n:,} machines on")

def three():
    copies = [c for _, c, _ in passes(3, limit=10)]
    print(f"three cables, pass 10: {copies[-1]:,} copies, by formula 3 x 2^9 = {3 * 2 ** 9:,}")
    assert copies[-1] == 1536

def four():
    for name, speaks in (("silent", None), ("one frame every 60 s", 60)):
        s, flooded = Switch(range(1, 11)), 0
        s.receive(8, build(EVERYBODY, PRINTER, 0x88B5, b""), 0)            # the log server starts and says hello
        for second in range(1, 3601):
            if speaks and second % speaks == 0:
                s.receive(8, build(GATEWAY, PRINTER, 0x88B5, b""), second)
            flooded += len(s.receive(3, build(PRINTER, LAPTOP, 0x88B5, b"log"), second)) > 1
        print(f"log server {name}: {flooded:,} of 3,600 seconds flooded to all ports")

class Guarded(Switch):
    """At most `limit` senders per port. More of them are dropped, not learned."""
    limit = 3
    def receive(self, port, frame, now=0):
        sender = frame[6:12].hex(":")
        known = [m for m, (p, seen) in self.table.items() if p == port and now - seen < self.life]
        if sender not in known and len(known) >= self.limit:
            return []
        return super().receive(port, frame, now)

def five():
    for kind in (Switch, Guarded):
        s = kind(range(1, 11))
        for n in range(5000):
            s.receive(5, build(EVERYBODY, "02:00:00:00:" + n.to_bytes(2, "big").hex(":"), 0x88B5, b""), 2)
        s.receive(1, build(EVERYBODY, GATEWAY, 0x88B5, b""), 3)
        out = s.receive(8, build(GATEWAY, PRINTER, 0x88B5, b""), 4)
        print(f"{kind.__name__:8} {len(s.table):5} entries, printer to gateway goes to {out}")

if __name__ == "__main__":
    todo = {"1": one, "2": two, "3": three, "4": four, "5": five}
    if len(sys.argv) != 2 or sys.argv[1] not in todo:
        sys.exit("a number from 1 to 5")
    todo[sys.argv[1]]()
```

</details>

The other programs of this page: `journey.py` (the times of the slow motion), `frame.py` (the bytes), `crc.py` (the check value), `share.py` (the shared wire), `storm.py` (the loop) and `sums.py` with `broadcast`, `names`, `cable` or `speeds`.

# Reference
The mistakes that cost the most time, and the sources.

<a id="rf-28"></a>
## `RF-28` What People Get Wrong
<!-- Reference |  | Eight sentences that sound right -->
| People say | It's rather like this |
|---|---|
| "The MAC address identifies my computer on the internet" | It ends at the first router. A website sees it only if a program on your machine sends it along, or if the machine still builds its IPv6 address in the old way, with the MAC address inside. The IETF has advised against that since 2017 [[30]](#r30) |
| "A MAC address is unique and can't be changed" | Each block is meant to have one owner, though the IEEE doesn't guarantee it. The rest is up to the maker, and every administrator can set another one |
| "The switch asks who's there" | It only listens. A machine that has never sent is unknown |
| "Behind a switch nobody can read along" | Broadcasts, group frames and frames with unknown names reach everybody, and a full table makes more of them |
| "CRC errors are the sender's fault" | They're counted at the end of the damaged cable. Search between the counter and its neighbor |
| "Ethernet repairs damaged frames" | It throws them away and says nothing. TCP repeats |
| "A loop only makes the network slower" | One question is enough to deliver 373,700 copies a second, and four fill every machine's cable (reference office, two cables) |
| "Collisions are normal" | They were, on a shared wire. On a cable to a switch every collision is a sign of half duplex |

<a id="rf-29"></a>
## `RF-29` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | IEEE 802.3, *Ethernet*: type or length, half duplex when the other end doesn't negotiate, no half duplex from 10 Gbit/s on | `lit` |
| <a id="r2"></a>2 | Digital, Intel, Xerox, *The Ethernet: Data Link Layer and Physical Layer Specifications*, version 2.0, November 1982: slot time, jam, backoff, gap [link](http://decnet.ipv7.net/docs/dundas/aa-k759b-tk.pdf) | `read` |
| <a id="r3"></a>3 | RFC 9542, *IETF Protocol and Documentation Usage for IEEE 802 Parameters*, 2024: special bits, documentation addresses, types from 0x0600, prefix 33-33 [link](https://www.rfc-editor.org/rfc/rfc9542.txt) | `read` |
| <a id="r4"></a>4 | IEEE Registration Authority, *Guidelines for Use of EUI, OUI, and CID*, 2017: block sizes, no guarantee against duplicates [link](https://standards.ieee.org/wp-content/uploads/import/documents/tutorials/eui.pdf) | `read` |
| <a id="r5"></a>5 | IEEE, list of the MA-L blocks, counted on December 30, 2026 [link](https://standards-oui.ieee.org/oui/oui.csv) | `read` |
| <a id="r6"></a>6 | RFC 894, *Transmission of IP Datagrams over Ethernet Networks*, 1984: filling to 46 bytes [link](https://www.rfc-editor.org/rfc/rfc894.txt) | `read` |
| <a id="r7"></a>7 | Linux 6.18, `net/bridge/br_fdb.c`: learning, moving, warning, limit [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/bridge/br_fdb.c) | `read` |
| <a id="r8"></a>8 | Linux 6.18, `include/linux/if_bridge.h`: 300 s [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/include/linux/if_bridge.h) | `read` |
| <a id="r9"></a>9 | Linux 6.18, `net/bridge/br_private.h`: key and entry of the table [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/bridge/br_private.h) | `read` |
| <a id="r10"></a>10 | Linux 6.18, `net/bridge/br_device.c`: defaults of a new bridge, spanning tree off [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/bridge/br_device.c) | `read` |
| <a id="r11"></a>11 | Linux 6.18, `include/uapi/linux/if_ether.h`: sizes [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/include/uapi/linux/if_ether.h) | `read` |
| <a id="r12"></a>12 | Linux 6.18, `include/linux/etherdevice.h`: `eth_random_addr` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/include/linux/etherdevice.h) | `read` |
| <a id="r13"></a>13 | Linux kernel documentation, *Interface statistics* [link](https://docs.kernel.org/networking/statistics.html) | `read` |
| <a id="r14"></a>14 | TP-Link, TL-SG108E, specifications: 8 ports, 4 K addresses, store and forward [link](https://www.tp-link.com/us/business-networking/easy-smart-switch/tl-sg108e/) | `read` |
| <a id="r15"></a>15 | Myers, Ng, Zhang, "Rethinking the Service Model: Scaling Ethernet to a Million Nodes", HotNets 2004 [link](https://conferences.sigcomm.org/hotnets/2004/HotNets-III%20Proceedings/myers.pdf) | `read` |
| <a id="r16"></a>16 | Metcalfe, Boggs, "Ethernet: Distributed Packet Switching for Local Computer Networks", Communications of the ACM, July 1976 [link](https://www.cs.cornell.edu/courses/cs414/2004fa/papers/ethernet/ethernet.htm) | `read` |
| <a id="r17"></a>17 | Texas Instruments, DP83867 data sheet, revised June 2026: levels, pairs, speed optimization [link](https://www.ti.com/lit/ds/symlink/dp83867ir.pdf) | `read` |
| <a id="r18"></a>18 | GitHub, "Network problems last Friday", December 5, 2012 [link](https://github.blog/news-insights/the-library/network-problems-last-friday/) | `read` |
| <a id="r19"></a>19 | Martin and others, "A Study of MAC Address Randomization in Mobile Devices and When it Fails", 2017 [link](https://arxiv.org/abs/1703.02874) | `read` |
| <a id="r20"></a>20 | Apple, "Use private Wi-Fi addresses on Apple devices" [link](https://support.apple.com/en-us/102509) | `read` |
| <a id="r21"></a>21 | Android Open Source Project, "MAC randomization behavior" [link](https://source.android.com/docs/core/connect/wifi-mac-randomization-behavior) | `read` |
| <a id="r22"></a>22 | RFC 9724, *State of Affairs for Randomized and Changing Media Access Control (MAC) Addresses*, 2025 [link](https://www.rfc-editor.org/rfc/rfc9724.txt) | `read` |
| <a id="r23"></a>23 | flannel, issue 1155, July 3, 2019 [link](https://github.com/flannel-io/flannel/issues/1155) | `read` |
| <a id="r24"></a>24 | flannel, pull request 1485, merged October 20, 2021 [link](https://github.com/flannel-io/flannel/pull/1485) | `read` |
| <a id="r25"></a>25 | systemd 242, release notes [link](https://raw.githubusercontent.com/systemd/systemd/v242/NEWS) | `read` |
| <a id="r26"></a>26 | libvirt 11.0.0, `src/util/virmacaddr.c` [link](https://raw.githubusercontent.com/libvirt/libvirt/v11.0.0/src/util/virmacaddr.c) | `read` |
| <a id="r27"></a>27 | RFC 6820, *Address Resolution Problems in Large Data Center Networks*, 2013 [link](https://www.rfc-editor.org/rfc/rfc6820.txt) | `read` |
| <a id="r28"></a>28 | RFC 2544, *Benchmarking Methodology for Network Interconnect Devices*, 1999, appendix B [link](https://www.rfc-editor.org/rfc/rfc2544.txt) | `read` |
| <a id="r29"></a>29 | Linux 6.18, `net/bridge/br_stp_if.c`: a port that goes down loses its lines [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/bridge/br_stp_if.c) | `read` |
| <a id="r30"></a>30 | RFC 8064, *Recommendation on Stable IPv6 Interface Identifiers*, 2017 [link](https://www.rfc-editor.org/rfc/rfc8064.txt) | `read` |
| <a id="r31"></a>31 | NVIDIA, Cumulus Linux knowledge base, *RX Error Counters and Slow Throughput Performance*: cut-through and damaged frames, check errors and duplex [link](https://docs.nvidia.com/networking-ethernet-software/knowledge-base/Configuration-and-Usage/Monitoring/RX-Error-Counters-and-Slow-Throughput-Performance) | `read` |
| <a id="r32"></a>32 | Intel, *25 Gb Ethernet Media Guide*, revision 1.3, December 2023: no autonegotiation for 25GBASE-SR [link](https://cdrdv2-public.intel.com/630739/630739_25%20Gb%20Intel%C2%AE%20Ethernet%20Media%20Guide%20Application%20Note.pdf) | `read` |
| <a id="r33"></a>33 | Ethernet Alliance, *Ethernet in the Field*, 2023: 25.78125 billion steps per second with one bit each [link](https://ethernetalliance.org/wp-content/uploads/2023/03/EA_50G_HSN_Webinar.pdf) | `read` |
| <a id="r34"></a>34 | IEEE P802.3bs task force, adopted baselines, July 2015: 400GBASE-DR4 with four times 100 Gbit/s and PAM4 [link](https://www.ieee802.org/3/bs/baseline_3bs_0715.pdf) | `read` |
| <a id="r35"></a>35 | US patent 6,938,086, *Auto-detection of duplex mismatch on an ethernet*: late collisions at the half duplex end [link](https://patents.google.com/patent/US6938086) | `read` |
| <a id="r36"></a>36 | University of New Hampshire InterOperability Laboratory, *Gigabit Ethernet* (1000BASE-T PCS): error rate of at most 1 in 10¹⁰ [link](https://www.iol.unh.edu/services/testing/ge/knowledgebase/pcs.pdf) | `read` |
| <a id="r37"></a>37 | University of New Hampshire InterOperability Laboratory, *Gigabit Ethernet MAC Test Suite* 1.0: slot of 4,096 bits, extension [link](https://www.iol.unh.edu/sites/default/files/testsuites/ethernet/MAC/GIG_MAC_Test_Suite_v1.0.pdf) | `read` |
| <a id="r38"></a>38 | flannel, release 0.15.1: contains the change [link](https://github.com/flannel-io/flannel/releases/tag/v0.15.1) | `read` |
