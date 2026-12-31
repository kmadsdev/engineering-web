<!-- NW-11.12 | deep | L -->
# IPv4 & IPv6
`NW-11.12` [Networking](../../README.md) › Network Foundations › IP Addressing · about 73 minutes

Every message on the internet carries two addresses: where it comes from and where it goes. There are two systems of such addresses. The old one, IPv4, has run out. The new one, IPv6, has more than anybody can use, but the two can't talk to each other, so nearly everything that runs on the internet has to deal with both. After this page you can read both kinds of address and packet, run a service on both, find the faults that hide between them, and explain why the change is taking 30 years.

**Needs**: [Packet Encapsulation](../../network-models/packet-encapsulation/README.md), [TCP/IP Model](../../network-models/tcp-ip-model/README.md). **Leads to**: [Subnetting & CIDR](../subnetting-cidr/README.md), [Private Addresses & NAT](../private-addresses-nat/README.md), [Routing Tables](../../routing/routing-tables/README.md), [ICMP](../icmp/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Four-Digit Telephone Numbers</a></td><td>How ten thousand numbers for three thousand people ran out</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Twelve-Digit Numbers</a></td><td>Why nobody can simply add digits, and what the town does instead</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Two Numbers on the Door</a></td><td>How new telephones choose, what that hides, and who connects the two worlds</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">IP Address</a></td><td>The same story with four billion numbers, and with a phone in your hand</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 17 minutes</td></tr>
    <!-- Addresses -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Addresses</h3>
    <h8>The numbers</h8></td>
    <td nowrap><code>AR-05</code></td><td><a href="#ar-05">IPv4 Addresses</a></td><td>What 198.51.100.80 says, and which addresses aren't for everybody</td></tr>
    <tr><td nowrap><code>AR-06</code></td><td><a href="#ar-06">IPv6 Address Notation</a></td><td>How to read, shorten and compare 128 bits</td></tr>
    <tr><td nowrap><code>AR-07</code></td><td><a href="#ar-07">Address Scopes</a></td><td>Why every interface has several IPv6 addresses, and which one to use</td></tr>
    <tr><td nowrap><code>AR-08</code></td><td><a href="#ar-08">SLAAC & Temporary Addresses</a></td><td>How a device gives itself an address, and how it avoids being followed</td></tr>
    <!-- Transition -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Transition</h3>
    <h8>Living with two systems</h8></td>
    <td nowrap><code>TR-09</code></td><td><a href="#tr-09">Dual Stack</a></td><td>What it takes to be reachable over both</td></tr>
    <tr><td nowrap><code>TR-10</code></td><td><a href="#tr-10">Happy Eyeballs</a></td><td>What a client does when one of the two ways is slow or broken</td></tr>
    <tr><td nowrap><code>TR-11</code></td><td><a href="#tr-11">NAT64, DNS64 & 464XLAT</a></td><td>How a phone without an IPv4 address reaches a server without IPv6</td></tr>
    <tr><td nowrap><code>TR-12</code></td><td><a href="#tr-12">Choosing a Setup</a></td><td>Two systems, one, or one with a translator</td></tr>
    <tr><td nowrap><code>TR-13</code></td><td><a href="#tr-13">IPv4 Address Prices</a></td><td>What an address costs to buy and to rent</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 31 minutes</td></tr>
    <!-- Packets -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Packets</h3>
    <h8>Slow motion</h8></td>
    <td nowrap><code>HF-14</code></td><td><a href="#hf-14">Happy Eyeballs Timeline</a></td><td>What happens in the 870 ms in which Lasse doesn't notice a broken network</td></tr>
    <tr><td nowrap><code>HF-15</code></td><td><a href="#hf-15">IPv4 Header</a></td><td>What the first 20 bytes of the old packet say</td></tr>
    <tr><td nowrap><code>HF-16</code></td><td><a href="#hf-16">IPv6 Header</a></td><td>Why the header with four times the address is simpler than the old one</td></tr>
    <tr><td nowrap><code>HF-17</code></td><td><a href="#hf-17">Extension Headers & Fragmentation</a></td><td>Why the extensible part of IPv6 is the part you shouldn't rely on</td></tr>
    <tr><td nowrap><code>HF-18</code></td><td><a href="#hf-18">NAT64 Packet Translation</a></td><td>What Dagmar changes in Noor's packet, byte by byte</td></tr>
    <!-- Operations -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Operations</h3>
    <h8>What the size changes</h8></td>
    <td nowrap><code>OP-19</code></td><td><a href="#op-19">Address Scanning</a></td><td>Why nobody can try all addresses, and why that protects less than it seems</td></tr>
    <tr><td nowrap><code>OP-20</code></td><td><a href="#op-20">IPv6 Rate Limiting</a></td><td>Why a limit per address stops nobody, and which limit does</td></tr>
    <tr><td nowrap><code>OP-21</code></td><td><a href="#op-21">IP Address Storage</a></td><td>The column with 15 characters, and what to use instead</td></tr>
    <tr><td nowrap><code>OP-22</code></td><td><a href="#op-22">IPv6 Firewalling</a></td><td>What protects a host that everybody can address</td></tr>
    <tr><td nowrap><code>OP-23</code></td><td><a href="#op-23">Dual-Stack Monitoring</a></td><td>How to find a broken half that Happy Eyeballs hides</td></tr>
    <!-- Thirty years -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Thirty years</h3>
    <h8>How it ran out</h8></td>
    <td nowrap><code>EX-24</code></td><td><a href="#ex-24">IPv4 Exhaustion</a></td><td>Where 4.3 billion addresses went</td></tr>
    <tr><td nowrap><code>EX-25</code></td><td><a href="#ex-25">IPv6 Adoption</a></td><td>Why it took until 2026 to reach half, and who's ahead</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>It happened</h8></td>
    <td nowrap><code>RC-26</code></td><td><a href="#rc-26">The Last Five Blocks (IANA, 2011)</a></td><td>The day the central supply was empty</td></tr>
    <tr><td nowrap><code>RC-27</code></td><td><a href="#rc-27">T-Mobile US Drops IPv4 on Phones (2014)</a></td><td>How a phone network took the old number away and kept old programs working</td></tr>
    <tr><td nowrap><code>RC-28</code></td><td><a href="#rc-28">Node.js Hangs Up Too Early (2024)</a></td><td>A Happy Eyeballs that ends the first try, and what that did to slow connections</td></tr>
    <tr><td nowrap><code>RC-29</code></td><td><a href="#rc-29">The AAAA Record Nobody Tested (2025)</a></td><td>A fault that was open for weeks, and an error page that came and went</td></tr>
    <tr><td nowrap><code>RC-30</code></td><td><a href="#rc-30">IPv6 Only Inside (Facebook, 2017)</a></td><td>How a company went without IPv4 inside while most of its users still had nothing else</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 11 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Step by step</h8></td>
    <td nowrap><code>BY-31</code></td><td><a href="#by-31">Parse & Print Addresses</a></td><td>An address is a number, and its spelling is only clothing</td></tr>
    <tr><td nowrap><code>BY-32</code></td><td><a href="#by-32">Compare & Cut Addresses</a></td><td>Six spellings of one visitor, and a column that is too short</td></tr>
    <tr><td nowrap><code>BY-33</code></td><td><a href="#by-33">Race Two Connections</a></td><td>Happy Eyeballs in 40 lines, in six kinds of networks</td></tr>
    <tr><td nowrap><code>BY-34</code></td><td><a href="#by-34">Limit by Network</a></td><td>A counter for /64 networks that doesn't lock out IPv4</td></tr>
    <tr><td nowrap><code>BY-35</code></td><td><a href="#by-35">Exercises</a></td><td>Five questions, from reading an address to repairing a client</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-36</code></td><td><a href="#rf-36">What People Get Wrong</a></td><td>Eight sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-37</code></td><td><a href="#rf-37">Formulas & Glossary</a></td><td>The sums and words of this page in one place</td></tr>
    <tr><td nowrap><code>RF-38</code></td><td><a href="#rf-38">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A small town runs out of telephone numbers. No computer needed.

<a id="id-01"></a>
## `ID-01` Four-Digit Telephone Numbers
<!-- The Idea | A scene | How ten thousand numbers for three thousand people ran out -->
In 1950 a small town gets its own telephone exchange, the building in which all wires meet and calls are connected. Every telephone gets a number with four digits. That makes ten thousand numbers, from 0000 to 9999, for three thousand people. They'll last for ever.

So the founders are generous. The brewery asks for a few numbers and gets all that begin with a 7: a thousand numbers for its forty telephones. Nobody minds. There's plenty.

![Close-up of an old telephone dial with ten round finger holes, numbered 1 to 9 and 0, and four colored wires behind it](./figures/dial.jpg)
*Figure 1: The dial of an old Dutch telephone, type T-65. It knows ten digits and nothing else: the finger turns one hole after the other. How many digits make a number isn't decided here. It's decided at the other end of the wire. Photo: Quistnix at Dutch Wikipedia, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/), [source](https://commons.wikimedia.org/wiki/File:Kiesschijf_T-65.jpg).*

Today forty thousand people live in the town, and the numbers have run out. People help themselves. In Lasse's house six families share one number. The telephone hangs in the stairwell, and whoever is closest answers, often Oona from the second floor: "Lasse, it's for you!" That works as long as they make the calls. When a stranger calls, somebody has to guess who's meant.

And the brewery, which never needed its thousand numbers, sells them, one at a time.

![Three pictures. In 1950 the brewer gets all numbers from 7000 to 7999 for 40 telephones. Today Oona calls in the stairwell: Lasse, it's for you, because six households share the number 3412. In the newspaper the brewer sells the numbers 7613 and 7614 for 50 crowns each](./figures/town.svg)
*Figure 2: The numbers were given away when there seemed to be too many. Now some have a thousand, and six families have one.*

Sharing and selling buy time. They don't make a single new number.

<a id="id-02"></a>
## `ID-02` Twelve-Digit Numbers
<!-- The Idea |  | Why nobody can simply add digits, and what the town does instead -->
The answer sounds easy: make the numbers longer. The town designs a new system with twelve digits. That's enough for every telephone, every lamp and every garden gate. Boris the baker is one of the first and gets 2001 0080 0080.

Then Ursula wants to order bread. Her telephone is from 1961 and works perfectly. She dials 2, 0, 0, 1, and it's already ringing. "Fire station! Where's the fire?"

![Three pictures. Ursula reads Boris's new number, 2001 0080 0080. She has dialed 2 0 0 1 when it starts to ring. The fire station answers, because its number is 2001](./figures/ursula.svg)
*Figure 3: The old line does what it has always done: it takes four digits and connects. For the other eight it has no ears.*

Nothing is broken here. Four digits are built into every old line and every old telephone in town. The length can't be changed in one place. It would have to change in all places on the same day. With three thousand people that might have worked. With forty thousand, nobody can do it any more.

**So the new system isn't a longer version of the old one. It's a second system next to it.** Whoever wants to be reached by everybody needs a number in each. Boris paints both on his door.

![Boris's shop door with two signs. The old number is 5180, the new one 2001 0080 0080. Ursula with her old telephone dials the old one, Lasse with a new telephone tries the new one first](./figures/door.svg)
*Figure 4: Boris can be reached by everybody. The price: he keeps two lines, and he still needs one of the rare old numbers.*

And that's why it takes so long. Boris could give up his old number when no customer has an old telephone any more. Ursula could throw her telephone away when all shops have a new number. Everybody waits for everybody.

<a id="id-03"></a>
## `ID-03` Two Numbers on the Door
<!-- The Idea |  | How new telephones choose, what that hides, and who connects the two worlds -->
Lasse has bought a new telephone. It has a new number of its own, and the stairwell for old ones. When he calls Boris, it follows a simple rule: **dial the new number first. If nobody has answered after five seconds, dial the old one as well. Whoever answers first gets the call.** Normally Boris answers after four seconds, and the old number is never dialed.

One Monday a digger cuts the wire of Boris's new number.

![Four pictures. At 0 seconds Lasse's telephone rings Boris's new number, whose wire is broken. At 5 seconds it rings the old number as well. At 9 seconds Boris answers on the old number. Noor, who has only a new line, hears it ring and thinks the shop is closed](./figures/broken.svg)
*Figure 5: The rule saves Lasse's call, and it hides the fault. Only Noor would know, and she doesn't know that it's a fault.*

Lasse waits nine seconds instead of four, and thinks nothing of it. Nobody tells Boris. His bread sells as always. Three weeks later the wire is still cut.

Then Mirela, who lives above the shop and has a telephone with an old and a new line, tries something that no customer does. She calls each number by itself.

![Three pictures. Mirela dials Boris's new number alone, and nobody answers. She dials the old one alone, and Boris answers and learns that his new line is dead. Before noon the wire is mended, and both numbers answer](./figures/check.svg)
*Figure 6: The rule that helps Lasse hides the fault. So somebody has to call without the rule, one number at a time.*

Noor moved to the town last year. There were no old numbers left, so she has only a new one. How does she call the shoemaker, who has only an old one, 5133? She asks the directory, and it knows a trick: for a shop without a new number it writes eight digits in front of the old one, 6464 0000. That gives 6464 0000 5133. All numbers that begin like this ring at Dagmar's desk in the exchange. Dagmar reads the last four digits, calls 5133 from one of her own old lines, and connects the two.

![Three pictures. The directory gives Noor the number 6464 0000 5133 for the shoemaker, whose old number is 5133. Dagmar answers and notes that Noor uses her old line 9001. The shoemaker tells Noor that her boots are ready, and sees the caller 9001](./figures/dagmar.svg)
*Figure 7: Old and new can talk, as long as somebody sits in between and keeps a book.*

![An old telephone switchboard in a museum. A wall of small round sockets in rows, below it cords with red and black plugs, and two black telephones on the desk](./figures/exchange.jpg)
*Figure 8: A desk like Dagmar's, in the post museum of Nagyvázsony. Each socket in the wall is a line, and a cord with two plugs connects two of them. The number of cords is the number of calls that can run at the same time. Photo: TricksterWildcat, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Telephone_exchange_at_Nagyv%C3%A1zsony_post_museum_2.jpg). Scaled down.*

Why didn't Dagmar help Noor with Boris? Because Boris has a new number. The directory gave it to her, and that wire is cut.

<a id="id-04"></a>
## `ID-04` IP Address
<!-- The Idea |  | The same story with four billion numbers, and with a phone in your hand -->
The internet is this town. Every device that takes part has a number, its **IP address**, and every message carries the number of its sender and the one of its receiver. The old system was written down in 1981. It has about 4.3 billion numbers, and at that time the network had a few hundred computers. Big companies and offices got 16.8 million numbers each, like the brewery. Today there are 8 billion people, so that's one number for every two of us, and most of us have more than one device.

The new system was first published in 1995. Its numbers are so many that comparing helps more than counting. A computer that tries a million numbers per second is through with the whole old internet in 72 minutes. For the numbers of a single home network in the new system it would need 585,000 years.

![On the left an old printer that speaks IPv4 only, a laptop that speaks both, and a phone that speaks IPv6 only. In the middle the IPv4 internet, the IPv6 internet and a translator between them. On the right the shoemaker's shop with IPv4 only and Boris's shop with both](./figures/two-networks.svg)
*Figure 9: Two networks use the same cables and don't understand each other. Lasse's laptop takes part in both. Noor's phone needs the translator for the shoemaker, and for Boris it doesn't.*

| Word | In the town | What it means |
|---|---|---|
| IP address | a telephone number | the number by which a device is found on the internet |
| Packet | a call | one message, with the address of its sender and of its receiver on it |
| IPv4 | four digits | the old system, with 4.3 billion addresses |
| IPv6 | twelve digits | the new system, with more addresses than anybody can use |
| Address translation | "Lasse, it's for you" | many devices share one old address, and a box keeps apart whose message is whose |
| Dual stack | both numbers on the door | a device or service that takes part in both systems |
| Name lookup (DNS) | the directory | turns a name such as `www.photos.example` into addresses |
| Happy Eyeballs | five seconds, then the old number too | the rule by which programs try both systems without making you wait |
| Translator (NAT64) | Dagmar | a machine that lets devices with only a new address reach services with only an old one |

**Where the picture stops being true.** Twelve digits are a hundred million times as many numbers as four. The real step is far larger: written with ordinary digits, the old numbers have up to 10 and the new ones up to 39. An old line in the town misunderstands a new number and rings at the fire station. A computer that knows only the old system isn't fooled: each message says at its very beginning which system it uses, and what a machine doesn't know, it throws away. And a computer doesn't wait five seconds. Its telephone rings for a quarter of a second.

**Where you've met it.** Your phone has probably used the new system today without telling you: about half of the people who use Google reach it that way. At home your router says "Lasse, it's for you" all day long for the old system. And if a page opens on your phone and not on your laptop in the same room, the two may have taken different systems.

**In one breath.** Internet addresses had a fixed length, and they ran out. The length can't be changed, because every device in the world has it built in, so a second system with longer addresses was set up next to the first. Until the last old device is gone, everybody who wants to be reached needs both, or somebody in between who translates.

What do the two kinds of address look like, how does a real computer choose between them, and what do you have to set so that your own service can be reached by everybody?

# Level 2: How it works
Boris now sells in the whole world. His website, with photos of every cake, runs on a server in Frankfurt under the name `www.photos.example`. Lasse, Noor and everybody else no longer call. They open the page on a laptop or a phone, and the numbers on the door have become IP addresses.

These words are needed from here on:

- **Bit and byte**: a bit is a 0 or a 1, a byte is 8 bits. With 32 bits you can write 2^32 = 4,294,967,296 different numbers.
- **Hex**: counting with 16 digits, 0 to 9 and a to f. One hex digit is 4 bits, so `ff` is 255.
- **Host**: any device with an IP address. **Router**: a machine that takes packets and passes them on toward their address.
- **Header**: the first bytes of a packet, with the addresses.
- **TCP**: the rules by which two programs open a connection and get everything in order. It starts with a packet called SYN and its answer, SYN-ACK. A **port** is a number that says which program on the host is meant, 443 for secure web pages.
- **Resolver**: the server that a device asks for the address that belongs to a name. An **A record** holds an IPv4 address, an **AAAA record** (say "quad A") an IPv6 address.
- **Round trip**: the time for a packet to get there and for the answer to come back.
- **Socket**: what a program opens to use the network. A server program **listens**: it tells its operating system "give me what arrives for this address and port" ([Sockets & Ports](../../tcp/sockets-ports/README.md)).
- **Firewall**: a filter in a host or in front of a network, with a list of which packets may pass.
- **Prefix**: the front part of an address, which names a network.
- **Load balancer**: a machine that takes all requests and hands them to many servers. The **edge** of a system is where it meets its customers, and the load balancers stand there.

![Lasse's laptop with two addresses reaches Boris's server through IPv4 routers or IPv6 routers. Noor's phone, with an IPv6 address only, reaches Boris through the IPv6 routers and the shoemaker's server through a translator. Both ask a resolver for addresses](./figures/parts.svg)
*Figure 10: The town as computers. The resolver is the directory, and the translator is Dagmar.*

One request goes this way:

1. Lasse's laptop asks its resolver two questions: which IPv4 address and which IPv6 address has `www.photos.example`?
2. It gets both and sorts them. Usually the IPv6 address comes first.
3. It opens a connection to the first one. If that takes longer than 250 ms, it starts a second one to the other address.
4. The first connection that stands is used, and the other one is dropped.
5. Every router on the way reads the first four bits of each packet, 4 or 6, and looks up the address in the table for that system.

## Reference path
| Parameter | Value | Origin |
|---|---|---|
| Lasse's laptop, São Paulo | `192.0.2.10` and `2001:db8:20::10` | set |
| Boris's server, Frankfurt | `198.51.100.80` and `2001:db8:80::80`, port 443 | set |
| Shoemaker's server | `198.51.100.33`, no IPv6 | set |
| Noor's phone | `2001:db8:64::7`, no IPv4 | set |
| Translator's IPv4 address | `203.0.113.64` | set |
| Round trip to Frankfurt | 200 ms, the same over both systems | set |
| Round trip to the resolver | 20 ms | set |
| Head start of IPv6 | 250 ms, the value of the standard | [[6]](#r6) |
| Largest packet (MTU) | 1,500 bytes | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. One second in the town is 50 ms here: 4 seconds there and back are the 200 ms, 5 seconds of patience the 250 ms. Boris's 5180 is `198.51.100.80`, his 2001 0080 0080 is `2001:db8:80::80`, and 5133 is `198.51.100.33`. Dagmar's 6464 0000 is the prefix `64:ff9b::`, and her old line 9001 is `203.0.113.64`. Except for that prefix all these addresses are reserved for documentation, so they belong to nobody.

<a id="ar-05"></a>
## `AR-05` IPv4 Addresses
<!-- Addresses | The numbers | What 198.51.100.80 says, and which addresses aren't for everybody -->
An IPv4 address is one number of 32 bits. People write it as four numbers from 0 to 255, one per byte, with dots: 198.51.100.80 is 198 × 2^24 + 51 × 2^16 + 100 × 2^8 + 80 = 3,325,256,784. [[1]](#r1)

The front part of an address names a network, the rest a host in it. How long the front part is stands behind a slash: `198.51.100.0/24` means "the first 24 bits are the network", so 8 bits and 256 addresses are left. This way of writing works the same for IPv6.

Some blocks have a special job. None of them is an ordinary address on the public internet:

| Block | Use |
|---|---|
| `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16` | private networks. Everybody may use them, so they exist millions of times |
| `100.64.0.0/10` | shared by the customers of one internet provider that has too few addresses [[35]](#r35) |
| `127.0.0.0/8` | this computer itself |
| `169.254.0.0/16` | made up by a device that got no address |
| `192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24` | examples in texts like this one [[52]](#r52) |
| `224.0.0.0/4` | one packet to a group of receivers |
| `240.0.0.0/4` | "future use" since the beginning. 268 million addresses that most systems refuse, so nobody can count on them [[17]](#r17) |

How to cut a block into smaller ones is in [Subnetting & CIDR](../subnetting-cidr/README.md), how hundreds of devices share one address in [Private Addresses & NAT](../private-addresses-nat/README.md), and how a name becomes an address in [DNS Resolution](../../dns/dns-resolution/README.md).

<a id="ar-06"></a>
## `AR-06` IPv6 Address Notation
<!-- Addresses |  | How to read, shorten and compare 128 bits -->
An IPv6 address has 128 bits, four times as many. It's written in hex, in eight groups of four digits with colons. Since that's long, two rules make it shorter: [[3]](#r3)

1. Zeros at the front of a group are left out: `0db8` becomes `db8`, `0000` becomes `0`.
2. One run of groups that are all zero becomes `::`. Only one, or nobody could tell how long each was.

```text
2001:0db8:0080:0000:0000:0000:0000:0080      all 32 digits
2001:db8:80:0:0:0:0:80                       rule 1
2001:db8:80::80                              rule 2
```

![Two bars. The IPv4 address 198.51.100.80 fills 4 bytes. The IPv6 address 2001:db8:80::80 fills 16: 6 bytes for the company, 2 for the network, 8 for the machine in it](./figures/anatomy.svg)
*Figure 11: An IPv6 address usually has a fixed border in the middle. The left 64 bits lead to a network, the right 64 name a machine in it. IPv4 has no fixed border.*

So one address has many correct spellings, and a program must accept all of them. For writing there's one official spelling: small letters, no zeros at the front, `::` for the longest run of zeros (the first one if two are equal), and never for a single zero group. An IPv4 address packed into an IPv6 address keeps its dots if the front part is known for this job: `::ffff:192.0.2.10`. [[4]](#r4)

**Never compare addresses as text.** `2001:DB8:80::80` and `2001:db8:80:0:0:0:0:80` are the same host. Turn both into numbers first, as every language's library does.

In a web address, square brackets keep the colons of the address apart from the port: `https://[2001:db8:80::80]:443/`.

<a id="ar-07"></a>
## `AR-07` Address Scopes
<!-- Addresses |  | Why every interface has several IPv6 addresses, and which one to use -->
With IPv4 a laptop usually has one address. With IPv6 it always has several, because each is good for another distance. An **interface** is one connection of a device to a network, such as its Wi-Fi.

| Kind | Begins with | Reaches | Example |
|---|---|---|---|
| Link-local | `fe80::/10` | the devices on the same cable or Wi-Fi, never beyond a router. Every interface must have one [[3]](#r3) | `fe80::5c2a:91ff%en0` |
| Unique local | `fc00::/7`, in use is the half `fd00::/8` | inside a company, like the private blocks of IPv4 [[36]](#r36) | `fd3b:91c2:44:1::10` |
| Global | `2000::/3` | the whole internet | `2001:db8:20::10` |
| Documentation | `2001:db8::/32`, `3fff::/20` | nothing, for examples only [[37]](#r37) | everything on this page |
| Loopback | `::1` | this computer itself | `::1` |
| Group (multicast) | `ff00::/8` | all members of a group [[3]](#r3) | `ff02::1`, every device on the same cable |
| Packed IPv4 | `::ffff:0:0/96` | nothing on the cable: a program sees its IPv4 clients this way [[3]](#r3) | `::ffff:192.0.2.10` |
| Translated IPv4 | `64:ff9b::/96` | an IPv4 host, through a translator [[8]](#r8) | `64:ff9b::c633:6421` |

- **`%en0` belongs to the address.** Every interface has a network `fe80::`, so a link-local address without the name of the interface is ambiguous.
- **A home gets many networks**, not one address. The recommendation is a block that leaves room for several networks of 64 bits, such as a /56 with 2^(64 - 56) = 256 of them. [[13]](#r13)
- **There's no broadcast**, the shout to everybody in the network. IPv6 sends to groups. A device also needs the hardware address of its neighbor's network card. With IPv4 it shouts the question to everybody ([ARP](../../local-networks/arp/README.md)), with IPv6 it asks a small group.

<a id="ar-08"></a>
## `AR-08` SLAAC & Temporary Addresses
<!-- Addresses |  | How a device gives itself an address, and how it avoids being followed -->
With IPv4 a device that joins a network asks for an address, and a server lends it one from a list ([DHCP](../../local-networks/dhcp/README.md)). With IPv6 a device can do it alone, because 64 bits leave room for everybody:

1. The router tells everybody on the network from time to time: "the front half here is `2001:db8:20:4`".
2. The device makes up the back half and asks whether somebody already has it. No answer means that it's free.

This is called SLAAC, for "stateless address autoconfiguration": no server has to remember anything. [[38]](#r38)

At first the back half was made from the hardware address, a number that is fixed in the network card. That meant that the same 64 bits appeared in every network that a laptop visited, and any website could follow it from the office to the café. So today devices use random halves, and for connections that they open themselves they make a **temporary** one, new every day by default. The old one stays valid for one more day, so that open connections don't break. [[7]](#r7)

What that means for a server: **the same visitor comes with another address tomorrow**, and an address is no name for a person. On a Linux server temporary addresses are off by default, so it keeps its address. [[29]](#r29)

<a id="tr-09"></a>
## `TR-09` Dual Stack
<!-- Transition | Living with two systems | What it takes to be reachable over both -->
Dual stack is Boris's door with both numbers: the host has an address in each system, and its name has both records.

```text
www.photos.example.   300  IN  A     198.51.100.80
www.photos.example.   300  IN  AAAA  2001:db8:80::80
```

The AAAA record is a promise: "you may come over IPv6". From that moment on, clients prefer it. So the order matters:

1. **Give the server an IPv6 address** and let its programs listen on it.
2. **Open the firewall for IPv6 too.** Its rules are a second list in many systems.
3. **Test from outside.** The name has no AAAA record yet, so give `curl`, a program that fetches web pages, the address yourself. The command stands below.
4. **Watch both systems separately**, with one check for each, for as long as both exist. Until step 5 the check over IPv6 needs the address by hand as well.
5. **Only now add the AAAA record**, with a short lifetime at first (300 seconds above), so that a mistake is gone quickly.

The test of step 3. The quotes are needed, or the shell takes the brackets for something else:

```bash
curl --resolve 'www.photos.example:443:[2001:db8:80::80]' https://www.photos.example/
```

Once the record is there, `curl -6 https://www.photos.example/` does it. The `-6` forbids IPv4.

For NGINX, a widely used web server, step 1 is a second line. The plain `listen 443` takes only IPv4, and the one with `[::]`, which means "every IPv6 address of this host", takes only IPv6: [[39]](#r39)

```nginx
listen 443 ssl;
listen [::]:443 ssl;
```

Programs of your own often behave differently. On Linux, the operating system of most servers, one socket that listens on `::` takes both systems by default. Then an IPv4 client appears as `::ffff:192.0.2.10`, its 32 bits packed into an IPv6 address. [[29]](#r29)[[40]](#r40) That's handy, and it breaks every list of allowed addresses that expects `192.0.2.10`.

**Which address first?** The client's operating system sorts them by a table in which the higher number goes first. Global IPv6 has 40, IPv4 35, unique local addresses 3. So IPv6 wins, unless the host has only a unique local address: for a destination on the internet its kind doesn't match, and IPv4 comes first. [[5]](#r5)

<a id="tr-10"></a>
## `TR-10` Happy Eyeballs
<!-- Transition |  | What a client does when one of the two ways is slow or broken -->
Lasse's telephone tried the new number, and after five seconds the old one too. Programs do the same with 250 ms. The name says what it's for: people who look at a screen shouldn't notice which system is broken. [[6]](#r6)

![A graph. Up to 250 ms all three ways cost the same. Trying one after the other grows without end. Trying together never takes longer than 450 ms. Cutting the first try off after 500 ms jumps to 700 ms](./figures/wait.svg)
*Figure 12: What a customer waits for a connection if IPv4 answers in 200 ms. "Together" is Happy Eyeballs: from 450 ms on the line is flat, because IPv4 has started 250 ms later and needs 200. Computed by [`race.py`](race.py).*

One point by hand: IPv6 never answers. The second try starts at 250 ms, its answer comes after 200 ms more: 250 + 200 = 450 ms. Without the rule the customer would wait until the system gives up on IPv6, which on Linux is [about two minutes](../../tcp/three-way-handshake/README.md#ct-06).

Not every program does it, and not all do it alike. The first three rows are browsers, the others are tools and languages for programmers. The browsers were measured in 2025 with Chrome and Edge 130, Firefox 132 and Safari 17, and curl in version 7.88.1. If your own service calls others, find its row: the last two are the ones that surprise people.

| Client | What it does |
|---|---|
| Chrome, Edge | second try after 300 ms [[26]](#r26) |
| Firefox | after 250 ms, with exceptions [[26]](#r26) |
| Safari | chooses the time itself. Measured: 2 s in the lab, 50 ms to 5 s in the wild [[26]](#r26) |
| curl | after 200 ms, `--happy-eyeballs-timeout-ms` changes it [[26]](#r26) |
| Go, `net.Dialer` | after 300 ms, `FallbackDelay` changes it [[41]](#r41) |
| Python, `asyncio` | only if you ask for it: `happy_eyeballs_delay=0.25` [[42]](#r42) |
| Node.js | **ends** the first try and then starts the second, after 500 ms in version 26 (up to 26.15.1), after 250 ms in versions 22 and 24. A real race is written, but not released. See the [real case](#rc-28) [[43]](#r43)[[51]](#r51)[[58]](#r58) |
| wget 1.21.3 | never fell back in the same tests [[26]](#r26) |

- **A shorter head start** makes a broken IPv6 cheaper and a healthy one dearer. With 100 ms every customer in São Paulo would open two connections each time, because even a healthy answer takes 200.
- **It looks at the connection only.** If IPv6 connects and the server behind it sends an error page, or if large packets get lost later, Happy Eyeballs has already chosen and doesn't come back.

<a id="tr-11"></a>
## `TR-11` NAT64, DNS64 & 464XLAT
<!-- Transition |  | How a phone without an IPv4 address reaches a server without IPv6 -->
A provider that builds a network today would like to run one system and not two. So it gives phones only IPv6, and puts Dagmar at the edge.

```mermaid
sequenceDiagram
    autonumber
    participant N as Noor's phone<br/>IPv6 only
    participant D as Resolver<br/>with DNS64
    participant T as Translator<br/>NAT64
    participant S as Shoemaker<br/>198.51.100.33
    N->>D: AAAA for the shoemaker?
    Note over D: he has no AAAA,<br/>only an A record
    D->>N: 64:ff9b::c633:6421
    N->>T: packet to that address
    Note over T: reads the last<br/>32 bits
    T->>S: IPv4 packet from<br/>203.0.113.64
    S->>T: IPv4 answer
    T->>N: IPv6 answer
```

*Figure 13: The resolver invents an address, and the translator understands it. `c633:6421` is 198.51.100.33 in hex: c6 = 198, 33 = 51, 64 = 100, 21 = 33. `64:ff9b::198.51.100.33` is another spelling of the same address.*

- **DNS64** is the directory's trick. If a name has no AAAA record, the resolver makes one: the prefix `64:ff9b::/96` and behind it the 32 bits of the IPv4 address. [[8]](#r8)[[10]](#r10)
- **NAT64** is Dagmar. It turns IPv6 packets into IPv4 packets, sends them from one of its own IPv4 addresses, and keeps a table of who is behind which port. [[9]](#r9)
- **What this can't do**: a program that has an IPv4 address written into it never asks the resolver. No question, no trick.
- **A second translator, inside the phone,** closes this gap. The method is called 464XLAT. The phone shows its programs a pretended IPv4 address and rewrites their IPv4 packets as IPv6 packets, and the provider's translator turns them back. So a packet is translated twice, from 4 to 6 and back to 4. [[11]](#r11)

Clouds, which rent out servers, offer the same. In AWS, Amazon's cloud, a NAT gateway does the translating and the built-in resolver the trick. [[34]](#r34)

<a id="tr-12"></a>
## `TR-12` Choosing a Setup
<!-- Transition |  | Two systems, one, or one with a translator -->
```mermaid
flowchart TB
    Q1{"Who has to<br/>reach it?"}
    Q1 -->|"everybody on<br/>the internet"| E["Edge: both systems.<br/>A and AAAA record"]
    Q1 -->|"only my own<br/>machines"| Q2{"Do all programs<br/>and devices<br/>speak IPv6?"}
    E --> Q2
    Q2 -->|yes| S["Inside: IPv6 only.<br/>NAT64 for calls to<br/>IPv4 services"]
    Q2 -->|"not all, or<br/>nobody knows"| D["Inside: both,<br/>until the list of<br/>exceptions is empty"]
```

*Figure 14: The edge and the inside are two decisions. The edge needs both for as long as customers come with either.*

| Setup | What you gain | What it costs | When it loses |
|---|---|---|---|
| IPv4 only | one system, everybody knows it | addresses to buy or rent, sharing them, customers with IPv6 come through a translator | a network that keeps growing |
| Dual stack | everybody arrives directly | every rule, test and alarm exists twice, and you need as many IPv4 addresses as before | inside a large network, where it doubles the work and saves no address |
| IPv6 only inside, both at the edge | one system for most machines, addresses without end | every old program and device must be found first. The translator is one more part that can fail | few machines, or a supplier whose software can't do it |

**Dual stack doesn't save a single IPv4 address.** That's the point that Boris's door shows: he still needs an old number. Only the third row does.

<a id="tr-13"></a>
## `TR-13` IPv4 Address Prices
<!-- Transition |  | What an address costs to buy and to rent -->
The brewery sells its spare numbers, and there's a real market too. In the 40 days up to January 10, 2026, an IPv4 address cost 22 dollars on average. At the end of 2021 it was 45 to 60. The lowest price in the same report is 9 dollars, for a block of 262,144 addresses. [[20]](#r20)

Whoever rents pays more. Since February 1, 2024, AWS has charged 0.005 dollars per hour for every public IPv4 address, in use or not. [[19]](#r19)

```text
one year:   0.005 dollars x 24 x 365 = 43.80 dollars per address     (calc)
bought:     22 dollars once
```

```text
$ python3 counts.py
...
AWS: 43.80 dollars per address and year, bought once: 22 dollars, equal after 6.0 months
IPv6 in a full packet of 1500 bytes: 1428 instead of 1448 bytes of data, 1.4 % less
```

So after 6.0 months of rent an address would have been paid for. Buying still isn't for everybody: most networks accept no route to a block of fewer than 256 addresses [[53]](#r53), and somebody has to tell the other networks where the block is ([BGP](../../routing/bgp-autonomous-systems/README.md)) and look after it. For a small service the cheaper way is to need fewer addresses: one load balancer with one address in front of 40 servers costs 43.80 dollars a year in addresses, and an address for each server 40 × 43.80 = 1,752.

This charge is for IPv4 addresses only. The price of IPv6 is work, and 20 bytes: a full packet of 1,500 bytes carries 1,428 bytes of data instead of 1,448, which is 1.4 % less. (The IP header takes 40 or 20 bytes, and TCP with its time stamps 32.)

The parts are clear now, and so are the choices. But how does a router tell the two kinds of packet apart, what exactly happens in those 250 ms, and why has a system that is 30 years old only just reached half of the users?

# Level 3: Under the hood
The same call from São Paulo to Frankfurt, now with real packets and times in milliseconds. All bytes on this page come from programs in its folder.

<a id="hf-14"></a>
## `HF-14` Happy Eyeballs Timeline
<!-- Packets | Slow motion | What happens in the 870 ms in which Lasse doesn't notice a broken network -->
The wire of Boris's new number is cut again. Lasse clicks, and 870 ms later the page begins to appear. On a healthy network it would have been 620.

![Slow motion in nine steps. The laptop asks the resolver for both addresses at 0 ms and has them at 20. It sends an 80-byte SYN over IPv6, which is lost at 70 ms. At 270 ms it sends a 60-byte SYN over IPv4, which reaches Frankfurt at 370. The answer is back at 470, and IPv6 is given up](./figures/race.svg)
*Figure 15: The comic with Lasse's telephone, in milliseconds. At 270 ms the second try starts while the first one still runs. Times from [`race.py`](race.py).*

| Time | IPv6 broken | The same moment on a healthy network |
|---:|---|---|
| 0 ms | two questions to the resolver, AAAA first, A right behind it | the same |
| 20 ms | both answers. SYN over IPv6, 80 bytes | the same |
| 70 ms | a router halfway loses the packet and tells nobody | the packet is halfway |
| 220 ms | nothing | **connected over IPv6** |
| 270 ms | 250 ms are over: SYN over IPv4, 60 bytes | the encryption is being agreed |
| 370 ms | it arrives in Frankfurt | |
| 470 ms | **connected over IPv4**. The try over IPv6 is dropped | encrypted since 420 ms |
| 670 ms | encryption agreed, one more round trip (TLS 1.3) | first byte of the page at 620 ms |
| 870 ms | first byte of the page | |

The program prints both runs, and what other clients would do:

```text
$ python3 race.py
IPv6 healthy
    0 ms  two questions to the resolver
   20 ms  both answers, SYN over IPv6
  220 ms  connected over IPv6
  420 ms  encryption agreed (TLS 1.3)
  620 ms  first byte of the page
IPv6 broken
    0 ms  two questions to the resolver
   20 ms  both answers, SYN over IPv6
  270 ms  SYN over IPv4 too
  470 ms  connected over IPv4
  670 ms  encryption agreed (TLS 1.3)
  870 ms  first byte of the page

IPv6 needs   together   cut after 250   cut after 500   one after the other
    100 ms        100             100             100                   100
    200 ms        200             200             200                   200
    300 ms        300             450             300                   300
    400 ms        400             450             400                   400
    600 ms        450             450             700                   600
   1000 ms        450             450             700                  1000
     never        450             450             700                131200

head start   healthy IPv6: asked twice   broken IPv6: connected after
    100 ms   yes                         300 ms
    200 ms   no                          400 ms
    250 ms   no                          450 ms
    300 ms   no                          500 ms
   2000 ms   no                          2200 ms
```

Read three rows:

- **300 ms**: IPv4 has started at 250, but IPv6 answers at 300 and wins. A client that cuts the first try off after 250 ms throws this connection away and needs 450.
- **Never**: one after the other means 131,200 ms. The 131 seconds are what a current Linux waits for an answer to a SYN before it gives up.
- **Head start of 200 ms**, the last table: exactly as long as a healthy round trip from São Paulo. The smallest delay on the way makes curl open two connections here.

**The answers of the resolver race too.** If the A record comes first, a client should wait 50 ms more for the AAAA record before it starts with IPv4. The delay between two tries should never be less than 10 ms, better 100, and not more than 2 seconds. [[6]](#r6) Measurements of browsers show a gap here: Chrome and Firefox wait for both answers, until the resolver itself gives up on the slower one. If the resolver answers the A question late, a healthy IPv6 waits for it. [[26]](#r26)

A third version of the rule is being written. It adds HTTP/3, which opens its connection with UDP, to the race. On December 30, 2026, it's a draft and not a standard. [[44]](#r44)

<a id="hf-15"></a>
## `HF-15` IPv4 Header
<!-- Packets | Byte by byte | What the first 20 bytes of the old packet say -->
Every router on the way has to understand the first bytes of a packet. In IPv4 there are 20 of them, with twelve fields. Here is the packet with which Lasse's laptop opens the connection to Boris over IPv4, and behind it the same one over IPv6:

```text
$ python3 step2.py
IPv4, 60 bytes
  00  4500 003c 5b21 4000 4006 f30c c000 020a
  16  c633 6450 c738 01bb 3a7f 10c4 0000 0000
  32  a002 faf0 e3fd 0000 0204 05b4 0402 080a
  48  0a3c 5e10 0000 0000 0103 0307
IPv6, 80 bytes
  00  6002 c5d1 0028 0640 2001 0db8 0020 0000
  16  0000 0000 0000 0010 2001 0db8 0080 0000
  32  0000 0000 0000 0080 c738 01bb 3a7f 10c4
  48  0000 0000 a002 faf0 73fe 0000 0204 05a0
  64  0402 080a 0a3c 5e10 0000 0000 0103 0307
         IPv4             IPv6
version  4                6
header   20               40
payload  40               40
lives    64               64
inside   6                6
src      192.0.2.10       2001:db8:20::10
dst      198.51.100.80    2001:db8:80::80
check    f30c             none
```

![The 20 bytes of the IPv4 header in rows of four bytes: version 4 and length 5, DSCP and ECN, total length 0x3c, identification 5b21, flags 2, fragment offset 0, TTL 0x40, protocol 6, checksum f30c, then the two addresses](./figures/header4.svg)
*Figure 16: Five rows of four bytes. Only the last two are addresses. All values are those of the packet above, in hex.*

| Byte | Field | Here | What it's for |
|---:|---|---|---|
| 0 | version, header length | `45` | 4 = IPv4. 5 × 4 = 20 bytes of header, up to 60 with options |
| 1 | DSCP, ECN (one field in 1981, "type of service") | `00` | priority, and a mark for "the queue is getting full" |
| 2 to 3 | total length | `003c` | 60 bytes with everything |
| 4 to 7 | identification, flags, offset | `5b21 4000` | for packets that are cut into pieces on the way. `4000` says: don't cut |
| 8 | time to live (TTL) | `40` | 64. Each router takes 1 away, and at 0 the packet is thrown away. So nothing goes in circles forever |
| 9 | protocol | `06` | what's inside: 6 TCP, 17 UDP, 1 ICMP |
| 10 to 11 | header checksum | `f30c` | a number that shows damage in these 20 bytes |
| 12 to 19 | source, destination | `c000 020a`, `c633 6450` | 192.0.2.10, 198.51.100.80 |

**The checksum by hand**: add the ten pairs of bytes, with the checksum itself as 0.

```text
4500 + 003c + 5b21 + 4000 + 4006 + 0000 + c000 + 020a + c633 + 6450 = 30cf0
the overflow comes back in at the bottom:  0cf0 + 3 = 0cf3
turn every bit around:                     ffff - 0cf3 = f30c
```

How a router repairs this number in one addition, and which damage it misses, is in [Packet Encapsulation](../../network-models/packet-encapsulation/README.md#pa-13).

<a id="hf-16"></a>
## `HF-16` IPv6 Header
<!-- Packets |  | Why the header with four times the address is simpler than the old one -->
IPv6 has 40 bytes of header, and 32 of them are the two addresses. For everything else 8 bytes are enough, against 12 in IPv4. The designers took out what routers don't need. [[2]](#r2)

![The 40 bytes of the IPv6 header: version 6, traffic class, flow label, then payload length 0x28, next header 6, hop limit 0x40, and two large blocks of 16 bytes for the addresses](./figures/header6.svg)
*Figure 17: Eight fields, always in the same place. The two large blocks are 80 % of the header.*

| IPv4 field | In IPv6 | Why |
|---|---|---|
| version | the same 4 bits | the first thing every machine reads |
| header length | gone | the header always has 40 bytes |
| DSCP, ECN | traffic class | same meaning |
| total length | payload length | without the 40 bytes: `0028` = 40 bytes of TCP |
| identification, flags, offset | gone, in an extra header if needed | routers no longer cut packets, only the sender may |
| TTL | hop limit | says honestly what it always counted |
| protocol | next header | can also name an extra header that follows |
| header checksum | gone | Ethernet checks each cable, TCP and UDP the whole way. So a router changes one byte and has nothing to compute |
| options | gone, extra headers | the common case stays short |
| | **flow label**, 20 bits, new | a number that all packets of a connection share, so that a router that spreads load can keep them on one path without looking for ports [[15]](#r15) |

- **The end-to-end check became a duty.** TCP and UDP include both addresses in their checksum, so a packet that arrives at the wrong address is noticed. In IPv4 a UDP sender may leave the checksum out. In IPv6 it's required, with rare exceptions for tunnels. [[2]](#r2)
- **The TCP part differs too.** Compare the two dumps: `05b4` became `05a0`. That's the largest piece of data the laptop wants to receive, 1,500 - 20 - 20 = 1,460 bytes with IPv4 and 1,500 - 40 - 20 = 1,440 with IPv6. And `e3fd` became `73fe`, because other addresses went into the sum.
- **How an old router is protected**: a cable announces which kind of packet follows, `0800` for IPv4 and `86dd` for IPv6, before the packet begins. A device without IPv6 ignores the second kind. Ursula's line had nothing like it, so the fire station answered.

<a id="hf-17"></a>
## `HF-17` Extension Headers & Fragmentation
<!-- Packets |  | Why the extensible part of IPv6 is the part you shouldn't rely on -->
The idea was good: everything rare moves into extra headers that form a chain. "Next header" says 44 for a fragment, 43 for routing, 0 for options meant for the routers on the way (hop by hop), and at the end 6 for TCP. Since 2017 routers need to read those options only if they're set up to. [[2]](#r2)

In practice many networks throw such packets away, because a firewall has to walk through the chain to find the port. In August 2014 and June 2015 researchers sent packets with an extra header to the web servers of the most visited million sites, with similar results both times: [[14]](#r14)

| Extra header | Packets lost, 2014 and 2015 |
|---|---:|
| destination options, 8 bytes | 10.9 % |
| fragment | 28.3 % |
| hop-by-hop options, 8 bytes | 39.0 % |

In June 2023 APNIC, the registry for Asia, measured the other direction, from its servers to browsers. There about 30 % of the packets with small destination options were lost and 99.89 % of those with hop-by-hop options. Its own servers' provider was under suspicion, but servers of the University of Aberdeen lost 99.04 % too. [[57]](#r57) So the numbers depend on the path and the year, and the advice stays the same: **a protocol for the open internet must work without extra headers and without fragments.** Inside your own network they can be useful.

**What happens to a packet that's too big?** Nobody cuts it on the way. The router throws it away and sends the message "Packet Too Big" with the size that fits. If a firewall blocks this message, the connection opens (small packets), and hangs at the first full one. Every link must carry at least 1,280 bytes, so whoever sends no more than that is always safe. [[2]](#r2) The details are in [MTU & Fragmentation](../../network-models/mtu-fragmentation/README.md).

<a id="hf-18"></a>
## `HF-18` NAT64 Packet Translation
<!-- Packets |  | What Dagmar changes in Noor's packet, byte by byte -->
Noor's phone opens a connection to the shoemaker. Its packet goes to the invented address, and the translator writes a new one.

![Above, the two IPv6 addresses of Noor's packet. The last 4 of the 32 bytes hold c633:6421. Below, the two IPv4 addresses of the new packet. The destination is made of the same 4 bytes, the source is the translator's own address](./figures/nat64.svg)
*Figure 18: Of 32 bytes of address, 4 reach the shoemaker. Who called stands only in the translator's table.*

```text
$ python3 translate.py
shop 198.51.100.33 is 64:ff9b::c633:6421
from the phone, 64 bytes
  00  6002 c5d1 0018 063c 2001 0db8 0064 0000
  16  0000 0000 0000 0007 0064 ff9b 0000 0000
  32  0000 0000 c633 6421 c738 01bb 3a7f 10c4
  48  0000 0000 6002 faf0 309a 0000 0204 05a0
to the shop, 44 bytes
  00  4500 002c 0001 0000 3b06 1936 cb00 7140
  16  c633 6421 9c41 01bb 3a7f 10c4 0000 0000
  32  6002 faf0 4d74 0000 0204 05a0
book: 2001:db8:64::7 port 51000 <-> 203.0.113.64 port 40001
```

Line by line:

- **To**: the last four bytes of the IPv6 address, `c633 6421`, are copied. Nothing has to be looked up.
- **From**: the phone's 16 bytes don't fit into 4. The translator puts in its own address `cb00 7140` = 203.0.113.64 and the port `9c41` = 40,001, and writes the last line into its table. A port belongs to one phone's address and port, whichever server it talks to. [[9]](#r9) So one IPv4 address serves at most 65,535 such connections at a time in all, and as many for UDP. That's Dagmar's limited number of cords.
- **Hop limit** `3c` = 60 becomes TTL `3b` = 59, because the translator is a router.
- **Flags** are `0000`: a packet this small may be cut on the rest of the way. Above 1,260 bytes the translator writes `4000`, don't cut. [[12]](#r12)
- **The size** shrinks from 64 to 44 bytes, 20 less. In the other direction it grows by 20. TCP is safe here: the phone's SYN asks for at most 1,440 bytes of data (`05a0`), so the shop sends packets of at most 1,480, and they become 1,500. A UDP packet of 1,500 bytes would become 1,520. The translator has to tell the sender "too big, 1,480", and if a firewall swallows that message, the packets vanish.
- **The checksum of TCP** covers both addresses and the port, so it has to follow: `309a` becomes `4d74`. The translator doesn't add up the whole packet again. It takes the old addresses and the old port out of the sum and puts the new ones in, so data that was damaged before stays recognizable as damaged. For UDP it does the same. [[12]](#r12) The prefix helps: `0064` + `ff9b` = `ffff`, which counts as nothing in such a sum. Only the change of the sender is left to correct.

An entry for an open TCP connection must be kept for at least 2 hours and 4 minutes after the last packet, for UDP 5 minutes are the default and 2 the minimum. [[9]](#r9)

<a id="op-19"></a>
## `OP-19` Address Scanning
<!-- Operations | What the size changes | Why nobody can try all addresses, and why that protects less than it seems -->
Attackers find old servers by trying every address. With IPv6 that takes too long.

![Four lines on a logarithmic time axis. A network of 256 addresses takes 0.26 ms, a block /8 16.8 seconds, all of IPv4 71.6 minutes, one IPv6 network 585,000 years](./figures/scan.svg)
*Figure 19: A million tries per second. The time axis is logarithmic, or the last line wouldn't fit on any page. Computed by [`counts.py`](counts.py).*

```text
$ python3 counts.py
addresses with 32 bits:  4,294,967,296 = 0.54 per person
addresses with 128 bits: 3.4e+38, a number of 39 digits
one /64 holds 18,446,744,073,709,551,616 addresses = the old internet 4,294,967,296 times
networks /64 in 2000::/3: 2.3e+18, or 288 million per person
  a /24 of IPv4                                 256 addresses  0.26 ms
  a block /8 of IPv4                     16,777,216 addresses  16.8 seconds
  all of IPv4                         4,294,967,296 addresses  71.6 minutes
  one IPv6 network, /64  18,446,744,073,709,551,616 addresses  584.5 thousand years
...
```

By hand: 2^64 / 1,000,000 per second = 1.8 × 10^13 seconds, and a year has 31,557,600. That makes 584,542 years.

**It protects less than it seems**, because people don't choose at random. Servers are given `::1`, `::2` or `::80`, and those are tried first. Names stand in the DNS and in public lists of certificates. [[45]](#r45) Boris's server ends in `::80`: found at the 128th try. So hiding is no replacement for a firewall.

**The scan hurts even when it finds nothing.** For each unknown address the last router has to ask its network "who is this?" and remember that it's waiting for an answer. Somebody who sends packets to millions of addresses of one /64 can fill this table, and then real neighbors aren't found any more. [[46]](#r46) Routers limit these questions. For links between two routers a network of two addresses (/127) avoids the problem. [[54]](#r54)

<a id="op-20"></a>
## `OP-20` IPv6 Rate Limiting
<!-- Operations |  | Why a limit per address stops nobody, and which limit does -->
"Ten requests a minute per address" works with IPv4, because addresses are scarce. With IPv6 each customer has 18 billion billion of them, and a new one for every request costs nothing. So count networks and not addresses. [`step5.py`](build/step5.py) plays five crowds against three rules, all within one minute:

```text
$ python3 step5.py
let through                            sent  address      /64  careful
1 attacker, new address each time      1000     1000       10       10
1 attacker, 256 networks               1000     1000     1000      500
30 guests in one cafe                    30       30       10       10
256 homes of one provider               256      256      256      256
300 customers with IPv4                 300      300       10      300
```

Read it column by column:

- **Per address**: the attacker isn't stopped at all, 1,000 of 1,000.
- **Per /64**: the simple attacker gets 10. But a home connection has 256 such networks, and whoever uses them all gets everything through again. The last row is worse: 300 honest IPv4 customers got 10 requests in all. Behind a socket for both systems they all look like `::ffff:...`, and **the first 64 bits of that are zero for every one of them**. The rule has put all of IPv4 into one bucket.
- **Careful**: IPv4 addresses are unpacked first, then 10 per /64, and 500 per /48 on top. The strong attacker still gets 500, but no more than that.

Let's Encrypt, which gives out free certificates, has the same two layers for new accounts with another first one: 10 per single IP address and 500 per /48, both in three hours. [[28]](#r28) Against an attacker who changes addresses only its second layer works. Counting the first per /64 is the choice of this page.

**What it costs**: 30 guests in one café share a /64, and 20 of them are turned away. With IPv4 it's the same, since the café has one address for all. Where that hurts, count per account as soon as somebody has logged in, and use the address only before.

<a id="op-21"></a>
## `OP-21` IP Address Storage
<!-- Operations |  | The column with 15 characters, and what to use instead -->
Ursula's line took four digits of twelve and connected her with somebody else. Databases do the same. The longest IPv4 address, `255.255.255.255`, has 15 characters, so many tables have a column for exactly 15. If the database or the program cuts silently, this happens:

```text
$ python3 step3.py cut
198.51.100.80                      13 -> 198.51.100.80   right
255.255.255.255                    15 -> 255.255.255.255 right
2001:db8:20::10                    15 -> 2001:db8:20::10 right
2001:db8:20::5c2a:91ff             22 -> 2001:db8:20::5c WRONG: a valid address of somebody else
2001:db8:20:4:8d1f:5c2a:91ff:3e07  33 -> 2001:db8:20:4:8 broken: no address at all
```

**The fourth row is the dangerous one.** The cut address is a perfectly valid address of another host. If somebody blocks it, they block a stranger. And the test address of the third row fits exactly, so the test passed.

| Store it as | Size | Good for |
|---|---:|---|
| the database's own type, `inet` in PostgreSQL | 7 or 19 bytes [[33]](#r33) | nearly always: it checks, compares and knows networks |
| 16 raw bytes, IPv4 as `::ffff:...` | 16 | databases without such a type |
| text | up to 39 characters, 45 with a packed IPv4 address, more with `%en0` | logs that people read |

The same in PostgreSQL 17.10, with a table `logins` whose column `ip` is a `varchar(15)`. The empty lines are left out:

```text
SELECT '2001:DB8:20::5C2A:91FF'::inet = '2001:0db8:0020::5c2a:91ff'::inet AS same;
 same
------
 t
SELECT network(set_masklen('2001:db8:20:4:8d1f:5c2a:91ff:3e07'::inet, 64)) AS net;
        net
--------------------
 2001:db8:20:4::/64
INSERT INTO logins(ip) VALUES ('2001:db8:20::5c2a:91ff');
ERROR:  value too long for type character varying(15)
INSERT INTO logins(ip) VALUES ('2001:db8:20::5c2a:91ff'::varchar(15));
INSERT 0 1
SELECT ip FROM logins;
       ip
-----------------
 2001:db8:20::5c
SELECT '::ffff:192.0.2.10'::inet = '192.0.2.10'::inet AS same_client;
 same_client
-------------
 f
```

The third command is refused, which is good. The fourth one asks for the type itself, and then PostgreSQL cuts without a word: the fifth shows what's left. And the last answer is no: a packed IPv4 address is unpacked by your program before it's stored, or one customer has two addresses.

<a id="op-22"></a>
## `OP-22` IPv6 Firewalling
<!-- Operations |  | What protects a host that everybody can address -->
Behind a shared IPv4 address a home is hard to reach by accident: the router doesn't know who's meant by an unasked packet. Many people take that for a security feature. With IPv6 every lamp has an address of its own, and the side effect is gone.

What protected it was never the shared address. It was the router's memory of who had called whom, and that works with IPv6 as well: a **stateful firewall** lets answers in and unasked packets not. Recommendations for home routers describe such a filter for IPv6. [[16]](#r16) In a cloud the security group does it, see [IPv6 in a VPC](../../../cloud/cloud-networking/virtual-private-cloud/README.md#ia-12).

Three mistakes are common:

- **Only one list is filled.** Rules for IPv4 are maintained with care, and the IPv6 list says "allow everything" or "allow nothing". On a Linux server compare both: `iptables -S` and `ip6tables -S`, or use `nft`, whose table `inet` holds rules for both.
- **All ICMP is blocked**, as many learned it for IPv4. IPv6 needs it: "Packet Too Big", "Destination Unreachable" and the messages by which neighbors find each other must pass. [[47]](#r47)
- **The office blocks a site for IPv4 only.** Then it's blocked for some and open for others, depending on which system won the race.

<a id="op-23"></a>
## `OP-23` Dual-Stack Monitoring
<!-- Operations |  | How to find a broken half that Happy Eyeballs hides -->
Boris's wire was cut for three weeks, and nearly all customers were served. Mirela found it, because she called each number by itself. The standard itself warns: the race can hide it when IPv6 constantly fails, so operators should watch each system by itself from outside. [[6]](#r6)

**What people see**, if they see anything: "it's a bit slow today" (250 ms more for each new connection), "it works on my phone but not on my laptop", "it fails sometimes". Hardest hit are devices with IPv6 only and without 464XLAT, like Noor's phone: they can't use the A record, and the translator isn't asked, because there is an AAAA record. A phone with 464XLAT falls back as Lasse's laptop does.

```mermaid
flowchart TB
    A["curl -6 fails or hangs,<br/>curl -4 works"] --> B{"Does it<br/>connect?"}
    B -->|"refused<br/>at once"| C["The program doesn't<br/>listen on IPv6:<br/>ss -6 -tln"]
    B -->|"no answer"| D["Firewall, route or<br/>wrong AAAA record:<br/>dig AAAA, traceroute -6"]
    B -->|"connects,<br/>then hangs"| E["Large packets get lost:<br/>is Packet Too Big<br/>blocked?"]
    B -->|"connects,<br/>then 403 or 404"| F["Another configuration<br/>answers on IPv6:<br/>access list, virtual host"]
```

*Figure 20: Four faults that look alike from outside. Only the first two are caught by Happy Eyeballs. In the last two the connection stands, so it has already chosen.*

- **Ask as Mirela did: twice, and never let the tool choose.** Two checks per service, one with `-4` and one with `-6`, from outside your network, with an alarm for each. The machine that asks needs working IPv6 itself.
- **Ask for something large**, more than 1,500 bytes, or the third fault stays invisible.
- **Count the share.** Write down for each request which system it came over. If your share of IPv6 falls from 45 to 5 % within an hour and the number of requests stays the same, IPv6 is broken and Happy Eyeballs is covering it.
- **The first aid** is to take the AAAA record away. Clients follow when its lifetime is over, 300 seconds here. It helps Lasse, and Noor too: now her resolver writes a translated address again.

<a id="ex-24"></a>
## `EX-24` IPv4 Exhaustion
<!-- Thirty years | How it ran out | Where 4.3 billion addresses went -->
The internet has changed its basic protocol for everybody once. On January 1, 1983, the Arpanet, its predecessor, switched from an older protocol, NCP, to TCP/IP, whose IP is IPv4, and everybody had to do it on the same day. It had been prepared for years and "went surprisingly smoothly". [[30]](#r30) A list of hosts from May 1982 has 235 entries, one from August 1983 has 562. [[31]](#r31) That was the town with three thousand people.

![Gray metal front of an old network computer. Two rows of small switches and lamps, a round black knob labeled register, and a metal plate that says Interface Message Processor, developed for the Advanced Research Projects Agency by Bolt Beranek and Newman](./figures/imp.jpg)
*Figure 21: The front of an Interface Message Processor in the Computer History Museum. Machines like this passed on the packets of the Arpanet. A network of a few hundred hosts could be switched over in one day. Photo: Carlo Nardone from Roma, Italy, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0), [source](https://commons.wikimedia.org/wiki/File:Interface_Message_Processor_-_BBN_Arpanet_Router_-_Computer_History_Museum_%282007-11-10_23.06.56_by_Carlo_Nardone%29.jpg). Scaled down.*

The addresses were handed out in blocks of 2^24 = 16.8 million, 256 in all. The central list still shows the breweries of that time: block 12 AT&T, 17 Apple, 19 Ford, 53 Daimler, and about a dozen for the American military. [[17]](#r17)

![A falling staircase. In 1991, 221 blocks are free. By the end of 1995 119 are left, by 2005 66, by 2010 7, and on February 3, 2011, none](./figures/pool.svg)
*Figure 22: Blocks that hadn't been given away at the end of each year, by the dates in the central list. The big step in 1993 is partly bookkeeping: old blocks got their date in the list then, not when they were first used. Counted by [`pool.py`](pool.py).*

```text
$ python3 pool.py
256 blocks, 35 reserved, 221 to give away
year  given away  left at the end
1981           0   221
1995         102   119
2000          17   102
2005          36    66
2007          23    43
2009          17    26
2010          19     7
2011           7     0
last five: 102 to AFRINIC, 103 to APNIC, 104 to ARIN, 179 to LACNIC, 185 to RIPE NCC
```

One row by hand: 26 blocks were left at the end of 2009, 19 were given away in 2010, and 26 - 19 = 7. The seven of 2011 are two for Asia and then the last five, one for each regional registry.

Three things stretched the supply. Since 1993 networks have been cut to size instead of coming in three fixed sizes ([CIDR](../subnetting-cidr/README.md)). [Sharing one address](../private-addresses-nat/README.md) became normal. And the market moves unused blocks: 33.4 million addresses changed hands in 2025. [[20]](#r20) In January 2026, 3.69 billion addresses were allocated, 0.45 per person. [[20]](#r20)

<a id="ex-25"></a>
## `EX-25` IPv6 Adoption
<!-- Thirty years |  | Why it took until 2026 to reach half, and who's ahead -->
The first specification of IPv6 is from December 1995. [[32]](#r32) Seventeen years later 0.7 % of Google's users had it.

![A rising curve. Below 1 percent until 2012, 6.7 in 2015, 21 in 2018, 33 in 2021, 43 in 2024 and 47.5 in 2026](./figures/adoption.svg)
*Figure 23: Users who reach Google over IPv6, a mean per year. Until the addresses ran out nearly nothing happened. Data: Google, up to December 20, 2026, opened on December 30. [[21]](#r21)*

```text
$ python3 adoption.py
mean of the year: 2012 0.7 %, 2015 6.7 %, 2018 21.2 %, 2021 33.3 %, 2024 43.4 %, 2026 47.5 %
2026-11-23 to 2026-12-20: 48.0 % on weekdays, 50.7 % on Saturdays and Sundays
growth per year: 4.6 points from 2015 to 2020, 2.8 from 2021 to 2026
```

The curve is getting flatter, from 4.6 points a year to 2.8. And one number isn't the whole truth:

![Fourteen bars from December 7 to 20, 2026. Monday to Thursday lie between 47 and 48.4 percent, Friday to Sunday between 49.4 and 52.1](./figures/weekend.svg)
*Figure 24: On both weekends the share is over half. Same data as Figure 23, read by [`adoption.py`](adoption.py). A study of requests to Yahoo saw the same in 2016: on working days additional requests came from offices, and those were more likely to be IPv4 only. [[55]](#r55)*

- **Countries differ more than years.** APNIC measures every country. In the 30 days up to December 24, 2026, 86.0 % of the browsers it tested in France could use IPv6, 79.2 in India, 72.9 in Germany and 69.5 in the United States. [[27]](#r27) APNIC asks browsers through advertisements and weights the countries by their number of users, so its numbers don't have to agree with Google's. [[48]](#r48)
- **Phone networks went far early.** In 2018 T-Mobile USA stood at 93 %, India's Reliance Jio at 87 and Verizon Wireless at 84. [[56]](#r56) T-Mobile was running out of IPv4 addresses, as a [real case](#rc-27) tells.
- **Nobody gains by going first.** Whoever adds IPv6 still needs IPv4 for the rest, and saves nothing until the rest is gone. That's Boris's door.
- **An early shortcut did harm.** 6to4, a tunnel that switched itself on, failed so often that some providers of content held back their AAAA records. In 2015 its automatic form was taken out of use. [[49]](#r49)

<a id="rc-26"></a>
## `RC-26` The Last Five Blocks (IANA, 2011)
<!-- Real Cases | It happened | The day the central supply was empty -->
**What people saw.** On February 3, 2011, four organizations that look after the internet announced it in Miami: the central supply of IPv4 addresses was empty. [[18]](#r18)

**What happened inside.** The central list is kept by IANA. It gave blocks of 16.8 million addresses to five regional registries, and those gave smaller ones to providers and companies. Earlier in the same week two blocks, 33 million addresses, had gone to the registry for Asia and the Pacific. [[18]](#r18)

**The cause.** A rule that had been agreed on beforehand: as soon as only five blocks were left, each region got one. The two blocks for Asia triggered it. In the central list the last five are 102, 103, 104, 179 and 185. [[17]](#r17)

**What was changed.** For users nothing on that day. The regional registries still had supplies and ran out one after the other over the following years, and by the end of 2021 the old way of handing out addresses had ended everywhere. [[20]](#r20)

In the language of the scene: the exchange gave its last five bundles of numbers to the five quarters of the town, so that no quarter could take them all.

<a id="rc-27"></a>
## `RC-27` T-Mobile US Drops IPv4 on Phones (2014)
<!-- Real Cases |  | How a phone network took the old number away and kept old programs working -->
**What people saw.** As little as possible, that was the aim: programs that need IPv4 kept working. In 2014 T-Mobile in the United States had 8 million phones in its network that had only an IPv6 address. [[22]](#r22)

**What happened inside.** The company was running out of IPv4 addresses. It wanted to use a resolver with DNS64 and a translator, as Noor's provider does. Some programs didn't work that way, Skype and WhatsApp among them. [[22]](#r22)

**The cause** of such failures is the gap from [NAT64, DNS64 & 464XLAT](#tr-11): a program that connects to an IPv4 address directly, or opens a socket for IPv4 only, gets no translated address. [[11]](#r11)

**What was changed.** The phones got a small translator of their own, 464XLAT, which shows programs a pretended IPv4 address and sends their packets as IPv6. One of the authors of its specification worked at T-Mobile. After the launch 27 % of the traffic of these phones was IPv6 from end to end, and growing. [[11]](#r11)[[22]](#r22)

In the language of the scene: the telephone itself accepts four digits from people who can't do without, and puts Dagmar's eight in front.

<a id="rc-28"></a>
## `RC-28` Node.js Hangs Up Too Early (2024)
<!-- Real Cases |  | A Happy Eyeballs that ends the first try, and what that did to slow connections -->
**What people saw.** Programs with Node.js 20 failed with `ETIMEDOUT` when they connected to some servers, while curl reached the same servers without trouble. In August 2024 a user described how to repeat it every time: a computer without IPv6, and a distant server that has both addresses. [[24]](#r24)

**What happened inside.** Since version 20 Node.js tries several addresses by default, a setting called `autoSelectFamily`. The debug output of the report shows it: first the IPv4 address with a limit of 250 ms, because the resolver had named it first, then the IPv6 address. The answer over IPv4 took longer than 250 ms, so the try was ended. The last address was the IPv6 one, and this computer had no way there.

![A timeline with example values. Node.js sends its SYN over IPv4 at 0 ms. The answer would arrive at 300 ms. At 250 ms Node.js ends the try and turns to the IPv6 address, for which there is no way, and reports an error](./figures/node.svg)
*Figure 25: The healthy connection was 50 ms away. The report names no round trip, so the 300 ms are an example.*

**The cause.** The 250 ms are the same number as in the standard, with another meaning. There a **second try starts** after 250 ms and the first goes on. Here the **first try ended**. The function that runs when the time is up closes the connection and takes the next address. [[43]](#r43)

**What was changed.** In November 2025 version 25.2.0 doubled the limit to 500 ms. The commit says that the value should be looked at again once connections are tried in parallel as in RFC 8305. [[25]](#r25) That change came on October 5, 2026: the first try goes on while the second runs, and the first connection that stands wins. It's in the main line of the source code [[58]](#r58), but in no release by December 30, 2026: version 26.15.1, the newest, still closes the first try. [[43]](#r43) The older versions 22 and 24, which many companies use, still had the 250 ms on December 30, 2026. [[51]](#r51) There `net.setDefaultAutoSelectFamilyAttemptTimeout(1000)` in the program raises the limit. It makes a broken first way dearer in exchange.

In the language of the scene: the telephone hung up after five seconds, just as Boris was reaching for the receiver. Exercise 5 lets you run both kinds.

<a id="rc-29"></a>
## `RC-29` The AAAA Record Nobody Tested (2025)
<!-- Real Cases |  | A fault that was open for weeks, and an error page that came and went -->
Jens Link, a network consultant, has described two cases without naming the companies. [[50]](#r50)

**What people saw.** In the first, a user wrote in public that a site couldn't be reached over IPv6. A ticket had been open for four weeks. In the second, users of a web server for developers got "403 Forbidden", sometimes, and sometimes not.

**What happened inside.** In the first case the name had an AAAA record, but the connection over IPv6 didn't work. Browsers fell back to IPv4. In the second, IPv4 went through the company's protected tunnel (a VPN), and those addresses were on the list of allowed ones. IPv6 went past the tunnel through the normal internet connection, and those addresses weren't on it. Which one won the race changed from time to time.

**The cause.** For the first case Link names two possibilities, a missing firewall rule or a routing problem. It wasn't confirmed. In the second it was the access list together with a tunnel for one system only. Both servers accepted the connection or didn't, and that's all Happy Eyeballs looks at.

**What was changed.** Not public for the first case. Link's conclusions are that there was no monitoring from outside, at least not over IPv6, and that without Happy Eyeballs the support line would have been overrun.

In the language of the scene: the first is Boris's cut wire. In the second both lines work, but on the new one a doorman answers who doesn't know Lasse.

<a id="rc-30"></a>
## `RC-30` IPv6 Only Inside (Facebook, 2017)
<!-- Real Cases |  | How a company went without IPv4 inside while most of its users still had nothing else -->
**What people saw.** Nothing that the report mentions. In January 2017 Facebook reported that 99 % of the traffic inside its data centers was IPv6 and that half of its clusters had no IPv4 any more. Of the people who used Facebook, 15 % had IPv6. [[23]](#r23)

**What happened inside.** First all machines got both systems. Then new clusters were built with IPv6 only, and all programs had to learn it. The remaining 85 % of the users were still served, because the load balancers at the edge took their connections over IPv4 and passed the requests on over IPv6.

**The decision** that made it possible: the edge and the inside were treated as two questions, as in Figure 14. Only the load balancers kept a part of IPv4. The support for it was finished at the end of 2015. [[23]](#r23)

**What was planned.** To move the rest of the fleet and switch off the last IPv4 clusters "over the next few years". This report doesn't say when that was finished.

In the language of the scene: only the reception desk still has an old telephone. In the house everybody uses twelve digits.

# Build your own
You build the parts of this page in five steps: the two kinds of address, the two packets, the cut column, the race and the limit. Python 3.9 or later is enough. The files import each other, so put them into one folder.

<a id="by-31"></a>
## `BY-31` Parse & Print Addresses
<!-- Build Your Own | Step by step | An address is a number, and its spelling is only clothing -->
**Step 1.** The program turns text into a number and the number back into the one official spelling. It's strict: a second `::`, a group with five digits or a zero in front of an IPv4 number is refused. (`010` is 8 for some programs and 10 for others, and such differences have opened doors to attackers.)

```python
# Step 1: an address is a number. Read both spellings, print the one official spelling.
# Run: python3 step1.py, or python3 step1.py ADDRESS ADDRESS ...
import sys

DIGITS, HEX = "0123456789", "0123456789abcdefABCDEF"

def read4(text):
    parts = text.split(".")
    if len(parts) != 4:
        raise ValueError("IPv4 needs four numbers")
    number = 0
    for part in parts:
        if not part or len(part) > 3 or any(c not in DIGITS for c in part):
            raise ValueError("not a number from 0 to 255: " + repr(part))
        if int(part) > 255 or (len(part) > 1 and part[0] == "0"):
            raise ValueError("not a number from 0 to 255: " + repr(part))
        number = number * 256 + int(part)
    return number

def groups6(text):
    if text == "":
        return []
    groups = text.split(":")
    if "." in groups[-1]:                       # ::ffff:192.0.2.10
        low = read4(groups.pop())
        groups += ["%x" % (low >> 16), "%x" % (low & 0xffff)]
    for g in groups:
        if not 1 <= len(g) <= 4 or any(c not in HEX for c in g):
            raise ValueError("not a group of 1 to 4 hex digits: " + repr(g))
    return [int(g, 16) for g in groups]

def read6(text):
    if text.count("::") > 1 or ":::" in text:
        raise ValueError(":: may stand only once")
    if "::" in text:
        left, right = text.split("::")
        if "." in left:
            raise ValueError("dots only at the end")
        left, right = groups6(left), groups6(right)
        if len(left) + len(right) > 7:
            raise ValueError("no room left for ::")
        groups = left + [0] * (8 - len(left) - len(right)) + right
    else:
        groups = groups6(text)
        if len(groups) != 8:
            raise ValueError("IPv6 needs eight groups or ::")
    number = 0
    for g in groups:
        number = number * 65536 + g
    return number

def read(text):
    return (6, read6(text)) if ":" in text else (4, read4(text))

def show(version, number):
    if version == 4:
        return ".".join(str(number >> shift & 255) for shift in (24, 16, 8, 0))
    if number >> 32 == 0xffff:                  # an IPv4 address inside keeps its dots
        return "::ffff:" + show(4, number & 0xffffffff)
    groups = [number >> shift & 0xffff for shift in range(112, -1, -16)]
    best, length = 0, 1                         # a single zero group stays "0"
    for start in range(8):
        end = start
        while end < 8 and groups[end] == 0:
            end += 1
        if end - start > length:                # the first of the longest runs wins
            best, length = start, end - start
    words = ["%x" % g for g in groups]
    if length == 1:
        return ":".join(words)
    return ":".join(words[:best]) + "::" + ":".join(words[best + length:])

if __name__ == "__main__":
    for text in sys.argv[1:] or ["198.51.100.80", "2001:0DB8:0080:0:0:0:0:0080",
                                 "2001:db8:0:1:1:1:1:1", "::FFFF:c000:020a", "198.51.100", "2001:db8::1::2"]:
        try:
            version, number = read(text)
            print("%-28s IPv%d  %-22s %d" % (text, version, show(version, number), number))
        except ValueError as reason:
            print("%-28s refused: %s" % (text, reason))
```

```text
$ python3 step1.py
198.51.100.80                IPv4  198.51.100.80          3325256784
2001:0DB8:0080:0:0:0:0:0080  IPv6  2001:db8:80::80        42540766411437335361814657486016217216
2001:db8:0:1:1:1:1:1         IPv6  2001:db8:0:1:1:1:1:1   42540766411282592875351010504635121665
::FFFF:c000:020a             IPv6  ::ffff:192.0.2.10      281473902969354
198.51.100                   refused: IPv4 needs four numbers
2001:db8::1::2               refused: :: may stand only once
```

Look at the third row: a single zero group stays `0`. In the fourth an IPv4 address is packed into IPv6, and the official spelling shows it with dots. Try your own with `python3 step1.py` and one or more addresses.

**Step 2.** The same packet with both headers. New are the checksum, the two headers and `unpack`, which reads the first four bits and decides.

```python
# Step 2: the same first packet to Boris's shop, once behind each header.
# Run: python3 step2.py
from step1 import read4, read6, show

def checksum(data):
    total = sum(int.from_bytes(data[i:i + 2], "big") for i in range(0, len(data), 2))
    while total > 0xffff:
        total = (total & 0xffff) + (total >> 16)
    return total ^ 0xffff

def header4(src, dst, length, ttl=64, ident=0x5b21, flags=0x40):
    def build(check):
        return (bytes([0x45, 0]) + (20 + length).to_bytes(2, "big") + ident.to_bytes(2, "big")
                + bytes([flags, 0, ttl, 6]) + check.to_bytes(2, "big")
                + src.to_bytes(4, "big") + dst.to_bytes(4, "big"))
    return build(checksum(build(0)))

def header6(src, dst, length, hops=64, label=0x2c5d1):
    return ((6 << 28 | label).to_bytes(4, "big") + length.to_bytes(2, "big")
            + bytes([6, hops]) + src.to_bytes(16, "big") + dst.to_bytes(16, "big"))

def syn(src, dst, width, mss):                  # width: 4 or 16 bytes per address
    def build(check):
        return (bytes.fromhex("c73801bb 3a7f10c4 00000000 a002faf0") + check.to_bytes(2, "big")
                + bytes.fromhex("0000 0204") + mss.to_bytes(2, "big")
                + bytes.fromhex("0402080a 0a3c5e10 00000000 01030307"))
    pseudo = src.to_bytes(width, "big") + dst.to_bytes(width, "big") + bytes([0, 6, 0, 40])
    return build(checksum(pseudo + build(0)))

def packet4(src="192.0.2.10", dst="198.51.100.80"):
    src, dst = read4(src), read4(dst)
    return header4(src, dst, 40) + syn(src, dst, 4, 1460)

def packet6(src="2001:db8:20::10", dst="2001:db8:80::80"):
    src, dst = read6(src), read6(dst)
    return header6(src, dst, 40) + syn(src, dst, 16, 1440)

def unpack(p):                                  # the first four bits decide everything
    if p[0] >> 4 == 4:
        size = (p[0] & 15) * 4
        return dict(version=4, header=size, payload=int.from_bytes(p[2:4], "big") - size, lives=p[8],
                    inside=p[9], src=show(4, int.from_bytes(p[12:16], "big")),
                    dst=show(4, int.from_bytes(p[16:20], "big")), check="%04x" % int.from_bytes(p[10:12], "big"))
    if p[0] >> 4 == 6:
        return dict(version=6, header=40, payload=int.from_bytes(p[4:6], "big"), lives=p[7],
                    inside=p[6], src=show(6, int.from_bytes(p[8:24], "big")),
                    dst=show(6, int.from_bytes(p[24:40], "big")), check="none")
    raise ValueError("neither 4 nor 6")

def dump(p):
    for i in range(0, len(p), 16):
        print("  %02d  %s" % (i, " ".join(p[j:j + 2].hex() for j in range(i, min(i + 16, len(p)), 2))))

if __name__ == "__main__":
    four, six = packet4(), packet6()
    assert checksum(four[:20]) == 0             # a whole header adds up to ffff
    for p in (four, six):
        print("IPv%d, %d bytes" % (p[0] >> 4, len(p)))
        dump(p)
    a, b = unpack(four), unpack(six)
    print("%-8s %-16s %s" % ("", "IPv4", "IPv6"))
    for name in a:
        print("%-8s %-16s %s" % (name, a[name], b[name]))
```

Its output stands in [IPv4 Header](#hf-15). The checksum `f30c` is the one worked out by hand there.

<a id="by-32"></a>
## `BY-32` Compare & Cut Addresses
<!-- Build Your Own |  | Six spellings of one visitor, and a column that is too short -->
**Step 3.** One visitor, written in six ways. All six are correct.

```python
# Step 3: one address, many spellings. Then the column with 15 characters.
# Run: python3 step3.py, or python3 step3.py cut
import sys
from step1 import read, show

SPELLINGS = ["2001:db8:20::5c2a:91ff", "2001:DB8:20::5C2A:91FF", "2001:0db8:0020::5c2a:91ff",
             "2001:db8:20:0:0:0:5c2a:91ff", "2001:db8:20::0:5c2a:91ff", "2001:db8:20::92.42.145.255"]

def compare():
    print("as text:   ", len(set(SPELLINGS)), "different visitors")
    print("as numbers:", len({read(s) for s in SPELLINGS}), "visitor,", show(*read(SPELLINGS[0])))

def cut():
    for text in ["198.51.100.80", "255.255.255.255", "2001:db8:20::10", "2001:db8:20::5c2a:91ff",
                 "2001:db8:20:4:8d1f:5c2a:91ff:3e07"]:
        stored = text[:15]                      # a column VARCHAR(15) that cuts silently
        try:
            verdict = "right" if read(stored) == read(text) else "WRONG: a valid address of somebody else"
        except ValueError:
            verdict = "broken: no address at all"
        print("%-34s %2d -> %-15s %s" % (text, len(text), stored, verdict))

if __name__ == "__main__":
    cut() if sys.argv[1:] == ["cut"] else compare()
```

```text
$ python3 step3.py
as text:    6 different visitors
as numbers: 1 visitor, 2001:db8:20::5c2a:91ff
```

**Break it.** `python3 step3.py cut` stores addresses in a column with 15 characters. You've seen its output in [IP Address Storage](#op-21). Now change `15` to `39` and look for an address that still doesn't fit. (`0000:0000:0000:0000:0000:ffff:255.255.255.255` is a correct spelling and has 45. Store what `show` prints, and 39 are enough. An address with `%en0` may be longer too, and `read` refuses it.)

<a id="by-33"></a>
## `BY-33` Race Two Connections
<!-- Build Your Own |  | Happy Eyeballs in 40 lines, in six kinds of networks -->
**Step 4.** The connections are real and stay on your computer. Only the length of the way is played with a pause. The heart is `race`: start one try, wait for the first answer or for 250 ms, start the next, and keep all of them running.

```python
# Step 4: Happy Eyeballs. IPv6 first, and IPv4 too if there's no answer after 250 ms.
# Run: python3 step4.py, or python3 step4.py broken (healthy, slow, slower, refused, broken, dead)
# The connections are real, on this computer. Only the length of the way is played with a pause.
import asyncio, sys

HEAD_START, GIVE_UP = 0.25, 2.0
WAYS = {                       # seconds there and back, None: nobody ever answers
    "healthy": (0.2, 0.2), "slow": (0.3, 0.2), "slower": (0.6, 0.2),
    "refused": (0.2, 0.2), "broken": (None, 0.2), "dead": (None, None)}

async def attempt(address, port, way):
    if way is None:
        await asyncio.sleep(3600)
    await asyncio.sleep(way)
    return await asyncio.open_connection(address, port)

async def race(addresses, note, head_start=HEAD_START):
    waiting, running, winner = list(addresses), {}, None
    while winner is None and (waiting or running):
        if waiting:
            name, address, port, way = waiting.pop(0)
            note("ask over " + name)
            running[asyncio.ensure_future(attempt(address, port, way))] = name
        done, _ = await asyncio.wait(running, timeout=head_start if waiting else None,
                                     return_when=asyncio.FIRST_COMPLETED)
        for task in sorted(done, key=lambda t: running[t], reverse=True):   # IPv6 wins a tie
            name = running.pop(task)
            if task.exception():
                note(name + " refuses")          # no reason to wait any longer
            elif winner is None:
                winner = name
                note("connected over " + name)
                task.result()[1].close()
            else:
                task.result()[1].close()
    for task in running:
        note("stop asking over " + running[task])
        task.cancel()
    return winner

async def play(mode, verbose):
    async def greet(reader, writer):
        writer.close()
    clock, start, log = asyncio.get_running_loop().time, 0, []
    v4 = await asyncio.start_server(greet, "127.0.0.1", 0)
    v6 = await asyncio.start_server(greet, "::1", 0)
    port4, port6 = v4.sockets[0].getsockname()[1], v6.sockets[0].getsockname()[1]
    if mode == "refused":                       # the address is there, the program isn't
        v6.close()
        await v6.wait_closed()
    way6, way4 = WAYS[mode]
    def note(text):
        ms = int((clock() - start) * 1000 + 5) // 50 * 50       # full steps of 50 ms
        log.append((ms, text))
        if verbose:
            print("%5d ms  %s" % (ms, text))
    start = clock()
    try:
        winner = await asyncio.wait_for(
            race([("IPv6", "::1", port6, way6), ("IPv4", "127.0.0.1", port4, way4)], note), GIVE_UP)
    except asyncio.TimeoutError:
        winner = None
        note("give up")
    v4.close()
    v6.close()
    return winner, [ms for ms, text in log if text.startswith(("connected", "give"))][0], \
        "yes" if any(text == "ask over IPv4" for _, text in log) else "no"

if __name__ == "__main__":
    modes = sys.argv[1:] or list(WAYS)
    if any(m not in WAYS for m in modes):
        sys.exit("choose from: " + ", ".join(WAYS))
    if sys.argv[1:]:
        for mode in modes:
            asyncio.run(play(mode, True))
    else:
        print("IPv6 is   answered over  after    IPv4 was asked")
        for mode in modes:
            winner, ms, asked = asyncio.run(play(mode, False))
            print("%-9s %-14s %4d ms  %s" % (mode, winner or "nobody", ms, asked))
```

```text
$ python3 step4.py
IPv6 is   answered over  after    IPv4 was asked
healthy   IPv6            200 ms  no
slow      IPv6            300 ms  yes
slower    IPv4            450 ms  yes
refused   IPv4            400 ms  yes
broken    IPv4            450 ms  yes
dead      nobody         2000 ms  yes
```

```text
$ python3 step4.py broken
    0 ms  ask over IPv6
  250 ms  ask over IPv4
  450 ms  connected over IPv4
  450 ms  stop asking over IPv6
```

That's Lasse's call: 0, 250 and 450 ms are his 0, 5 and 9 seconds. Compare two rows of the table. "Refused" is faster than "broken", because a clear no comes after 200 ms and the second try starts at once. **A server that says no is better than one that says nothing.** And "dead" ends after 2 seconds only because `wait_for` stands around the race: without a limit of your own nobody ends it.

How exactly does it keep its times? Ten runs of each on an Apple M1 Max:

```text
$ python3 racebench.py
Python 3.15.3, Darwin arm64, 10 runs each
IPv6 is   won by  expected   median    fastest to slowest
healthy   IPv6      200 ms   202.6 ms  201.6 to 219.6 ms
slow      IPv6      300 ms   302.6 ms  300.9 to 302.8 ms
slower    IPv4      450 ms   454.7 ms  453.8 to 460.3 ms
broken    IPv4      450 ms   454.8 ms  454.6 to 481.7 ms
```

The medians lie 3 to 5 ms above the plan. That's the computer's own delay: waking up on time, opening a socket, finishing the handshake. The program doesn't split it. It says nothing about real networks, whose times are the played part here.

<a id="by-34"></a>
## `BY-34` Limit by Network
<!-- Build Your Own |  | A counter for /64 networks that doesn't lock out IPv4 -->
**Step 5.** Three rules for "ten per minute", from naive to careful.

```python
# Step 5: a limit of 10 requests a minute. Per what? All requests here fall into one minute.
# Run: python3 step5.py
from collections import Counter
from step1 import read, show

def whole(text):
    return [(read(text), 10)]

def by64(text):                                 # looks right, and isn't
    version, n = read(text)
    return [((version, n >> 64 if version == 6 else n), 10)]

def careful(text):
    version, n = read(text)
    if version == 6 and n >> 32 == 0xffff:      # ::ffff:192.0.2.10 is an IPv4 client
        version, n = 4, n & 0xffffffff
    if version == 4:
        return [((4, n), 10)]
    return [(("/64", n >> 64), 10), (("/48", n >> 80), 500)]

def passed(rule, requests):
    count, good = Counter(), 0
    for text in requests:
        limits = rule(text)
        if all(count[key] < limit for key, limit in limits):
            count.update(key for key, _ in limits)
            good += 1
    return good

HOME = read("2001:db8:20:100::")[1]             # a home with 256 networks, 2001:db8:20:100::/56
CROWDS = {
    "1 attacker, new address each time": [show(6, HOME + i) for i in range(1, 1001)],
    "1 attacker, 256 networks": [show(6, HOME + (i % 256 << 64) + i) for i in range(1000)],
    "30 guests in one cafe": [show(6, HOME + i) for i in range(30)],
    "256 homes of one provider": [show(6, read("2001:db8:30::1")[1] + (i << 72)) for i in range(256)],
    "300 customers with IPv4": ["::ffff:198.51.%d.%d" % (100 + i // 200, i % 200) for i in range(300)]}

if __name__ == "__main__":
    print("%-34s %8s %8s %8s %8s" % ("let through", "sent", "address", "/64", "careful"))
    for name, requests in CROWDS.items():
        print("%-34s %8d %8d %8d %8d" % (name, len(requests), *(passed(r, requests) for r in (whole, by64, careful))))
```

Its output stands in [IPv6 Rate Limiting](#op-20). It's a toy: it counts one minute and never forgets. A real limiter needs an end for each entry, or an attacker with endless networks fills its memory.

The other programs of this page print its tables: `race.py`, `counts.py`, `translate.py`, `pool.py` and `adoption.py`, and `racebench.py` measures the race. They lie next to the page and use the folder `build`.

<a id="by-35"></a>
## `BY-35` Exercises
<!-- Build Your Own |  | Five questions, from reading an address to repairing a client -->
All answers are in one program that uses the files of the five steps. Look at it after you've tried.

<details><summary>answers.py</summary>

```python
# The answers to the exercises, computed. Run: python3 answers.py 1 (to 5)
import asyncio, sys
from collections import Counter
from step1 import read, show
from step2 import packet4, packet6, checksum
import step4, step5

def one():
    print(show(*read("2001:0db8:0000:0000:00a0:0000:0000:0001")))

def two():                                      # one router further on
    four, six = bytearray(packet4()), bytearray(packet6())
    four[8] -= 1
    four[10:12] = bytes(2)
    four[10:12] = checksum(four[:20]).to_bytes(2, "big")
    six[7] -= 1
    for name, old, new in (("IPv4", packet4(), four), ("IPv6", packet6(), six)):
        print(name, "changed bytes:", ", ".join("%d (%02x to %02x)" % (i, o, n)
              for i, (o, n) in enumerate(zip(old, new)) if o != n))

def three():
    async def run(head_start):
        clock = asyncio.get_running_loop().time
        async def greet(reader, writer):
            writer.close()
        servers = [await asyncio.start_server(greet, host, 0) for host in ("::1", "127.0.0.1")]
        ports = [s.sockets[0].getsockname()[1] for s in servers]
        start = clock()
        winner = await step4.race([("IPv6", "::1", ports[0], 0.5), ("IPv4", "127.0.0.1", ports[1], 0.2)],
                                  lambda text: None, head_start)
        print("head start %d ms: %s after %d ms" % (head_start * 1000, winner, (clock() - start) * 1000 // 50 * 50))
        for s in servers:
            s.close()
    for head_start in (0.25, 0.35):
        asyncio.run(run(head_start))

def four():                                     # a limit per home too: 40 for each /56
    def homes(text):
        limits = step5.careful(text)
        version, n = read(text)
        return limits + ([(("/56", n >> 72), 40)] if len(limits) == 2 else [])
    for name, requests in step5.CROWDS.items():
        print("%-34s %4d of %d" % (name, step5.passed(homes, requests), len(requests)))

def five():                                     # the first try is ended, not kept
    async def cut(ways, limit):
        for i, way in enumerate(ways):
            last = i == len(ways) - 1
            try:
                await asyncio.wait_for(asyncio.sleep(way), None if last else limit)
                return "try %d answers" % (i + 1)
            except asyncio.TimeoutError:
                pass
    async def kept(ways, limit):
        tries = []
        for way in ways:
            tries.append(asyncio.ensure_future(asyncio.sleep(way)))
            done, _ = await asyncio.wait(tries, timeout=limit, return_when=asyncio.FIRST_COMPLETED)
            if done:
                return "try %d answers" % (tries.index(done.pop()) + 1)
        done, _ = await asyncio.wait(tries, return_when=asyncio.FIRST_COMPLETED)
        return "try %d answers" % (tries.index(done.pop()) + 1)
    async def run():
        clock = asyncio.get_running_loop().time
        for name, way in (("cut", cut), ("kept", kept)):
            start = clock()
            result = await way((0.3, 0.6), 0.25)
            print("%-5s %s after %d ms" % (name, result, (clock() - start) * 1000 // 50 * 50))
    asyncio.run(run())

if __name__ == "__main__":
    tasks = [one, two, three, four, five]
    if sys.argv[1:] not in [[str(i + 1)] for i in range(5)]:
        sys.exit("which one, 1 to 5?")
    tasks[int(sys.argv[1]) - 1]()
```

</details>

**1.** Write `2001:0db8:0000:0000:00a0:0000:0000:0001` as short as the rules allow.

<details><summary>Answer</summary>

```text
$ python3 answers.py 1
2001:db8::a0:0:0:1
```

There are two runs of two zero groups. Only one may become `::`, and if both are equally long, it's the first. `2001:db8:0:0:a0::1` is readable, but not the official spelling.

</details>

**2.** A router passes both packets of step 2 on. Which bytes change in each?

<details><summary>Answer</summary>

```text
$ python3 answers.py 2
IPv4 changed bytes: 8 (40 to 3f), 10 (f3 to f4)
IPv6 changed bytes: 7 (40 to 3f)
```

In IPv4 the counter goes down by 1, and the checksum has to follow: `f30c` becomes `f40c`. In IPv6 one byte changes and nothing has to be computed. (The frame around the packet is new in both cases.)

</details>

**3.** IPv6 needs 500 ms there and back, IPv4 200. Who wins with a head start of 250 ms? From which head start on would IPv6 win?

<details><summary>Answer</summary>

```text
$ python3 answers.py 3
head start 250 ms: IPv4 after 450 ms
head start 350 ms: IPv6 after 500 ms
```

IPv4 is connected after head start + 200 ms. IPv6 wins as soon as that's more than 500, so with a head start above 300 ms. The customer waits 50 ms longer for it: a longer head start buys a larger share of IPv6 with time.

</details>

**4.** The attacker with 256 networks still gets 500 requests through. All these networks lie in one /56. Add a limit of 40 per /56. Whom does it hurt?

<details><summary>Answer</summary>

The rule in `answers.py` is the careful one with a third key:

```python
    def homes(text):
        limits = step5.careful(text)
        version, n = read(text)
        return limits + ([(("/56", n >> 72), 40)] if len(limits) == 2 else [])
```

```text
$ python3 answers.py 4
1 attacker, new address each time    10 of 1000
1 attacker, 256 networks             40 of 1000
30 guests in one cafe                10 of 30
256 homes of one provider           256 of 256
300 customers with IPv4             300 of 300
```

The attacker is down to 40, and the 256 homes aren't touched, because each has its own /56. It would hurt where a provider gives each customer only a /64: then 256 customers share a /56 and also the 40 requests. Look at how the providers of your customers cut their blocks before you set such a limit.

</details>

**5.** Write a race that behaves as Node.js 20 does: end the first try after 250 ms, then start the second. Let the first way need 300 ms and the second 600. Compare with a race that keeps the first try.

<details><summary>Answer</summary>

```text
$ python3 answers.py 5
cut   try 2 answers after 850 ms
kept  try 1 answers after 300 ms
```

The first way was fine and needed 50 ms more. Ending it costs 250 + 600 = 850 ms instead of 300. With a second way that doesn't exist at all, as in the [real case](#rc-28), there's no connection. The difference is one line: `kept` leaves the first try in its list, `cut` ends it with `wait_for`.

</details>

# Reference
For looking things up.

<a id="rf-36"></a>
## `RF-36` What People Get Wrong
<!-- Reference | Look it up | Eight sentences that sound right -->
| People say | In truth |
|---|---|
| "IPv6 is IPv4 with longer addresses." | It's a second protocol. A host with only one of them can't talk to a host with only the other, except through a translator |
| "We have IPv6 now, so we need fewer IPv4 addresses." | Not with both systems on every machine. Only machines without IPv4 save an address |
| "It works, I tested it in the browser." | The browser may have fallen back. Test with `curl -6` |
| "Without NAT everything is open." | The firewall protects, not the shared address. It works with IPv6 too, if its IPv6 list is filled |
| "Nobody can find my server among 2^64 addresses." | Low numbers, names and certificates give it away |
| "I block the attacker's address." | They have 2^64 more. Block the /64, and watch the block above it |
| "IPv6 is faster." or "IPv6 is slower." | The header costs 1.4 % of the data. The rest depends on the path, and the two paths can differ in both directions |
| "IPv4 will be switched off soon." | Nobody can. In December 2026 about half of Google's users still came over IPv4 |

<a id="rf-37"></a>
## `RF-37` Formulas & Glossary
<!-- Reference |  | The sums and words of this page in one place -->
| Quantity | Formula | Here |
|---|---|---|
| addresses in a network | 2^(length of the address - number behind the slash) | /24 of IPv4: 2^8 = 256. /64 of IPv6: 2^64 |
| networks in a home's block | 2^(64 - number behind the slash) | /56: 2^8 = 256 |
| connected with Happy Eyeballs | the smaller of: round trip of IPv6, or head start + round trip of IPv4 | 250 + 200 = 450 ms |
| largest piece of TCP data | MTU - IP header - 20 | 1,460 and 1,440 bytes |
| translated address | 64:ff9b:: + the 32 bits of the IPv4 address | 64:ff9b::c633:6421 |

| Word | Meaning |
|---|---|
| A, AAAA | records in the DNS for an IPv4 and an IPv6 address |
| CLAT, PLAT | the translator in the phone and the one at the provider in 464XLAT |
| Dual stack | a host with both systems |
| GUA, ULA, link-local | global, company-wide and same-cable IPv6 addresses |
| Hop limit, TTL | the number of routers that a packet may still pass |
| Mapped address | an IPv4 address inside an IPv6 address, `::ffff:192.0.2.10` |
| MTU | the largest packet that a link takes |
| NAT64, DNS64 | the translator, and the resolver that sends IPv6-only devices to it |
| Prefix | the front part of an address, which names a network. `/64` is its length in bits |
| SLAAC | a device makes up its own IPv6 address from the network's prefix |

<a id="rf-38"></a>
## `RF-38` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | RFC 791, "Internet Protocol", September 1981 [link](https://www.rfc-editor.org/rfc/rfc791.txt) | `read` |
| <a id="r2"></a>2 | RFC 8200, "Internet Protocol, Version 6 (IPv6) Specification", July 2017 [link](https://www.rfc-editor.org/rfc/rfc8200.txt) | `read` |
| <a id="r3"></a>3 | RFC 4291, "IP Version 6 Addressing Architecture", February 2006 [link](https://www.rfc-editor.org/rfc/rfc4291.txt) | `read` |
| <a id="r4"></a>4 | RFC 5952, "A Recommendation for IPv6 Address Text Representation", August 2010 [link](https://www.rfc-editor.org/rfc/rfc5952.txt) | `read` |
| <a id="r5"></a>5 | RFC 6724, "Default Address Selection for Internet Protocol Version 6 (IPv6)", September 2012 [link](https://www.rfc-editor.org/rfc/rfc6724.txt) | `read` |
| <a id="r6"></a>6 | RFC 8305, "Happy Eyeballs Version 2: Better Connectivity Using Concurrency", December 2017 [link](https://www.rfc-editor.org/rfc/rfc8305.txt) | `read` |
| <a id="r7"></a>7 | RFC 8981, "Temporary Address Extensions for Stateless Address Autoconfiguration in IPv6", February 2021 [link](https://www.rfc-editor.org/rfc/rfc8981.txt) | `read` |
| <a id="r8"></a>8 | RFC 6052, "IPv6 Addressing of IPv4/IPv6 Translators", October 2010 [link](https://www.rfc-editor.org/rfc/rfc6052.txt) | `read` |
| <a id="r9"></a>9 | RFC 6146, "Stateful NAT64", April 2011 [link](https://www.rfc-editor.org/rfc/rfc6146.txt) | `read` |
| <a id="r10"></a>10 | RFC 6147, "DNS64", April 2011 [link](https://www.rfc-editor.org/rfc/rfc6147.txt) | `read` |
| <a id="r11"></a>11 | RFC 6877, "464XLAT: Combination of Stateful and Stateless Translation", April 2013 [link](https://www.rfc-editor.org/rfc/rfc6877.txt) | `read` |
| <a id="r12"></a>12 | RFC 7915, "IP/ICMP Translation Algorithm", June 2016 [link](https://www.rfc-editor.org/rfc/rfc7915.txt) | `read` |
| <a id="r13"></a>13 | RFC 6177, "IPv6 Address Assignment to End Sites", March 2011 [link](https://www.rfc-editor.org/rfc/rfc6177.txt) | `read` |
| <a id="r14"></a>14 | RFC 7872, "Observations on the Dropping of Packets with IPv6 Extension Headers in the Real World", June 2016 [link](https://www.rfc-editor.org/rfc/rfc7872.txt) | `read` |
| <a id="r15"></a>15 | RFC 6437, "IPv6 Flow Label Specification", November 2011 [link](https://www.rfc-editor.org/rfc/rfc6437.txt) | `read` |
| <a id="r16"></a>16 | RFC 6092, "Recommended Simple Security Capabilities in Customer Premises Equipment", January 2011 [link](https://www.rfc-editor.org/rfc/rfc6092.txt) | `read` |
| <a id="r17"></a>17 | IANA, "IPv4 Address Space Registry", opened on December 30, 2026 [link](https://www.iana.org/assignments/ipv4-address-space/ipv4-address-space.csv) | `read` |
| <a id="r18"></a>18 | ICANN, press release of February 3, 2011 [link](https://www.icann.org/en/system/files/press-materials/release-03feb11-en.pdf) | `read` |
| <a id="r19"></a>19 | AWS, "New: AWS Public IPv4 Address Charge + Public IP Insights", 2023 [link](https://aws.amazon.com/blogs/aws/new-aws-public-ipv4-address-charge-public-ip-insights/) | `read` |
| <a id="r20"></a>20 | Huston, "IP Addresses through 2025", ISP Column, January 2026 [link](https://www.potaroo.net/ispcol/2026-01/addr2025.html) | `read` |
| <a id="r21"></a>21 | Google, "IPv6 Adoption", data up to December 20, 2026 [link](https://www.google.com/intl/en/ipv6/statistics.html) | `read` |
| <a id="r22"></a>22 | Internet Society, "Case Study: T-Mobile US Goes IPv6-only Using 464XLAT", June 13, 2014 [link](https://www.internetsociety.org/resources/deploy360/2014/case-study-t-mobile-us-goes-ipv6-only-using-464xlat/) | `read` |
| <a id="r23"></a>23 | Rivkees, "Legacy support on IPv6-only infra", Facebook Engineering, January 17, 2017 [link](https://engineering.fb.com/2017/01/17/production-engineering/legacy-support-on-ipv6-only-infra/) | `read` |
| <a id="r24"></a>24 | Node.js issue 54359, "Happy eyeballs implementation times out prematurely", August 13, 2024 [link](https://github.com/nodejs/node/issues/54359) | `read` |
| <a id="r25"></a>25 | Node.js pull request 60334, "net: increase network family autoselection timeout to 500ms", merged on November 4, 2025 [link](https://github.com/nodejs/node/pull/60334), released in 25.2.0 [link](https://raw.githubusercontent.com/nodejs/node/v26.15.1/doc/changelogs/CHANGELOG_V25.md) | `read` |
| <a id="r26"></a>26 | "Analysing the state of Happy Eyeballs implementations", APNIC Blog, October 7, 2025 [link](https://blog.apnic.net/2025/10/07/analysing-the-state-of-happy-eyeballs-implementations/) | `read` |
| <a id="r27"></a>27 | APNIC Labs, IPv6 measurement per country as a time series, `capable_pc` of the 30-day mean on 2026-12-24: France [link](https://data1.labs.apnic.net/v6stats/v6economy/FR.json), India [link](https://data1.labs.apnic.net/v6stats/v6economy/IN.json), Germany [link](https://data1.labs.apnic.net/v6stats/v6economy/DE.json), United States [link](https://data1.labs.apnic.net/v6stats/v6economy/US.json) | `read` |
| <a id="r28"></a>28 | Let's Encrypt, "Rate Limits", opened on December 30, 2026 [link](https://letsencrypt.org/docs/rate-limits/) | `read` |
| <a id="r29"></a>29 | Linux 6.18, "IP Sysctl": `use_tempaddr`, `bindv6only` [link](https://docs.kernel.org/6.18/networking/ip-sysctl.html) | `read` |
| <a id="r30"></a>30 | Leiner et al., "A Brief History of the Internet", Internet Society [link](https://www.internetsociety.org/internet/history-internet/brief-history-internet/) | `read` |
| <a id="r31"></a>31 | RFC 1296, "Internet Growth (1981-1991)", January 1992 [link](https://www.rfc-editor.org/rfc/rfc1296.txt) | `read` |
| <a id="r32"></a>32 | RFC 1883, "Internet Protocol, Version 6 (IPv6) Specification", December 1995 [link](https://www.rfc-editor.org/rfc/rfc1883.txt) | `read` |
| <a id="r33"></a>33 | PostgreSQL 17, "Network Address Types" [link](https://www.postgresql.org/docs/17/datatype-net-types.html) | `read` |
| <a id="r34"></a>34 | AWS, "DNS64 and NAT64", VPC User Guide [link](https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateway-nat64-dns64.html) | `read` |
| <a id="r35"></a>35 | RFC 6598, "IANA-Reserved IPv4 Prefix for Shared Address Space", April 2012 [link](https://www.rfc-editor.org/rfc/rfc6598.txt) | `read` |
| <a id="r36"></a>36 | RFC 4193, "Unique Local IPv6 Unicast Addresses", October 2005 [link](https://www.rfc-editor.org/rfc/rfc4193.txt) | `read` |
| <a id="r37"></a>37 | RFC 9637, "Expanding the IPv6 Documentation Space", 2024 [link](https://www.rfc-editor.org/rfc/rfc9637.txt) | `read` |
| <a id="r38"></a>38 | RFC 4862, "IPv6 Stateless Address Autoconfiguration", September 2007 [link](https://www.rfc-editor.org/rfc/rfc4862.txt) | `read` |
| <a id="r39"></a>39 | NGINX, "Module ngx_http_core_module", `listen` [link](https://nginx.org/en/docs/http/ngx_http_core_module.html) | `read` |
| <a id="r40"></a>40 | Linux manual, `IPV6_V6ONLY`(2const) [link](https://man7.org/linux/man-pages/man2/IPV6_V6ONLY.2const.html) | `read` |
| <a id="r41"></a>41 | Go, package `net`, `Dialer.FallbackDelay`, opened on December 30, 2026 [link](https://pkg.go.dev/net) | `read` |
| <a id="r42"></a>42 | Python 3.15, "Event loop", `create_connection` [link](https://docs.python.org/3/library/asyncio-eventloop.html) | `read` |
| <a id="r43"></a>43 | Node.js 26.15.1, `lib/net.js` [link](https://raw.githubusercontent.com/nodejs/node/v26.15.1/lib/net.js), default of 500 ms in `src/node_options.h` [link](https://raw.githubusercontent.com/nodejs/node/v26.15.1/src/node_options.h) | `read` |
| <a id="r44"></a>44 | IETF, "Happy Eyeballs Version 3", draft 06, opened on December 30, 2026 [link](https://datatracker.ietf.org/doc/draft-ietf-happy-happyeyeballs-v3/) | `read` |
| <a id="r45"></a>45 | RFC 7707, "Network Reconnaissance in IPv6 Networks", March 2016 [link](https://www.rfc-editor.org/rfc/rfc7707.txt) | `read` |
| <a id="r46"></a>46 | RFC 6583, "Operational Neighbor Discovery Problems", March 2012 [link](https://www.rfc-editor.org/rfc/rfc6583.txt) | `read` |
| <a id="r47"></a>47 | RFC 4890, "Recommendations for Filtering ICMPv6 Messages in Firewalls", May 2007 [link](https://www.rfc-editor.org/rfc/rfc4890.txt) | `read` |
| <a id="r48"></a>48 | Michaelson, "Google hits 50% IPv6", APNIC Blog, April 28, 2026 [link](https://blog.apnic.net/2026/04/28/google-hits-50-ipv6) | `read` |
| <a id="r49"></a>49 | RFC 7526, "Deprecating the Anycast Prefix for 6to4 Relay Routers", May 2015 [link](https://www.rfc-editor.org/rfc/rfc7526.txt) | `read` |
| <a id="r50"></a>50 | Link, "IPv6 is hard", APNIC Blog, March 11, 2025 [link](https://blog.apnic.net/2025/03/11/ipv6-is-hard/) | `read` |
| <a id="r51"></a>51 | Node.js, `src/node_options.h` of the lines 22 [link](https://raw.githubusercontent.com/nodejs/node/v22.x/src/node_options.h) and 24 [link](https://raw.githubusercontent.com/nodejs/node/v24.x/src/node_options.h), opened on December 30, 2026 | `read` |
| <a id="r52"></a>52 | RFC 5737, "IPv4 Address Blocks Reserved for Documentation", January 2010 [link](https://www.rfc-editor.org/rfc/rfc5737.txt) | `read` |
| <a id="r53"></a>53 | RFC 7454, "BGP Operations and Security", February 2015, section 6.1.3 [link](https://www.rfc-editor.org/rfc/rfc7454.txt) | `read` |
| <a id="r54"></a>54 | RFC 6164, "Using 127-Bit IPv6 Prefixes on Inter-Router Links", April 2011 [link](https://www.rfc-editor.org/rfc/rfc6164.txt) | `read` |
| <a id="r55"></a>55 | Strowes, "Diurnal and Weekly Cycles in IPv6 Traffic", Applied Networking Research Workshop 2016 [link](https://ar5iv.labs.arxiv.org/html/1607.05183) | `read` |
| <a id="r56"></a>56 | Internet Society, "State of IPv6 Deployment 2018", June 6, 2018 [link](https://www.internetsociety.org/resources/doc/2018/state-of-ipv6-deployment-2018/) | `read` |
| <a id="r57"></a>57 | Huston, "A further update on IPv6 extension headers", APNIC Blog, June 23, 2023 [link](https://blog.apnic.net/2023/06/23/a-further-update-on-ipv6-extension-headers/) | `read` |
| <a id="r58"></a>58 | Node.js pull request 66229, "net: race family autoselection attempts", merged on October 5, 2026 [link](https://github.com/nodejs/node/pull/66229) | `read` |
