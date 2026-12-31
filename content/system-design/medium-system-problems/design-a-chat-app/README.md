<!-- AD-07.94 | deep | L -->
# Design a Chat App (WhatsApp)
`AD-07.94` [System Design](../../README.md) › System Design Practice Problems › Medium System Problems · about 86 minutes

You tap "Send", and a fifth of a second later the text is on a phone on another continent. If that phone is in a tunnel, the text waits, and it arrives once: not never, and not twice. A small team at WhatsApp ran this for hundreds of millions of people. After this page you can say what each of the three ticks promises, find the place where a message would get lost or doubled, size the servers for 100 million open connections, read the bytes on the line, and build a small chat server that survives being killed.

**Needs**: [WebSockets](../../../apis-backend/push-streaming-styles/websockets/README.md), [Message Ordering](../../../distributed-systems/delivery-guarantees/message-ordering/README.md). **Leads to**: [Presence & Typing Indicators](../../../internet-platforms/social-platforms/presence-typing-indicators/README.md), [At-Least-Once Delivery](../../../distributed-systems/delivery-guarantees/at-least-once-delivery/README.md), [NAT Traversal (STUN, TURN, ICE)](../../../networking/udp-quic/nat-traversal/README.md), [Event-Driven Servers (the C10k Problem)](../../../networking/high-performance-servers/event-driven-servers/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Dona Célia's Lodge</a></td><td>How a note gets from flat 12 to flat 47, whether anybody is at home or not</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Two Cakes</a></td><td>How a missed nod turns one note into two, and which number prevents it</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">The Empty Flat</a></td><td>What happens to a note when a neighbor is gone and nobody has noticed</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Everybody at the New Desk</a></td><td>Why the worst minute comes after the failure and not during it</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">From House to Phone</a></td><td>Which part of a chat app is the bell, the pigeonhole and the book</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 28 minutes</td></tr>
    <!-- Requirements -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Requirements</h3>
    <h8>The promise</h8></td>
    <td nowrap><code>RQ-06</code></td><td><a href="#rq-06">Requirements</a></td><td>What the service promises in numbers, and what it refuses to do</td></tr>
    <!-- Load Estimates -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Load Estimates</h3>
    <h8>How much</h8></td>
    <td nowrap><code>LE-07</code></td><td><a href="#le-07">Message Rate</a></td><td>20 billion messages a day, and how high the peak really is</td></tr>
    <tr><td nowrap><code>LE-08</code></td><td><a href="#le-08">Connection Memory</a></td><td>What one open line costs, and why there are 150 gateways and not 44</td></tr>
    <tr><td nowrap><code>LE-09</code></td><td><a href="#le-09">Transient Message Storage</a></td><td>How little is stored when messages leave after delivery</td></tr>
    <!-- Connections -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Connections</h3>
    <h8>How to reach a phone</h8></td>
    <td nowrap><code>CO-10</code></td><td><a href="#co-10">Open Connection vs Polling</a></td><td>Why the server needs a bell, and what asking every five seconds would cost</td></tr>
    <tr><td nowrap><code>CO-11</code></td><td><a href="#co-11">Wake-Up via Push Notifications</a></td><td>How to knock on a closed app through Apple and Google, who promise nothing</td></tr>
    <!-- Message Delivery -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Message Delivery</h3>
    <h8>From thumb to screen</h8></td>
    <td nowrap><code>MD-12</code></td><td><a href="#md-12">Message Delivery Path</a></td><td>Where 185 ms go, and which machine may give which tick</td></tr>
    <tr><td nowrap><code>MD-13</code></td><td><a href="#md-13">Client Message ID & Deduplication</a></td><td>The ID from the phone, and the two places that remember it</td></tr>
    <tr><td nowrap><code>MD-14</code></td><td><a href="#md-14">Per-Conversation Sequence Numbers</a></td><td>One counter per conversation, and why clocks can't put a chat in order</td></tr>
    <tr><td nowrap><code>MD-15</code></td><td><a href="#md-15">Offline Mailbox</a></td><td>Who owns a message at each moment, and why there's one mailbox per device</td></tr>
    <!-- Groups -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Groups</h3>
    <h8>One to many</h8></td>
    <td nowrap><code>GR-16</code></td><td><a href="#gr-16">Group Fan-Out (1,024 Members)</a></td><td>One text, 1,023 pointers, and who turns one into many</td></tr>
    <!-- Extended Features -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Extended Features</h3>
    <h8>Beyond text</h8></td>
    <td nowrap><code>EF-17</code></td><td><a href="#ef-17">End-to-End Encryption & Multi-Device</a></td><td>What a doorkeeper who can't read the notes forces on everybody else</td></tr>
    <tr><td nowrap><code>EF-18</code></td><td><a href="#ef-18">Media Messages</a></td><td>Why a photo goes by another way, and the message carries only a key and an address</td></tr>
    <!-- Cost & Choice -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Cost & Choice</h3>
    <h8>The bill</h8></td>
    <td nowrap><code>CS-19</code></td><td><a href="#cs-19">Chat Cost per User</a></td><td>What one user costs per month, and which line of the bill is the big one</td></tr>
    <tr><td nowrap><code>CS-20</code></td><td><a href="#cs-20">WhatsApp, Messenger, Discord & Slack Designs</a></td><td>One question that separates four published systems, and tells you which one to copy</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 31 minutes</td></tr>
    <!-- One Message -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>One Message</h3>
    <h8>Second by second</h8></td>
    <td nowrap><code>SM-21</code></td><td><a href="#sm-21">Tunnel in Slow Motion</a></td><td>One message, one tunnel, two dead servers, and every tick in between</td></tr>
    <tr><td nowrap><code>SM-22</code></td><td><a href="#sm-22">Crash Points</a></td><td>What's left behind after a crash at each step, and who repairs it</td></tr>
    <!-- Bytes & Rows -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Bytes & Rows</h3>
    <h8>On the line</h8></td>
    <td nowrap><code>WB-23</code></td><td><a href="#wb-23">Frames & Push Payload</a></td><td>The eight frames, the first 48 bytes of a message, and the request that knocks</td></tr>
    <tr><td nowrap><code>WB-24</code></td><td><a href="#wb-24">Message, Member & Mailbox Tables</a></td><td>The rows behind the ticks, and the key that each question needs</td></tr>
    <!-- Lost Lines -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Lost Lines</h3>
    <h8>Phones that vanish</h8></td>
    <td nowrap><code>LC-25</code></td><td><a href="#lc-25">Half-Open Connections</a></td><td>Why a write into a dead line succeeds, and who notices first</td></tr>
    <tr><td nowrap><code>LC-26</code></td><td><a href="#lc-26">Heartbeat Interval</a></td><td>How often a phone should say that it's still there, in battery, load and lost lines</td></tr>
    <tr><td nowrap><code>LC-27</code></td><td><a href="#lc-27">Session Registry</a></td><td>A register with 100 million entries that may be wrong, and the four races around it</td></tr>
    <!-- Storms -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Storms</h3>
    <h8>Everybody at once</h8></td>
    <td nowrap><code>ST-28</code></td><td><a href="#st-28">Reconnect Storm</a></td><td>Why servers that work at full speed let nobody in, and what a random pause does</td></tr>
    <tr><td nowrap><code>ST-29</code></td><td><a href="#st-29">Regional Mailboxes & 100 Times the Load</a></td><td>What breaks first at a hundredth of this size, and at a hundred times</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>It happened</h8></td>
    <td nowrap><code>RC-30</code></td><td><a href="#rc-30">WhatsApp Outage, 22 February 2014</a></td><td>A router drops a network, and the servers drown in their own messages</td></tr>
    <tr><td nowrap><code>RC-31</code></td><td><a href="#rc-31">Discord Outage, 25 March 2026</a></td><td>A deploy stops one sixth of all sessions, and the storm moves on</td></tr>
    <tr><td nowrap><code>RC-32</code></td><td><a href="#rc-32">Meta Outage, 4 October 2021</a></td><td>WhatsApp gone for five and a half hours, first without roads and then without an address</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 12 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Start here</h8></td>
    <td nowrap><code>BY-33</code></td><td><a href="#by-33">Chat Server in Five Steps</a></td><td>From passing on a note to pigeonholes, numbers, order and groups</td></tr>
    <tr><td nowrap><code>BY-34</code></td><td><a href="#by-34">Break It</a></td><td>Kill the server at four moments, and make two mistakes that really lose the message</td></tr>
    <tr><td nowrap><code>BY-35</code></td><td><a href="#by-35">Exercises</a></td><td>A smaller app, a tablet, a late goodbye, and a region with too few gateways</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-36</code></td><td><a href="#rf-36">What People Get Wrong</a></td><td>Nine sentences that sound right, and what's true instead</td></tr>
    <tr><td nowrap><code>RF-37</code></td><td><a href="#rf-37">Formulas</a></td><td>Eight sums for the back of an envelope, with the numbers of this page</td></tr>
    <tr><td nowrap><code>RF-38</code></td><td><a href="#rf-38">Glossary</a></td><td>The words of this page with their picture from the house</td></tr>
    <tr><td nowrap><code>RF-39</code></td><td><a href="#rf-39">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
An apartment house with 60 flats and one doorkeeper. No computer needed.

<a id="id-01"></a>
## `ID-01` Dona Célia's Lodge
<!-- The Idea | A scene | How a note gets from flat 12 to flat 47, whether anybody is at home or not -->
At the entrance of the house sits Dona Célia. Whoever wants to tell a neighbor something writes a note and gives it to her. Behind her is a wall of pigeonholes, one for each flat.

![A wall of small brass doors with numbers, row above row, in a public building](./figures/pigeonholes.jpg)
*Figure 1: One compartment per person, and it doesn't matter whether that person is there. Célia's wall is simpler, 60 open pigeonholes. Photo: Carol M. Highsmith, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Post_office_boxes_in_the_Isaac_C._Parker_Federal_Building_%26_U.S._Courthouse,_Fort_Smith,_Arkansas_LCCN2016645824.tif). Scaled down.*

Ana lives in flat 12. On Saturday there's a party in the house, and she wants her friend Rui in flat 47 to bring a cake.

![Ana stands at the counter and gives Célia a note for flat 47. Behind Célia hang two lists: who is at home, and the pigeonholes. The note lies in number 47. Célia rings, and Rui on the fifth floor says that he's coming](./figures/lodge.svg)
*Figure 2: The note lies in the pigeonhole before Célia nods and before she rings. So it's safe, whatever happens next.*

Célia works by three rules:

1. **First the pigeonhole, then the nod.** She puts the note into 47, writes on it which slip it is in this pigeonhole (say, slip 3), and only then nods to Ana: "I have it".
2. **Then the bell.** If 47 is on her list of people who are at home, she rings. If not, the note simply waits.
3. **The note stays until the neighbor says "I have it".** Only then does she take it out.

Ana can go after the nod. She doesn't have to know if Rui is at home, asleep or in Brazil.

<a id="id-02"></a>
## `ID-02` Two Cakes
<!-- The Idea |  | How a missed nod turns one note into two, and which number prevents it -->
One Thursday the rules aren't enough. Ana hands over her note, Célia nods, and at this moment a man with a large parcel walks between them.

![Célia nods behind her counter. A man with a large parcel stands between her and Ana, and Ana asks herself if Célia has taken the note](./figures/nod.svg)
*Figure 3: The note is safe. The only one who doesn't know it is Ana.*

![Four pictures. At 18:00 Ana gives the note, and a man with a parcel hides Célia's nod. At 18:01 Rui picks the note up. At 18:03 Ana gives the same note again, and pigeonhole 47 is empty, so Célia takes it for a new one. On Saturday Rui brings two cakes](./figures/cakes.svg)
*Figure 4: Ana did the right thing, Célia did the right thing, and there are two cakes.*

Look at what Ana knows at 18:03. She has seen no nod. Either Célia never got the note, or she got it and Ana missed the nod. From where Ana stands, the two look exactly the same. If she does nothing, the note may be lost. If she gives it again, it may arrive twice. Giving it again is the better mistake, so the house needs a way to notice the second one.

Looking into the pigeonhole doesn't help, because Rui is quick and it's empty again. What helps is a **number that Ana writes on the note before she gives it away for the first time**, and a book.

![Three pictures. At 18:00 Ana's note has the number 7, and Célia writes Ana 7 into her book. At 18:01 Rui takes the note, and the line in the book stays. At 18:03 the same note comes again, Célia finds Ana 7 in the book, nods, and rings nobody](./figures/number.svg)
*Figure 5: The pigeonhole forgets, the book doesn't. Now Ana may give the note as often as she likes.*

If Ana wrote a *new* number on the second try, the book would be useless. And if Célia compared the words instead, she'd throw away a real second note that says "OK" like the first. Célia keeps each line for a day. For the odd note that comes back even later, Rui remembers the numbers that he has read.

<a id="id-03"></a>
## `ID-03` The Empty Flat
<!-- The Idea |  | What happens to a note when a neighbor is gone and nobody has noticed -->
A week later there's another party, another note, and everything goes wrong that can go wrong. Rui has left the house by the back door. Nobody saw him, and on Célia's list he's still at home.

![Five pictures. At 18:00 the note lies in 47 as slip 3, and Célia runs to a burst pipe before she can nod. At 18:02 Tomé takes her chair and rings at 47, where nobody is. At 18:03 Ana brings note 7 again, and Tomé finds it in the book and nods. At 19:42 Rui is back and takes the note, but Tomé is called away. At 19:46 Rui says that he has everything up to slip 3, Célia clears the pigeonhole, and a slip for Ana lies in number 12](./figures/evening.svg)
*Figure 6: Twice a doorkeeper runs off at the worst moment. The note survives both times, because it lies in the pigeonhole and not in somebody's hand.*

| Time | What happens | What Ana knows |
|---|---|---|
| 18:00 | Célia writes note 7 into the book, puts it into 47 as slip 3, and runs to a burst pipe | nothing |
| 18:02 | Tomé takes her chair, finds the note in 47, sees "at home" on the list and rings | nothing |
| 18:03 | Ana gives note 7 again. It's in the book, so Tomé only nods | **the house has it** |
| 18:12 | Ten minutes, and nobody has come down. Tomé crosses Rui off the list. The note stays | |
| 19:42 | Rui comes home and takes the note. Tomé is called away and doesn't hear "I have it" | |
| 19:46 | Célia is back and asks: "What's your last slip?" "Number 3." She clears 47. She puts a slip into Ana's pigeonhole, 12: "Rui has your note 7" | **Rui has it**, as soon as she passes by |

The two numbers have different jobs. The 7 is Ana's, and it finds a note that comes twice. The 3 belongs to Rui's pigeonhole, and it tells in one word how far he has read, whoever wrote the notes.

So Ana gets two signs, and they mean different things. The first one says that the *house* has her note. The second one says that *Rui* has it, and only Rui can say that. Célia can't, even if she has rung for ten minutes: a bell that rings isn't a neighbor who hears it. There's a third sign if Rui wants to give it: "I've read it".

And the doorkeepers may come and go. What must never burn is the wall of pigeonholes and the book.

<a id="id-04"></a>
## `ID-04` Everybody at the New Desk
<!-- The Idea |  | Why the worst minute comes after the failure and not during it -->
One night the list of people at home gets lost. Tomé can't ring anybody, because he doesn't know who's there. So the 40 people who are at home have to come down and give their names.

Each one takes half a minute, so 40 people need 20 minutes. That would be fine if they'd stand in line. But they're busy people, and nobody waits longer than five minutes.

![Three pictures. At 22:00 40 people stand in line at Tomé's desk. At 22:05 ten are on the list, and the other 30 walk away and stand at the end again. At 22:06 Tomé calls names of people who have left](./figures/desk.svg)
*Figure 7: Tomé works without a break. After the first ten, nobody else gets on the list.*

The cure is a sheet on the door. Each neighbor gets a time, drawn by lot and spread over half an hour.

![A sheet on the door: Mia 22:04, Lucas 22:11, Rui 22:19, and so on until 22:30. Lucas stands alone at the desk at 22:11](./figures/door.svg)
*Figure 8: Tomé isn't faster than before. But everybody comes when it's their turn, nobody walks away, and at half past ten the list is complete.*

<a id="id-05"></a>
## `ID-05` From House to Phone
<!-- The Idea |  | Which part of a chat app is the bell, the pigeonhole and the book -->
A chat app is this house with a hundred million people in it. Your phone doesn't talk to your friend's phone. It talks to a computer of the company, and that computer has pigeonholes, a book with numbers and a list of who can be reached.

![Two rows. In the house: Ana, Célia, the book, the pigeonhole, the list of people at home, Rui. In the computer, below each of them: Ana's phone, gateway, known IDs, mailbox, register, Rui's phone](./figures/pairs.svg)
*Figure 9: Each thing in the house has its counterpart. An ID is a number that belongs to one thing only.*

| Word | In the house | In plain words |
|---|---|---|
| **Message** | the note | the text, with the number that your phone gave it |
| **Connection** | the bell to a flat | a line between your phone and the company that stays open all day |
| **Gateway** | Célia or Tomé at the bell | a computer that holds many of these lines. It may break at any time |
| **Mailbox** | the pigeonhole | where a message waits until your phone says "I have it" |
| **Register** | the list "at home" | which phone is reachable, and through which gateway. It can be wrong |
| **Message ID** | the 7 on the note, in Célia's book | how the company notices that the same message came twice |
| **Position** | slip 3 in pigeonhole 47 | how far your friend's phone has read its mailbox |
| **One tick** | the nod | the company has it |
| **Two ticks** | Rui says "I have it" | your friend's phone has it |
| **Blue ticks** | Rui says "I've read it" | it was on the screen |

**Where the picture stops being true.** Célia sees everybody who leaves by the front door. A phone that loses its radio always takes the back door, and the gateway sees nothing. Célia could read the notes. In WhatsApp they come in envelopes that only Rui's phone can open. Célia does everything herself: she rings, writes in the book, and fills the pigeonholes. In the computer these are three machines, and each can break for itself. The gateway only rings. A second one keeps the book, a third one the pigeonholes, and between those two there's a tray, "to hand out". And Célia's pigeonholes hang in one house. A chat company keeps each mailbox in three buildings, because a building can lose its power. And the bell rings within a second, not within a minute: a minute of this evening is about a second in the computer.

**Where you've met it.** One gray tick on your message and nothing more: your friend's phone is off or in a tunnel. Two ticks: it's on the phone, and nobody has said yet that it was read. A text that you sent on a plane appears hours later, all by itself, because your phone gave it in again. And if you once got the same message twice in some app, you've met Ana's second note without a number.

**In one breath**: a chat service writes your message down in a safe place first and only then says "I have it". It keeps the message until your friend's phone says "I have it" too. If your phone hears no answer, it sends the same message again. It has put a number on it before the first try, so the service recognizes the second copy, and your friend sees it only once.

How do computers do this for 100 million phones at once, across an ocean, in a fifth of a second?

# Level 2: How it works
Some years later. Ana works in Lisbon, Rui lives in São Paulo, and their notes are messages. On Saturday there's a party again, and Ana is flying in. On 21 September 2026 she types "Bring a cake".

These words come up all the time from here on:

- A **server** is a computer that answers others over a network. A **data center** is a building full of them. A **[region](../../../cloud/cloud-models/regions-availability-zones/README.md)** is a city or area with several data centers that fail independently, called **zones**.
- **ms** is a millisecond, a thousandth of a second. The **median**, also called **p50**, is the middle value: half are faster. At **p99**, 99 of 100 are faster. **kB, MB, GB, TB, PB** are thousand, million, billion, trillion and quadrillion bytes. A **GiB** is 7 % more than a GB.
- A **frame** is one small packet of data between phone and server, such as "here's a message" (SEND) or "I have it".
- A **database** keeps rows in tables on a disk. The **commit** is the moment from which a crash can't take a change away any more.
  A **transaction** is a group of changes that count all together or not at all, and a commit is its end.
- A **cache** keeps copies of things that are read often in fast memory. A **payload** is what a frame or a request carries. A **checksum** is a short number computed from the data, which shows if a byte has changed.
- **ACK** is short for acknowledgment: "I have it, and it's stored".
- An **ID** is a number that belongs to one thing only. Ana's phone makes one for each message by throwing dice, 16 bytes long, so no two are ever the same in practice.
- A **conversation** is a chat between two people or in a group. A **shard** is one part of a large database, on its own servers. The conversation of Ana and Rui has a shard with its numbers. Rui's phone has another one with its mailbox, because messages from all his chats go in there.
- A **push** is a knock on a phone through Apple or Google, for an app that isn't running.

![The parts. Ana's phone sends a SEND frame to gateway fra-08 in Frankfurt. From there it goes to the shard of the conversation, which checks the known IDs, takes the next number, and puts the message on its list to hand out. From there it goes into the mailbox in the shard of Rui's phone. That one asks the register where Rui is. Gateway sp-17 in São Paulo delivers to Rui's phone. If he can't be reached, Apple or Google knock](./figures/parts.svg)
*Figure 10: Blue may forget, orange may not. A gateway can die at any moment. The two shards hold the book, the tray and the pigeonholes, so each of them is kept three times.*

Two numbers of the house get new values. Ana's 7 becomes the ID `3eb0c431`, drawn at random. Rui's slip 3 becomes position 882.

The way of "Bring a cake":

1. **Write.** Ana's phone makes the ID, keeps the text in its own **outbox**, encrypts it, and sends it over its open line to `fra-08`, the nearest gateway.
2. **Look up.** The shard of this conversation looks for the ID in the table `seen`. It isn't there, so the message is new.
3. **Number.** The shard gives it the next number of the conversation, 4712.
4. **Store.** ID, number, text and the note "still to hand out" are written in one transaction, in two of three zones at least. That's the commit.
5. **Nod.** Now the shard may answer SENT, and Ana sees the first tick.
6. **Hand out.** The shard writes the message into the mailbox of each of Rui's devices, for his phone at position 882. When all have it, it's crossed off the list. If the shard dies on the way, its copy goes through the list again.
7. **Ring.** The register says that Rui's phone is connected to gateway `sp-17`. The message goes there and down the line.
8. **Have it.** Rui's phone stores the message, shows it, and answers ACK 882. The row in the mailbox is deleted, and Ana sees the second tick.

## Reference app
The service is invented. Where WhatsApp has published a number, the page starts from it.

| Parameter | Value | Origin |
|---|---|---|
| People per day, messages sent per day, phones connected at the busiest time | 500 M, 20 B (billion), 100 M | set |
| Copies delivered per message | 40 B / 19 B = 2.11, because of groups | **calc** from WhatsApp, 2014 [[1]](#r1) |
| Devices per person, wherever this page adds up a load | 1. Each further device adds as many deliveries, mailbox rows and pointers again, so with two devices double them | set, as in WhatsApp's numbers of 2014 |
| Largest group | 1,024 members | set, WhatsApp's limit since 2022 [[2]](#r2) |
| Regions | São Paulo, Frankfurt, Mumbai, three zones each | set |
| Gateways | 3 × 50 = 150 rented servers with 16 processors and 128 GiB of memory, $0.8568 per hour | set, price [[3]](#r3) |
| Phones that a gateway can log in | 10,000 per second | set |
| Servers for conversations (numbers, `seen`, "to hand out") | 3 × 16 = 48, each row in three zones: 22,500 commits/s and 156 GB of `seen` on each | set, calc |
| Servers for mailboxes | 3 × 16 = 48, each row in three zones: 46,842 rows/s and 31 GB on each | set, calc |
| Servers for the register and for finding the right shard | 30 | set |
| Home of a conversation, home of a mailbox | the region where most members are, here São Paulo. The region where the device is | set |
| Phone to its nearest gateway | 25 ms one way: 20 ms radio + 5 ms cable | set |
| Lisbon to Frankfurt | 1,890 km × 4.9 µs per km of glass × 2.08 for detours = 19 ms one way | **calc** |
| Frankfurt to São Paulo | 100 ms one way | set |
| Commit in two zones, one step inside a region, work on a phone | 4 ms, 1 ms, 5 ms | set |
| Rui's devices | `rui.0` phone, `rui.1` tablet. Ana's: `ana.0` phone, `ana.1` laptop | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. M is a million, B a billion.

<a id="rq-06"></a>
## `RQ-06` Requirements
<!-- Requirements | The promise | What the service promises in numbers, and what it refuses to do -->
"No note gets lost" was Célia's promise. "Fast and reliable" can't be tested, so a chat service needs one number per promise. Each of them decides a part of the design.

| Promise | Value (**set**) | What it forces |
|---|---|---|
| Loss | none after the first tick, even if a zone dies | the tick only after two of three zones have the message |
| Duplicates | never two on the screen | an ID from the phone, remembered in two places |
| Order | the same for every member of a conversation | one counter per conversation |
| Delay, both connected | p50 200 ms, p99 1 s from tap to screen, across an ocean | an open connection, few steps |
| Delay, app closed | as good as it gets | the last step belongs to Apple and Google |
| Waiting | up to 30 days for a phone that's off | a mailbox for each device |
| Availability | 99.99 % of all sends get a tick within 5 s | at most 30 days × 0.01 % = 4.3 minutes per month without service (**calc**) |

**It refuses** four things: to keep the history (the phones do that), to read or search messages, to say in which order two *different* conversations happened, and to promise that "last seen" is right. Each refusal saves a machine room, as the next topics show.

<a id="le-07"></a>
## `LE-07` Message Rate
<!-- Load Estimates | How much | 20 billion messages a day, and how high the peak really is -->
How many notes per second does the house have to take? 20 B a day are 20 B / 86,400 s = 231,481 per second on average. The usual exercise then multiplies by 5 or 10 "for the peak".

A worldwide messenger doesn't have to guess. WhatsApp published both numbers in 2014: 19 B messages in per day with a peak of 342,000/s, and 40 B out with a peak of 712,000/s. [[1]](#r1) So the peak is only 342,000 / (19 B / 86,400) = **1.56 times** the average. Evening travels around the Earth, and somewhere it's always night. An app for one country has a much sharper evening and must measure its own.

| Reference app (**calc**, [capacity.py](capacity.py)) | Average | Busiest second of the day | Per gateway |
|---|---:|---:|---:|
| Messages in | 231,481/s | × 1.56 = 360,000/s | 2,400/s |
| Messages out | × 2.11 = 487,329/s | × 1.54 = 749,474/s | 4,996/s |
| Phones that connect | | 156,463/s | 1,043/s |

- **The line that people forget is the last one.** WhatsApp had 147 M phones connected and 230,000 logins per second at the peak. [[1]](#r1) If 100 people are in a shop and 10 come per minute, each stays 100 / 10 = 10 minutes ([Little's Law](../../../reliability-performance/performance-laws/littles-law/README.md)). In the same way a connection lived 147 M / 230,000 = **639 s**, about 11 minutes. The source says "connecting and disconnecting". If both are in the 230,000, only half of them are logins, and a connection lives twice as long, 21 minutes. With 100 M phones that makes 100 M / 639 = 156,463 logins per second.

<a id="le-08"></a>
## `LE-08` Connection Memory
<!-- Load Estimates |  | What one open line costs, and why there are 150 gateways and not 44 -->
100 million open lines sound like the hard part. In memory they aren't. In January 2012 WhatsApp showed a single server with 2,277,845 open connections. It used 35 GB of active, 14 GB of inactive and 18 GB of fixed memory. [[4]](#r4) That's 67 GiB / 2,277,845 = **31.6 kB per connection**, with everything that hangs on it (**calc**).

At that price, 100 M connections need 3.16 TB. 23 servers of 128 GiB would hold them, full to the brim. With WhatsApp's 2.27 million on each it would be 44. The reference app has 150, and the reason is the bad day.

![A falling curve: seconds until all phones are back after a region has died, against the number of gateways. With 44 gateways it takes 114 seconds, with 150 it takes 33. Below 35 the remaining gateways have too little memory](./figures/gateways.svg)
*Figure 11: On a normal day 23 gateways have enough memory, and 35 if one region is gone. The minute after the failure asks for more. Computed by `capacity.py`.*

By hand for 150: a region dies, and 50 gateways are gone. Its 33.3 M phones call the other 100, that's 333,333 phones each. A gateway can log in 10,000 phones per second (set), so the last one is back after 33 s. With 44 gateways, a good 29 are left, and it takes 114 s. The 106 extra machines cost 106 × $0.8568 × 730 h = $66,300 a month. WhatsApp also went back from two million phones per server to about one million, to have more head room. [[1]](#r1)

| Gateways (**calc**) | Phones on each, normal day | After a region has died | Phones cut off when one gateway dies |
|---:|---:|---:|---:|
| 44 | 2.27 M | 3.41 M, 100 GiB | 2.3 % |
| **150** | 0.67 M | 1.0 M, 29 GiB | 0.67 % |

"A server has 65,535 ports, so it can hold 65,535 phones" is wrong, by the way. A port is a number behind the address, like the flat behind the house number. A connection is named by the addresses *and* ports of both sides ([Sockets & Ports](../../../networking/tcp/sockets-ports/README.md)), and all phones share the server's one port 443.

<a id="le-09"></a>
## `LE-09` Transient Message Storage
<!-- Load Estimates |  | How little is stored when messages leave after delivery -->
Célia's wall never gets full, because notes leave. "20 billion messages a day, so we need a huge database" is the most common wrong turn of this problem. If a message is deleted after delivery, what lies there is **rate × waiting time**.

| 42.1 B deliveries per day | Share (set) | Mean wait (set) | Rows that wait (**calc**) |
|---|---:|---:|---:|
| The phone is reachable | 90 % | under 1 s | under 0.5 M |
| The phone is off or away | 9.9 % | 4 h | 42.1 B × 9.9 % × 4 / 24 = 0.69 B |
| The phone never comes back | 0.1 % | 30 days | 42.1 B × 0.1 % × 30 = 1.26 B |
| **Together** | | | **1.96 B × 254 bytes = 497 GB** |

- **65 % of the stored mail belongs to dead phones.** So the size is decided by the day on which you give up, and hardly by the number of users.
- **Keeping everything** once would be 20 B × 365 × 254 bytes = 1.85 PB per year, 3,700 times as much. The 254 bytes per row are measured in PostgreSQL 17 with 65 bytes of text and two indexes that grow row by row ([tables.sql](tables.sql)).
- **One device per person** is assumed here. With a tablet next to each phone it's about 1 TB.
- **The writes don't go away.** 749,474 rows per second go into the mailboxes at the peak, in three zones, 190 MB/s for the whole fleet and per copy. At WhatsApp half of the messages were read within 60 s, and a cache in front of the files answered 98 % of the reads. [[1]](#r1)

<a id="co-10"></a>
## `CO-10` Open Connection vs Polling
<!-- Connections | How to reach a phone | Why the server needs a bell, and what asking every five seconds would cost -->
How does Rui's phone find out that there's something for him? The simplest way is to go down and ask. For computers it's called **polling**, and at this size it's hopeless.

| Way | How it works | For 100 M phones |
|---|---|---|
| **Polling** | the phone asks every 5 s: "Anything new?" | 100 M / 5 = 20 M questions per second for 0.75 M messages, and still 2.5 s of delay on average (**calc**) |
| **[Long polling](../../../apis-backend/push-streaming-styles/long-polling/README.md)** | the server keeps the question open until there's an answer | an open line per phone anyway, and a new question after each message |
| **WebSocket** | one line stays open, and both sides speak when they want | one login per 11 minutes, then a few dozen bytes per message |
| **Push** | Apple or Google knock | needs no line of your own, but promises nothing |

The design takes a [WebSocket](../../../apis-backend/push-streaming-styles/websockets/README.md) while the app is open, and a push when it's closed. The price of the open line is that it has to live on *one* machine. A normal web server can send your next click anywhere. Here a message has to find the one gateway of 150 that holds Rui's line. That's what the register is for.

<a id="co-11"></a>
## `CO-11` Wake-Up via Push Notifications
<!-- Connections |  | How to knock on a closed app through Apple and Google, who promise nothing -->
Phones save power, so a closed app has no line at all. Only the operating system keeps one, to Apple (APNs) or to Google (FCM). Your server asks them to knock. Nothing may break if the knock never comes.

| | APNs (Apple) | FCM (Google) |
|---|---|---|
| Largest payload | 4,096 bytes [[13]](#r13) | 4,096 bytes [[14]](#r14) |
| Promise | "best-effort service", may change the order [[15]](#r15) | no promise about the order [[16]](#r16) |
| Phone is off | keeps **one** notification per app, usually the latest, for 30 days or less [[15]](#r15) | keeps them for up to 28 days [[17]](#r17) |
| Wakes a sleeping phone | with a visible message and priority 10. A silent push is held back and not guaranteed [[19]](#r19) | with high priority, also when the phone is dozing [[18]](#r18) |

- **The push is the bell, never the note.** If 40 messages wait for an iPhone that's off, Apple keeps one notification. An app that shows only what came by push has lost 39. So the push says "you have mail up to position 882", and the app comes and gets it.
- It's sent at once if the register doesn't know the phone, and otherwise after 10 s without an ACK. How to handle tokens and retries: [Design a Notification Service](../../easy-system-problems/design-a-notification-service/README.md).

<a id="md-12"></a>
## `MD-12` Message Delivery Path
<!-- Message Delivery | From thumb to screen | Where 185 ms go, and which machine may give which tick -->
First a calm evening: Rui stands on the platform, his phone is connected, and nobody runs off. The message crosses one ocean and is written down twice, in the shard of the conversation and in the mailbox.

![Six columns: Ana, fra-08, shard, mailbox, sp-17, Rui. SEND leaves at 5 ms, reaches Frankfurt at 44 and the shard at 145. The mailbox has it at 154, and DELIVER reaches Rui at 180. The answer SENT reaches Ana at 289 ms. Rui's ACK leaves at 185, and as a receipt it reaches Ana at 359 ms](./figures/path.svg)
*Figure 12: Time runs down. The long slanted lines are the ocean, and everything else is short. Times from `tunnel.py`.*

| Step | Takes | Clock (**calc**) |
|---|---:|---:|
| Ana's phone encrypts, writes to its outbox, shows a small clock | 5 ms | 5 ms |
| Radio, then Lisbon to Frankfurt | 20 + 19 ms | 44 ms |
| `fra-08` finds the shard, the frame crosses the ocean | 1 + 100 ms | 145 ms |
| Shard: seen before? next number, commit in two zones | 4 ms | 149 ms |
| Over to the mailbox, commit in two zones | 1 + 4 ms | 154 ms |
| Ask the register, then `sp-17`, cable and radio to Rui | 1 + 25 ms | 180 ms |
| Rui's phone decrypts, stores, shows | 5 ms | **185 ms** |

| Sign | It says | Who may say it | Ana sees it after (**calc**) |
|---|---|---|---:|
| One tick | it's stored in two zones | the shard, after the commit (SENT) | 149 + 100 + 1 + 39 = 289 ms |
| Two ticks | it's stored on Rui's phone | Rui's phone, after storing it (ACK) | 185 + 25 + 1 + 4 (delete and receipt, one commit) + 100 + 4 (Ana's mailbox) + 1 + 39 = 359 ms |
| Blue ticks | it was on the screen | Rui's app (RECEIPT) | when he looks |

- **Radio and distance take 164 of the 185 ms**, the phones 10, the servers 11. A faster database would be worth nothing here. Rui has the text even 104 ms before Ana sees her first tick.
- **Two common mistakes.** The gateway reports "delivered" when its write into the line succeeds: that's Célia taking the ringing bell for a neighbor. Or the phone says ACK before it has stored the message. Then the row is deleted, the battery dies, and the message exists nowhere.
- **The other way round** the shard is near: Rui has his first tick after 61 ms, and his answer is on Ana's screen after 184 ms (**calc**). One conversation has one counter, so it has one home, and somebody is always far away from it.
- **Decision**: the message is stored in the home region of the conversation before Ana gets her tick, after 289 ms. A copy in Frankfurt could give the tick after 5 + 39 + 1 + 4 + 1 + 39 = 89 ms. But then every message between regions would be written twice, and the tick would only say "still an ocean away". Ana sees her own text at once anyway.

<a id="md-13"></a>
## `MD-13` Client Message ID & Deduplication
<!-- Message Delivery |  | The ID from the phone, and the two places that remember it -->
Ana's phone has sent the frame and hears nothing. Was the frame lost, or the answer? It's the missed nod again, and the phone can't know either. So it sends again. **Delivering exactly once over a line that can fail isn't possible.** What's possible is to send [at least once](../../../distributed-systems/delivery-guarantees/at-least-once-delivery/README.md) and to recognize the second copy by its ID.

```text
SEND  id 3eb0c431...  "Bring a cake"      shard: not in seen -> number 4712, commit
                                          (the answer gets lost)
SEND  id 3eb0c431...  "Bring a cake"      shard: in seen, it was 4712
SENT  id 3eb0c431...  number 4712         one tick, one cake
```

- **The mailbox isn't the book.** To look for duplicates among the waiting messages isn't enough, because the row is gone a second after delivery. The table `seen` must outlive the message that it protects.
- **The ID is made before the first try** and stored with the text. An app that makes a new one for each try has no protection.
- **Two places.** `seen` keeps an ID for 24 hours (set). That's 20 B × 125 bytes = 2.5 TB (**calc**), five times the mail itself. A copy that comes later is delivered again, and Rui's phone drops it: its own database allows each pair of sender and ID only once, forever.

A simulation of 10,000 messages over a line that loses 10 % of the frames and 10 % of the ticks:

```text
$ python3 retries.py
seen table    sorted by  frames sent  lost   twice   out of order
        no      arrival       12,316     0   1,064          3,848
       yes      arrival       12,339     0       0          3,608
       yes       number       12,339     0       0              0
```

Without `seen`, one message in ten is shown twice. That's no accident: 10 % of the ticks are lost, and each lost tick makes a copy (10 %, and a tenth of those again, makes about 11 %, here 10.6 %). With `seen` nothing is doubled, but over a third is still in the wrong place. That needs the next idea.

<a id="md-14"></a>
## `MD-14` Per-Conversation Sequence Numbers
<!-- Message Delivery |  | One counter per conversation, and why clocks can't put a chat in order -->
In the tunnel Rui types "Where are you?" at 14:15:10 (all times of this page are in one time zone, UTC). The message has to wait in his outbox, and the clock of his phone is three minutes slow. Ana's "Bring a cake" is typed at 14:15:23. Who was first, and what do the screens show?

![Two lists. Sorted by the clocks of the phones, Rui's question from 14:12:10 stands above Ana's message. Sorted by the number of the shard, Ana's message is 4712 and Rui's question is 4713](./figures/order.svg)
*Figure 13: With clocks, Rui's question slips in above texts that Ana has already read, and she misses it. With numbers it stands at the end, on both screens.*

- **The number isn't the order of typing.** It's the order in which the service accepted the messages. That's good enough, because it's the same for everybody. The clock is only printed next to the text.
- **An answer never comes before its question.** Whoever answers has received the question, so the question already has the lower number.
- **A gap means nothing by itself.** The mailbox of Rui's phone never gets what he wrote on this phone, so his numbers have holes. Whether something is missing is shown by the *position* in the mailbox: rows go down one line in order, and HELLO says "I have everything up to 881". The conversation number only sorts.
- **Decision**: one counter per conversation. If each write waits for its commit of 4 ms, a counter gives 1 / 4 ms = 250 numbers per second (**calc**), plenty for 1,024 people. One counter for the whole service would have to give 360,000, an ocean away for most, to put things in order that nobody compares. The theory is in [Message Ordering](../../../distributed-systems/delivery-guarantees/message-ordering/README.md).

<a id="md-15"></a>
## `MD-15` Offline Mailbox
<!-- Message Delivery |  | Who owns a message at each moment, and why there's one mailbox per device -->
A message always has an owner who must not lose it. First it's Ana's phone, then the shard of the conversation, then the mailbox, then Rui's phone. **An owner lets go only when the next one has confirmed.** All three ticks and all rules above follow from this sentence.

| Until | the owner is | It lets go when it hears |
|---|---|---|
| the commit in two zones | Ana's outbox | SENT, the first tick. A copy stays until the second one |
| each mailbox has it | the shard, on its list "to hand out" | the commits of the mailboxes |
| the ACK of Rui's phone | the mailbox | "I have everything up to 882" |
| Rui deletes the chat | the database on Rui's phone | nothing. The service has forgotten the message |


- **One mailbox per device, not per person.** With one per person, the ACK of Rui's tablet would delete the message before his phone has it. The price is one row of 254 bytes per extra device.
- **A position per mailbox.** Rui's mailbox numbers its rows: 881, 882. A phone that comes back says "I have everything up to 881", and gets the rest in order. One ACK of 12 bytes confirms a whole night.
- **Never "the highest position in the mailbox, plus 1".** The mailbox is empty most of the time, so the next message would be number 1 again, and a phone that asks for "after 881" would never see it. The counter has its own row, which survives the delete.
- **After a night offline**, 500 messages × 205 bytes = 102.5 kB (**calc**) come down in one go. After 30 days the rows are thrown away. That's also what WhatsApp says about its undelivered messages. [[20]](#r20)

<a id="gr-16"></a>
## `GR-16` Group Fan-Out (1,024 Members)
<!-- Groups | One to many | One text, 1,023 pointers, and who turns one into many -->
A note for the whole floor: Célia could copy it for each flat. Or she pins it up once and drops a slip into each pigeonhole, "look at the board, number 4712". One message that becomes many is called **fan-out**.

![The text of Ana's note is stored once. Three mailboxes, with positions 882, 17 and 5021, point to number 4712 with 147 bytes each. Each belongs to a phone. 1,020 more follow](./figures/group.svg)
*Figure 14: The text is stored once. What's multiplied is a pointer, and each mailbox has its own position.*

| Per message (**calc**) | 1,024 members | 100,000 members |
|---|---:|---:|
| 12 letters: a full copy for each, 254 bytes | 260 kB | 25.4 MB |
| 12 letters: text once + a pointer of 147 bytes for each | 151 kB | 14.7 MB |
| 2,000 bytes: a full copy for each | 2.24 MB | 219 MB |
| 2,000 bytes: text once + pointers | **153 kB** | 14.7 MB |
| One process sends to all, 70 µs each | 72 ms | 7.0 s |
| So many messages per second equal the peak of the whole service | 749,474 / 1,023 = 733 | **7.5** |

- **What a pointer is**: a row that says "conversation 7a31, number 4712" instead of the text. For a short text it saves little, because a row needs its keys and indexes anyway. For a long one it saves nearly all. The rows are measured in PostgreSQL 17 ([tables.sql](tables.sql)), one device per member.
- **Decision**: up to 1,024 members, pointers in the mailboxes. A phone in 300 groups then reads one mailbox and not 300 lists. For groups of 100,000 it turns around: one list per group, and gateways that follow it, because 8 messages per second would double the load of the company. The general question is [Fan-Out on Write vs on Read](../../core-trade-offs/fan-out-on-write-vs-on-read/README.md).
- **The 70 µs are real.** Discord measured 30 to 70 µs per send in its language Elixir, so one event for 30,000 people took 0.9 to 2.1 s. Its cure was one send per *machine*, which passes it on to its own people. [[21]](#r21) Here that's at most 150 sends.
- **"Read by" can explode.** 1,000 messages a day, 1,023 readers and two receipts each make 2,046,000 small frames. "Read up to 4712", sent each time somebody opens the chat (10 times a day, set), makes 10,230 with the same information (**calc**). It only works because messages have numbers.
- **If the server dies after member 600**, the text is already stored with its number, so the work can start again. A mailbox refuses a second row with the same conversation and number while the first one waits. If the phone has already confirmed and the row is gone, it gets a copy, and its own list of IDs drops it. The text stays until every device has said ACK, or for 30 days. Somebody who joins the group gets a number for that too, say 4713, and then only the messages after it.

<a id="ef-17"></a>
## `EF-17` End-to-End Encryption & Multi-Device
<!-- Extended Features | Beyond text | What a doorkeeper who can't read the notes forces on everybody else -->
In WhatsApp the notes come in sealed envelopes: only the phones of the two have the key. So all work that needs the text moves to the phones: searching, filtering, and handing the history to a new laptop. Since 2021 each WhatsApp device has its own key and its own connection, one phone and up to four others. [[22]](#r22)

| Ana sends | Work of her phone (**calc**) |
|---|---|
| to Rui, both with 2 devices | 3 envelopes: `rui.0`, `rui.1` and her own laptop `ana.1` |
| to Rui, both with 5 devices | 5 + 4 = 9 envelopes |
| the first message to a group, 1,024 people with 5 devices each | hands out a **sender key**: 5,119 × 129 bytes = 660 kB |
| every later message to the group | one envelope, copied by the server [[23]](#r23) |
| after anybody has left the group | all throw their sender keys away [[23]](#r23), so 660 kB again for everybody who writes |

A **sender key** is Ana's own key for this group. Each of the other 5 × 1,024 − 1 = 5,119 devices gets it once, in its own envelope. It holds two keys of 32 bytes, [[23]](#r23) which we count as 80 bytes with their numbering and padding (set), plus 41 of header and 8 of checksum. From then on one encrypted copy is enough for all, because all can open it.

- **What the company can't do any more**: search, look for spam in the text, show the text in a push, give the history to a new device. The old phone encrypts a bundle of recent chats for the new one instead. [[22]](#r22)
- **What it still sees**: who writes to whom, when, and how much. How does Ana's phone get a key for Rui if his phone is off? Each device leaves a stock of public keys with the service in advance, and Ana's phone fetches one together with the list of his devices. [[22]](#r22)[[23]](#r23) If that list is out of date, because Rui has a new tablet, our server refuses the message, and her phone encrypts it again for all. How the keys work: [End-to-End Encryption](../../../security/cryptography-in-practice/end-to-end-encryption/README.md).

<a id="ef-18"></a>
## `EF-18` Media Messages
<!-- Extended Features |  | Why a photo goes by another way, and the message carries only a key and an address -->
Nobody squeezes a parcel into a pigeonhole. It goes to the storeroom, and the pigeonhole gets a slip. Rui answers with a photo of a cake, 200 kB. On the chat line it would block all texts behind it. So his phone encrypts it with a random key, uploads it by HTTPS to a store for large files, and then sends a normal message with the address, the key and a checksum.

| Per day (**calc**, 5 % of messages with 200 kB, set) | Text | Media |
|---|---:|---:|
| Up | 20 B × 344 bytes = 6.9 TB | 1 B × 200 kB = 200 TB |
| Down | 42.1 B × 205 bytes = 8.6 TB | × 2.11 = 421 TB |
| Stored | 497 GB | 30 days × 200 TB = 6.0 PB |

- **By count, photos are a detail. By bytes, they're the whole service.** WhatsApp in 2014: 900 M photos, videos and voice notes a day among 19 B messages, 4.7 % (**calc**), but about 250 of its 550 servers for them, against about 150 for chat. [[1]](#r1)
- **Forwarding** sends address and key again, not the photo. One picture was downloaded 32 million times on a New Year's Eve. [[1]](#r1) The encrypted bytes are the same for everybody, only the key travels in each message. So one copy in a cache serves all 32 million, and the cache can't look at it.

<a id="cs-19"></a>
## `CS-19` Chat Cost per User
<!-- Cost & Choice | The bill | What one user costs per month, and which line of the bill is the big one -->
What's hard to build, 100 million open lines, isn't what's expensive.

| Per month | Arithmetic (**calc**, [capacity.py](capacity.py)) | Cost |
|---|---|---:|
| Traffic to the phones | (421 media + 8.6 text + 6.9 "I'm alive") TB × 30.4 days × $0.02 per GB (set) | $265,450 |
| Store for photos | 6.0 PB × $0.02 per GB (set) | $120,000 |
| Gateways | 150 × $0.8568 × 730 h | $93,820 |
| Servers for conversations, mailboxes, register: 48 + 48 + 30 | 126 × $0.8568 × 730 h | $78,808 |
| **Together** | / 500 M people = **0.11 cents each** | **$558,079** |

- **67 % of it is media.** Photos of 150 kB instead of 200 kB save $94,000, as much as all gateways cost.
- **Copying everything that must not be lost to a second region** (see [Regional Mailboxes](#st-29)) adds 212 MB/s on average, $11,100 a month (**calc**).
- Engineers, text messages for registration, and calls are missing here, and each of them can be larger than this table.

<a id="cs-20"></a>
## `CS-20` WhatsApp, Messenger, Discord & Slack Designs
<!-- Cost & Choice |  | One question that separates four published systems, and tells you which one to copy -->
The four look alike on a phone. Behind it nearly everything follows from one question: **does the server keep the history?**

```mermaid
flowchart TB
    Q{"Does the server<br/>keep the history?"}
    Q -->|"no"| A["Mailbox per device<br/>delete after ACK"]
    Q -->|"yes"| R{"Who reads<br/>the same list?"}
    R -->|"one person,<br/>many chats"| B["One queue per user<br/>several bookmarks"]
    R -->|"thousands in<br/>one channel"| C["One log per channel<br/>gateways subscribe"]
    A --> A1["WhatsApp"]
    B --> B1["Messenger"]
    C --> C1["Discord, Slack"]
```
*Figure 15: Private chats, or a company that never wants to lose a sentence: the answer to the first question decides the storage, and the second decides the fan-out.*

| | WhatsApp (2014) [[1]](#r1) | Messenger (2014) [[28]](#r28) | Discord (2017, 2023) [[21]](#r21)[[29]](#r29) | Slack (2023) [[24]](#r24) |
|---|---|---|---|---|
| Central object | mailbox | ordered queue per user | channel | channel |
| Way to a phone | about 1 M phones per server | queue "Iris", pushed over MQTT, a protocol for slow lines and small batteries | one process per community | channel servers in memory, gateways per region |
| Published size | 147 M connections, 712,000 messages/s out | 40 % less data without media than before | 5 M people at once | about 16 million channels per server at the peak, 500 ms across the world |
| Storage | offline store with a cache | a disk tier with its own pointer | ScyllaDB, trillions of messages | database behind the web application |

- **Take the mailbox** if the phones may be the archive. Take one log per channel if people search, scroll far back, or join later and want to read what was said before.
- **Discord's hard part is reading.** Everybody in a popular channel reads the same few rows, so one server of the database has all the work and the others none, a **hot spot**. Answering equal questions with one read and moving from 177 Cassandra to 72 ScyllaDB servers brought the p99 for old messages from 40 to 125 ms down to 15 ms. [[29]](#r29)
- **A check of our design**: WhatsApp held 1.47 times our connections (**calc**) on about 150 chat servers. So 150 gateways aren't bold, and a design that needs thousands has a mistake in it.

What exactly is stored where in the moment in which a server dies? And what do 33 million phones do to the servers that are left?

# Level 3: Under the hood
The evening of the empty flat again, now in milliseconds. Then the bytes on the line, the ways in which a phone can vanish, the minute after a region has died, and three days on which this went wrong for real companies.

For the measurements and times of this level:

| Parameter | Value | Origin |
|---|---|---|
| Computer of all measurements | Apple M1 Max, macOS, Python 3.9 with its SQLite, PostgreSQL 17.10 | |
| A new copy of a shard takes over | 2 s after the old one has died | set |
| Ana's phone sends again | after 3 s without a tick | set |
| Gateway waits for an ACK | 10 s | set |
| A phone hangs up during login | after 10 s, then a random pause of up to 30 s, 60 s, 120 s | set |
| PING of a quiet phone | every 240 s, every 30 s while the chat is on the screen | set |

<a id="sm-21"></a>
## `SM-21` Tunnel in Slow Motion
<!-- One Message | Second by second | One message, one tunnel, two dead servers, and every tick in between -->
Rui's train has entered a tunnel 33 seconds ago. For gateway `sp-17` his line is still open. Now Ana taps "Send", and two servers die at the worst moments. A minute of the evening in Célia's house is a second here.

![Slow motion in ten steps. Ana's message is stored, and the shard dies before the tick. A copy takes over, fills the mailbox and writes into a dead line. Ana sends again and gets her first tick. After ten seconds sp-17 gives up. After 102 seconds Rui is back at sp-31 and gets row 882. sp-31 dies with the ACK. Rui says HELLO 882 to sp-32, the row is deleted, and Ana gets her second tick](./figures/tunnel.svg)
*Figure 16: From the second step on, whoever dies, the message lies in the shard or in the mailbox until Rui's phone has said that it has it. Times from `tunnel.py`.*

```text
$ python3 tunnel.py
calm evening: on Rui's screen after 185 ms, first tick 289 ms, second tick 359 ms
       0  14:15:23.456  Ana     taps Send, her phone makes the ID 3eb0c431
     149  14:15:23.605  shard   has stored the message as 4712, and dies before the tick and before Rui's mailbox
   2,149  14:15:25.605  shard   the copy in the next zone takes over and finds 4712 on the list 'to hand out'
   2,154  14:15:25.610  mailbox row 882 is stored for Rui's phone
   2,155  14:15:25.611  sp-17   writes to connection 71, no error. Rui is in the tunnel
   3,286  14:15:26.742  Ana     her second try was answered: 4712 again. First tick
  12,155  14:15:35.611  sp-17   no ACK for 10 s: closes 71, asks for a push
 101,544  14:17:05.000  Rui     the train leaves the tunnel, the phone opens a new connection
 101,719  14:17:05.175  sp-31   HELLO, I have everything up to 881
 101,751  14:17:05.207  Rui     message 4712 is stored and on the screen, ACK 882 leaves
 101,776  14:17:05.232  sp-31   dies with the ACK in its hand
 105,976  14:17:09.432  sp-32   HELLO, I have everything up to 882
 105,981  14:17:09.437  mailbox deletes row 882 and notes a receipt for Ana, in one commit
 106,125  14:17:09.581  Ana     second tick
if sp-17 said "delivered" when its write succeeds, Ana would see two ticks 99.4 s before Rui has the text
```

| Time | In the house | State in the two shards | Who could lose the message now |
|---:|---|---|---|
| 0 ms | 18:00, Ana writes note 7 | nothing | Ana's phone, and it keeps it |
| 149 ms | Célia runs to the burst pipe. Here it's the machine with the book, not the one with the bell | ID, number and text are stored in two zones, "to hand out" | nobody. But Ana doesn't know that yet |
| 2,155 ms | 18:02, Tomé rings at 47 | the new leader has gone through the list, row 882 is in the mailbox | nobody. `sp-17` thinks that all is well |
| 3,286 ms | 18:03, note 7 again, first tick | the same, number 4712 was looked up and not given anew | nobody |
| 12,155 ms | 18:12, Tomé crosses Rui off | the same, register without Rui | nobody |
| 101,751 ms | 19:42, Rui takes the note | the same | nobody. Rui's phone has it too |
| 101,776 ms | Tomé is called away | the same, the ACK is lost | nobody |
| 105,981 ms | 19:46, "slip 3" | row 882 deleted, a receipt for Ana noted, the ID stays for a day | from here on it's Rui's phone alone |

Three things decide this run. The commit comes before the tick. A new leader goes through the list "to hand out" before it does anything else. And the row is deleted only on the word of Rui's phone, which says what it has with each HELLO. The gateways decide nothing, so any of them may come and go.

Who makes the copy in zone b the leader? The three copies vote, and a majority of two gives it a higher **term**, like the number of a legislature. If the old leader isn't dead but only slow, it comes back with its old term, and the others refuse its commits. So 4713 can't be given twice. That's [Raft](../../../distributed-systems/consensus/raft/README.md).

Between the light and HELLO lie 175 ms: a round trip of 50 for TCP, one for the encryption (TLS 1.3), one for the WebSocket, whose client must wait for the server's yes, [[5]](#r5) and 25 until HELLO arrives (**calc**). The old line would save them. But Rui's phone has a new address after the tunnel, and a TCP line can't move with it.

<a id="sm-22"></a>
## `SM-22` Crash Points
<!-- One Message |  | What's left behind after a crash at each step, and who repairs it -->
Célia's house survives because each step leaves something behind that somebody else can find. For a design review, this table is worth more than the diagram: one row for each moment, and in each row somebody who acts without being asked.

| Crash | State left behind | What repairs it |
|---|---|---|
| `fra-08` dies after it has read SEND | only the text in Ana's outbox | no tick, Ana's phone sends again with the same ID |
| The shard dies before the commit | the same | the same |
| The shard dies after the commit, before SENT | stored on the list "to hand out", and Ana doesn't know | the new leader goes through the list and rings. Ana sends again, `seen` answers 4712, and that only brings her the tick |
| The shard dies while it hands out | some mailboxes have the row, and the list still has the message | the new leader hands out again. A mailbox refuses the second copy while the first one waits. If the row was already confirmed and deleted, the phone gets a second copy, and its list of IDs drops it |
| `sp-17` dies after writing DELIVER | row 882 is still there | Rui's phone says HELLO, "I have 881", and gets it again |
| Rui's phone has stored it, and the ACK gets lost | row 882 is still there | HELLO, "I have 882": deleted. If the phone dies between storing and noting 882, the row comes again, and its own list of IDs drops it |
| Row 882 is deleted, and the second tick doesn't reach Ana, or her phone is off | a receipt "for ana.0: up to 4712", written on the shard of Rui's phone in the same transaction as the delete | a step that may be repeated carries it into Ana's mailbox. There it waits like a message, until her phone says ACK |
| **All of São Paulo is lost** | conversations and mailboxes are copied to a second region about a second late (set), so the last second may be missing | the new region raises the **epoch**, a number in front of all counters, so that no number is given twice. It answers HELLO with the new epoch. Then each phone sends everything again that has no *second* tick, with the old IDs |

- **The last row is the best trick of the design.** The phone of the sender is a free backup of all mail that hasn't been delivered. But it has to be told to use it, because after the first tick a phone has no reason to send again. That's the [end-to-end argument](../../../distributed-systems/fundamental-limits/end-to-end-argument/README.md): only the two ends can know that the job is done.
- **It has a hole**, and it should be said aloud. If a region is lost *and* Ana's phone falls into the sea in the same second, a message with one tick is gone. Whoever can't accept that needs a commit in a second region, which costs one more ocean per message.
- [Build your own](#by-34) kills a real server at these moments.

<a id="wb-23"></a>
## `WB-23` Frames & Push Payload
<!-- Bytes & Rows | On the line | The eight frames, the first 48 bytes of a message, and the request that knocks -->
A note of 12 letters shouldn't travel in a parcel. A normal web request carries hundreds of bytes of headers. After one login, phone and gateway exchange small binary frames over a [WebSocket](../../../apis-backend/push-streaming-styles/websockets/README.md) instead. The layout is **set** for this page. WhatsApp doesn't publish its own, only that its line is encrypted with Noise Pipes, where we take TLS. [[23]](#r23)

| Type | Frame | Direction | Fields | Bytes (**calc**) |
|---:|---|---|---|---:|
| `00` | HELLO | phone to server | device, last position, token that proves who it is | 52 |
| `01` | SEND | phone to server | message ID, conversation, clock of the phone, one encrypted text per device | 262 |
| `02` | SENT | server to phone | message ID, number, clock of the server | 36 |
| `03` | DELIVER | server to phone | position, conversation, number, sender, message ID, clock, encrypted text | 127 |
| `04` | ACK | phone to server | "I have stored everything up to position 882" | 12 |
| `05` | RECEIPT | both | conversation, delivered or read, up to which number | 21 |
| `06` | TYPING | both | conversation, on or off. Never stored, first to be thrown away | 13 |
| `07` | PING, PONG | both | nothing, "I'm still here" | 4 |

![The first 48 bytes of SEND in rows of eight: type 01, flags 00, length 0102 which is 258, message ID 3eb0c431 to 4e11d2a7, conversation 7a31, clock, number of devices 03, device rui.0, size 0041 which is 65 bytes](./figures/send.svg)
*Figure 17: What Ana's phone sends first. Each byte here is in the output below. The text itself comes later and can't be read by the server. Computed by `frame.py`.*

```text
$ python3 frame.py
SEND, the first 48 of, 262 bytes
  0000  01 00 01 02 3e b0 c4 31 c2 6a 19 d8 f0 a2 7b 5c
  0010  4e 11 d2 a7 00 00 00 00 00 00 7a 31 00 00 01 a0
  0020  c4 52 4e 40 03 5c 10 00 00 00 07 01 00 00 41 00
SENT, 36 bytes
  0000  02 00 00 20 3e b0 c4 31 c2 6a 19 d8 f0 a2 7b 5c
  0010  4e 11 d2 a7 00 00 00 00 00 00 12 68 00 00 01 a0
  0020  c4 52 4e d5
DELIVER, the first 62 of, 127 bytes
  0000  03 00 00 7b 00 00 00 00 00 00 03 72 00 00 00 00
  0010  00 00 7a 31 00 00 00 00 00 00 12 68 3a 51 00 00
  0020  00 02 01 00 3e b0 c4 31 c2 6a 19 d8 f0 a2 7b 5c
  0030  4e 11 d2 a7 00 00 01 a0 c4 52 4e 40 00 41 00 00
ACK, 12 bytes
  0000  04 00 00 08 00 00 00 00 00 00 03 72
text 12 B, ciphertext per device 65 B, HELLO 52 B
on the wire: SEND 262 + 8 WebSocket + 22 + 52 = 344 B, DELIVER 127 + 4 + 22 + 52 = 205 B
```

- **Hex** writes each byte as two signs from 0 to f, so `0041` is 4 × 16 + 1 = 65. In ACK, `0372` is 3 × 256 + 7 × 16 + 2 = 882: with 12 bytes a phone confirms a whole night. In SENT, `1268` is 4712.
- **344 bytes for 12 letters.** Each device gets its own encrypted copy of 65 bytes. 41 are the header: a version byte, the sender's current public key of 32 bytes, and two counters of 4. 16 are the padded text. 8 are the checksum, the shortest that Signal's specification allows. [[7]](#r7) The specification names the fields, the sizes of version and counters are set. The WebSocket adds 8 bytes, [[5]](#r5) TLS 22, [[6]](#r6) TCP and IPv4 52.
- **SENT and ACK have different senders and different meanings**: "the service has it", and "Rui's phone has it in its database".

**A real one to compare.** Discord documents its frames, and they're JSON. This is what a client sends when it comes back from its tunnel [[30]](#r30):

```json
{
  "op": 6,
  "d": {
    "token": "my_token",
    "session_id": "session_id_i_stored",
    "seq": 1337
  }
}
```

`op` 6 is Resume, and `seq` is the last number that the client has seen. The server sends what was missed, in order. It's HELLO with "I have everything up to 881", in another dress.

**The knock** for an iPhone is one HTTP/2 request to Apple. The fields are Apple's [[13]](#r13)[[15]](#r15), the values are ours:

```text
:method = POST
:path = /3/device/9f2c...                  the push token of Rui's phone
host = api.push.apple.com
apns-topic = com.example.chat
apns-push-type = alert
apns-priority = 10                         now, and it may wake the phone
apns-expiration = 1792592123               Unix time, 30 days after the message
apns-collapse-id = mailbox                 a new knock replaces the old one

{"aps": {"alert": {"title": "New message"}, "mutable-content": 1}, "pos": 882}
```

`mutable-content` wakes a small part of the app for a moment. It can fetch and decrypt the message and show the real text. Apple answers 200, which means "I've taken it" and not "Rui has seen it". On 410 `Unregistered` the app is gone from this phone, so the token is deleted, and 429 means too many knocks for one phone. [[31]](#r31)

<a id="wb-24"></a>
## `WB-24` Message, Member & Mailbox Tables
<!-- Bytes & Rows |  | The rows behind the ticks, and the key that each question needs -->
There's no big table `messages` that everybody reads. Each question gets its own small table, with a key that lets one shard answer it alone.

![Six small tables with one row each. In the shard of the conversation: conversation 7a31, last number 4712. member: rui with two devices, since number 1. seen: ana.0 and 3eb0c431 got number 4712. post: number 4712, 65 bytes, still to rui.0. In the shard of Rui's phone: box: rui.0, last position 882. mailbox: rui.0, position 882, number 4712, 65 bytes. receipt: to ana.0, up to 4712](./figures/rows.svg)
*Figure 18: Left what the conversation knows, right what Rui's phone still has to get. As soon as the right side is stored, the row in `post` is deleted. `last_pos` has its own table, because the mailbox is empty most of the time.*

Three transactions on two servers (the functions `send()` and `hand_out()` in [tables.sql](tables.sql)):

```sql
-- 1. shard of the conversation, one commit, then SENT
select last_seq from conversation where id = 0x7A31 for update;             -- one sender at a time
select seq from seen where device = 'ana.0' and client_id = '3eb0c431-...'; -- found? return it and stop
update conversation set last_seq = last_seq + 1 ...;                        -- 4712
insert into seen ...;
insert into post ...;                                                       -- the list "to hand out"

-- 2. shard of the device, once for each device, repeated until all have it
update box set last_pos = last_pos + 1 where device = 'rui.0' ...;          -- 882
insert into mailbox ... on conflict (device, conversation, seq) do nothing;

-- 3. the same shard, when the ACK comes
delete from mailbox where device = 'rui.0' and pos <= 882;
insert into receipt ...;                                                    -- for Ana, handed out in the same way
```

- **`for update` is the line that people forget.** Two copies of the same message can arrive in the same millisecond on two lines. Without the lock both look into `seen`, both find nothing, and the second is saved only by the primary key of `seen`, as an error that somebody has to handle.
- **Why not one transaction?** Rui's mailbox gets messages from all his conversations, and those lie on many servers. A commit over two servers would hold up both. A list and a step that may be repeated do the same job, and the pattern has a name: [Transactional Outbox](../../../distributed-systems/transaction-protocols/transactional-outbox/README.md).
- **Sizes**, measured with a million rows and indexes that grow row by row: 254 bytes per row in `mailbox`, 125 in `seen`. Freshly packed they're 239 and 108. Random IDs land all over the index and leave holes, so plan with the larger numbers.
- **The key decides the shard.** `conversation`, `member`, `seen` and `post` are cut by conversation, `box` and `mailbox` by device. A group works in the same way, only that the mailboxes get pointers, and the text stays in `post` until every device in `still_to` has said ACK, or for 30 days ([Group Fan-Out](#gr-16)).

<a id="lc-25"></a>
## `LC-25` Half-Open Connections
<!-- Lost Lines | Phones that vanish | Why a write into a dead line succeeds, and who notices first -->
Rui has left by the back door. His phone lost its radio in the tunnel and couldn't say goodbye. For `sp-17` nothing has changed: the line is open, and writing into it works. One side is gone, and the other doesn't know. That's a **half-open connection**.

![A pedestrian tunnel. Under the ceiling a black cable runs from a box into the distance, along the whole tunnel](./figures/leaky-feeder.jpg)
*Figure 19: The black cable under the ceiling is an antenna, a leaky feeder: it lets a little radio out along its whole length. In a tunnel without one, a phone is gone within seconds and sends no goodbye. Photo: Alufers, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Leaky_Feeder_antenna_in_a_pedestrian_tunnel_near_Rondo_Polsadu,_Krak%C3%B3w.jpg). Scaled down.*

What does the server see? This program freezes the receiving app before it reads, and then writes to it:

```text
$ python3 frozen.py
send() returned 12, no error, and the app read 0 bytes
```

`send()` has done its job when the bytes are in the server's *own* operating system. Even a TCP acknowledgment only says that they're in the operating system of the other side. Neither says that Rui's app has them. "TCP is reliable, so it has arrived" is the sentence that loses messages.

| Who notices that Rui is gone | After | Origin |
|---|---:|---|
| TCP keepalive, Linux defaults | 7,200 + 9 × 75 = 7,875 s | **calc** [[8]](#r8) |
| TCP, when data stays unanswered | at least 924.6 s with the default | [[9]](#r9) |
| PING every 240 s + 10 s of patience | 250 s at worst | **calc** |
| **Missing ACK after a DELIVER** | **10 s** | set |

So the app needs its own bell and its own patience. A hasty verdict is cheap: a phone that was only slow is back after 175 ms, and the message is still in its mailbox. A slow verdict costs more, because until then no push is sent. In the run above, `sp-17` gave up at 14:15:35.6. If it had taken its successful write for a delivery, Ana would have seen two ticks 99.4 s before Rui had the text, and in a longer tunnel, for hours.

<a id="lc-26"></a>
## `LC-26` Heartbeat Interval
<!-- Lost Lines |  | How often a phone should say that it's still there, in battery, load and lost lines -->
A quiet line dies in two ways. The phone vanishes, or a box of the mobile carrier forgets the line, because it has a list too and clears out old entries ([NAT](../../../networking/udp-quic/nat-traversal/README.md)). A small PING discovers the first and prevents the second. But each PING wakes the radio of the phone, and an LTE radio stays awake for 11.576 s after the last packet, at about 1.06 W. [[10]](#r10)

![A steeply falling curve: hours per day in which the radio is awake, against the seconds between two PINGs. At 30 seconds it's 9.3 hours, at 240 seconds 1.2 hours. From 300 seconds on, carriers begin to cut the line](./figures/heartbeat.svg)
*Figure 20: Up to 240 s each longer pause saves a lot. After that it saves little, and lines begin to die. Computed by `capacity.py` from [[10]](#r10), carriers from [[11]](#r11).*

By hand for 240 s: 86,400 / 240 = 360 PINGs a day × 11.576 s = 4,167 s = 1.16 h. At 1.06 W that's 1.23 Wh, 8 % of a battery of 15.4 Wh.

| PING every | Of the battery (**calc**) | Dead phone found within | Carriers of 73 that cut the line first [[11]](#r11) | PINGs of 100 M phones |
|---:|---:|---:|---:|---:|
| 30 s | 64 % | 40 s | at most 4 | 3.33 M/s |
| **240 s** | 8 % | 250 s | at most 4 | 416,667/s |
| 540 s | 3.5 % | 550 s | 4 to 11 | 185,185/s |
| 1,800 s | 1.1 % | 1,810 s | 25 | 55,556/s |

- **Decision**: 240 s when the screen is off, 30 s while the chat is on the screen and the radio is awake anyway. The power was measured on early LTE phones without other traffic, so read the percentages as an upper limit.
- **The standard doesn't save you.** RFC 5382 asks such boxes to keep a quiet TCP line for at least 2 hours and 4 minutes. [[12]](#r12) A third of the measured carriers cut it within 30 minutes.
- **The first PING is random.** Discord sends its clients an interval of 45 s in its example, and tells them to wait a random part of it before the first one, so that not all speak at the same moment. A client that gets no answer to its last PING must treat the line as dead, "zombied" in Discord's words, and close it. [[30]](#r30)
- **Load**: with 20 % of the phones in use (set), 20 M / 30 s + 80 M / 240 s = 1.0 M PINGs per second (**calc**), more than the 0.75 M messages that go out at the peak. They end at the gateway and only push back a timer.

<a id="lc-27"></a>
## `LC-27` Session Registry
<!-- Lost Lines |  | A register with 100 million entries that may be wrong, and the four races around it -->
A message for Rui must find the one gateway of 150 that holds his line. Before computers, a telephone exchange had the same problem.

![A long hall in 1907. Dozens of women sit side by side with their backs to the camera, each in front of her part of a wall full of sockets](./figures/operators.jpg)
*Figure 21: The telephone exchange of Salt Lake City in 1907. A caller's line ended in front of one operator, and she had to find the socket of the person who was wanted. If nobody answered, the call was lost: there was a bell, but no pigeonhole. Photo: The Salt Lake Herald, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Telephone_switchboard_6_Oct_1907_Salt_Lake_City.jpg).*

The register maps `rui.0` to `sp-17, connection 71`. 100 M entries of 64 bytes (set) are 6.4 GB, small enough for memory, and 156,463 logins and as many ends change it 313,000 times per second (**calc**). Without it, each message would have to ask all gateways: 749,474 × 150 = 112 M questions per second.

It may be wrong at any time, because the mailbox is the truth. In the slow motion it was wrong for 45 seconds. What needs care are the races:

```mermaid
sequenceDiagram
    autonumber
    participant R as Rui's phone
    participant A as sp-17
    participant G as Register
    participant B as sp-31
    R->>A: HELLO (connection 71)
    A->>G: rui.0 is at sp-17, 71
    Note over R,A: tunnel, 71 is dead,<br/>sp-17 doesn't know
    R->>B: HELLO (connection 72)
    B->>G: rui.0 is at sp-31, 72
    A->>G: 71 is dead: delete rui.0
    Note over G: Rui is connected<br/>and can't be found
```
*Figure 22: Step 5 is a late truth. It must say "delete rui.0 if it's still 71", and then nothing happens.*

| Race | Danger | Defense |
|---|---|---|
| The old gateway notices the death after the new login | it deletes the new entry, and Rui is connected and gets nothing | delete only if the entry still says connection 71 |
| The register says `sp-17`, and Rui leaves before the frame | DELIVER goes into a dead line | the row stays until the ACK |
| 883 arrives while the backlog from 882 on is still going down the line | 883 overtakes, and its ACK "up to 883" deletes 882 unread | one sender per line, strictly by position |
| ACK 882 arrives on 71 and on 72 | a second delete | "delete up to 882" may run any number of times |

**An open line isn't a person at the phone.** And to tell 200 contacts (set) about each login would make 31 M messages per second (**calc**), 42 times the real ones. So only phones that have the chat open ask for it: [Presence](../../../internet-platforms/social-platforms/presence-typing-indicators/README.md).

<a id="st-28"></a>
## `ST-28` Reconnect Storm
<!-- Storms | Everybody at once | Why servers that work at full speed let nobody in, and what a random pause does -->
The lost list of people at home, with 33.3 million people. One dead gateway is a small thing: its 666,667 phones spread over 149 others, 4,474 each. A dead region isn't. 100 gateways are left, each one gets 333,333 calls and can log in 10,000 per second. It looks like 33 seconds of work. But real phones don't wait for 33 seconds. They hang up after 10 s and call again.

![Share of phones that are back over 240 seconds. With a random start all are back after 33 seconds. With random pauses after the first failure the curve stays at 30 percent until about 65 seconds and is complete after 184. Without pauses it stays at 30 percent forever](./figures/storm.svg)
*Figure 23: The gateways are equally fast in all three runs. In the blue one they never rest, and after 10 s all their work is for phones that have hung up. Computed by `storm.py`.*

```text
$ python3 storm.py
phones that are back                 10 s   34 s   60 s  120 s  300 s  all back  longest line  wasted logins
all at once, endless patience         30%   100%   100%   100%   100%      33 s       333,333              0
all at once, hang up after 10 s       30%    30%    30%    30%    30%     never     4,199,990      2,900,000
the same, but random pauses           30%    30%    30%    89%   100%     184 s       333,333        546,182
the same, and a door for 50,000       30%   100%   100%   100%   100%      33 s        50,000              0
random in 30 s from the start         30%   100%   100%   100%   100%      33 s        34,333              0
```

<details><summary>The program, 60 lines, also needed for exercise 4</summary>

```python
# A region dies and its phones call the other gateways, seen from one of them. Run: python3 storm.py
from collections import deque
import random
PHONES, PER_TICK, TICKS = 333_333, 1_000, 10          # 33.3 M phones on 100 gateways, 10,000 logins/s in steps of 0.1 s

def storm(first, patience, again=None, door=None, seconds=300, seed=1):
    """first: phones spread their first call over so many seconds. patience: a phone hangs up after so many seconds.
    again(try): then it waits a random time up to this. door: the gateway refuses if so many are waiting."""
    r = random.Random(seed)
    due = [dict() for _ in range(seconds * TICKS + 1)]                                # tick -> {try: phones}
    def spread(n, t, window, tries):
        slots = max(1, int(window * TICKS)); base, rest = divmod(n, slots)
        extra = set(r.sample(range(slots), rest))
        for i in range(slots):
            k = base + (i in extra)
            if k and t + i < len(due): due[t + i][tries] = due[t + i].get(tries, 0) + k
    spread(PHONES, 0, first, 1)
    line, waiting, back, curve, longest, wasted = deque(), 0, 0, [], 0, 0
    for t in range(seconds * TICKS):
        for call in line:                                                             # who hangs up now?
            if not call[3] and t - call[0] >= patience * TICKS:
                call[3] = True; spread(call[1], t, again(call[2]), call[2] + 1)       # the line can't see it
            elif t - call[0] < patience * TICKS: break
        for tries, n in due[t].items():
            room = n if door is None else min(n, max(0, door - waiting))
            if room: line.append([t, room, tries, False]); waiting += room
            if n > room: spread(n - room, t + 1, again(tries), tries + 1)             # refused at once, costs nothing
        longest = max(longest, waiting); left = PER_TICK
        while left and line:
            call = line[0]; k = min(left, call[1]); left -= k; call[1] -= k; waiting -= k
            if call[3]: wasted += k                                                   # work for somebody who hung up
            else: back += k
            if not call[1]: line.popleft()
        curve.append(back)
    return curve, longest, wasted

double = lambda tries: min(30 * 2 ** (tries - 1), 120)
RUNS = {"all at once, endless patience":    dict(first=0, patience=9999, again=double),
        "all at once, hang up after 10 s":  dict(first=0, patience=10, again=lambda tries: 0),
        "the same, but random pauses":      dict(first=0, patience=10, again=double),
        "the same, and a door for 50,000":  dict(first=0, patience=10, again=double, door=50_000),
        "random in 30 s from the start":    dict(first=30, patience=10, again=double)}
if __name__ == "__main__":
    print(f"{'phones that are back':34}{'10 s':>7}{'34 s':>7}{'60 s':>7}{'120 s':>7}{'300 s':>7}{'all back':>10}  longest line  wasted logins")
    for name, how in RUNS.items():
        curve, longest, wasted = storm(**how)
        print(f"{name:34}" + "".join(f"{curve[s * TICKS - 1] / PHONES:7.0%}" for s in (10, 34, 60, 120, 300))
              + f"{next((f'{t / TICKS:.0f} s' for t, b in enumerate(curve, 1) if b == PHONES), 'never'):>10}{longest:14,}{wasted:15,}")
        if "10 s" in name: assert curve[-1] == 10 * 10_000                            # by hand: 10 s x 10,000/s, then never again
```

</details>

By hand for the second row: in the first 10 s a gateway serves 10 × 10,000 = 100,000 phones, 30 %. Then the other 233,333 hang up and call again. In the line now stand 233,333 dead calls, 23 s of work, and *behind* them the new ones. When their turn comes, they've hung up too. From then on each login is for somebody who's gone. The server is 100 % busy, and nobody gets in. The line grows forever, because nobody leaves it but the server.

- **Real servers sit between the rows.** The model assumes that a gateway can't see that a caller has hung up. Some can, some notice after half of the work. The shape stays the same as long as dead calls cost anything.
- **Patience alone would do it** (first row), but nobody can order it. Users close the app, and carriers cut lines.
- **Spreading the first call saves the most** (last row): 333,333 / 30 s = 11,111/s arrive, a little more than fit, so the line reaches about 33,333 at the end and nobody waits longer than 3.4 s. **Decision**: a random wait of up to 30 s before the first try, then up to 60 s and 120 s, always random ([backoff with jitter](../../../reliability-performance/resilience-patterns/retries-with-backoff-jitter/README.md)).
- **The second lock is a door on the gateway.** It lets 50,000 wait, 5 s of work, and turns the rest away at once. It protects against old apps that don't know the random wait. It has to refuse *before* the encryption starts: a TLS handshake costs about 100 µs of a processor (one ECDSA P-256 signature of 22.5 µs, two X25519 operations of 38.6 µs, OpenSSL 4.1 on one M1 Max core, measured with `openssl speed ecdsap256 ecdhx25519`), and a refused packet almost nothing.
- **A clean crash is worse than a power cut.** When a process dies, its operating system closes all lines, and 667,000 phones know at once. When the power fails, each phone finds out at its next PING, spread over 240 s.
- **Your own deploy is a storm too.** Before a gateway or a session server is stopped, its lines are moved in small groups, and the machine may only be switched off when its count is zero.

<a id="st-29"></a>
## `ST-29` Regional Mailboxes & 100 Times the Load
<!-- Storms |  | What breaks first at a hundredth of this size, and at a hundred times -->
A house with 60 flats needs one Célia. A town needs something else than a hundred Célias who all know each other. The design is right for one size.

| (**calc**) | 1/100 | This design | × 100 |
|---|---|---|---|
| Connections | 1 M | 100 M | 10 B, machines and not people |
| Messages out at the peak | 7,495/s | 749,474/s | 75 M/s |
| Gateways | 1, plus 1 for its death | 150 | 15,000 |
| Register | in the gateway | 6.4 GB | 640 GB, 31 M changes per second |
| **Breaks first** | the deploy that disconnects everybody | a region that goes away | the register, and each server knowing each other |
| **Answer** | two gateways, random reconnect | three regions that can carry the load of two | [cells](../../distributed-styles/cell-based-architecture/README.md): 100 copies of this design |

- **Start on the left.** One PostgreSQL can hold the mailboxes. But the ID from the phone, the number per conversation and the ACK before the delete are needed from the first day, because old apps can't be changed later.
- **Know few others.** If each server keeps a line to each other one, 150 have 11,175 pairs and 15,000 have 112 million (**calc**, n × (n − 1) / 2). A failure that makes all of them talk about all of them at once is the storm *between* the servers.
- **A home in the wrong region costs an ocean, twice.** Two friends in Lisbon whose conversation and mailboxes lie in São Paulo wait 299 ms, and after a move to Frankfurt 99 ms (**calc**). **Decision**: move it after 7 days in another region (set), not at once, or each stopover copies a mailbox. The counters and `seen` move with the rows, or 882 and 4712 are given twice.
- **Each shard has a home and a second home**, mailboxes and conversations alike. It's kept in three zones at home and copied to a second region about a second late (set). Waiting for that copy would cost each message another ocean. When a region dies, its phones log in elsewhere, and its shards are opened from the copy. Their last numbers may be a second old. So the new home counts in a new epoch: 2-4700 comes after 1-4712, and no number has two meanings. What the copy missed, the senders' phones send again. Some of it was in time and now gets a second number, because `seen` has a hole of a second too. The receiving phone drops it by its ID ([Crash Points](#sm-22)).
- **A region that feels sick may take itself out, the last one may not.** If all regions get the same doubt at the same moment, the doubt is probably wrong, and an address that answers slowly is better than none ([Fail Open vs Fail Closed](../../../reliability-performance/resilience-patterns/fail-open-vs-fail-closed/README.md)).

<a id="rc-30"></a>
## `RC-30` WhatsApp Outage, 22 February 2014
<!-- Real Cases | It happened | A router drops a network, and the servers drown in their own messages -->
**What people saw.** On 19 February Facebook announced that it would buy WhatsApp. [[33]](#r33) Three days later the service was down for 210 minutes. [[1]](#r1) Too much load wasn't the reason, says the talk.

**What happened inside.** We know it from Rick Reed, an engineer at WhatsApp, who told it in a talk a few weeks later. [[1]](#r1)

| Step | Event |
|---|---|
| 1 | A router in the data center drops a VLAN, a virtual network inside the cables that connects the servers |
| 2 | All over the cluster, servers lose sight of each other and connect again, at the same time |
| 3 | Together they get into a state that nobody has seen before |
| 4 | Message queues inside the servers grow from zero to 4 million within seconds |
| 5 | The team decides to stop everything and to start it again, for the first time in years. Both take a while |

**The cause** was a module of the language Erlang called `pg2`, with which the servers tell each other who does which job. When members leave and come back, it can get into a state in which it sends n³ messages. The notes don't say what n counts. If it's servers, 10 of them make 1,000 messages, and 100 make a million (**calc**). The router was only the push.

**What was changed.** At the time of the talk, a patch for `pg2` was being rolled out. The number of servers involved isn't in the notes of the talk.

*In Célia's house*: all doorkeepers of a big estate lose sight of each other for a moment, and then each one tells each other one who's on duty, until nobody has a hand free for the notes.

<a id="rc-31"></a>
## `RC-31` Discord Outage, 25 March 2026
<!-- Real Cases |  | A deploy stops one sixth of all sessions, and the storm moves on -->
**What people saw.** From 12:13 to 15:30, Pacific time, most people on Discord couldn't start or join a call. The screen said "Awaiting Endpoint". [[32]](#r32) That's 3 hours and 17 minutes.

**What happened inside.** At Discord each connected device has a **session**, a small process on a server through which everything for this device goes. It's Célia's list and pigeonhole in one. The team wanted fewer and larger machines for the sessions, and changed the numbers in a configuration file.

```mermaid
flowchart TB
    A["Deploy halves the<br/>pods in one of<br/>three zones"] --> B["17 % of all<br/>sessions die"]
    B --> C["Their users<br/>reconnect at once"]
    C --> D["Gateways in this zone<br/>run out of memory"]
    D --> E["All others there<br/>reconnect too"]
    C --> F["Calls end and<br/>start again"]
    E --> F
    F --> G["Voice service: queue<br/>grows faster than<br/>it's emptied"]
```
*Figure 24: Each box did what it was built for. What nobody had tested was all of it in the same minute.*

- **The number fits**: half of the machines in one of three equal zones is 1/2 × 1/3 = 16.7 % (**calc**).
- **Why the sessions died**: a server that's stopped should first hand its sessions to another one. A safety check waited for other work to finish first, and the time that the system allows for a stop ran out before the handover had begun.
- **Why the gateways followed**: there *was* a limit for new sessions per machine. It dated from before a move to another platform. Since then there were more machines, so the same limit per machine let more through in total, and their memory filled up.
- **Why voice stayed down for hours**: each new call needs a connection to a media server, and each new connection had to pass two single processes, one behind the other. In Discord's tests, a queue of about 100,000 waiting messages made each start about 1 ms slower. With a million messages and 100 starts per second, it can't catch up any more. Restarting the whole service filled the queues again.
- **How it came back**: low limits for new calls from 13:43 on, then restarts of single instances, the first good one at 14:03, and at about 14:15 twice as many instances. At 14:26 the voice cluster was healthy. The report counts the outage until 15:30 and doesn't say what the last hour was needed for.

**What was changed.** A deploy that would stop a server with live sessions is now refused until they've been handed over. Of the two processes one was split into several that work side by side, and the other was taken out of the way. The limits were set anew. [[32]](#r32)

*In Célia's house*: half of the doorkeepers in one of three buildings are sent home without handing over their lists. Everybody runs down to give their name, and the crowd pushes over the desk of the one who had nothing to do with it.

<a id="rc-32"></a>
## `RC-32` Meta Outage, 4 October 2021
<!-- Real Cases |  | WhatsApp gone for five and a half hours, first without roads and then without an address -->
**What people saw.** WhatsApp, Instagram and Facebook were gone, all over the world.

**What happened inside.** Neither report names a broken chat server. The data centers lost their lines, to each other and to the internet, and then the address under which people look for them.

| UTC | Event |
|---|---|
| about 15:40 | During routine maintenance, a command takes down all lines of Meta's backbone, the network between its data centers. A tool should have stopped the command and had a bug. [[25]](#r25)[[26]](#r26) |
| 15:50 to 15:58 | Small sites at the edge answer the question "where is whatsapp.com?" (**DNS**, the phone book of the internet). They can't reach the data centers, take themselves for sick, and withdraw their own routes. [[25]](#r25)[[26]](#r26) |
| during | Apps and people ask again and again: public phone books see 30 times more questions. [[26]](#r26) The engineers' own tools need the same network, so people drive to the data centers. [[25]](#r25) |
| 21:20 | `facebook.com` can be found again. [[26]](#r26) Services are switched on step by step, to avoid new crashes from the crowd. [[25]](#r25) |

**The cause** was a good rule that was applied by everybody at once. One sick site that takes itself out helps. All sites that do it together are an outage.

**What came of it.** Meta said that it would look for ways to practice this case in its drills too: it had switched off whole regions on purpose before, but never the backbone. [[25]](#r25) A plan, not a finished change.

- 330 minutes use up the promise of 4.3 minutes per month for 76 months (**calc**).
- **The other side**: Telegram got over 70 million new users in one day, ten times its normal growth, and some in the Americas saw it slower than usual. [[27]](#r27) That's 810 registrations per second on average (**calc**).
- **For our design**: the last region never withdraws its own address. And 100 M phones that try every 60 s make 1.67 M tries per second against a door that's gone. After 10 minutes the random wait may grow to 15 minutes, 450 s on average. That leaves 222,222/s (**calc**), near the normal login rate, for the moment when the door opens.

*In Célia's house*: the pigeonholes are full, and Célia sits at her desk. But the road to the house is closed, and because nobody comes through, somebody takes down the street sign too. All neighbors walk up and down and ask for the way.

# Build your own
A chat server in five steps that never loses a message and never shows one twice. Then you kill it. It needs Python 3.9 or later and nothing else. On a Mac or Linux it's often there already, otherwise it's on python.org.

<a id="by-33"></a>
## `BY-33` Chat Server in Five Steps
<!-- Build Your Own | Start here | From passing on a note to pigeonholes, numbers, order and groups -->
Copy each block into a text file with the name that stands in its first line, and put all of them into one folder. Open a terminal there. `python3 --version` should say 3.9 or more. Start with `python3 step1.py`. Each step imports the one before, so keep the old files. Server and phones run in one program and talk over real network lines on your own computer. A frame is one line of **JSON**, a way to write data as text: `{"type": "ACK", "pos": 1}`.

The toy differs from the design in three places. It has one database, so book and mailbox share one commit and there's no list "to hand out". It leaves out the second tick, so a phone forgets its copy at the first. And each person has one device.

**Step 1: pass it on.** `asyncio` lets one program look after many lines at once. `online` is Célia's list.

```python
# Step 1: pass it on. The server knows who is connected, and has no pigeonholes. Run: python3 step1.py
import asyncio, json

def put(line, **frame):                                     # one frame is one line of JSON
    if not line.is_closing(): line.write(json.dumps(frame).encode() + b"\n")

async def until(true, seconds=10):                          # wait for something that the network will bring
    for _ in range(seconds * 100):
        if true(): return
        await asyncio.sleep(0.01)
    raise TimeoutError("this should have happened by now")

class Server:
    def __init__(self): self.online = {}                    # who is at home: name -> open line
    async def start(self, port=0):
        self.tcp = await asyncio.start_server(self.connection, "127.0.0.1", port)
        return self.tcp.sockets[0].getsockname()[1]
    async def connection(self, reader, line):               # runs once for each connected phone
        me = None
        try:
            async for raw in reader:
                frame = json.loads(raw)
                if frame["type"] == "HELLO": me = frame["me"]; self.online[me] = line
                self.on(me, line, frame)
        except ConnectionError: pass
        if self.online.get(me) is line: del self.online[me]
    def on(self, me, line, frame):
        if frame["type"] != "SEND": return
        to, text = frame["to"], frame["text"]
        if to in self.online: put(self.online[to], type="DELIVER", sender=me, text=text)
        else: print(f"  server: {to} isn't connected, '{text}' is gone")

class Phone:
    def __init__(self, name, port): self.name, self.port, self.screen = name, port, []
    async def connect(self, **more):
        reader, self.line = await asyncio.open_connection("127.0.0.1", self.port)
        put(self.line, type="HELLO", me=self.name, **more)
        self.task = asyncio.create_task(self.listen(reader))
    async def listen(self, reader):
        try:
            async for raw in reader: self.on(json.loads(raw))
        except ConnectionError: pass
    def on(self, frame):
        if frame["type"] == "DELIVER": self.screen.append(frame["text"])
    def send(self, to, text): put(self.line, type="SEND", to=to, text=text)

async def main():
    server = Server(); port = await server.start()
    ana, rui = Phone("ana", port), Phone("rui", port)
    await ana.connect(); await rui.connect(); await until(lambda: len(server.online) == 2)
    ana.send("rui", "Are you there?"); await until(lambda: rui.screen)
    print("Rui's screen:", rui.screen)
    rui.line.close(); await until(lambda: "rui" not in server.online)
    ana.send("rui", "Bring a cake"); await asyncio.sleep(0.2)
    await rui.connect(); await asyncio.sleep(0.2)
    print("Rui is back: ", rui.screen)

if __name__ == "__main__": asyncio.run(main())
```

```text
$ python3 step1.py
Rui's screen: ['Are you there?']
  server: rui isn't connected, 'Bring a cake' is gone
Rui is back:  ['Are you there?']
```

A bell and no pigeonhole. Who's away gets nothing, and Ana isn't told.

**Step 2: pigeonholes.** The database is **SQLite**, which comes with Python and keeps everything in one file. `with self.db:` begins a transaction, and its end is the commit. New are this file, the order "store, commit, tick, ring", the ACK, and a phone that says at each HELLO what it has.

```python
# Step 2: pigeonholes. First on the disk, then the tick, then the bell. Run: python3 step2.py
import asyncio, os, sqlite3, tempfile
import step1
from step1 import put, until

class Server(step1.Server):
    TABLES = """create table if not exists box(device text primary key, last_pos int);
        create table if not exists mailbox(device text, pos int, sender text, text text, primary key(device, pos));"""
    def __init__(self, path):
        super().__init__(); self.rung = {}                  # line -> last position that went down this line
        self.db = sqlite3.connect(path); self.db.executescript(self.TABLES)
    def next_pos(self, device):                             # never max(pos) + 1: the mailbox is often empty
        self.db.execute("insert or ignore into box values(?, 0)", (device,))
        self.db.execute("update box set last_pos = last_pos + 1 where device = ?", (device,))
        return self.db.execute("select last_pos from box where device = ?", (device,)).fetchone()[0]
    def store(self, me, frame):                             # returns what the tick says, and who gets a ring
        self.db.execute("insert into mailbox values(?,?,?,?)",
                        (frame["to"], self.next_pos(frame["to"]), me, frame["text"]))
        return {}, [frame["to"]]
    def waiting(self, device, after):
        for pos, sender, text in self.db.execute("select pos, sender, text from mailbox where device = ?"
                                                 " and pos > ? order by pos", (device, after)):
            yield dict(pos=pos, sender=sender, text=text)
    def ring(self, device):
        line = self.online.get(device)
        if line is None: return                             # not here: the row stays, nothing else to do
        for note in self.waiting(device, self.rung.get(line, 0)):
            put(line, type="DELIVER", **note); self.rung[line] = note["pos"]
    def take_out(self, device, pos):
        with self.db: self.db.execute("delete from mailbox where device = ? and pos <= ?", (device, pos))
    def on(self, me, line, frame):
        if frame["type"] == "SEND":
            with self.db: tick, receivers = self.store(me, frame)       # the end of "with" is the commit
            put(line, type="SENT", **tick)
            for device in receivers: self.ring(device)
        elif frame["type"] == "HELLO": self.take_out(me, frame["have"]); self.ring(me)
        elif frame["type"] == "ACK": self.take_out(me, frame["pos"])

class Phone(step1.Phone):
    def __init__(self, name, port): super().__init__(name, port); self.have, self.ticks = 0, 0
    async def connect(self): await super().connect(have=self.have)
    def show(self, frame): self.screen.append(frame["text"])
    def on(self, frame):
        if frame["type"] == "SENT": self.ticks += 1
        if frame["type"] == "DELIVER":
            self.show(frame); self.have = frame["pos"]      # keep it first ...
            put(self.line, type="ACK", pos=self.have)       # ... then say so

def rows(server): return server.db.execute("select count(*) from mailbox").fetchone()[0]

async def main():
    server = Server(os.path.join(tempfile.mkdtemp(), "chat.db")); port = await server.start()
    ana, rui = Phone("ana", port), Phone("rui", port)
    await ana.connect(); ana.send("rui", "Bring a cake")
    await until(lambda: ana.ticks == 1)
    print("Rui is away.  Ana's ticks:", ana.ticks, "| rows in the mailbox:", rows(server))
    await rui.connect(); await until(lambda: rows(server) == 0)
    print("Rui is back.  His screen:", rui.screen, "| rows in the mailbox:", rows(server))

if __name__ == "__main__": asyncio.run(main())
```

```text
$ python3 step2.py
Rui is away.  Ana's ticks: 1 | rows in the mailbox: 1
Rui is back.  His screen: ['Bring a cake'] | rows in the mailbox: 0
```

The message has waited, and the row is gone as soon as Rui has it.

**Step 3: the number on the note.** The server swallows its first tick, and Ana sends again. New are the ID, the table `seen` and the outbox.

```python
# Step 3: the number on the note. A tick gets lost, and Ana sends again. Run: python3 step3.py   or   step3.py forgetful
import asyncio, os, sys, tempfile, uuid
import step2
from step1 import put, until

class Server(step2.Server):
    TABLES = step2.Server.TABLES + "create table if not exists seen(sender text, id text, primary key(sender, id));"
    remember, lose_ticks = True, 0                          # lose_ticks: so many ticks never reach the phone
    def store(self, me, frame):
        tick = dict(id=frame["id"])
        if self.db.execute("select 1 from seen where sender = ? and id = ?", (me, frame["id"])).fetchone():
            return tick, []                                 # I know this one: nod again, ring nobody
        if self.remember: self.db.execute("insert into seen values(?,?)", (me, frame["id"]))
        return tick, super().store(me, frame)[1]
    def on(self, me, line, frame):
        if frame["type"] == "SEND" and self.lose_ticks:
            self.lose_ticks -= 1
            with self.db: _, receivers = self.store(me, frame)
            for device in receivers: self.ring(device)
        else: super().on(me, line, frame)

class Phone(step2.Phone):
    def __init__(self, name, port): super().__init__(name, port); self.outbox = {}
    def send(self, to, text, **more):
        note = dict(id=str(uuid.uuid4()), to=to, text=text, **more)     # the ID is made once, before the first try
        self.outbox[note["id"]] = note; put(self.line, type="SEND", **note)
    def send_again(self):
        for note in self.outbox.values(): put(self.line, type="SEND", **note)
    def on(self, frame):
        super().on(frame)
        if frame["type"] == "SENT": self.outbox.pop(frame["id"], None)

async def main():
    server = Server(os.path.join(tempfile.mkdtemp(), "chat.db")); port = await server.start()
    server.remember, server.lose_ticks = "forgetful" not in sys.argv, 1
    ana, rui = Phone("ana", port), Phone("rui", port)
    await ana.connect(); await rui.connect()
    ana.send("rui", "Bring a cake"); await until(lambda: rui.screen and step2.rows(server) == 0)
    print("first try:   Rui has", rui.screen, "| Ana's ticks:", ana.ticks)
    ana.send_again(); await until(lambda: ana.ticks == 1); await asyncio.sleep(0.2)
    print("second try:  Rui has", rui.screen, "| Ana's ticks:", ana.ticks)

if __name__ == "__main__": asyncio.run(main())
```

```text
$ python3 step3.py
first try:   Rui has ['Bring a cake'] | Ana's ticks: 0
second try:  Rui has ['Bring a cake'] | Ana's ticks: 1
```

```text
$ python3 step3.py forgetful
first try:   Rui has ['Bring a cake'] | Ana's ticks: 0
second try:  Rui has ['Bring a cake', 'Bring a cake'] | Ana's ticks: 1
```

With `forgetful` the server doesn't write into its book, and there are the two cakes. Notice that `seen` and the mailbox are filled in the same transaction. If a crash could come between them, the book would know a note that lies nowhere.

**Step 4: the counter.** Each conversation has its own number, and the tick brings it to Ana's phone too.

```python
# Step 4: one counter per conversation. Two people type at once, and one clock is wrong. Run: python3 step4.py
import asyncio, os, tempfile
import step3
from step1 import until

class Server(step3.Server):
    TABLES = """create table if not exists box(device text primary key, last_pos int);
        create table if not exists seen(sender text, id text, seq int, primary key(sender, id));
        create table if not exists conversation(name text primary key, last_seq int);
        create table if not exists mailbox(device text, pos int, conv text, seq int, sender text, clock text, text text,
                                           primary key(device, pos));"""
    def receivers(self, me, frame): return [frame["to"]]
    def conv(self, me, frame): return "+".join(sorted([me, frame["to"]]))
    def store(self, me, frame):
        old = self.db.execute("select seq from seen where sender = ? and id = ?", (me, frame["id"])).fetchone()
        if old: return dict(id=frame["id"], seq=old[0]), []            # the old number, not a new one
        conv = self.conv(me, frame)
        self.db.execute("insert or ignore into conversation values(?, 0)", (conv,))
        self.db.execute("update conversation set last_seq = last_seq + 1 where name = ?", (conv,))
        seq = self.db.execute("select last_seq from conversation where name = ?", (conv,)).fetchone()[0]
        self.db.execute("insert into seen values(?,?,?)", (me, frame["id"], seq))
        self.keep(me, frame, conv, seq)
        return dict(id=frame["id"], seq=seq), self.receivers(me, frame)
    def keep(self, me, frame, conv, seq):
        for d in self.receivers(me, frame):
            self.db.execute("insert into mailbox values(?,?,?,?,?,?,?)",
                            (d, self.next_pos(d), conv, seq, me, frame["clock"], frame["text"]))
    def waiting(self, device, after):
        for row in self.db.execute("select pos, conv, seq, sender, clock, text from mailbox where device = ? and pos > ?"
                                   " order by pos", (device, after)):
            yield dict(zip(("pos", "conv", "seq", "sender", "clock", "text"), row))

class Phone(step3.Phone):
    def show(self, frame): self.screen.append((frame["seq"], frame["clock"], frame["sender"], frame["text"]))
    def on(self, frame):
        if frame["type"] == "SENT" and frame["id"] in self.outbox:     # my own text gets its number with the tick
            self.show(dict(self.outbox[frame["id"]], seq=frame["seq"], sender=self.name))
        super().on(frame)

async def main():
    server = Server(os.path.join(tempfile.mkdtemp(), "chat.db")); port = await server.start()
    ana, rui = Phone("ana", port), Phone("rui", port)
    await ana.connect(); ana.send("rui", "Bring a cake", clock="14:15:23"); await until(lambda: ana.ticks == 1)
    await rui.connect(); rui.send("ana", "Where are you?", clock="14:12:10")      # typed before, on a slow clock
    await until(lambda: len(ana.screen) == len(rui.screen) == 2)
    for name, column in (("clock", 1), ("number", 0)):
        print(f"sorted by {name}:")
        for m in sorted(ana.screen, key=lambda m: m[column]): print(f"   {m[0]}  {m[1]}  {m[2]}: {m[3]}")
    print("both screens equal:", sorted(ana.screen) == sorted(rui.screen))

if __name__ == "__main__": asyncio.run(main())
```

```text
$ python3 step4.py
sorted by clock:
   2  14:12:10  rui: Where are you?
   1  14:15:23  ana: Bring a cake
sorted by number:
   1  14:15:23  ana: Bring a cake
   2  14:12:10  rui: Where are you?
both screens equal: True
```

**Step 5: a note for the whole floor.** The text goes into the table `post` once, and each mailbox gets a pointer.

```python
# Step 5: a note for the whole floor. The text lies there once, each mailbox gets a pointer. Run: python3 step5.py
import asyncio, os, tempfile
import step4
from step1 import until

class Server(step4.Server):
    TABLES = """create table if not exists box(device text primary key, last_pos int);
        create table if not exists seen(sender text, id text, seq int, primary key(sender, id));
        create table if not exists conversation(name text primary key, last_seq int);
        create table if not exists member(conv text, device text, primary key(conv, device));
        create table if not exists post(conv text, seq int, sender text, clock text, text text, primary key(conv, seq));
        create table if not exists mailbox(device text, pos int, conv text, seq int, primary key(device, pos));"""
    def conv(self, me, frame): return frame["to"]                      # Ana writes to the group, not to people
    def receivers(self, me, frame):
        return [d for d, in self.db.execute("select device from member where conv = ? and device != ?", (frame["to"], me))]
    def keep(self, me, frame, conv, seq):
        self.db.execute("insert into post values(?,?,?,?,?)", (conv, seq, me, frame["clock"], frame["text"]))
        for d in self.receivers(me, frame):
            self.db.execute("insert into mailbox values(?,?,?,?)", (d, self.next_pos(d), conv, seq))
    def waiting(self, device, after):
        for row in self.db.execute("select pos, m.conv, m.seq, sender, clock, text from mailbox m join post p"
                                   " on m.conv = p.conv and m.seq = p.seq where device = ? and pos > ? order by pos",
                                   (device, after)):
            yield dict(zip(("pos", "conv", "seq", "sender", "clock", "text"), row))

async def main():
    server = Server(os.path.join(tempfile.mkdtemp(), "chat.db")); port = await server.start()
    count = lambda table: server.db.execute(f"select count(*) from {table}").fetchone()[0]
    names = ["ana", "rui"] + [f"flat{i}" for i in range(1, 19)]
    with server.db: server.db.executemany("insert into member values('floor', ?)", [(n,) for n in names])
    phones = {n: step4.Phone(n, port) for n in names}
    def report(): print("texts stored:", count("post"), "| pointers that wait:", count("mailbox"),
                        "| screens that show it:", sum(len(p.screen) for p in phones.values()))
    for n in names[:12]: await phones[n].connect()                     # 12 of the 20 are connected
    await until(lambda: len(server.online) == 12)
    phones["ana"].send("floor", "Party on Saturday", clock="18:00")
    await until(lambda: phones["ana"].ticks and count("mailbox") == 8); report()
    for n in names[12:]: await phones[n].connect()
    await until(lambda: count("mailbox") == 0); report()

if __name__ == "__main__": asyncio.run(main())
```

```text
$ python3 step5.py
texts stored: 1 | pointers that wait: 8 | screens that show it: 12
texts stored: 1 | pointers that wait: 0 | screens that show it: 20
```

20 members, 12 connected: 11 receivers and Ana herself see it at once, 8 pointers wait. When the others come, they find theirs.

<a id="by-34"></a>
## `BY-34` Break It
<!-- Build Your Own |  | Kill the server at four moments, and make two mistakes that really lose the message -->
Now the server is a program of its own, and it kills itself with SIGKILL, the signal that leaves no time for a last word. Then it's started again on the same file, and the phones do what they always do: HELLO, and send again what has no tick.

```python
# Break it: the server is killed at the worst moments, then started again on the same file. Run: python3 crash.py
import asyncio, os, signal, subprocess, sys, tempfile
import step3
from step1 import put, until

def die(): os.kill(os.getpid(), signal.SIGKILL)             # no clean end, no last words

class Fragile(step3.Server):
    where = "never"
    def on(self, me, line, frame):
        if frame["type"] == "SEND" and self.where != "never":
            if self.where == "a tick before the commit": put(line, type="SENT", id=frame["id"]); die()
            tick, receivers = self.store(me, frame)
            if self.where == "before the commit": die()
            self.db.commit()
            if self.where == "after the commit": die()
            put(line, type="SENT", **tick)
            for device in receivers: self.ring(device)
        elif frame["type"] == "ACK" and self.where == "when the ACK arrives": die()
        else: super().on(me, line, frame)

class Hasty(step3.Phone):                                   # says "I have it" first, and then its battery dies
    def on(self, frame):
        if frame["type"] == "DELIVER": self.have = frame["pos"]; put(self.line, type="ACK", pos=self.have)
        else: super().on(frame)

def start(path, where):
    p = subprocess.Popen([sys.executable, __file__, "serve", path, where], stdout=subprocess.PIPE, text=True)
    return p, int(p.stdout.readline())

async def serve(path, where):
    server = Fragile(path); server.where = where
    print(await server.start(), flush=True); await asyncio.Event().wait()

async def evening(where, rui_type=step3.Phone):
    path = os.path.join(tempfile.mkdtemp(), "chat.db")
    p, port = start(path, where)
    ana, rui = step3.Phone("ana", port), rui_type("rui", port)
    await rui.connect(); await ana.connect(); ana.send("rui", "Bring a cake")
    if where != "never":
        await until(lambda: p.poll() is not None and ana.task.done() and rui.task.done())     # the server is dead
        p.stdout.close(); p, port = start(path, "never"); ana.port = rui.port = port
        await rui.connect(); await ana.connect(); ana.send_again()
    await until(lambda: ana.ticks); await asyncio.sleep(0.3)
    ana.task.cancel(); rui.task.cancel(); p.kill(); p.wait(); p.stdout.close()
    return ana.ticks, len(rui.screen)

async def main():
    def report(name, ticks, times): print(f"{name:32}{'yes' if ticks else 'no':>12}{times:>13} x")
    print(f"{'the server dies ...':32}{'Ana: a tick':>12}{'Rui reads it':>15}")
    for where in ("never", "before the commit", "after the commit", "when the ACK arrives"):
        report(where, *await evening(where))
    print("two mistakes:")
    report("a tick before the commit", *await evening("a tick before the commit"))
    report("ACK before it's stored", *await evening("never", Hasty))

if __name__ == "__main__": asyncio.run(serve(*sys.argv[2:]) if "serve" in sys.argv else main())
```

```text
$ python3 crash.py
the server dies ...              Ana: a tick   Rui reads it
never                                    yes            1 x
before the commit                        yes            1 x
after the commit                         yes            1 x
when the ACK arrives                     yes            1 x
two mistakes:
a tick before the commit                 yes            0 x
ACK before it's stored                   yes            0 x
```

The second, third and fourth row are the same crashes as in [Crash Points](#sm-22), and none of them needed any repair code. The phones say what they have, and that's enough.

The last two rows are the two mistakes, and both look harmless in the code: two lines have changed places. With the tick before the commit, Ana sees "I have it" for a message that exists nowhere, and her phone has deleted it from the outbox. With the ACK before storing, the server deletes the last copy. In both cases there's no error message anywhere.

A killed process isn't a power cut. After a power cut, a commit only counts if the disk has really written it: [Write-Ahead Log](../../../data-storage/engine-internals/write-ahead-log/README.md).

<a id="by-35"></a>
## `BY-35` Exercises
<!-- Build Your Own |  | A smaller app, a tablet, a late goodbye, and a region with too few gateways -->
The four answers together, one below the other, are the file `answers.py`. Save it next to the steps, and for exercise 4 also `storm.py`, which stands in [Reconnect Storm](#st-28).

**1. A smaller app (easy).** An app has 5 million users per day and otherwise the values of this page. How many phones are connected at the peak, how much memory do they need, and how many gateways do you buy?

<details><summary>Answer</summary>

```python
# The answers to the exercises. Run: python3 answers.py 1   (2, 3, 4)
import asyncio, os, sys, tempfile
sys.path.insert(1, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import step1, step2, step3
from step1 import put, until

def one():                                                  # an app with 5 M daily users
    share = 5 / 500
    phones, out = 100e6 * share, 749_474 * share
    print(f"{phones:,.0f} connections = {phones * 31.6e3 / 1e9:.1f} GB, {out:,.0f} messages/s out, {156_463 * share:,.0f} logins/s")
    print(f"one of two gateways dies: {phones / 2:,.0f} phones at 10,000 logins/s = {phones / 2 / 10_000:.0f} s")

```

```text
$ python3 answers.py 1
1,000,000 connections = 31.6 GB, 7,495 messages/s out, 1,565 logins/s
one of two gateways dies: 500,000 phones at 10,000 logins/s = 50 s
```

One gateway would be enough for all of it, 31.6 GB of its 128 GiB. You buy two, because one of them will die or get an update. Then half a million phones call the other one, and with a random wait of up to 60 s they're all back within a minute.

</details>

**2. Rui's tablet (medium).** Rui has a phone and a tablet. The tablet is on, and the phone is switched off until the evening. Show with the server of step 3 that the phone never gets the message if both share one mailbox. Then repair it.

<details><summary>Answer</summary>

```python
class ForDevices(step3.Server):                             # a note for Rui goes into the box of each of his devices
    def store(self, me, frame):
        tick, new = super().store(me, dict(frame, to="rui.0"))
        if new: self.db.execute("insert into mailbox values(?,?,?,?)", ("rui.1", self.next_pos("rui.1"), me, frame["text"]))
        return tick, ["rui.0", "rui.1"] if new else []

async def two():                                            # Rui's tablet is on, his phone is off until later
    for name, kind, devices in (("a mailbox per person", step3.Server, ("rui", "rui")), ("a mailbox per device", ForDevices, ("rui.0", "rui.1"))):
        server = kind(os.path.join(tempfile.mkdtemp(), "chat.db")); port = await server.start()
        ana, phone, tablet = step3.Phone("ana", port), step3.Phone(devices[0], port), step3.Phone(devices[1], port)
        await ana.connect(); await tablet.connect(); ana.send("rui", "Bring a cake")
        await until(lambda: tablet.screen); tablet.line.close(); await until(lambda: len(server.online) == 1)
        await phone.connect(); await asyncio.sleep(0.2)
        print(f"{name}: tablet {tablet.screen}, phone {phone.screen}")

```

```text
$ python3 answers.py 2
a mailbox per person: tablet ['Bring a cake'], phone []
a mailbox per device: tablet ['Bring a cake'], phone ['Bring a cake']
```

With one mailbox per person, the tablet says ACK, the row is deleted, and the phone finds an empty pigeonhole. The repair writes one row for each device, in the same transaction, and each device deletes only its own.

</details>

**3. A late goodbye (medium).** Rui's phone opens a new line, and only then the server notices that the old one is dead. Write a server that simply deletes the name from its list when a line ends. What happens to the next message? Which line in `step1.py` prevents it?

<details><summary>Answer</summary>

```python
class Careless(step3.Server):                               # an old line ends, and the name goes, whoever has it now
    async def connection(self, reader, line):
        await super().connection(reader, line)
        if not self.keep_name: self.online.pop("rui", None)
    keep_name = False

async def three():                                          # connection 71 dies after connection 72 has begun
    for name, careful in (("delete the name", False), ("delete only if it's still my line", True)):
        server = Careless(os.path.join(tempfile.mkdtemp(), "chat.db")); server.keep_name = careful; port = await server.start()
        ana, rui = step3.Phone("ana", port), step3.Phone("rui", port)
        await ana.connect(); await rui.connect(); await until(lambda: len(server.online) == 2); old = rui.line
        new = server.online["rui"]; await rui.connect(); await until(lambda: server.online["rui"] is not new)
        old.close(); await asyncio.sleep(0.2)
        ana.send("rui", "Bring a cake"); await until(lambda: ana.ticks); await asyncio.sleep(0.2)
        print(f"{name}: register says {sorted(server.online)}, Rui's screen {rui.screen}, rows that wait {step2.rows(server)}")

```

```text
$ python3 answers.py 3
delete the name: register says ['ana'], Rui's screen [], rows that wait 1
delete only if it's still my line: register says ['ana', 'rui'], Rui's screen ['Bring a cake'], rows that wait 0
```

The careless server deletes the entry of the *new* line. Rui is connected, and nobody rings. The message isn't lost, it waits until his next HELLO, but that may take hours. In `step1.py` it's the line `if self.online.get(me) is line: del self.online[me]`: delete only if it's still my line.

</details>

**4. Too few gateways (hard).** Somebody wants to save $66,300 a month and run the service with 44 gateways. Then a region dies. Over how many seconds must the phones spread their first call? What happens if the apps still have the old 30 s built in?

<details><summary>Answer</summary>

```python
def four():                                                 # 44 gateways instead of 150, and a region dies
    import storm
    storm.PHONES = int(100e6 / 3 / (44 * 2 / 3))
    print(f"{storm.PHONES:,} phones per gateway / 10,000 a second = {storm.PHONES / 10_000:.0f} s at best")
    for window in (30, 120):
        curve, longest, wasted = storm.storm(first=window, patience=10, again=storm.double, seconds=900)
        done = next((f"all after {t / 10:.0f} s" for t, b in enumerate(curve, 1) if b == storm.PHONES), "not all after 900 s")
        print(f"random in {window:3} s: {curve[1199] / storm.PHONES:.0%} back after 120 s, {done}, {wasted:,} logins wasted")

if __name__ == "__main__":
    job = (one, two, three, four)[int(sys.argv[1]) - 1]()
    if job: asyncio.run(job)
```

```text
$ python3 answers.py 4
1,136,363 phones per gateway / 10,000 a second = 114 s at best
random in  30 s: 12% back after 120 s, not all after 900 s, 8,865,000 logins wasted
random in 120 s: 100% back after 120 s, all after 120 s, 0 logins wasted
```

Each gateway that's left gets 1.14 M phones, so 114 s is the least, and 120 s works without a single wasted login. With 30 s, the calls come in four times as fast as they can be served, and the line is soon longer than 10 s. The later pauses of up to 120 s aren't long enough either, because they were made for a smaller crowd. The window belongs to the number of phones per gateway. So the server should be able to tell it to the app, and it shouldn't be built in.

</details>

The other programs of this page print the numbers of Level 2 and 3: `capacity.py`, `tunnel.py`, `frame.py`, `retries.py`, `frozen.py`, `storm.py`, and `tables.sql` for PostgreSQL.

# Reference
The wrong sentences, the sums and the words of this page, and where its numbers come from.

<a id="rf-36"></a>
## `RF-36` What People Get Wrong
<!-- Reference | Look it up | Nine sentences that sound right, and what's true instead -->
| People say | True is |
|---|---|
| "20 billion messages a day need a huge database" | what waits is about 500 GB. Rate × waiting time, and not rate × years |
| "One server can hold 65,535 connections" | that's the number of ports. WhatsApp showed 2.28 million on one server |
| "TCP is reliable, so it has arrived" | TCP confirms that an operating system has it. Only the app can confirm that the app has it |
| "Our queue delivers exactly once" | over a line that fails there's *at least once* plus an ID and a memory |
| "We check for duplicates in the mailbox" | the mailbox is empty after a second. The memory must outlive the message |
| "We sort by time" | phones have wrong clocks. A counter per conversation puts them in order |
| "The push brings the message" | it knocks. Apple keeps one per app for a phone that's off |
| "Two ticks mean that it was read" | they mean that the phone has it. Blue means that it was on the screen |
| "33 million logins at 1 million per second take 33 seconds" | only if they're spread. All at once with 10 s of patience, 70 % never get in |

<a id="rf-37"></a>
## `RF-37` Formulas
<!-- Reference |  | Eight sums for the back of an envelope, with the numbers of this page -->
| What | Formula | Here |
|---|---|---|
| Logins per second | connections / mean life of a connection | 100 M / 639 s = 156,463/s |
| Memory per gateway | connections × 31.6 kB | 0.67 M = 21 GB |
| Time until all are back | phones that lost their line / (gateways left × logins per second) | 33.3 M / (100 × 10,000) = 33 s |
| Smallest window for the first call | the same | at least 33 s, or a door |
| Stored mail | deliveries per day × share × waiting days × bytes per row | 1.96 B × 254 = 497 GB |
| Memory for IDs | messages per day × days × bytes per row | 20 B × 1 × 125 = 2.5 TB |
| Load of the heartbeats | connections / interval | 100 M / 240 s = 416,667/s |
| Group size that hurts | peak of the service / (members − 1) | 749,474 / 1,023 = 733 messages/s |

<a id="rf-38"></a>
## `RF-38` Glossary
<!-- Reference |  | The words of this page with their picture from the house -->
| Term | Meaning | Picture |
|---|---|---|
| **ACK** | "I have it, and it's stored" | "I have it" at the counter |
| **Cumulative ACK** | "I have everything up to 882" | "What's your last slip?" "Number 3" |
| **Fan-out** | one message becomes many deliveries | a slip into each pigeonhole of the floor |
| **Gateway** | server that holds the lines of phones | the doorkeeper, not the wall |
| **Half-open connection** | one side is gone, the other doesn't know | ringing at an empty flat |
| **Heartbeat, PING** | "I'm still here" | calling down once an hour |
| **Jitter** | random part of a waiting time | a time for each neighbor, drawn by lot |
| **Mailbox** | rows that wait for one device | the pigeonhole |
| **Message ID** | random number, made before the first try | the 7 on the note |
| **Outbox** | what the phone keeps until it has a tick | Ana's copy of the note |
| **Register** | which device is at which gateway | the list "at home" |
| **Sender key** | one key per sender and group | one key, cut again for each neighbor |
| **Sequence number** | place of a message in its conversation | the running number on the notice board of the floor |
| **Shard** | one part of a large database | one wall of pigeonholes of many |

<a id="rf-39"></a>
## `RF-39` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | "How WhatsApp Grew to Nearly 500 Million Users, 11,000 cores, and 70 Million Messages a Second", *High Scalability*, 31 March 2014. Notes of Rick Reed's talk "That's 'Billion' with a 'B'", Erlang Factory 2014 [link](https://highscalability.com/how-whatsapp-grew-to-nearly-500-million-users-11000-cores-an/) | `read` |
| <a id="r2"></a>2 | WhatsApp, "Communities Now Available!", 2022 [link](https://blog.whatsapp.com/communities-now-available) | `read` |
| <a id="r3"></a>3 | Vantage, "r7g.4xlarge pricing and specs", opened December 2026 [link](https://instances.vantage.sh/aws/ec2/r7g.4xlarge) | `read` |
| <a id="r4"></a>4 | WhatsApp, "1 million is so 2011", January 2012 [link](https://blog.whatsapp.com/1-million-is-so-2011) | `read` |
| <a id="r5"></a>5 | Fette, Melnikov, "The WebSocket Protocol", RFC 6455, 2011 (sections 4.1 and 5.2: the client waits for the handshake, frame header sizes) [link](https://www.rfc-editor.org/rfc/rfc6455.txt) | `read` |
| <a id="r6"></a>6 | Rescorla, "The Transport Layer Security (TLS) Protocol Version 1.3", RFC 8446, 2018 (section 5.2, fields of a record) [link](https://www.rfc-editor.org/rfc/rfc8446.txt) | `read` |
| <a id="r7"></a>7 | Signal, "The Double Ratchet Algorithm" (message header with ratchet key and two counters, section 8.6: a checksum of at least 64 bits) [link](https://signal.org/docs/specifications/doubleratchet/) | `read` |
| <a id="r8"></a>8 | Linux manual, `tcp(7)`: keepalive time, probes and interval [link](https://man7.org/linux/man-pages/man7/tcp.7.html) | `read` |
| <a id="r9"></a>9 | Linux kernel documentation, "IP Sysctl": `tcp_retries2` [link](https://docs.kernel.org/networking/ip-sysctl.html) | `read` |
| <a id="r10"></a>10 | Junxian Huang, dissertation, University of Michigan, 2013: LTE tail of 11.576 s at 1,060 mW [link](https://web.eecs.umich.edu/~zmao/Papers/Thesis/JunxianHuangThesis2013.pdf) | `read` |
| <a id="r11"></a>11 | Wang, Qian, Xu, Mao, Zhang, "An Untold Story of Middleboxes in Cellular Networks", SIGCOMM 2011, table 5 [link](https://web.eecs.umich.edu/~zmao/Papers/netpiculet.pdf) | `read` |
| <a id="r12"></a>12 | Guha et al., "NAT Behavioral Requirements for TCP", RFC 5382, 2008, REQ-5 [link](https://www.rfc-editor.org/rfc/rfc5382.txt) | `read` |
| <a id="r13"></a>13 | Apple, "Generating a remote notification" [link](https://developer.apple.com/tutorials/data/documentation/usernotifications/generating-a-remote-notification.json) | `read` |
| <a id="r14"></a>14 | Google, "Firebase Cloud Messaging message types" [link](https://firebase.google.com/docs/cloud-messaging/customize-messages/set-message-type) | `read` |
| <a id="r15"></a>15 | Apple, "Sending notification requests to APNs" [link](https://developer.apple.com/tutorials/data/documentation/usernotifications/sending-notification-requests-to-apns.json) | `read` |
| <a id="r16"></a>16 | Google, "Non-collapsible and collapsible messages" [link](https://firebase.google.com/docs/cloud-messaging/customize-messages/collapsible-message-types) | `read` |
| <a id="r17"></a>17 | Google, "Set the lifespan of a message" [link](https://firebase.google.com/docs/cloud-messaging/customize-messages/setting-message-lifespan) | `read` |
| <a id="r18"></a>18 | Google, "Set the priority of a message" [link](https://firebase.google.com/docs/cloud-messaging/customize-messages/setting-message-priority) | `read` |
| <a id="r19"></a>19 | Apple, "Pushing background updates to your App" [link](https://developer.apple.com/tutorials/data/documentation/usernotifications/pushing-background-updates-to-your-app.json) | `read` |
| <a id="r20"></a>20 | WhatsApp, "Privacy Policy", section on undelivered messages [link](https://www.whatsapp.com/legal/privacy-policy) | `read` |
| <a id="r21"></a>21 | Discord, "How Discord Scaled Elixir to 5,000,000 Concurrent Users", 2017 [link](https://discord.com/blog/how-discord-scaled-elixir-to-5-000-000-concurrent-users) | `read` |
| <a id="r22"></a>22 | Meta, "How WhatsApp enables multi-device capability", 14 July 2021 [link](https://engineering.fb.com/2021/07/14/security/whatsapp-multi-device/) | `read` |
| <a id="r23"></a>23 | WhatsApp, "Encryption Overview", version 10, 30 October 2026 [link](https://www.whatsapp.com/security/WhatsApp-Security-Whitepaper.pdf) | `read` |
| <a id="r24"></a>24 | Slack, "Real-time Messaging", 2023 [link](https://slack.engineering/real-time-messaging/) | `read` |
| <a id="r25"></a>25 | Meta, "More details about the October 4 outage", 5 October 2021 [link](https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/) | `read` |
| <a id="r26"></a>26 | Cloudflare, "Understanding How Facebook Disappeared from the Internet", October 2021 [link](https://blog.cloudflare.com/october-2021-facebook-outage/) | `read` |
| <a id="r27"></a>27 | Pavel Durov, Telegram channel, message 170, October 2021 [link](https://t.me/s/durov/170) | `read` |
| <a id="r28"></a>28 | Facebook, "Building Mobile-First Infrastructure for Messenger", 9 October 2014 [link](https://engineering.fb.com/2014/10/09/production-engineering/building-mobile-first-infrastructure-for-messenger/) | `read` |
| <a id="r29"></a>29 | Discord, "How Discord Stores Trillions of Messages", 2023 [link](https://discord.com/blog/how-discord-stores-trillions-of-messages) | `read` |
| <a id="r30"></a>30 | Discord, developer documentation, "Gateway": heartbeat, resume, zombied connections, read in December 2026 [link](https://docs.discord.com/developers/events/gateway.md) | `read` |
| <a id="r31"></a>31 | Apple, "Handling notification responses from APNs" [link](https://developer.apple.com/tutorials/data/documentation/usernotifications/handling-notification-responses-from-apns.json) | `read` |
| <a id="r32"></a>32 | Discord, "You've Got (Too Much) Mail: Behind the Scenes of the 3/25/26 Voice Outage", 2026 [link](https://discord.com/blog/behind-the-scenes-of-the-3-25-26-voice-outage) | `read` |
| <a id="r33"></a>33 | Facebook, "Facebook to Acquire WhatsApp", 19 February 2014 [link](https://about.fb.com/news/2014/02/facebook-to-acquire-whatsapp/) | `read` |
