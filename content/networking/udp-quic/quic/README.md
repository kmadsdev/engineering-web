<!-- NW-11.44 | deep | L -->
# QUIC
`NW-11.44` [Networking](../../README.md) › Transport › UDP & QUIC · about 87 minutes

QUIC is the way in which many apps and browsers now talk to servers. It greets and encrypts in one step, keeps several conversations apart, and survives a change of network in the middle of a sentence. After this page you can read its first packet byte by byte, compute what a new connection, a repeated one and a move cost, say which requests may go into the very first packet, and explain why it makes the computers at both ends work harder.

**Needs**: [UDP](../udp/README.md), [Retransmission](../../tcp/retransmission/README.md). **Leads to**: [HTTP/3](../../http-versions/http-3/README.md), [Connection Migration](../connection-migration/README.md), [TLS Termination & Session Resumption](../../high-performance-servers/tls-termination-session-resumption/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 11 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Sealed Pouches</a></td><td>Why the first answer takes six weeks, and how it takes four or two</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">The Lost Pouch</a></td><td>Why only two folders wait, and why the number 7 never comes back</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Moving House</a></td><td>How a conversation survives a new address, and what Hamza checks first</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">QUIC</a></td><td>The same pouches between your phone and a server</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 18 minutes</td></tr>
    <!-- Connection -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Connection</h3>
    <h8>The parts</h8></td>
    <td nowrap><code>CO-05</code></td><td><a href="#co-05">Packets, Frames & Streams</a></td><td>Which part has a number, which has an order, and who may open one</td></tr>
    <tr><td nowrap><code>CO-06</code></td><td><a href="#co-06">1-RTT Handshake</a></td><td>How keys, proof and settings fit into one round trip</td></tr>
    <tr><td nowrap><code>CO-07</code></td><td><a href="#co-07">0-RTT</a></td><td>Which requests may travel in the first packet, and which never</td></tr>
    <tr><td nowrap><code>CO-08</code></td><td><a href="#co-08">Connection IDs & Migration</a></td><td>How a download survives the way from the Wi-Fi to the mobile network</td></tr>
    <tr><td nowrap><code>CO-09</code></td><td><a href="#co-09">Credit & Idle Timeout</a></td><td>What limits a sender, and when a silent connection ends</td></tr>
    <!-- Using It -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Using It</h3>
    <h8>In practice</h8></td>
    <td nowrap><code>US-10</code></td><td><a href="#us-10">Finding QUIC & Falling Back</a></td><td>How a browser learns of it, and what happens where UDP is blocked</td></tr>
    <tr><td nowrap><code>US-11</code></td><td><a href="#us-11">QUIC vs TCP + TLS</a></td><td>What you gain, what you pay, and when to stay with TCP</td></tr>
    <tr><td nowrap><code>US-12</code></td><td><a href="#us-12">Switching It On</a></td><td>A server configuration, line by line, and the five things that are forgotten</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 45 minutes</td></tr>
    <!-- Handshake -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Handshake</h3>
    <h8>The first 400 ms</h8></td>
    <td nowrap><code>HS-13</code></td><td><a href="#hs-13">Handshake in Slow Motion</a></td><td>Which packet leaves when, and what each side can do from then on</td></tr>
    <tr><td nowrap><code>HS-14</code></td><td><a href="#hs-14">Packet Number Spaces</a></td><td>Why three packets of one connection can all have the number 0</td></tr>
    <!-- Packet Format -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Packet Format</h3>
    <h8>Byte by byte</h8></td>
    <td nowrap><code>PF-15</code></td><td><a href="#pf-15">Long Header</a></td><td>What a stranger can read in the first packet</td></tr>
    <tr><td nowrap><code>PF-16</code></td><td><a href="#pf-16">Unsealing a Packet</a></td><td>How a program of 137 lines opens the first packet of a stranger</td></tr>
    <tr><td nowrap><code>PF-17</code></td><td><a href="#pf-17">Short Header</a></td><td>What's left to see once the keys are there</td></tr>
    <tr><td nowrap><code>PF-18</code></td><td><a href="#pf-18">Variable-Length Integers & Frames</a></td><td>How numbers are written, and what the most common notes look like</td></tr>
    <tr><td nowrap><code>PF-19</code></td><td><a href="#pf-19">Coalesced Packets & 1,200 Bytes</a></td><td>Several packets in one datagram, and why the first one is stuffed with zeros</td></tr>
    <!-- Proving an Address -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Proving an Address</h3>
    <h8>Three times</h8></td>
    <td nowrap><code>PA-20</code></td><td><a href="#pa-20">Anti-Amplification Limit</a></td><td>What a certificate of 4,000 bytes costs, and why a longer hello helps</td></tr>
    <tr><td nowrap><code>PA-21</code></td><td><a href="#pa-21">Retry & Tokens</a></td><td>How a server under attack proves an address without remembering anything</td></tr>
    <tr><td nowrap><code>PA-22</code></td><td><a href="#pa-22">Version Negotiation & Greasing</a></td><td>How QUIC keeps the post from getting used to it</td></tr>
    <!-- Loss Repair -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Loss Repair</h3>
    <h8>Pouch 7</h8></td>
    <td nowrap><code>LR-23</code></td><td><a href="#lr-23">Packet Numbers & ACK Ranges</a></td><td>What seven bytes say about ten packets, and when 7 counts as lost</td></tr>
    <tr><td nowrap><code>LR-24</code></td><td><a href="#lr-24">Probe Timeout</a></td><td>What happens when the last packet of an answer is lost</td></tr>
    <!-- On the Move -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>On the Move</h3>
    <h8>The phone leaves the house</h8></td>
    <td nowrap><code>MI-25</code></td><td><a href="#mi-25">Migration in Slow Motion</a></td><td>What's lost, what's sent twice, and what TCP would have taken</td></tr>
    <tr><td nowrap><code>MI-26</code></td><td><a href="#mi-26">Connection ID Routing</a></td><td>How a packet from a new address finds the same server among a thousand</td></tr>
    <!-- Operations -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Operations</h3>
    <h8>The bill</h8></td>
    <td nowrap><code>OP-27</code></td><td><a href="#op-27">CPU Cost</a></td><td>Why QUIC took 3.5 times the processor time, and what brings it down</td></tr>
    <tr><td nowrap><code>OP-28</code></td><td><a href="#op-28">qlog & the Spin Bit</a></td><td>What an operator still sees, from outside and from inside</td></tr>
    <tr><td nowrap><code>OP-29</code></td><td><a href="#op-29">Closing, Stateless Reset & Hostile Peers</a></td><td>How a server that has forgotten everything can still say "go away"</td></tr>
    <tr><td nowrap><code>OP-30</code></td><td><a href="#op-30">The Office Where It's Slow</a></td><td>A fault that takes hours, because everything works</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>From their own reports</h8></td>
    <td nowrap><code>RC-31</code></td><td><a href="#rc-31">Google Tries It on Everybody (2013 to 2017)</a></td><td>How often the ticket worked, and why QUIC was off for weeks</td></tr>
    <tr><td nowrap><code>RC-32</code></td><td><a href="#rc-32">Firefox Stands Still (January 13, 2022)</a></td><td>How a changed default at a cloud provider froze a browser all over the world</td></tr>
    <tr><td nowrap><code>RC-33</code></td><td><a href="#rc-33">Uber's Phones in India (2019)</a></td><td>Why the same change brought 50 % in one test and 10 to 30 % in the next</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 11 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>About 260 lines</h8></td>
    <td nowrap><code>BY-34</code></td><td><a href="#by-34">A Small QUIC in Four Steps</a></td><td>Frames, ranges, a move and an attack</td></tr>
    <tr><td nowrap><code>BY-35</code></td><td><a href="#by-35">Exercises</a></td><td>Four questions, from reading bytes to moving at the worst moment</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-36</code></td><td><a href="#rf-36">What People Get Wrong</a></td><td>Nine sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-37</code></td><td><a href="#rf-37">Formulas & Numbers</a></td><td>The sums of this page in one table</td></tr>
    <tr><td nowrap><code>RF-38</code></td><td><a href="#rf-38">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
An embassy writes to its ministry. No computer needed.

<a id="id-01"></a>
## `ID-01` Sealed Pouches
<!-- The Idea | A scene | Why the first answer takes six weeks, and how it takes four or two -->
Henrietta is an ambassador far from home. A letter to her ministry travels one week, and the answer another week. The post on the way carries well, but it has become too helpful: it reads what's written on the envelopes, sorts them by it, and holds back every envelope that looks unusual.

So she uses pouches, and closes them with a seal that only the other side can open. How the two get a key for that comes in a moment. On the outside of a pouch stand the ministry's address and a file number. The ministry has chosen that number, and it means something only there. Everything else is inside, under the seal: the sheets, which folder each of them belongs to, even the running number of the pouch.

![Henrietta at the desk of the embassy. In the pouch lie a question about visas, a question about trade and the pouch number 3. Outside stand the ministry's address and the file number 5108. After one week Hamza has it](./figures/pouch-scene.svg)
*Figure 1: Whoever carries the pouch learns where it goes and which file it belongs to. The rest is inside.*

![A blue cloth bag with a crown and the yellow words Swedish Diplomatic Pouch lies on a yellow wooden crate](./figures/pouch.jpg)
*Figure 2: A real diplomatic pouch, photographed near Stockholm. The cloth says whose it is, and nothing about what's in it. Photo: Maddecat, uploaded by Opihuck, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0), [source](https://commons.wikimedia.org/wiki/File:Swedish-diplomatic-pouch.jpg). Scaled down.*

**The key.** Both sides need the same one. Each makes one half and sends it to the other, and from the two halves both cut the same key. Only the pouches that carry the halves can't be sealed properly, because the key doesn't exist yet. Hamza, who works for the ministry, adds his papers: a letter from an office that Henrietta trusts, which says that he really is the ministry.

**The old way** did one thing after the other. First "Are you there?" and "Yes". Then her half of the key, and his with the papers. Only then the first question. That's three journeys there and back: six weeks until the first answer.

**The new way** puts the greeting and her half of the key into the first pouch. Hamza's answer brings his half and the papers. The second pouch already holds the question. Four weeks.

**With a ticket** it's faster still. At the end of a conversation Hamza gives her a ticket for the next time. With it both can make a key at once, so the question lies in the very first pouch. Two weeks, and it can't be less: the question has to get there, and the answer has to come back.

![Three zigzag lines between Henrietta and Hamza. The old way goes there and back three times and ends in week 6. The new way ends in week 4, the one with a ticket in week 2](./figures/journeys.svg)
*Figure 3: The mail didn't get faster. What disappeared are the journeys on which nobody asked anything.*

**The ticket has a price.** A thief on the road can't open the pouch, but suppose they can copy it, seal and all. Then Hamza gets the same first pouch twice, and both are genuine. If it asks "What are the visa rules?", he answers twice, and nothing bad has happened. If it says "Pay 500 for the party", he pays twice. So only questions go into the first pouch, and never orders. An order waits for the second one. By then both have a fresh key for this one conversation, and Hamza ticks off each pouch number. If a number comes twice, the copy goes into the bin.

![Four pictures. A thief copies a pouch without opening it. Hamza answers the question about the visa rules twice, which hurts nobody. Hamza pays 500 twice, and 1,000 are gone. In the second pouch the order is safe, because Hamza has already seen the number 2 and throws the copy away](./figures/copied.svg)
*Figure 4: Hamza can't tell the copy of a first pouch from the original. What's safe to do twice may travel first, the rest comes second.*

<a id="id-02"></a>
## `ID-02` The Lost Pouch
<!-- The Idea |  | Why only two folders wait, and why the number 7 never comes back -->
Henrietta has asked about visas, trade and the summer party. Each answer has four sheets. Hamza puts these twelve sheets into ten pouches, numbers the pouches from 1 to 10, and sends about three a day.

Pouch 7 falls off a cart. It held sheet 3 of the visas and sheet 3 of the trade.

Henrietta opens what arrives. All four sheets about the party are there, so she reads that folder to its end. Each sheet says which folder it belongs to and which place it has, so she knows exactly what's missing: number 3 in two folders. Those two wait, the party doesn't.

She tells Hamza what she has: "1 to 6, and 8 to 10." He sees the gap. He doesn't send pouch 7 again. He copies its two sheets, puts them into a new pouch, and gives it the next number, 11.

![Three pictures. Pouch 7 with sheet 3 of visas and trade falls off the cart. Henrietta can read the party folder completely and reports 1 to 6 and 8 to 10. Hamza sends pouch 11 with copies of the two sheets](./figures/lost-pouch.svg)
*Figure 5: The sheets are sent again, the pouch isn't. A number is used once and never again.*

Why the new number? Because of what comes back later. If she reports "I have 11", Hamza knows that it's about the copy. If there had been two pouches with the number 7, he'd have to guess which of them she means, and he couldn't even say how long the mail takes at the moment.

<a id="id-03"></a>
## `ID-03` Moving House
<!-- The Idea |  | How a conversation survives a new address, and what Hamza checks first -->
In the middle of a long letter from Hamza the roof of the embassy leaks, and Henrietta has to move the same day. In the old days that was the end of the conversation: for the ministry a conversation belonged to an address. A new address meant "Are you there?" again.

Now it belongs to a file. Early on Hamza had sent her, under the seal, a few more file numbers for later. She writes the next one, 7733, on her first pouch from the new house. Hamza looks into his book: 7733 is Henrietta, like 5108. He goes on where he stopped. The post sees a new number at a new address, and nothing on the pouch says that the lady from the old house lives there now.

But is she really there? Somebody could have put a wrong address on a pouch, to have a stranger buried under Hamza's long letter. So he first sends a test word to the new address and waits until it comes back. Until then he sends there at most three times as much as he has got from there.

![Three pictures. Henrietta crosses to her next number, 7733. Hamza sends a test word to the new house and at most three pouches. The word heather comes back, and he sends all the rest](./figures/moving-house.svg)
*Figure 6: The file number says who it is, the test word says that the address is right.*

<a id="id-04"></a>
## `ID-04` QUIC
<!-- The Idea |  | The same pouches between your phone and a server -->
Your phone is Henrietta. Hamza is a server: a computer far away that waits for questions and answers them. The two write to each other in small packets, thousands of times a day. For decades nearly all of these conversations followed the old way: the greeting first, then the keys, then the question. There was one set of rules for greeting, numbering and repeating, and another one for keys and papers. Each was made on its own, so one waits until the other is done. QUIC does all of it in one, and it seals nearly everything. One journey there and back between São Paulo and Frankfurt takes 200 milliseconds, a fifth of a second. So the first answer comes after 0.6 seconds in the old way, 0.4 with QUIC, and 0.2 with a ticket.

And your phone moves house every day. When you leave home, the Wi-Fi ends, the mobile network takes over, and your phone gets another address.

![A phone at home with one address and the same phone on the street with another. Both send through the network to the server, with the numbers 5108 and 7733. The network reads only address and number. The server knows that both belong together](./figures/phone.svg)
*Figure 7: Two addresses, two numbers, one conversation. Nothing that the network can read says that they belong together.*

| Word | At the embassy | What it means |
|---|---|---|
| Packet | a pouch | what travels through the network in one piece. It holds about as much text as half a printed page |
| Encryption | the seal | nobody on the way can read the inside or change it without being noticed |
| Handshake | hello, two halves of a key, the papers | the messages before the first question |
| Stream | a folder | one conversation of several that run at the same time, with an order of its own |
| Frame | a sheet, or a note such as "I have 1 to 6" | one piece inside a packet, which says what it is |
| Packet number | the number of the pouch | counts up and is never used twice |
| Connection ID | the file number | a name for the conversation that doesn't depend on the address |
| Round trip | a journey there and back | the time from sending something until the reaction to it |

**Where the picture stops being true.** Two halves of a real key could be copied on the road. In a computer the halves are numbers with a strange property: whoever sees both still can't compute the key in any useful time. The very first packets are the exception to "sealed": no secret exists yet, so they're closed with a key that everybody can work out. That's more like a paper band than a seal: it shows damage, but it keeps nobody from reading. Copying a pouch is hard, copying a packet is easy. And each side has a file number of its own: the phone writes the server's, the server writes the phone's.

**Where you've met it.** Watching YouTube or searching with Google in Chrome often goes over QUIC. A video call that goes on while you walk out of the door may use it, or a trick of its own. You don't see any of it: no symbol tells you which way your browser took.

**In one breath.** QUIC sends the greeting and the keys together, so the first answer needs one journey less, and with a ticket two. Every conversation in it waits only for its own missing pieces. And because it goes by a number of its own instead of your address, it can go on when your phone changes the network.

What's really in such a packet, who sends which one when, and what do you set on a server?

# Level 2: How it works
Henrietta is now an app on a phone in São Paulo, and Hamza is the server `ministry.example` in Frankfurt. A week has become 100 milliseconds. The app loads three texts at once: visas, trade and party.

The words for this level:

- **IP address, port**: where a packet goes. The address leads to the machine, the port to the program on it. Web servers listen on port 443.
- **UDP**: the plainest way to send. A **datagram** is one packet of UDP: it arrives whole or not at all, and nobody repeats it.
- **TCP**: the older transport. It numbers all bytes in one line, repeats what's lost, and lives in the **kernel**, the core of the operating system. QUIC lives in the program itself, as a library.
- **TLS 1.3**: the rules by which two programs agree on keys and prove who they are. Its proof, the papers, is a **certificate**: a small file, signed by an office that the browser trusts. Often there are two or three of them, a **chain**.
- **HTTP**: the language of questions (`GET /visas`) and answers. **HTTP/3** is HTTP over QUIC, **HTTP/2** is HTTP over TCP with several questions at once.
- **ACK**: the note "I have packets 1 to 6". Short for acknowledgment.
- **NAT**: the box at home or at the mobile operator that replaces your address by its own and remembers for a while which conversation is whose ([Private Addresses & NAT](../../ip-addressing/private-addresses-nat/README.md)).
- **Bit**: a 0 or a 1. A byte has eight of them, and each may carry a yes or no of its own.
- **Signature**: a number that only the owner of a secret key can make for a text, and that everybody can check with the public key in the certificate. **Checksum**: a short number computed from all bytes of a text. If one byte changes, it no longer fits.
- **Firewall**: a guard at the edge of a network that lets packets through or drops them, by address and port. **Balancer** or **gateway**: a machine in front of many servers that spreads the work among them.
- **DNS**: the directory of the internet. It answers which address belongs to a name such as `ministry.example`.
- **Hex**: bytes written with two characters each, from `00` to `ff`. `0x` in front says that hex follows.

![A UDP datagram holds addresses and ports, then a QUIC packet. The packet has a readable connection ID and a sealed part. In the sealed part lie two STREAM frames, one of stream 0 and one of stream 4](./figures/parts.svg)
*Figure 8: Pouch 7 as a packet. The network reads the outer two boxes, only the two ends read the frames.*

One question goes this way:

1. The app opens a stream, writes `GET /visas` into it and closes its side.
2. The QUIC library cuts the text into STREAM frames, puts them into a packet and gives it the next number.
3. It encrypts the packet, writes the connection ID in front, and hands it to UDP.
4. The server finds the connection by the ID, checks the seal and sorts the frames to their streams.
5. It answers in the same stream, and says in ACK frames which packets it has.
6. What isn't confirmed is sent again, in a packet with a new number.

## Reference connection
| Parameter | Value | Origin |
|---|---|---|
| Path | São Paulo to Frankfurt, 200 ms there and back, 1,500 bytes at most per packet | set, as on all pages about transport |
| Phone | `192.0.2.10` in the Wi-Fi, then `203.0.113.57` in the mobile network | set |
| Server | `ministry.example`, `198.51.100.44`, port 443, UDP and TCP | set |
| Connection IDs | 8 bytes. On packets to the server `c0ffee0000000001`, then `..02`: that's Hamza's 5108 and 7733. On packets to the phone `5e1f000000000001`, then `..02` | set |
| First datagram of the phone | 1,200 bytes, the least that's allowed [[1]](#r1) | standard |
| Certificates of the server | a chain of 2,500 bytes | set |
| All other messages of TLS from the server | 305 bytes: ServerHello 90, settings 100, proof 79 (with an elliptic key, 264 with RSA), Finished 36 | set |
| Streams | 0 visas, 4 trade, 8 party, each answer 2,000 bytes in 4 sheets of 500 | set |
| Sending | one packet every 5 ms, 10 packets for the three answers | set |
| Loss | packet 7 | set |

**set** is a value chosen for this page, **calc** is computed here, **standard** stands in the RFC, the public document that defines the protocol.

<a id="co-05"></a>
## `CO-05` Packets, Frames & Streams
<!-- Connection | The parts | Which part has a number, which has an order, and who may open one -->
A packet is only the vehicle. What has an order is the stream, and what's repeated is the frame. That's the main difference to TCP, where one numbering does everything.

| Part | Numbered by | Lost: what happens | Example |
|---|---|---|---|
| Datagram | nothing | nobody notices | 1,038 bytes from port 443 to the phone |
| Packet | packet number, one up each time | its frames go into a new packet, if they still matter | packet 7 |
| Frame | for data: stream and place in it | is written again | stream 0, from byte 1,000, 500 bytes |
| Stream | an ID of its own | waits for its own gap only | 0 = visas |

**An open stream costs nothing.** There's no "may I?" for a stream: the first frame with a new ID opens it. The last two bits of the ID say who opened it and whether both sides may write. In practice: count in steps of four [[1]](#r1):

| ID ends in (bits) | IDs | Opened by | Direction | HTTP/3 uses it for |
|---|---|---|---|---|
| 00 | 0, 4, 8 ... | client | both | one question and its answer |
| 01 | 1, 5, 9 ... | server | both | nothing |
| 10 | 2, 6, 10 ... | client | client to server | settings and other control |
| 11 | 3, 7, 11 ... | server | server to client | the same, other way |

**Order holds only within a stream.** If the party's text must come after the trade's, the program has to see to it, or use one stream for both. How much time this saves with real losses, and where it saves nothing, is measured in [Head-of-Line Blocking](../../tcp/head-of-line-blocking/README.md).

There's also a frame for data that nobody repeats, DATAGRAM, for voice and games. It's an extension that both sides must announce [[2]](#r2).

Sources: [[1]](#r1)[[2]](#r2)

<a id="co-06"></a>
## `CO-06` 1-RTT Handshake
<!-- Connection |  | How keys, proof and settings fit into one round trip -->
The first pouch carries everything that Henrietta can say without knowing anything: her half of the key, the name of the server she wants, and the rules she'd like. In the computer that's a **ClientHello**, a message of TLS 1.3. QUIC doesn't invent any cryptography of its own. It carries the messages of TLS in its own packets and takes its keys from there [[3]](#r3).

```mermaid
sequenceDiagram
    autonumber
    participant P as Henrietta's phone
    participant S as Hamza's server
    P->>S: Initial: ClientHello<br/>(key half, name, settings)
    S->>P: Initial: ServerHello (key half)
    S->>P: Handshake: settings,<br/>certificates, proof
    P->>S: Handshake: Finished
    P->>S: 1-RTT: GET /visas,<br/>/trade, /party
    S->>P: 1-RTT: done, answers
```

*Figure 9: The question leaves after one round trip. With TCP and TLS 1.3 it leaves after two.*

What TLS 1.3 does here, in four lines:

- **Two halves, one secret.** Each side sends a public number and keeps a private one. Both compute the same secret from them, and somebody who only saw the public ones can't.
- **The proof.** The server signs everything that was said so far with the key that belongs to its certificate. A stranger in the middle can't.
- **Finished.** Both send a checksum over the whole conversation, made with the new key. If somebody has changed a byte in the open part, it doesn't fit.
- **Settings.** Each side's limits for QUIC, the **transport parameters**, travel inside these messages: how much it's willing to store, how many streams it allows, after how much silence it hangs up.

After 200 ms the phone has the keys, after 400 ms the first byte of the answer. TCP with TLS 1.3 needs 600, an open connection 200 ([Three-Way Handshake](../../tcp/three-way-handshake/README.md)). So the best way to save a handshake is still not to need one.

Sources: [[1]](#r1)[[3]](#r3)

<a id="co-07"></a>
## `CO-07` 0-RTT
<!-- Connection |  | Which requests may travel in the first packet, and which never -->
With the ticket of an earlier visit the question lies in the first pouch. That's **0-RTT**: zero round trips before the request. The phone has kept two things from last time: the ticket with a secret, and the server's limits. It encrypts the request with a key made from that secret, and sends it right behind the ClientHello.

It's weaker than the rest in two points [[3]](#r3)[[4]](#r4):

- **It can be replayed.** Whoever records the first datagrams can send them again, to the same server or to another one of the same company. The server must reckon with doing it twice. It can let each ticket work only once, or remember the hellos of the last seconds and refuse copies [[21]](#r21). Both need a memory that all servers behind the name share.
- **It isn't protected against tomorrow.** If the secret behind the tickets gets stolen, recorded 0-RTT data can be read. The other data of the connection can't.

| Request | In 0-RTT? | Why |
|---|---|---|
| `GET /visas`, a page or an image | yes | reading it twice changes nothing |
| `GET /unsubscribe?user=5108` | no | it says GET and changes something. The method alone isn't enough |
| `POST /pay` | no | the money goes twice |
| `POST /pay` with a key against repeats | not at first | works only if all servers share the list of used keys |

**Who decides.** The client chooses what it sends early. The server can refuse all of it, and then the client repeats the request after the handshake: 400 ms, nothing lost but bytes. Or it answers a single request with `425 Too Early`, and the client asks again later [[4]](#r4). A gateway in front should add the line `Early-Data: 1` when it passes such a request on, so that the application behind it can say 425. nginx does it only if you write it down: `proxy_set_header Early-Data $ssl_early_data;` [[20]](#r20). If that line is missing, or your application doesn't know it, don't switch 0-RTT on for the whole site.

**An early answer isn't always complete early.** The server doesn't know yet whether the phone's address is true, so the three-times limit holds. After 1,200 bytes of hello and 1,200 bytes of request it may send 7,200. The rest waits for the phone's next packet, one round trip later, unless the phone also brought a proof of its address from last time ([PA-21](#pa-21)).

Sources: [[1]](#r1)[[3]](#r3)[[4]](#r4)[[20]](#r20)

<a id="co-08"></a>
## `CO-08` Connection IDs & Migration
<!-- Connection |  | How a download survives the way from the Wi-Fi to the mobile network -->
For TCP a connection is its four numbers: two addresses and two ports. If one of them changes, it's another connection, and the old one dies. QUIC puts the file number in their place. The receiver chooses it, and the sender writes it on every packet.

**Two kinds of moves:**

| | The phone changes the network | The NAT changes the address |
|---|---|---|
| Who notices | the phone | nobody but the server |
| Example | you leave the house | the NAT forgot the conversation during a pause, and gives it a new port |
| Connection ID | must be a new one from the list | stays, the phone doesn't know |
| What the server does | tests the new address, sends at most three times as much as it got until the test is back | the same |
| Speed | starts carefully again, the new path is unknown | may go on as before if only the port changed |

The rule "a new address, a new ID" protects you. With the same ID at both addresses, anybody who sees both networks could follow you from your home to the station [[1]](#r1). What's left to them is guessing: sizes and times of the packets, and the server's address, look the same on both sides.

**The list can run out.** Each side says how many unused numbers it's willing to keep for the other (`active_connection_id_limit`, at least 2), and gets a new one for each that it retires. A phone that has no fresh number left can't move.

**What isn't possible.** Only the client may move in version 1, and only after the handshake. The server can name one other address during the handshake, and that's all. And moving is a skill of the client's program: the library has to notice the new network, open a socket there and decide to change. Not every client does. A server or a balancer that sorts packets by address breaks it from the other end ([MI-26](#mi-26)).

Sources: [[1]](#r1)

<a id="co-09"></a>
## `CO-09` Credit & Idle Timeout
<!-- Connection |  | What limits a sender, and when a silent connection ends -->
Henrietta's desk has room for so many sheets and no more. So each side says in advance how much it's ready to store. The sender may go up to that point and then has to wait for more **credit**.

| Limit | Set at the start by | Raised by the frame | Counts |
|---|---|---|---|
| per connection | `initial_max_data` | MAX_DATA | all bytes of all streams |
| per stream | `initial_max_stream_data_...` | MAX_STREAM_DATA | bytes of one stream |
| number of streams | `initial_max_streams_bidi` | MAX_STREAMS | streams opened since the start, not those that are open now |

All three default to 0: a server that sets nothing lets nobody ask anything. The numbers are end points and not amounts, so a frame that arrives twice does no harm. TCP has the same for its one line, called the window. How to choose the size is computed in [Flow Control](../../tcp/flow-control/README.md), and those sums hold here too.

**Two levels can block each other.** Say the connection may store 100 KB, and the visas and the trade fill it with text behind their gaps. Now sheet 3 of the visas is missing, and it's the only thing that would free space. Can it be sent? Yes: credit counts places in the stream, and that place was paid for the first time. But a program that waits for the *party* before it reads the *visas* can stand still forever. Read every stream that you've allowed, or allow fewer.

**Silence.** Each side names an idle time, and the shorter one counts. After it the connection ends without a word. NATs forget faster: many drop an entry for UDP after 30 seconds or so, which is why the standard speaks of a packet every 30 seconds if a connection has to stay reachable [[1]](#r1). On a phone each of them wakes the radio. An app that only asks questions doesn't need it: its next packet makes a new entry, and the server sees a changed port.

Sources: [[1]](#r1)

<a id="us-10"></a>
## `US-10` Finding QUIC & Falling Back
<!-- Using It | In practice | How a browser learns of it, and what happens where UDP is blocked -->
A browser that sees `https://ministry.example` for the first time doesn't know whether the server speaks QUIC, and it doesn't know whether the network lets it through. Both need an answer that costs no time.

- **Learning**: the server says so in an HTTP answer over TCP: `Alt-Svc: h3=":443"; ma=86400`. That means "HTTP/3 also here, on UDP port 443, remember it for a day". A record in the DNS can say it even before the first visit.
- **Trying**: next time the browser starts QUIC, and a little later TCP as well. Whoever is first gets the question. In Google's report of 2017 TCP got its start up to 300 ms after QUIC [[5]](#r5).
- **Remembering**: if QUIC failed here, the browser leaves it for a while.

![The browser sends a QUIC hello at 0 ms, which gets lost. At 300 ms it sends a TCP hello, and the yes comes back at 500 ms](./figures/race.svg)
*Figure 10: Where UDP is blocked, nobody says so. The packet just disappears, and only the second way brings an answer. With a head start of 300 ms.*

In that network the first answer comes after 300 + 600 = 900 ms (**calc**). It works, it's only slower. That's why such a network is found late ([OP-30](#op-30)).

So **a server for the open internet needs both**: QUIC and TCP, with the same content. A small share of the networks lets no UDP through. The same report counted 4.4 % of the clients for whom QUIC didn't work, because it was blocked or the way was too narrow for its packets. Those that were looked at by hand sat mostly in company networks.

Sources: [[5]](#r5)

<a id="us-11"></a>
## `US-11` QUIC vs TCP + TLS
<!-- Using It |  | What you gain, what you pay, and when to stay with TCP -->
| | TCP + TLS 1.3 | QUIC |
|---|---|---|
| New connection, first byte of the answer | 3 round trips, 600 ms | 2 round trips, 400 ms |
| With a ticket | 2 round trips (TLS early data) | 1 round trip |
| Encrypted | the content | the content, the packet number, nearly all control |
| One lost packet stops | everything behind it | the streams that had bytes in it |
| New address | connection dies | goes on, if the client can do it |
| Confirmations | ranges as an option, at most 3 or 4 per packet | ranges always, as many as fit |
| Lives in | the kernel, for all programs | a library, in every program |
| New version arrives with | an update of the operating system | an update of the app |
| Processor time per byte | low, the network card helps | more, see [OP-27](#op-27) |
| Tools on the way see | sequence numbers, losses, round trip | IDs, sizes, maybe one bit |

```mermaid
flowchart TB
    A{"Who are your clients?"} -->|"phones, browsers,<br/>far away or on bad networks"| Q["QUIC, with TCP<br/>as the second way"]
    A -->|"servers in the<br/>same data center"| B{"Many separate<br/>streams and losses?"}
    B -->|"no, the usual case"| T["TCP: less processor time,<br/>better tools"]
    B -->|yes| M["Measure both"]
    A -->|"one large file over a<br/>fast, clean line"| T
```

*Figure 11: QUIC pays where round trips are long or paths are bad. Between two machines in one hall there's little to save.*

A fast line is where it can lose. A study of 2023 found that over a fast line HTTP/3 delivered up to 45.2 % less data per second than HTTP/2, and it puts that down to the work at the receiver [[6]](#r6).

Sources: [[5]](#r5)[[6]](#r6)

<a id="us-12"></a>
## `US-12` Switching It On
<!-- Using It |  | A server configuration, line by line, and the five things that are forgotten -->
With nginx, a common web server, QUIC is one more `listen` line next to the one for TCP. This block follows the manual [[7]](#r7). It hasn't been run for this page.

```nginx
server {
    listen 443 quic reuseport;
    listen 443 ssl;
    http2 on;
    server_name ministry.example;
    ssl_certificate     /etc/ssl/ministry.crt;
    ssl_certificate_key /etc/ssl/ministry.key;
    ssl_protocols TLSv1.2 TLSv1.3;
    quic_retry off;
    quic_gso on;
    quic_host_key       /etc/ssl/quic_host.key;
    add_header Alt-Svc 'h3=":443"; ma=3600' always;
    location / { root /srv/ministry; }
}
```

| Line | What it does | What goes wrong |
|---|---|---|
| `listen 443 quic reuseport` | UDP port 443. `reuseport` gives each worker process a socket of its own | it stands in one `server` block per address and port only |
| `listen 443 ssl` | the second way over TCP | without it clients behind a UDP block get nothing. QUIC itself always uses TLS 1.3, `TLSv1.2` is there for old clients over TCP |
| `quic_gso on` | hands the kernel large pieces that it cuts itself. Off by default | Linux only |
| `quic_retry off` | the default. `on` proves every address first, for one more round trip. Only then nginx also hands out tokens for the next visit | during an attack it helps, on normal days it costs each new client 200 ms |
| `quic_host_key` | the secret for tokens and resets | without it nginx makes a new one at each reload, and the old tokens are worthless |
| `add_header Alt-Svc` | tells browsers | a `location` with an `add_header` of its own drops this one |

Five things that are often forgotten:

1. **The firewall** has to let UDP 443 in and out, in the cloud's rules as well. And the block above listens on IPv4 only. If the name also has an address of IPv6, the newer and longer kind, both `listen` lines are needed a second time, with `[::]:443`.
2. **Start with a short `ma`.** Browsers remember the offer for that long. With a day, a mistake lasts a day.
3. **The module is called experimental** in nginx's own manual. It isn't built in by default, but nginx's own packages for Linux contain it [[7]](#r7). `nginx -V` shows whether yours does: look for `--with-http_v3_module`.
4. **Moves need more**: `quic_bpf on;` in the outermost part of the file, if several workers run, and a balancer in front that knows connection IDs ([MI-26](#mi-26)).
5. **`ssl_early_data`** is a switch of its own and off by default. With OpenSSL it works for QUIC only from nginx 1.29.1 and OpenSSL 3.5.1 on [[7]](#r7). Leave it off until [CO-07](#co-07) is answered for every address.

Sources: [[7]](#r7)

You can now say what happens. But who computes the first key if there's no secret, what stops somebody from using the server as a cannon, and what do the bytes look like?

# Level 3: Under the hood
The same connection once more, now with its bytes and its times.

| What engineers need besides | Value | Origin |
|---|---|---|
| Version on the wire | `00000001` (RFC 9000, 2021), version 2 is `6b3343cf` (RFC 9369, 2023) | standard |
| Encryption of the first packets | AES-128-GCM with keys from the connection ID | standard |
| Seal per packet | 16 bytes | standard |
| Loss is assumed after | 3 later packets, or 9/8 of a round trip | standard [[8]](#r8) |
| Longest wait before a confirmation, `max_ack_delay` | 25 ms | standard, the default |
| First guess of the round trip | 333 ms | standard |
| First window of the sender | 10 packets, 12,000 bytes here | standard |

<a id="hs-13"></a>
## `HS-13` Handshake in Slow Motion
<!-- Handshake | The first 400 ms | Which packet leaves when, and what each side can do from then on -->
Hello, half a key, papers, question, answer: here are Henrietta's four weeks as 400 milliseconds. Watch what changes in the two boxes. The packet matters less than what its receiver can do afterwards.

![Animation in eight steps. The phone sends its hello at 0 ms. The server gets it at 100 ms and answers with its key half and its certificates. At 200 ms the phone has all keys and sends its proof with three questions. At 300 ms the address is proven and the answers leave. At 400 ms the first byte is here](./figures/handshake.svg)
*Figure 12: One new connection. The question leaves in the same moment in which the phone has the keys.*

| Time | From | Datagrams | In them | From then on |
|---:|---|---|---|---|
| 0 ms | phone | 1 of 1,200 bytes | Initial 0: ClientHello, PADDING | |
| 100 ms | server | 3, up to 3,600 bytes | Initial 0: ACK, ServerHello. Handshake 0 to 2: settings, certificates, proof, Finished | the server can seal answers |
| 200 ms | phone | 1 or 2 | Initial 1: ACK. Handshake 0: ACK, Finished. 1-RTT 0: three questions | the phone has all keys |
| 300 ms | server | 1, then one every 5 ms | 1-RTT 0: HANDSHAKE_DONE. 1-RTT 1 to 10: the answers | the address is proven |
| 400 ms | phone | | reads the first sheet of the visas | |

The computers' own time is left out: some tenths of a millisecond for the signature, less for the rest.

**What a lost first packet costs.** Nobody has measured the round trip yet, so the phone takes 333 ms as a guess and repeats its hello after 3 × 333 ms, about 1 second [[8]](#r8). That's five round trips on this path. The first packet is the most expensive one to lose, as with TCP.

Sources: [[1]](#r1)[[3]](#r3)[[8]](#r8)

<a id="hs-14"></a>
## `HS-14` Packet Number Spaces
<!-- Handshake |  | Why three packets of one connection can all have the number 0 -->
In the table above there are three packets with the number 0 from each side. That's no mistake. Each stage of the handshake has its own keys, and packets of different stages can overtake each other. So there are three separate counters, each with its own confirmations [[1]](#r1):

| Space | Packets in it | Key comes from | Holds | Thrown away |
|---|---|---|---|---|
| Initial | Initial | the connection ID, everybody can compute it | the two halves of the key | as soon as Handshake packets are in use |
| Handshake | Handshake | the shared secret | certificates, proof, Finished | when the handshake is confirmed |
| Application | 0-RTT and 1-RTT | ticket (0-RTT), shared secret (1-RTT) | streams and everything else | at the end |

**0-RTT and 1-RTT share a counter** although their keys differ. That way one ACK frame can confirm an early question like any other.

Why not one counter for all? An ACK would then have to say "I have packet 2" about a packet that it can't open yet, or betray in an open packet what arrived under the seal. With three counters an ACK only speaks about packets that were protected as well as itself.

Throwing the keys away early has a use too: a stranger can forge Initial packets, because the key is public. After the first round trip nobody listens to them any more.

Sources: [[1]](#r1)[[3]](#r3)

<a id="pf-15"></a>
## `PF-15` Long Header
<!-- Packet Format | Byte by byte | What a stranger can read in the first packet -->
These are the first bytes of a real Initial packet. It isn't ours: it's the sample from the appendix of RFC 9001, printed there with all its keys, so that everybody can check their own program against it [[3]](#r3).

![The first 24 bytes in rows of eight. First byte c0, version 00000001, length 08, connection ID 8394c8f03e515708, length 00, token length 00, length 449e, packet number 7b9aec34, then sealed content](./figures/long-header.svg)
*Figure 13: The first 18 bytes are for everybody. From the packet number on, only somebody with the key reads the true values.*

| Bytes | Value | Meaning |
|---|---|---|
| 0 | `c0` | bits `11` = long header and "I'm QUIC", then `00` = Initial. The last four bits are masked |
| 1 to 4 | `00000001` | version 1 |
| 5 | `08` | the receiver's connection ID has 8 bytes |
| 6 to 13 | `8394c8f03e515708` | that ID. In a client's first packet it's random, because the server hasn't chosen one yet |
| 14 | `00` | the sender's own ID has 0 bytes: "I need none" |
| 15 | `00` | no token |
| 16 to 17 | `449e` | length of the rest: 0x049e = 1,182 bytes. The first bits `01` say "a number of two bytes" |
| 18 to 21 | `7b9aec34` | the packet number, masked |
| 22 to 1,199 | `d1b1...` | sealed content of 1,162 bytes and the seal of 16 |

The sum fits: 18 + 1,182 = 1,200, and 1,182 = 4 + 1,162 + 16.

The two bits for the kind are 00 Initial, 01 0-RTT, 10 Handshake, 11 Retry. In version 2 they mean something else on purpose, so that no box on the way gets used to them [[9]](#r9). What will stay the same in every version is little: the first bit, the place of the version and the two IDs.

Sources: [[3]](#r3)[[9]](#r9)

<a id="pf-16"></a>
## `PF-16` Unsealing a Packet
<!-- Packet Format |  | How a program of 137 lines opens the first packet of a stranger -->
The first packet has to be readable for a server that has never met the client. So its key is computed from things that stand in the open: a constant from the standard and the connection ID in the packet. That's no secrecy, and it isn't meant to be. It keeps old boxes from getting used to the content, and accidents are noticed.

```mermaid
flowchart LR
    A["connection ID<br/>+ constant of the RFC"] --> B["secret"]
    B --> K["key and iv"]
    B --> H["key for the header"]
    H --> M["mask"]
    S["16 sealed bytes,<br/>the sample"] --> M
    M --> N["true packet number"]
    N --> O["check the seal,<br/>then decrypt"]
    K --> O
```

*Figure 14: First the header, then the content. The number is needed to open the content, and the content is needed to find the number.*

[`initial.py`](./initial.py) does this for the packet above with nothing but Python's standard library, AES included. First the keys and the mask:

```text
$ python3 initial.py steps
connection ID  8394c8f03e515708   readable
key            1f369613dd76d5467730efcbe3b1a22d
iv             fa044b2f42a3fd3b46fb255c
hp             9f50449e04a0e810283a1e9933adedd2
sample         d1b1c98dd7689fb8ec11d242b123dc9b   bytes 22 to 37
mask           437b9aec36
first byte     c0 -> c3    packet number 7b9aec34 -> 00000002
nonce          fa044b2f42a3fd3b46fb255e   iv with the packet number mixed in
```

By hand for the first byte: `c0` with the last four bits of `43` mixed in is `c0` XOR `03` = `c3`. Its last two bits are `11` = 3, so the number has 3 + 1 = 4 bytes. `7b9aec34` XOR `7b9aec36` = `00000002`: packet number 2. All these values stand in the RFC too, and the program compares them.

Then the content:

```text
$ python3 initial.py
1200 bytes, 22 of header, 1162 of content, 16 of seal
frame 06 CRYPTO   offset 0, 241 bytes: a ClientHello
  server name     example.com
  protocol        alpn
  key share       9370b2c9caa47fbabaf4559fedba753d ... 32 bytes
frame 00 PADDING  917 times
```

So **everybody on the way can read the name of the server** in the first packet, with some effort. What travels in Handshake and 1-RTT packets, they can't. (An extension of TLS that also hides the name is called Encrypted Client Hello.)

**Why mask the packet number at all?** If it were open, somebody who sees both networks could link the Wi-Fi and the mobile network by it: 4,711 here, 4,712 there. And boxes would start to sort and to count by it, as they did with TCP ([TCP/IP Model](../../network-models/tcp-ip-model/README.md) tells what followed).

**Why the number never comes twice**: it's mixed into the nonce, the value that makes each encryption different. Two packets with the same key and the same nonce would betray their content. In QUIC the rule "a new number for each packet" is a rule of the encryption first. If the numbers of a key are used up, the connection must end. In practice the key is changed long before that, with one bit in the header as the signal.

One changed bit is enough: `python3 initial.py flip` turns over a single one in the middle, and the program answers "the seal is broken, packet thrown away".

Sources: [[3]](#r3)

<a id="pf-17"></a>
## `PF-17` Short Header
<!-- Packet Format |  | What's left to see once the keys are there -->
After the handshake every byte counts, so most of the header disappears. Here's pouch 7 of the reference connection, before the mask:

![Short header in rows of eight bytes: first byte 40, connection ID 5e1f000000000001 in eight bytes, packet number 07, then sealed frames starting with 0e 00 43e8 41f4](./figures/short-header.svg)
*Figure 15: 10 bytes of header in front of 1,012 bytes of frames. Version, lengths and the sender's ID are gone.*

The *receiver* has chosen the ID. Pouch 7 goes to the phone, so the phone's number stands there. Many clients choose one of 0 bytes, because they have only this connection at the port. Then the header has 2 bytes.

The first byte, bit by bit [[1]](#r1):

| Bits | Name | Readable? | Meaning |
|---|---|---|---|
| `0` | form | yes | short header |
| `1` | fixed | yes | "I'm QUIC", so that several protocols can share a port |
| `0` | spin | yes | may flip once per round trip, for people who measure ([OP-28](#op-28)) |
| `00` | reserved | masked | must be 0 |
| `0` | key phase | masked | flips when the keys are changed |
| `00` | number length | masked | 00 = 1 byte, 11 = 4 bytes |

**The length of the ID isn't in the packet.** Whoever has chosen it knows it. Everybody else, a balancer for instance, has to be told.

**The number is cut.** Only its last 1 to 4 bytes travel. The receiver completes it with the number that's nearest to the one it expects. So the sender must take enough bytes to cover twice what's unconfirmed: with 40 packets on the way, as here, 1 byte (256 values) is enough. A sender that fills 1 Gbit/s on this path has 20,833 packets of 1,200 bytes on the way and needs 2 bytes (65,536 values).

The bill for pouch 7: 10 + 2 × (6 + 500) + 16 = **1,038 bytes** in the datagram, 38 of them for QUIC (**calc**).

Sources: [[1]](#r1)

<a id="pf-18"></a>
## `PF-18` Variable-Length Integers & Frames
<!-- Packet Format |  | How numbers are written, and what the most common notes look like -->
Offsets grow to billions, and most are small. So nearly every number in QUIC says itself how long it is, with its first two bits [[1]](#r1):

| First bits | Bytes | Up to | Example |
|---|---:|---:|---|
| 00 | 1 | 63 | `07` = 7 |
| 01 | 2 | 16,383 | `43e8`: 0x43e8 - 0x4000 = 0x03e8 = 1,000 |
| 10 | 4 | 1,073,741,823 | `80010000` = 65,536 |
| 11 | 8 | 4.6 × 10^18 | |

And here's the start of pouch 7 after the seal is off: `0e 00 43e8 41f4` and 500 bytes of text.

| Bytes | Meaning |
|---|---|
| `0e` | STREAM. Type 08 with switches: 04 = offset follows, 02 = length follows, 01 = the last piece of the stream |
| `00` | stream 0, the visas |
| `43e8` | from byte 1,000 of this stream |
| `41f4` | 500 bytes long |

The frames that you meet most:

| Type | Frame | Repeated if lost? |
|---|---|---|
| `00`, `01` | PADDING, PING | no |
| `02`, `03` | ACK | no, the next ACK says more |
| `04`, `05` | RESET_STREAM, STOP_SENDING: "I break off", "please stop" | yes |
| `06` | CRYPTO: the messages of TLS, with an offset like a stream | yes |
| `07` | NEW_TOKEN | yes |
| `08` to `0f` | STREAM | yes, unless the stream was broken off |
| `10`, `11`, `12`, `13` | MAX_DATA, MAX_STREAM_DATA, MAX_STREAMS | with today's value |
| `18`, `19` | NEW_CONNECTION_ID, RETIRE_CONNECTION_ID | yes |
| `1a`, `1b` | PATH_CHALLENGE, PATH_RESPONSE: the test word | the question with a new word, the answer never |
| `1c`, `1d` | CONNECTION_CLOSE | only as an answer to further packets |
| `1e` | HANDSHAKE_DONE | yes |
| `30`, `31` | DATAGRAM | never |

A receiver that finds an unknown type closes the connection. So a new frame needs an announcement in the handshake first.

Sources: [[1]](#r1)[[2]](#r2)

<a id="pf-19"></a>
## `PF-19` Coalesced Packets & 1,200 Bytes
<!-- Packet Format |  | Several packets in one datagram, and why the first one is stuffed with zeros -->
During the handshake small packets with different keys leave at the same moment. Each in a datagram of its own would cost 28 bytes of UDP and IP every time. So several long headers may follow each other in one datagram, and the length field says where the next one begins. A packet with a short header has no length, so it can only be the last.

![Three datagrams from the server. The first holds Initial 0 with its key half and Handshake 0 with the first part of the certificates. The second holds Handshake 1, the third Handshake 2 with the last part and Finished](./figures/coalesced.svg)
*Figure 16: The server's first answer in the reference connection. Two keys, four packets, three datagrams.*

**The stuffing.** In the sample packet above, 917 of 1,200 bytes are zeros. It has to be so: each datagram with a client's Initial must have at least 1,200 bytes [[1]](#r1). That has two reasons.

- **It tests the path.** QUIC doesn't work on paths that carry less. Better to find that out now than in the middle of an answer.
- **It makes attacks expensive.** The server may send three times what it got. If the hello were 300 bytes, that would be 900, and about 500 of them for certificates: too little for nearly every chain.

Later the sender may try larger packets, step by step, and it notices from the missing ACK if one was too large. The layer below, IP, could cut a large datagram into pieces. QUIC forbids that where it can, so a datagram that's too large is lost and not split.

Sources: [[1]](#r1)

<a id="pa-20"></a>
## `PA-20` Anti-Amplification Limit
<!-- Proving an Address | Three times | What a certificate of 4,000 bytes costs, and why a longer hello helps -->
Until Hamza knows that somebody lives at the address, he sends at most three times what he got. Otherwise anybody could write a victim's address on 1,200 bytes and have many times as much delivered there. ([UDP](../udp/README.md) tells how such attacks grow large.)

The limit ends when a packet arrives that's sealed with the Handshake keys. Only somebody who has read the server's answer can make one, so somebody at that address really reads.

**The limit decides about a round trip.** 3 × 1,200 = 3,600 bytes have to hold the server's half of the key, the certificates and the proof. If the certificates are too long, the server stops in the middle and waits for a sign of life.

```text
$ python3 firstflight.py
chain of certificates   client sends 1 datagram   client sends 2
         1,000 bytes              400 ms              400 ms
         2,500 bytes              400 ms              400 ms
         3,000 bytes              400 ms              400 ms
         4,000 bytes              600 ms              400 ms
         6,000 bytes              600 ms              600 ms
         8,000 bytes              600 ms              600 ms
largest chain without an extra round trip: 3,097 and 5,464 bytes
```

![Steps. With one datagram the first byte comes after 400 ms up to 3,097 bytes of certificates and after 600 ms above. With two datagrams the step lies at 5,464 bytes](./figures/firstflight.svg)
*Figure 17: One byte too much costs a whole round trip, and QUIC is as slow as TCP. Computed by firstflight.py.*

**By hand**: three datagrams of 1,200 bytes. In the second and the third 27 + 16 + 5 bytes go to header, seal and frame, so 1,152 are left. The first also holds the server's Initial packet of 144 bytes (28 header, 16 seal, 5 ACK, 5 frame, 90 ServerHello) and has 1,008 left. Together 2 × 1,152 + 1,008 = 3,312. The other TLS messages take 305 - 90 = 215, and 3,097 remain for the certificates. (The 305 bytes are set in the reference table. With other settings the limit moves by as much, so measure your own server.) With an RSA key the proof is 185 bytes longer, and 2,912 remain.

How often does it happen? Fastly, which runs servers for many websites, looked at its own connections in 2020: between 40 and 44 % of the uncompressed chains were too long. After compression it was 1 to 9 % [[10]](#r10). A study of 2022 found 35 % of the server certificates above the limit [[11]](#r11).

| Cure | Saves | Doesn't help if |
|---|---|---|
| no needless certificates in the chain | up to everything above the limit, for free | the chain is already minimal |
| an elliptic key for your own certificate instead of RSA | about 200 bytes in the certificate and 185 in the proof, even if the office signs with RSA | the chain is long because of the certificates above yours, or old clients only accept RSA |
| compressed certificates | 34 % in the median of Fastly's too long chains | the client doesn't offer it |
| a token from the last visit | the limit itself | it's the first visit |

**A new kind of key helps by accident.** To be safe against future quantum computers, browsers now add a second key half of 1,184 bytes to their hello [[12]](#r12). It no longer fits into one datagram, so the client sends two, and the server may answer with 7,200 bytes. The server's own half grows by 1,088, so the step moves from 3,097 to 5,464 bytes and not to twice as much.

**The trap in the limit.** Say the server has used up its 3,600 bytes, and one of its datagrams gets lost. It may not repeat it. The phone has nothing more to say. Both wait forever. That's why the standard makes the client send something when its timer ends, even if nothing is missing on its side [[1]](#r1).

Sources: [[1]](#r1)[[10]](#r10)[[11]](#r11)[[12]](#r12)

<a id="pa-21"></a>
## `PA-21` Retry & Tokens
<!-- Proving an Address |  | How a server under attack proves an address without remembering anything -->
Each hello makes the server work: it computes a key, signs, and keeps the state of the connection. A flood of forged hellos can drown it, although each answer is small. So the server can first ask back, without remembering anything.

```mermaid
sequenceDiagram
    participant P as Phone
    participant S as Server
    P->>S: Initial: hello
    S->>P: Retry: token<br/>(nothing stored)
    P->>S: Initial: hello + token
    Note over S: the token fits<br/>this address and<br/>isn't old: go on
    S->>P: Initial, Handshake
```

*Figure 18: The server puts its memory into the client's hands, sealed.*

The token holds the client's address and the time, encrypted with a key that only the servers know. If it comes back from the same address, somebody lives there. Then the three-times limit falls too.

It costs a round trip, 600 ms instead of 400 (**calc**). So it's for bad days. For good ones there's NEW_TOKEN: a frame at the end of a normal connection, with a token for the *next* one. With that the phone proves its address in its first packet, and a 0-RTT answer may be as long as the window allows.

Two mistakes are common. If each server has its own key for tokens, the next server refuses what the first has given out: all behind one balancer need the same (`quic_host_key` in nginx, which gives out and checks tokens only with `quic_retry on`). And a token without a date is a ticket for attackers, who can collect them.

Sources: [[1]](#r1)[[7]](#r7)

<a id="pa-22"></a>
## `PA-22` Version Negotiation & Greasing
<!-- Proving an Address |  | How QUIC keeps the post from getting used to it -->
Henrietta's post had got used to its envelopes. The same happened to TCP: boxes on the way believed that they knew what a packet has to look like, and threw away whatever was new. QUIC hides what it can, and what it can't hide, it changes on purpose.

| Means | What happens | What it's for |
|---|---|---|
| asking for a version | the client writes the version that it wants. A server that doesn't know it answers with a packet of version 0 that lists what it can do. The client starts again, one round trip later | a new version can start before everybody knows it |
| greasing | versions of the form `?a?a?a?a` will never exist. Clients and servers put them into lists now and then | a program that stumbles over them is found today, not when a real new version comes |
| the fixed bit | may be set at random, if the other side has allowed it [[13]](#r13) | nobody can sort packets by it any more |
| version 2 | another number, another constant, other codes for the kinds of packets, and nothing better | in the words of its standard, "to combat various ossification vectors": the way to a version 3 mustn't rust shut [[9]](#r9) |

The list of versions isn't protected when it arrives, because no keys exist yet. A stranger could forge it to push both to an older version. For that reason there's an extension that repeats the choice inside the protected handshake.

Sources: [[1]](#r1)[[9]](#r9)[[13]](#r13)

<a id="lr-23"></a>
## `LR-23` Packet Numbers & ACK Ranges
<!-- Loss Repair | Pouch 7 | What seven bytes say about ten packets, and when 7 counts as lost -->
"I have 1 to 6, and 8 to 10." Here's that sentence as it travels: `02 0a 00 01 02 00 05`.

![Ten packets in a row. 1 to 6 have arrived and form one range, 7 is lost, 8 to 10 form the other range](./figures/ranges.svg)
*Figure 19: Two ranges, seven bytes. A connection with one gap doesn't need more.*

| Byte | Meaning |
|---|---|
| `02` | ACK |
| `0a` | the largest number that I have: 10 |
| `00` | it was confirmed at once (otherwise the wait, in steps of 8 µs) |
| `01` | one more range follows |
| `02` | the first range has 2 more below 10: 8 to 10 |
| `00` | gap: this number plus 1 is missing, so one packet, 7 |
| `05` | the next range has 5 more below 6: 1 to 6 |

The story counts from 1, and so does the program below. Real numbers begin with 0, and here 0 was HANDSHAKE_DONE. The phone would list it too, so the last byte would be `06`: 0 to 6. It may leave out old numbers only when it knows that an earlier ACK for them has arrived.

**When is 7 lost?** Packets can overtake each other, so a gap isn't a loss yet. The rule has two halves [[8]](#r8):

- **three later packets are confirmed.** 10 is there, and 7 ≤ 10 - 3. That's the case here, at 545 ms.
- **or it's older than 9/8 of a round trip**, and a later one is confirmed. 7 left at 330 ms, so that would be 330 + 225 = 555 ms. Here the first half is 10 ms faster.

Then its content goes into packet 11 at 545 ms and arrives at 645. The party was complete at 445.

**What the new number is good for.** Suppose the repeat also were called 7. When "I have 7" arrives, the server can't tell whether it's the first (late) or the second. It measures 215 ms too much or too little for the round trip, and its next timer is wrong. TCP has lived with that for decades and knows tricks against it ([Retransmission](../../tcp/retransmission/README.md)). In QUIC the question doesn't come up.

**One difference to TCP is easy to miss**: what's confirmed in QUIC stays confirmed. A TCP receiver may take a confirmed range back when it's short of memory, so a TCP sender keeps everything until the line is closed up. A QUIC sender can free the bytes at once.

Sources: [[1]](#r1)[[8]](#r8)

<a id="lr-24"></a>
## `LR-24` Probe Timeout
<!-- Loss Repair |  | What happens when the last packet of an answer is lost -->
Loss is found by what comes after. After the last pouch nothing comes. For that case the server has a timer, the **PTO**, the probe timeout [[8]](#r8):

PTO = smoothed round trip + 4 × its variation (at least 1 ms) + the longest wait of the other side

| | Round trip | 4 × variation | Wait | PTO |
|---|---:|---:|---:|---:|
| after the first measurement | 200 ms | 4 × 100 = 400 | 25 | 625 ms |
| on a calm path, after many | 200 ms | 1 | 25 | 226 ms |
| with a variation of 10 ms | 200 ms | 40 | 25 | 265 ms |

([Head-of-Line Blocking](../../tcp/head-of-line-blocking/README.md) calculates with one set rule for all its designs, to compare them fairly. These are QUIC's own.) When the timer ends, nothing is declared lost. The server only sends one or two packets that have to be confirmed, with new data or old. The ACK for them shows the gap, and the normal rule repairs it. If no answer comes, the next wait is twice as long.

By hand for packet 10, lost on the calm path: sent at 345 ms, probe at 345 + 226 = 571, arrives at 671 with the last two sheets in it. Without the loss it would have been 445.

What the sender does with its speed after a loss is the business of [congestion control](../../tcp/congestion-control/README.md). The standard describes a simple one, and allows any other [[8]](#r8). It's a part of the library, so two apps on one phone can use different ones.

Sources: [[8]](#r8)

<a id="mi-25"></a>
## `MI-25` Migration in Slow Motion
<!-- On the Move | The phone leaves the house | What's lost, what's sent twice, and what TCP would have taken -->
Henrietta's roof leaks at 422 ms. The server is sending one long answer now: a photo of the party in 100 sheets of 1,000 bytes, one every 5 ms. Five have arrived. We assume that this connection has been busy before, so that its window allows 40 unconfirmed packets. A fresh one would stop after 10 and wait, and the move would cost it only sheets 6 to 10.

![Animation in eight steps. At 422 ms the phone leaves the Wi-Fi and writes from its new address with its next connection ID. At 522 ms the server gets it and sends a test and two sheets. At 722 ms the test is back, and the missing sheets are sent again. At 1,282 ms the photo is complete](./figures/migration.svg)
*Figure 20: What flew to the old address is lost. But the conversation goes on after half a round trip, and the server knows exactly what's missing.*

This is the output of [`step3.py`](./build/step3.py), which you'll build below. The datagrams are real, only the clock is pretended:

```text
$ python3 step3.py
422 ms  phone leaves the Wi-Fi with 5 of 100 sheets and writes from its new address
522 ms  server gets 1200 bytes for connection ..02 from a new address
535 ms  server stops: 1200 bytes came from this address, 3242 went there
625 ms  phone gets the first sheet at the new address
722 ms  server has its test back: the address is real
722 ms  server reads: 1 to 5, 46 arrived, lost: 6 to 43
725 ms  server reads: 1 to 5, 46 to 47 arrived, lost: 44
730 ms  server reads: 1 to 5, 46 to 48 arrived, lost: 45
1282 ms  phone has all 100 sheets
```

| Time | What happens | By hand |
|---:|---|---|
| 422 ms | the phone changes the network and sends 1,200 bytes with the ID ..02 | it has sheets 1 to 5 |
| 522 ms | the server sees a known ID at a new address. It sends the test, 1,200 bytes | until now it had sent sheets up to 45 |
| 525, 530 ms | sheets 46 and 47 | 1,200 + 2 × 1,021 = 3,242 bytes |
| 535 ms | the next one would make 4,263, more than 3,600. It stops | |
| 625 ms | the first sheet at the new address | 203 ms after the move |
| 722 ms | the test is back, the limit is gone | 422 + 100 + 200 |
| 722 to 730 ms | the ranges show the gap: 6 to 45, 40 sheets | (522 - 422 + 100) / 5 = 40 |
| 1,282 ms | 40 lost and 53 unsent sheets have arrived | 722 + 92 × 5 + 100 |

The ranges in the output count packets, not sheets. Up to 45 they're the same. Packet 46 is the test, so sheets 46 and 47 travel in packets 47 and 48.

A photo that nobody interrupts is complete after 895 ms. And TCP? Its connection dies with the address, and a new one begins: three round trips until the first new sheet, 422 + 600 = 1,022 ms, and 94 more steps of 5 ms until the last, 1,492 ms.

![Three curves of sheets over time. Without a move 100 sheets are there at 895 ms. QUIC stands nearly still from 422 to 822 ms and is done at 1,282. TCP stands still until 1,022 and is done at 1,492](./figures/moving.svg)
*Figure 21: The move costs QUIC 387 ms and TCP 597. The curves leave out that both have to find their speed again on the new path. Computed by moving.py.*

**The model is kind to TCP.** Its new connection starts in the very moment of the move and asks only for the missing sheets. Real apps often notice much later, by a timer, and load the file from the start. It's kind to QUIC too: the phone needs time to join the mobile network, and after the move the server has to begin with its first window again, 10 packets, because it doesn't know the new path [[1]](#r1). With that window the 93 sheets would need several round trips more, for both.

![A steel lattice mast above green trees, with long upright antennas in three rings](./figures/cell-tower.jpg)
*Figure 22: The other end of the move: a mast with antennas for mobile phones in Knoxville, Tennessee. From here on the operator gives the phone its address, and it has nothing to do with the one from the Wi-Fi. Photo: David Ratledge, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0), [source](https://commons.wikimedia.org/wiki/File:Cellular_Telephone_Tower_-_Knoxville,_Tennessee_-_May_26,_2014.jpg). Scaled down.*

**A late packet doesn't move anything back.** One that was sent from the old address before the move may arrive after it. So only the packet with the highest number so far decides where the server sends [[1]](#r1).

**What an attacker could do.** Somebody who sees a packet can copy it and send it on from another address, faster than the original. For the server that looks like a move.

- **With a stranger's address** it ends at the test: nobody there can answer, and the server goes back to the last address that was proven.
- **With an address of their own** the attacker can pass packets on both ways, the test too, without opening one. Then they sit in the middle. They still can't read or change anything, only watch and drop packets. Against that the server also sends a test to the old address. If the phone's answer, together with an ordinary packet, arrives before the attacker's copy, the conversation moves back. The standard calls this defense imperfect itself.

Sources: [[1]](#r1)

<a id="mi-26"></a>
## `MI-26` Connection ID Routing
<!-- On the Move |  | How a packet from a new address finds the same server among a thousand -->
A move is worth nothing if the packet lands at the wrong server. Large sites have a balancer in front that spreads packets over many machines, usually by a computation over addresses and ports. After a move the address is another one, so the result is another server, and that one has never heard of the ID.

The cure lies in who chooses the ID: the server. So it writes its own number into it.

![Packets A and B have connection IDs that start with 01 07, packet C has 01 12. The balancer reads the second byte and sends A and B to server 07 and C to server 12](./figures/routing.svg)
*Figure 23: The balancer needs no memory. The ID says where to go, whatever the address is.*

A draft for a standard describes the form: a first byte whose first three bits say which set of rules and key applies (the other five may hold the length), then the number of the server, then random bits [[14]](#r14). The number may be encrypted with a key that balancer and servers share. In the picture it's open, and then somebody who watches can see that two IDs belong to the same server.

| Way | Survives a move | Costs |
|---|---|---|
| computation over address and port | no | nothing |
| the server's number in the ID | yes | servers and balancer must agree on the form |
| each server passes unknown IDs on to the right one | yes | the packet travels one more step |
| no balancer looks, the client starts again | no | a new handshake per move |

**If you can't do any of it, say so.** With the setting `disable_active_migration` in the handshake the server asks its clients not to move on purpose [[1]](#r1). That doesn't stop a NAT, which gives the phone a new port without telling it. A balancer that computes with ports loses that connection all the same.

**On one machine the problem comes back in small.** With `reuseport` the kernel spreads datagrams over the worker processes by address and port. After a move the wrong worker gets them. In nginx the setting `quic_bpf on` sorts them by connection ID, on Linux from 5.7 on [[7]](#r7).

Sources: [[7]](#r7)[[14]](#r14)

<a id="op-27"></a>
## `OP-27` CPU Cost
<!-- Operations | The bill | Why QUIC took 3.5 times the processor time, and what brings it down -->
For TCP the kernel and the network card have been polished for thirty years. A program hands over 64 KB with one call, and the card cuts it into packets. With QUIC the program does the cutting, numbering and sealing itself, for each packet.

The sum for 1 Gbit/s: 125,000,000 bytes / 1,200 = 104,167 packets a second. If each is a [system call](../../../operating-systems-virtualization/processes-scheduling/system-calls/README.md) of its own (the program asks the kernel for something), that leaves 9.6 µs per packet on one processor core for everything (**calc**).

Google counted this for its servers in 2017. At first QUIC took about 3.5 times the processor time of TCP with TLS, after a round of work about twice. As the three large items it names encryption, sending and receiving UDP packets, and the bookkeeping inside QUIC [[5]](#r5).

**The second item can be shrunk most easily.** Cloudflare, which runs servers for many websites, counted system calls while nginx sent a file of 100 MB ten times [[15]](#r15):

![Bars. One call per packet needs 904,539 system calls, sendmmsg 18,113 and GSO 18,824](./figures/syscalls.svg)
*Figure 24: Two ways to say more per call. Source: Cloudflare's report of 2020 [[15]](#r15), for sendmmsg with the 2,437 single calls that were left.*

- **`sendmmsg`** hands over many packets in one call. The kernel still walks through each of them.
- **GSO** hands over one large piece, up to 64 packets, and the kernel or the card cuts it at the very end. It has nearly the same number of calls and is faster all the same, because there's less to walk through on the way.

**What batching makes worse.** 64 packets at once are a burst, and bursts fill the queues on the way. So a sender has to spread its packets in time, which is called **pacing**, or limit the burst, by default to its first window of 10 packets [[8]](#r8). The two pull against each other: the pieces of one GSO call leave together, and Linux can't give each its own moment [[15]](#r15). So large pieces are for fast lines, small ones for the rest.

The check: 10 × 100 MB / 904,539 = 1,106 bytes per call (1,159 if a MB has 1,048,576 bytes), so really one packet each.

What else costs: **confirmations**. For TCP the kernel makes them, for QUIC a program has to wake up. The study of fast lines finds its loss at the receiver, in the many packets and in ACKs that are made in the program [[6]](#r6). Fewer ACKs help there, and a sender hears later of a loss.

The receiver has a counterpart of GSO, called **GRO**: the kernel joins arriving datagrams and hands them over together. TCP uses it as a matter of course. The QUIC programs in that study didn't, and it's the first cure that the authors name.

**Encryption costs both, but not the same.** TLS over TCP seals records of up to 16 KB. The Linux kernel can do that itself, or leave it to the network card, and then a file goes out without ever being copied into the program [[22]](#r22). QUIC seals every 1,200 bytes separately and masks each header, usually in the program itself.

Sources: [[5]](#r5)[[6]](#r6)[[8]](#r8)[[15]](#r15)[[22]](#r22)

<a id="op-28"></a>
## `OP-28` qlog & the Spin Bit
<!-- Operations |  | What an operator still sees, from outside and from inside -->
With TCP you put a listener on the line and see every number. With QUIC you see pouches. That's the point of it, and it makes the work of an operator harder. Two things help.

**From outside: the spin bit.** The server sends back the bit that it saw last. The client sends the opposite of what it saw last. So the bit flips once per round trip, and whoever stands in between only has to stop the time from edge to edge.

![Two curves of the spin bit. The steady connection flips every 200 ms. The one with a pause from 1,000 to 1,900 ms keeps its value from 800 to 1,900 ms](./figures/spin.svg)
*Figure 25: As long as packets flow, each edge is one round trip. In a pause the wave stands still, and the watcher measures 1,100 ms. Computed by spin.py.*

```text
$ python3 spin.py
a packet every 5 ms                       [200, 200, 200, 200, 200, 200, 200, 200, 200, 200, 200, 200, 200]
a packet every 70 ms                      [280, 280, 280, 280, 280, 280, 280, 280, 280]
every 5 ms, silence from 1,000 to 1,900   [200, 200, 200, 1100, 200, 200, 200, 200, 200]
```

Three limits. A pause looks like a slow network, so take the smallest values and not the mean. With one packet every 70 ms the edges come only every 280 ms, although the path takes 200. And both ends must want it. Even then it's left out at random in at least one of eight connections, so that nobody stands out who never sets it [[16]](#r16).

**From inside: qlog.** The library writes down what it did, in a form that all tools share. It's a draft in its 16th version, and many libraries can do it already [[17]](#r17). The lines for pouch 7 look like this (put together by hand from the draft and the reference connection, shortened):

```json
{"time": 330, "name": "quic:packet_sent", "data": {"header": {"packet_type": "1RTT", "packet_number": 7}, "frames": [{"frame_type": "stream", "stream_id": 0, "offset": 1000}, {"frame_type": "stream", "stream_id": 4, "offset": 1000}]}}
{"time": 545, "name": "quic:packet_lost", "data": {"header": {"packet_type": "1RTT", "packet_number": 7}, "trigger": "reordering_threshold"}}
```

A qlog holds addresses, names of streams and times. Treat it like an access log. If you need the content as well, for Wireshark for instance, many libraries can write their keys into a file, whose place stands in the variable `SSLKEYLOGFILE` [[23]](#r23). Whoever has that file can read the whole recording, so it belongs on a test machine only.

| Question | From outside | From inside |
|---|---|---|
| Is it QUIC at all? | UDP 443, first byte, version | |
| Round trip | spin bit, if it's on | qlog, exactly |
| Loss | no | qlog, `packet_lost` |
| Which page was slow | no | the server's log, qlog |
| End of the connection | no, only silence | qlog, with the reason |

Sources: [[16]](#r16)[[17]](#r17)[[23]](#r23)

<a id="op-29"></a>
## `OP-29` Closing, Stateless Reset & Hostile Peers
<!-- Operations |  | How a server that has forgotten everything can still say "go away" -->
There are three ways out, and one of them is for a server that remembers nothing.

| End | What travels | When |
|---|---|---|
| CONNECTION_CLOSE | a frame with a code and a reason | one side is done, or the other broke a rule |
| idle | nothing | silence longer than the shorter of the two limits |
| stateless reset | a packet that looks like any other, and ends in 16 secret bytes | the server was started again and doesn't know the ID |

**The third is the interesting one.** After a crash packets keep coming for connections that no longer exist. Without a word from the server the phone would wait for its timers. But anybody could send a "go away", so it has to be proven. The trick: with each connection ID the server had also sent 16 secret bytes, computed from the ID and a key of its own that survives a restart. Now it computes them again from the ID in the packet, and puts them at the end of an answer. The phone compares: it's genuine [[1]](#r1). So this key has to survive the restart.

**Sharing it among servers is dangerous.** If two servers have the same key, one could be asked about an ID that lives on the other. An attacker copies a packet, changes the port so that the balancer picks the wrong server, and gets the 16 secret bytes in the answer. With them they can end the connection. So share the key only if every packet with a given ID always reaches the server that holds it ([MI-26](#mi-26)), and never answer with a reset for an ID that may be alive elsewhere.

**Peers that cheat**, and what stops them:

| Trick | Aim | Protection |
|---|---|---|
| confirm packets that never arrived | the sender gets faster and floods the line | leave out a number now and then. Whoever confirms it is cut off [[1]](#r1) |
| open streams and break them off at once | much work for the server, little for the attacker | count the broken ones too, not only the open ones ([HTTP/2](../../http-versions/http-2/README.md)) |
| send bytes 0 and 1,000,000 and nothing in between | the server stores gaps | small credit until the client proves itself |
| record 0-RTT and send it again | an order is carried out twice | [CO-07](#co-07) |

Sources: [[1]](#r1)

<a id="op-30"></a>
## `OP-30` The Office Where It's Slow
<!-- Operations |  | A fault that takes hours, because everything works -->
"Your site is slow." It comes from one company only. At home the same people find it fast. The server's graphs are flat, there's no error in any log, and from your desk it's fast too.

What happened is in Figure 10: the company's firewall drops UDP to port 443. The browser tries QUIC, hears nothing, and takes TCP. Everything works, and now and then a new connection costs 300 ms more.

| Step | Where | What you see |
|---|---|---|
| 1 | the server's access log, with the version of HTTP for each line | HTTP/3 has a share of 0 % for this company's addresses, elsewhere it doesn't |
| 2 | the browser there: developer tools, network, column "protocol" | `h2` everywhere, never `h3` |
| 3 | a program there that doesn't fall back: `curl --http3-only --max-time 10` and the address, if that curl was built with HTTP/3 [[24]](#r24) | it gives up after 10 s. If it gets an answer, the network is fine and the reason is in the browser: a setting, or a proxy that it has to use |
| 4 | a listener at your server on UDP 443, for that company's address, while step 3 runs | not a single datagram arrives |

Step 4 separates two causes. If nothing arrives, it's the network there. If datagrams arrive and nothing goes back, the fault is on your side: the server doesn't listen there, or your own firewall stands in the way.

**What you can do**: ask the company to open the port. For yourself write the version of HTTP into the access log, and put the share of HTTP/3 per network on a graph. A silent fallback is only silent if nobody counts it. The other direction happens too: your own firewall loses the rule for UDP, all customers fall back, and the only sign is a server that suddenly needs *less* processor time.

Sources: [[24]](#r24)

<a id="rc-31"></a>
## `RC-31` Google Tries It on Everybody (2013 to 2017)
<!-- Real Cases | From their own reports | How often the ticket worked, and why QUIC was off for weeks -->
**What it was about.** Google had servers and a browser of its own, so it could change both ends. It built a QUIC of its own design, tried it on part of its users from 2014 on, and described it in 2017. By then more than 30 % of its outgoing bytes went over it [[5]](#r5). It wasn't today's standard yet: the cryptography was home-made, TLS 1.3 took its place later. How much faster Search and YouTube became is told in [Head-of-Line Blocking](../../tcp/head-of-line-blocking/README.md).

| When | What |
|---|---|
| June 2013 | in Chrome behind a switch, in practice for the developers only |
| early 2014 | first experiment, with less than 0.025 % of the users |
| December 2015 | a security bug in the client. QUIC is switched off everywhere |
| February 2016 | it comes back |
| January 2017 | on for nearly all users of Chrome and of the YouTube app on Android |

**How often the first pouch held the question.** With Search on desktops about 88 % of the connections managed zero round trips, from the phone app only 68 %. The report names two reasons, each good for about half of the gap. When a phone changes the network, its address changes, and the proof of the old address is worthless. And it may land in another data center, whose servers don't know what the phone has kept.

**What went wrong.** In December 2015 they found a bug in the client: in a very rare case the early question left *without* encryption. They switched QUIC off on all servers at once. In the report's graph the advantage in Search disappears with it. QUIC came back in February 2016, when repaired clients were out.

**The lesson.** Keep a switch that turns the new way off everywhere, and an old way that never stops working. And a ticket is only worth something if every server behind the name accepts it.

In the language of the embassy: one clerk had once left a first pouch unsealed. So all of them went back to the old way, until every clerk had the new instructions.

Sources: [[5]](#r5)


<a id="rc-32"></a>
## `RC-32` Firefox Stands Still (January 13, 2022)
<!-- Real Cases |  | How a changed default at a cloud provider froze a browser all over the world -->
**What people saw.** For close to two hours Firefox was unusable for people all over the world: it hung and loaded no pages. The backlog of unprocessed crash reports at Mozilla grew to nearly 300,000 [[18]](#r18).

| Time (UTC) | What happened |
|---|---|
| 07:28 | Google Cloud makes HTTP/3 the default of its load balancers, without announcing it. Mozilla's were set to "Automatic (default)" |
| shortly after | reports of a hanging browser and a peak in crash reports. Mozilla's own last changes don't explain it |
| later | the logs show that the balancers for the telemetry service, which collects usage data, suddenly speak HTTP/3 |
| 09:12 | Mozilla switches HTTP/3 off at the balancers, and the browsers recover. The cause isn't known yet |

**What happened inside.** The browser had spoken HTTP/3 with other sites for months. The new thing was the *combination*. Telemetry sent its data through a small library in between, and that wrote all names of headers in lower case. One part of the network code looked for `Content-Length`, the size of the upload, without caring about upper and lower case, and was content. The HTTP/3 code below it did care, and found nothing.

```mermaid
flowchart LR
    A["telemetry sends data<br/>content-length: ..."] --> B["check above:<br/>length is there"]
    B --> C["HTTP/3 code:<br/>no Content-Length"]
    C --> D["so the request<br/>is complete"]
    D --> E["but there's<br/>still data to send"]
    E --> D
```

*Figure 26: Two parts read the same line differently, and the loop at the end has no way out.*

Without a length it took the request for complete. But the loop ended only when nothing was left to send, and something was. It turned forever. All network requests of Firefox go through one thread, so one upload in the background stopped every page.

**What was changed.** HTTP/3 was switched off at Mozilla's balancers that morning. In its report Mozilla says that it's reviewing its service configurations for such defaults and that it should run more system tests with different versions of HTTP. In a comment below, the author calls the comparison with upper and lower case simply a bug.

**The lesson.** This was no mistake in QUIC. It was a new path through old code, switched on by somebody else. So write the versions of HTTP that your servers offer into the configuration instead of "automatic", test each version with uploads as well, and give a loop over a network a way out when nothing moves.

In the language of the embassy: the pouches were fine. One clerk read "Visas" and "visas" as two folders, and while he looked for the missing one the whole post room stood still.

Sources: [[18]](#r18)

<a id="rc-33"></a>
## `RC-33` Uber's Phones in India (2019)
<!-- Real Cases |  | Why the same change brought 50 % in one test and 10 to 30 % in the next -->
**What people saw.** Uber's apps are used on the street, and the slowest requests were very slow, everywhere. For a week Uber recorded the TCP traffic of connections from India at its own servers, and gave test phones to a few employees there [[19]](#r19).

| Measured on the phones | Middle | 75 % below | 95 % below | 99 % below |
|---|---:|---:|---:|---:|
| Round trip | 350 ms | 425 ms | 725 ms | 2,300 ms |
| Until a lost piece was sent again | 1 s | 2.8 s | 15 s | 28 s |

45 % of the connections lost at least one packet, and among those 30 % lost one during the setup, where TCP begins with a wait of a whole second.

**What happened inside.** The middle round trip was 350 ms, and the middle repeat took a second. Uber's tests put most of the round trip and the loss on the stretch between phone and mast. That's the base, for every packet. The timers come on top, for the lost ones: about 3.5 % of the packets, 7 % in crowded places. They make the slowest requests so slow. Uber names the end of an answer as one place where it hurts: no later packets, no hint ([LR-24](#lr-24)). Its requests are short, so the end is never far.

**What was changed.** The apps got Chromium's network library with Google's QUIC of that time. Two tests in New Delhi came first:

![Bars. In the first test QUIC cut the 99th percentile by 50 percent. In the second by 20 percent at Google's balancer and by 15 percent on Uber's own proxy](./figures/uber.svg)
*Figure 27: The same phones, the same protocol. What changed between the tests is above all the TCP on the other side. Source: Uber's report [[19]](#r19).*

- **First test**: TCP ended at a common web server in a cloud region near India, QUIC at Uber's own proxy. QUIC took half the time, from the median to the 99th percentile.
- **Second test**: TCP ended at Google's balancers, which stand closer to the users and are well tuned. TCP got much better, and the gain shrank to 10 to 30 % at the slow end.

Then came a comparison in the real apps in all cities. By its own words the slowest requests took 10 to 30 % less time.

**The lesson.** "Twice as fast" was a statement about the TCP it was compared with. Whoever measures QUIC first gives TCP the same place, the same care and a modern repair of losses. What's left then is the real gain, and here it was still large.

In the language of the embassy: the road was long and lost pouches, and Hamza made it worse by waiting so long before he believed that one was gone.

Sources: [[19]](#r19)

# Build your own
You build the embassy's post in four steps: packets with frames, a loss with ranges, a move, and an attack. The datagrams are real and go through your computer's own network, from `127.0.0.1` to `127.0.0.1`. The clock is pretended: every datagram takes 100 ms on it, so the programs end at once and print the same every time.

**What's missing on purpose: the seal.** Everything here is readable. Real QUIC never sends a packet like this, and you must not use this code for anything that matters. There's no handshake either, and no timer for a lost last packet.

You need Python 3.9 or later. Save the files under exactly these names in one folder, because each uses the ones before it. Open a terminal, go there with `cd` and the folder's name, and type what stands behind the `$`.

<a id="by-34"></a>
## `BY-34` A Small QUIC in Four Steps
<!-- Build Your Own | About 260 lines | Frames, ranges, a move and an attack -->
**Step 1, `step1.py`: a packet.** `put` writes a number in 1 to 8 bytes: it takes the smallest size that fits and stores the size in the first two bits (`mark`). `take` reads those two bits first and then the rest. The other functions write a STREAM frame and a short header, and `read` refuses whatever it doesn't know. A socket is the program's door to the network: `bind` gives it a port, `sendto` and `recv` send and receive.

```python
# Step 1: one packet with sheets of three folders, sent over a real UDP socket.
# Run: python3 step1.py
# Nothing is encrypted here. In real QUIC everything behind the connection ID is sealed.
import socket

def put(n):                                            # a number in 1, 2, 4 or 8 bytes
    for mark, size in enumerate((1, 2, 4, 8)):
        if n < 1 << 8 * size - 2:
            return (n | mark << 8 * size - 2).to_bytes(size, "big")
    raise ValueError("number too large")

def take(data, at):                                    # the way back: number, next position
    if at >= len(data): raise ValueError("cut off")
    size = 1 << (data[at] >> 6)
    if at + size > len(data): raise ValueError("cut off")
    return int.from_bytes(data[at:at + size], "big") & (1 << 8 * size - 2) - 1, at + size

def sheet(stream, offset, data, end=False):            # STREAM frame: which folder, which place, how long
    return bytes([0x0f if end else 0x0e]) + put(stream) + put(offset) + put(len(data)) + data

def packet(cid, number, frames):                       # short header: 1 byte, connection ID, packet number
    return b"\x43" + cid + number.to_bytes(4, "big") + frames

def read(data):                                        # packet -> connection ID, number, list of frames
    if len(data) < 13 or data[0] != 0x43: raise ValueError("not one of our packets")
    cid, number, at, frames = data[1:9], int.from_bytes(data[9:13], "big"), 13, []
    while at < len(data):
        kind, at = data[at], at + 1
        if kind in (0x0e, 0x0f):
            stream, at = take(data, at)
            offset, at = take(data, at)
            size, at = take(data, at)
            if at + size > len(data): raise ValueError("cut off")
            frames.append(("sheet", stream, offset, data[at:at + size], kind == 0x0f)); at += size
        elif kind == 0x02:                             # ACK: largest, delay, ranges, first range, then gap and length
            largest, at = take(data, at)
            _, at = take(data, at)
            count, at = take(data, at)
            length, at = take(data, at)
            ranges = [(largest - length, largest)]
            for _ in range(count):
                gap, at = take(data, at)
                length, at = take(data, at)
                top = ranges[-1][0] - gap - 2
                ranges.append((top - length, top))
            if ranges[-1][0] < 0: raise ValueError("a range below 0")
            frames.append(("ack", ranges))
        elif kind in (0x1a, 0x1b):                     # PATH_CHALLENGE, PATH_RESPONSE: 8 random bytes
            if at + 8 > len(data): raise ValueError("cut off")
            frames.append(("test" if kind == 0x1a else "tested", data[at:at + 8])); at += 8
        elif kind != 0x00:                             # 0x00 is PADDING
            raise ValueError(f"unknown frame {kind:#x}")
    return cid, number, frames

FOLDERS = {0: "visas", 4: "trade", 8: "party"}

if __name__ == "__main__":
    phone, server = (socket.socket(socket.AF_INET, socket.SOCK_DGRAM) for _ in range(2))
    for s in (phone, server): s.bind(("127.0.0.1", 0)); s.settimeout(2)
    frames = sheet(0, 1000, b"visas, sheet 3") + sheet(4, 1000, b"trade, sheet 3")
    server.sendto(packet(bytes.fromhex("5e1f000000000001"), 7, frames), phone.getsockname())
    data = phone.recv(2048)
    print(len(data), "bytes:", data[:13].hex(), data[13:20].hex(), "...")
    cid, number, frames = read(data)
    print("connection", cid.hex(), "packet", number)
    for _, stream, offset, text, _ in frames:
        print(f"  stream {stream} ({FOLDERS[stream]}) from byte {offset}: {text.decode()}")
```

```text
$ python3 step1.py
51 bytes: 435e1f00000000000100000007 0e0043e80e7669 ...
connection 5e1f000000000001 packet 7
  stream 0 (visas) from byte 1000: visas, sheet 3
  stream 4 (trade) from byte 1000: trade, sheet 3
```

Find the parts in the hex line: `43`, the connection ID, the number 7 in four bytes. Then `0e` STREAM, `00` stream 0, `43e8` from byte 1,000, `0e` = 14 bytes long, and `76 69` is "vi".

**Step 2, `step2.py`: pouch 7 gets lost.** New are `acks`, which makes ranges from the numbers that have arrived, and the rule "three later ones are there, so it's lost".

```python
# Step 2: packet 7 gets lost. Ranges say what arrived, and the content travels again in a new packet.
# Run: python3 step2.py          python3 step2.py none
# The datagrams are real, the clock isn't: every datagram takes 100 ms on it.
import heapq, socket, sys
from step1 import FOLDERS, packet, put, read, sheet

def acks(numbers):                                     # numbers that arrived -> ACK frame with ranges, newest first
    ranges = []
    for n in sorted(numbers, reverse=True):
        if ranges and ranges[-1][0] == n + 1: ranges[-1][0] = n
        else: ranges.append([n, n])
    out = b"\x02" + put(ranges[0][1]) + put(0) + put(len(ranges) - 1) + put(ranges[0][1] - ranges[0][0])
    for above, (low, high) in zip(ranges, ranges[1:]):
        out += put(above[0] - high - 2) + put(high - low)
    return out

def spans(ranges): return ", ".join(f"{a} to {b}" if a < b else str(a) for a, b in reversed(ranges))

class Clock:                                           # hands out what is due next, and carries datagrams for 100 ms
    def __init__(self, now): self.now, self.due, self.order = now, [], 0
    def at(self, time, what, *args):
        self.order += 1
        heapq.heappush(self.due, (time, self.order, what, args))
    def send(self, sender, data, address, arrives, *args):
        sender.sendto(data, address)
        self.at(self.now + 100, arrives, *args)
    def run(self):
        while self.due:
            self.now, _, what, args = heapq.heappop(self.due)
            what(*args)

def port():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.bind(("127.0.0.1", 0)); s.settimeout(2)
    return s

def get(sock):                                         # one datagram, or None if it isn't one of ours
    try: return read(sock.recv(2048))
    except ValueError: return None

SIZE = 500                                             # bytes per sheet
PLAN = [[(0, 1)], [(4, 1)], [(8, 1)], [(0, 2)], [(4, 2)], [(8, 2)], [(0, 3), (4, 3)], [(8, 3)], [(0, 4)], [(4, 4), (8, 4)]]

def main(lost):
    clock, phone, server = Clock(300), port(), port()
    cid, flying, arrived, folders, read_to = b"\x5e\x1f\0\0\0\0\0\1", {}, set(), {}, {s: 0 for s in FOLDERS}

    def send(number, sheets):                          # the server's side
        frames = b"".join(sheet(s, (k - 1) * SIZE, f"{FOLDERS[s]} {k} ".encode().ljust(SIZE, b"."), k == 4) for s, k in sheets)
        flying[number] = sheets
        names = " + ".join(f"{FOLDERS[s]} {k}" for s, k in sheets)
        print(f"{clock.now} ms  server sends packet {number:2}: {names}{'   LOST' if number == lost else ''}")
        if number != lost: clock.send(server, packet(cid, number, frames), phone.getsockname(), phone_gets)

    def server_gets():
        for _, ranges in read(server.recv(2048))[2]:
            for n in list(flying):
                if any(a <= n <= b for a, b in ranges): del flying[n]
            for n in [n for n in flying if n <= ranges[0][1] - 3]:         # three later ones have arrived
                print(f"{clock.now} ms  server reads: {spans(ranges)} arrived, so {n} is lost")
                send(11, flying.pop(n))                # the same sheets, a new number

    def phone_gets():
        _, number, frames = read(phone.recv(2048))
        arrived.add(number)
        for _, s, offset, data, _ in frames:
            folders.setdefault(s, {})[offset] = data
            while read_to[s] in folders[s]: read_to[s] += SIZE             # read on while nothing is missing
            if read_to[s] == 4 * SIZE: print(f"{clock.now} ms  phone has read all of {FOLDERS[s]}")
        clock.send(phone, packet(cid, number, acks(arrived)), server.getsockname(), server_gets)

    for i, sheets in enumerate(PLAN): clock.at(300 + 5 * i, send, i + 1, sheets)
    clock.run()
    assert all(v == 4 * SIZE for v in read_to.values())

if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["none"]): sys.exit("run it as: python3 step2.py, or python3 step2.py none")
    main(None if sys.argv[1:] else 7)
```

```text
$ python3 step2.py
300 ms  server sends packet  1: visas 1
305 ms  server sends packet  2: trade 1
310 ms  server sends packet  3: party 1
315 ms  server sends packet  4: visas 2
320 ms  server sends packet  5: trade 2
325 ms  server sends packet  6: party 2
330 ms  server sends packet  7: visas 3 + trade 3   LOST
335 ms  server sends packet  8: party 3
340 ms  server sends packet  9: visas 4
345 ms  server sends packet 10: trade 4 + party 4
445 ms  phone has read all of party
545 ms  server reads: 1 to 6, 8 to 10 arrived, so 7 is lost
545 ms  server sends packet 11: visas 3 + trade 3
645 ms  phone has read all of visas
645 ms  phone has read all of trade
```

Read the times: the party is complete at 445 ms, although a packet is missing. The other two wait exactly until the copy arrives, 200 ms longer. `python3 step2.py none` runs it without the loss: then the visas are done at 440 ms, the trade and the party at 445.

**Step 3, `step3.py`: the phone moves.** The server now knows its connections by ID. If an ID comes from a new address, it sends a test and counts bytes until the test is back. A packet whose number isn't higher than all before it is thrown away: that stops copies, and a late packet from the old address.

```python
# Step 3: the phone moves to another network in the middle of a photo of 100 sheets.
# Run: python3 step3.py          python3 step3.py stay        python3 step3.py 702
import os, sys
from step1 import packet, read, sheet
from step2 import Clock, acks, get, port, spans

SHEETS, SIZE, FULL = 100, 1000, 1200
FILE = [bytes.fromhex(f"c0ffee000000000{i}") for i in (1, 2)]              # what the phone writes on its packets
MINE = [bytes.fromhex(f"5e1f00000000000{i}") for i in (1, 2)]              # what the server writes on its own

class Server:
    def __init__(self, clock, sheets, delivered, limit=True, say=print):
        self.clock, self.sock, self.limit, self.delivered, self.say = clock, port(), limit, delivered, say
        self.todo, self.last, self.flying, self.number = list(range(1, sheets + 1)), sheets, {}, 0
        self.address, self.path, self.ticking, self.newest = None, 0, False, 0
        self.proven, self.got, self.sent, self.secret = False, 0, 0, None

    def out(self, frames, k=None):                     # False if the limit forbids it
        data = packet(MINE[self.path], self.number + 1, frames)
        if self.limit and not self.proven and self.sent + len(data) > 3 * self.got: return False
        self.number += 1; self.sent += len(data)
        if k: self.flying[self.number] = k
        self.clock.send(self.sock, data, self.address, self.delivered, self.path)
        return True

    def start(self):
        if not self.ticking: self.ticking = True; self.tick()

    def tick(self):                                    # one packet every 5 ms, as long as there's something to send
        if not self.todo: self.ticking = False; return
        k = self.todo[0]
        if self.out(sheet(0, (k - 1) * SIZE, b"." * SIZE, k == self.last), k):
            self.todo.pop(0); self.clock.at(self.clock.now + 5, self.tick)
        else:
            self.ticking = False
            self.say(f"{self.clock.now} ms  server stops: {self.got} bytes came from this address, {self.sent} went there")

    def arrive(self):
        data, sender = self.sock.recvfrom(2048)
        try: cid, number, frames = read(data)
        except ValueError: return
        if cid not in FILE: return                     # nobody we know
        if number <= self.newest: return               # a copy, or late. Real QUIC still reads a late one, but never moves for it
        self.newest = number
        if sender != self.address:                     # known connection, new address: send a test first
            self.say(f"{self.clock.now} ms  server gets {len(data)} bytes for connection ..{cid[-1]:02x} from a new address")
            self.address, self.path, self.proven, self.got, self.sent = sender, FILE.index(cid), False, len(data), 0
            self.secret = os.urandom(8)
            self.out((b"\x1a" + self.secret).ljust(FULL - 13, b"\0"))
        else: self.got += len(data)
        for frame in frames:
            if frame[0] == "tested" and frame[1] == self.secret and not self.proven:
                self.proven = True
                self.say(f"{self.clock.now} ms  server has its test back: the address is real")
            if frame[0] == "ack" and frame[1][0][1] <= self.number:        # a packet that was never sent can't have arrived
                for n in list(self.flying):
                    if any(a <= n <= b for a, b in frame[1]): del self.flying[n]
                gone = [n for n in self.flying if n <= frame[1][0][1] - 3]
                if gone:
                    self.say(f"{self.clock.now} ms  server reads: {spans(frame[1])} arrived, lost: {spans([(gone[0], gone[-1])])}")
                    self.todo = sorted(self.flying.pop(n) for n in gone) + self.todo
        self.start()

def run(move=422, say=print):                          # returns when each sheet arrived
    clock, arrived, times, before = Clock(200), set(), {}, [0]
    phone = {"sock": port(), "path": 0, "number": 0}

    def send(frames, size=FULL):                       # filled up with zeros, which are PADDING frames
        phone["number"] += 1
        data = packet(FILE[phone["path"]], phone["number"], frames).ljust(size, b"\0")
        clock.send(phone["sock"], data, server.sock.getsockname(), server.arrive)

    def delivered(path):
        if path != phone["path"]: return               # it went to the old address, where nobody lives now
        _, number, frames = get(phone["sock"])
        arrived.add(number)
        if frames[0][0] == "test": send(b"\x1b" + frames[0][1] + acks(arrived))
        else:
            if path and len(times) == before[0]: say(f"{clock.now} ms  phone gets the first sheet at the new address")
            times.setdefault(frames[0][2] // SIZE + 1, clock.now)
            send(acks(arrived), 0)

    def moves():
        say(f"{clock.now} ms  phone leaves the Wi-Fi with {len(times)} of {SHEETS} sheets and writes from its new address")
        phone["sock"], phone["path"] = port(), 1
        before[0] = len(times)
        send(acks(arrived))

    server = Server(clock, SHEETS, delivered, say=say)
    server.address, server.proven = phone["sock"].getsockname(), True      # the handshake has proven the first address
    send(sheet(0, 0, b"GET photo", True))
    if move: clock.at(move, moves)
    clock.run()
    return times

if __name__ == "__main__":
    word = sys.argv[1] if len(sys.argv) == 2 else "422" if len(sys.argv) == 1 else ""
    if word != "stay" and word not in map(str, range(401, 881)): sys.exit("give nothing, stay, or a time from 401 to 880")
    times = run(None if word == "stay" else int(word))
    assert len(times) == SHEETS
    print(f"{max(times.values())} ms  phone has all {len(times)} sheets")
```

The output stands in [MI-25](#mi-25), together with the sums.

**Step 4, `step4.py`: break it.** Somebody writes a victim's address on a question for a large photo. First with the limit, then without:

```python
# Step 4, break it: somebody asks for a photo of 360 sheets and writes a victim's address on the question.
# Run: python3 step4.py          python3 step4.py nolimit
# On your own computer nobody can forge an address. So the question leaves through the victim's own socket:
# for the server that looks the same.
import socket, sys
from step1 import packet, sheet
from step2 import Clock, port
from step3 import FILE, FULL, Server

def attack(limit):
    clock, victim, hit = Clock(0), port(), []
    server = Server(clock, 360, lambda path: hit.append(len(victim.recv(2048))), limit)
    question = packet(FILE[0], 1, sheet(0, 0, b"GET photo", True)).ljust(FULL, b"\0")
    clock.send(victim, question, server.sock.getsockname(), server.arrive)
    clock.run()
    return len(question), len(hit), sum(hit)

if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["nolimit"]): sys.exit("run it as: python3 step4.py, or python3 step4.py nolimit")
    asked, count, total = attack(limit=not sys.argv[1:])
    print(f"the attacker sent {asked} bytes, the victim got {total} in {count} datagrams: {total / asked:.1f} times as much")
```

```text
$ python3 step4.py
100 ms  server gets 1200 bytes for connection ..01 from a new address
110 ms  server stops: 1200 bytes came from this address, 3237 went there
the attacker sent 1200 bytes, the victim got 3237 in 3 datagrams: 2.7 times as much
```

```text
$ python3 step4.py nolimit
100 ms  server gets 1200 bytes for connection ..01 from a new address
the attacker sent 1200 bytes, the victim got 368725 in 361 datagrams: 307.3 times as much
```

One datagram becomes 361, and 368,725 bytes hit somebody who never asked. The seal doesn't help against that: the attacker opens a connection of their own, so every packet is truly sealed, and then writes the victim's address on one of them. The limit does help. (A real server without it would stop after its window, because the victim confirms nothing. The toy has no window.)

The other programs of this page: `initial.py` opens the packet of the RFC, `firstflight.py` computes the table of certificates, `moving.py` the comparison with TCP, `spin.py` the waves.

<a id="by-35"></a>
## `BY-35` Exercises
<!-- Build Your Own |  | Four questions, from reading bytes to moving at the worst moment -->
**1.** An ACK frame says `02 0c 00 01 01 02 05`. Which packets have arrived, and which are missing?

<details><summary>Answer</summary>

The largest is `0c` = 12. The first range has 1 more: 11 and 12. The gap `02` means 2 + 1 = 3 missing: 8, 9, 10. Then a range with 5 more below 7: 2 to 7. Packet 1 isn't in it either: it's lost, or it was confirmed long ago.

```python
# Exercise 1: read an ACK frame. Run: python3 answer1.py
from step1 import packet, read
from step2 import spans
frame = bytes.fromhex("020c0001010205")
_, _, frames = read(packet(bytes(8), 1, frame))
print(spans(frames[0][1]))
assert frames[0][1] == [(11, 12), (2, 7)]
```

```text
$ python3 answer1.py
2 to 7, 11 to 12
```

</details>

**2.** The client fills its first datagram to 1,350 bytes instead of 1,200, and the server sends datagrams of that size too. How much larger may the certificates be before a round trip is lost?

<details><summary>Answer</summary>

The budget grows from 3,600 to 4,050 bytes. It's still three datagrams, so headers and seals stay the same, and all 3 × 150 = 450 bytes go to the certificates. That fits what Fastly found: 200 bytes more in the hello saved a round trip for 7 % of the connections in its data [[10]](#r10).

`firstflight.py` takes the size of the datagrams as its argument. Before it was 3,097, now it's 3,547:

```text
$ python3 firstflight.py 1350
chain of certificates   client sends 1 datagram   client sends 2
         1,000 bytes              400 ms              400 ms
         2,500 bytes              400 ms              400 ms
         3,000 bytes              400 ms              400 ms
         4,000 bytes              600 ms              400 ms
         6,000 bytes              600 ms              400 ms
         8,000 bytes              600 ms              600 ms
largest chain without an extra round trip: 3,547 and 6,365 bytes
```

</details>

**3.** The phone moves at 702 ms instead of 422. By then it has 61 sheets. Will the photo be complete earlier than with the early move? Guess first, then run `python3 step3.py 702`.

<details><summary>Answer</summary>

No, it's later: 1,307 instead of 1,282 ms, although only 39 sheets were lost and not 40. When the server hears of the move at 802 ms, it has already sent all 100 sheets. It has nothing new to send but the test, packet 101. So at 1,002 ms the ranges prove only that packets up to 98 are lost, because three later ones are needed. 99 and 100 have to wait until the first repeats are confirmed, at 1,202 and 1,207 ms. The last one arrives at 1,207 + 100 = 1,307.

That's the lost end of [LR-24](#lr-24). Real QUIC would use its second rule here, 9/8 of a round trip, and be faster. Build it in, if you like.

```text
$ python3 step3.py 702
702 ms  phone leaves the Wi-Fi with 61 of 100 sheets and writes from its new address
802 ms  server gets 1200 bytes for connection ..02 from a new address
1002 ms  server has its test back: the address is real
1002 ms  server reads: 1 to 61, 101 arrived, lost: 62 to 98
1102 ms  phone gets the first sheet at the new address
1202 ms  server reads: 1 to 61, 101 to 102 arrived, lost: 99
1207 ms  server reads: 1 to 61, 101 to 103 arrived, lost: 100
1307 ms  phone has all 100 sheets
```

</details>

**4.** Write a server that answers early requests but can't be made to pay twice. Show the same early request arriving twice.

<details><summary>Answer</summary>

It needs to know for each request whether it came early, and a list of what may. The list holds addresses that somebody has looked at. "All GETs" would let the unsubscribing link through. Whatever isn't on it gets `425`, and the client sends it again after the handshake, where a copied packet is thrown away.

```python
# Exercise 4: early requests can arrive twice. Run: python3 answer4.py
EARLY = {("GET", "/visas")}                             # addresses that somebody has looked at, not methods

def server(careful):
    paid = 0
    def handle(request, early):
        nonlocal paid
        method, _, rest = request.partition(" ")
        if careful and early and (method, rest) not in EARLY: return "425 Too Early"
        if method == "POST" and rest == "/pay/500": paid += 500; return f"200 paid, {paid} in all"
        if method == "GET" and rest == "/visas": return "200 the rules for visas"
        if method == "GET" and rest == "/unsubscribe": return "200 unsubscribed"
        return "404"
    return handle

assert server(True)("GET /unsubscribe", True) == "425 Too Early"
for careful in (False, True):
    handle = server(careful)
    print("careful" if careful else "careless")
    for request in ("GET /visas", "GET /unsubscribe", "POST /pay/500"):
        print(f"  {request:16} early        ", handle(request, True))
        print(f"  {request:16} early, copied", handle(request, True))
    if careful: print("  POST /pay/500    after the handshake", handle("POST /pay/500", False))
```

```text
$ python3 answer4.py
careless
  GET /visas       early         200 the rules for visas
  GET /visas       early, copied 200 the rules for visas
  GET /unsubscribe early         200 unsubscribed
  GET /unsubscribe early, copied 200 unsubscribed
  POST /pay/500    early         200 paid, 500 in all
  POST /pay/500    early, copied 200 paid, 1000 in all
careful
  GET /visas       early         200 the rules for visas
  GET /visas       early, copied 200 the rules for visas
  GET /unsubscribe early         425 Too Early
  GET /unsubscribe early, copied 425 Too Early
  POST /pay/500    early         425 Too Early
  POST /pay/500    early, copied 425 Too Early
  POST /pay/500    after the handshake 200 paid, 500 in all
```

It protects only against copies of early data. If the client itself sends the order twice, because it never saw the answer, the server still pays twice. For that an order needs a number of its own.

</details>

# Reference
For looking up: the common errors, the sums in one table, and the sources.

<a id="rf-36"></a>
## `RF-36` What People Get Wrong
<!-- Reference | To look up | Nine sentences that sound right -->
| You hear | In truth |
|---|---|
| "QUIC is UDP, so packets may get lost" | UDP only carries. QUIC repeats what's missing in every stream. Only DATAGRAM frames aren't repeated |
| "QUIC is always faster" | it saves round trips. On a short, clean, very fast line TCP can win ([US-11](#us-11)) |
| "0-RTT means no waiting" | the answer still takes a round trip. Zero are lost *before* the question |
| "GET is safe in 0-RTT" | only if it changes nothing. A link that unsubscribes somebody is a GET too |
| "The first packet is encrypted, so nobody sees the server's name" | the key can be computed from the packet itself ([PF-16](#pf-16)) |
| "The connection ID stays the same when you move" | then you could be followed. It changes with the address, unless the client doesn't notice the change |
| "QUIC sends lost packets again" | it sends the content again, in a new packet with a new number |
| "The limit of three times holds for the whole connection" | only until the address is proven, and again after each move |
| "If UDP is blocked, users will complain" | they get TCP and a slower start. You have to count the versions yourself |

<a id="rf-37"></a>
## `RF-37` Formulas & Numbers
<!-- Reference |  | The sums of this page in one table -->
| What | Formula | Here |
|---|---|---|
| First byte, new connection | 2 × round trip | 400 ms |
| with a ticket / with Retry | 1 × / 3 × round trip | 200 / 600 ms |
| Room for certificates | 3 × first flight - headers, seals, other TLS | 3,097 of 3,600 bytes |
| Loss by time | 9/8 × round trip after sending | 225 ms |
| PTO | round trip + max(4 × variation, 1 ms) + 25 ms | 226 to 625 ms |
| PTO before any measurement | 3 × 333 ms | 1 s |
| Lost by a move | (delivery to the old address stops, until the server hears of it) / distance of the packets | 200 / 5 = 40 packets |
| Bytes around one sheet of 500 | 6 frame, share of 10 header and 16 seal | 38 per packet with two sheets |
| Time per packet at 1 Gbit/s | 1,200 × 8 / 10^9 | 9.6 µs |

<a id="rf-38"></a>
## `RF-38` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | RFC 9000, "QUIC: A UDP-Based Multiplexed and Secure Transport", 2021, above all sections 2, 7 to 10, 12 to 14, 16, 17, 19 and 21 [link](https://www.rfc-editor.org/rfc/rfc9000.txt) | `read` |
| <a id="r2"></a>2 | RFC 9221, "An Unreliable Datagram Extension to QUIC", 2022 [link](https://www.rfc-editor.org/rfc/rfc9221.txt) | `read` |
| <a id="r3"></a>3 | RFC 9001, "Using TLS to Secure QUIC", 2021, sections 4, 5, 9 and appendix A [link](https://www.rfc-editor.org/rfc/rfc9001.txt) | `read` |
| <a id="r4"></a>4 | RFC 8470, "Using Early Data in HTTP", 2018 [link](https://www.rfc-editor.org/rfc/rfc8470.txt) | `read` |
| <a id="r5"></a>5 | Langley and others, "The QUIC Transport Protocol: Design and Internet-Scale Deployment", SIGCOMM 2017 [link](https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/46403.pdf) | `read` |
| <a id="r6"></a>6 | "QUIC is not Quick Enough over Fast Internet", arXiv 2310.09423, 2023 [link](https://arxiv.org/abs/2310.09423) | `read` |
| <a id="r7"></a>7 | nginx, "Module ngx_http_v3_module", and "Support for QUIC and HTTP/3" ([link](https://nginx.org/en/docs/quic.html)), as of December 2026 [link](https://nginx.org/en/docs/http/ngx_http_v3_module.html) | `read` |
| <a id="r8"></a>8 | RFC 9002, "QUIC Loss Detection and Congestion Control", 2021, sections 6 and 7 [link](https://www.rfc-editor.org/rfc/rfc9002.txt) | `read` |
| <a id="r9"></a>9 | RFC 9369, "QUIC Version 2", 2023 [link](https://www.rfc-editor.org/rfc/rfc9369.txt) | `read` |
| <a id="r10"></a>10 | McManus, "Does the QUIC handshake require compression to be fast?", Fastly, 2020 [link](https://www.fastly.com/blog/quic-handshake-tls-compression-certificates-extension-study) | `read` |
| <a id="r11"></a>11 | Nawrocki and others, "On the Interplay between TLS Certificates and QUIC Performance", CoNEXT 2022 [link](https://arxiv.org/abs/2211.02421) | `read` |
| <a id="r12"></a>12 | RFC 10024, "Post-Quantum Traditional (PQ/T) Hybrid Key Agreement Mechanisms for TLS 1.3", section 4 [link](https://datatracker.ietf.org/doc/draft-ietf-tls-ecdhe-mlkem/) | `read` |
| <a id="r13"></a>13 | RFC 9287, "Greasing the QUIC Bit", 2022 [link](https://www.rfc-editor.org/rfc/rfc9287.txt) | `read` |
| <a id="r14"></a>14 | "QUIC-LB: Generating Routable QUIC Connection IDs", draft 22, October 2026 [link](https://datatracker.ietf.org/doc/draft-ietf-quic-load-balancers/) | `read` |
| <a id="r15"></a>15 | Cloudflare, "Accelerating UDP packet transmission for QUIC", 2020 [link](https://blog.cloudflare.com/accelerating-udp-packet-transmission-for-quic/) | `read` |
| <a id="r16"></a>16 | RFC 9312, "Manageability of the QUIC Transport Protocol", 2022, sections 3.8 and 4 [link](https://www.rfc-editor.org/rfc/rfc9312.txt) | `read` |
| <a id="r17"></a>17 | "QUIC event definitions for qlog", draft 16, December 2026 [link](https://datatracker.ietf.org/doc/draft-ietf-quic-qlog-quic-events/) | `read` |
| <a id="r18"></a>18 | Holler, "Retrospective and Technical Details on the recent Firefox Outage", Mozilla Hacks, February 2, 2022 [link](https://hacks.mozilla.org/2022/02/retrospective-and-technical-details-on-the-recent-firefox-outage/) | `read` |
| <a id="r19"></a>19 | Uber, "Employing QUIC Protocol to Optimize Uber's App Performance", 2019 [link](https://www.uber.com/blog/employing-quic-protocol/) | `read` |
| <a id="r20"></a>20 | nginx, "Module ngx_http_ssl_module", `ssl_early_data`, as of December 2026 [link](https://nginx.org/en/docs/http/ngx_http_ssl_module.html) | `read` |
| <a id="r21"></a>21 | RFC 8446, "The Transport Layer Security (TLS) Protocol Version 1.3", 2018, section 8 [link](https://www.rfc-editor.org/rfc/rfc8446.txt) | `read` |
| <a id="r22"></a>22 | The Linux kernel documentation, "Kernel TLS", as of December 2026 [link](https://docs.kernel.org/networking/tls.html) | `read` |
| <a id="r23"></a>23 | RFC 9850, "The SSLKEYLOGFILE Format for TLS", 2026 [link](https://datatracker.ietf.org/doc/draft-ietf-tls-keylogfile/) | `read` |
| <a id="r24"></a>24 | curl, "How To Use", `--http3-only`, as of December 2026 [link](https://curl.se/docs/manpage.html) | `read` |
