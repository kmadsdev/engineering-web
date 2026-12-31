<!-- NW-11.17 | deep | M -->
# Routing Tables
`NW-11.17` [Networking](../../README.md) › Network Foundations › Routing · about 69 minutes

No machine on the internet knows the way to your server. Each one only knows the next step, and it reads that step from a list: the routing table. One rule decides which line counts, and it isn't the one most people guess. After this page you can say for any packet which line wins and why, find an address among a million lines in well under a microsecond, recognize a loop in a trace, and explain how a table that had grown too large slowed down parts of the internet in 2014.

**Needs**: [Subnetting & CIDR](../../ip-addressing/subnetting-cidr/README.md), [Packet Encapsulation](../../network-models/packet-encapsulation/README.md). **Leads to**: [BGP & Autonomous Systems](../bgp-autonomous-systems/README.md), [Interior Routing (OSPF)](../interior-routing/README.md), [Equal-Cost Multipath (ECMP)](../equal-cost-multipath/README.md), [Switching Chips & Forwarding Tables](../../network-hardware/switching-chips-forwarding-tables/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 12 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Sorting Wall on the Night Train</a></td><td>Which of three labels wins when a letter fits all of them</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Cheapest Way First</a></td><td>What goes wrong when the price decides before the label does</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">A Full Wall & a Letter That Goes in Circles</a></td><td>What happens to town 513, and to a letter that two stations send each other</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Router</a></td><td>The same wall in every box between your phone and a website</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 18 minutes</td></tr>
    <!-- Reading a Table -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reading a Table</h3>
    <h8>The four parts of a line, and the one that decides</h8></td>
    <td nowrap><code>RT-05</code></td><td><a href="#rt-05">Longest Prefix Match</a></td><td>Why a /26 with metric 100 beats a /8 with metric 10</td></tr>
    <tr><td nowrap><code>RT-06</code></td><td><a href="#rt-06">Routing Table Columns</a></td><td>What each word of <code>ip route</code> and <code>netstat -rn</code> means</td></tr>
    <tr><td nowrap><code>RT-07</code></td><td><a href="#rt-07">Default Routes</a></td><td>What 0.0.0.0/0 matches, and which routers have none</td></tr>
    <tr><td nowrap><code>RT-08</code></td><td><a href="#rt-08">Next-Hop Resolution</a></td><td>Why each packet needs a second lookup, and a third thing after it</td></tr>
    <!-- Filling a Table -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Filling a Table</h3>
    <h8>Who writes the lines, and whom to believe</h8></td>
    <td nowrap><code>EN-09</code></td><td><a href="#en-09">Routing & Forwarding Tables (RIB & FIB)</a></td><td>Why a router keeps every offer and uses one per prefix</td></tr>
    <tr><td nowrap><code>EN-10</code></td><td><a href="#en-10">Blackhole Routes</a></td><td>A route whose only job is to throw packets away</td></tr>
    <tr><td nowrap><code>EN-11</code></td><td><a href="#en-11">Policy Routing & VRF</a></td><td>How one machine has several tables, and who chooses between them</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 27 minutes</td></tr>
    <!-- Finding the Longest Match -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Finding the Longest Match</h3>
    <h8>From bits to chips</h8></td>
    <td nowrap><code>LO-12</code></td><td><a href="#lo-12">Binary Trie</a></td><td>How one walk finds all matching prefixes, shortest first</td></tr>
    <tr><td nowrap><code>LO-13</code></td><td><a href="#lo-13">LC-Trie in Linux</a></td><td>How two kinds of compression turn 24 steps into about three</td></tr>
    <tr><td nowrap><code>LO-14</code></td><td><a href="#lo-14">DIR-24-8</a></td><td>How 67 MB of memory replace the walk with a single read</td></tr>
    <tr><td nowrap><code>LO-15</code></td><td><a href="#lo-15">TCAM</a></td><td>A memory that compares all labels in the same moment</td></tr>
    <tr><td nowrap><code>LO-16</code></td><td><a href="#lo-16">Lookup Time & Memory</a></td><td>Five designs on the real table: what a million routes cost</td></tr>
    <!-- When Routes Are Wrong -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>When Routes Are Wrong</h3>
    <h8>Correct tables, lost packets</h8></td>
    <td nowrap><code>FM-17</code></td><td><a href="#fm-17">Routing Loops</a></td><td>How to see a loop, and how one packet becomes 63</td></tr>
    <tr><td nowrap><code>FM-18</code></td><td><a href="#fm-18">Reverse Path Filtering</a></td><td>Why a server with two cables ignores requests that really arrive</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Three nights on which the wall was wrong</h8></td>
    <td nowrap><code>RC-19</code></td><td><a href="#rc-19">512K Day</a></td><td>How 15,000 new lines pushed old routers over a setting nobody had looked at</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">Microsoft, January 2023</a></td><td>One command on one router, and every wall in the network is taken down</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Millions of Home Routers in a Loop</a></td><td>The missing wastebasket, found from outside by counting answers</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 10 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Four files, one idea each</h8></td>
    <td nowrap><code>BY-22</code></td><td><a href="#by-22">A List & the Rule</a></td><td>The longest match in ten lines, and two wrong rules next to it</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">A Trie</a></td><td>The same answers with at most 32 steps</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">A Loop & Its Cure</a></td><td>Two correct tables that send a packet around 63 times</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">The Book & a Wall That's Too Small</a></td><td>Distance, metric, the second lookup, and a table with five places</td></tr>
    <tr><td nowrap><code>BY-26</code></td><td><a href="#by-26">Exercises</a></td><td>Five questions, from reading a table to squeezing a trie</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td nowrap><code>RF-27</code></td><td><a href="#rf-27">What People Get Wrong</a></td><td>Eight sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-28</code></td><td><a href="#rf-28">Commands & Formulas</a></td><td>What to type when a packet takes the wrong way</td></tr>
    <tr><td nowrap><code>RF-29</code></td><td><a href="#rf-29">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
The mail car of a night train. No computer needed.

<a id="id-01"></a>
## `ID-01` Sorting Wall on the Night Train
<!-- The Idea | A scene | Which of three labels wins when a letter fits all of them -->
It's one in the morning, and the train is doing eighty. In the mail car Gunnar stands in front of a wall of pigeonholes. He takes a letter, looks at it for a moment, and it's gone. One second per letter. He has never been to most of the towns he sorts for.

![Inside an old railway mail car, seen along its aisle. At the left and right edge stand walls of small pigeonholes, and long racks for open bags run along both sides under round lamps](./figures/mail-car.jpg)
*Figure 1: Inside a railway mail car. Look at the left and right edge: those are the pigeonholes. The long racks in the middle hold the open bags. Photo: National Photo Company Collection, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Interior_of_mail_car_LCCN2016823052.jpg). Scaled down.*

How does he do it? Every town has a code of five digits, and the codes are given out by region. The holes in the wall have labels of different length:

- **4** is the whole coast and everything behind it: all codes that begin with 4.
- **45** is the south of it: all codes that begin with 45.
- **4512** is one valley. It has its own bag, because the train stops right there.
- One hole has **no label at all**. Its bag goes to the next big station, where people know more.

Now a letter for 45127. It fits the 4. It fits the 45. It fits the 4512, and the empty label fits everything. Gunnar puts it into 4512, without thinking. His rule is always the same: **of all labels that fit, the longest wins.** The longer the label, the more exactly somebody has thought about this letter.

![Gunnar stands before four pigeonholes with the labels 4512, 45, 4 and one without a label. A letter for 45127 fits all four, and an arrow leads to 4512](./figures/wall.svg)
*Figure 2: Four labels fit the letter. The longest one says the most about it.*

And look at what Gunnar does **not** know. He doesn't know the street, nor the way from the valley's station to the house. He knows which bag comes next. Somebody at the next station will have a wall too.

<a id="id-02"></a>
## `ID-02` Cheapest Way First
<!-- The Idea |  | What goes wrong when the price decides before the label does -->
Rike is new. She's quick, and she has an idea. Each bag has a price for its transport, and the bag for the coast is the cheapest by far. So she sorts by price: among all labels that fit, the cheapest wins.

![Three pictures. Rike holds a letter for 45127 and compares prices: label 4 costs 10, label 45 costs 20, label 4512 costs 100. She puts it into 4. The train stops in the valley, but the letter isn't in the valley's bag. It's on its way to the coast](./figures/cheapest.svg)
*Figure 3: The cheapest bag is cheap because it isn't meant for this letter.*

All the letters for the valley ride along the coast that night. The price wasn't wrong. It was the answer to another question. A price can only choose between two bags **with the same label**, such as two trains that both go to 45. It can't choose between "the whole coast" and "this valley".

![Two pictures. First Rike reads only the labels and takes the longest that fits, 4512. Then, for a letter to 45900, two bags carry the same label 45, and only now the price decides: 20 against 30](./figures/cheapest-cure.svg)
*Figure 4: First the label, then the price, and the price only among equal labels.*

<a id="id-03"></a>
## `ID-03` A Full Wall & a Letter That Goes in Circles
<!-- The Idea |  | What happens to town 513, and to a letter that two stations send each other -->
**The wall is full.** It has 512 holes for letters. Next to them are as many again, but a board covers them: they're reserved for parcels. For years 512 was plenty, but new towns keep coming. One night the list from headquarters has 513 labels.

Under the counter lies a thick book with every offer of every railway for every town. The wall was only ever a copy of its best lines, made for speed. So Gunnar does the only thing he can: what isn't on the wall, he looks up in the book. A hole takes him one second, the book a minute.

![Three pictures. All 512 holes have a label and Gunnar holds label number 513. Then he looks a letter up in the thick book, which takes a minute instead of a second. Then the pile beside him has grown](./figures/full-wall.svg)
*Figure 5: The wall doesn't break when it's full. It gets slow for the towns that found no place, and then for all the others.*

Does it matter, with only a few new towns? 2,400 letters come in an hour. Say one in fifty needs the book: 48 letters, 48 minutes. The other 2,352 take a second each, 39 minutes. Together that's 87 minutes of work in every hour. The pile grows all night, and the letters for the old towns lie in it too.

The cure is under the board. Without it he can give about 1,000 of the 1,024 holes to letters, and the parcels squeeze into the few that are left. For this the train has to stand still, so somebody should have done it before the night came. On August 12, 2014, older routers ran out of holes in just this way, and parts of the internet were slow ([512K Day](#rc-19)).

![Two pictures. The train stands in the depot, and Gunnar takes the board away. Then 513 of about 1,000 holes for letters have a label, and the parcels have to share a few holes](./figures/full-wall-cure.svg)
*Figure 6: There was room all along, only divided for another time.*

**A letter in circles.** Another night there's a letter for 45990. No town has this code. Gunnar has a label that fits, 45, so off it goes to the South station. The South station has a hole for each of its towns, and none for 45990. So it goes into the hole without a label, and that bag goes to the night train. To Gunnar. He looks at it, sees 45, and sends it south.

![Three pictures. Gunnar puts the letter for 45990 into 45 for the South station. The clerk in the south has no such town and puts it into the hole without a label, for the night train. The back of the letter is full of stamps, and it's thrown away](./figures/circles.svg)
*Figure 7: Both follow the rule, and both are right. Only together are they wrong.*

Each of them thinks the other one knows. What ends it is a second rule: every station puts a stamp on the back, and there's room for eight. A letter whose back is full is taken out, and a card goes to the sender. The stamps don't bring the letter home. They only make sure that it doesn't ride forever.

The cure is in the south. The South station is in charge of everything that begins with 45. So it hangs up one more label, 45, above a wastebasket. Real towns have longer labels, and those still win. Only what belongs to nobody falls into the basket, on its first visit.

![Two pictures. The clerk in the south hangs a label 45 over a wastebasket. The letter for 45990 falls into it, while a letter for 45310 still goes into its own longer label](./figures/circles-cure.svg)
*Figure 8: Whoever is in charge of a region also says what doesn't exist there.*

<a id="id-04"></a>
## `ID-04` Router
<!-- The Idea |  | The same wall in every box between your phone and a website -->
Everything that your phone sends is cut into packets, and each packet carries an address, as a letter does. Between you and a website stand perhaps ten or twenty **routers**: machines whose main work is what Gunnar does. A packet comes in, the router compares its address with a list, and the packet leaves through one of its cables. Gunnar's letter for 45127 is, in the computer, a packet for the address 10.20.7.200.

The other stories have their counterparts too. Rike's price is a number on each line of the list. The wastebasket is a line that says "throw this away". The wall is a small, fast memory in a chip, divided when the router starts, and the parcels behind the board are a second, newer kind of address, called IPv6.

The router in your home needs only a handful of lines. The big ones, where the companies of the internet meet, have more than a million.

![A packet with an address reaches a router. Inside is a wall with four labels: 10.20.7.192 to .255, which is Gunnar's 4512, then 10.20.0 to 10.20.15, his 45, then 10, his 4, and everything else. Under it lies a book with all offers. A cable leads from each label to its place, and the packet takes the one from the first label to the valley](./figures/computer.svg)
*Figure 9: The wall is the forwarding table, the book is the routing table. The packet only ever meets the wall.*

| Word | On the train | In plain words |
|---|---|---|
| Address | the code 45127 | the number that a packet should reach |
| Prefix | what stands on a label | the first part of an address, and with it all addresses that begin like that |
| Route | a label and its bag | one line of the list: "for this prefix, go there" |
| Longest match | 4512 beats 45 and 4 | of all routes that fit, the one with the longest prefix counts |
| Default route | the hole without a label | the route for everything that nothing else fits |
| Next hop | the station where the bag is opened | the router that gets the packet next |
| Routing table | the book under the counter | all offers, from everybody |
| Forwarding table | the wall | the best route per prefix, arranged for speed |
| Hop counter | room for eight stamps | a number in the packet that every router lowers by one. At zero the packet is thrown away |

**Where the picture stops being true.** Gunnar does both, the wall and the book, so every letter waits when the book takes long. In a large router these are two workers. A chip goes on passing what's on the wall at full speed, and only the rest waits for a small, slow processor. That one also talks to the other routers, so if it's swamped, more can break. Gunnar needs a second per letter. A large router decides about hundreds of millions of packets in that time. His labels end between two digits, while a prefix may end between any two of the 32 bits, the zeros and ones of an address. The hop counter usually starts at 64, not at 8. And a full table isn't always handled as kindly as here: some machines look into the slow book, others leave the new line out, and its packets quietly follow a shorter label that fits too. That's worse.

**Where you've met it.** Your phone has such a list as well: one line for the devices in your home, one without a label that points to your Wi-Fi box. When you switch on a VPN, a protected connection to your company, it adds lines, and suddenly some addresses take another way. And if a site can't be reached from your home while it works for your friend, one of the possible reasons is a missing or wrong line on some wall in between.

**In one breath.** No router knows the whole way, each only knows the next step. It looks for all lines that fit the address, and the most exact one wins, whatever the others cost. If nothing fits there's one line for everything else, and a counter in each packet stops those that go in circles.

So how does a list of a million lines answer before the next packet is there? First, what stands in such a list, and who writes it.

# Level 2: How it works
The train becomes a machine: router A of a company in Frankfurt. Its cable to the other offices carries 1 Gbit/s, up to 81,274 full packets a second. For each one it has to find the longest label.

The words of this level:

- **Bit**: a 0 or a 1. An **IPv4 address** has 32 of them, written as four numbers from 0 to 255, such as 10.20.7.200.
- **Prefix**: the first bits of an address and how many of them count. 10.20.0.0/20 means "the first 20 bits are those of 10.20.0.0". A **larger number after the slash is a longer label**, and covers fewer addresses. How such blocks are cut is in [Subnetting & CIDR](../../ip-addressing/subnetting-cidr/README.md).
- **Interface**: a place where a cable is plugged in. It has a name, here `wan0` for the cable to the internet and `core0` for the cable to the company's own sites.
- **Gateway** or **next hop**: the address of the neighboring router that gets the packet next.
- **Metric**: a number for the cost of a route. Smaller is better.
- **Frame** and **hardware address**: on a cable a packet travels in a wrapper, the frame. It names the next network card by a number that was given to the card in the factory, such as 00:00:5e:00:53:43. The packet inside keeps its address to the end, the frame is new at each router ([Packet Encapsulation](../../network-models/packet-encapsulation/README.md)).
- **ARP**: the question "which hardware address has 203.0.113.243?", called out on the cable. The answers are kept in the **neighbor table** ([ARP](../../local-networks/arp/README.md)).
- **ICMP**: short messages about packets that went wrong, such as "network unreachable" ([ICMP](../../ip-addressing/icmp/README.md)).
- **Firewall**: a program or machine that lets packets through or stops them, by a list of rules.
- **OSPF** and **BGP**: two languages in which routers tell each other what they can reach. OSPF is spoken inside a company, BGP between companies.
- **Host**: a computer that sends and receives for itself, such as a laptop or a server. It has a routing table too, only a short one.
- **TTL**, time to live: the counter in the packet. Every router lowers it by 1. In IPv6 it's called hop limit.
- **Kernel**: the core of an operating system. On a computer with Linux it keeps the forwarding table and passes the packets on.

![A map. Router A in Frankfurt in the middle. The cable wan0 leads to the provider and the internet. The cable core0 leads to three routers of the company: G for all other sites, B in São Paulo, and C in front of the file servers in São Paulo](./figures/parts.svg)
*Figure 10: Router A has two cables and four neighbors. The four routes that lead further each name one of them.*

A packet from Frankfurt to the file server 10.20.7.200 goes like this:

1. It arrives at router A inside an Ethernet frame. The router takes the frame off ([Packet Encapsulation](../../network-models/packet-encapsulation/README.md)).
2. It lowers the TTL by 1. If nothing is left, the packet ends here.
3. It looks for the longest prefix that fits 10.20.7.200, and finds 10.20.7.192/26: next hop C.
4. It looks up how to reach C itself: on `core0`, with this hardware address.
5. It puts the packet into a new frame for C and sends it out of `core0`. The address 10.20.7.200 on it is never changed.
6. C does the same with its own table.

## Reference router
| Parameter | Value | Origin |
|---|---|---|
| Router A | Frankfurt, 192.0.2.2 on `wan0`, 203.0.113.244 on `core0` | set |
| Route "no label" | 0.0.0.0/0 to the provider 192.0.2.1 | set |
| Route "4" | 10.0.0.0/8 to router G, 203.0.113.241, for all other sites. Metric 10 | set |
| Route "45" | 10.20.0.0/20 to router B, 203.0.113.242, São Paulo. Metric 20 | set |
| Route "4512" | 10.20.7.192/26 to router C, 203.0.113.243, which has a line of its own to the file servers. Metric 100 | set |
| Letter 45127 | the file server 10.20.7.200 | set |
| Letter 45990 | 10.20.15.9, an address in São Paulo's block that nobody has | set |
| Cable `core0` | a provider connects all sites as if they hung on one switch: 1 Gbit/s, 100 ms one way from Frankfurt to São Paulo | set, half the round trip of our usual path |
| Full packets per second | 1 Gbit/s ÷ (1,538 bytes × 8) = 81,274 | calc |
| TTL at the start | 64 | typ |
| The internet's table | 1,091,315 IPv4 prefixes on December 30, 2026 [[3]](#r3) | measured by APNIC |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. The addresses are the ones reserved for private networks and for examples. In [Subnetting & CIDR](../../ip-addressing/subnetting-cidr/README.md) one router stands between São Paulo's laptops and its file servers. Here the site has grown, and the file servers have a router of their own, C.

<a id="rt-05"></a>
## `RT-05` Longest Prefix Match
<!-- Reading a Table | The four parts of a line, and the one that decides | Why a /26 with metric 100 beats a /8 with metric 10 -->
Rike's mistake has an official answer. The standard for routers says that a router must use the most specific route that matches, the one with the longest prefix. [[1]](#r1) Written as bits, one can see it:

![The address 10.20.7.200 as 32 bits, and below it the four prefixes as bars. The bar of the empty prefix has length 0, /8 covers 8 bits, /20 covers 20 and /26 covers 26. All four agree with the address as far as they go, and the /26 is marked as the winner](./figures/match.svg)
*Figure 11: Every bar agrees with the address over its whole length. The longest one wins, and the metric isn't even read.*

A route fits if the first bits of the address are the same as those of the prefix. Programs do this in two small steps. `address ^ prefix` compares the two bit by bit and writes a 0 where they're equal and a 1 where they differ. `>> (32 - length)` then drops the bits on the right that don't matter. If 0 is left, the route fits: `(address ^ prefix) >> (32 - length) == 0`. For the last eight bits and the /26, whose last six bits don't matter:

```text
200 = 11001000                      130 = 10000010
192 = 11000000                      192 = 11000000
      00001000  the two compared          01000010  the two compared
      00        without the last six      01        without the last six
      zero: 10.20.7.200 fits              not zero: 10.20.7.130 doesn't
```

With length 0 this drops all 32 bits. In Python that gives 0, so the default route fits everything. In C, dropping 32 bits of a 32-bit number is undefined, so there `length == 0` needs a line of its own.

The table holds two more routes, for the cables themselves. Try some addresses:

```text
$ python3 step1.py
10.20.7.200    10.20.7.192/26   next 203.0.113.243  dev core0
10.20.7.130    10.20.0.0/20     next 203.0.113.242  dev core0
10.99.0.1      10.0.0.0/8       next 203.0.113.241  dev core0
198.51.100.80  0.0.0.0/0        next 192.0.2.1      dev wan0
```

- **10.20.7.130 is a neighbor of the file server and goes another way.** It's outside of /26, which begins at .192. So the next longest fits: /20, to São Paulo's router B.
- **The order of the lines doesn't matter.** That's different from a firewall, where the first rule that fits usually wins.
- **The metric only decides between routes with the same prefix**, and even there another question comes first: whom does the router believe ([below](#en-09))? Here every prefix is there once, so the metric decides nothing.
- **A longer prefix can take traffic away from a shorter one**, on purpose or by mistake. Whoever adds a /24 inside somebody's /16 gets the packets for it. That's how one moves a part of a network, and it's how traffic is stolen ([Route Hijacks & RPKI](../../edge-networks/route-hijacks-rpki/README.md)).

In the internet's table, half of the lines lie inside another one: 542,927 of 1,091,315 prefixes are covered by a shorter prefix of the same table, and at the deepest place 9 of them are nested. So more than one match is the normal case and not the exception.

![Bars for the number of prefixes by length. /24 has almost 695,000, /22 and /23 about 115,000 each, everything shorter than /16 together is hardly visible](./figures/lengths.svg)
*Figure 12: Almost two of three lines are a /24, the longest prefix that most networks accept from each other. Counted by `fulltable.py` in the table of December 30, 2026 [[3]](#r3).*

Sources: [[1]](#r1)[[3]](#r3)

<a id="rt-06"></a>
## `RT-06` Routing Table Columns
<!-- Reading a Table |  | What each word of `ip route` and `netstat -rn` means -->
This is the whole wall of router A, in the form in which Linux prints it with `ip route`. The lines are written by hand after the manual [[5]](#r5), and the programs of this page read exactly this text.

```text
default via 192.0.2.1 dev wan0 proto static
10.0.0.0/8 via 203.0.113.241 dev core0 proto static metric 10
10.20.0.0/20 via 203.0.113.242 dev core0 proto ospf metric 20
10.20.7.192/26 via 203.0.113.243 dev core0 proto static metric 100
192.0.2.0/30 dev wan0 proto kernel scope link src 192.0.2.2
203.0.113.240/28 dev core0 proto kernel scope link src 203.0.113.244
```

| Word | Its question | For our packet |
|---|---|---|
| `10.20.7.192/26` | which addresses? `default` is 0.0.0.0/0 | 10.20.7.192 to 10.20.7.255 |
| `via` | who gets it next? If it's missing, the receiver itself is on this cable | router C |
| `dev` | through which interface? | `core0` |
| `proto` | who wrote this line? | `static`: a person or a script. `kernel`: came with the interface's own address. `ospf`: a routing program |
| `metric` | how expensive, compared with the same prefix? Without a number it's 0, the best | 100, and nobody asks |
| `scope link` | is it only valid on this cable? | not for this line |
| `src` | which own address is the sender, if this machine itself starts the conversation? | not for this line |

**Your own computer has one too.** On a Mac it's `netstat -rn`. This is the output of a real one, with the addresses replaced by those of an example network and most lines left out:

```text
Destination        Gateway            Flags    Netif
default            10.20.0.1          UGScg    en0
127                127.0.0.1          UCS      lo0
169.254            link#14            UCS      en0
10.20.0            link#14            UCS      en0
10.20.0.1          0:0:5e:0:53:1      UHLWIir  en0
10.20.0.20         0:0:5e:0:53:20     UHLWI    en0
224.0.0/4          link#14            UmCS     en0
```

- **`default` with `G`**: everything else goes to a gateway. `U` means that the route is usable, `S` that it was set by configuration.
- **`127`** is short for 127.0.0.0/8, the computer talking to itself. **`10.20.0`** is 10.20.0.0/24. Missing numbers are cut off, not zero: `10.20` would be a /16.
- **`link#14`** stands where Linux has no `via`: the neighbors are directly on interface number 14.
- **`H`** marks a single host. macOS keeps the hardware addresses that it has learned in the same table, so the printer 10.20.0.20 has a line of its own. Linux keeps them in a separate one. [[24]](#r24)

**Don't read a long table by eye, ask it.** `ip route get 10.20.7.200` on Linux and `route -n get 10.20.7.200` on a Mac do the lookup and print the answer. With `ip route get 10.20.7.200 from 10.20.6.194 iif core0` Linux answers for a packet that arrives from outside, checks included.

Sources: [[5]](#r5)[[24]](#r24)

<a id="rt-07"></a>
## `RT-07` Default Routes
<!-- Reading a Table |  | What 0.0.0.0/0 matches, and which routers have none -->
The hole without a label is an ordinary route with the shortest prefix there is: 0 bits have to match, so everything fits, and everything else beats it. It needs no special rule. In IPv6 it's `::/0`.

| Who | Its default route | Why |
|---|---|---|
| a laptop | to the home router. It got it when it joined the network ([DHCP](../../local-networks/dhcp/README.md)) | it knows only its own network, and needs no more |
| router A of the company | to the provider | it knows the company's sites, the provider knows the rest |
| routers between large providers | none | whom should they ask? They know every prefix of the internet, and what fits none of them doesn't exist there. This group is called the **default-free zone** |

If nothing fits at all, the packet is thrown away, and the router has to tell the sender "network unreachable" [[1]](#r1). On your own computer the same thing is an error before a packet has left: `Network is unreachable`. In that case don't look at the network. Look at your own table first.

**A default route hides holes.** Without it a missing route is an immediate, clear error. With it the packet leaves, to somebody who doesn't know more. Both loops between routers on this page begin like that.

Sources: [[1]](#r1)

<a id="rt-08"></a>
## `RT-08` Next-Hop Resolution
<!-- Reading a Table |  | Why each packet needs a second lookup, and a third thing after it -->
The route says "to 203.0.113.243". That's an address, and a cable knows no addresses of that kind. So the router asks its table once more: how do I reach 203.0.113.243? The answer is the route 203.0.113.240/28, which has no `via`: it's on `core0` directly. Now only the number of the network card is missing, and that comes from the neighbor table, which [ARP](../../local-networks/arp/README.md) fills.

![Three boxes in a row. The address 10.20.7.200 finds the route /26 with the next hop 203.0.113.243. This address finds the route /28, which is on core0. The neighbor table gives the card 00:00:5e:00:53:43. Together they make the new frame](./figures/nexthop.svg)
*Figure 13: Two lookups and one neighbor make a frame. The address on the packet stays 10.20.7.200 all the way.*

Nobody does this work for each packet. Linux checks the next hop when the route is added and stores the interface with it. If the next hop isn't on any of its cables, it refuses the route (the word `onlink` forces it to believe you). [[5]](#r5) Large routers go further. They have special chips that only pass packets on, apart from the processor that talks to the other routers [[27]](#r27), and the hardware address and the interface are written into the chip next to the route.

- **A next hop may be far away.** Routes that come from other companies often name a router several hops off. Then the second lookup finds another `via`, and so on, until a cable is reached. This is called **recursive** resolution.
- **When the inner route changes, all outer ones follow.** If 500,000 routes name the same far router, a good forwarding table stores that router once and lets all of them point to it. Then one write moves them all. A table that repeats it in each line has to rewrite 500,000 lines.

Sources: [[5]](#r5)

<a id="en-09"></a>
## `EN-09` Routing & Forwarding Tables (RIB & FIB)
<!-- Filling a Table | Who writes the lines, and whom to believe | Why a router keeps every offer and uses one per prefix -->
Gunnar's thick book is called **RIB**, routing information base. His wall is the **FIB**, forwarding information base. Lines come into the book from three kinds of writers:

- **Connected**: an interface gets an address, and with it the route to its own network. If the interface is switched off, the route goes away. If only the cable is unplugged, Linux keeps the route, marks it `linkdown`, and goes on using it unless `ignore_routes_with_linkdown` is set. [[14]](#r14)
- **Static**: written by a person, a script or a cloud's control panel ([route tables of a VPC](../../../cloud/cloud-networking/virtual-private-cloud/README.md#bb-07)). It stays as it is, also when the way behind the neighbor has broken.
- **Dynamic**: routers tell each other what they can reach. Inside a company often with [OSPF](../interior-routing/README.md), between companies with [BGP](../bgp-autonomous-systems/README.md), the subject after this one.

Three neighbors may offer the same prefix. Their metrics can't be compared: OSPF adds up costs of cables, BGP follows contracts. So the router first asks **whom it believes**. That order is a number per writer, called administrative distance, and smaller wins. These are the defaults of FRRouting, a widely used free routing program for Linux: [[7]](#r7)

| Writer | Distance |
|---|---:|
| connected, kernel | 0 |
| static | 1 |
| BGP, from another company | 20 |
| OSPF | 110 |
| BGP, from inside the company | 200 |
| never use it | 255 |

```mermaid
flowchart LR
    C["connected<br/>static"] --> R
    O["OSPF<br/>two offers"] --> R
    G["BGP<br/>one offer"] --> R
    R["RIB, the book:<br/>all offers"] -- "same prefix:<br/>1. distance<br/>2. metric" --> F["FIB, the wall:<br/>one per prefix"]
    F --> K["copy in each<br/>card's chip"]
    P["packet"] --> K
```
*Figure 14: Distance and metric are used when the wall is made. The packet only meets the result, and there the longest prefix decides.*

Step 4 of the program at the end does this for router A. For 10.20.0.0/20 it has three offers: BGP with metric 5, OSPF with metric 20 and OSPF with metric 30. OSPF with 20 wins. The 5 is smaller, but it comes from a writer with distance 200.

- **The three questions have an order**: same prefix? Then distance, then metric. If both are equal too, the router may use several ways at once ([Equal-Cost Multipath](../equal-cost-multipath/README.md)).
- **The Linux kernel knows no distance, only the metric.** FRRouting writes its winners into the kernel with metric 20, whatever their distance. [[7]](#r7)
- **A spare route is made with it.** A static route with distance 250 to a second line waits in the book, and gets onto the wall when OSPF's offer disappears.

Sources: [[7]](#r7)[[14]](#r14)

<a id="en-10"></a>
## `EN-10` Blackhole Routes
<!-- Filling a Table |  | A route whose only job is to throw packets away -->
The label over the wastebasket exists in every router. Linux has several kinds, and they differ in what the sender hears: [[5]](#r5)

| Route type | The packet | A sender elsewhere gets | A program on this machine gets |
|---|---|---|---|
| `blackhole` | dropped | nothing | the error "Invalid argument" (`EINVAL`) |
| `unreachable` | dropped | ICMP "host unreachable" | "No route to host" (`EHOSTUNREACH`) |
| `prohibit` | dropped | ICMP "administratively prohibited" | "Permission denied" (`EACCES`) |

**When to use it.** Router B in São Paulo is in charge of 10.20.0.0/20, but only a part of the block is in use. The standard for prefixes demands it plainly: who announces a sum of networks must throw away what fits the sum and none of its parts. [[2]](#r2) On router B that's one line:

```bash
ip route add unreachable 10.20.0.0/20
```

The real networks behind B have longer prefixes and win. Before you paste it, check two things:

- **Do longer routes exist for everything that's alive?** A network that so far was only reached through the default route is cut off by this line. For B that would be the file servers: they belong to the block, but stand behind C. So B needs a line for 10.20.7.192/26 to C first.
- **Is it on the machine that's in charge of the block?** On router A the same line would compete with A's real route to São Paulo. Without a metric it counts as 0, the best, and cuts São Paulo off from Frankfurt.

`unreachable` tells honest users at once that they have the wrong address. `blackhole` is silent and costs the router less when millions of such packets come, for example in an attack.

Sources: [[2]](#r2)[[5]](#r5)

<a id="en-11"></a>
## `EN-11` Policy Routing & VRF
<!-- Filling a Table |  | How one machine has several tables, and who chooses between them -->
The label only sees where a letter goes. Sometimes it also matters where it comes from: answers must leave by the cable on which the question came, or two customers in one router both use 10.0.0.0/8. Then one table isn't enough.

**Policy routing** puts rules in front of the tables. Each rule has a number, a condition and a table, and the kernel tries them from the smallest number on. Three rules are there from the start: 0 asks the table `local` with the machine's own addresses, 32766 asks `main`, the table you know, and 32767 asks `default`, which is empty. [[6]](#r6) Your own go in between:

```bash
ip route add 10.30.0.0/24 dev eth1 src 10.30.0.80 table 100
ip route add default via 10.30.0.1 dev eth1 table 100
ip rule add from 10.30.0.80 lookup 100 priority 1000
```

```mermaid
flowchart TB
    P["packet from<br/>10.30.0.80"] --> R0{"rule 0:<br/>table local"}
    R0 -- "not for<br/>this machine" --> R1{"rule 1000: from<br/>10.30.0.80?"}
    R1 -- yes --> T["table 100"]
    R1 -- no --> M["rule 32766:<br/>table main"]
    T -- "a route<br/>fits" --> E["done"]
    T -- "none<br/>fits" --> M
```
*Figure 15: Inside a table the longest prefix wins. Between tables the first one that has an answer wins.*

That's the trap: **the longest match only holds within one table.** The default route in table 100 fits everything, so packets from 10.30.0.80 never see `main`. That's why the first line of the block repeats the route for the own cable. Without it even an answer to the neighbor 10.30.0.7 would go to the gateway.

**A VRF** (virtual routing and forwarding) goes further: a whole table of its own with its own interfaces. A packet that comes in on an interface of customer Blue only ever sees Blue's table. Two customers can both use 10.0.0.0/8, and neither can reach the other by accident. In Linux a VRF is a device to which interfaces are attached. [[8]](#r8) Give each one an `unreachable default` with a very high metric, or packets without a match fall through to the next rule and end up in `main`.

| You want | Take | It costs |
|---|---|---|
| answers by the cable of the question | a rule by sender address | rules that nobody finds in `ip route` |
| two customers with equal addresses | a VRF per customer | a table each, and every tool needs to be told which one |
| other ways for a program's traffic | a rule by mark: the firewall sticks a number on the packet inside this machine, and the rule asks for it | two systems that must agree |

**`ip route` shows only `main`.** If a packet takes a way that the table doesn't explain, look at `ip rule` first, then at `ip route show table all`.

Sources: [[6]](#r6)[[8]](#r8)

Now we know what stands on the wall and who writes it. What's left is Gunnar's glance: a million labels, and the answer in a fraction of a millionth of a second. How?

# Level 3: Under the hood
Gunnar's glance, opened up. The words that this level adds:

- **Memory and cache**: a processor reads from its small caches in 1 to 20 ns, and from main memory in about 100 ns (typ). A lookup is a chain of reads in which each address comes out of the read before, so **the number of reads that miss the cache is nearly the whole price**.
- **Pointer**: the memory address of the next piece. **Node**: one piece of a tree.
- **Trie**: a tree in which the way from the top is spelled by the key itself, here by the bits of the address ([Tries](../../../data-structures-algorithms/trees/tries/README.md)).

| Value | Used for | Origin |
|---|---|---|
| Internet table | 1,091,315 prefixes, taken as they were on December 30, 2026 [[3]](#r3) | measured by APNIC |
| Test computer | Apple M1 Max in its energy-saving mode, one core, 1 cycle = 0.41 ns, programs in C | measured there |
| One bit of the binary trie | 4 ns in the slow motion | set, near the measured 94.2 ns for about 24 bits |
| Smallest Ethernet packet | 84 bytes on the cable with everything around it | standard |

<a id="lo-12"></a>
## `LO-12` Binary Trie
<!-- Finding the Longest Match | From bits to chips | How one walk finds all matching prefixes, shortest first -->
A list has to look at every line. A trie only looks at the address. From the top it goes left for a 0 and right for a 1. Where a prefix ends, the node holds a route. The walk remembers the last route that it passed, and stops when there's no child for the next bit. What it remembers last is the longest match, because on the way down prefixes only get longer.

This is the letter for 45127 again, now as 10.20.7.200 in router A's table:

![Animation in six steps. The bits of 10.20.7.200 are read from the left. After 0, 8, 20 and 26 bits a route is passed and replaces the one remembered before: provider, router G, router B, router C. Then there's no child for the next bit, and router C is the answer](./figures/walk.svg)
*Figure 16: The memory holds one route, and each longer label replaces it. This is Gunnar passing the 4, the 45 and the 4512. Steps from `step2.py`, times with 4 ns per bit.*

| Time | Bits read | What happens | Remembered |
|---:|---:|---|---|
| 0 ns | 0 | the top node holds the default route | provider |
| 32 ns | 8 | 00001010 is 10: the node holds 10.0.0.0/8 | router G |
| 80 ns | 20 | 12 more bits, 11 nodes on the way hold nothing: 10.20.0.0/20 | router B |
| 104 ns | 26 | 10.20.7.192/26 | router C |
| 104 ns | 26 | no child for the next bit, so nothing longer can fit | router C |
| after | | the answer: next hop 203.0.113.243 on `core0` | |

- **The time depends on the length of the way, not on the number of routes**: at most 32 steps for IPv4, 128 for IPv6.
- **Adding a route touches only its own way.** Readers can go on while a line is added.
- **The waste is in the middle.** Router A's 6 routes need 81 nodes, and most of them hold no route and have only one child.

<a id="lo-13"></a>
## `LO-13` LC-Trie in Linux
<!-- Finding the Longest Match |  | How two kinds of compression turn 24 steps into about three -->
Linux removes the waste in two ways. Its table is called an LC-trie, level-compressed trie. [[10]](#r10)

- **Path compression**: a chain of nodes with one child each becomes one node that says "skip these bits". Of router A's 81 nodes 7 are left ([exercise 5](#by-26)).
- **Level compression**: where the tree is dense, one node takes several bits at once. A node that reads 3 bits has 8 children in a row, and the three bits are the position in that row.

![On the left a chain of single nodes for the bits 1 to 8, on the right one node that skips them. Below, three levels of a dense tree on the left, and on the right one node with a row of eight children](./figures/compress.svg)
*Figure 17: Skipping removes the empty chains, wide nodes remove the levels. Both save reads.*

This is the node in the kernel. For a leaf `bits` is 0, and then it holds a list of routes instead of children: [[9]](#r9)

```c
struct key_vector {
    t_key key;                 /* the bits that all addresses below have in common */
    unsigned char pos;         /* how many bits lie to the right of the ones that are read here */
    unsigned char bits;        /* how many bits are read here: 2^bits children */
    unsigned char slen;        /* the shortest prefix below, as 32 minus its length */
    union {
        struct hlist_head leaf;
        DECLARE_FLEX_ARRAY(struct key_vector __rcu *, tnode);
    };
};
```

(The comments are ours.) The next child is `(address ^ key) >> pos`. That one number does two jobs. If it's a valid position, it's the child. If it's too large, then one of the skipped bits is different, and Linux stops going down at once.

**Then it has to go back.** Unlike our binary trie, this one doesn't collect shorter routes on the way down. All routes are in leaves. If the walk ends at a skipped bit, at an empty place or at a leaf whose prefixes don't fit, a shorter prefix may still be somewhere to the left. The trick is one line: `cindex &= cindex - 1` clears the lowest 1 bit of the position. From child 13 that's 1101, 1100, 1000, 0000. Each step is a shorter prefix, because a prefix filled up with zeros lies exactly there. `slen` tells at which nodes this can't help, so that they're skipped. [[9]](#r9)

**When is a node made wider?** When at least half of the doubled row would be in use (top node: 30 %). It's made smaller again below 25 % (top node: 15 %). [[9]](#r9) That's a trade: empty places cost memory, levels cost time.

We rebuilt this in C, with structs of the kernel's size and the same rule, and filled it with the internet's table. The top node reads 18 bits at once and has 262,144 children. A leaf lies 2.23 levels below it on average, 4 at most, and a lookup reads 3.25 nodes including the way back.

**What one route costs in memory:**

```text
48 bytes × 1,020,216 leaves          different addresses, some with several lengths
40 bytes ×   170,886 inner nodes
 8 bytes × 2,111,484 child pointers  empty places included
56 bytes × 1,091,315 routes          one record each: length, type, table, pointer to the next hop
= 133.8 MB = 123 bytes per route
```

The next hop itself isn't in there. Routes with the same one share a record, `fib_info`. In 2017 Vincent Bernat measured 64 MiB for the internet's table in a real kernel, and 50 ns per lookup on an Intel i5-4670K at 3.7 GHz. [[11]](#r11) At the 670,713 routes of June 1 that year [[4]](#r4) this makes 100 bytes per route, the same order. Our copy takes 53.7 ns if everything is in the cache, and 461.2 with a million scattered addresses. His post doesn't say which addresses he asked for, so we can't tell to which of the two his 50 ns belong.

Sources: [[4]](#r4)[[9]](#r9)[[10]](#r10)[[11]](#r11)

<a id="lo-14"></a>
## `LO-14` DIR-24-8
<!-- Finding the Longest Match |  | How 67 MB of memory replace the walk with a single read -->
What if the wall had a hole for **every** code? For all 32 bits that's 4.3 billion holes. But look at Figure 12 again: hardly anything in the internet is longer than /24. So take the first 24 bits as the position in one large row, 16,777,216 entries of 4 bytes = 67 MB. A /8 is simply written into its 65,536 places. The answer is one read away.

The few longer prefixes need a second step. Their entry says "look in small table number n", and the last 8 bits of the address are the position there.

![A row of 16.7 million entries, indexed by the first 24 bits of the address. The entry for 10.20.15 says router B directly. The entry for 10.20.7 points to a small table with 256 entries, in which 192 to 255 say router C and the others router B](./figures/dir.svg)
*Figure 18: One read for almost everybody, two for 10.20.7.200. The prefixes are worked out when the table is written, not when a packet comes.*

This layout is called DIR-24-8. DPDK, a library for programs that handle packets without the kernel, builds its longest-match table this way: "typically a single memory read access". [[12]](#r12)

- **It turns the work around.** Reading is cheap, writing isn't: changing a /8 can mean 65,536 writes, and every place must know how long its prefix is, so that a short route doesn't overwrite a longer one.
- **The size is there from the first route on.** For a laptop with four lines it would be absurd.
- **It doesn't carry over to IPv6.** There a /48 is common, and 2⁴⁸ entries aren't possible. DPDK's IPv6 version takes the same first 24 bits and then goes on in steps of 8. [[25]](#r25)

Sources: [[12]](#r12)[[25]](#r25)

<a id="lo-15"></a>
## `LO-15` TCAM
<!-- Finding the Longest Match |  | A memory that compares all labels in the same moment -->
A chip can do what no program can: read all labels at once. An ordinary memory is asked "what's at place 17?". A TCAM, ternary content-addressable memory, is asked "where is this?", and every row compares itself with the question at the same time. **Ternary** means that a cell knows three states: 0, 1 and X, "don't care". A /26 is a row with 26 exact bits and 6 X.

![Six rows of a TCAM, sorted from the longest prefix to the shortest. The address 10.20.7.200 is applied to all rows. Four rows report a match, and the priority encoder below picks the topmost one](./figures/tcam.svg)
*Figure 19: Four rows shout "me!", and the topmost wins. If the rows are sorted by length, topmost means longest.*

One question takes one clock cycle. [[13]](#r13) The price is that every row works for every question, and that a cell with its own comparison is much larger than a plain memory cell. So a TCAM is fast, hot and small, and **its size is fixed on the day the chip is made**. That's a wall with 512 holes.

Newer chips mix both: a small TCAM for the first bits, ordinary memory and hashing for the rest ([Switching Chips & Forwarding Tables](../../network-hardware/switching-chips-forwarding-tables/README.md)).

Sources: [[13]](#r13)

<a id="lo-16"></a>
## `LO-16` Lookup Time & Memory
<!-- Finding the Longest Match |  | Five designs on the real table: what a million routes cost -->
`fulltable.py` packs the real table of December 30 into five structures and asks each a million questions: a random route, and a random address inside it. The four fast ones gave the same answer to every question, and so did the list for the 200 that it was checked with. Each question waits for the answer before, so the time is that of a single lookup, and each number is the best of three runs on the [test computer](#level-3-under-the-hood).

```text
$ python3 fulltable.py time
time per lookup in ns, each question waits for the answer before
   routes        list        hash binary trie     LC-trie    DIR-24-8
     1000        1406        44.8        94.2        17.2         5.4
    10000       14071        41.6       113.6        37.0        11.8
   100000      150237        56.4       166.8        78.2        17.6
  1091315     1671490       121.7       270.0       334.5        43.0

all 1091315 routes
                                          list        hash binary trie     LC-trie    DIR-24-8
memory, MB                                 8.7        25.5        28.8        72.7        67.6
ns, questions independent                             63.2       149.9        64.3         1.6
ns, routes arrived in random order                               402.2
ns, route record read too                                                    461.2
ns, only 1,000 addresses, waiting                     39.2       135.1        42.6         8.1
ns, 1,000 addresses, record too                                               53.7

LC-trie: 1020216 leaves, 170886 inner nodes, 2111484 child pointers, widest node 18 bits
         depth of a leaf 2.23 on average, 4 at most, 3.25 nodes read per lookup
         48 x 1020216 + 40 x 170886 + 8 x 2111484 = 72.7 MB, with the kernel's records of 56 bytes 133.8 MB = 123 bytes per route
hash: 2.90 of 18 lengths asked per lookup. Binary trie: 2400016 nodes of 12 bytes. DIR-24-8: 522 second tables
```

![Lines for the time per lookup with 1,000 to 1.09 million routes, both axes in steps of ten. The list rises from about a microsecond to more than a millisecond. The four others stay below a microsecond](./figures/scaling.svg)
*Figure 20: The list grows with the table. The others grow slowly, mostly because their data no longer fit into the caches. Both axes in steps of ten, measured with `fulltable.py time`.*

- **The list** compares with every route. One lookup in the full table takes 1,671,490 ns, more than a millisecond.
- **The hash table** knows only exact questions. So it's asked once per length, from /25 down: "is 1.2.3.0/24 there? 1.2.2.0/23?" On average 2.90 of 18 lengths, because most addresses find a /24 at once. An address that nothing fits costs all 18.
- **In the full table three steps aren't faster than 24.** The LC-trie takes 334.5 ns, the binary trie 270.0. With 1,000 routes, or with only 1,000 different addresses in the full table, the LC-trie is three to six times as fast: 42.6 against 135.1 ns in the second case. The difference is where the data lie. A million scattered questions need nodes that are no longer in the cache, and the LC-trie's nodes take 73 MB, the 12-byte nodes of our binary trie 29.
- **The kernel reads one thing more**, the record of the route, to check its length and find the next hop. It lies somewhere else in memory, and this read alone brings the LC-trie from 334.5 to 461.2 ns.
- **The order in which the routes arrive counts too.** We filled the binary trie from a sorted list, so the nodes of one way lie next to each other. Filled in random order it takes 402.2 ns.
- **Real traffic lies in between.** Most packets go to a few destinations, but an attacker can send each packet to another one. Whoever sizes a router takes the worse row.

**Is that fast enough?** A cable with 100 Gbit/s brings a smallest packet every 84 × 8 / 100 = 6.72 ns. A trie on one core is far too slow for that. DIR-24-8 needs 43.0 ns for one answer, but if the questions don't wait for each other, the processor works on many at once and finishes one every 1.6 ns. For the 1 Gbit/s of router A with full packets, one every 12.3 µs, any of the four will do.

In five runs DIR-24-8 took between 24 and 45 ns in the full table and the binary trie between 254 and 355, so build only on large gaps: here the two tries are about even. The kernel does more per packet than the lookup, and its own table wasn't measured here.

<a id="fm-17"></a>
## `FM-17` Routing Loops
<!-- When Routes Are Wrong | Correct tables, lost packets | How to see a loop, and how one packet becomes 63 -->
The letter for 45990 is a packet for 10.20.15.9. Router A has /20 and sends it to B. Router B knows its own networks, 10.20.6.192/26 with the laptops and 10.20.7.128/26, and the file servers behind C. It has nothing for this address, and takes its default route: to A.

![Two time lines, router A in Frankfurt and router B in São Paulo. A packet crosses from A to B with TTL 63, back with 62, again with 61 and so on. After 6.3 seconds it arrives at B with TTL 1 and is thrown away](./figures/loop.svg)
*Figure 21: One packet, 63 trips across the ocean. With each it uses the line as if it were a new one. From `step3.py`, the middle is left out.*

It enters router A with 64. A lowers it to 63 and sends it, B to 62, and so on. After 63 crossings B lowers 1 to 0, throws the packet away and has to tell the sender "time exceeded". [[1]](#r1) With 100 ms per crossing that takes 6.3 s.

**The loop multiplies traffic.** 32 of the 63 crossings go from A to B. So 1,000 / 32 = 31.25 Mbit/s of packets to addresses that don't exist fill the whole 1 Gbit/s. The people who suffer are those with correct addresses on the same line. A loop is a problem of load before it's a problem of reachability.

**In a trace it's unmistakable.** traceroute sends packets with TTL 1, 2, 3 and notes who reports the end ([Ping & Traceroute](../../network-troubleshooting/ping-traceroute/README.md)):

```text
$ python3 step3.py trace
 1  router A     0 ms
 2  router B   200 ms
 3  router A   200 ms
 4  router B   400 ms
 5  router A   400 ms
 6  router B   600 ms
```

- **The same two names alternate** until the program gives up. The time grows by one round trip with every second line.
- **The guilty one is the router that should have known better**, not automatically the last in the list. Ask both tables: which one is in charge of this prefix? Here it's B: it has no route for its own block.
- **Stars at the end aren't a loop.** They mean that nobody answers: a blackhole, a firewall, or a router that sends no messages.
- **Short loops are normal** while routers learn of a change, because they don't all learn it in the same millisecond. A loop that stays is a mistake in somebody's table.

Sources: [[1]](#r1)[[2]](#r2)

<a id="fm-18"></a>
## `FM-18` Reverse Path Filtering
<!-- When Routes Are Wrong |  | Why a server with two cables ignores requests that really arrive -->
A web server has two cables: `eth0` with the public address 198.51.100.80, and `eth1` with 10.30.0.80 for the company. Its default route points to `eth0`. A laptop in São Paulo, 10.20.6.194, opens 10.30.0.80. Nothing. A colleague in the same room as the server, 10.30.0.7, has no problem.

![The laptop's request reaches the server through eth1 and then a check. The check asks the table for the way back to 10.20.6.194, and the table says eth0. The arrow from the check to the web server program is crossed out, the program is never reached. A dashed line from eth0 to the internet shows where an answer would go](./figures/rpf.svg)
*Figure 22: The strict filter at work. The question came in on eth1, the way back would be eth0, so the packet ends at the check.*

`tcpdump -i eth1` shows the request arriving. The web server never sees it, and the firewall's rules for incoming packets (`INPUT`) haven't counted it. Only rules in `PREROUTING`, which run earlier, have. [[26]](#r26) In between sits a check: before Linux accepts a packet, it can look up the **sender's** address in its own table. Would the answer leave by the interface on which this packet came? This is reverse path filtering, a protection against forged sender addresses. [[15]](#r15)

| `rp_filter` | What it asks | Our request |
|---:|---|---|
| 0 | nothing | let in, and the answer leaves by `eth0` |
| 1, strict | is the best way back this interface? | **dropped, without a message** |
| 2, loose | is there any way back at all? | let in, and the answer leaves by `eth0` |

With 0 or 2 the packet is let in, and the trouble moves one step on: an answer with the sender 10.30.0.80 leaves into the internet, and the first router that checks drops it.

**What costs the hours are three details:**

- **The default isn't the same everywhere.** The kernel's is 0, "some distributions enable it". [[14]](#r14) systemd, which starts most Linux systems, sets 2. [[17]](#r17)
- **The larger number wins.** The kernel takes the maximum of `net.ipv4.conf.all.rp_filter` and the interface's own value. [[14]](#r14) Setting only `all` to 0 changes nothing if `eth1` says 1.
- **Only one counter knows.** `nstat -az TcpExtIPReversePathFilter` goes up with each such packet.

**The cure is a way back**, and not a missing filter. If the company's networks are known, one route is enough:

```bash
ip route add 10.0.0.0/8 via 10.30.0.1 dev eth1
```

If they aren't, answers go by their own sender address: the rule for 10.30.0.80 from [Policy Routing](#en-11). The check uses the same rules, with sender and receiver swapped, so the strict filter is satisfied too. [[16]](#r16) Switching the filter to loose helps only if the answer really arrives on its other way. And commands like these are gone after a restart: put the route into the system's network configuration as well.

Sources: [[14]](#r14)[[15]](#r15)[[16]](#r16)[[17]](#r17)[[26]](#r26)

<a id="rc-19"></a>
## `RC-19` 512K Day
<!-- Real Cases | Three nights on which the wall was wrong | How 15,000 new lines pushed old routers over a setting nobody had looked at -->
**What people saw.** On August 12, 2014, from about 08:00 UTC, users reported slow connections and outages across the internet. BGPmon, a company that watches the routes of the whole net, counted outages for 12,563 prefixes that day, against 6,033 on an average one. Both this number and the 2,587 networks behind it were the highest in twelve months. [[18]](#r18)

**What happened inside.** A family of large routers, Cisco's 7600 and the related switch 6500, keeps its forwarding table in a TCAM. This memory is divided when the machine starts: so much for IPv4, so much for IPv6. On the cards for large tables, with names that end in XL, the factory setting was "512k", shared by IPv4 routes and MPLS labels, a second way of forwarding that providers use. Up to a million would have fit. [[19]](#r19)

![A tall dark router in an open white cabinet. Cards stand upright side by side in its frame, and yellow cables leave at the right](./figures/router-7609.jpg)
*Figure 23: A Cisco 7609, one of the models with this setting. Each upright card is a part of the machine: some hold the cables, one or two are the brain. The TCAM sits on the brain and on some of the others. Photo: Affan Basalamah from Bandung, Indonesia, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0), [source](https://commons.wikimedia.org/wiki/File:Cisco_7609_itb.jpg). Scaled down.*

![The number of IPv4 routes from 1989 to 2026 rises from a few hundred to 1.1 million. A line marks 512,000, the number in the reports. It's reached in August 2014](./figures/growth.svg)
*Figure 24: Nothing jumped in 2014. The table had been growing toward the setting for 25 years. Data: Geoff Huston, bgp.potaroo.net [[4]](#r4), drawn from `growth.tsv`.*

**The trigger.** Most providers saw about 500,000 prefixes that week. At 07:48 UTC about 15,000 more appeared, nearly all from two networks of Verizon, 701 and 705: pieces of blocks that are normally announced as a whole, among them 170 pieces of 72.69.0.0/16. A customer in Chicago went from 500,000 to 515,000 routes and back within minutes. Why the summing failed at Verizon isn't in the report. [[18]](#r18)

**What a full TCAM does.** The router writes one message, "Some entries will be software switched", and from then on a part of the packets goes to its small main processor. That's the minute in the thick book. And it stays that way: even when the number of routes falls below the limit again, the state remains until somebody clears it. [[19]](#r19) A flood of a few minutes was enough for a bad day.

**Where exactly was the edge?** The sources say 512,000, but Cisco's own example answers the command `1000` with "Maximum routes set to 1024000", so its k is 1,024. Then 512k is 524,288. How far a router was from there depended on its neighbors. With Chicago's 515,000 it needed about 9,300 more entries, from the routes of its own company, of its customers' private networks, and from labels. But a router with 512,000 before that morning, as in Figure 25, would pass the edge with the 15,000 alone. This is our reading. The reports don't say which routers failed.

![The number of routes, hour by hour from August 7 to 15, 2014, between 511,000 and 514,000. Two dots show another router, in Chicago: 500,000 before and 515,000 at the peak. A line at 524,288 lies well above all of them](./figures/august.svg)
*Figure 25: Read once an hour, the peak of August 12 isn't there at all. Only somebody who watched each change saw it. The dots are BGPmon's values for a router in Chicago. Each router counts a little differently, so compare the step and not the height. Data: `growth.tsv` [[4]](#r4) and BGPmon [[18]](#r18).*

**What was changed.** Cisco's advice came with one command, `mls cef maximum-routes ip 1000`. It works only after a restart, and it takes the room from IPv6 and others, for which 8,000 places remain. [[19]](#r19) This cure has run out too: 1,024,000 entries are fewer than today's 1,091,315 prefixes. Such a router overflows again.

In the language of the train: the holes were there, but the board was still on, and it only comes off when the train stands still.

**What prevents it**: an alarm at 80 % of the hardware table, and more room before the growth gets there. A limit on how many prefixes a neighbor may send is a good second line toward customers who should send few. It wouldn't have helped here: 15,000 more on a full table are 3 %, and a limit that tight cuts the whole connection to the provider, with all its routes.

Sources: [[4]](#r4)[[18]](#r18)[[19]](#r19)

<a id="rc-20"></a>
## `RC-20` Microsoft, January 2023
<!-- Real Cases |  | One command on one router, and every wall in the network is taken down -->
**What people saw.** On January 25, 2023, from 07:08 to 12:43 UTC, connections to Azure, Microsoft 365 and other services were slow or timed out, in many regions at once. [[20]](#r20)

**What happened inside.** An engineer was adding capacity in Madrid, which included giving each new router another address. The written procedure for this had been changed to fix trouble from earlier runs. The new version contained a command that clears the database from which the inner routing protocol computes its routes. On the routers of two manufacturers it clears only the machine on which it's typed. On those of a third it tells **all** connected routers to compute anew.

So every router of the company's worldwide network began to recompute how to reach every other one. And because the inner routes moved, the outer ones had to be checked and announced again as well. That's the [second lookup](#rt-08) at the scale of a planet: a route to the internet is only as good as the inner route to its next hop. During this time packets were lost or took long ways.

![A time line from 07:08 to 12:43. 07:08 first command, 07:11 monitoring sees it, 07:41 the same command on the second router, 08:20 cause found, 09:05 nearly all devices are back, 09:25 the last ones, 12:43 all over](./figures/microsoft.svg)
*Figure 26: The second command came 33 minutes after the first, when the alarm was already on. From Microsoft's report, 07:41 computed from it.*

**Three decisions made it large**, all in the report:

- The changed procedure hadn't been tested again.
- The list of forbidden commands didn't have this one, because nobody had noticed that it acts differently on that model.
- The engineer wasn't told about the alarm, and did the same on the second router.

By 09:25 all devices were back, but some connections stayed bad until 12:43. The systems that take sick devices out and spread the traffic had been stopped during the event and had to be started by hand.

**What was changed.** Announced were: blocking such commands on all three vendors' routers, making visible who changes what, training, and a review of the procedures that nobody had approved yet. The report gives February to April 2023 as planned dates. [[20]](#r20)

In the language of the train: somebody in Madrid shook out one wall, and on this model that means "everybody empties their holes and sorts the labels anew".

Sources: [[20]](#r20)

<a id="rc-21"></a>
## `RC-21` Millions of Home Routers in a Loop
<!-- Real Cases |  | The missing wastebasket, found from outside by counting answers -->
**What was seen.** In 2021 a research group searched the IPv6 internet for the last router before people's homes, and sent packets to addresses that nobody uses. In 15 address blocks of providers in China, India and the USA, 5,792,237 devices sent them in circles, 11.04 % of all that were found. A new study scanned a part of each of the same blocks in 2025 and found 3,501,369, now 1.43 %. Worldwide it's 4.5 million, 1.6 %. [[21]](#r21) The two can't simply be compared. The new scan took one prefix per block. And a single Indian mobile network, where only 0.04 % loop, makes up 206 of the 245 million devices that it found, which pulls the share down.

**What happens inside.** It's router B again. With IPv6 a provider gives a home a whole block, for example a /56 with 256 networks. The home router uses one or two of them. A packet comes for one of the other 254:

![The provider's router sends everything for the block 2001:db8:80::/56 to the home router. This one knows only the network 2001:db8:80:0::/64 behind it. A packet for 2001:db8:80:77::1 finds no route there except the default route, and goes back to the provider](./figures/home.svg)
*Figure 27: The home router has a route for its own network and one for everything else. The rest of its own block is missing.*

**The cause is one missing line**, and the rule for it is old. The requirements for home routers say it in one sentence: what falls into the assigned block and into none of the networks in use must be dropped, "the next hop [...] should be the null destination". [[22]](#r22)

**What it can do.** An IPv6 packet may start with a hop limit of 255. If the home router is 15 hops away, 255 - 15 = 240 trips are left on the line between provider and home (calc). One packet of an attacker costs this line about 240.

**How the study recognizes it.** It sends a packet with a hop limit of 32. If "time exceeded" comes back, it sends the same with 34. If the answer is the same again, the packet didn't get further, it only turned longer. That's also a test that you can do for your own block, with an address from a network that you don't use.

**What was changed.** The authors take the decline as a sign that the repairs after the first report worked. In three of the 15 blocks, though, the number of affected devices rose by more than 9,000. [[21]](#r21)

In the language of the train: the South station has hung up its towns, and forgot the basket.

Sources: [[21]](#r21)[[22]](#r22)

# Build your own
You build the wall, the glance, the circle and the thick book, in four files. Python 3.9 or later, nothing else. Save the four programs as `step1.py`, `step2.py`, `step3.py` and `step4.py` in one folder: each one imports from those before it.

<a id="by-22"></a>
## `BY-22` A List & the Rule
<!-- Build Your Own | Four files, one idea each | The longest match in ten lines, and two wrong rules next to it -->
The table is the text from Level 2. `parse` turns each line into three things: the prefix as a number, its length, and the rest. The heart is `fits` and `longest`.

```python
# Step 1: a routing table as a list. Of all routes that fit, the one with the longest prefix wins.
# Run: python3 step1.py, or with addresses: python3 step1.py 10.20.7.200 10.99.0.1
import sys
from ipaddress import IPv4Address, IPv4Network

ROUTER_A = """
default via 192.0.2.1 dev wan0 proto static
10.0.0.0/8 via 203.0.113.241 dev core0 proto static metric 10
10.20.0.0/20 via 203.0.113.242 dev core0 proto ospf metric 20
10.20.7.192/26 via 203.0.113.243 dev core0 proto static metric 100
192.0.2.0/30 dev wan0 proto kernel scope link src 192.0.2.2
203.0.113.240/28 dev core0 proto kernel scope link src 203.0.113.244
"""


def parse(text):
    routes = []
    for line in text.strip().splitlines():
        words = line.replace("default", "0.0.0.0/0").split()
        kind = words.pop(0) if words[0] == "blackhole" else "unicast"
        block = IPv4Network(words[0])                              # refuses 10.20.7.200/26: bits behind the prefix
        route = dict(zip(words[1::2], words[2::2]), prefix=words[0], kind=kind)
        routes.append((int(block.network_address), block.prefixlen, route))
    return routes


def fits(address, net, length):
    return (address ^ net) >> (32 - length) == 0                   # the first bits are the same


def longest(routes, address):
    found = [r for r in routes if fits(address, r[0], r[1])]
    return max(found, key=lambda r: r[1])[2] if found else None


def first(routes, address):                                        # wrong on purpose: the first line that fits
    return next((r[2] for r in routes if fits(address, r[0], r[1])), None)


def cheapest(routes, address):                                     # wrong on purpose: Rike's rule
    found = [r[2] for r in routes if r[1] and fits(address, r[0], r[1])]
    return min(found, key=lambda r: int(r.get("metric", 0)), default=longest(routes, address))


def addresses(words):
    try:
        return [IPv4Address(w) for w in words]
    except ValueError as e:
        sys.exit(f"not an address: {e}")


if __name__ == "__main__":
    words, rule = sys.argv[1:], longest
    if words and words[0] in ("first", "cheapest"):
        rule = {"first": first, "cheapest": cheapest}[words.pop(0)]
    for a in addresses(words or ["10.20.7.200", "10.20.7.130", "10.99.0.1", "198.51.100.80"]):
        r = rule(parse(ROUTER_A), int(a))
        print(f"{str(a):14} {r['prefix']:16} next {r.get('via', 'the receiver'):14} dev {r['dev']}")
```

Its output is in [Longest Prefix Match](#rt-05). **Break it** with Rike's rule, and then with "the first line that fits":

```text
$ python3 step1.py cheapest
10.20.7.200    10.0.0.0/8       next 203.0.113.241  dev core0
10.20.7.130    10.0.0.0/8       next 203.0.113.241  dev core0
10.99.0.1      10.0.0.0/8       next 203.0.113.241  dev core0
198.51.100.80  0.0.0.0/0        next 192.0.2.1      dev wan0
```

```text
$ python3 step1.py first
10.20.7.200    0.0.0.0/0        next 192.0.2.1      dev wan0
10.20.7.130    0.0.0.0/0        next 192.0.2.1      dev wan0
10.99.0.1      0.0.0.0/0        next 192.0.2.1      dev wan0
198.51.100.80  0.0.0.0/0        next 192.0.2.1      dev wan0
```

With `cheapest` the file server's packets go to router G, the coast. With `first` everything goes to the internet, because the default route happens to be on top. An address that isn't one, such as 10.20.7.999, is refused with a message.

<a id="by-23"></a>
## `BY-23` A Trie
<!-- Build Your Own |  | The same answers with at most 32 steps -->
A node is a list with three places: the child for 0, the child for 1, and a route or nothing. `lookup` walks and remembers.

```python
# Step 2: the same table as a tree of bits. At most one step per bit, however many routes there are.
# Run: python3 step2.py, or python3 step2.py 10.20.7.130
import random
import sys

from step1 import ROUTER_A, addresses, longest, parse


def build(routes):
    root = [None, None, None]                                      # the child for 0, the child for 1, a route
    for net, length, route in routes:
        node = root
        for depth in range(length):
            bit = net >> (31 - depth) & 1
            if node[bit] is None:
                node[bit] = [None, None, None]
            node = node[bit]
        node[2] = route
    return root


def lookup(root, address, seen=lambda depth, route: None):
    node, best = root, root[2]
    if best:
        seen(0, best)
    for depth in range(32):
        node = node[address >> (31 - depth) & 1]
        if node is None:
            seen(depth, None)                                      # the path ends: nothing longer can fit
            break
        if node[2]:
            best = node[2]                                         # remember it and go on
            seen(depth + 1, best)
    return best


def count(node):
    return 1 + sum(count(child) for child in node[:2] if child)


if __name__ == "__main__":
    routes = parse(ROUTER_A)
    root = build(routes)
    for a in addresses(sys.argv[1:] or ["10.20.7.200"]):
        bits = f"{int(a):032b}"
        print(a, "=", " ".join(bits[i:i + 8] for i in range(0, 32, 8)))

        def seen(depth, route):
            what = f"remember {route['prefix']}, next {route.get('via', 'the receiver')}" if route else "no child for the next bit: stop"
            print(f"  after {depth:2} bits  {what}")

        print("  answer:", lookup(root, int(a), seen)["prefix"])
    for a in [random.getrandbits(32) for _ in range(20000)] + [r[0] + d for r in routes for d in (0, 1)]:
        assert lookup(root, a) == longest(routes, a)
    print(f"{len(routes)} routes, {count(root)} nodes, same answers as the list for 20,000 random addresses")
```

```text
$ python3 step2.py
10.20.7.200 = 00001010 00010100 00000111 11001000
  after  0 bits  remember 0.0.0.0/0, next 192.0.2.1
  after  8 bits  remember 10.0.0.0/8, next 203.0.113.241
  after 20 bits  remember 10.20.0.0/20, next 203.0.113.242
  after 26 bits  remember 10.20.7.192/26, next 203.0.113.243
  after 26 bits  no child for the next bit: stop
  answer: 10.20.7.192/26
6 routes, 81 nodes, same answers as the list for 20,000 random addresses
```

These are the steps of the [slow motion](#lo-12). At the end the program asks 20,000 random addresses in both ways, and also the first two of each prefix, and stops if one answer differs. Try the neighbor and a stranger:

```text
$ python3 step2.py 10.20.7.130 198.51.100.80
10.20.7.130 = 00001010 00010100 00000111 10000010
  after  0 bits  remember 0.0.0.0/0, next 192.0.2.1
  after  8 bits  remember 10.0.0.0/8, next 203.0.113.241
  after 20 bits  remember 10.20.0.0/20, next 203.0.113.242
  after 25 bits  no child for the next bit: stop
  answer: 10.20.0.0/20
198.51.100.80 = 11000110 00110011 01100100 01010000
  after  0 bits  remember 0.0.0.0/0, next 192.0.2.1
  after  5 bits  no child for the next bit: stop
  answer: 0.0.0.0/0
6 routes, 81 nodes, same answers as the list for 20,000 random addresses
```

For 10.20.7.130 the walk gets one bit short of the /26. 200 begins with the bits 11, and 130 with 10. For the stranger it's over after 5 bits, and only the default route has been remembered.

<a id="by-24"></a>
## `BY-24` A Loop & Its Cure
<!-- Build Your Own |  | Two correct tables that send a packet around 63 times -->
Now there are two routers. `send` plays the packet: count down, look up, move on.

```python
# Step 3: two routers. Each one decides for itself, and the packet carries a counter.
# Run: python3 step3.py, or python3 step3.py blackhole, or python3 step3.py trace
import sys

from step1 import ROUTER_A, addresses, parse
from step2 import build, lookup

ROUTER_B = """
default via 203.0.113.244 dev core0 proto static
10.20.6.192/26 dev lan0 proto kernel scope link src 10.20.6.193
10.20.7.128/26 dev lan1 proto kernel scope link src 10.20.7.129
10.20.7.192/26 via 203.0.113.243 dev core0 proto static
203.0.113.240/28 dev core0 proto kernel scope link src 203.0.113.242
"""
NAMES = {"203.0.113.244": "A", "203.0.113.242": "B"}
ONE_WAY = 100                                                      # ms between Frankfurt and Sao Paulo


def send(tables, address, ttl):
    """What happened, at which router, and how often the packet has crossed the line between A and B."""
    here, crossings = "A", 0
    while True:
        ttl -= 1                                                   # every router takes one off
        if ttl <= 0:
            return "time exceeded", here, crossings
        route = lookup(tables[here], address)
        if route is None or route["kind"] == "blackhole":
            return "thrown away", here, crossings
        if route.get("via") not in NAMES:
            return "passed on by " + route["dev"], here, crossings
        here, crossings = NAMES[route["via"]], crossings + 1


def world(cure=""):
    return {"A": build(parse(ROUTER_A)), "B": build(parse(ROUTER_B + cure))}


if __name__ == "__main__":
    mode = sys.argv[1] if sys.argv[1:] else ""
    if mode not in ("", "blackhole", "trace"):
        sys.exit("nothing, blackhole or trace")
    tables = world("blackhole 10.20.0.0/20" if mode == "blackhole" else "")
    if mode == "trace":                                            # traceroute: counter 1, 2, 3 ... and who answers?
        for ttl in range(1, 7):
            what, here, crossings = send(tables, int(addresses(["10.20.15.9"])[0]), ttl)
            back = 1 if here == "B" else 0                         # the answer has to cross the line too
            print(f"{ttl:2}  router {here}  {(crossings + back) * ONE_WAY:4} ms")
    else:
        for a in addresses(["10.20.7.130", "10.20.15.9", "198.51.100.80"]):
            what, here, crossings = send(tables, int(a), 64)
            print(f"{str(a):14} {what:20} at router {here}, crossed the line {crossings:2} times = {crossings * ONE_WAY} ms")
```

```text
$ python3 step3.py
10.20.7.130    passed on by lan1    at router B, crossed the line  1 times = 100 ms
10.20.15.9     time exceeded        at router B, crossed the line 63 times = 6300 ms
198.51.100.80  passed on by wan0    at router A, crossed the line  0 times = 0 ms
```

10.20.7.130 exists and arrives. 10.20.15.9 dies after 63 crossings. Now router B gets the line that says what doesn't exist:

```text
$ python3 step3.py blackhole
10.20.7.130    passed on by lan1    at router B, crossed the line  1 times = 100 ms
10.20.15.9     thrown away          at router B, crossed the line  1 times = 100 ms
198.51.100.80  passed on by wan0    at router A, crossed the line  0 times = 0 ms
```

One crossing instead of 63, and 10.20.7.130 still arrives, because its /26 is longer than the /20 of the blackhole.

<a id="by-25"></a>
## `BY-25` The Book & a Wall That's Too Small
<!-- Build Your Own |  | Distance, metric, the second lookup, and a table with five places -->
`choose` makes the wall from the book: only offers for the same prefix compete, first by distance, then by metric. `frame` does both lookups.

```python
# Step 4: the book and the wall. All offers stand in the book (RIB), the best one per prefix hangs on the wall (FIB).
# Run: python3 step4.py, or python3 step4.py 5 for a wall with five places
import sys

from step1 import addresses, longest, parse

DISTANCE = {"kernel": 0, "static": 1, "ospf": 110, "bgp": 200}     # whom we believe first (bgp: from inside the company)
BOOK = """
default via 192.0.2.1 dev wan0 proto static
10.0.0.0/8 via 203.0.113.241 dev core0 proto static metric 10
10.20.0.0/20 via 203.0.113.241 dev core0 proto bgp metric 5
10.20.0.0/20 via 203.0.113.242 dev core0 proto ospf metric 20
10.20.0.0/20 via 203.0.113.245 dev core0 proto ospf metric 30
192.0.2.0/30 dev wan0 proto kernel scope link src 192.0.2.2
203.0.113.240/28 dev core0 proto kernel scope link src 203.0.113.244
10.20.7.192/26 via 203.0.113.243 dev core0 proto static metric 100
"""
CARDS = {"203.0.113.241": "00:00:5e:00:53:41", "203.0.113.242": "00:00:5e:00:53:42", "203.0.113.243": "00:00:5e:00:53:43"}


def choose(book):
    best = {}
    for net, length, route in book:                                # only offers for the SAME prefix compete
        key = (DISTANCE[route["proto"]], int(route.get("metric", 0)))
        if (net, length) not in best or key < best[net, length][0]:
            best[net, length] = (key, route)
    return [(net, length, route) for (net, length), (_, route) in best.items()]


def frame(wall, address):
    route = longest(wall, int(address))
    if route is None:
        return "no route: thrown away"
    neighbor = route.get("via", str(address))                      # no "via": the receiver itself is on this cable
    cable = longest(wall, int(addresses([neighbor])[0]))           # the second lookup: where is the neighbor?
    return f"{route['prefix']:17} neighbor {neighbor:14} on {cable['dev']}, card {CARDS.get(neighbor, 'unknown, ask with ARP')}"


if __name__ == "__main__":
    size = sys.argv[1] if sys.argv[1:] else "512"
    if not size.isdecimal():
        sys.exit("the size of the wall is a number")
    book = parse(BOOK)
    routes = choose(book)
    wall, out = routes[:int(size)], routes[int(size):]
    print(f"{len(book)} offers in the book, {len(routes)} prefixes, {len(wall)} on the wall. Left out:", *[r[2]["prefix"] for r in out] or ["none"])
    for a in addresses(["10.20.7.200", "10.20.15.9", "203.0.113.250"]):
        print(f"{str(a):14}", frame(wall, a))
```

```text
$ python3 step4.py
8 offers in the book, 6 prefixes, 6 on the wall. Left out: none
10.20.7.200    10.20.7.192/26    neighbor 203.0.113.243  on core0, card 00:00:5e:00:53:43
10.20.15.9     10.20.0.0/20      neighbor 203.0.113.242  on core0, card 00:00:5e:00:53:42
203.0.113.250  203.0.113.240/28  neighbor 203.0.113.250  on core0, card unknown, ask with ARP
```

The last address is on the cable itself: no `via`, so its own hardware address is needed. **Break it**: this wall has five places for six prefixes.

```text
$ python3 step4.py 5
8 offers in the book, 6 prefixes, 5 on the wall. Left out: 10.20.7.192/26
10.20.7.200    10.20.0.0/20      neighbor 203.0.113.242  on core0, card 00:00:5e:00:53:42
10.20.15.9     10.20.0.0/20      neighbor 203.0.113.242  on core0, card 00:00:5e:00:53:42
203.0.113.250  203.0.113.240/28  neighbor 203.0.113.250  on core0, card unknown, ask with ARP
```

No error, no lost packet at this router. 10.20.7.200 quietly goes to router B, because the /20 fits too. This is the other way in which a full table can fail. The Cisco of 2014 noticed and got slow. A table that just leaves the new line out sends packets the wrong way at full speed.

<a id="by-26"></a>
## `BY-26` Exercises
<!-- Build Your Own |  | Five questions, from reading a table to squeezing a trie -->
**1.** Which line does router A take for 10.20.7.191, 10.20.7.192, 10.20.16.0 and 192.0.2.3? Do it on paper first. (Each answer is a program of its own, next to the four steps.)

<details><summary>Answer</summary>

```python
# Exercise 1: which line wins? Run: python3 answer1.py
from step1 import ROUTER_A, addresses, longest, parse


def door(table, address):
    route = longest(parse(table), int(addresses([address])[0]))
    return f"{address:14} {route['prefix']:16} {route['dev']}" if route else f"{address:14} no route"


for a in ("10.20.7.191", "10.20.7.192", "10.20.16.0", "192.0.2.3"):
    print(door(ROUTER_A, a))
```

```text
$ python3 answer1.py
10.20.7.191    10.20.0.0/20     core0
10.20.7.192    10.20.7.192/26   core0
10.20.16.0     10.0.0.0/8       core0
192.0.2.3      192.0.2.0/30     wan0
```

.191 is the last address before the /26, .192 its first. 10.20.0.0/20 ends at 10.20.15.255, so 10.20.16.0 falls back to the /8. The /30 holds 192.0.2.0 to 192.0.2.3.

</details>

**2.** A VPN wants to take over all traffic without touching the existing default route, so that everything is as before when it ends. Which routes does it add? And why does it need a third one, for its own server 198.51.100.44?

<details><summary>Answer</summary>

Two routes with one bit each, 0.0.0.0/1 and 128.0.0.0/1. Together they cover everything, and both are longer than /0. OpenVPN calls this `def1`. [[23]](#r23)

```python
# Exercise 2: a VPN takes over without touching the default route. Run: python3 answer2.py
from step1 import ROUTER_A, addresses, longest, parse


def door(table, address):
    route = longest(parse(table), int(addresses([address])[0]))
    return f"{address:14} {route['prefix']:16} {route['dev']}" if route else f"{address:14} no route"


halves = "0.0.0.0/1 dev tun0\n128.0.0.0/1 dev tun0\n"
exception = "198.51.100.44/32 via 192.0.2.1 dev wan0\n"
for name, extra in (("two halves", halves), ("and one exception", halves + exception)):
    print(name)
    for a in ("198.51.100.80", "10.20.7.200", "198.51.100.44"):
        print(" ", door(ROUTER_A + extra, a))
```

```text
$ python3 answer2.py
two halves
  198.51.100.80  128.0.0.0/1      tun0
  10.20.7.200    10.20.7.192/26   core0
  198.51.100.44  128.0.0.0/1      tun0
and one exception
  198.51.100.80  128.0.0.0/1      tun0
  10.20.7.200    10.20.7.192/26   core0
  198.51.100.44  198.51.100.44/32 wan0
```

Without the exception the VPN's own packets to its server would go into the tunnel, which needs those packets to exist: a loop inside one machine. And 10.20.7.200 still doesn't use the tunnel, because its /26 is longer than /1. "All traffic" is never quite all.

</details>

**3.** Router A sends to B at 1 Gbit/s. How many Mbit/s of packets to unused addresses are enough to fill this direction, if they reach A with TTL 64?

<details><summary>Answer</summary>

```python
# Exercise 3: how much traffic fills the line of a loop? Run: python3 answer3.py
from step1 import addresses
from step3 import send, world

what, here, crossings = send(world(), int(addresses(["10.20.15.9"])[0]), 64)
there = (crossings + 1) // 2                           # the first and the last crossing go from A to B
assert (what, here, crossings, there) == ("time exceeded", "B", 63, 32)
print(f"{crossings} crossings, {there} of them from A to B")
print(f"1000 Mbit/s / {there} = {1000 / there:.2f} Mbit/s of such packets fill the line from A to B")
```

```text
$ python3 answer3.py
63 crossings, 32 of them from A to B
1000 Mbit/s / 32 = 31.25 Mbit/s of such packets fill the line from A to B
```

</details>

**4.** Write the check from [Reverse Path Filtering](#fm-18), strict and loose, for the server with two cables. What does each say before and after the new route?

<details><summary>Answer</summary>

Strict: the longest match for the sender's address must point to the interface on which the packet came. Loose: any match is enough.

```python
# Exercise 4: the reverse path check. Run: python3 answer4.py
from step1 import addresses, longest, parse

SERVER = """
default via 198.51.100.1 dev eth0
198.51.100.0/24 dev eth0
10.30.0.0/24 dev eth1
"""


def let_in(table, sender, arrived_on, mode):
    best = longest(parse(table), sender)               # the way back to the sender
    return best is not None and (mode == "loose" or best["dev"] == arrived_on)


laptop = int(addresses(["10.20.6.194"])[0])
for name, table in (("before", SERVER), ("with 10.0.0.0/8 dev eth1", SERVER + "10.0.0.0/8 via 10.30.0.1 dev eth1")):
    for mode in ("strict", "loose"):
        verdict = "let in" if let_in(table, laptop, "eth1", mode) else "thrown away"
        print(f"{name:25} {mode:7} {verdict}, way back: {longest(parse(table), laptop)['dev']}")
```

```text
$ python3 answer4.py
before                    strict  thrown away, way back: eth0
before                    loose   let in, way back: eth0
with 10.0.0.0/8 dev eth1  strict  let in, way back: eth1
with 10.0.0.0/8 dev eth1  loose   let in, way back: eth1
```

The second line is the dangerous one: let in, and the answer still leaves by the wrong cable.

</details>

**5.** Path compression, from [LC-Trie in Linux](#lo-13): how many of the 81 nodes stay if only those are kept that hold a route or have two children, and the top?

<details><summary>Answer</summary>

```python
# Exercise 5: path compression. Run: python3 answer5.py
from step1 import ROUTER_A, parse
from step2 import build, count


def squeeze(node, top=False):
    """How many nodes stay, and how many of them lie on the longest way."""
    kids = [squeeze(child) for child in node[:2] if child]
    stays = top or node[2] is not None or len(kids) == 2
    return sum(k[0] for k in kids) + stays, max((k[1] for k in kids), default=0) + stays


root = build(parse(ROUTER_A))
nodes, deepest = squeeze(root, True)
print(f"{nodes} nodes are left of {count(root)}, at most {deepest} on one way")
```

```text
$ python3 answer5.py
7 nodes are left of 81, at most 4 on one way
```

Six hold the routes. The seventh is where 192.0.2.0/30 and 203.0.113.240/28 part: both begin with 1100, and the fifth bit is different. The default route sits at the top itself. On the way to 10.20.7.200 four nodes are read and not 27, but each now has to store which bits were skipped, or the walk could end at a prefix that doesn't fit.

</details>

The other programs: `python3 growth.py` prints when the table passed its limits. For the next two, save APNIC's list [[3]](#r3) as `table.txt` next to the program. It's the one of today, so your numbers will be a little larger. `python3 fulltable.py` counts the lengths in the internet's table, `python3 fulltable.py time` measures the five structures of `lookup.c`, on a computer with an Arm processor and a C compiler.

# Reference
To look something up, or to win an argument.

<a id="rf-27"></a>
## `RF-27` What People Get Wrong
<!-- Reference |  | Eight sentences that sound right -->
| People say | It's like this |
|---|---|
| "The route with the best metric wins" | The longest prefix wins. Among routes with the same prefix the distance decides first, then the metric |
| "The first line that fits wins" | That's how many firewalls work. In a routing table the order means nothing |
| "The router knows the way" | It knows the next hop. The rest is the matter of the others, and they may see it differently |
| "The way back is the way there" | Each direction is decided by other tables. Different ways are common on the internet |
| "No route, no problem, there's a default route" | The default route turns a missing route from a clear error into a loop or a silent loss |
| "TTL prevents loops" | It ends them for each single packet. Until then one packet crosses the line many times: 63 with a TTL of 64, about 240 with a hop limit of 255 |
| "A blackhole route is a fault" | It's a protection if whoever is in charge of the block sets it |
| "`ip route` shows all routes" | It shows the table `main`. Rules, other tables and VRFs come on top |

<a id="rf-28"></a>
## `RF-28` Commands & Formulas
<!-- Reference |  | What to type when a packet takes the wrong way -->
| Question | Linux | macOS |
|---|---|---|
| Which line wins for this address? | `ip route get 10.20.7.200` | `route -n get 10.20.7.200` |
| The whole table | `ip route show table all` | `netstat -rn` |
| Which prefixes cover this address? | `ip route show to match 10.20.7.200` | |
| Rules before the tables | `ip rule` | |
| Changes, live | `ip monitor route` | `route -n monitor` |
| Dropped by the reverse path check? | `nstat -az TcpExtIPReversePathFilter` | |

| Formula | Example |
|---|---|
| fits: `(address ^ prefix) >> (32 - length) == 0`, in C with a line of its own for length 0 | 10.20.7.200 and 10.20.7.192/26: `8 >> 6 = 0` |
| addresses in a prefix = 2^(32 - length) | /26: 64, /20: 4,096 |
| crossings of a loop between two routers = TTL on arrival - 1 | 64: 63 crossings |
| time per smallest packet = 84 × 8 ÷ line rate | 100 Gbit/s: 6.72 ns |

<a id="rf-29"></a>
## `RF-29` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | RFC 1812, "Requirements for IP Version 4 Routers", June 1995 [link](https://www.rfc-editor.org/rfc/rfc1812.txt) | `read` |
| <a id="r2"></a>2 | RFC 4632, "Classless Inter-domain Routing (CIDR)", August 2006 [link](https://www.rfc-editor.org/rfc/rfc4632.txt) | `read` |
| <a id="r3"></a>3 | APNIC, "Raw BGP table", December 30, 2026 [link](https://thyme.apnic.net/current/data-raw-table) | `read` |
| <a id="r4"></a>4 | Geoff Huston, "Active BGP entries (FIB)", 1989 to December 30, 2026 [link](https://bgp.potaroo.net/as2.0/bgp-active.txt) | `read` |
| <a id="r5"></a>5 | ip-route(8), Linux manual page [link](https://man7.org/linux/man-pages/man8/ip-route.8.html) | `read` |
| <a id="r6"></a>6 | ip-rule(8), Linux manual page [link](https://man7.org/linux/man-pages/man8/ip-rule.8.html) | `read` |
| <a id="r7"></a>7 | FRRouting, "Zebra", administrative distance, documentation of December 2026 [link](https://docs.frrouting.org/en/latest/zebra.html) | `read` |
| <a id="r8"></a>8 | Linux kernel, "Virtual Routing and Forwarding (VRF)" [link](https://docs.kernel.org/networking/vrf.html) | `read` |
| <a id="r9"></a>9 | Linux 6.18, `net/ipv4/fib_trie.c` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/ipv4/fib_trie.c) | `read` |
| <a id="r10"></a>10 | Linux kernel, "LC-trie implementation notes" [link](https://docs.kernel.org/networking/fib_trie.html) | `read` |
| <a id="r11"></a>11 | Vincent Bernat, "IPv4 route lookup on Linux", June 21, 2017 [link](https://vincent.bernat.ch/en/blog/2017-ipv4-route-lookup-linux) | `read` |
| <a id="r12"></a>12 | DPDK 26.11, "Longest Prefix Match (LPM) Library" [link](https://doc.dpdk.org/guides/prog_guide/lpm_lib.html) | `read` |
| <a id="r13"></a>13 | Kostas Pagiamtzis, "Introduction to Content-Addressable Memory (CAM)" [link](https://www.pagiamtzis.com/cam/camintro/) | `read` |
| <a id="r14"></a>14 | Linux kernel, "IP Sysctl", `rp_filter`, `ignore_routes_with_linkdown` [link](https://docs.kernel.org/networking/ip-sysctl.html) | `read` |
| <a id="r15"></a>15 | RFC 3704, "Ingress Filtering for Multihomed Networks", March 2004 [link](https://www.rfc-editor.org/rfc/rfc3704.txt) | `read` |
| <a id="r16"></a>16 | Linux 6.18, `net/ipv4/fib_frontend.c`, `__fib_validate_source` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/ipv4/fib_frontend.c) | `read` |
| <a id="r17"></a>17 | systemd 259, `sysctl.d/50-default.conf` [link](https://raw.githubusercontent.com/systemd/systemd/v259/sysctl.d/50-default.conf) | `read` |
| <a id="r18"></a>18 | BGPmon, "What caused today's Internet hiccup", August 13, 2014 [link](https://www.bgpmon.net/what-caused-todays-internet-hiccup/) | `read` |
| <a id="r19"></a>19 | Cisco, "CAT 6500 and 7600 Series Routers and Switches TCAM Allocation Adjustment Procedures", August 18, 2014 [link](https://www.cisco.com/c/en/us/support/docs/switches/catalyst-6500-series-switches/117712-problemsolution-cat6500-00.html) | `read` |
| <a id="r20"></a>20 | Microsoft, Post Incident Review VSG1-B90, "Azure Networking, Global WAN issues", January 25, 2023 [link](https://azure.status.microsoft/en-us/status/history/?trackingId=VSG1-B90) | `read` |
| <a id="r21"></a>21 | "Revisiting and Expanding the IPv6 Network Periphery: Global-Scale Measurement and Security Analysis", arXiv 2604.19487v2, 2026, with the values of the study of 2021 [link](https://arxiv.org/html/2604.19487v2) | `read` |
| <a id="r22"></a>22 | RFC 7084, "Basic Requirements for IPv6 Customer Edge Routers", WPD-5, November 2013 [link](https://www.rfc-editor.org/rfc/rfc7084.txt) | `read` |
| <a id="r23"></a>23 | OpenVPN 2.6.14, manual, `redirect-gateway def1` [link](https://raw.githubusercontent.com/OpenVPN/openvpn/v2.6.14/doc/man-sections/vpn-network-options.rst) | `read` |
| <a id="r24"></a>24 | netstat(1), manual page of macOS, read with `man netstat` on version 27.3, and in a copy on the web [link](https://keith.github.io/xcode-man-pages/netstat.1.html) | `read` |
| <a id="r25"></a>25 | DPDK 26.11, "Longest Prefix Match 6 (LPM6) Library" [link](https://doc.dpdk.org/guides/prog_guide/lpm6_lib.html) | `read` |
| <a id="r26"></a>26 | Linux 6.18, `net/ipv4/ip_input.c`, `ip_rcv` and `ip_rcv_finish_core` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/ipv4/ip_input.c) | `read` |
| <a id="r27"></a>27 | Juniper, "Junos OS Architecture Overview" [link](https://www.juniper.net/documentation/us/en/software/junos/junos-overview/topics/concept/junos-software-architecture.html) | `read` |
