<!-- NW-11.02 | deep | M -->
# TCP/IP Model
`NW-11.02` [Networking](../../README.md) › Network Foundations › Network Models · about 66 minutes

The internet asks almost nothing of its middle: carry one packet toward an address, and forget it. Order, completeness and memory live in the two computers at the ends. This page shows why that works, what each of the four layers promises to the one above it, and what happens when machines in the middle know more than they should. After it you can say for any function where it belongs, and find a fault layer by layer instead of guessing.

**Needs**: no other page. **Leads to**: [Packet Encapsulation](../packet-encapsulation/README.md), [OSI Model](../osi-model/README.md), [IPv4 & IPv6](../../ip-addressing/ipv4-ipv6/README.md), [Three-Way Handshake](../../tcp/three-way-handshake/README.md), [QUIC](../../udp-quic/quic/README.md), [End-to-End Argument](../../../distributed-systems/fundamental-limits/end-to-end-argument/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">A Novel on 300 Postcards</a></td><td>How a novel arrives whole through a mail that loses cards</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">The Helpful Carrier</a></td><td>How a station that knows too much stops the next good idea</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Four Layers</a></td><td>The same division of work in every computer that is online</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 18 minutes</td></tr>
    <!-- Layers -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Layers</h3>
    <h8>Who does what</h8></td>
    <td nowrap><code>LA-04</code></td><td><a href="#la-04">Layer Promises</a></td><td>What each layer guarantees to the one above, and what it leaves out</td></tr>
    <tr><td nowrap><code>LA-05</code></td><td><a href="#la-05">IP over Any Link</a></td><td>Why one simple packet format runs over fiber, radio and pigeons</td></tr>
    <tr><td nowrap><code>LA-06</code></td><td><a href="#la-06">TCP/IP vs OSI</a></td><td>How four layers and seven fit together, and what "layer 7" means</td></tr>
    <tr><td nowrap><code>LA-07</code></td><td><a href="#la-07">Middleboxes & Layer Violations</a></td><td>Where the model is broken on purpose, what for, and what it costs</td></tr>
    <!-- Finding Faults -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Finding Faults</h3>
    <h8>A use every day</h8></td>
    <td nowrap><code>FA-08</code></td><td><a href="#fa-08">Layer-by-Layer Troubleshooting</a></td><td>How a single error message tells you which layers still work</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 26 minutes</td></tr>
    <!-- End Hosts -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>End Hosts</h3>
    <h8>Where the memory lives</h8></td>
    <td nowrap><code>EH-09</code></td><td><a href="#eh-09">One Lost Packet, Seen by Everyone</a></td><td>What router, kernels and program know at each moment of a loss</td></tr>
    <tr><td nowrap><code>EH-10</code></td><td><a href="#eh-10">Protocol Demultiplexing</a></td><td>How four small numbers lead a packet to one program out of hundreds</td></tr>
    <tr><td nowrap><code>EH-11</code></td><td><a href="#eh-11">Connection State Placement</a></td><td>How many bytes each of the 16 machines keeps for one connection</td></tr>
    <tr><td nowrap><code>EH-12</code></td><td><a href="#eh-12">Fate Sharing</a></td><td>Why a connection survives a router's death but not its own computer's</td></tr>
    <tr><td nowrap><code>EH-13</code></td><td><a href="#eh-13">End-to-End Checks</a></td><td>Why 15 perfect links still don't deliver a correct novel</td></tr>
    <tr><td nowrap><code>EH-14</code></td><td><a href="#eh-14">Loss Repair by Layer</a></td><td>How long each layer needs to notice and repair a loss</td></tr>
    <!-- Protocol Evolution -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Protocol Evolution</h3>
    <h8>Why change is hard</h8></td>
    <td nowrap><code>PE-15</code></td><td><a href="#pe-15">Ossification</a></td><td>Why a new transport doesn't cross the public internet</td></tr>
    <tr><td nowrap><code>PE-16</code></td><td><a href="#pe-16">Encrypted Transport Headers</a></td><td>How QUIC takes away what the middle could get used to</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What it looks like when it goes wrong</h8></td>
    <td nowrap><code>RC-17</code></td><td><a href="#rc-17">Amazon S3: One Bit Without a Check</a></td><td>A storage service that checked the data of its customers, but not its own notes</td></tr>
    <tr><td nowrap><code>RC-18</code></td><td><a href="#rc-18">TLS 1.3: The New Protocol That Dresses as the Old One</a></td><td>Why a message that means 1.3 says 1.2 on the outside</td></tr>
    <tr><td nowrap><code>RC-19</code></td><td><a href="#rc-19">QUIC: One Bit in the Open</a></td><td>How a single visible bit was enough for a firewall to break connections</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 12 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Learn by doing</h8></td>
    <td nowrap><code>BY-20</code></td><td><a href="#by-20">A Mail & Two Clerks</a></td><td>A network that loses packets, and the transport that hides it</td></tr>
    <tr><td nowrap><code>BY-21</code></td><td><a href="#by-21">A Check at the Ends & a Helpful Carrier</a></td><td>What only the application can check, and what the middle can destroy</td></tr>
    <tr><td nowrap><code>BY-22</code></td><td><a href="#by-22">Another Link</a></td><td>The same transport over real packets, without a changed line</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Exercises</a></td><td>From a longer way to a design that Egon can't break</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-24</code></td><td><a href="#rf-24">What People Get Wrong</a></td><td>Sentences that sound right, and what's true instead</td></tr>
    <tr><td nowrap><code>RF-25</code></td><td><a href="#rf-25">Glossary</a></td><td>Host, router, middlebox and the other words of this page</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A novel leaves an island on postcards. No computer needed.

<a id="id-01"></a>
## `ID-01` A Novel on 300 Postcards
<!-- The Idea | A scene | How a novel arrives whole through a mail that loses cards -->
Astrid lives on an island and has written a novel of 300 pages. Bertil, her editor, works in a city five days away. The only way there is the mail, and this mail takes no parcels. Nothing larger than a postcard goes into its bags, so each page travels alone.

It promises very little, too. A card usually arrives. Now and then one falls into the harbor. Now and then card 40 overtakes card 12, because it caught an earlier train. On the way there are 14 mail stations, and none of them keeps a list. If a card is gone, nobody at the mail knows it.

![A small white motor boat comes in to a floating landing stage below a dark forest of firs. A few people wait on the stage](./figures/mail-boat.jpg)
*Figure 1: A mail boat arrives. What it carries, for whom and how much of it is still missing isn't the boat's business. Photo: BorealFox, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Here_comes_the_mail_boat!.jpg). Scaled down.*

Two people make it work anyway, one at each end:

- **Konrad**, next door to Astrid, copies every page onto a card. He writes the publisher's address on it, and a number: 1 to 300. He keeps each page until he knows that it has arrived.
- **Elsa** sits at the mail desk of the publisher. She lays the cards out by number. Bertil only gets pages from her that have no gap before them.

Konrad starts with ten cards. When Elsa's answer says that all ten are there, he sends the next twenty.

![Comic in five pictures. On day 10 Konrad sends cards 11 to 30 and keeps the pages. On day 12 card 17 falls into the harbor, and the station doesn't notice. On day 15 Elsa has 16 and 18 to 30 and says that 17 is missing. On day 20 Konrad hears of it and copies page 17 again. On day 25 the second copy of 17 arrives and Bertil gets pages 17 to 30](./figures/novel.svg)
*Figure 2: Card 17 is lost on day 12. The gap is noticed on day 15, by the only person who can see it, and closed on day 25.*

Look at who knows what. Station 7, in whose harbor card 17 lies, knows nothing about it. Elsa sees the gap, because the cards have numbers. Konrad can close it, because he has kept the page. And Bertil never hears of the trouble. He only notices that pages 17 to 30 came late and all at once.

**That's the whole trick: the middle forgets, and the ends remember.** It sounds like a weakness, and it's the reason why this mail can carry anything. The stations carry chess moves, recipes and birthday wishes in the same bag as the novel. Nobody had to explain novels to them. And if a station burns down, no novel is lost with it, because none was ever kept there. The cards take another way, and Konrad copies what's missing.

<a id="id-02"></a>
## `ID-02` The Helpful Carrier
<!-- The Idea |  | How a station that knows too much stops the next good idea -->
At station 1, on the mainland, works Egon, and Egon wants to help. Again and again he has seen cards on which rain had washed the page number away. Those are useless, he thinks, and throws them out. For that he has learned what a proper card looks like: its page number has digits.

For years nobody notices. Then Astrid writes a very long novel. Konrad and Elsa agree on a new way to number: aab, aac, aad and so on. Three digits are enough for 999 pages, three letters for 17,575.

![Comic in three pictures. Egon lets card 017 pass and throws a card without a number into the trash. Konrad starts to number with letters, and Elsa knows about it. Egon doesn't know such cards and throws all of them away, so Elsa's shelf stays empty](./figures/egon.svg)
*Figure 3: Both ends know the new way. The cards still don't arrive, because somebody in the middle had learned the old one.*

Konrad sends everything once more. Everything disappears once more. Neither he nor Elsa has made a mistake, and neither of them knows that Egon exists. He has never promised to look at page numbers, so nobody could ask him before changing them.

Konrad's way out is simple. The mail also carries envelopes, if they aren't larger than a card, and has done so for years. So he puts every card into one, and writes only the address on the outside.

![Konrad hands over a closed envelope with the address. Egon sees an envelope and lets it pass. Elsa takes out the card aar with page 17](./figures/envelopes.svg)
*Figure 4: What Egon can't read he can't hold on to. From now on Konrad and Elsa can change their numbers whenever they like.*

The envelope isn't only there to keep a secret. It keeps the middle from learning habits that nobody can change afterwards.

<a id="id-03"></a>
## `ID-03` Four Layers
<!-- The Idea |  | The same division of work in every computer that is online -->
A computer that's online divides its work in the same way. A photo, a message or a film is cut into small pieces, the **packets**. Each packet travels alone, like a postcard, and may get lost. Your phone and the computer at the other end number them, ask and repeat. The machines between them only read the address.

The four kinds of work have names, and together they're called the **TCP/IP model**:

![Four rows. Astrid and Bertil correspond to programs, the application layer. Konrad and Elsa to operating systems, the transport layer. The 14 mail stations to routers, the internet layer. Boat, bicycle and train to Wi-Fi, cable and fiber, the link layer](./figures/same.svg)
*Figure 5: Each layer uses the one below it and doesn't know how that one does its job. Astrid has never seen the boat.*

| Word | On the island | In plain words |
|---|---|---|
| Packet | a postcard | a small piece of data with an address, which travels alone |
| Layer | one kind of helper | a part of the work that can be done, and exchanged, without knowing the others |
| Link | boat, bicycle, train | whatever carries a packet to the next machine: Wi-Fi, a cable, a satellite |
| Router | a mail station | a machine that reads the address of a packet and passes it on |
| Internet Protocol, IP | the rule for how an address is written on a card | the one format that all machines on the way understand |
| Transport | Konrad and Elsa | the part of your device that numbers, asks and repeats |
| Application | Astrid and Bertil | the program that you use, and its partner on the other side |
| Middlebox | Egon | a machine on the way that reads more than the address |

**Where the picture stops being true.** Five days there are a tenth of a second here: one day in the story stands for 20 thousandths of a second. Astrid has Konrad for herself, while the part of your phone that plays Konrad works for dozens of programs at once. Real layers also wrap their pieces into each other, like letters in letters. That's the story of [Packet Encapsulation](../packet-encapsulation/README.md). And envelopes aren't a perfect answer: a few networks refuse those as well.

**Where you've met it.** You leave the house while a song is playing, and your phone changes from Wi-Fi to the mobile network. The boat has become a train, and the music app was never rewritten for either. When a video stops for a second and then goes on without a missing picture, a packet may have been late, and somebody asked for it again. And if an app works at home but not in a hotel, you may have met Egon.

**In one breath.** The internet only promises to try to carry small pieces of data to an address. The two devices at the ends number the pieces, notice what's missing and send it again. That's why the middle can stay simple and carry anything, and why it causes trouble when it starts to have opinions about what it carries.

What exactly does each layer promise, and how does knowing it help you when something doesn't work?

# Level 2: How it works
The novel is now a file, and nobody writes by hand any more. Astrid's laptop stands in São Paulo, the publisher's server in Frankfurt. Between them are 14 routers.

The words that this level needs:

- **Kernel**: the core of an operating system. It runs all programs and is the only part that talks to the network card. Konrad and Elsa are two kernels.
- **Client and server**: the program that asks, and the program that waits for others to ask.
- **Byte**: room for one plain letter. A **header** is the group of bytes that a layer puts in front of the data, for its counterpart on the other side.
- **Check value**: a small number computed from the data and sent along. If a bit is damaged on the way, it usually doesn't fit any more.
- **IP address**: the number of a machine, such as `198.51.100.80`. The city and street on the card.
- **Route**: one line in the memory of a router, such as "addresses that begin with 198.51.100 go to router 5".
- **Port**: a number from 0 to 65,535 that names one program on a machine. The desk at the publisher. Web servers wait at port 80, or at 443 if the connection is encrypted.
- **TCP**: the transport that numbers, confirms and repeats. **UDP** is the other common transport: it adds ports and a check value, and nothing else. **QUIC** is a newer, encrypted transport that travels inside UDP.
- **Round trip**: the time from a question to its answer, there and back. Ten days for Konrad, 200 ms for the laptop.
- **Frame**: a packet together with the header of the link that is carrying it right now.
- **Socket**: the thing in the kernel through which a program sends and receives, like an open file.
- **Connection**: what two kernels have agreed to remember about each other while they talk with TCP.
- **HTTP**: the language in which browsers and web servers ask and answer.
- **TLS**: encrypts what two programs say to each other. The "s" in `https`.
- **DNS**: finds the IP address that belongs to a name.
- **Firewall**: decides which packets may pass. Router 1 is one, and so it plays Egon.
- **Proxy**: a go-between. It takes your connection and opens one of its own to the server.
- **Balancer**: a machine in front of many equal servers. It gives each new connection to one of them.
- **Certificate**: the paper with which a server proves in TLS that the name belongs to it.
- **NAT**: a router that writes its own address over those of the devices behind it, as nearly every home router does.

![A laptop and a server with four layers each, and routers 1 and 14 between them with two. Application and transport talk directly from end to end, internet and link from each machine to the next](./figures/parts.svg)
*Figure 6: Dashed lines are conversations between two equals. Nobody between them takes part.*

The way of the novel, once through all layers:

1. Astrid's program asks DNS for the address of the publisher, then hands 434,400 bytes to its kernel.
2. The kernel's TCP cuts them into 300 pieces of 1,448 bytes, numbers them and keeps a copy of each.
3. IP writes the two addresses in front and asks: which machine is next? That's router 1.
4. The link, here Wi-Fi, carries the packet to router 1.
5. Router 1 reads the address, chooses the next machine and passes the packet on. So do the other 13.
6. In Frankfurt the kernel puts the pieces in order, confirms them, and asks again for what's missing.
7. The publisher's program reads one unbroken row of 434,400 bytes. It can't tell that there ever were packets.

## Reference path
These values stay the same down to the last program. The way is long on purpose, so that waiting can be seen, and the losses are those of an ordinary line.

| Parameter | Value | Origin |
|---|---|---|
| Ends | client 192.0.2.10, port 51000; server 198.51.100.80, port 80, so without encryption and readable | set |
| Machines | client, 14 routers, server: 16 machines with 15 links between them | set |
| Router 1 | the company's own, also a firewall that tracks connections (Linux) | set |
| Router 14 | in front of the server, also a balancer that spreads connections over servers (Linux) | set |
| There and back, narrowest link | 200 ms, 1 Gbit/s | set |
| Largest packet, loss | 1,500 bytes, 0.1 % of the packets at random | set |
| The novel | 300 pages of 1,448 bytes = 434,400 bytes in 300 packets | set, calc |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. At 0.1 % loss, 0.3 of 300 packets get lost on average, and 0.999³⁰⁰ = 74 % of all novels lose none (**calc**).

<a id="la-04"></a>
## `LA-04` Layer Promises
<!-- Layers | Who does what | What each layer guarantees to the one above, and what it leaves out -->
Bertil may rely on Elsa, and Elsa may not rely on the boat. A layer is defined by exactly that: what it promises upward, and what it expects from below. What it leaves out matters more than what it promises, because somebody above has to do it.

| Layer | Promises to the layer above | Leaves out |
|---|---|---|
| Link: Ethernet, Wi-Fi, fiber | carries a packet to a direct neighbor and throws away what was damaged on that stretch | everything behind the neighbor; that it arrives |
| Internet: IP | tries to bring one packet to any address in the world | arrival, order, "only once", undamaged data, that the sender is who it claims to be |
| Transport: TCP | all bytes, in order, each once. Or an error, after a while | that the program has understood them; where a message ends; secrecy; how long it takes |
| Transport: UDP | the right program, and a check of the data | everything else, like IP |
| Between them and the program: TLS | nobody on the way reads or changes the text, and the server is the right one | who talks to whom and how much; that the connection stays open |
| Application: HTTP, DNS, your code | whatever your users were told | nothing. What's still missing here is missing for good |

- **The last column is a list of duties.** TCP doesn't say whether the publisher has saved the novel. So the server program has to say it in its own answer ("saved, 300 pages"), and the client has to wait for that answer.
- **TCP has no messages.** Two calls that write 100 bytes each can arrive as one read of 200. HTTP therefore says how long its text is. How, is in [HTTP/1.1](../../http-versions/http-1-1/README.md).
- **The promise of TCP has an "or" in it.** If nothing gets through, it gives up with an error after minutes. An error doesn't say how much had arrived.

Each layer also lives somewhere, and belongs to somebody. That decides how fast it can change:

| Layer | Where it lives | Who can change it | Where you set something |
|---|---|---|---|
| Link | network card, switch, access point | whoever owns the cable or the radio | the largest packet it takes, called MTU: `ip link set eth0 mtu 1450` |
| Internet | kernel of the ends, every router | network teams and providers, all of them for a new format | which way leads where: `ip route add ...`, the route tables of a cloud |
| Transport | kernel of the two ends. QUIC: a library in the program | whoever runs both ends, if the middle lets it pass | how it repeats and how much it keeps in memory: options of a socket, or for the whole machine `sysctl net.ipv4.tcp_...` |
| Application | your program | you, today | time limits, retries, headers |

**What the division costs.** Layers that know nothing of each other do some work twice. Before the first question, TCP asks "are you there?" and waits for the answer: 200 ms. Then TLS exchanges its keys: another 200 ms. Only then the question itself goes there and the answer comes back, the third 200 ms. So the first byte is here after 600 ms. QUIC does both greetings in one round trip and needs 400 ([Three-Way Handshake](../../tcp/three-way-handshake/README.md)). The headers cost a few percent of each full packet ([Packet Encapsulation](../packet-encapsulation/README.md)).

Sources: [[1]](#r1)[[2]](#r2)

<a id="la-05"></a>
## `LA-05` IP over Any Link
<!-- Layers |  | Why one simple packet format runs over fiber, radio and pigeons -->
Boat, bicycle, dog sled: the card is the same. That's possible because a card asks so little of whoever carries it.

![Old black and white photo. A person stands behind a sled that four dogs pull over a snowy lake](./figures/dogsled.jpg)
*Figure 7: A mail carrier with a dog team at Canoe Lake in Canada. The mail in the sled is the same as in a truck. Photo: Gordon W. Powley, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Mail_Carrier_dogsledding_team,_Canoe_Lake_%28I0002744%29.tif). Scaled down.*

David Clark, one of the architects of the internet, wrote the list down in 1988. A network has to carry a packet of reasonable size, perhaps 100 bytes. It has to do so with reasonable but not perfect reliability, and it needs some form of address. [[2]](#r2) No order, no memory, no promise of speed.

![An hourglass. On top web, mail, calls, games and video, below them TCP and UDP, in the narrow middle only IP, below it Ethernet, Wi-Fi and mobile networks, and at the bottom fiber, copper, radio, satellite, sea cable and pigeon](./figures/waist.svg)
*Figure 8: Everything above and everything below can be exchanged, because all of it meets in one simple format.*

- **What it saves**: 5 kinds of programs over 6 kinds of lines would need 5 × 6 = 30 adaptations. With one format in the middle it's 5 + 6 = 11 (**calc**).
- **What it costs**: the one piece that everybody shares can hardly be replaced. IPv6, the successor of IPv4, was specified in 1995, and about half of Google's users reach it that way in 2026. [[11]](#r11) The story is in [IPv4 & IPv6](../../ip-addressing/ipv4-ipv6/README.md).
- **How small may a link be?** A packet of 68 bytes has to pass every link of IPv4 in one piece [[3]](#r3), one of 1,280 bytes every link of IPv6. If a radio link can only send smaller pieces, it has to cut the packet and put it together again on the other side, without IP noticing. [[4]](#r4)
- **The joke that's true**: a document of 1 April 1990 describes IP over carrier pigeons, with "high delay, low throughput, and low altitude service". [[5]](#r5) It's a joke, but nothing in IP forbids it.
- **The result**: 80,244 separate networks were visible to each other on 22 December 2026. [[6]](#r6) They share no owner, no technology and no speed, only this format.

**When it isn't enough.** A link that loses 10 % of its packets satisfies IP and ruins TCP, which takes loss as a sign of a full line and slows down. That's why Wi-Fi and mobile networks repeat lost pieces by themselves. IP doesn't ask for it, the programs above do.

<a id="la-06"></a>
## `LA-06` TCP/IP vs OSI
<!-- Layers |  | How four layers and seven fit together, and what "layer 7" means -->
Engineers say "layer 4" and "layer 7", and the model of this page has only four. The numbers come from another model, OSI, which has seven.

![Four boxes of TCP/IP beside seven of OSI. Application covers 7, 6 and 5. Transport is 4, internet is 3, link covers 2 and 1](./figures/osi.svg)
*Figure 9: The middle fits exactly. At the top and at the bottom, OSI cuts finer.*

- **TCP/IP describes what was built.** The names application, transport, internet and link stand in the rules for internet computers of 1989, RFC 1122. It compares only the top with OSI: its application layer does the work of OSI's layers 7 and 6. That it takes in layer 5 as well is how engineers use it today. The same document says that "strict layering is an imperfect model". [[1]](#r1)
- **OSI describes a plan.** A standards body defined seven layers first [[7]](#r7), and protocols were to follow. The numbers have survived, its protocols mostly haven't.
- **Layers 5 and 6** (keeping a conversation, forms of data) have no protocols of their own in practice. Your program or a library in it does that work.
- **No packet contains a layer number.** "Layer 4 balancer" means: it reads ports and doesn't read the text. "Layer 7" means: it reads the HTTP request. That can be tested, so ask for it when somebody uses the numbers.
- **Disputed cases**: TLS sits between 4 and 7. ARP asks in the local network "which network card has this IP address?", and so belongs to 2 and 3. BGP is how the networks of the world tell each other which addresses can be reached through them. It serves layer 3 and runs as a program over TCP. The argument over numbers is worth nothing, the question "what does it read, what does it keep?" is.

The seven layers one by one are in [OSI Model](../osi-model/README.md).

<a id="la-07"></a>
## `LA-07` Middleboxes & Layer Violations
<!-- Layers |  | Where the model is broken on purpose, what for, and what it costs -->
Egon isn't a villain. Nearly every machine that breaks the rules does something that somebody needed. The rule is that the middle reads up to the internet layer. These read further:

![A table drawn as bars. A switch reads the link header, a router also the internet header. NAT, firewall and layer 4 balancer read the transport header too. A proxy that ends TLS reads everything. A line marks that transport and above belong to the ends](./figures/depth.svg)
*Figure 10: The farther a box reads to the right, the more it can do, and the more can break when the ends change something.*

| Who breaks the rule | What for | The price |
|---|---|---|
| NAT rewrites addresses **and ports** | many devices share one address | nobody outside can start a connection, and only known transports pass ([Private Addresses & NAT](../../ip-addressing/private-addresses-nat/README.md)) |
| A firewall remembers connections | lets answers in, and strangers not | its memory can be full or forget a quiet connection |
| A layer 4 balancer chooses a server by the ports | one address for a hundred servers | if its choice changes, connections break |
| A proxy ends TCP and TLS and starts new ones | caching, checking, choosing by the web address | the "end" is now the proxy: its "received" doesn't mean that the server has it |
| A network card does work of TCP: it cuts 64 KB from the kernel into packets and computes the check values | the processor handles one large piece instead of 45 small ones | the card has to know TCP. A new transport starts without that help |
| A tunnel puts a whole packet, with all its headers, into another packet as its data (VPN) | a private network across a public one | less room per packet, and two layers of each kind |
| QUIC runs the transport inside the program, on top of UDP | change without waiting for kernels and boxes | the work of the kernel in every program, and more processor time |

- **TLS isn't a violation, but it fits nowhere.** It needs the ordered row of bytes from TCP and gives the program the same row, protected. Seen from TCP it's the application, seen from the program it's transport. So it can't protect what lies below it. A forged packet with TCP's "end this at once" (RST) can still cut the connection, if the forger hits the number of the byte that TCP expects next. Nobody can read or change the text, only stop it.
- **Three questions before you put a box into the way**: Which header does it read? What must it remember? What happens to running connections when it restarts? If the answer to the second is "nothing", the third is easy.
- **When a box is right**: if one place has to decide for many ends, or the ends belong to somebody else. A company can't repair a thousand devices tonight, but it can close a port. When it's wrong: if the ends could do it themselves.

Sources: [[8]](#r8)[[9]](#r9)

<a id="fa-08"></a>
## `FA-08` Layer-by-Layer Troubleshooting
<!-- Finding Faults | A use every day | How a single error message tells you which layers still work -->
No answer from the publisher for three weeks. Does the boat still run? Is the address right? Is somebody at the desk? Is Bertil on vacation? Whoever asks in this order finds the fault. Whoever writes the novel again doesn't.

The nice thing about layers: **if one works, all layers below it work too**, at least for this packet on this way. So you don't start at the cable. You start in the middle, with a connection to the port, and one answer rules out half of all causes.

```mermaid
flowchart TB
  A["Does the name give<br/>an address?"] -- no --> A1["DNS, or a typing error"]
  A -- yes --> B["Does the port accept<br/>a connection?"]
  B -- "refused" --> B1["The machine was reached.<br/>No program at this port"]
  B -- "silence" --> B2["Lost on the way or dropped:<br/>firewall, route, address,<br/>server too busy"]
  B -- yes --> C["Does TLS succeed?"]
  C -- no --> C1["Certificate, version,<br/>or no TLS at this port"]
  C -- yes --> D["Does the program answer?"]
  D -- "silence, or end" --> D1["The program hangs, crashes,<br/>or full packets get lost"]
  D -- "error 4xx, 5xx" --> D2["The way to this program<br/>is fine. Read its logs"]
```
*Figure 11: Four questions, from the name to the program. Each answer names a layer, and the layers below it are cleared.*

`faults.py` builds five broken servers on your own computer and shows what a client sees:

```text
$ python3 faults.py
what is broken                        what the client sees                        works up to
nobody listens on the port            ConnectionRefusedError                      internet
the program hangs                     connected, then silence for 1 s             transport
the program closes without a word     connection closed, 0 bytes                  transport
TLS spoken to a port without TLS      TLS error: WRONG_VERSION_NUMBER             transport
the program has a bug                 HTTP/1.1 500 Internal Server Error          application
```

The same with `curl`, which nearly every system has. The number is what it reports when it ends, and `echo $?` typed right after it shows it: [[10]](#r10)

| `curl -v` says | Number | What still works | Ask next |
|---|---:|---|---|
| Could not resolve host | 6 | nothing is known about the way yet | `dig publisher.example`: is it the name, or the DNS server? |
| Connection refused | 7 | link and internet, there and back | on the server: `ss -ltn`, does somebody listen at this port and address? |
| Connection timed out | 28 | unknown | `tcpdump` on the server: does the question arrive, and does an answer leave? No question: the way there. Question without an answer: the server's own firewall, or a full queue. Both: the way back |
| TLS error | 35, 60 | transport | is it the right port? Which certificate comes? |
| Empty reply from server | 52 | transport | logs of the server: did the program crash? |
| 502 or 504 | 0 | everything up to a proxy | start again **at the proxy**, with the same four questions |

- **Refused and silent are opposites.** "Refused" is an answer: somebody has read your packet and said no. It comes back after one round trip. Silence means that a packet or its answer disappeared, and it costs you the whole time limit.
- **Silence can also come from a busy server.** If its program accepts new connections too slowly, their queue fills up, and Linux drops the next ones without a word. [[19]](#r19) On the server `ss -ltn` shows it: `Recv-Q` has reached `Send-Q`. More is in [Three-Way Handshake](../../tcp/three-way-handshake/README.md).
- **`ping` proves less than people think.** It asks the internet layer with a small packet. If it works, the port can still be closed and full packets can still be too large ([Packet Encapsulation](../packet-encapsulation/README.md) has that case). If it fails, perhaps only `ping` is blocked.
- **The answer may come from somebody else.** Firewalls can send "refused" in the name of a server. A balancer accepts the connection before it has talked to any server at all. So "connected" proves the way to the first machine that ends TCP, not to yours.
- **Look at both ends.** A trace on the client shows that no answer came. Only a trace on the server shows whether the question arrived.

The tools have pages of their own: [Ping & Traceroute](../../network-troubleshooting/ping-traceroute/README.md), [Connection Tables](../../network-troubleshooting/connection-tables/README.md), [Request Timing](../../network-troubleshooting/request-timing/README.md).

What does each machine really know at the moment when a packet gets lost? And who still notices if a packet arrives with the wrong text?

# Level 3: Under the hood
The same novel, with times in milliseconds and sizes in bytes. The machines run Linux 6.18 on 64-bit processors with default settings (set).

| Machine or part | Value | Origin |
|---|---|---|
| Socket: what a kernel remembers of a TCP connection | 3,200 bytes | [[14]](#r14) |
| Entry of the firewall in router 1 | 248 bytes, stored in 256 | [[15]](#r15), calc |
| Entry of the balancer in router 14 | 288 bytes, stored in 320 | [[16]](#r16), calc |
| Damage on a link, for the sums in End-to-End Checks | 1 packet in 10,000 per link | set |
| Damage in the memory of a router, for the same sums | 1 packet in 100,000 per router | set |

<a id="eh-09"></a>
## `EH-09` One Lost Packet, Seen by Everyone
<!-- End Hosts | Where the memory lives | What router, kernels and program know at each moment of a loss -->
Here is card 17 again, now as packet 17. One day in the story is 20 ms. Watch the box of router 7: it's the place where the loss happens, and the only one where nothing ever changes except a counter.

![Animation in eight steps. The sender keeps copies of 11 to 30. Router 7 drops packet 17 and keeps nothing. The receiver's kernel gives 11 to 16 to the program and waits with 18 to 30. After 500 ms the second copy of 17 arrives and the program gets 17 to 30 at once](./figures/loss.svg)
*Figure 12: Three machines, three kinds of knowledge. Times and states come from `loss_trace.py`.*

```text
$ python3 loss_trace.py
  ms  day  what happens                              sender keeps  router 7   receiver holds  program has
   0    0  packets 1 to 10 leave                     10 copies     0 dropped  0 bytes         nothing
 100    5  1 to 10 arrive                            10 copies     0 dropped  0 bytes         1-10
 200   10  10 confirmed, 11 to 30 leave              20 copies     0 dropped  0 bytes         1-10
 247   12  router 7 drops 17                         20 copies     1 dropped  0 bytes         1-10
 300   15  11 to 16 and 18 to 30 arrive              20 copies     1 dropped  18,824 bytes    1-16
 400   20  three behind the gap: 17 again            14 copies     1 dropped  18,824 bytes    1-16
 500   25  17 arrives, 14 packets go up at once      14 copies     1 dropped  0 bytes         1-30
 600   30  all 30 confirmed                          0 copies      1 dropped  0 bytes         1-30
```

- **0 to 200 ms**: TCP begins with ten packets, because it doesn't know the way yet. Each confirmation allows more, so twenty follow.
- **247 ms**: router 7 is 7/15 of the way. Its queue is full, or a cable has damaged the packet. The router sends no message to anyone. It couldn't even say whose packet it was, a moment later.
- **300 ms**: the receiver's kernel holds 13 packets = 18,824 bytes that it may not hand over. The promise "in order" is paid for with this memory and with this waiting. What other streams in the same connection suffer from it is in [Head-of-Line Blocking](../../tcp/head-of-line-blocking/README.md).
- **400 ms**: the answer says "I have everything up to 16, and also 18 to 30". Three packets behind the gap are enough for the sender to call 17 lost. It still has the copy.
- **500 ms**: 14 packets = 20,272 bytes go up in one piece. The program sees a pause of 200 ms and no gap.

A second loss of 17 would cost more time, but not another mechanism. The timers for all cases are in [Retransmission](../../tcp/retransmission/README.md).

**Try to move the knowledge into the middle**, and the price shows. If each router repeated what the next link loses, it would have to keep a copy of everything on its way: at 13.3 ms there and back per link and 1 Gbit/s that's 1.67 MB, and 167 MB at 100 Gbit/s (**calc**). And the ends would still have to check, for the reason in [End-to-End Checks](#eh-13).

<a id="eh-10"></a>
## `EH-10` Protocol Demultiplexing
<!-- End Hosts |  | How four small numbers lead a packet to one program out of hundreds -->
A server receives one stream of frames for all its programs. How does packet 17 find the publisher's? Each layer reads one small number, takes its header off and hands the rest to whom the number names. This is packet 17 as it arrives in Frankfurt, with the bytes that decide:

```text
$ python3 packet.py
layer       bytes     value                    what it decides
link           0-5    00 00 5e 00 53 80        is this frame for my card?
link          12-13   08 00                    0800: hand it to the IPv4 code
internet      30-33   c6 33 64 50              198.51.100.80: that's me, don't pass it on
internet      23-23   06                       6: hand it to the TCP code
internet      26-29   c0 00 02 0a              192.0.2.10, the sender. TCP uses it too:
transport     34-35   c7 38                    from there, port 51000 ...
transport     36-37   00 50                    ... to port 80: this one connection
transport     38-41   3b 9b 24 81              byte 23,169 of the stream: page 17
application 66-1513  Page 17. The sea was qui...
```

| Number | Size | If nobody claims it |
|---|---:|---|
| EtherType, bytes 12 and 13 | 16 bits | frame dropped, no message |
| Protocol, byte 23 | 8 bits | dropped, and a message "protocol unreachable" goes back |
| Port of UDP | 16 bits | dropped, and a message "port unreachable" goes back |
| Two addresses and two ports of TCP | 96 bits | "reset" (RST) goes back: that's the "connection refused" of Level 2 |

- **The numbers are the only glue between the layers.** IP doesn't know what TCP is. It knows that number 6 belongs to a function that somebody has registered.
- **A port isn't a connection.** Ten thousand clients all talk to port 80 of the same server, and the four numbers together tell them apart. How the kernel finds the right one is in [Sockets & Ports](../../tcp/sockets-ports/README.md).
- **A message can be missing.** Many firewalls throw a packet away without a word. Then the client can't tell "no such port" from "no such machine".
- Where every single byte sits is in [Packet Encapsulation](../packet-encapsulation/README.md).

Sources: [[1]](#r1)[[12]](#r12)

<a id="eh-11"></a>
## `EH-11` Connection State Placement
<!-- End Hosts |  | How many bytes each of the 16 machines keeps for one connection -->
"The middle forgets" is easy to say. Here is the count, machine by machine, for one connection.

![Sixteen bars. Laptop and server keep 3,200 bytes each, router 1 with its firewall 256, router 14 with its balancer 320, and routers 2 to 13 nothing](./figures/state.svg)
*Figure 13: Memory for one quiet connection. While data is under way, the two ends also hold the data itself.*

| Machine | What it keeps | Bytes | A million connections (**calc**) |
|---|---|---:|---:|
| Client and server | the TCP socket: numbers, timers, how fast it may send | 3,200 [[14]](#r14) | 3.2 GB |
| Client | every byte that isn't confirmed yet | up to 434,400 here | |
| Server | bytes behind a gap, or not yet read by the program | up to 434,400 here | |
| Router 1, firewall | the four numbers in both directions, highest sequence numbers, a timer | 256 [[15]](#r15) | 256 MB |
| Routers 2 to 13 | nothing | 0 | 0 |
| Router 14, balancer | who asked, which server got it, a timer | 320 [[16]](#r16) | 320 MB |

[`nf_conn.c`](nf_conn.c) counts the 248 bytes of the firewall's entry and [`ip_vs_conn.c`](ip_vs_conn.c) the 288 of the balancer's: the compiler accepts the copied structures only if the sizes are right. Linux rounds both up to whole blocks of 64. (The help text of the balancer still says 128 bytes.) The size of the socket was printed for the source tree that became Linux 6.18. A kernel built with fewer options needs less.

- **Plain routers do have a memory**, but none of connections. They hold routes, about 1.1 million for IPv4 [[6]](#r6), and packets for a few milliseconds. A billion new connections cost them nothing.
- **That's why the core scales and the edge doesn't.** A firewall is sized by connections, a plain router by packets.
- **A table can be full.** By default Linux allows at most 262,144 entries, and fewer on a machine with less than 4 GB of memory. [[17]](#r17) So router 1 can't hold a million before somebody raises `nf_conntrack_max`. When the table is full, the packets of new connections are dropped, while the links are almost idle. Compare `nf_conntrack_count` with the limit.
- **Forgetting takes long, and is sometimes too fast.** Linux keeps the entry of a quiet TCP connection for 432,000 s = 5 days. [[17]](#r17) The standard for NAT asks for at least 2 hours and 4 minutes [[18]](#r18), and clouds have much shorter limits ([Private Addresses & NAT](../../ip-addressing/private-addresses-nat/README.md)). If the entry is gone, both ends still believe in the connection. A NAT then can't tell any more to which device an arriving packet belongs, and doesn't deliver it. What a firewall without NAT does is in the next topic.

<a id="eh-12"></a>
## `EH-12` Fate Sharing
<!-- End Hosts |  | Why a connection survives a router's death but not its own computer's -->
If station 7 burns down, the novel goes on. If Konrad's house burns down, it doesn't, but then nobody is left who would send it. Clark called this rule **fate sharing**: the memory of a connection may only be lost together with the machine that needs it. [[2]](#r2)

| What dies while the novel is on its way | What happens to the connection |
|---|---|
| Router 5, plain | after seconds or minutes the packets take another way, TCP repeats what was lost, the novel arrives |
| Router 1, firewall, restarts with an empty table | Linux by default picks up a connection from the middle [[17]](#r17). With NAT it can't: nobody knows any more which device had which port |
| Router 14, balancer, replaced | breaks by default: Linux's balancer makes an entry only for the first packet of a connection (SYN) [[16]](#r16). By the kernel's description it can survive if the old one has sent its table to the new one in time. By default an entry is sent only at the third packet of a connection, so the youngest are missing. [[30]](#r30) Not tried for this page |
| Laptop or server | gone, with everything that would have needed it |

- **How long TCP waits**: Linux repeats an unconfirmed packet 15 times by default, which takes at least 924.6 s, about 15 minutes. [[19]](#r19) A shorter break is only a pause, if the program is as patient.
- **The alternative was known.** In other networks each switch on the way kept every connection. To survive a dead switch they would have needed copies of that memory, and copies protect only against as many failures as there are copies.
- **It was the first wish on a list.** Below the main goal, to connect existing networks, Clark names seven more, in order. First comes that communication goes on when networks or routers fail. Last comes that somebody can count who has used what. [[2]](#r2) Memory at the ends serves the first and makes the last hard.
- **The rule works for services too.** Keep the state of a request where its user is, in the request itself or in a database, and any server in the middle can be replaced.

<a id="eh-13"></a>
## `EH-13` End-to-End Checks
<!-- End Hosts |  | Why 15 perfect links still don't deliver a correct novel -->
Suppose every boat, every bicycle and every train checks its cards and has damaged ones copied again. Then nothing can go wrong. Or can it? Between two trips the card lies at a station, and there no trip checks it.

[`end_to_end.py`](end_to_end.py) sends the novel over 15 links. Every link adds a check value (a CRC) when a packet leaves, and tests it when it arrives. Router 7 has bad memory: it flips one bit in 3 packets, and swaps two pairs of bytes in 2 others.

```text
$ python3 end_to_end.py
packets 300, link checks 4,500
errors seen by a link CRC         0
errors seen by the TCP checksum   3
wrong letters in the saved novel  8
SHA-256 equal: False
```

- **All 4,500 link checks passed.** Router 7 computed a fresh and correct CRC over text that was already wrong.
- **TCP found the 3 flipped bits** and had them sent again. It missed the 2 swaps: its check value is a sum, and a sum doesn't care about the order. 2 swaps × 4 bytes = 8 wrong letters (**calc**).
- **Only the fingerprint over the whole novel** (SHA-256), made by the program that knows what a novel is, tells that something is wrong.

This really happened. At MIT a machine between two networks swapped a pair of bytes about once per million bytes, while it copied data from one part of its memory to another. The programmers knew that the network checked each link, and trusted it. Source files of an operating system were damaged one after the other, and their owners had to compare them with old printouts by hand. Saltzer, Reed and Clark tell it in the paper of 1984 that gave this idea its name, the **end-to-end argument**. [[12]](#r12)

**How much does each kind of check bring?** Take the two rates from the table at the start of this level. By hand for 14 routers, if every link checks and repeats: only the routers can do damage, 300 packets × 14 routers = 4,200 chances of 1 in 100,000, so 0.99999⁴²⁰⁰ = 95.9 % of all novels arrive right.

![Graph with three lines over the number of stations. Without checks the share of right novels falls to 61.1 percent at 14 stations and near zero at 100. If every link checks and repeats it's 95.9 percent at 14 and falls further. With a check and a repeat at the ends it stays at 100](./figures/chance.svg)
*Figure 14: Links that check and repeat make mistakes rarer. Only a check at the ends, with a repeat, makes the result right however long the way is. Computed by `chain.py` from set rates of damage.*

```text
$ python3 chain.py
stations   no checks   links check and repeat   the ends check and repeat
       1      93.9%                    99.7%                         all
      14      61.1%                    95.9%                         all
      50      18.6%                    86.1%                         all
     100       3.6%                    74.1%                         all

by dice, 14 stations, links check and repeat: 95.3% of 2000 novels right
cards that the ends repeat per novel: 0.49 if links only drop, 0.042 if links repeat
so a repeat is needed in one novel of 2.6 or one of 24
```

- **So why do links check at all? Not for a correct novel.** A cable's check only throws the damaged packet away, and the ends still send 0.49 per novel over the whole way again, 200 ms each. It keeps garbage from being passed on, and its counter shows which cable is bad. Only a link that also repeats, as Wi-Fi does, brings this down to 0.042. That's speed, and on Wi-Fi, which loses far more, it's the difference between usable and useless.
- **What the graph leaves out**: real damage comes in series, from one broken machine, and not evenly like this.
- **What was measured**: in traces from around 2000, between 1 packet in 1,100 and 1 in 32,000 failed TCP's check, also on ways whose links have a CRC. The authors estimated that 1 in 16 million to 10 billion packets carries a mistake that TCP doesn't notice. [[13]](#r13)

| Check | Protects | Doesn't see |
|---|---|---|
| CRC of a frame | one link | the memory of the machines between the links |
| Check value of the IPv4 header, 16 bits | the header, from one router to the next: each one tests it and computes it again. IPv6 has none | the data |
| TCP and UDP check value, 16 bits | from kernel to kernel | swapped words, and one of 65,536 random damages |
| Seal of TLS, 16 bytes | from program to program | disk and memory after that |
| Fingerprint of the whole file | the thing you care about | mistakes that were in the file before |

TLS has closed most of the gap between the third and the fifth row, because a damaged piece breaks its seal. What it can't replace is the word of the other program.

![Front panel of a gray machine with two rows of switches and lamps and the label Interface Message Processor](./figures/imp.jpg)
*Figure 15: Panel of an Interface Message Processor, the packet switch of the ARPANET, the internet's ancestor. Photo: FastLizard4, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:Interface_Message_Processor_Front_Panel.jpg). Scaled down.*

The machine in the photo belonged to a network that did confirm: whenever it had delivered a message, it sent a short note back. The three authors write that this was "never found to be very helpful to applications". The sender doesn't want to know that the letter has arrived. They want to know that somebody has acted on it, and only the other program can say that.

**What the argument doesn't say**: that the middle may never do more. The paper allows an incomplete version below, if it makes things faster, as the repeats of Wi-Fi do. It calls itself "not an absolute rule, but rather a guideline", and asks first who the ends really are. In a phone call they're two people, and they can say "sorry, once more?". A late word disturbs them more than a lost one. [[12]](#r12)

The general form of the idea, for databases, queues and payments, is in [End-to-End Argument](../../../distributed-systems/fundamental-limits/end-to-end-argument/README.md).

<a id="eh-14"></a>
## `EH-14` Loss Repair by Layer
<!-- End Hosts |  | How long each layer needs to notice and repair a loss -->
The nearer the check, the faster the repair. The farther the check, the more it covers. Real networks use both, and each layer has its own clock.

| Layer | How it notices | Time to repair | What it can't repair |
|---|---|---:|---|
| Optical link | extra bits, from which damaged ones are computed | about 0.1 µs, nothing is sent again (**typ**) | a longer disturbance |
| Wi-Fi | no confirmation from the neighbor | tens to hundreds of µs per try, a few tries (**typ**) | a phone that has left |
| Ethernet, IP | check value is wrong | never: dropped and counted | everything |
| TCP, later packets arrive | confirmations with a gap | one round trip: 200 ms | a dead way |
| TCP, nothing arrives | timer: round trip and at least 200 ms more in Linux | about 600 ms on a new connection here, sinking toward 400, then doubled each time [[20]](#r20) (**calc**) | a program that has crashed |
| Your program | time limit, or a wrong fingerprint | seconds, chosen by you | nothing, if it may repeat safely |

- **Two layers can work against each other.** If a radio link repeats for longer than TCP's timer waits, both send the same data. So links should try for a short time only.
- **The same holds one floor up.** If your program gives up after 300 ms and asks again, TCP's timer at 400 ms or more has never had a chance. (If only the end of the data is lost, Linux first sends a probe. All cases are in [Retransmission](../../tcp/retransmission/README.md).) Choose limits from the bottom to the top, each longer than the one below.

<a id="pe-15"></a>
## `PE-15` Ossification
<!-- Protocol Evolution | Why change is hard | Why a new transport doesn't cross the public internet -->
What Egon does at station 1 has a name in the trade: **ossification**, turning to bone. On paper a new transport needs only a new number in the protocol field, because routers don't read any further. On real ways there are NATs and firewalls that do. What they don't know, they drop or break.

**New transports.** Barik and others tested 31 home routers and versions of their software in 2020. [[21]](#r21)

| Protocol | Year | Home routers that treat it like TCP or UDP | What happens |
|---|---:|---:|---|
| TCP, UDP | 1981, 1980 | all | address and ports rewritten, check value corrected |
| SCTP | 2000 | 0 of 31 | 22 of 31 change only the address and let it through |
| DCCP | 2006 | 0 of 31 | address changed, check value not: the receiver drops it |
| UDP-Lite | 2004 | 0 of 31 | the same |

"Only the address" isn't enough. A home has one public address and many devices, and without ports the router can't tell them apart. The first device that talks to a server wins, and the second gets nothing.

**New options inside TCP.** Honda and others sent an option that no machine could know in the first packet, over 142 networks in 24 countries. [[22]](#r22)

![Three bars. An unknown option is removed on 4.4 percent of the paths to port 34343, on 6.3 percent to port 443 and on 14.1 percent to port 80](./figures/options.svg)
*Figure 16: 6 of 135 paths, 9 of 142 and 20 of 142. The better a box knows a kind of traffic, the more it interferes. Source: table 3 of the paper of 2011.*

- **Port 80 is the worst**, because that's where the helpful boxes sit: caches, filters, accelerators.
- **Every extension needs a way back.** Multipath TCP and TCP Fast Open return to plain TCP when their option disappears. That costs code and tests, and sometimes a round trip.
- **What got through** looks like something that's already there. TLS 1.3 presents itself as TLS 1.2, and QUIC travels in UDP.
- **"The internet can't change" is wrong all the same.** Between two machines of one owner every protocol works. In their own data centers companies run what they like.

<a id="pe-16"></a>
## `PE-16` Encrypted Transport Headers
<!-- Protocol Evolution |  | How QUIC takes away what the middle could get used to -->
Konrad's envelope is a transport whose own header is encrypted. A box can only depend on what it can read, so QUIC shows as little as possible. What stays visible in every future version is listed in a standard of its own: one bit for the form of the header, the connection ID, and at the start the version. [[23]](#r23)

![Two packets as rows of fields. With TCP the ports, sequence number, confirmation, window, start, end and options are readable, only the text is encrypted. With QUIC only ports, the first bits and the connection ID are readable](./figures/visible.svg)
*Figure 17: TLS encrypts the text and leaves the whole TCP header open. QUIC encrypts nearly everything behind the ports.*

- **What it gains**: the next change to confirmations needs new software at two ends, and not in every firewall of the world. And once the connection stands, a stranger can't end it with a forged packet, because "end" is inside the envelope, too.
- **What it costs**: an operator can't see losses any more by watching. For the round trip QUIC offers one bit that may flip once per round trip, the spin bit, and each end may leave it out. [[24]](#r24) A firewall can't see the end of a connection and has to guess it with a timer.
- **What it doesn't solve**: the outside. UDP itself is blocked in some networks. When Google measured it for its paper of 2017, 95.3 % of the video clients that tried could use QUIC, 4.4 % couldn't (blocked, or the way was too narrow for its packets), and for the rest the network seemed to slow it down. [[8]](#r8) Those clients need TCP as a second way, and browsers keep it.
- The protocol itself is in [QUIC](../../udp-quic/quic/README.md).

<a id="rc-17"></a>
## `RC-17` Amazon S3: One Bit Without a Check
<!-- Real Cases | What it looks like when it goes wrong | A storage service that checked the data of its customers, but not its own notes -->
S3 stores files for other companies, and in the summer of 2008 it was hit twice by the same kind of fault. Amazon's own report isn't online any more at its old address. The quotes here are those that Data Center Knowledge printed at the time. [[25]](#r25)[[26]](#r26)

**June: the box in the middle.** Customers saw that files didn't match their fingerprints (MD5). Amazon found "a single load balancer", put into service on Friday, 20 June, at 10:55 pm and taken out on Sunday, 22 June, at 11 am: 36 hours and 5 minutes (**calc**). Now and then, under load, it damaged single bytes on their way in. Whoever had sent a fingerprint along noticed it. For whoever hadn't, nothing on the way would have.

**July: the notes between the servers.** On Sunday, 20 July, S3 was down for hours.

1. **What happened inside**: the servers of S3 constantly tell each other how they are, and pass on what they have heard. In a handful of those messages a single bit was wrong. The messages were still readable, but what they said was false.
2. **The cause**: Amazon checked the data of customers with MD5, but not these messages. In the words of the report: "we didn't detect it and it spread throughout the system". What had flipped the bit isn't in the published quotes.
3. **The repair**: the wrong news had spread through the whole system. So all communication between the servers had to stop, and all state had to be cleared.

![Timeline of 20 July 2008. At 10:32 the decision to stop all servers talking, at 11:05 all state is cleared, at 14:20 the servers talk again](./figures/s3.svg)
*Figure 18: 33 minutes after the decision everything wrong was forgotten. Until the servers talked to each other again, another 3 hours and 15 minutes went by, and only then did the work for customers start step by step.*

**What was changed**: these messages got check values, and the exchange got its own monitoring and alarms. Amazon also shortened the time that a full restart takes.

**The rule**: whatever acts on a message checks it, and that includes the messages that a system sends to itself. On the island: Bertil had a fingerprint for every novel, and none for the notes that the clerks at the mail desk pass to each other.

<a id="rc-18"></a>
## `RC-18` TLS 1.3: The New Protocol That Dresses as the Old One
<!-- Real Cases |  | Why a message that means 1.3 says 1.2 on the outside -->
In December 2017 Cloudflare explained why TLS 1.3 still wasn't switched on in any major browser, more than a year after its own servers could speak it. [[27]](#r27)

**First wall: the number.** A client used to write the highest version that it knew into its first message, and the server was supposed to answer with its own. A large share of the servers simply hung up instead when they saw the unknown number. In many measurements that was over 3 % of them. So the number was changed back to 1.2, and the true one moved into an extension, a field that old servers skip.

**Second wall: the boxes.** Then browsers tried it with real users:

| Test | TLS 1.2 succeeds | TLS 1.3 succeeds |
|---|---:|---:|
| Firefox and Cloudflare, draft 18 | 97.8 % | 96.1 % |
| Chrome and Gmail, draft 18 | 98.3 % | 92.3 % |
| Firefox, later test, with the look of 1.2 | 98.42 % | 98.37 % |
| Chrome, later test, with the look of 1.2 | 98.6 % | 98.8 % |

For some users no 1.3 connection worked, whatever the website. Between them and the server stood boxes that had learned how a greeting looks, and that broke off anything else.

![Four bars with the share of failed connections in Chrome. TLS 1.2 1.7 percent, TLS 1.3 with its new look 7.7, in a later test TLS 1.2 1.4 and TLS 1.3 that looks like 1.2 1.2 percent](./figures/disguise.svg)
*Figure 19: In both tests some connections fail anyway. What counts is the difference to TLS 1.2 in the same test: 6 points before the disguise, none after it. Source: 100 % minus the success rates in the table above.*

**What was changed**: TLS 1.3 got back parts that it had dropped, such as a session number and a message that means nothing any more. The standard of 2018 calls it "middlebox compatibility mode". [[28]](#r28) It's still sent today. This is the first message of a connection, made by the TLS library of the computer on which this page was tested:

```text
$ python3 hello.py
byte 1-2    03 01         outer version:  TLS 1.0
byte 9-10   03 03         inner version:  TLS 1.2
byte 43     20            session number: 32 bytes, only there because TLS 1.2 had one
extension 43: 03 04 = TLS 1.3, 03 03 = TLS 1.2
```

Two old versions on the outside, and the truth in extension 43. (The Python that comes with macOS has a library without TLS 1.3. The program says so, and one from python.org or Homebrew has it.)

**The rule**: a field that was never used with other values can't be used with them later. For the partner at the other end there's a remedy: a standard of 2020 lets clients also send versions and options that don't exist, chosen at random, so that servers don't get used to a fixed list. [[29]](#r29) It isn't made for the boxes in the middle. Against them it helps to encrypt. On the island: Konrad writes "001" on every card, so that Egon is content, and the real number stands in the text.

<a id="rc-19"></a>
## `RC-19` QUIC: One Bit in the Open
<!-- Real Cases |  | How a single visible bit was enough for a firewall to break connections -->
Google had encrypted almost the whole header of its QUIC, to keep boxes from learning it. A few bits stayed open, because the receiver needs them to begin. Even that was enough. [[8]](#r8)

```mermaid
sequenceDiagram
  participant C as Chrome
  participant F as Firewall<br/>"block QUIC"
  participant S as Google
  Note over C,F: Before October 2016
  C-xF: QUIC, all packets blocked
  C->>S: falls back to TCP, works
  Note over C,F: One bit changes
  C->>F: QUIC, first packets
  F->>S: not recognized, pass
  S->>C: answer: QUIC works here
  C-xF: later packets blocked
  Note over C,S: No fallback, because<br/>QUIC seemed to work
```
*Figure 20: A complete block was harmless, half a block wasn't. The program only tests at the start whether the way is open.*

1. **What people saw**: users behind one brand of firewall lost an extreme number of packets. Before, everything had worked for them, over TCP.
2. **What happened inside**: the firewall was set to block QUIC and recognized it by the open bits. In October 2016 Google changed one of them. Now the firewall let the first packets pass, and blocked the following ones.
3. **The cause**: Chrome returned to TCP only if QUIC failed at the start. Here it started well and then ran into a hole.
4. **What was changed**: Google took the bit back in all clients. The maker of the firewall adjusted its recognition, and its customers got that over the following month.

The authors draw a hard conclusion: encryption is the only means to make sure that a bit isn't used by somebody in the middle. And they name the circle: boxes adapt only to what's widespread, and nothing new becomes widespread that the boxes don't let through.

**The rule**: a second way needs a trigger during the whole connection, not only at its start. On the island: Egon was told to stop all envelopes, and knew them by their stamp. With a new stamp he let the first ones pass, so Konrad believed that the way was free.

# Build your own
A mail, two clerks, and Egon: about 260 lines of Python in five files. Each layer is a class that knows only the one below it. You need Python 3.9 or later and nothing else. Put all files into one folder under the names shown, because each step uses the ones before it. Then open a terminal (on a Mac the program Terminal, on Windows PowerShell), go to that folder with `cd` and its name, and type the line behind the `$`, for example `python3 step1.py`.

<a id="by-20"></a>
## `BY-20` A Mail & Two Clerks
<!-- Build Your Own | Learn by doing | A network that loses packets, and the transport that hides it -->
**Step 1** is the mail with its one promise: `carry` takes cards and brings most of them. It loses 2 % and doubles 1 %, far more than the reference path, so that you see something with 300 cards.

```python
# Step 1: a mail that promises nothing. Run: python3 step1.py
import hashlib
import random

CARD = 1448                                     # bytes of text on one card


def novel():
    """300 pages of 1,448 letters each."""
    return "".join((f"Page {n}. " + f"The sea was quiet on evening {n * n}. " * 60)[:CARD] for n in range(1, 301)).encode()


class Mail:
    """Carries single cards. It reads the address, and nothing else."""

    def __init__(self, seed=26):
        self.dice = random.Random(seed)

    def carry(self, cards):
        arrived = []
        for position, card in enumerate(cards):
            copies = self.dice.choices([0, 1, 2], [2, 97, 1])[0]      # 2 % lost, 1 % twice
            for _ in range(copies):
                arrived.append((position + self.dice.uniform(0, 3), card))
        return [card for _, card in sorted(arrived, key=lambda pair: pair[0])]      # some overtake others


def same(a, b):
    return hashlib.sha256(a).digest() == hashlib.sha256(b).digest()


if __name__ == "__main__":
    text = novel()
    cards = [text[i:i + CARD] for i in range(0, len(text), CARD)]
    arrived = Mail().carry(cards)
    print(f"written {len(cards)} cards, arrived {len(arrived)}, different ones {len(set(arrived))}")
    print("first pages in the editor's hands:", *[card.split(b".")[0].split()[1].decode() for card in arrived[:12]])
    print("the same novel:", same(text, b"".join(arrived)))
```

```text
$ python3 step1.py
written 300 cards, arrived 295, different ones 294
first pages in the editor's hands: 1 2 4 3 5 7 6 9 8 10 11 12
the same novel: False
```

6 of 300 cards are gone, one has arrived twice, and page 4 stands before page 3. The mail didn't report any of it.

**Step 2** adds Konrad and Elsa. Each card gets a check value and a number. What's damaged is treated like something lost, and what's missing is sent again. Look at the class `Transport`: it calls `self.mail.carry(...)` and knows nothing else about the mail.

```python
# Step 2: numbers, "17 is missing", and a checksum. The mail stays as it is.
# Run: python3 step2.py, or python3 step2.py bad
import sys
from step1 import CARD, Mail, novel, same


def checksum(data):
    """The internet checksum: a sum of 16-bit words."""
    data += b"\0" * (len(data) % 2)
    total = sum(int.from_bytes(data[i:i + 2], "big") for i in range(0, len(data), 2))
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)
    return total ^ 0xFFFF


class BadStation(Mail):
    """The same mail, but one station has a bad memory."""
    seen = 0

    def carry(self, cards):
        out = []
        for card in super().carry(cards):
            self.seen += 1
            card = bytearray(card)
            if self.seen % 100 == 50:
                card[700] ^= 4                                                  # one bit flips
            if self.seen % 150 == 60:
                card[600:602], card[640:642] = card[640:642], card[600:602]     # two words change places
            out.append(bytes(card))
        return out


class Transport:
    """Konrad and Elsa: number the cards, ask for what's missing, repeat it."""

    def __init__(self, mail, say=print):
        self.mail, self.say, self.shelf = mail, say, {}

    def write(self, number, page):
        body = b"%03d " % number + page
        return checksum(body).to_bytes(2, "big") + body

    def read(self, card):
        if len(card) < 6 or checksum(card[2:]) != int.from_bytes(card[:2], "big") or not card[2:5].isdigit():
            return None                             # damaged: as good as lost
        return int(card[2:5]), card[6:]

    def send(self, text, rounds=6):
        pages = {n + 1: text[i:i + CARD] for n, i in enumerate(range(0, len(text), CARD))}
        missing, shelf = list(pages), {}
        self.shelf = shelf
        for turn in range(1, rounds + 1):
            arrived = self.mail.carry([self.write(n, pages[n]) for n in missing])
            good = [card for card in map(self.read, arrived) if card]
            shelf.update(good)                      # a second copy just takes the same place
            sent, missing = len(missing), [n for n in pages if n not in shelf]
            self.say(f"round {turn}: sent {sent}, arrived {len(arrived)}, damaged {len(arrived) - len(good)}, missing now: {missing or 'none'}")
            if not missing:
                return b"".join(shelf[n] for n in sorted(shelf))
        return None                                 # the honest answer: it didn't work


if __name__ == "__main__":
    text = novel()
    mail = BadStation() if "bad" in sys.argv else Mail()
    result = Transport(mail).send(text)
    print("the same novel:", same(text, result))
    if "bad" in sys.argv:
        print("wrong letters that no checksum saw:", sum(a != b for a, b in zip(text, result)))
```

```text
$ python3 step2.py
round 1: sent 300, arrived 295, damaged 0, missing now: [17, 66, 95, 137, 213, 228]
round 2: sent 6, arrived 6, damaged 0, missing now: none
the same novel: True
```

Card 17 is among the lost ones, and the second round brings it.

**Break it.** With `bad` one station has a bad memory, as in [End-to-End Checks](#eh-13):

```text
$ python3 step2.py bad
round 1: sent 300, arrived 295, damaged 3, missing now: [17, 50, 66, 95, 137, 153, 213, 228, 256]
round 2: sent 9, arrived 9, damaged 0, missing now: none
the same novel: False
wrong letters that no checksum saw: 8
```

The clerks report success. Three damaged cards were found and sent again. Two with swapped words weren't, and 8 letters of the novel are wrong.

<a id="by-21"></a>
## `BY-21` A Check at the Ends & a Helpful Carrier
<!-- Build Your Own |  | What only the application can check, and what the middle can destroy -->
**Step 3** lets Astrid and Bertil check for themselves. For each chapter of 20 pages a fingerprint travels along. If it doesn't fit, the chapter is sent again. It takes the station with the bad memory, and `Transport` stays as it was.

```python
# Step 3: the two programs check the novel themselves, chapter by chapter.
# Run: python3 step3.py
import hashlib
from step1 import CARD, novel, same
from step2 import BadStation, Transport

CHAPTER = 20 * CARD


def deliver(transport, text):
    """Astrid and Bertil: send a chapter, compare its fingerprint, repeat it if it's wrong."""
    done, repeats = [], []
    for start in range(0, len(text), CHAPTER):
        chapter = text[start:start + CHAPTER]
        for attempt in range(5):
            packed = hashlib.sha256(chapter).digest() + chapter       # the fingerprint travels in front
            got = transport.send(packed)
            if got and hashlib.sha256(got[32:]).digest() == got[:32]:
                break
            repeats.append(start // CHAPTER + 1)
        else:
            return None, repeats
        done.append(got[32:])
    return b"".join(done), repeats


if __name__ == "__main__":
    text = novel()
    result, repeats = deliver(Transport(BadStation(), say=lambda line: None), text)
    print("chapters sent again:", repeats)
    print("the same novel:", same(text, result))
    assert same(text, result)
```

```text
$ python3 step3.py
chapters sent again: [3, 9, 15]
the same novel: True
```

The check over chapters costs 32 bytes per chapter, and a mistake costs 20 pages instead of 300. The size of the piece is a choice: small pieces cost more fingerprints, large ones more repeats.

**Step 4** puts Egon into the mail.

```python
# Step 4: Egon helps. He throws away cards that look wrong to him.
# Run: python3 step4.py digits, or letters, envelopes, block, flag, cure
import hashlib
import sys
from step1 import Mail, novel, same
from step2 import Transport, checksum


class Egon(Mail):
    """A station that has learned what cards look like today."""

    def carry(self, cards):
        return super().carry([card for card in cards if self.looks_right(card)])

    def looks_right(self, card):
        if card[2:5].isdigit():                     # an open card: the page number has digits
            return True
        return card[:2] == b"E1"                    # an envelope: all he has ever seen begin like this


class Letters(Transport):
    """The new way to number: aab, aac, aad ..."""

    def write(self, number, page):
        name = bytes(97 + number // base % 26 for base in (676, 26, 1))
        return checksum(name + b" " + page).to_bytes(2, "big") + name + b" " + page

    def read(self, card):
        if len(card) < 6 or checksum(card[2:]) != int.from_bytes(card[:2], "big"):
            return None
        a, b, c = (letter - 97 for letter in card[2:5])
        return a * 676 + b * 26 + c, card[6:]


class Envelopes(Letters):
    """The same cards in an envelope. A toy cipher: never use it for real secrets."""
    outside, key = b"E1", b"only Konrad and Elsa know this"

    def scramble(self, data, nonce):
        stream = b"".join(hashlib.sha256(self.key + nonce + bytes([i])).digest() for i in range(len(data) // 32 + 1))
        return bytes(a ^ b for a, b in zip(data, stream))

    def write(self, number, page):
        nonce = hashlib.sha256(self.key + number.to_bytes(4, "big")).digest()[:8]
        return self.outside + nonce + self.scramble(super().write(number, page), nonce)

    def read(self, card):
        return super().read(self.scramble(card[10:], card[2:10]))


class Flag(Envelopes):
    outside = b"E3"                                 # one bit changes on the outside: 31 becomes 33


class Strict(Egon):
    """New orders: no envelopes at all. The old kind he knows at once, a strange one only after ten."""
    strange = 0

    def looks_right(self, card):
        if card[2:5].isdigit():
            return True
        self.strange += card[:2] != b"E1"
        return card[:2] != b"E1" and self.strange <= 10


def with_way_back(mail, kind, text, always):
    """Try the new way, and go back to open cards if it fails: at the start only, or always."""
    new = kind(mail, say)
    result = new.send(text, rounds=3)
    if result is None and (always or not new.shelf):
        print("back to open cards with digits")
        result = Transport(mail, say).send(text)
    return result


def say(line):
    print(line[:88])


if __name__ == "__main__":
    what, text = (sys.argv + ["digits"])[1], novel()
    if what not in ("digits", "letters", "envelopes", "block", "flag", "cure"):
        sys.exit("choose digits, letters, envelopes, block, flag or cure")
    if what in ("digits", "letters", "envelopes"):
        kind = {"digits": Transport, "letters": Letters, "envelopes": Envelopes}[what]
        result = kind(Egon(), say).send(text, rounds=3)
    else:                                           # block, flag, cure
        result = with_way_back(Strict(), Envelopes if what == "block" else Flag, text, always=what == "cure")
    print("the same novel:", result is not None and same(text, result))
```

With digits all is well:

```text
$ python3 step4.py digits
round 1: sent 300, arrived 295, damaged 0, missing now: [17, 66, 95, 137, 213, 228]
round 2: sent 6, arrived 6, damaged 0, missing now: none
the same novel: True
```

**Break it**: Konrad and Elsa agree on letters. Both are right, and not one card arrives:

```text
$ python3 step4.py letters
round 1: sent 300, arrived 0, damaged 0, missing now: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11
round 2: sent 300, arrived 0, damaged 0, missing now: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11
round 3: sent 300, arrived 0, damaged 0, missing now: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11
the same novel: False
```

With envelopes the letters work, although Egon still stands there:

```text
$ python3 step4.py envelopes
round 1: sent 300, arrived 295, damaged 0, missing now: [17, 66, 95, 137, 213, 228]
round 2: sent 6, arrived 6, damaged 0, missing now: none
the same novel: True
```

And now the case of [QUIC](#rc-19), with a second carrier in the same file. `Strict` is told to stop all envelopes. The old kind he knows at once. After three rounds without a single card Konrad goes back to open ones, and the novel gets through:

```text
$ python3 step4.py block
round 1: sent 300, arrived 0, damaged 0, missing now: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11
round 2: sent 300, arrived 0, damaged 0, missing now: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11
round 3: sent 300, arrived 0, damaged 0, missing now: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11
back to open cards with digits
round 1: sent 300, arrived 295, damaged 0, missing now: [17, 66, 95, 137, 213, 228]
round 2: sent 6, arrived 6, damaged 0, missing now: none
the same novel: True
```

Then one bit changes on the outside of the envelope. `Strict` lets ten of the strange ones pass before he stops them. Now something has arrived, so Konrad's rule "go back if nothing arrives at all" doesn't apply any more, and he's stuck:

```text
$ python3 step4.py flag
round 1: sent 300, arrived 10, damaged 0, missing now: [11, 12, 13, 14, 15, 16, 17, 18,
round 2: sent 290, arrived 0, damaged 0, missing now: [11, 12, 13, 14, 15, 16, 17, 18, 1
round 3: sent 290, arrived 0, damaged 0, missing now: [11, 12, 13, 14, 15, 16, 17, 18, 1
the same novel: False
```

The cure is a way back that also works later, whenever three rounds don't finish the job:

```text
$ python3 step4.py cure
round 1: sent 300, arrived 10, damaged 0, missing now: [11, 12, 13, 14, 15, 16, 17, 18,
round 2: sent 290, arrived 0, damaged 0, missing now: [11, 12, 13, 14, 15, 16, 17, 18, 1
round 3: sent 290, arrived 0, damaged 0, missing now: [11, 12, 13, 14, 15, 16, 17, 18, 1
back to open cards with digits
round 1: sent 300, arrived 295, damaged 0, missing now: [7, 56, 85, 127, 203, 218]
round 2: sent 6, arrived 7, damaged 0, missing now: none
the same novel: True
```

The three runs side by side:

| Run | On the envelope | What the carrier does | When Konrad goes back to open cards | The novel |
|---|---|---|---|---|
| `block` | E1, known to him | stops all at once | if nothing has arrived | arrives |
| `flag` | E3, strange to him | lets ten pass, then stops all | if nothing has arrived: never | is stuck |
| `cure` | E3, strange to him | lets ten pass, then stops all | if three rounds aren't enough | arrives |

`scramble` is a toy that shows the principle. It has never been examined, and it uses the same key stream again for the same page number. For real secrets take TLS.

<a id="by-22"></a>
## `BY-22` Another Link
<!-- Build Your Own |  | The same transport over real packets, without a changed line -->
**Step 5** throws the pretended mail away. The cards now travel as real UDP packets through the network code of your computer. The new class makes the same promise as `Mail`, and that's all that `Transport` ever wanted to know.

```python
# Step 5: another link below. Real datagrams through this computer's own network code.
# Run: python3 step5.py
import socket
from step1 import novel, same
from step2 import Transport


class Datagrams:
    """The same one promise as Mail: carry(cards) brings some of them to the other side."""

    def __init__(self, lose_every=60):
        self.count, self.lose_every = 0, lose_every
        self.inbox = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.inbox.bind(("127.0.0.1", 0))
        self.inbox.settimeout(0.2)
        self.outbox = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    def carry(self, cards):
        arrived = []
        for card in cards:
            self.count += 1
            if self.count % self.lose_every == 17:
                continue                            # lost on the way
            self.outbox.sendto(card, self.inbox.getsockname())
            try:
                arrived.append(self.inbox.recv(2048))
            except socket.timeout:
                pass                                # really lost: no answer, no complaint
        return arrived


if __name__ == "__main__":
    text = novel()
    result = Transport(Datagrams()).send(text)      # Transport hasn't changed by one letter
    print("the same novel:", same(text, result))
```

```text
$ python3 step5.py
round 1: sent 300, arrived 295, damaged 0, missing now: [17, 77, 137, 197, 257]
round 2: sent 5, arrived 5, damaged 0, missing now: none
the same novel: True
```

That's the gain of layers, in one line: `Transport(Datagrams())` instead of `Transport(Mail())`. The other programs of this page are `loss_trace.py`, `chain.py`, `end_to_end.py`, `packet.py`, `faults.py`, `hello.py` and `sums.py`.

<a id="by-23"></a>
## `BY-23` Exercises
<!-- Build Your Own |  | From a longer way to a design that Egon can't break -->
**1. Easy.** Every link checks and repeats, and nobody else does. The way gets twice as long: 28 stations instead of 14. Does the share of wrong novels double?

<details><summary>Answer</summary>

```python
# The answers to the exercises, computed. Run: python3 answers.py 1 (to 4)
import sys
from step1 import Mail, novel, same
from step2 import Transport
from step4 import Egon, Envelopes


def one():
    for stations in (14, 28):
        right = (1 - 1e-5) ** (300 * stations)
        print(f"{stations} stations: {right:.1%} of the novels are right, one in {1 / (1 - right):.0f} is wrong")
```

All answers stand in one file, `answers.py`, in the same folder as the steps. Its last line chooses one of them:

```python
{"1": one, "2": two, "3": three, "4": four}.get("".join(sys.argv[1:]), lambda: print("choose 1, 2, 3 or 4"))()
```

```text
$ python3 answers.py 1
14 stations: 95.9% of the novels are right, one in 24 is wrong
28 stations: 91.9% of the novels are right, one in 12 is wrong
```

Nearly: from 4.1 to 8.1 %. As long as mistakes are rare, their chances simply add up. With 100 stations it's 25.9 %, no longer seven times as much, because some novels then have two mistakes and are still only one wrong novel.

</details>

**2. Medium.** Another carrier helps differently: he only lets a card pass if it carries the next number, and keeps the others until then. Build him as a subclass of `Mail`. How many cards does Konrad have to repeat now, compared with the 6 of step 2?

<details><summary>Answer</summary>

```python
def two():
    class Waits(Mail):
        """A station that lets a card pass only if it carries the next number."""
        next, waiting = 1, {}

        def carry(self, cards):
            out = []
            for card in super().carry(cards):
                number = int(card[2:5])
                if number < self.next:
                    out.append(card)                # a repeat of one that has passed
                else:
                    self.waiting[number] = card
                while self.next in self.waiting:
                    out.append(self.waiting.pop(self.next))
                    self.next += 1
            print(f"  the station has let {len(out)} cards pass and still holds {len(self.waiting)}")
            return out
    text = novel()
    result = Transport(Waits(), say=lambda line: print(line[:70])).send(text, rounds=3)
    print("the same novel:", result is not None and same(text, result))
```

```text
$ python3 answers.py 2
  the station has let 16 cards pass and still holds 278
round 1: sent 300, arrived 16, damaged 0, missing now: [17, 18, 19, 20
  the station has let 557 cards pass and still holds 0
round 2: sent 284, arrived 557, damaged 0, missing now: none
the same novel: True
```

After the loss of card 17 the station holds back 278 cards, and Elsa thinks that all of them are lost. So Konrad repeats 284 instead of 6, and 557 cards arrive where 284 were needed. The novel is right in the end, and the help has cost a second copy of nearly everything. The station also needs memory for each conversation that passes, and that's the end of "the middle forgets".

</details>

**3. Medium.** Each router shall repeat losses on its own next link. How much memory does it need for copies, at 1 Gbit/s and at 100 Gbit/s? The 200 ms are spread evenly over 15 links.

<details><summary>Answer</summary>

```python
def three():
    rate, hop = 1e9 / 8, 0.2 / 2 / 15 * 2           # bytes a second, there and back over one of 15 links
    print(f"one link there and back: {hop * 1000:.1f} ms, copies in each router: {rate * hop / 1e6:.2f} MB")
    print(f"at 100 Gbit/s: {100 * rate * hop / 1e6:.0f} MB")
```

```text
$ python3 answers.py 3
one link there and back: 13.3 ms, copies in each router: 1.67 MB
at 100 Gbit/s: 167 MB
```

A copy has to be kept until the neighbor has confirmed it: 200 ms / 15 = 13.3 ms. 125,000,000 bytes/s × 0.0133 s = 1.67 MB. That's for one direction of one line that is full, and the ends still have to check.

</details>

**4. Hard.** Konrad and Elsa know from the first day that they'll want to change the outside of the envelope one day. What can they do, so that Egon doesn't get used to it?

<details><summary>Answer</summary>

```python
def four():
    class Learner(Egon):
        """He lets pass what he saw in the first weeks."""
        seen = set()

        def looks_right(self, card):
            return card[:2] in self.seen
    text = novel()
    for name, first_weeks in (("always E1", [b"E1"]), ("E1 to E9 by chance", [b"E%d" % n for n in range(1, 10)])):
        egon = Learner()
        egon.seen = set(first_weeks)
        kind = type("New", (Envelopes,), {"outside": b"E3"})
        result = kind(egon, say=lambda line: None).send(text)
        print(f"first weeks: {name:19} then E3 gets through: {result is not None and same(text, result)}")
```

```text
$ python3 answers.py 4
first weeks: always E1           then E3 gets through: False
first weeks: E1 to E9 by chance  then E3 gets through: True
```

They use all values from the start, chosen by chance and without a meaning. Whoever wants to let envelopes pass then has to allow E1 to E9, and E3 can get a meaning later. TLS has reserved made-up versions and options for the same purpose, there against servers that get used to a list. [[29]](#r29) It has a condition: the random values have to be there **before** the boxes learn. Against a carrier who stops all envelopes it doesn't help.

</details>

# Reference
Wrong sentences, short definitions, and the sources.

<a id="rf-24"></a>
## `RF-24` What People Get Wrong
<!-- Reference | To look up | Sentences that sound right, and what's true instead -->
| People say | What's true |
|---|---|
| "TCP guarantees delivery." | It guarantees order and completeness, or an error. Its confirmation comes from the other kernel. Whether the program has understood or saved anything, only the program can say |
| "The internet is unreliable, so something is broken." | IP promises only to try. Loss is normal, and TCP even uses it to find its speed |
| "Every link has a check, so the data is right." | The damage can happen between the links, in memory. 4,500 checks passed, and the novel was wrong |
| "The packet has a layer 7 header." | No packet knows layers. There are only bytes, and programs that agree on their meaning |
| "TLS protects the connection." | It protects the text. Addresses, ports, sizes and the TCP header stay open, and a forged RST can end the connection |
| "The port is reachable, so my server is healthy." | The first machine that ends TCP has answered. That may be a balancer |
| "Both ends are ours, so we can use any protocol." | Only if the way is yours, too. A NAT or firewall between them has a say |
| "The model says that it's forbidden." | It's a tool for thinking. NAT, tunnels and QUIC break it and work. Ask what breaks when the box forgets or restarts |

<a id="rf-25"></a>
## `RF-25` Glossary
<!-- Reference |  | Host, router, middlebox and the other words of this page -->
| Term | Meaning |
|---|---|
| Host | a machine at the end of a path, where programs run |
| Router | passes packets on by their destination address, and knows nothing about connections |
| Middlebox | a machine on the path that does more than that: firewall, NAT, balancer, proxy |
| Datagram | a packet that stands on its own, without a promise |
| Segment | one piece of a TCP stream with its header |
| State | what a machine must remember between two packets |
| Best effort | the network tries, and usually reports nothing if it fails |
| Fate sharing | state lives with its user and dies with it |
| End-to-end argument | what only the ends can do completely, the middle does at most to make it faster |
| Ossification | a protocol can't change any more, because machines in the middle depend on its form |

<a id="rf-26"></a>
## `RF-26` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | RFC 1122, *Requirements for Internet Hosts: Communication Layers*, 1989 [link](https://www.rfc-editor.org/rfc/rfc1122.txt) | `read` |
| <a id="r2"></a>2 | Clark, "The Design Philosophy of the DARPA Internet Protocols", *SIGCOMM* 1988, reprint of 1995 [link](http://ccr.sigcomm.org/archive/1995/jan95/ccr-9501-clark.pdf) | `read` |
| <a id="r3"></a>3 | RFC 791, *Internet Protocol*, 1981 [link](https://www.rfc-editor.org/rfc/rfc791.txt) | `read` |
| <a id="r4"></a>4 | RFC 8200, *Internet Protocol, Version 6*, 2017, section 5 [link](https://www.rfc-editor.org/rfc/rfc8200.txt) | `read` |
| <a id="r5"></a>5 | RFC 1149, *A Standard for the Transmission of IP Datagrams on Avian Carriers*, 1990 [link](https://www.rfc-editor.org/rfc/rfc1149.txt) | `read` |
| <a id="r6"></a>6 | *CIDR Report*, 22 December 2026 [link](https://www.cidr-report.org/as2.0/) | `read` |
| <a id="r7"></a>7 | ITU-T X.200, *Open Systems Interconnection, Basic Reference Model*, edition of 1994 [link](https://www.itu.int/rec/T-REC-X.200-199407-I/en) | `lit` |
| <a id="r8"></a>8 | Langley and others, "The QUIC Transport Protocol: Design and Internet-Scale Deployment", *SIGCOMM* 2017, sections 3.8, 7.2 and 7.5 [link](https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/46403.pdf) | `read` |
| <a id="r9"></a>9 | RFC 9293, *Transmission Control Protocol*, 2022, handling of RST [link](https://www.rfc-editor.org/rfc/rfc9293.txt) | `read` |
| <a id="r10"></a>10 | curl, *manual page*, list of exit codes [link](https://curl.se/docs/manpage.html) | `read` |
| <a id="r11"></a>11 | Google, *IPv6 Adoption*, daily data, opened 22 December 2026 [link](https://www.google.com/intl/en/ipv6/statistics/data/adoption.js) | `read` |
| <a id="r12"></a>12 | Saltzer, Reed, Clark, "End-to-End Arguments in System Design", *ACM TOCS* 2(4), 1984 [link](https://web.mit.edu/Saltzer/www/publications/endtoend/endtoend.txt) | `read` |
| <a id="r13"></a>13 | Stone, Partridge, "When The CRC and TCP Checksum Disagree", *SIGCOMM* 2000 [link](http://conferences.sigcomm.org/sigcomm/2000/conf/paper/sigcomm2000-9-1.pdf) | `read` |
| <a id="r14"></a>14 | Chang, "tcp: reorganize tcp_sock_write_txrx group for variables later", patch v18 3/14 for net-next, 11 September 2025, with the layout of `tcp_sock` [link](https://lists.openwall.net/netdev/2025/09/11/166) | `read` |
| <a id="r15"></a>15 | Linux 6.18, `include/net/netfilter/nf_conntrack.h` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/include/net/netfilter/nf_conntrack.h), with the TCP part [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/include/linux/netfilter/nf_conntrack_tcp.h) and the alignment to a cache line [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/netfilter/nf_conntrack_core.c) | `read` |
| <a id="r16"></a>16 | Linux 6.18, `include/net/ip_vs.h` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/include/net/ip_vs.h), with the timer in it [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/include/linux/timer_types.h), the alignment [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/netfilter/ipvs/ip_vs_conn.c), the check for SYN [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/netfilter/ipvs/ip_vs_proto_tcp.c) and the old help text [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/netfilter/ipvs/Kconfig) | `read` |
| <a id="r17"></a>17 | Linux 6.18, `Documentation/networking/nf_conntrack-sysctl.rst` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/Documentation/networking/nf_conntrack-sysctl.rst) | `read` |
| <a id="r18"></a>18 | RFC 5382, *NAT Behavioral Requirements for TCP*, 2008 [link](https://www.rfc-editor.org/rfc/rfc5382.txt) | `read` |
| <a id="r19"></a>19 | Linux 6.18, `Documentation/networking/ip-sysctl.rst`, `tcp_retries2` and `tcp_abort_on_overflow` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/Documentation/networking/ip-sysctl.rst) | `read` |
| <a id="r20"></a>20 | Linux 6.18, `net/ipv4/tcp_input.c` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/ipv4/tcp_input.c) and `include/net/tcp.h`, `TCP_RTO_MIN` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/include/net/tcp.h) | `read` |
| <a id="r21"></a>21 | Barik, Welzl, Fairhurst, Elmokashfi, Dreibholz, Gjessing, "On the usability of transport protocols other than TCP", *Computer Networks* 173, 2020 [link](https://web-backend.simula.no/sites/default/files/publications/files/comnets2020.pdf) | `read` |
| <a id="r22"></a>22 | Honda, Nishida, Raiciu, Greenhalgh, Handley, Tokuda, "Is it Still Possible to Extend TCP?", *IMC* 2011, table 3 [link](https://conferences.sigcomm.org/imc/2011/docs/p181.pdf) | `read` |
| <a id="r23"></a>23 | RFC 8999, *Version-Independent Properties of QUIC*, 2021 [link](https://www.rfc-editor.org/rfc/rfc8999.txt) | `read` |
| <a id="r24"></a>24 | RFC 9312, *Manageability of the QUIC Transport Protocol*, 2022, sections 2.1 and 3.8 [link](https://www.rfc-editor.org/rfc/rfc9312.txt) | `read` |
| <a id="r25"></a>25 | Miller, "S3 Downtime: More Missing Bites", *Data Center Knowledge*, 26 July 2008, with quotes from Amazon's report [link](https://www.datacenterknowledge.com/outages/s3-downtime-more-missing-bites) | `read` |
| <a id="r26"></a>26 | Miller, "Amazon S3 Issues: Load Balancers and MD5", *Data Center Knowledge*, 27 June 2008, with a quote from Amazon [link](https://datacenterknowledge.com/hyperscalers/amazon-s3-issues-load-balancers-and-md5) | `read` |
| <a id="r27"></a>27 | Sullivan, "Why TLS 1.3 isn't in browsers yet", *Cloudflare Blog*, 26 December 2017 [link](https://blog.cloudflare.com/why-tls-1-3-isnt-in-browsers-yet/) | `read` |
| <a id="r28"></a>28 | RFC 8446, *The Transport Layer Security (TLS) Protocol Version 1.3*, 2018, sections 4.1.2 and D.4 [link](https://www.rfc-editor.org/rfc/rfc8446.txt) | `read` |
| <a id="r29"></a>29 | RFC 8701, *Applying Generate Random Extensions And Sustain Extensibility (GREASE) to TLS Extensibility*, 2020 [link](https://www.rfc-editor.org/rfc/rfc8701.txt) | `read` |
| <a id="r30"></a>30 | Linux 6.18, `Documentation/networking/ipvs-sysctl.rst`, `sync_threshold` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/Documentation/networking/ipvs-sysctl.rst), and `net/netfilter/ipvs/ip_vs_sync.c` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/netfilter/ipvs/ip_vs_sync.c) | `read` |
