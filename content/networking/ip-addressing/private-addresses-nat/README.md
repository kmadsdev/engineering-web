<!-- NW-11.14 | deep | M -->
# Private Addresses & NAT
`NW-11.14` [Networking](../../README.md) › Network Foundations › IP Addressing · about 74 minutes

Your laptop has an address that a billion other devices may have too, and still every answer from the internet finds it. That works because a machine in the middle, usually the router at home, rewrites the sender of each packet and remembers what it wrote. After this page you can read its table, say why a quiet connection dies, compute when it runs out of numbers, and explain how two computers behind two such machines still reach each other.

**Needs**: [IPv4 & IPv6](../ipv4-ipv6/README.md), [Sockets & Ports](../../tcp/sockets-ports/README.md). **Leads to**: [NAT Traversal (STUN, TURN, ICE)](../../udp-quic/nat-traversal/README.md), [Internet & NAT Gateways](../../../cloud/cloud-networking/internet-nat-gateways/README.md), [Virtual Private Cloud (VPC)](../../../cloud/cloud-networking/virtual-private-cloud/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 12 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Tent 4, Everywhere</a></td><td>Why an answer to "tent 4" can never arrive</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Magda's Book</a></td><td>One address for eighty tents, and a line for each writer</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Four Cards That Fail</a></td><td>Silence, strangers, a crowd, and an address in the wrong place</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Two Campsites</a></td><td>How two people meet whose mail is both thrown away</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">NAT</a></td><td>The box in your hall does Magda's work</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 19 minutes</td></tr>
    <!-- Translation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Translation</h3>
    <h8>Tent numbers</h8></td>
    <td nowrap><code>TR-06</code></td><td><a href="#tr-06">Private Address Ranges</a></td><td>Which addresses may be used inside, and what happens at an overlap</td></tr>
    <tr><td nowrap><code>TR-07</code></td><td><a href="#tr-07">Port Address Translation</a></td><td>How one address serves hundreds of laptops, and which kinds of NAT there are</td></tr>
    <tr><td nowrap><code>TR-08</code></td><td><a href="#tr-08">NAT Timeouts</a></td><td>How long a silent connection lives, and what to send against it</td></tr>
    <!-- Reachability -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reachability</h3>
    <h8>Coming in</h8></td>
    <td nowrap><code>RE-09</code></td><td><a href="#re-09">Port Forwarding & Hairpinning</a></td><td>How a stranger reaches the printer, and why the same address fails from inside</td></tr>
    <tr><td nowrap><code>RE-10</code></td><td><a href="#re-10">NAT vs. Firewall</a></td><td>What NAT stops by accident, and what it lets through</td></tr>
    <tr><td nowrap><code>RE-11</code></td><td><a href="#re-11">Double NAT & Carrier-Grade NAT</a></td><td>A campsite inside a campsite, and what you can no longer do there</td></tr>
    <!-- Operation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Operation</h3>
    <h8>Costs and faults</h8></td>
    <td nowrap><code>OP-12</code></td><td><a href="#op-12">Ways to Need Less NAT</a></td><td>What NAT costs in a cloud, and four ways around it</td></tr>
    <tr><td nowrap><code>OP-13</code></td><td><a href="#op-13">NAT Diagnosis</a></td><td>From what a user reports to the counter that proves it</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 30 minutes</td></tr>
    <!-- Packet & Table -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Packet & Table</h3>
    <h8>One millisecond</h8></td>
    <td nowrap><code>PT-14</code></td><td><a href="#pt-14">Two Laptops, One Port</a></td><td>What the NAT does when two connections look the same</td></tr>
    <tr><td nowrap><code>PT-15</code></td><td><a href="#pt-15">Incremental Checksum Updates</a></td><td>Which bytes a NAT changes, and why it doesn't have to read the rest</td></tr>
    <tr><td nowrap><code>PT-16</code></td><td><a href="#pt-16">Connection Tracking</a></td><td>What one line looks like in Linux, and how a packet finds it</td></tr>
    <!-- Limits -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Limits</h3>
    <h8>Out of boxes</h8></td>
    <td nowrap><code>LI-17</code></td><td><a href="#li-17">Port Exhaustion</a></td><td>How many connections one address carries, and why it fails before the pool is empty</td></tr>
    <tr><td nowrap><code>LI-18</code></td><td><a href="#li-18">Full Connection Table</a></td><td>When Linux throws new connections away, and what fills the table</td></tr>
    <tr><td nowrap><code>LI-19</code></td><td><a href="#li-19">Port Blocks & Shared Reputation</a></td><td>How a provider divides an address, and who's punished when one customer misbehaves</td></tr>
    <!-- Peer to Peer -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Peer to Peer</h3>
    <h8>Meeting</h8></td>
    <td nowrap><code>PP-20</code></td><td><a href="#pp-20">Mapping & Filtering Behavior</a></td><td>Two questions that decide whether two people behind NATs can meet</td></tr>
    <tr><td nowrap><code>PP-21</code></td><td><a href="#pp-21">UDP Hole Punching</a></td><td>How two computers behind two NATs talk without anybody in between</td></tr>
    <tr><td nowrap><code>PP-22</code></td><td><a href="#pp-22">Application Layer Gateways</a></td><td>What happens to an address in the text, and why the helper is a risk</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Memory that failed</h8></td>
    <td nowrap><code>RC-23</code></td><td><a href="#rc-23">GitLab: 917,504 Ports (2021, 2022)</a></td><td>A shelf that was full although nobody could say of what</td></tr>
    <tr><td nowrap><code>RC-24</code></td><td><a href="#rc-24">GitLab: Ten Minutes of Silence (2019)</a></td><td>Why the output of a test vanished whenever the test was quiet for long</td></tr>
    <tr><td nowrap><code>RC-25</code></td><td><a href="#rc-25">NAT Slipstreaming (2020)</a></td><td>How a web page made a router open a port to the inside</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 12 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Five small steps</h8></td>
    <td nowrap><code>BY-26</code></td><td><a href="#by-26">The Book</a></td><td>A table that translates, then one that forgets and fills up</td></tr>
    <tr><td nowrap><code>BY-27</code></td><td><a href="#by-27">A Door, a Hole, Real Sockets</a></td><td>A port forward, a hairpin, two NATs that let each other in, and real packets</td></tr>
    <tr><td nowrap><code>BY-28</code></td><td><a href="#by-28">Exercises</a></td><td>Five tasks, from arithmetic to a guessed port</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 1 minute</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-29</code></td><td><a href="#rf-29">What People Get Wrong</a></td><td>Eight sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-30</code></td><td><a href="#rf-30">Formulas & Glossary</a></td><td>The five sums and the words of this page</td></tr>
    <tr><td nowrap><code>RF-31</code></td><td><a href="#rf-31">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A campsite by a lake in summer, and its post. No computer needed.

<a id="id-01"></a>
## `ID-01` Tent 4, Everywhere
<!-- The Idea | A scene | Why an answer to "tent 4" can never arrive -->
Ilias is spending the whole summer at Lakeside Camping. His tent stands on pitch number 4, and everybody there calls it tent 4. He writes a card to his Aunt Rosa in the city, and in the corner for the sender he writes what he's called here: "tent 4".

![A green meadow behind a stone wall. A few tents and cars stand along the trees, and a stone building stands on the right by the track](./figures/campsite.jpg)
*Figure 1: A campsite in Kettlewell, England. The numbers of the pitches mean something on this meadow and nowhere else. Photo: Stephen Craven, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0), [source](https://commons.wikimedia.org/wiki/File:Kettlewell_campsite_-_geograph.org.uk_-_4659035.jpg).*

The card reaches Rosa without trouble, because her address is on it, and there's only one house with that address. She writes back at once: "To tent 4". The post office looks at it and gives up. Thousands of campsites have a tent 4.

![Three pictures. Ilias writes a card with the sender tent 4. Rosa gets it and answers to tent 4. At the post office her answer lies on the counter, because thousands of campsites have a tent 4](./figures/lost.svg)
*Figure 2: The way there works, because Rosa's address is unique. The way back doesn't, because his isn't.*

Why don't they give every tent in the world a number of its own? Because there aren't enough addresses. And inside the campsite nobody needs one: a neighbor who wants to visit Ilias finds tent 4 at once. The number is good for the meadow. It's only useless outside.

<a id="id-02"></a>
## `ID-02` Magda's Book
<!-- The Idea |  | One address for eighty tents, and a line for each writer -->
The campsite as a whole does have an address: "Lakeside Camping". Magda sits at the reception, and every card goes through her hands. Behind her hangs a shelf with 40 numbered boxes. When Ilias brings his card, she does two things:

1. She crosses out "tent 4" and writes **"Lakeside Camping, box 17"**. That's an address to which an answer can come.
2. She writes a line into her book: **"box 17 = tent 4, wrote to Rosa"**.

Kirsten in tent 9 is staying just as long. She also writes to Rosa, on the same day. Her card gets box 18, and the book a second line. Rosa now has two cards from the same address, with different boxes. She doesn't know who sleeps in which tent, and she doesn't have to. She answers to what's written on the card.

![Four pictures. Magda replaces tent 4 by box 17 on Ilias's card and writes a line into the book. The same for Kirsten in tent 9 with box 18. Rosa answers to Lakeside Camping, box 17. Magda finds box 17 in the book and brings the answer to tent 4](./figures/book.svg)
*Figure 3: The card leaves with an address that works, and the book brings the answer home.*

Four days after Ilias wrote, Rosa's answer arrives: two days there, two days back. It says "box 17". Magda looks into the book, finds tent 4, and walks over. For Ilias it looks as if his own address had worked.

Everything hangs on the book. The card itself no longer says where Ilias sleeps, and Rosa can't say it either. **Without the line the answer is only paper.**

<a id="id-03"></a>
## `ID-03` Four Cards That Fail
<!-- The Idea |  | Silence, strangers, a crowd, and an address in the wrong place -->
The trick is so good that people forget Magda is there. Then one of these happens.

**Silence.** Magda can't know when two people have finished writing to each other. Nobody tells her. So she has a rule: if nothing went through a box for two weeks, she strikes the line and gives the box to the next guest. Rosa's answer came on day 4, so on day 18 the line is struck. Rosa takes her time and writes again on day 20. When her card arrives on day 22, there's no line, and it's thrown away. Or, worse, box 17 now belongs to Kirsten, who has just written to Rosa again, and she reads a card that was meant for Ilias. Neither Ilias nor Rosa was told that the line had ended.

**A stranger.** A company sends an advertisement to "Lakeside Camping, box 17". Box 17 is in the book, but with Rosa beside it and nobody else. Magda is strict: she only lets in those to whom the tent has written. That looks as if she were guarding the tents. She isn't. She doesn't ask who they are or what they want. If Ilias had written to that company first, their card would lie in his tent. And a card without a box number is thrown away for a simpler reason: she wouldn't know where to put it.

**The crowd.** There are 80 tents and 40 boxes. A line lives for 18 days: 4 until the answer, then 14 of silence. In June two new guests a day write a card, and that needs 2 × 18 = 36 boxes. It fits. In August there are eleven a day. 40 boxes for 18 days each are 2.2 new lines a day, so about four of five cards stay on the counter. The guests of last week have long gone home, and their lines still hold the boxes.

**The address in the text.** On one card Ilias writes, in the middle of the text: "Send the photos to tent 4!" Magda changes the sender in the corner. She doesn't read private mail. So Rosa sends the photos to tent 4, and we know how that ends.

![Four pictures. Rosa's late card finds no line in the book. A stranger's card for box 17 isn't from anybody whom Ilias wrote to. All 40 boxes are taken and the card of tent 63 can't leave. And on a card the corner says box 17, the text says tent 4](./figures/fails.svg)
*Figure 4: Four failures with one cause: all that Magda knows is what stands in the book, and the book only holds what passed the counter.*

Each has a cure. Ilias can write a short card every week, and the two weeks begin again. The shop in tent 20 gets mail from people it has never written to, so Magda hangs up a sign: box 5 always belongs to tent 20. The campsite can rent a second address, with 40 more boxes. And Ilias can ask Rosa what his sender looks like from outside, and write *that* into the text.

![Four pictures of the cures. Ilias writes a short card every week. A sign says that box 5 always belongs to the shop in tent 20. The campsite gets a second address with 40 more boxes. Ilias asks Rosa what his sender looks like from outside and writes that into the text](./figures/cures.svg)
*Figure 5: Write before two weeks are over. A box that always belongs to one tent. More boxes. And ask somebody outside what your sender looks like.*

<a id="id-04"></a>
## `ID-04` Two Campsites
<!-- The Idea |  | How two people meet whose mail is both thrown away -->
Malin is on holiday too, at Pine Camping, and by chance also in tent 4. She and Ilias would like to write to each other. But who begins? Whatever Ilias sends to Pine Camping is from a stranger there, and thrown away. Whatever Malin sends to Lakeside is thrown away here.

Both know Aunt Rosa, and Rosa has a card from each of them. So she can tell each one what the other's sender looks like from outside: "Malin is Pine Camping, box 5." "Ilias is Lakeside Camping, box 17." Now both write to each other, on the same day:

![Four pictures. Rosa tells Ilias and Malin the box of the other. Ilias writes to Pine Camping, box 5: his card is thrown away there, but in Magda's book the line of box 17 now also names Pine Camping, box 5. Malin's card to box 17 is let in. Ilias's second card is let in at Pine Camping as well](./figures/two.svg)
*Figure 6: The first card is lost, and still it does the work. It opens the sender's own book.*

Ilias's first card is thrown away at Pine Camping. But on its way out it went through Magda's hands, and she noted: "box 17 has also written to Pine Camping, box 5." When Malin's card comes from exactly there, it isn't from a stranger any more. From now on both can write, and Rosa is no longer needed.

It only works because Magda uses the **same** box 17 for everybody to whom Ilias writes. A reception that takes a new box for each partner breaks it: then what Rosa saw is no use to Malin.

<a id="id-05"></a>
## `ID-05` NAT
<!-- The Idea |  | The box in your hall does Magda's work -->
Your home has a Magda. It's the router, the box that connects your devices to the internet. Your provider gave it one address. Inside, it hands out numbers of its own, and those numbers are the same in millions of homes.

![A home with a laptop 10.20.0.4 and a second laptop 10.20.0.9, both connected to a router. The router holds a table with two lines. On the outside there's only one address, 203.0.113.7, and behind it the internet with a server](./figures/home.svg)
*Figure 7: The same scene in a home. Two devices inside, one address outside, and a table in between.*

What travels isn't a card but a packet: a small piece of data with the sender's and the receiver's address on it. The "box" is a number between 0 and 65,535 that nearly every packet carries beside the address. It's called a port. The router puts its own address and a free port on the packet, notes it, and turns it back when the answer comes. It does this for every single packet, in millionths of a second.

| Word | At the campsite | What it means |
|---|---|---|
| Private address | tent 4 | an address that's only valid inside, and exists in millions of networks at the same time |
| Public address | "Lakeside Camping" | an address that exists once in the world |
| Port | box 17 | a number beside the address. It says to which conversation a packet belongs |
| Packet | a card | a small piece of data with a sender and a receiver |
| NAT, network address translation | what Magda does | replacing the addresses on packets that pass, and turning it back for the answers |
| Translation table | the book | who inside belongs to which port outside, and to whom they wrote |
| Idle timeout | two weeks | after so much silence the line is struck |
| Port forward | box 5 always belongs to tent 20 | a line that a person wrote, so that strangers can come in |

**Where the picture stops being true.** Magda needs a minute per card, a router handles hundreds of thousands of packets in a second. A real packet has a port at both ends, so a laptop has many conversations at the same time, and each gets its own line. Letters need days and packets a tenth of a second. Some routers are less strict than Magda and let in anybody who has the right number. And many may give the same port to two laptops at once if they talk to different partners, because the table compares the partner too. Magda could do that with her boxes as well, but it would make her book harder to read.

**Where you've met it.** Nearly every home with Wi-Fi, every hotel, and most mobile networks work like this. If a game console complains about a "strict NAT", its router is often one that takes a new box for each partner. If a remote terminal is frozen after your lunch break, somebody has probably struck its line. And if a website says that "too many requests came from your address" and you made none, you're probably sharing a box shelf with strangers.

**In one breath.** Inside, everybody has a number that's worthless outside, so the machine at the door puts its own address on every packet and writes down whose it was. Its memory brings the answers home, and a packet that it can't place usually reaches nobody. That's why silence, crowds and strangers are trouble, and why two people behind two such doors need a common friend to find each other.

What does the table look like in a real network, how long does a line live, and what do you do when something has to come in from outside?

# Level 2: How it works
The campsite grows: an office with 250 laptops, and a router with NAT at its only cable to the internet. These words are needed from here on:

- **IPv4 address**: four numbers from 0 to 255, such as 203.0.113.7. There are about 4.3 billion of them, fewer than there are devices ([IPv4 & IPv6](../ipv4-ipv6/README.md)).
- **`/24`, `/16`, `/8`**: how many of the 32 bits of an address are fixed. `10.20.0.0/24` means all addresses that begin with 10.20.0, so 256 of them ([Subnetting & CIDR](../subnetting-cidr/README.md)).
- **Server**: a computer that waits for requests. Here it's called Rosa.
- **TCP**: the usual way to talk to a server. Both sides open a **connection** first, with a packet called **SYN**, and close it at the end. A refusal is a packet called **RST**, reset.
- **UDP**: single messages without opening or closing. Calls, games and the lookup of names (**DNS**) use it.
- **The four numbers** of a connection: address and port of one side, address and port of the other. They're explained in [Sockets & Ports](../../tcp/sockets-ports/README.md), as is how a computer chooses the port on its own side. We write an end as `10.20.0.4:51000`, the address and then the port.
- **Header**: the lines in front of a packet's data, with its addresses, its ports and some checks. The data behind it is called the **payload**. A NAT changes the header.
- **Checksum**: a small number in the header that's computed from the packet. The receiver computes it again, and notices damage. Whoever changes an address has to correct this number too.
- **Cloud**: computers that one rents by the hour. Amazon's is called AWS, Microsoft's Azure, Google's Google Cloud. All three rent out a NAT as well.
- **Firewall**: something that decides which packets may pass, by rules that a person wrote.
- **RFC**: a numbered document of the internet's engineers. The standards for NAT are RFCs.

![The parts. On the left the laptops of Ilias and Kirsten and a printer. In the middle the NAT with its table and a clock per line. On the right the server. Above, the packet on its way out with the old and the new sender. Below, the answer with the old and the new receiver](./figures/parts.svg)
*Figure 8: Outward the sender is replaced, inward the receiver. The partner's address is never touched.*

The way of one connection:

1. Ilias's laptop sends a packet from `10.20.0.4:51000` to the server, `198.51.100.80:80`. The address of the server isn't inside, so the packet goes to the router.
2. The router looks for these four numbers in its table, together with the kind of packet, TCP or UDP, and finds nothing. It takes a free port, 40017, and writes a line.
3. It replaces the sender by `203.0.113.7:40017`, corrects the checksums, and sends the packet on.
4. The server sees a connection from `203.0.113.7:40017` and answers there.
5. The router finds the line for port 40017, and checks that the packet comes from the partner in it. It replaces the receiver by `10.20.0.4:51000`.
6. Each packet in either direction sets the clock of the line back to zero. When the clock runs out, the line is struck.

## Reference NAT
| Parameter | Value | Origin |
|---|---|---|
| Inside | 10.20.0.0/24: 256 addresses, 253 of them for devices. The first and the last stay free, and the router needs one | set |
| Outside | one address, 203.0.113.7 | set |
| Ilias's laptop | `10.20.0.4:51000`, gets port 40017 outside | set |
| Kirsten's laptop | `10.20.0.9:51000`, gets port 40018 outside | set |
| Server (Rosa) | `198.51.100.80:80` | set |
| Printer that can be reached from outside | `10.20.0.20:443`, as port 8443 outside | set |
| Ports for NAT per outside address | 1024 to 65535 = 64,512, once for TCP and once for UDP [[11]](#r11) | calc |
| A line is struck after | 350 s of silence, as in AWS [[5]](#r5) | set |
| Way | 1 ms to the NAT, 100 ms to the server | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. One day of the post is 50 ms here: two days to Rosa are 100 ms. Only the silence is longer: Magda's 14 days are 350 s, so 25 s for each.

<a id="tr-06"></a>
## `TR-06` Private Address Ranges
<!-- Translation | Tent numbers | Which addresses may be used inside, and what happens at an overlap -->
Everybody may number their tents as they like, as long as they take the numbers that were set aside for it. RFC 1918 of 1996 reserves three ranges for networks inside a house or a company. [[1]](#r1) No router on the internet knows a way to them.

| Range | Addresses | Where you meet it |
|---|---:|---|
| `10.0.0.0/8` | 16,777,216 | companies, clouds, containers |
| `172.16.0.0/12` | 1,048,576 | 172.16 to 172.31, often containers and test networks |
| `192.168.0.0/16` | 65,536 | home routers |
| `100.64.0.0/10` | 4,194,304 | not for you: between a provider and the routers of its customers [[2]](#r2) |

- **The trap is the overlap.** Two companies merge, and both have used 10.20.0.0/24. Now there are two tents 4 on one meadow, and no route can tell them apart. The same happens with a VPN (a protected line into the company network) if your home uses the company's range. The way out is to renumber one side, or to translate between the two ([Overlapping ranges in a VPC](../../../cloud/cloud-networking/virtual-private-cloud/README.md)).
- **The cheap precaution**: take a random piece out of 10.0.0.0/8 instead of 10.0.0.0/24 or 192.168.1.0/24, which everybody takes.
- **Private doesn't mean secret or safe.** It only means "not unique". Whoever is inside can reach these addresses.

<a id="tr-07"></a>
## `TR-07` Port Address Translation
<!-- Translation |  | How one address serves hundreds of laptops, and which kinds of NAT there are -->
Magda writes a new sender on outgoing cards. That's one of three things that people call NAT.

| Kind | What's replaced | Needs a table? | Example |
|---|---|---|---|
| **Source NAT with ports** (PAT, masquerading) | the sender's address and port, on the way out | yes, one line per connection | home router, NAT gateway of a cloud |
| **Destination NAT** | the receiver, on the way in | yes, so that the answer gets the old address back | port forward, many load balancers |
| **One to one** | an address by exactly one other | no | the public address of a single cloud server |

Without a further word, "NAT" nearly always means the first. RFC 3022 describes it: address and port of many inside are mapped to one address and different ports. [[3]](#r3)

```text
inside                partner               outside              silent for
10.20.0.4:51000       198.51.100.80:80      203.0.113.7:40017    0.2 s
10.20.0.9:51000       198.51.100.80:80      203.0.113.7:40018    0.2 s
```

- **Both laptops use port 51000.** They don't know of each other, so that happens. Outside, their connections differ only in the port that the NAT gave them.
- **The server sees one client.** Its log says 203.0.113.7 twice.
- **Ping has no port**, but it has a number that does the same job, the identifier in the message. NAT translates that. Protocols that have neither, or that protect their header with a signature, don't get through many NATs. That's why IPsec, an old kind of VPN, wraps itself into UDP. [[5]](#r5)

On a Linux router this is a handful of lines for `nft`, the tool for its packet rules. A **chain** is a list of rules, and the **hook** says at which moment it's asked: `prerouting` when a packet has just come in, `input` when it's meant for the router itself, `forward` when it's passing through, `postrouting` just before it leaves. `lan0` is the cable to the inside, `wan0` the one to the outside. `dnat` replaces the receiver, `masquerade` the sender, by whatever address the outside has at the moment. Whoever doesn't run a router can skip the block. It was compared with the manual [[15]](#r15), not run here:

```text
table ip nat {
  chain prerouting {
    type nat hook prerouting priority dstnat;
    iifname "wan0" tcp dport 8443 dnat to 10.20.0.20:443
  }
  chain postrouting {
    type nat hook postrouting priority srcnat;
    oifname "wan0" ip saddr 10.20.0.0/24 masquerade
  }
}
table inet filter {
  chain input {
    type filter hook input priority filter; policy drop;
    ct state established,related accept
    iifname { "lo", "lan0" } accept
    meta l4proto { icmp, ipv6-icmp } accept
    iifname "wan0" udp sport 67 udp dport 68 accept
  }
  chain forward {
    type filter hook forward priority filter; policy drop;
    ct state established,related accept
    iifname "lan0" oifname "wan0" accept
    iifname "wan0" ct status dnat accept
  }
}
```

`policy drop` means: what no rule accepts is thrown away. `ct state established` asks the table whether the packet belongs to a line that's already there. One thing is still missing. An ordinary computer throws away packets that aren't meant for itself. This command, given in a terminal, makes Linux pass them on, as a router does: `sysctl -w net.ipv4.ip_forward=1`.

The first table translates. The second one is the firewall. Its chain `input` is for packets to the router itself: without it the router's own login and settings page would be open to the internet. (Port 67 to 68 is DHCP, by which many routers get their outside address.) The chain `forward` says who may begin through the router: everybody inside, and from outside only what the port forward has translated. Leave the second table out, and NAT still works. What's then missing is told in [RE-10](#re-10).

<a id="tr-08"></a>
## `TR-08` NAT Timeouts
<!-- Translation |  | How long a silent connection lives, and what to send against it -->
Two weeks of silence, and Magda strikes the line. She has to: nobody tells her when a conversation is over, and the boxes are few. With TCP a NAT sees the closing packets. But a laptop that's shut or a phone in a tunnel sends none.

![Dots on an axis from 10 seconds to 10 days. For UDP: 30 seconds at Linux without an answer and at Google Cloud, 35 and 65 as the medians of providers, 120 at Linux with answers, 240 at Azure. For TCP: 240 at Azure, 350 at AWS, 1,200 at Google Cloud, 7,440 as the minimum of the standard, 5 days at Linux. A line at 7,200 shows the first keepalive of Linux](./figures/timeouts.svg)
*Figure 9: The three clouds strike a quiet TCP connection long before the first sign of life that Linux sends by default. The axis grows by a factor of 10 per step. Values from the table.*

| Who | UDP | TCP, open and quiet | TCP, after closing |
|---|---|---|---|
| The standard asks for | at least 120 s [[8]](#r8) | at least 7,440 s = 2 h 4 min [[9]](#r9) | at least 240 s while opening or closing [[9]](#r9) |
| Linux 6.18 | 30 s, or 120 s if answers come and it lasts more than 2 s [[7]](#r7) | 432,000 s = 5 days [[6]](#r6) | 120 s [[6]](#r6) |
| AWS NAT gateway | 350 s [[5]](#r5) | 350 s [[5]](#r5) | not stated there |
| Google Cloud NAT | 30 s | 1,200 s | 30 s, or 120 s for gateways made up to September 30, 2026. It may take up to 30 s more until the port is used again [[10]](#r10) |
| Azure NAT Gateway | 240 s | 240 s, can be set up to 7,200 s, which Microsoft doesn't recommend because it holds ports longer [[12]](#r12) | version Standard: the port rests 65 s after a normal end, 16 s after a reset. StandardV2: no rest after a normal end [[12]](#r12) |
| Providers, measured 2016 | median 35 s in landlines, 65 s in mobile networks [[13]](#r13) | not measured | |

**What you see when a line has been struck** depends on who speaks first:

- **The inside speaks.** AWS and Azure answer with an RST, and the program gets "connection reset". [[5]](#r5)[[12]](#r12) Another NAT may just let the packet disappear or write a new line with another port. Then it's the server that sends the RST, because it has never heard of that port.
- **The outside speaks.** There's no line, so the packet can't be delivered. Many NATs and firewalls drop it without a word, and the server sends it again and again, for many minutes, until it gives up. Others answer with an RST, Azure's for example [[12]](#r12), and the server knows at once.
- **Nobody speaks.** Nobody learns it. A program that only waits for news waits forever. That's the worst case, and [RC-24](#rc-24) is one.

**The cure is Ilias's weekly card**: send something before the time is over. TCP has this built in and calls it keepalive. On Linux it's off unless the program asks for it, and then the first one goes out after 7,200 s, then every 75 s. [[14]](#r14) That's far too late for 350 s. So a program sets it for its connection:

```python
import socket
s = socket.create_connection(("www.photos.example", 80))
s.setsockopt(socket.SOL_SOCKET, socket.SO_KEEPALIVE, 1)
s.setsockopt(socket.IPPROTO_TCP, socket.TCP_KEEPIDLE, 240)    # first one after 240 s of silence
s.setsockopt(socket.IPPROTO_TCP, socket.TCP_KEEPINTVL, 30)    # the next after 30 s
s.setsockopt(socket.IPPROTO_TCP, socket.TCP_KEEPCNT, 5)       # five without an answer: closed
```

(The name `TCP_KEEPIDLE` is the one of Linux. On a Mac it's `TCP_KEEPALIVE`.) Why 240 and not 340? Because one of them may get lost. After 340 s there's no time for a second one. For Azure's 240 s even this is too late: take 120.

Let the inside send it. The standard for UDP only demands that packets on their way **out** set the clock back. Whether those coming in do it too is left to each NAT. [[8]](#r8) Linux counts both. [[7]](#r7)

Keepalives have a price. Every phone that has to wake its radio for them loses battery, and every line that's kept alive holds a port. For something that's needed once an hour it's better to close the connection and open a new one.

<a id="re-09"></a>
## `RE-09` Port Forwarding & Hairpinning
<!-- Reachability | Coming in | How a stranger reaches the printer, and why the same address fails from inside -->
Magda's sign says that box 5 always belongs to the shop in tent 20. In a router that's a **port forward**: a line without an end and without a partner. `203.0.113.7:8443` always leads to `10.20.0.20:443`.

- **By hand**, in the settings of the router, or as the `dnat` line above.
- **By the program itself.** Many home routers let programs ask for a port: by UPnP, a way in which devices in a house find and control each other, or by PCP, a standard made for this purpose. [[17]](#r17) That's convenient for games. But UPnP doesn't ask who's asking: by default it has no login, because it was designed for a house in which everybody is trusted. So any program in the house can open a door. The security center CERT/CC advises to consider switching it off. [[41]](#r41)
- **The other way round, without any door**: a program inside opens a connection to a server outside and keeps it. Whatever comes in, comes back through it. Tunnels of this kind work behind every NAT that lets connections out, as long as they beat its timeout.

**The surprise from inside.** Kirsten's laptop asks for `203.0.113.7:8443`, the address that works from everywhere else. The packet goes to the router and has to turn around, like a hairpin. If the router only replaces the receiver, this happens:

```mermaid
sequenceDiagram
    autonumber
    participant K as Kirsten<br/>10.20.0.9
    participant R as Router<br/>203.0.113.7
    participant P as Printer<br/>10.20.0.20
    K->>R: SYN to 203.0.113.7:8443
    R->>P: SYN, sender still 10.20.0.9
    P->>K: SYN-ACK from 10.20.0.20:443
    Note over K: I never wrote<br/>to 10.20.0.20
    K->>P: RST
```
*Figure 10: The printer answers its neighbor directly, past the router, and the answer carries an address that Kirsten's laptop never asked.*

A router that does it right replaces the sender as well, by its own address. Then the printer answers the router, and the router turns both back. RFC 4787 demands this for UDP under the name hairpinning, with the outside address as the sender. [[8]](#r8) The price: the printer's log says that all visitors from the house were the router. The `nft` rules above don't do it. The other way is a name that leads to 10.20.0.20 inside and to 203.0.113.7 outside. Both are played through in [BY-27](#by-27).

<a id="re-10"></a>
## `RE-10` NAT vs. Firewall
<!-- Reachability |  | What NAT stops by accident, and what it lets through -->
Magda threw the advertisement away because its sender didn't stand in the line, and a card without a box because she didn't know where to put it. Neither is a rule that says "no advertising". RFC 4864 puts it plainly: despite marketing messages, NAT is not a security mechanism. [[16]](#r16)

| Situation | NAT alone | Firewall that remembers connections |
|---|---|---|
| A stranger sends to a port without a line | nobody inside gets it. But the router takes it for itself, and answers if it has a login or a settings page there | refused by a rule for the router itself |
| A stranger guesses a port with a line | it depends: some NATs let everybody in who hits it ([PP-20](#pp-20)) | refused, unless the partner fits |
| A neighbor on the outside cable sends straight to `10.20.0.4` | a Linux router whose `forward` chain lets everything through passes it on: no translation is needed, so none is asked for [[40]](#r40) | refused |
| A program inside calls out to a criminal's server | goes through, and the answers too | goes through too, unless a rule looks at the way out |
| Someone opens a port by UPnP | open for the whole internet | depends on who may write the rules |

- **The neighbor isn't invented.** On Linux, Docker puts its containers behind a NAT. Before version 28 of February 2025, a computer in the same local network could reach ports of a container that nobody had published, if the machine passed packets on and its `forward` chain allowed everything. [[40]](#r40)
- **Most home routers do both**, and that's why the two get confused. The protection comes from the second table in [TR-07](#tr-07), not from the first.
- **With IPv6 there's no NAT in between**, and that isn't a loss of safety: the same rule, "nobody outside begins", stands in the firewall. Look that it does.
- **In a cloud** the counterpart is a [security group](../../../cloud/cloud-networking/security-groups-network-acls/README.md).

<a id="re-11"></a>
## `RE-11` Double NAT & Carrier-Grade NAT
<!-- Reachability |  | A campsite inside a campsite, and what you can no longer do there -->
Lakeside Camping isn't on a street. All its mail goes through a holiday park with 63 campsites, and the park has one address and a reception of its own. Magda's "box 17" is crossed out there and replaced once more.

Many internet providers have too few addresses for their customers. So they do the same: the router at home gets an address such as 100.64.0.23, and a large NAT in the provider's network turns it into a public one. This is called **carrier-grade NAT**, CGN. A second router behind the one from the provider makes a double NAT too, just smaller.

![Two receptions in a row. A laptop 10.20.0.4 port 51000, the home router with 100.64.0.23 port 40017, the provider's NAT with 203.0.113.7 port 9005, then the internet. Each NAT has its own table. A stranger's packet to 203.0.113.7 port 8443 ends at the provider's NAT](./figures/double.svg)
*Figure 11: Two tables, two clocks, and a door that you can only open in the first one.*

- **Calling out works as before.** That's why most people never notice.
- **The shorter clock wins.** If the home router keeps a line for 120 s and the provider for 35 s, it's dead after 35.
- **A port forward at home does nothing**, because the stranger's packet ends one table earlier. You can't write into the provider's book. What's left: ask the provider for a public address of your own, use IPv6, or a connection that begins inside ([RE-09](#re-09)).
- **How to see it**: compare the outside address that your router shows with the one that a "what's my IP" page shows. If they differ, there's another NAT in between. If the router's address lies in 100.64.0.0/10, it's the provider's.

<a id="op-12"></a>
## `OP-12` Ways to Need Less NAT
<!-- Operation | Costs and faults | What NAT costs in a cloud, and four ways around it -->
A reception costs money and can be the place where everything stops. So the first question about a NAT that's too small is whether the traffic has to go through it at all.

In a cloud it shows on the bill. AWS takes $0.045 per GB that passes and $0.045 per hour in Virginia ([Data Transfer Costs](../../../cloud/finops/data-transfer-costs/README.md)). A program that loads 10,000 GB a month through it pays 10,000 × 0.045 + 730 × 0.045 = $450 + $33 = $483, and still pays for the transfer itself.

| Way | Saves | When it doesn't help |
|---|---|---|
| **Keep connections open** and use them again | ports: 1,000 requests a second of 0.2 s each need 1,000 × 0.2 = 200 lines. With a new connection each time, and 120 s of rest after it, they need 1,000 × 120.2 = 120,200 | the port is held for as long as the connection is. And the idle ones need a keepalive |
| **A private way to the cloud's own services**, such as its file store. It's called an endpoint, and the traffic then goes past the NAT | the fee per GB and the ports, for this traffic | only for services that offer it, and some kinds cost per hour and GB themselves |
| **IPv6** | the translation for every partner that has IPv6 too | partners with IPv4 only. For those a translator is needed again ([NAT64](../ipv4-ipv6/README.md)) |
| **A public address for the one machine** that needs so much | the shared table | the machine is now reachable, if no rule says otherwise, and the address costs money |

<a id="op-13"></a>
## `OP-13` NAT Diagnosis
<!-- Operation |  | From what a user reports to the counter that proves it -->
NAT is hard to find because neither side can see it. The client believes that it talks to the server, and the server that it talks to 203.0.113.7. The pattern of the failure tells it apart:

| What people report | Think of | Where it shows |
|---|---|---|
| New connections hang or fail, old ones run on | no free port, or the table is full ([LI-17](#li-17), [LI-18](#li-18)) | AWS: `ErrorPortAllocation` above 0 [[22]](#r22). Linux: `table full, dropping packet` in the kernel's log |
| Only connections to **one** partner fail | ports are counted per partner | connections per target in the table |
| It dies after a pause, always the same length | idle timeout | wait 100, 200, 300 s before the next request. AWS counts it in `IdleTimeoutCount` [[22]](#r22) |
| Text works in a call, voice only in one direction | an address in the payload, so in the text ([PP-22](#pp-22)) | read the packet: is there a 10.x inside? |
| It works from outside and not from inside | hairpin ([RE-09](#re-09)) | try the inside address |
| The partner says "too many requests from you" | a shared address ([LI-19](#li-19)) | compare your address with the one the partner sees |

On a Linux router these four show nearly everything. Linux calls its table **conntrack**, connection tracking. The commands need root, the administrator's rights, and weren't run here, because this page was made on a Mac:

| Command | Shows |
|---|---|
| `conntrack -L -p tcp --dport 80` | every line toward port 80 |
| `conntrack -S` | counters, see below |
| `sysctl net.netfilter.nf_conntrack_count` | lines in use |
| `sysctl net.netfilter.nf_conntrack_max` | lines allowed |

Among the counters, `drop` and `insert_failed` are packets that were thrown away because no line could be written, and `early_drop` are lines that were struck early to make room.

**The proof is a recording on both sides at once**, inside and outside of the NAT. The tool for it is `tcpdump`. It writes down every packet that passes a cable, and [Packet Encapsulation](../../network-models/packet-encapsulation/README.md) shows how to read it. A SYN that arrives inside and doesn't leave outside was dropped here. If it leaves, the NAT is innocent.

What exactly does the machine do in the millisecond in which two laptops come with the same port, and what does it do when no port is left?

# Level 3: Under the hood
Two laptops in slow motion, then the bytes, the table in Linux, the ways in which it runs out, and the trick by which two computers behind two NATs still meet. At the end three real cases.

| Machine or setting | Value | Origin |
|---|---|---|
| NAT in the slow motion | gives out ports in order, from 40017 | set |
| Work per packet in the NAT | 20 µs | set |
| Way | 1 ms from laptop to NAT, 99 ms from NAT to server | set |
| Time the server needs | 0.1 ms | set |
| Linux | 6.18, default settings, more than 4 GiB of memory | set |
| Table in Linux | 262,144 entries at most, 262,144 hash buckets [[20]](#r20)[[21]](#r21) | |
| One entry | 256 bytes ([TCP/IP Model](../../network-models/tcp-ip-model/README.md)) | |

<a id="pt-14"></a>
## `PT-14` Two Laptops, One Port
<!-- Packet & Table | One millisecond | What the NAT does when two connections look the same -->
Ilias and Kirsten come to the counter at the same moment. In Level 1 that was two cards on one day. Here both packets even carry the same port, 51000, and arrive 20 µs apart.

![Animation in ten steps. Both laptops send from port 51000. The NAT writes line 40017 for Ilias and 40018 for Kirsten. The server gets two connections from one address and answers both. The NAT brings each answer to the right laptop, and both confirm it. A stranger's packet to 40019 finds no line. After 350 seconds of silence line 40017 is struck, and a late packet is lost](./figures/slow.svg)
*Figure 12: Watch the lines in the middle. They're the only place in the world where it stands that 40017 is Ilias. Times from `walk.py`.*

```text
$ python3 walk.py
      0.00 ms  laptops   both send                10.20.0.4:51000 -> 198.51.100.80:80
      0.00 ms                                     10.20.0.9:51000 -> 198.51.100.80:80
      1.02 ms  NAT       no line, writes one      203.0.113.7:40017 -> 198.51.100.80:80         1
      1.04 ms  NAT       no line, writes one      203.0.113.7:40018 -> 198.51.100.80:80         2
    100.02 ms  server    hears one address twice  203.0.113.7:40017 -> 198.51.100.80:80
    100.04 ms  server                             203.0.113.7:40018 -> 198.51.100.80:80
    199.14 ms  NAT       finds the line           198.51.100.80:80 -> 10.20.0.4:51000           2
    199.16 ms  NAT       finds the line           198.51.100.80:80 -> 10.20.0.9:51000           2
    200.14 ms  laptops   Ilias has it, sends ACK  10.20.0.4:51000 -> 198.51.100.80:80
    201.16 ms  NAT       ACK, clock back to 0     203.0.113.7:40017 -> 198.51.100.80:80         2
    201.18 ms  NAT       Kirsten's ACK too        203.0.113.7:40018 -> 198.51.100.80:80         2
    300.16 ms  server    Ilias's connection is open
  5,000.00 ms  NAT       no line, thrown away     192.0.2.66:50123 -> 203.0.113.7:40019         2
350,201.16 ms  NAT       350 s of silence, struck 198.51.100.80:80 -> 203.0.113.7:40017         1
```

The last number is the count of lines after the step. By hand: the answer to Ilias is back at the NAT after 1 + 0.02 + 99 + 0.1 + 99 + 0.02 = 199.14 ms.

| # | Time | Place | What happens |
|---:|---:|---|---|
| 1 | 0 ms | laptops | both send a SYN from port 51000 to the same server |
| 2 | 1.02 ms | NAT | no line fits: 40017 is written for Ilias, the sender is replaced |
| 3 | 1.04 ms | NAT | the same port 51000, but another address: 40018 for Kirsten |
| 4 | 100.02 ms | server | two connections from 203.0.113.7, told apart by the port alone |
| 5 | 100.12 ms | server | answers both |
| 6 | 199.14 ms | NAT | 40017 leads to `10.20.0.4:51000`, the receiver is replaced |
| 7 | 199.16 ms | NAT | 40018 leads to `10.20.0.9:51000` |
| 8 | 200.14 ms | laptops | Ilias has the answer and confirms it with an ACK, Kirsten 0.02 ms later. The ACKs pass the NAT at 201.16 and 201.18 ms and set the clocks back to zero. Now both connections are open |
| 9 | 5 s | NAT | a stranger's SYN to 40019: no line, thrown away |
| 10 | 350.2 s | NAT | nothing came for 350 s: Ilias's line is struck, and the server's news finds nobody |

- **One line is left at the end.** It's Kirsten's. Her last packet came 0.02 ms later, and so does her end.
- **The decision is made at the first packet.** All later ones only look up the line. That's why a new rule in a NAT often doesn't change connections that already exist.
- **Until the ACK, a real NAT is less patient.** A line for a half-open connection lives for 60 s in Linux [[6]](#r6) and 30 s in Azure [[12]](#r12). Only the open one gets the long time. The toy has one clock for all.
- **Ports in order are a simplification.** Real NATs pick them at random or keep the laptop's own ([LI-17](#li-17)).
- **If the NAT restarts, the table is gone.** All connections through it end, although client and server are healthy. Two NATs that stand in for each other have to copy every line to the other one.

<a id="pt-15"></a>
## `PT-15` Incremental Checksum Updates
<!-- Packet & Table |  | Which bytes a NAT changes, and why it doesn't have to read the rest -->
Magda crosses out a few words and leaves the card as it is. Of the 96 bytes of this web request, the NAT changes 11:

![Two tables of bytes. Before and behind the NAT the first 52 bytes of the packet. Marked are byte 8, 10 to 15, 20, 21, 36 and 37](./figures/bytes.svg)
*Figure 13: Distance counter, sender's address and port, and the two checksums that cover them. Everything else passes unread. Printed by `wire.py`.*

```text
$ python3 wire.py
before
  00  4500 0060 5b23 4000 4006 aad9 0a14 0004
  16  c633 6450 c738 0050 3a7f 10c5 c1e6 0b53
  32  8018 01f6 e6d1 0000 0101 080a 0a3c 5ed8
  48  7b20 f4a8 4745 5420 2f20 4854 5450 2f31
after
  00  4500 0060 5b23 4000 3f06 79e9 cb00 7107
  16  c633 6450 9c51 0050 3a7f 10c5 c1e6 0b53
  32  8018 01f6 dfc8 0000 0101 080a 0a3c 5ed8
  48  7b20 f4a8 4745 5420 2f20 4854 5450 2f31
96 bytes, 11 of them different
  bytes  8-8   TTL                   40 -> 3f
  bytes 10-11  IP checksum         aad9 -> 79e9
  bytes 12-15  source address  0a140004 -> cb007107
  bytes 20-21  source port         c738 -> 9c51
  bytes 36-37  TCP checksum        e6d1 -> dfc8
```

- **Byte 8** is the TTL, the counter that every router lowers by one.
- **Bytes 12 to 15**: `0a140004` is 10.20.0.4, `cb007107` is 203.0.113.7.
- **Bytes 20 and 21**: `c738` is 51000, `9c51` is 40017.
- **Why TCP's checksum changes too**: TCP also adds up the IP addresses, to notice a packet that was delivered to the wrong machine. NAT does exactly that on purpose, so it must correct the sum. ([Internet Checksum](../../network-models/packet-encapsulation/README.md))

**The correction in one step.** The checksum is a sum of pairs of bytes, with every overflow added in again at the bottom, and all bits flipped at the end. So nobody has to add up the packet again: take the old pairs out, put the new ones in. RFC 1624 gives the formula: `HC' = ~(~HC + ~m + m')`. [[18]](#r18) Here for three pairs, two of the address and one of the port:

```text
$ python3 wire.py patch
~old checksum      ~e6d1 = 192e
- 0a14 + cb00      + f5eb + cb00
- 0004 + 7107      + fffb + 7107
- c738 + 9c51      + 38c7 + 9c51
sum                42033 -> 2037
new checksum       ~2037 = dfc8
```

The program compares the result with a sum over the whole packet, and they're equal. The work is the same for a packet of 96 bytes and for one of 1,500. That's why network chips can do NAT without ever loading the data.

**Two special cases.**

- **UDP may leave the checksum out.** Then the field is 0, and it has to stay 0:

```text
$ python3 wire.py udp
with checksum  bff8 -> b8ef
without        0000 -> 0000
```

- **An error message carries a piece of the packet that caused it.** If a router outside answers "too large", the message contains the header with 203.0.113.7:40017. The NAT has to translate the outer *and* the inner header, or the laptop doesn't recognize its own packet. A NAT or firewall that throws these messages away produces the fault in which small things load and large ones hang ([MTU & Fragmentation](../../network-models/mtu-fragmentation/README.md)).

<a id="pt-16"></a>
## `PT-16` Connection Tracking
<!-- Packet & Table |  | What one line looks like in Linux, and how a packet finds it -->
Magda's book has two ways to look something up: by tent, when a card goes out, and by box, when one comes in. In Linux the book is called **conntrack**, short for connection tracking. The firewall uses it as well, so it's often there without any NAT.

![A row of hash buckets. A packet from inside leads by its hash to one bucket, an answer from outside to another. Both buckets lead to the same entry of 256 bytes with the original direction, the reply direction, the state ESTABLISHED and 431,999 seconds left](./figures/entry.svg)
*Figure 14: One entry, found from two sides. The original direction names 10.20.0.4:51000, the reply direction 203.0.113.7:40017. This difference is the translation.*

The tool `conntrack -L` prints an entry in one line. This one is written by hand after its format, for Ilias's connection:

```text
tcp  6 431999 ESTABLISHED src=10.20.0.4 dst=198.51.100.80 sport=51000 dport=80
                          src=198.51.100.80 dst=203.0.113.7 sport=80 dport=40017 [ASSURED]
```

| Part | Means |
|---|---|
| `tcp 6` | the protocol, by name and number |
| `431999` | seconds until the line is struck. Each packet sets it back to 432,000 |
| `ESTABLISHED` | the state. With `SYN_SENT` it would be 120 s, with `TIME_WAIT`, after closing, 120 s [[6]](#r6) |
| first four values | the packet as it comes from inside |
| last four values | the answer as it's expected from outside |
| `[ASSURED]` | packets went both ways, so this line isn't struck first when space is short. Before an answer it says `[UNREPLIED]` |

- **The search**: a hash function (it turns the addresses, ports and the protocol into a number) picks one of 262,144 buckets. Each entry hangs in two of them, so in a full table two entries hang in a bucket on average. [[21]](#r21)
- **Memory**: 262,144 × 256 bytes = 64 MiB. That's little for a server and a lot for a small router, so those set a lower limit.

![An opened home router. On the board stand capacitors, a chip under a black heat sink and a flat black memory chip. In front one yellow socket with the word WAN, beside it four white ones with the word LAN](./figures/router-inside.jpg)
*Figure 15: A reception from inside. The yellow socket is the way out, the four white ones lead to the tents. The book lies in the memory, for as long as there's power. Photo: Mk2010, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Wireless_router,_internal_components_%28LevelOne_WBR-6002%29.jpg). Scaled down.*

**The entry is written late.** It's prepared when the packet comes in and only hung into the table when it goes out. In between, another processor core may do the same, and that goes wrong in two ways. **Two packets of one conversation** both find nothing, and the second is thrown away: that's the five seconds that names took in many Kubernetes clusters, told in [UDP](../../udp-quic/udp/README.md). Or **two different connections** pick the same free port at the same time, and the second is dropped: that's how XING lost connections, told in [Three-Way Handshake](../../tcp/three-way-handshake/README.md). `conntrack -S` counts both as `insert_failed`. A random port for each connection (`fully-random`) makes the second kind rare. It costs something, see [PP-20](#pp-20).

<a id="li-17"></a>
## `LI-17` Port Exhaustion
<!-- Limits | Out of boxes | How many connections one address carries, and why it fails before the pool is empty -->
Magda has 40 boxes. A NAT has 64,512 per address, and that sounds like a lot. Three things make it less.

![A room with walls full of small numbered brass mailboxes from floor to ceiling, under a glass roof](./figures/po-boxes.jpg)
*Figure 16: The old post office in Chico, California. A wall of boxes has as many as it has, however short the letters are. Photo: Frank Schulenburg, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:PO_boxes_at_the_historic_Chico_Post_Office_%282024%29-L1005460.jpg). Scaled down.*

**First: it counts per partner.** The table compares all four numbers. So port 40017 may lead to Ilias toward one server and at the same time to Kirsten toward another. The limit applies to **one** destination address and port. If a thousand partners are used evenly, nobody ever notices it. If everything goes to one payment service or one name server, it arrives early. AWS allows 55,000 connections at the same time per address and destination, and up to 8 addresses per gateway, of which 2 are allowed without asking. [[4]](#r4) A newer kind that spans all zones takes up to 32 per zone. [[38]](#r38)

**Second: a port rests.** As in Magda's August, it isn't the letters that count but the time a line lives: new connections per second = ports ÷ seconds per line. The arithmetic and its waves are the same as for the ports of a single computer, and [Sockets & Ports](../../tcp/sockets-ports/README.md) has them.

**Third: reserved isn't used.** This one is new, and it catches people in clouds. Google's NAT doesn't share one pool between all machines. By default it gives every machine a fixed 64 ports. [[11]](#r11) Take 1,000 machines, of which 10 are busy and open 5 new connections a second to one payment service. Each takes 0.3 s and then rests for 120 s (all **set**, the 120 s is Google's default for older gateways):

```text
$ python3 fleet.py
a busy machine needs 5 x 120.3 = 602 ports, a quiet one 10
all together 15,915 of 64,512
reserved each   addresses needed   busy: refused   ports in use, of all reserved
           64                  1            89 %            16.5 %
          128                  2            79 %             8.7 %
          256                  4            57 %             4.9 %
          512                  8            15 %             2.9 %
        1,024                 16             0 %             1.6 %
64 ports, rest 120 s: 64 / 120.3 = 0.53 new connections a second, 89 % refused
64 ports, rest 150 s: 64 / 150.3 = 0.43 new connections a second, 91 % refused
64 ports, rest  30 s: 64 / 30.3 = 2.11 new connections a second, 58 % refused
64 ports, rest  60 s: 64 / 60.3 = 1.06 new connections a second, 79 % refused
```

All of them together need a quarter of one address. Still nine of ten connections of the busy machines fail, while the ports lie unused with the quiet ones. By hand: 64 ÷ 601.5 = 11 % get through. With the shorter rest of 30 s, which gateways have if they were made after September 30, 2026, 2.1 of 5 get through at best, and 58 % are refused. Google adds that it may take up to 30 s longer until a port is used again [[10]](#r10), and then it's 1.1 of 5. The table shows the price of the simple cure too: 1,024 ports for everybody cost 16 addresses instead of one. The better cure is an allocation that grows with the need, and Google offers one ("dynamic port allocation"). [[11]](#r11) Its limit: it doubles only when a machine is short of ports, so a sudden burst can still run ahead of it.

**What the client sees** is usually nothing at all. The SYN is dropped, and TCP tries again: Linux since version 6.5 after 1, 2, 3 seconds, before that after 1, 3, 7 ([Three-Way Handshake](../../tcp/three-way-handshake/README.md)). A program with a time limit of 5 s reports "timeout", and everybody looks at the server.

**How Linux looks for a port.** It prefers to keep the one that the laptop chose: Ilias would leave with 51000. Only if that's taken toward this partner does it search, 128 neighbors from a random place, then 64, 32, 16 and 8 from new places. After these 248 tries it gives up, although there may be free ports, because a search over all of them would block the processor. [[19]](#r19)

```text
$ python3 ports.py
taken   free ports   tries on average   gives up: simulated   formula
   50 %    32,256             2.0                  0.0 %        0.0 %
   90 %     6,451            10.0                  0.0 %        0.0 %
   95 %     3,226            19.4                  0.0 %        0.0 %
   98 %     1,290            50.1                  0.7 %        0.7 %
   99 %       645            91.0                  8.0 %        8.3 %
 99.5 %       323           142.6                 28.9 %       28.8 %
 99.9 %        65           219.8                 78.0 %       77.9 %
```

So a pool isn't full at 100 %. At 99 % taken, 645 ports are free, and 8 of 100 new connections fail anyway: 0.99^248 = 8.3 %. (The model scatters the taken ports at random. It leaves out that Linux may take over a line in `TIME_WAIT` in its last tries.) Set the alarm at 80 %, not at 95.

| Cure | Helps against | When it isn't enough |
|---|---|---|
| Use connections again | all three | if every request goes to a new partner |
| More outside addresses | too many to one partner | if the partner only lets known addresses in: each new one has to be announced first, as in [RC-23](#rc-23) |
| Allocation by need, or more ports per machine | reserved, not used | if the pool as a whole is short |
| A shorter rest after closing | short connections | a late packet of the old connection can hit a new one |

<a id="li-18"></a>
## `LI-18` Full Connection Table
<!-- Limits |  | When Linux throws new connections away, and what fills the table -->
The second shelf that can be full is the book itself. It has 262,144 lines for **all** partners together. When it's full, the kernel's log says `nf_conntrack: table full, dropping packet`. [[20]](#r20) New connections fail and old ones run on, exactly as with ports. The difference: here it doesn't matter where they go, and it hits connections that aren't translated at all.

| What fills it | How fast (**calc**) | What helps |
|---|---|---|
| Many short TCP connections, each line rests 120 s after closing | 262,144 ÷ 120 = 2,185 new ones a second | a shorter `nf_conntrack_tcp_timeout_time_wait`, connections that are used again |
| Clients that vanish without closing: their line stays for 5 days | 262,144 ÷ 432,000 = 0.6 a second are enough | a shorter time for established connections, for example 2 h 4 min as in the standard |
| DNS, each question with a new port, 30 s | 262,144 ÷ 30 = 8,738 a second | a name cache on the machine, or no tracking for this traffic (`notrack`) |
| A flood of SYNs that nobody answers | 262,144 ÷ 120 = 2,185 a second | SYN lines are the first to be struck, see below |

**What Linux does before it gives up.** It looks into 8 neighboring buckets for a line that isn't `[ASSURED]` and strikes it. If there's none, the packet is dropped. From then on its cleaner also strikes lines that are just being closed, as long as the table is more than 95 % full. [[20]](#r20) So the first row of the table is where trouble begins, and not a hard wall. The second row is one: open, assured lines are never struck early, and nobody sees that their clients are gone.

- **Raising the limit is cheap**: 1,048,576 lines are 256 MiB. Raise the number of buckets with it, or the chains get longer.
- **In containers** each network namespace has its own count, and the log names it.
- **In a cloud** the host has a second table that you can't see. Its limit depends on the size of the machine, and it drops packets while `conntrack -L` in the machine looks harmless ([Security Groups & Network ACLs](../../../cloud/cloud-networking/security-groups-network-acls/README.md)).

<a id="li-19"></a>
## `LI-19` Port Blocks & Shared Reputation
<!-- Limits |  | How a provider divides an address, and who's punished when one customer misbehaves -->
The holiday park with 63 campsites has one address. It can't let one of them take all boxes. So each gets a fixed row of them, a **port block**.

```text
64,512 ports / 1,024 per customer = 63 customers per address
64,512 ports /   512 per customer = 126
```

- **Real sizes**: a study of 2016 found blocks from under 1,024 up to 16,384 ports, and in some networks as few as 512. [[13]](#r13) The standard demands that a provider can limit the ports per customer. [[36]](#r36)
- **Is 1,024 enough?** The limit is per partner again if the NAT works that way, but many carriers count all lines of a customer. A family with some televisions, telephones and a file-sharing program reaches it.
- **Blocks save logs.** If the police ask who was behind 203.0.113.7:9005 at 8:14 p.m., the provider has to know. Say 1 million customers make 5,000 connections a day and each line of the log takes 100 bytes: 500 GB a day. If a customer gets one block a day, two lines are enough, given and taken back: 200 MB (**calc** from **set** values).
- **The server has to help.** An address and a time no longer name anybody. RFC 6302 recommends that servers also log the source port and an exact time. [[37]](#r37)

**Shared address, shared reputation.** Whoever blocks an address blocks everybody behind it. Cloudflare compared such addresses with others in October 2025. The mean share of robots was lower, 7 % against 13.1 %, and still they were slowed down by rate limits **three times more often**. [[35]](#r35) If your service limits requests per address, that hits whole mobile networks. Count by account or session where there is one, and set the limit per address for a hundred people, not for one.

<a id="pp-20"></a>
## `PP-20` Mapping & Filtering Behavior
<!-- Peer to Peer | Meeting | Two questions that decide whether two people behind NATs can meet -->
Two receptions can both be called correct and still work differently. RFC 4787 asks two questions about a NAT. [[8]](#r8)

**1. Which port does Ilias get toward a second partner?**

![Two drawings. On the left the NAT uses port 40017 toward Rosa and toward Malin, so a packet from Malin to 40017 fits. On the right it uses 40017 toward Rosa and 40018 toward Malin, so her packet to 40017 doesn't fit](./figures/mapping.svg)
*Figure 17: What Rosa tells Malin is only useful if the NAT keeps the port.*

**2. Who may answer to this port?**

| Behavior | 1. Mapping: the port stays the same | 2. Filtering: who gets in |
|---|---|---|
| Endpoint-independent | toward everybody | everybody who hits the port |
| Address-dependent | toward the same address | whoever has the address of a partner |
| Address and port-dependent | toward the same address and port | only the exact partner |

The two are independent of each other. The standards for UDP and for TCP both **demand** the first mapping, because without it programs can't find each other and need a relay. For the filter they recommend the first row if openness matters most, and the second if strictness does. [[8]](#r8)[[9]](#r9) The mapping doesn't make a NAT safer. Only the filter does.

- **Old names** are still in use: "full cone" is the first row in both columns, "port restricted cone" is the first mapping with the last filter, "symmetric" is the last row in both. A game console that reports "strict" or "type 3" often means this one.
- **Linux** filters like the last row, because it compares all four numbers. Its mapping looks like the first one: if a laptop's port is already translated for another partner, it takes the same translation again, as long as that gives four numbers that nobody else has. [[19]](#r19) If somebody has, it takes another port, and what Rosa saw isn't true any more. With the option `fully-random` that's always so.
- **Azure** uses the same port for different partners if it needs to [[12]](#r12), and Google offers the first mapping as a setting, only with fixed ports per machine. [[11]](#r11)
- **Carriers** are often stricter than home routers. The study of 2016 found many that map symmetrically. [[13]](#r13)

<a id="pp-21"></a>
## `PP-21` UDP Hole Punching
<!-- Peer to Peer |  | How two computers behind two NATs talk without anybody in between -->
Two closed doors, and both can only be opened from inside. So both sides open at the same time. That's all of it. Ilias's lost first card is called a **hole**: it's a line in his own table that lets Malin in.

1. Ilias and Malin both send a UDP packet to a server that both can reach. It sees `203.0.113.7:40017` and `192.0.2.77:40005`. Asking for one's own outside address has a protocol of its own, STUN.
2. The server tells each one the address of the other.
3. Both send to that address **from the same socket**, so that the port stays the same. The first packet of one of them is lost at the other NAT. It has already opened the line at home.
4. The next one arrives. From here on the server isn't needed.
5. Both send something every 15 to 25 s, because many UDP lines die after 30 s ([TR-08](#tr-08)).

The table shows when it works. "Keeps" means the mapping stays the same for all partners, and "new port" means it changes:

| Ilias's NAT | Malin's NAT | Does it work? |
|---|---|---|
| keeps | keeps | yes, with any filter |
| new port | keeps, filter looks at the address or at nothing | yes: Malin's NAT lets his new port in, and she answers to what she sees |
| new port | keeps, filter looks at address and port | only by guessing |
| new port | new port | practically no: both would have to guess at the same time |

**Guessing works better than it sounds.** Malin knows Ilias's address but not the port. If he opens 256 ports toward her at once, each of her guesses has 256 chances in 64,512. It's the birthday paradox: one doesn't look for *this* port but for any hit.

![Graph. With 256 open ports the chance of a hit rises to 50 percent after 174 guesses and 98 percent after 1,024. With one open port it stays near zero up to 2,048 guesses](./figures/birthday.svg)
*Figure 18: 256 open ports turn minutes into seconds. Computed by `holes.py`.*

```text
$ python3 holes.py
guesses   at 100/s   computed   simulated
     10      0.1 s      3.9 %       4.2 %
    100      1.0 s     32.8 %      32.2 %
    174      1.7 s     50.0 %      50.0 %
    256      2.6 s     63.9 %      65.2 %
    512      5.1 s     87.0 %      86.5 %
  1,024     10.2 s     98.3 %      98.2 %
  2,048     20.5 s    100.0 %     100.0 %
with one open port half of the searches need 32,256 guesses = 5.4 minutes
```

By hand for 174 guesses, roughly: (1 - 256/64,512)^174 = 0.50, so a hit in half of all cases. Tailscale, whose product connects computers this way, prints the same 50, 64 and 98 % for 174, 256 and 1,024 guesses. [[34]](#r34) To the network it looks like an attack, because it is a port scan. And it takes 256 lines in a table that may allow a customer only 1,024.

**How often does it work?** In 2005 82 % of the tested NATs allowed it for UDP and 64 % for TCP. [[32]](#r32) That counts models of devices. A measurement of 2025 counts attempts between real computers, 4.4 million of them in more than 85,000 networks: 70 % succeeded, give or take 7.1, with TCP as often as with QUIC, which runs over UDP. [[33]](#r33) So nearly a third needs another way: a server that passes everything on, a **relay**. A product that has to work for everybody can't do without one. How calls and browsers find the best way by themselves (ICE, TURN) is in [NAT Traversal](../../udp-quic/nat-traversal/README.md).

**With IPv6** there's no port to guess, but the firewall at home still says "nobody from outside begins". The same trick opens it, and nobody has to guess.

<a id="pp-22"></a>
## `PP-22` Application Layer Gateways
<!-- Peer to Peer |  | What happens to an address in the text, and why the helper is a risk -->
"Send the photos to tent 4!" A NAT changes the header and not the text. Some old protocols write addresses into the text. FTP, which carries files, is the best known: the client says at which address and port it waits for the data, as six numbers, four for the address and two for the port. [[30]](#r30)

So a helper was built into many NATs, an **application layer gateway**, ALG. It reads along, replaces the address in the text, and opens the port:

```text
$ python3 wire.py ftp
the client writes  PORT 10,20,0,4,199,57      23 bytes
the helper makes   PORT 203,0,113,7,156,83    25 bytes
all later sequence numbers move by 2
```

199 × 256 + 57 = 51001 is the port inside, 156 × 256 + 83 = 40019 the one outside.

- **Two bytes more, and everything moves.** TCP counts bytes. The server has now received two more than the client has sent. So from here on the NAT has to add 2 to every sequence number in one direction and take 2 off every confirmation in the other, until the connection ends. RFC 3022 describes a table of its own for that. [[3]](#r3)
- **It only works if the helper can read the text.** With encryption it can't. That's one reason why modern protocols don't write addresses into the text, or ask from outside first, like Ilias with Rosa.
- **It believes what it reads.** Whoever can get the right words into a packet can open a port. That isn't theory: [RC-25](#rc-25).
- **Telephony (SIP)** has the same problem. OnSIP, a provider of internet telephony, writes that the helpers of many routers are faulty and break SIP. It advises to switch the helper off unless you know that yours works. [[42]](#r42) In Linux, helpers haven't attached themselves to connections by default for years. A rule has to ask for it. [[31]](#r31)

<a id="rc-23"></a>
## `RC-23` GitLab: 917,504 Ports (2021, 2022)
<!-- Real Cases | Memory that failed | A shelf that was full although nobody could say of what -->
**What people saw.** On January 28, 2021 a new version of GitLab.com couldn't be installed in production. Kubernetes, the system that starts its programs, tried to download the images and failed, again and again. The report says that image downloads were blocked "intermittently". It took 60 minutes to detect it, and the state was degraded for 210. [[23]](#r23)

**What happened inside.** The machines of the cluster had private addresses only. Everything they wanted from outside went through Google's Cloud NAT, with 14 fixed addresses. The addresses were fixed on purpose: customers let exactly these through their own firewalls. All ports of the 14 were occupied, says the report. It doesn't say whether they were in use or only reserved. It counts 14 × 65,536 = 917,504. Google's manual counts 64,512 per address [[11]](#r11), so 903,168 (**calc**), and GitLab's later handbook for this alarm does too. [[39]](#r39)

**The cause.** The deployment was only the trigger, the report says. Nobody was watching how many ports were left. Two addresses were added, 16 × 65,536 = 1,048,576.

**It came back.** On March 15 the deployment failed at 14:41 with the same symptom. More addresses would have had to be announced to customers first, so that their firewalls would let them in. Instead the clusters were deployed one after the other, and at 19:24 that was in place. [[24]](#r24) A year later, on March 28, 2022, the gateway briefly reached 95 %, by a meter that the same report wants to correct, because it misjudged how much there was in all. That report also names the mechanism: when the cluster grows at the peak of the day, each new machine **reserves** ports, whether it uses them or not. No customer was affected, and it's filed as a near miss. More capacity was planned, not yet built. [[25]](#r25)

![Three pictures of the same shelf. January 2021: all ports occupied, two addresses added. March 2021: all occupied again, the clusters are deployed one after the other. March 2022: 95 percent, a near miss](./figures/gitlab.svg)
*Figure 19: 40 squares are all ports of the gateway. "Occupied" may mean used or only reserved, and no report says how many were in use.*

Two things in the reports don't fit. In the first timeline the discovery stands at 14:30, although the symptom was noticed at 15:23, so the times can't all be right. And the second report again says 14 addresses, although two had been added in January.

**The lesson.** Nobody at the reception had counted the free boxes. And since 2022 it's written down that each new tent got a row of them when it was pitched, before its first letter. So watch what's reserved as well as what's used. And remember: where customers have a list of your addresses, you can't add one quickly. ([LI-17](#li-17))

<a id="rc-24"></a>
## `RC-24` GitLab: Ten Minutes of Silence (2019)
<!-- Real Cases |  | Why the output of a test vanished whenever the test was quiet for long -->
This one isn't a NAT. What forgot was the firewall of a cloud, which keeps the same kind of book with the same kind of clock.

**What people saw.** On October 23, 2019 a programmer at GitLab noticed failed checks without any output. "Is there something wrong with this job?" On their own laptop the same check printed plainly what was wrong. [[26]](#r26)

**What happened inside.** The check runs in a container on a machine that's rented for it. A program called the runner, on another machine, holds a TCP connection to it and collects the output. This check thinks for a long time without printing a word. After ten minutes without a packet the firewall of Google's cloud forgets a connection, and what comes afterwards is treated like a stranger's packet. So the output was sent, and it never reached the runner.

![Two time lines. Without keepalive the network remembers the connection for 10 minutes, and what the job prints in minute 12 is thrown away. With a packet every 15 seconds it remembers it, and the output arrives](./figures/silence.svg)
*Figure 20: Rosa's card of day 22. Minute 12 is an example, the 10 minutes and the 15 seconds are from the report.*

**The cause** lay one step further. The library that talks to the container service was meant to send a keepalive every 30 seconds. If the connection was encrypted, it skipped that step. Nobody had noticed, because it needed three things at the same time: an old compiler, a remote machine, and ten minutes of silence.

**What was changed.** The runner was built with a newer version of the language Go, 1.12.13. Since version 1.12, Go sends a keepalive every 15 seconds by itself. The author calls it a workaround, because the fault in the library was still there.

**The lesson.** Ilias had asked for a weekly card, and the person who was to write it had it only on the list for unsealed letters. Don't believe in a keepalive because it stands in the code. Look for it in a recording: leave a connection quiet and see whether something travels. ([TR-08](#tr-08))

<a id="rc-25"></a>
## `RC-25` NAT Slipstreaming (2020)
<!-- Real Cases |  | How a web page made a router open a port to the inside -->
**What people saw.** Nothing. On October 31, 2020 the security researcher Samy Kamkar published a method. Whoever opened a prepared web page could have a port of their computer opened to the whole internet, by their own router. [[27]](#r27) It was a demonstration. The two texts used here tell of no real victims.

**What happened inside.** Remember the helper of [PP-22](#pp-22), which reads along and believes what it reads. The page makes the browser send a very long form to the attacker's server, on port 5060, the port of internet telephony. The attacker has measured before how much fits into one packet, and fills the form up exactly to the border. So the last part travels in a packet of its own, and this packet begins with the words of a telephone that registers itself.

![A long web form whose last part begins exactly at the border of a packet. The first packet is an ordinary web request. The second begins with REGISTER sip and looks like a packet from a telephone. The helper in the NAT opens the port that it names](./figures/slip.svg)
*Figure 21: The browser sent one form. The helper sees two packets, and the second one looks like a telephone.*

The text names the private address of the victim and a port that the attacker chose. The helper opens it, and it's a hole in the NAT.

**It got worse.** On January 26, 2021 Kamkar and two researchers of the company Armis published a second version. It used the helper for H.323, an older telephone protocol that knows call forwarding. There the text may name a third device. So the hole could lead to **any** device in the network, a printer or a camera, and not only to the one with the browser. [[28]](#r28)

**The cause** is a helper that judges single packets, without knowing which conversation they belong to.

**What was changed.** The browsers moved first, because they can be updated. After the first version they blocked port 5060. The second one got around that, and Chrome 87.0.4280.141, Firefox 85 and Safari 14.0.3 closed it. [[28]](#r28) To this day Chromium's list of refused ports has 5060, 5061, 1719 and 1720 in it, all of internet telephony. [[29]](#r29)

**The lesson.** Magda opened a card, read "I'm the telephone company, please leave the side door open", and did it. Switch off the helpers that you don't need. And don't count a NAT as protection: here an ordinary browser inside was enough to open it. ([RE-10](#re-10))

# Build your own
You build Magda: first the book, then its clocks and its limit, then a door for strangers and a hole between two campsites. At the end the same class works between real sockets. Python 3.9 or later, nothing to install. Save each program in one folder, under the name that stands in its second line (`step1.py`, `step2.py` and so on), because each step uses the ones before it.

<a id="by-26"></a>
## `BY-26` The Book
<!-- Build Your Own | Five small steps | A table that translates, then one that forgets and fills up -->
**Step 1: two dictionaries.** One for the way out, one for the way back. That's a NAT.

```python
# Step 1: the book. Two laptops use the same port and leave with different ones.
# Run: python3 step1.py
from collections import namedtuple

Packet = namedtuple("Packet", "source target text")             # source and target are (address, port)
ILIAS, KIRSTEN = ("10.20.0.4", 51000), ("10.20.0.9", 51000)
ROSA = ("198.51.100.80", 80)
CAMP = "203.0.113.7"


class Nat:
    def __init__(self, outside, first=40017):
        self.outside, self.next = outside, first
        self.port_of, self.inside_of = {}, {}

    def out(self, packet):
        if packet.source not in self.port_of:                   # a new line in the book
            self.port_of[packet.source] = self.next
            self.inside_of[self.next] = packet.source
            self.next += 1
        return packet._replace(source=(self.outside, self.port_of[packet.source]))

    def back(self, packet):
        inside = self.inside_of.get(packet.target[1])
        return packet._replace(target=inside) if inside else None


def show(label, packet):
    if packet is None:
        return print(f"{label:20} thrown away")
    ends = [f"{address}:{port}" for address, port in packet[:2]]
    print(f"{label:20} {ends[0]:>19} -> {ends[1]:19} {packet.text}")


if __name__ == "__main__":
    nat = Nat(CAMP)
    for who, name in (ILIAS, "Ilias"), (KIRSTEN, "Kirsten"):
        card = Packet(who, ROSA, f"hello from {who[0]}")
        show(name + " sends", card)
        sent = nat.out(card)
        show("  behind the NAT", sent)
        answer = Packet(sent.target, sent.source, "hello " + name)
        show("  Rosa answers", answer)
        show("  behind the NAT", nat.back(answer))
    show("to a free port", nat.back(Packet(ROSA, (CAMP, 40019), "anybody there?")))
```

```text
$ python3 step1.py
Ilias sends              10.20.0.4:51000 -> 198.51.100.80:80    hello from 10.20.0.4
  behind the NAT       203.0.113.7:40017 -> 198.51.100.80:80    hello from 10.20.0.4
  Rosa answers          198.51.100.80:80 -> 203.0.113.7:40017   hello Ilias
  behind the NAT        198.51.100.80:80 -> 10.20.0.4:51000     hello Ilias
Kirsten sends            10.20.0.9:51000 -> 198.51.100.80:80    hello from 10.20.0.9
  behind the NAT       203.0.113.7:40018 -> 198.51.100.80:80    hello from 10.20.0.9
  Rosa answers          198.51.100.80:80 -> 203.0.113.7:40018   hello Kirsten
  behind the NAT        198.51.100.80:80 -> 10.20.0.9:51000     hello Kirsten
to a free port       thrown away
```

Look at the text of the first card. It still says 10.20.0.4, also behind the NAT and at Rosa's. That's the address in the text from [PP-22](#pp-22), and this NAT doesn't see it.

**Step 2: clocks, a limit and a filter.** Each line now knows its partners and its last packet. `per_partner` switches to the strict kind that takes a new port for each partner.

```python
# Step 2: a line ends after silence, the ports run out, and only partners get in.
# Run: python3 step2.py
from collections import deque
from step1 import CAMP, ILIAS, KIRSTEN, ROSA, Packet, show


class Line:
    def __init__(self, inside, port):
        self.inside, self.port, self.partners, self.last = inside, port, set(), 0


class Nat:
    def __init__(self, outside, ports=range(40001, 40041), idle=350, per_partner=False):
        self.outside, self.idle, self.per_partner = outside, idle, per_partner
        self.free, self.lines, self.by_port = deque(ports), {}, {}

    def tidy(self, now):
        for key, line in list(self.lines.items()):
            if now - line.last >= self.idle:                    # silent for too long: strike the line
                del self.lines[key], self.by_port[line.port]
                self.free.append(line.port)                     # and nobody is told

    def out(self, packet, now=0):
        self.tidy(now)
        key = (packet.source, packet.target) if self.per_partner else packet.source
        if key not in self.lines:
            if not self.free:
                return None                                     # no port left
            line = Line(packet.source, self.free.popleft())
            self.lines[key] = self.by_port[line.port] = line
        line = self.lines[key]
        line.last = now
        line.partners.add(packet.target)
        return packet._replace(source=(self.outside, line.port))

    def back(self, packet, now=0):
        self.tidy(now)
        line = self.by_port.get(packet.target[1])
        if line is None or packet.source not in line.partners:
            return None                                         # no line, or nobody we wrote to
        line.last = now
        return packet._replace(target=line.inside)


if __name__ == "__main__":
    nat = Nat(CAMP, ports=[40017])                              # one single port
    nat.out(Packet(ILIAS, ROSA, "hello"), now=0)
    to_ilias = Packet(ROSA, (CAMP, 40017), "for Ilias")
    show("0.2 s, Rosa", nat.back(to_ilias, now=0.2))
    show("1 s, a stranger", nat.back(Packet(("192.0.2.66", 80), (CAMP, 40017), "let me in"), now=1))
    show("2 s, Kirsten", nat.out(Packet(KIRSTEN, ROSA, "hello"), now=2))
    show("350.1 s, Rosa", nat.back(to_ilias, now=350.1))
    show("700.1 s, Rosa", nat.back(to_ilias, now=700.1))
    nat.out(Packet(KIRSTEN, ROSA, "hello"), now=701)
    show("701.2 s, Rosa", nat.back(to_ilias, now=701.2))

    nat = Nat(CAMP)                                             # 40 ports
    tents = [Packet((f"10.20.0.{n}", 51000), ROSA, "hello") for n in range(1, 81)]
    print("80 tents write,", sum(nat.out(card) is not None for card in tents), "cards leave")
```

```text
$ python3 step2.py
0.2 s, Rosa             198.51.100.80:80 -> 10.20.0.4:51000     for Ilias
1 s, a stranger      thrown away
2 s, Kirsten         thrown away
350.1 s, Rosa           198.51.100.80:80 -> 10.20.0.4:51000     for Ilias
700.1 s, Rosa        thrown away
701.2 s, Rosa           198.51.100.80:80 -> 10.20.0.9:51000     for Ilias
80 tents write, 40 cards leave
```

What happened, line by line, with a NAT that has a single port:

- **1 s**: the stranger hits the right port and stays out, because Ilias never wrote to them.
- **2 s**: Kirsten doesn't get a line. Nobody tells her why.
- **350.1 s**: Rosa's packet still gets through. The last one was at 0.2 s, that's 349.9 s ago.
- **700.1 s**: exactly 350 s of silence, the line is struck.
- **701.2 s**: Kirsten has got the port, and she has written to Rosa too. Now Rosa's packet **for Ilias** arrives **at Kirsten's**. That's the wrong tent from Level 1. TCP numbers its bytes, would notice that these numbers don't fit, and refuse it. A program on UDP has to notice it by itself, with a number in its messages that can't be guessed.

And with 40 ports, half of the 80 cards leave.

<a id="by-27"></a>
## `BY-27` A Door, a Hole, Real Sockets
<!-- Build Your Own |  | A port forward, a hairpin, two NATs that let each other in, and real packets -->
**Step 3: the port forward.** `Router` takes over everything from step 2 and adds lines that never end. A packet from inside to the outside address makes the hairpin: out and straight back in.

```python
# Step 3: a port forward, and the same door used from inside.
# Run: python3 step3.py, or python3 step3.py half
import sys
from step1 import CAMP, ILIAS, Packet, show
from step2 import Nat

PRINTER, DOOR = ("10.20.0.20", 443), 8443
STRANGER = ("192.0.2.66", 50123)


class Router(Nat):
    def __init__(self, outside, forwards, **more):
        super().__init__(outside, **more)
        self.forwards = forwards                                # {outside port: (address, port) inside}
        self.doors = {inside: port for port, inside in forwards.items()}

    def out(self, packet, now=0):
        if packet.target[0] == self.outside:                    # it leaves and comes straight back
            return self.back(self.translate(packet, now), now)
        return self.translate(packet, now)

    def translate(self, packet, now):
        if packet.source in self.doors:                         # the printer answers through its door
            return packet._replace(source=(self.outside, self.doors[packet.source]))
        return super().out(packet, now)

    def back(self, packet, now=0):
        if packet and packet.target[1] in self.forwards:        # this line is never struck, for anybody
            return packet._replace(target=self.forwards[packet.target[1]])
        return packet and super().back(packet, now)


if __name__ == "__main__":
    nat = Router(CAMP, {DOOR: PRINTER})
    who = ILIAS if "half" in sys.argv else STRANGER
    ask = Packet(who, (CAMP, DOOR), "print this")
    if "half" in sys.argv:                                      # only the target is translated
        got = nat.back(ask)
        show("at the printer", got)
        show("back at Ilias", Packet(got.target, got.source, "done"))
        print("Ilias asked", f"{CAMP}:{DOOR}", "and hears from somebody else: refused")
    else:
        got = nat.back(ask)
        show("from outside", got)
        show("  answer", nat.out(Packet(got.target, got.source, "done")))
        got = nat.out(ask._replace(source=ILIAS))
        show("from inside", got)
        show("  answer", nat.out(Packet(got.target, got.source, "done")))
```

```text
$ python3 step3.py
from outside            192.0.2.66:50123 -> 10.20.0.20:443      print this
  answer                203.0.113.7:8443 -> 192.0.2.66:50123    done
from inside            203.0.113.7:40001 -> 10.20.0.20:443      print this
  answer                203.0.113.7:8443 -> 10.20.0.4:51000     done
```

In the third line the printer sees 203.0.113.7:40001 and not Ilias. That's the price of the hairpin. If only the receiver is replaced, it goes wrong as in Figure 10:

```text
$ python3 step3.py half
at the printer           10.20.0.4:51000 -> 10.20.0.20:443      print this
back at Ilias             10.20.0.20:443 -> 10.20.0.4:51000     done
Ilias asked 203.0.113.7:8443 and hears from somebody else: refused
```

**Step 4: two campsites.** Malin has the same private address as Ilias, and it doesn't matter.

```python
# Step 4: two computers behind two NATs. Rosa introduces them.
# Run: python3 step4.py, or python3 step4.py strict
import sys
from step1 import CAMP, ILIAS, ROSA, Packet, show
from step2 import Nat

MALIN = ("10.20.0.4", 51000)                                     # also tent 4, in another campsite
PINES = "192.0.2.77"


def introduce(lake, pines):
    """Both write to Rosa. She sees where the cards come from, and tells the other one."""
    return (lake.out(Packet(ILIAS, ROSA, "it's Ilias")).source,
            pines.out(Packet(MALIN, ROSA, "it's Malin")).source)


def punch(lake, pines, rounds=2):
    ilias_at, malin_at = introduce(lake, pines)
    print("Rosa sees Ilias at", "%s:%s" % ilias_at, "and Malin at", "%s:%s" % malin_at)
    arrived = 0
    for n in range(1, rounds + 1):
        for name, near, far, inside, to in (("Ilias", lake, pines, ILIAS, malin_at), ("Malin", pines, lake, MALIN, ilias_at)):
            sent = near.out(Packet(inside, to, f"{name}, card {n}"))
            got = far.back(sent)
            show(f"{name}, card {n}", got)
            arrived += got is not None
    return arrived


if __name__ == "__main__":
    strict = "strict" in sys.argv                               # a new port for every partner
    lake = Nat(CAMP, range(40017, 40041), per_partner=strict)
    pines = Nat(PINES, range(40005, 40041), per_partner=strict)
    print(punch(lake, pines), "of 4 cards arrive")
```

```text
$ python3 step4.py
Rosa sees Ilias at 203.0.113.7:40017 and Malin at 192.0.2.77:40005
Ilias, card 1        thrown away
Malin, card 1           192.0.2.77:40005 -> 10.20.0.4:51000     Malin, card 1
Ilias, card 2          203.0.113.7:40017 -> 10.20.0.4:51000     Ilias, card 2
Malin, card 2           192.0.2.77:40005 -> 10.20.0.4:51000     Malin, card 2
3 of 4 cards arrive
```

The first card is lost, and all others arrive. Now both NATs of the strict kind:

```text
$ python3 step4.py strict
Rosa sees Ilias at 203.0.113.7:40017 and Malin at 192.0.2.77:40005
Ilias, card 1        thrown away
Malin, card 1        thrown away
Ilias, card 2        thrown away
Malin, card 2        thrown away
0 of 4 cards arrive
```

What Rosa saw is true only toward Rosa. Toward each other both have new ports that nobody knows.

**Step 5** puts the class from step 2 between real UDP sockets on your computer. For each outside port the NAT holds a socket of its own. A packet on the inside carries 6 extra bytes in front, the address and port of its target. In reality they stand in the header of the packet, but a normal program doesn't get to see that. "Rosa" answers with what she sees as the sender.

```python
# Step 5: the same book between real sockets. 80 clients, 40 ports.
# Run: python3 step5.py, or python3 step5.py quiet
import socket
import struct
import sys
import threading
import time
from select import select
from step1 import Packet
from step2 import Nat

HOME = "127.0.0.1"


def udp():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.bind((HOME, 0))
    return s


def wrap(end, text):                                            # 6 bytes that stand for the IP header
    return socket.inet_aton(end[0]) + struct.pack("!H", end[1]) + text


def unwrap(data):
    return (socket.inet_ntoa(data[:4]), struct.unpack("!H", data[4:6])[0]), data[6:]


def rosa(s, stop):                                              # answers: this is where you come from
    while not stop.is_set():
        if select([s], [], [], 0.05)[0]:
            source = s.recvfrom(2048)[1]
            s.sendto(b"you are %s:%d" % (source[0].encode(), source[1]), source)


def run_nat(inside, outside, target, idle, stop):
    ports = {s.getsockname()[1]: s for s in outside}
    nat = Nat(HOME, ports, idle)
    while not stop.is_set():
        for s in select([inside, *outside], [], [], 0.05)[0]:
            data, source = s.recvfrom(2048)
            if s is inside:
                if len(data) < 6 or unwrap(data)[0] != target:  # too short, or a relay to anywhere
                    continue
                sent = nat.out(Packet(source, target, unwrap(data)[1]), time.monotonic())
                if sent:                                        # otherwise: not a word
                    ports[sent.source[1]].sendto(sent.text, target)
            else:
                got = nat.back(Packet(source, s.getsockname(), data), time.monotonic())
                if got:
                    inside.sendto(wrap(got.source, got.text), got.target)


def ask(clients, door, target, patience):
    for s in clients:
        s.sendto(wrap(target, b"hello"), door)
    answers, waiting, end = {}, set(clients), time.monotonic() + patience
    while waiting and time.monotonic() < end:
        for s in select(list(waiting), [], [], 0.05)[0]:
            answers[s] = unwrap(s.recvfrom(2048)[0])[1].decode()
            waiting.discard(s)
    return answers


def crowd(clients, door, target, idle):
    clients[0].sendto(b"abc", door)                             # broken on purpose, must be ignored
    first = ask(clients, door, target, patience=1)
    print(f"{len(clients)} clients ask, {len(first)} get an answer, {len(clients) - len(first)} hear nothing for 1 s")
    print(f"Rosa saw {len(set(first.values()))} different ports, none of them a client's own:",
          not {f'you are {HOME}:{s.getsockname()[1]}' for s in clients} & set(first.values()))
    time.sleep(idle)                                            # silence: all lines are struck
    second = ask([s for s in clients if s not in first], door, target, patience=5)
    print(f"after {idle} s of silence {len(second)} of the others get through")


def quiet(client, server, door, target, idle):
    seen = ask([client], door, target, patience=5)[client]
    line = (HOME, int(seen.rsplit(":", 1)[1]))                  # the client, as Rosa sees it
    for pause in 1, idle + 0.5:
        time.sleep(pause)
        server.sendto(b"news", line)                            # no error here, whatever happens
        print(f"Rosa sends after {pause} s of silence:", "arrives" if select([client], [], [], 1)[0] else "lost, and nobody is told")
        while select([client], [], [], 0)[0]:
            client.recvfrom(2048)


if __name__ == "__main__":
    server, inside, stop = udp(), udp(), threading.Event()
    outside, clients = [udp() for _ in range(40)], [udp() for _ in range(80)]
    target, door, idle = server.getsockname(), inside.getsockname(), 3
    threads = [threading.Thread(target=rosa, args=(server, stop), daemon=True),
               threading.Thread(target=run_nat, args=(inside, outside, target, idle, stop), daemon=True)]
    for t in threads:
        t.start()
    try:
        if "quiet" in sys.argv:
            quiet(clients[0], server, door, target, idle)
        else:
            crowd(clients, door, target, idle)
    finally:
        stop.set()
        for t in threads:
            t.join(2)
        for s in (server, inside, *outside, *clients):
            s.close()
```

```text
$ python3 step5.py
80 clients ask, 40 get an answer, 40 hear nothing for 1 s
Rosa saw 40 different ports, none of them a client's own: True
after 3 s of silence 40 of the others get through
```

- **The 40 without an answer got no error.** For a program a full NAT looks like a server that's gone.
- **What Rosa answers is STUN in one line**: "you are 127.0.0.1 and this port". No client can know that by itself.
- **The first packet is broken on purpose**, three bytes long. The NAT must ignore it. It also refuses every target except Rosa. Without this check it would be a relay for everybody who can reach it. It listens on 127.0.0.1 only.

**Break it.** Now one client asks once and then says nothing, and Rosa has news for it:

```text
$ python3 step5.py quiet
Rosa sends after 1 s of silence: arrives
Rosa sends after 3.5 s of silence: lost, and nobody is told
```

`sendto` reports no error, because the packet did leave Rosa's computer. Neither she nor the client learns that the line was struck. A program that only waits for news would wait forever.

<a id="by-28"></a>
## `BY-28` Exercises
<!-- Build Your Own |  | Five tasks, from arithmetic to a guessed port -->
The answers are functions in one file, `answers.py`, in the same folder as the steps. It begins like this, and `python3 answers.py 1` calls the first one:

```python
# The answers to the exercises, computed. Run: python3 answers.py 1 (to 5)
import random
import sys
from step1 import CAMP, ILIAS, ROSA, Packet
from step2 import Nat
from step3 import DOOR, PRINTER, STRANGER, Router
from step4 import MALIN, PINES
```

and ends like this:

```python
if __name__ == "__main__":
    {"1": one, "2": two, "3": three, "4": four, "5": five}[sys.argv[1] if len(sys.argv) > 1 else "1"]()
```

**1. Name server.** All computers of a company ask the same name server through one address. Each question comes from a new port, and its line lives for 30 s. How many questions a second fit through? Check it with the class from step 2.

<details><summary>Answer</summary>

```python
def one():
    ports, hold = 64, 30                                        # the real NAT has 1,008 times as many ports
    nat, passed = Nat(CAMP, range(ports), hold), 0
    for i in range(20 * 300):                                   # 20 questions a second for 5 minutes
        passed += nat.out(Packet(("10.20.0.4", 1024 + i), ROSA, "?"), i / 20) is not None
    print(f"64,512 / 30 s = {64512 / 30:,.0f} questions a second")
    print(f"small NAT: {passed} of 6,000 in 300 s = {passed / 300:.2f} a second, 64 / 30 = {64 / 30:.2f}")
```

```text
$ python3 answers.py 1
64,512 / 30 s = 2,150 questions a second
small NAT: 640 of 6,000 in 300 s = 2.13 a second, 64 / 30 = 2.13
```

2,150 a second. The small NAT with 64 ports confirms the rule: ports divided by lifetime. The cure isn't a larger NAT but a name cache inside. It asks once for all.
</details>

**2. The lost sign of life.** The NAT forgets after 350 s. Program A sends its first keepalive after 300 s and then every 75 s. Program B after 240 s and then every 30. In both cases the first one is lost in the Wi-Fi, before it reaches the NAT. Who still has a connection?

<details><summary>Answer</summary>

```python
def two():
    for first, gap in (300, 75), (240, 30):
        nat = Nat(CAMP)
        nat.out(Packet(ILIAS, ROSA, "hello"), 0)
        probes = [first + gap * n for n in range(9)]            # the first one is lost before it reaches the NAT
        alive = nat.back(Packet(ROSA, (CAMP, 40001), "?"), probes[1]) is not None
        print(f"first probe after {first} s, next after {gap}: the second comes at {probes[1]} s, line", "alive" if alive else "gone")
```

```text
$ python3 answers.py 2
first probe after 300 s, next after 75: the second comes at 375 s, line gone
first probe after 240 s, next after 30: the second comes at 270 s, line alive
```

B. With A, the second one comes 25 s too late. The rule: first pause + (lost ones to survive) × distance < timeout. If none is lost, A works too. That's what makes this fault so rare and so hard to find.
</details>

**3. The camera at home.** You have opened port 8443 in your router, for a device inside. From the mobile network you don't reach it. Your router shows 100.64.0.23 as its outside address. Why, and what would have to change?

<details><summary>Answer</summary>

```python
def three():
    home = Router("100.64.0.23", {DOOR: PRINTER})               # the router in the hall, with a forward
    street = Nat(CAMP)                                          # the provider's NAT, without one
    at_street = Packet(STRANGER, (CAMP, DOOR), "print this")
    print("through the provider's NAT:", street.back(at_street))
    print("with a forward there too:", home.back(at_street._replace(target=("100.64.0.23", DOOR))).target)
```

```text
$ python3 answers.py 3
through the provider's NAT: None
with a forward there too: ('10.20.0.20', 443)
```

There's a second NAT at the provider, and the packet ends there. Only a forward there as well would help, and you can't write it. So: a public address from the provider, IPv6, or a connection that the device opens from inside.
</details>

**4. The greedy tent.** One laptop opens 100 connections and takes all 40 ports. Extend the class, so that each address inside gets at most 5 lines.

<details><summary>Answer</summary>

```python
class Fair(Nat):
    def __init__(self, *args, most=5, **more):
        super().__init__(*args, **more)
        self.most = most

    def out(self, packet, now=0):
        self.tidy(now)
        key = (packet.source, packet.target) if self.per_partner else packet.source
        mine = sum(line.inside[0] == packet.source[0] for line in self.lines.values())
        if key not in self.lines and mine >= self.most:
            return None
        return super().out(packet, now)


def four():
    for kind in Nat, Fair:
        nat = kind(CAMP)
        greedy = sum(nat.out(Packet(("10.20.0.4", p), ROSA, "")) is not None for p in range(1024, 1124))
        others = sum(nat.out(Packet((f"10.20.0.{n}", 51000), ROSA, "")) is not None for n in range(5, 25))
        print(f"{kind.__name__:5} tent 4 gets {greedy} of 100 lines, 20 other tents get {others}")
```

```text
$ python3 answers.py 4
Nat   tent 4 gets 40 of 100 lines, 20 other tents get 0
Fair  tent 4 gets 5 of 100 lines, 20 other tents get 20
```

This is the port block of a provider in small. It counts lines per address inside, and so a family behind a second router counts as one.
</details>

**5. Guess the port.** Ilias's NAT is strict, Malin's isn't. Ilias opens 256 ports toward Malin. She guesses at random. How long does it take at 100 guesses a second? Compute the likely value first, then try it.

<details><summary>Answer</summary>

```python
def five():
    rng = random.Random(14)
    pool = list(range(1024, 65536))
    rng.shuffle(pool)
    lake, pines = Nat(CAMP, pool, per_partner=True), Nat(PINES, [40005])
    malin_at = pines.out(Packet(MALIN, ROSA, "")).source
    lake.out(Packet(ILIAS, ROSA, ""))
    for n in range(256):                                        # 256 ports, all toward Malin
        lake.out(Packet((ILIAS[0], 52000 + n), malin_at, ""))
    for guess, port in enumerate(rng.sample(range(1024, 65536), 64512), 1):
        if lake.back(pines.out(Packet(MALIN, (CAMP, port), "knock"))):
            print(f"guess {guess} arrives, after {guess / 100:.1f} s at 100 a second")
            break
```

```text
$ python3 answers.py 5
guess 200 arrives, after 2.0 s at 100 a second
```

Half of the attempts need up to 174 guesses ([PP-21](#pp-21)), so 200 is an ordinary run. With another start value for the random numbers it's another number.
</details>

The other programs of this page: `python3 walk.py` prints the slow motion, `python3 wire.py` the bytes (also with `patch`, `udp` or `ftp` behind it), `python3 ports.py` the search in Linux, `python3 fleet.py` the reserved ports, `python3 holes.py` the guessing.

# Reference
What people get wrong, then the formulas and the words, then the sources.

<a id="rf-29"></a>
## `RF-29` What People Get Wrong
<!-- Reference | Look it up | Eight sentences that sound right -->
| People say | What's true |
|---|---|
| "NAT is my firewall" | It doesn't know where to put a stranger's packet. That's not a rule. A forward, a helper or a program inside opens it, and a neighbor on the outside cable may not need it at all ([RE-10](#re-10)) |
| "One address can carry 65,535 connections" | 64,512 usable ports **per partner**, address and port. Toward a thousand partners it's a thousand times as many, until the table is full ([LI-17](#li-17)) |
| "TCP connections stay open until somebody closes them" | At both ends, yes. The NAT in between forgets after 4 to 20 minutes in the big clouds ([TR-08](#tr-08)) |
| "We've switched keepalive on, so it's fine" | Linux's default sends the first one after 2 hours ([TR-08](#tr-08)) |
| "The NAT has plenty of ports left, the graph says so" | Used, or reserved? And per machine, or in all? ([RC-23](#rc-23)) |
| "Two computers behind NATs always need a server in between" | For the introduction, yes. After that about 70 % of the attempts succeed directly ([PP-21](#pp-21)) |
| "A symmetric NAT is safer" | The mapping doesn't protect, the filter does ([PP-20](#pp-20)) |
| "With IPv6 everybody can get in" | Only if the firewall lets them. The rule is the same, it just stands in the right place |

<a id="rf-30"></a>
## `RF-30` Formulas & Glossary
<!-- Reference |  | The five sums and the words of this page -->
| Question | Formula | Here |
|---|---|---|
| New connections a second to one partner | ports × addresses ÷ seconds per line | 64,512 ÷ 30 = 2,150 |
| Machines per address with reserved ports | ⌊64,512 ÷ ports each⌋ | ⌊64,512 ÷ 64⌋ = 1,008 |
| Does a keepalive hold? | first + lost × distance < timeout | 240 + 1 × 30 = 270 < 350 |
| Lines in the table | new ones a second × seconds per line | 2,185 × 120 = 262,200 |
| Chance to hit an open port | 1 - (1 - open ÷ 64,512)^guesses | 1 - (1 - 256 ÷ 64,512)^1,024 = 98 % |

| Word | Means |
|---|---|
| ALG | application layer gateway: a helper in the NAT that reads and changes addresses in the text |
| CGN, CGNAT | carrier-grade NAT: a provider's NAT for many customers |
| Conntrack | the table of connections in Linux |
| DNAT | the receiver is replaced: port forward |
| Hairpinning | from inside through the outside address back to the inside |
| Hole punching | both sides send first, so that both NATs have a line |
| Masquerading | source NAT with whatever address the outside has |
| NAT gateway | NAT as a service of a cloud |
| PAT, NAPT | NAT that also translates ports: the usual kind |
| SNAT | the sender is replaced |
| STUN | a protocol to ask a server for one's own outside address and port |
| Symmetric NAT | takes a new port for each partner and lets only this partner answer |
| UPnP, PCP | ways in which a program asks the router for a port forward |

<a id="rf-31"></a>
## `RF-31` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | RFC 1918, "Address Allocation for Private Internets", 1996 [link](https://www.rfc-editor.org/rfc/rfc1918.txt) | `read` |
| <a id="r2"></a>2 | RFC 6598, "IANA-Reserved IPv4 Prefix for Shared Address Space", 2012 [link](https://www.rfc-editor.org/rfc/rfc6598.txt) | `read` |
| <a id="r3"></a>3 | RFC 3022, "Traditional IP Network Address Translator", 2001 [link](https://www.rfc-editor.org/rfc/rfc3022.txt) | `read` |
| <a id="r4"></a>4 | AWS, "NAT gateway basics", opened December 30, 2026 [link](https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateway-basics.html) | `read` |
| <a id="r5"></a>5 | AWS, "Troubleshoot NAT gateways", opened December 30, 2026 [link](https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateway-troubleshooting.html) | `read` |
| <a id="r6"></a>6 | Linux 6.18, `nf_conntrack_proto_tcp.c` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/netfilter/nf_conntrack_proto_tcp.c) | `read` |
| <a id="r7"></a>7 | Linux 6.18, `nf_conntrack_proto_udp.c` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/netfilter/nf_conntrack_proto_udp.c) | `read` |
| <a id="r8"></a>8 | RFC 4787, "NAT Behavioral Requirements for Unicast UDP", 2007 [link](https://www.rfc-editor.org/rfc/rfc4787.txt) | `read` |
| <a id="r9"></a>9 | RFC 5382, "NAT Behavioral Requirements for TCP", 2008 [link](https://www.rfc-editor.org/rfc/rfc5382.txt) | `read` |
| <a id="r10"></a>10 | Google Cloud, "Tune NAT configuration", opened December 30, 2026 [link](https://cloud.google.com/nat/docs/tune-nat-configuration) | `read` |
| <a id="r11"></a>11 | Google Cloud, "IP addresses and ports", opened December 30, 2026 [link](https://cloud.google.com/nat/docs/ports-and-addresses) | `read` |
| <a id="r12"></a>12 | Microsoft, "NAT Gateway Resource", opened December 30, 2026 [link](https://learn.microsoft.com/en-us/azure/nat-gateway/nat-gateway-resource) | `read` |
| <a id="r13"></a>13 | P. Richter and others, "A Multi-perspective Analysis of Carrier-Grade NAT Deployment", IMC 2016 [link](https://arxiv.org/pdf/1605.05606) | `read` |
| <a id="r14"></a>14 | Linux man-pages, tcp(7) [link](https://man7.org/linux/man-pages/man7/tcp.7.html) | `read` |
| <a id="r15"></a>15 | netfilter.org, manual of nft, opened December 30, 2026 [link](https://www.netfilter.org/projects/nftables/manpage.html) | `read` |
| <a id="r16"></a>16 | RFC 4864, "Local Network Protection for IPv6", 2007 [link](https://www.rfc-editor.org/rfc/rfc4864.txt) | `read` |
| <a id="r17"></a>17 | RFC 6887, "Port Control Protocol (PCP)", 2013 [link](https://www.rfc-editor.org/rfc/rfc6887.txt) | `read` |
| <a id="r18"></a>18 | RFC 1624, "Computation of the Internet Checksum via Incremental Update", 1994 [link](https://www.rfc-editor.org/rfc/rfc1624.txt) | `read` |
| <a id="r19"></a>19 | Linux 6.18, `nf_nat_core.c`, `get_unique_tuple` and `nf_nat_l4proto_unique_tuple` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/netfilter/nf_nat_core.c) | `read` |
| <a id="r20"></a>20 | Linux 6.18, `nf_conntrack_core.c`, `early_drop`, `gc_worker` and `nf_conntrack_init_start` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/netfilter/nf_conntrack_core.c) | `read` |
| <a id="r21"></a>21 | Linux 6.18, `nf_conntrack-sysctl.rst` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/Documentation/networking/nf_conntrack-sysctl.rst) | `read` |
| <a id="r22"></a>22 | AWS, "NAT gateway metrics and dimensions", opened December 30, 2026 [link](https://docs.aws.amazon.com/vpc/latest/userguide/metrics-dimensions-nat-gateway.html) | `read` |
| <a id="r23"></a>23 | GitLab, incident 3448, January 28, 2021 [link](https://gitlab.com/api/v4/projects/gitlab-com%2Fgl-infra%2Fproduction/issues/3448) | `read` |
| <a id="r24"></a>24 | GitLab, incident 3981, March 15, 2021 [link](https://gitlab.com/api/v4/projects/gitlab-com%2Fgl-infra%2Fproduction/issues/3981) | `read` |
| <a id="r25"></a>25 | GitLab, incident 6712, March 28, 2022 [link](https://gitlab.com/api/v4/projects/gitlab-com%2Fgl-infra%2Fproduction/issues/6712) | `read` |
| <a id="r26"></a>26 | S. Hu (GitLab), "What tracking down missing TCP Keepalives taught me about Docker, Golang, and GitLab", November 15, 2019, archived [link](https://web.archive.org/web/20200101000000/https://about.gitlab.com/blog/2019/11/15/tracking-down-missing-tcp-keepalives/) | `read` |
| <a id="r27"></a>27 | S. Kamkar, "NAT Slipstreaming v2.0", 2020 and 2021 [link](https://samy.pl/slipstream/) | `read` |
| <a id="r28"></a>28 | B. Seri, G. Vishnipolsky (Armis), "NAT Slipstreaming v2.0", 2021 [link](https://www.armis.com/research/nat-slipstreaming-v20/) | `read` |
| <a id="r29"></a>29 | Chromium, `port_util.cc` [link](https://raw.githubusercontent.com/chromium/chromium/4a2b414f04665bdf13f7ab4444e6b086f05494ca/net/base/port_util.cc) | `read` |
| <a id="r30"></a>30 | RFC 959, "File Transfer Protocol", 1985 [link](https://www.rfc-editor.org/rfc/rfc959.txt) | `read` |
| <a id="r31"></a>31 | Linux 5.15, `nf_conntrack-sysctl.rst`, `nf_conntrack_helper` [link](https://raw.githubusercontent.com/torvalds/linux/v5.15/Documentation/networking/nf_conntrack-sysctl.rst) | `read` |
| <a id="r32"></a>32 | B. Ford, P. Srisuresh, D. Kegel, "Peer-to-Peer Communication Across Network Address Translators", USENIX ATC 2005 [link](https://bford.info/pub/net/p2pnat/) | `read` |
| <a id="r33"></a>33 | D. Trautwein and others, "Challenging Tribal Knowledge: Large Scale Measurement Campaign on Decentralized NAT Traversal", 2025 [link](https://arxiv.org/pdf/2510.27500) | `read` |
| <a id="r34"></a>34 | Tailscale, "How NAT traversal works", 2020 [link](https://tailscale.com/blog/how-nat-traversal-works) | `read` |
| <a id="r35"></a>35 | V. Giotsas, M. Fayed (Cloudflare), "One IP address, many users: detecting CGNAT to reduce collateral effects", October 29, 2025 [link](https://blog.cloudflare.com/detecting-cgn-to-reduce-collateral-damage/) | `read` |
| <a id="r36"></a>36 | RFC 6888, "Common Requirements for Carrier-Grade NATs", 2013 [link](https://www.rfc-editor.org/rfc/rfc6888.txt) | `read` |
| <a id="r37"></a>37 | RFC 6302, "Logging Recommendations for Internet-Facing Servers", 2011 [link](https://www.rfc-editor.org/rfc/rfc6302.txt) | `read` |
| <a id="r38"></a>38 | AWS, "Regional NAT gateways", opened December 30, 2026 [link](https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateways-regional.html) | `read` |
| <a id="r39"></a>39 | GitLab, runbook "NAT Gateway Port Allocation", opened December 30, 2026 [link](https://runbooks.gitlab.com/nat/nat-gateway-port-allocation/) | `read` |
| <a id="r40"></a>40 | Docker, "Docker Engine v28: Hardening Container Networking by Default", February 28, 2025 [link](https://www.docker.com/blog/docker-engine-28-hardening-container-networking-by-default/) | `read` |
| <a id="r41"></a>41 | CERT/CC, VU#361684, "Router devices do not implement sufficient UPnP authentication and security" [link](https://www.kb.cert.org/vuls/id/361684) | `read` |
| <a id="r42"></a>42 | OnSIP, "SIP ALG Recommendations", opened December 30, 2026 [link](https://support.onsip.com/hc/en-us/articles/35111845330829-SIP-ALG-Recommendations) | `read` |
