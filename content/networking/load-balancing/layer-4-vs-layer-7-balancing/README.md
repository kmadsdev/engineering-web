<!-- NW-11.59 | deep | L -->
# Layer 4 vs Layer 7 Balancing
`NW-11.59` [Networking](../../README.md) › Traffic Delivery › Load Balancing · about 82 minutes

A busy website runs on many servers, and somebody has to send each visitor to one of them. That can be done by looking at the outside only, which is fast, or by opening and reading what the visitor wants, which allows a better choice and costs more. After this page you can say what each kind sees, follow one request through both, compute what they cost, explain why open connections break when a machine leaves, and choose.

**Needs**: [Three-Way Handshake](../../tcp/three-way-handshake/README.md), [Private Addresses & NAT](../../ip-addressing/private-addresses-nat/README.md), [Forward vs Reverse Proxy](../../proxies-cdns/forward-vs-reverse-proxy/README.md). **Leads to**: [Balancing Algorithms](../balancing-algorithms/README.md), [Load Balancer Health Checks](../load-balancer-health-checks/README.md), [Sticky Sessions](../sticky-sessions/README.md), [Proxy Servers (NGINX, Envoy, HAProxy)](../../proxies-cdns/proxy-servers/README.md), [Kernel Bypass (DPDK, XDP)](../../high-performance-servers/kernel-bypass/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">One Guide per Bus</a></td><td>Why three guides are bored while the fourth works until three</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">A Question for Every Child</a></td><td>Why reading everything at the gate blocks the road, and how two jobs solve it</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">The Courtyard That Closes</a></td><td>Why closing one courtyard can disturb the schools in the other three</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Load Balancer</a></td><td>The same two jobs in front of every large website</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 21 minutes</td></tr>
    <!-- Two Kinds -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Two Kinds</h3>
    <h8>What each one sees and does</h8></td>
    <td nowrap><code>BL-05</code></td><td><a href="#bl-05">Packet vs Request Visibility</a></td><td>Which bytes a node reads, and which only a proxy can</td></tr>
    <tr><td nowrap><code>BL-06</code></td><td><a href="#bl-06">Forwarding vs Termination</a></td><td>One TCP connection against two, and what the second one is good for</td></tr>
    <tr><td nowrap><code>BL-07</code></td><td><a href="#bl-07">Per-Connection vs Per-Request Balancing</a></td><td>Why fifty connections for everybody can still mean four times the load for one</td></tr>
    <!-- Passing On -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Passing On</h3>
    <h8>How packets and requests reach the next machine</h8></td>
    <td nowrap><code>PF-08</code></td><td><a href="#pf-08">Forwarding Modes</a></td><td>Three ways to pass on a packet, and what each demands from the network</td></tr>
    <tr><td nowrap><code>PF-09</code></td><td><a href="#pf-09">Client Address Preservation</a></td><td>How the backend learns who asked, although somebody else calls it</td></tr>
    <!-- Reading Requests -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reading Requests</h3>
    <h8>What only layer 7 can do</h8></td>
    <td nowrap><code>RH-10</code></td><td><a href="#rh-10">Host & Path Routing</a></td><td>One address for many services, and a rule file that ran nowhere yet</td></tr>
    <tr><td nowrap><code>RH-11</code></td><td><a href="#rh-11">TLS Termination Point</a></td><td>Who holds the key decides who can read, and four places to put it</td></tr>
    <tr><td nowrap><code>RH-12</code></td><td><a href="#rh-12">Connection Pools & Buffering</a></td><td>How a million connections outside become a few hundred inside</td></tr>
    <!-- In Operation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>In Operation</h3>
    <h8>Every week, not only in emergencies</h8></td>
    <td nowrap><code>OP-13</code></td><td><a href="#op-13">Connection Draining</a></td><td>The four steps in which a machine leaves without anybody noticing</td></tr>
    <tr><td nowrap><code>OP-14</code></td><td><a href="#op-14">Two-Tier Load Balancing</a></td><td>Router, node, proxy, backend, and which failure each one hides</td></tr>
    <tr><td nowrap><code>OP-15</code></td><td><a href="#op-15">Choosing a Layer</a></td><td>Eight cases, and the two questions that decide most of them</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 35 minutes</td></tr>
    <!-- On the Wire -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>On the Wire</h3>
    <h8>Addresses, times and bytes</h8></td>
    <td nowrap><code>WP-16</code></td><td><a href="#wp-16">One Request Through Both Layers</a></td><td>Which addresses a packet carries at each station, and who holds which connection</td></tr>
    <tr><td nowrap><code>WP-17</code></td><td><a href="#wp-17">Packet & PROXY Header Bytes</a></td><td>The same SYN as it arrives, rewritten and wrapped, and the note about the client</td></tr>
    <tr><td nowrap><code>WP-18</code></td><td><a href="#wp-18">Direct Server Return on Linux</a></td><td>How twelve machines own the same address without a fight</td></tr>
    <!-- Memory & Change -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Memory & Change</h3>
    <h8>What a node remembers, and what happens without it</h8></td>
    <td nowrap><code>CS-19</code></td><td><a href="#cs-19">Connection Tables & Lost Nodes</a></td><td>What the notebook costs, when its lines expire, and who loses it</td></tr>
    <tr><td nowrap><code>CS-20</code></td><td><a href="#cs-20">Connection Remapping</a></td><td>Five designs, three events, and the share of connections that lands on a stranger</td></tr>
    <tr><td nowrap><code>CS-21</code></td><td><a href="#cs-21">Second Chance & Daisy Chaining</a></td><td>How the proxies' own memory replaces the table in the nodes</td></tr>
    <!-- Requests & Time -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Requests & Time</h3>
    <h8>What goes wrong inside open connections</h8></td>
    <td nowrap><code>RQ-22</code></td><td><a href="#rq-22">Skewed Long Connections</a></td><td>One backend at its limit, 39 bored, and a balancer that says all is fair</td></tr>
    <tr><td nowrap><code>RQ-23</code></td><td><a href="#rq-23">Retries, Budgets & Hedges</a></td><td>When a proxy may ask a second backend, and what stops it from asking too often</td></tr>
    <tr><td nowrap><code>RQ-24</code></td><td><a href="#rq-24">Drain Deadlines</a></td><td>How long to wait, and why no deadline fits a chat</td></tr>
    <!-- The Bill -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>The Bill</h3>
    <h8>What reading costs, in time and memory</h8></td>
    <td nowrap><code>CC-25</code></td><td><a href="#cc-25">Cost per Packet, Connection & Request</a></td><td>Nanoseconds for a plate, microseconds for a child, and where they go</td></tr>
    <tr><td nowrap><code>CC-26</code></td><td><a href="#cc-26">Tier Sizing</a></td><td>How many machines for 100,000 and for 10 million requests a second</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Three decisions and what they were made of</h8></td>
    <td nowrap><code>RC-27</code></td><td><a href="#rc-27">GitHub: Clones That Can't Resume</a></td><td>Why GitHub built a balancer that remembers nothing</td></tr>
    <tr><td nowrap><code>RC-28</code></td><td><a href="#rc-28">Slack: Chats That Never End</a></td><td>Why a new list of servers left old processes running for hours</td></tr>
    <tr><td nowrap><code>RC-29</code></td><td><a href="#rc-29">Google Cloud: One File for Everybody</a></td><td>How a damaged rule file turned customers' websites into error pages on November 16, 2021</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 12 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Both kinds, from the first packet to the last</h8></td>
    <td nowrap><code>BY-30</code></td><td><a href="#by-30">Forward by Plate</a></td><td>A node in twenty lines that wraps packets and never sees an answer</td></tr>
    <tr><td nowrap><code>BY-31</code></td><td><a href="#by-31">Close a Courtyard</a></td><td>The same twelve plates as in the scene, with four ways to choose</td></tr>
    <tr><td nowrap><code>BY-32</code></td><td><a href="#by-32">Requests & Retries</a></td><td>A proxy that chooses by path, keeps connections, repeats, and has a budget</td></tr>
    <tr><td nowrap><code>BY-33</code></td><td><a href="#by-33">Drain a Download</a></td><td>Kill, drain and deadline, with the same half-finished download</td></tr>
    <tr><td nowrap><code>BY-34</code></td><td><a href="#by-34">Exercises</a></td><td>Four exercises with answers, from the rule by hand to a plan for a week</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look things up</h8></td>
    <td nowrap><code>RF-35</code></td><td><a href="#rf-35">What People Get Wrong</a></td><td>Eleven sentences that sound right, and what's true</td></tr>
    <tr><td nowrap><code>RF-36</code></td><td><a href="#rf-36">Formulas & Glossary</a></td><td>The sums and the words of this page in one place</td></tr>
    <tr><td nowrap><code>RF-37</code></td><td><a href="#rf-37">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A castle on its open day, three years in a row. No computer needed.

<a id="id-01"></a>
## `ID-01` One Guide per Bus
<!-- The Idea | A scene | Why three guides are bored while the fourth works until three -->
Once a year the old castle lets school classes in for free. The buses come up a narrow road from the valley. At the gate stands Bogdan. He may only look at the outside of a bus: the curtains are closed, and what's inside isn't his business.

![The inner courtyard of a stone castle. Walls and towers on three sides, a lawn with a small striped tent, and a wide gravel path that leads up to the doors](./figures/castle-courtyard.jpg)
*Figure 1: The courtyard of Chirk Castle in Wales. The castle in this story is invented, but look at the wide way in and the doors all around: a bus can turn here, and the tours begin behind the doors. Photo: DeFacto, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Chirk_Castle_courtyard_and_west_range.jpg). Scaled down.*

In the first year four guides wait behind the gate: Tarik, Milena, Fabrice and Jorun. At eleven o'clock four buses are there. Bogdan thinks: four buses, four guides, one each. It takes him five seconds a bus, and it's fair.

Then the doors open. One school has 160 children, and its bus has to go down to the railway station and up again until all are there. The others have 20, 12 and 8. A tour takes 20 children and half an hour. So Milena, Fabrice and Jorun are done at half past eleven. Tarik has eight tours in front of him, and finishes at three in the afternoon.

![Children as dots. One bus for each guide: Tarik has 160 children and is done at 3 pm, the others have 20, 12 and 8 and are done at 11:30. Dealt out one by one, each guide has 50 and is done at 12:30](./figures/fair.svg)
*Figure 2: Bogdan was fair to the buses. He couldn't be fair to the guides, because he can't see how many children are in a bus.*

If somebody had dealt out the children one by one, each guide would have had 50. That's three tours, and all would have been done at half past twelve.

<a id="id-02"></a>
## `ID-02` A Question for Every Child
<!-- The Idea |  | Why reading everything at the gate blocks the road, and how two jobs solve it -->
In the second year Lucinda stands at the gate instead. She opens each bus and asks every child: "The dungeon, the kitchen or the tower?" Then she sends it to a guide who has time. If a guide has gone home, she notices and picks another one. No guide has more to do than the others.

But a question takes half a minute. The large school got there first, and its 160 children fill the road to the gate. For them she needs 80 minutes. Behind them waits Sigrid, with seven other children.

![Three pictures. Lucinda asks a child dungeon, kitchen or tower. For the school with 160 she needs 80 minutes. Down the road Sigrid says we're only eight, and waits](./figures/one-desk.svg)
*Figure 3: Lucinda is fair to the guides. Now the queue stands on the road, and the small school waits for the large one.*

In the third year 1,200 children come between ten and eleven, from 30 schools. Forty guides are there. Lucinda alone would need ten hours: 1,200 times half a minute. So now there are both jobs.

- **Bogdan stands at the gate again** and waves each bus into one of four courtyards. Forty rides at five seconds: less than four minutes of work in the whole hour.
- **In every courtyard there are three desks.** Lucinda has one of them, in courtyard 3. That makes twelve desks. If the buses spread evenly, each desk is busy for 50 minutes of the hour.
- **Every child gets a slip** with its tour and the name of its school, because the guide no longer sees which bus it came from.
- **The empty bus leaves by the back gate.** It doesn't pass Bogdan again. He only has the traffic of one direction.

![The castle from above. Bogdan waves buses into four courtyards with three desks each. The desks send children to the dungeon, the kitchen or the tower. Empty buses leave by the back gate](./figures/castle.svg)
*Figure 4: One person who doesn't read, in front of twelve who do. The road stays free, and the guides get their children evenly.*

<a id="id-03"></a>
## `ID-03` The Courtyard That Closes
<!-- The Idea |  | Why closing one courtyard can disturb the schools in the other three -->
A large school needs its bus several times. All its rides must end in the same courtyard, because that's where its teacher stands with the list. How does Bogdan do that without remembering hundreds of buses? With a rule. He divides the number on the plate by four and looks at what's left over. Four signs hang at the gate: "leaves 1: courtyard 1", "leaves 2: courtyard 2", "leaves 3: courtyard 3", "leaves nothing: courtyard 4". 41 divided by 4 leaves 1, so bus 41 goes to courtyard 1, every time.

That's worth a lot. At noon Svea relieves him at the gate. She has never seen any of these buses. She knows the rule, and so every bus goes on to its old courtyard.

At four o'clock courtyard 3 is to close, so that it can be swept. Three are left: 1, 2 and 4. Bogdan now divides by three. What leaves 1 goes to courtyard 1, what leaves 2 to courtyard 2, and what leaves nothing to courtyard 4.

![Three pictures. At ten to four bus 41 goes to courtyard 1, because 41 by 4 leaves 1. At four o'clock Bogdan divides by 3 because only three are open. At five past four 41 by 3 leaves 2, the second ride goes to courtyard 2, and Junia asks where her class is](./figures/new-rule.svg)
*Figure 5: Courtyard 1 is open all the time. Bus 41 still doesn't come back to it.*

Junia belongs to a large school and sits in the second ride of bus 41. Now she stands in courtyard 2, at a desk where nobody knows her school. "Go back down and start again," they say there. And she isn't alone:

![Twelve plates with their courtyard, divided by four and divided by three. Three stay, three must move because courtyard 3 closes, six move for nothing](./figures/plates.svg)
*Figure 6: Of twelve plates only three had to move. The new rule moves nine.*

Next year they know better. They change as little as possible, and nobody who has begun is moved:

![Three pictures of the cure. Bogdan only changes the sign for courtyard 3. In his notebook stand the plates that began there, and they still go there. At half past four the last class is done and Lucinda closes](./figures/notebook.svg)
*Figure 7: Plates that belong to the open courtyards keep their rule. Schools that began in courtyard 3 stand in a notebook and finish there. New ones go elsewhere.*

The notebook has one weakness. If Svea takes over at five past four and Bogdan forgets to hand it to her, the schools of courtyard 3 are lost all the same. A rule can be known by everybody. A notebook has to be passed on.

<a id="id-04"></a>
## `ID-04` Load Balancer
<!-- The Idea |  | The same two jobs in front of every large website -->
A large website is a castle with millions of visitors. The guides are its servers. In front of them stand machines that do nothing but send visitors on. Such a machine is called a load balancer, and there are two kinds of them. One looks only at the outside of what arrives. The other opens it and reads.

![Phone, laptop and TV send to a machine that reads only the label. Behind it three machines open and read each request, and choose among four servers](./figures/computer.svg)
*Figure 8: The same arrangement with machines. Large sites often use both kinds, one behind the other.*

| Word | At the castle | What it means |
|---|---|---|
| Server | a guide | a computer that does the work visitors came for |
| Connection | a bus with its plate | a lasting link between your phone and a machine far away. Everything on it carries the same numbers |
| Packet | one ride of the bus | a small piece of what's sent. A connection consists of many |
| Request | a child | one wish: this page, this picture. One connection can carry many |
| Load balancer | Bogdan, or Lucinda | a machine that decides which server gets what |
| Layer 4 | Bogdan | reads only where a packet comes from and where it goes, never what's inside |
| Layer 7 | Lucinda | opens the connection, reads every request, and chooses for each one |
| Draining | "no new schools" | a machine that has to leave takes nothing new and finishes what it has |

Why 4 and 7? Engineers sort the work in a network into floors, one above the other, from the cable on floor 1 up to your program on floor 7. Connections live on floor 4. So the name says how far up a machine has to climb before it decides.

**Where the picture stops being true.** A bus brings children of one school. Behind Lucinda a computer mixes: requests of many people travel to a server over the same few connections. A child stays with its guide, but a request comes back as an answer, over the same desk, and from there straight to you, without passing Bogdan. He needs less than a millionth of a second for a packet, not five seconds. And the closed curtains are real: nearly everything on the web is encrypted, so somebody at the gate couldn't read it even if they wanted to.

**Where you've met it.** Nearly every search, video and purchase today went through at least one of these machines, usually without a trace. You notice them when something goes wrong: a page that says "502 Bad Gateway" was written by one that couldn't get an answer from a server behind it. A download that breaks off in the middle, although your Wi-Fi is fine, can be a connection that landed at the wrong machine.

**In one breath.** Whoever stands at the gate and looks only at the plate is fast, but deals out buses, not children. Whoever opens the bus can choose for every child, send it to somebody else if a guide is gone, and has to work much harder for it. So large places put the fast one in front of many careful ones, and when one of them closes, it takes nobody new and lets those inside finish.

What exactly does a computer see on the outside of a packet, what does it take to look inside, and when do you need which?

# Level 2: How it works
The castle is now a photo site, www.photos.example. A million visitors are connected to it, and they ask 100,000 times a second. Bogdan has become four machines, each of the twelve desks is a machine of its own, and so is each of the forty guides. The four courtyards have no counterpart: when "a courtyard closes", that's one of the twelve machines leaving.

A few words that this level needs:

- **Address and port**: a machine on the internet has an address such as `198.51.100.80`. The port is a number behind it that says which program is meant: 443 is the web with encryption.
- **Five-tuple**: the five values that name a TCP connection: address and port of one side, address and port of the other, and the protocol. That's the plate. All packets of a connection carry the same five.
- **Router**: a machine that passes packets on toward their address. Here it also deals them out to the four machines at the gate.
- **TCP**: the rules by which two computers keep a connection. The first packet is called **SYN** ("I'd like to talk"), the answer **SYN-ACK**. A **RST** says "I don't know this connection" and ends it at once.
- **TLS**: the encryption of the web. The two sides agree on keys first, and from then on nobody in between can read along.
- **HTTP request**: the text of a wish, such as `GET /photos/42`. `/photos/42` is its **path**, and lines like `Host: www.photos.example` are its **headers**.
- **Certificate**: the paper with which a site proves its name. A secret key belongs to it, and whoever holds that key can end the site's encrypted connections.
- **Ethernet address**: the number of a network card. It only brings a packet to the next machine on the same cable, and is new at every stop. The IP address in the packet names the end of the way.
- **Health check**: every few seconds the balancer asks each machine behind it a small question. Whoever fails to answer several times gets nothing new.
- **NGINX, HAProxy, Envoy** are well-known proxy programs. **IPVS** is the balancer for layer 4 that's built into Linux, **Maglev** is Google's.
- **Node, proxy, backend**: on this page a node balances on layer 4, a proxy on layer 7, and a backend does the work.
- **Hash**: a calculation that turns any values into a number that looks random, but is always the same for the same values. It does what the division did at the gate.
- **UDP** sends single packets without opening a connection first. A **round trip** is the way there and back. A **cache** keeps answers that may be asked for again. A **core** is one of the workers inside a processor.
- **ms, µs, ns**: thousandths, millionths and billionths of a second.

![The service. A million connections reach a router, which spreads them over 4 nodes on layer 4. These pass packets on to 12 proxies on layer 7, and these choose one of 40 backends for each request. Answers go from the proxy straight back](./figures/service.svg)
*Figure 9: Follow the thick arrows: this page's connection goes over node 3 to proxy 4, and its first request to backend 17.*

One request goes this way:

1. The browser opens a connection to `198.51.100.80`, port 443. That address belongs to no single machine. All nodes and proxies accept it.
2. A **router** passes the packet to one of the four nodes, by a hash of the five-tuple.
3. Node 3 computes a hash too, finds "proxy 4", and sends the packet there.
4. Proxy 4 answers the browser directly. The two agree on keys.
5. The request arrives, encrypted, over the same node. Proxy 4 decrypts it, reads `/photos/42`, and looks which backend for photos has the least to do.
6. It sends the request to backend 17, over a connection that it keeps open anyway.
7. The answer comes back to proxy 4, is encrypted, and goes straight to the browser.

## Reference service
| Parameter | Value | Origin |
|---|---|---|
| Public address | 198.51.100.80, port 443 | set |
| Layer 4 | 4 nodes, 10.40.1.1 to 10.40.1.4 | set |
| Layer 7 | 12 proxies, 10.40.2.1 to 10.40.2.12 | set |
| Backends | 40, 10.40.3.1 to 10.40.3.40, each takes at most 5,000 requests/s | set |
| Requests | 100,000/s, 5 ms of work each | set |
| At work at any moment | 100,000 a second × 0.005 s = 500 requests, 12.5 per backend ([Little's law](../../../reliability-performance/performance-laws/littles-law/README.md)) | calc |
| New connections | 10,000/s, each lasts 100 s and carries 10 requests | set |
| Open connections | 1,000,000, so 83,333 per proxy | calc |
| Request and answer | 1,000 bytes in, 29,250 bytes out | set |
| Kept connections between proxies and backends | 1,920: four from each proxy to each backend, 12 × 40 × 4 | set |
| Ways | 100 ms from client to data center, 0.25 ms from machine to machine inside | set |
| The page's connection | 192.0.2.10, port 51000, over node 3 to proxy 4 | set, calc |

**set** is a value chosen for this page, **calc** is computed here ([`sums.py`](sums.py) has the sums), **typ** is a usual order of magnitude.

<a id="bl-05"></a>
## `BL-05` Packet vs Request Visibility
<!-- Two Kinds | What each one sees and does | Which bytes a node reads, and which only a proxy can -->
Bogdan sees the plate, Lucinda sees the child. In a packet the plate is the first few dozen bytes: two addresses, two ports, one number for the protocol. A node needs 13 bytes of each packet (4 + 4 + 2 + 2 + 1) to know where it goes.

![Four parts of a connection: addresses, ports, the first TLS message with the site's name, and the encrypted request. Layer 4 reads the first two, a TCP proxy that peeks also the third, layer 7 all](./figures/sight.svg)
*Figure 10: What a balancer can decide by is limited by what it can read. The path, the cookies and even the number of requests are out of layer 4's sight.*

What follows from that:

| | Layer 4 | Layer 7 |
|---|---|---|
| Knows | addresses, ports, protocol, number and size of packets | everything: site, path, headers, body, status of the answer |
| Can choose by | connection | request |
| Works for | everything over TCP or UDP: mail, databases, games, web | the protocols that it speaks, mostly HTTP |
| Can repeat a failed request | no, it doesn't know what a request is | yes, if repeating is harmless |
| Can answer by itself | no | yes: from a cache, "404", "too many requests" |
| Needs the key of the site | no | yes |

**The peek.** Before two sides have keys, they must talk without them. So the browser's first TLS message is readable for everybody, and in it stands the name of the site that it wants. That entry is called SNI. A node that only passes packets on can't use it: it has to choose at the very first packet, and the name comes two packets later. But a program that accepts the TCP connection itself can wait for this message, read the name, choose, and pass everything on still encrypted. NGINX does it with `ssl_preread` [[30]](#r30). It still can't see a path. Newer browsers can hide the name as well (Encrypted Client Hello), and then the peek shows only the name of a stand-in.

<a id="bl-06"></a>
## `BL-06` Forwarding vs Termination
<!-- Two Kinds |  | One TCP connection against two, and what the second one is good for -->
Bogdan waves a bus on. Lucinda lets everybody get off. In a network that means: a node passes on packets of a connection that exists between the browser and a machine behind the node. A proxy is itself the end of the browser's connection, and opens a second one to the backend.

![Two sequences side by side. Layer 4: SYN goes through node 3 to backend 17, which answers past the node. Layer 7: the client talks only to proxy 4, and proxy 4 talks to backend 17 over a connection of its own](./figures/connections.svg)
*Figure 11: On the left backend 17 speaks with the browser itself. On the right it never meets it.*

With two connections each side has its own speed, its own losses and its own protocol. The browser can speak [HTTP/2](../../http-versions/http-2/README.md) while the backend gets [HTTP/1.1](../../http-versions/http-1-1/README.md). A packet lost on the way to Brazil is repeated by the proxy, not by the backend. The price: the proxy holds memory for both sides, and if it dies, every connection that ended there is gone. No other machine can continue them.

**A third kind causes confusion.** NGINX and HAProxy can be told not to read requests and just to copy bytes from one connection to another (the settings are called `stream` and `mode tcp`). That's often called layer 4 as well. Such a program reads only addresses and ports, but it does end the connection and open a second one. It sees as little as a node, and holds two connections like a proxy. So ask two questions about any balancer: does it read requests, and does it end the connection?

<a id="bl-07"></a>
## `BL-07` Per-Connection vs Per-Request Balancing
<!-- Two Kinds |  | Why fifty connections for everybody can still mean four times the load for one -->
The school with 160 children has its counterpart: a client that sends thousands of requests over one connection. That's normal. HTTP/2 needs only one connection per site. Programs that call other programs keep theirs open for days.

A node chooses once, at the first packet, and sticks to it. A proxy chooses at every request. In the reference service it looks like this if ten of 2,000 long connections belong to large customers, each with 3,000 requests a second:

```text
$ python3 skew.py
what is dealt out             connections   busiest   its load   quietest   its load   over the limit
connections, in turn              50 each   7,688/s      154%    1,759/s       35%            1
connections, to the fewest        50 each   7,688/s      154%    1,759/s       35%            1
requests, in turn                     any   2,500/s       50%    2,500/s       50%            0
...
```

- **In turn**: every backend has 50 connections. Backend 17 happens to have two of the large ones, and is 54 % over its limit.
- **"To the one with the fewest connections"** doesn't help. All have 50.
- **By request** everybody has 2,500 a second, half of what they can do.

The gap grows with the length of connections and with the difference between clients. For ordinary browsers, with a million short connections of similar size, chance evens it out and layer 4 alone is good enough. [Skewed Long Connections](#rq-22) shows how to find the fault in a running system.

<a id="pf-08"></a>
## `PF-08` Forwarding Modes
<!-- Passing On | How packets and requests reach the next machine | Three ways to pass on a packet, and what each demands from the network -->
A node has to bring a packet for `198.51.100.80` to proxy 4, whose own address is `10.40.2.4`. There are three ways: write a new address on it, hand it over on the same cable, or put the whole packet as cargo into a new one with an address of its own, like an envelope in an envelope. They differ in who has to cooperate.

![Three ways. Rewrite: the target address becomes 10.40.2.4. Same cable: the packet stays, only the Ethernet address is new. Wrap: new addresses from 10.40.1.3 to 10.40.2.4 around the unchanged packet](./figures/modes.svg)
*Figure 12: Blue is what the node writes. In the lower two the browser's packet keeps both its addresses.*

| Way | Name in Linux (IPVS) | Answers | Condition |
|---|---|---|---|
| **Rewrite** the target address | NAT | must come back through the node, which changes the address back | the node is on the proxies' way out, or also rewrites the sender. A home router does the same for your phone: [NAT](../../ip-addressing/private-addresses-nat/README.md) |
| **Same cable**: only a new Ethernet address | direct routing | go straight to the browser | node and proxy are in the same local network, and the proxy also has the public address |
| **Wrap** it in a second packet | tunneling | go straight to the browser | the proxy can unwrap and has the public address. Packets get 20 bytes longer, or more |

When answers go straight back, that's called **direct server return**: the bus leaves by the back gate. In the reference service 0.8 Gbit/s of requests come in and 23.4 Gbit/s of answers go out, 29 times as much. The nodes never carry the second number. Google's Maglev uses direct return for this reason, and wraps [[1]](#r1). Wikimedia, which runs Wikipedia, has used direct routing with IPVS, and began to move to wrapping in 2023 [[2]](#r2).

It only works if the node stays out of the content. A proxy can't use it for its own backends: the answer has to be encrypted with keys that only the proxy has.

<a id="pf-09"></a>
## `PF-09` Client Address Preservation
<!-- Passing On |  | How the backend learns who asked, although somebody else calls it -->
The guide doesn't see the bus, so the child has a slip. A backend behind a proxy sees `10.40.2.4` as the caller, for all million visitors. Limits per visitor, logs and fraud checks need the real address. There are three slips:

- **None needed**: a node that wraps or uses the same cable leaves the sender's address in the packet. Proxy 4 sees `192.0.2.10` by itself.
- **PROXY protocol**: the machine in front writes a short line as the very first thing on the connection: `PROXY TCP4 192.0.2.10 198.51.100.80 51000 443`. That's the client, the address that it wanted, and both ports. The next machine reads the line, removes it, and then gets the client's own bytes. It's for proxies that don't read the content, and works for any protocol. Both sides have to be set to it: a server that doesn't expect it takes the line for garbage. [The bytes](#wp-17) are in Level 3.
- **A header**, `X-Forwarded-For: 192.0.2.10`, written into each request. Only layer 7 can do that.

The PROXY protocol's line stands once per connection. A proxy that sends requests of different visitors over one connection may not use it, says the specification, because all of them would get the first one's address [[3]](#r3). The header has no such limit.

Both are only words. Whoever may connect directly to the backend can claim any address. [Forward vs Reverse Proxy](../../proxies-cdns/forward-vs-reverse-proxy/README.md) shows whom to believe.

<a id="rh-10"></a>
## `RH-10` Host & Path Routing
<!-- Reading Requests | What only layer 7 can do | One address for many services, and a rule file that ran nowhere yet -->
Lucinda sends one child to the dungeon and the next to the kitchen. A proxy sends `/photos/` to the photo servers and `/upload/` to others, although both came over the same connection. That way one address and one certificate serve hundreds of services. For NGINX it looks like this:

```nginx
upstream photos {
    least_conn;
    server 10.40.3.17:8080;
    server 10.40.3.18:8080;
    keepalive 64;
}
server {
    listen 443 ssl;
    server_name www.photos.example;
    ssl_certificate     /etc/ssl/photos.pem;
    ssl_certificate_key /etc/ssl/photos.key;
    location /photos/ {
        proxy_pass http://photos;
        proxy_http_version 1.1;
        proxy_set_header Connection "";
        proxy_set_header Host $host;
        proxy_set_header X-Forwarded-For $remote_addr;
    }
    location / { return 404; }
}
```

This block was held against the manual but not run for this page. `least_conn` picks the server with the fewest open connections, which are nearly the same as running requests here. `keepalive 64` keeps up to 64 silent connections open. NGINX runs as several copies of itself, usually one per core, and the number counts for each copy, not for the whole machine [[4]](#r4). The two lines about version and `Connection` are needed before version 1.29.7. Since then NGINX does both by default [[5]](#r5).

**Its most common accident is the rule file itself.** It's a program that runs in front of everything. A wrong path in it takes away one service, a damaged file takes away all. So check it before it's loaded (`nginx -t`), give it to one proxy first, compare the errors, and keep the last good one at hand. [Google's outage of 2021](#rc-29) shows what happens when a file breaks after the check.

<a id="rh-11"></a>
## `RH-11` TLS Termination Point
<!-- Reading Requests |  | Who holds the key decides who can read, and four places to put it -->
Whoever is to read requests needs the key. So the question "layer 4 or layer 7?" is usually the question of where the encryption ends.

| Where it ends | Who can read | Good for | Price |
|---|---|---|---|
| **At the backend.** The balancer passes it through | only client and backend | mail, databases, strict separation | no choice by path, no repeat. Every backend holds the key |
| **At the proxy**, plain text behind it | proxy, and everybody in the network behind it | simple, small setups | whoever listens inside reads all |
| **At the proxy, encrypted again** to the backend | proxy and backend | the usual choice when inside isn't trusted | a second encryption, small if connections stay open |
| **At a proxy that isn't yours**, such as a cloud's balancer on layer 7 | the provider's machine too | nobody has to renew certificates | you trust one more party |

The key is the most valuable thing on these machines. Twelve proxies with it are twelve places to protect, forty backends would be forty.

<a id="rh-12"></a>
## `RH-12` Connection Pools & Buffering
<!-- Reading Requests |  | How a million connections outside become a few hundred inside -->
Outside, a million connections are open, and most of them are silent. Inside, only 500 requests are at work at any moment. A proxy that keeps a few open connections per backend and lends them out needs far fewer of them than there are visitors.

- With HTTP/1.1 a connection carries one request at a time. So 500 are busy on average. In the reference service each of the 12 proxies keeps four to each of the 40 backends, 1,920 in all. That sounds generous, but between one proxy and one backend about one is busy on average, and requests come by chance, sometimes three at once and then none: with two kept ones, 36 % of the requests would find both busy, with four it's 2 % ([`sums.py`](sums.py), for a proxy that deals out in turn).
- The backends see 1,920 connections instead of a million, and no handshakes: that saves a round trip per request, and memory. [Connection Pooling](../../../data-storage/query-performance/connection-pooling/README.md) treats the same idea for databases.
- **The trap**: a kept connection can be closed by the backend just as the proxy sends the next request on it. The proxy sees an error although nothing is broken. So the proxy should let go of silent connections earlier than the backend does.

**Buffering** is the second gift. A phone in a train takes 20 seconds for a page that the backend wrote in 5 ms. With a buffer the proxy takes the whole answer at once, the backend is free after 5 ms, and the proxy feeds the slow phone. Without it, the backend holds a worker for 20 seconds. But a buffer waits for more before it passes on: live text, chats and progress bars then arrive late and in lumps. For those it's switched off, `proxy_buffering off` in NGINX.

<a id="op-13"></a>
## `OP-13` Connection Draining
<!-- In Operation | Every week, not only in emergencies | The four steps in which a machine leaves without anybody noticing -->
Machines leave all the time: for a new version, a repair, or because the night needs fewer. "No new schools, and those inside finish" is called draining.

```mermaid
stateDiagram-v2
    direction LR
    Active --> Draining: told to leave
    Draining --> Gone: last connection ended
    Draining --> Gone: deadline is over,<br/>the rest is cut
    Gone --> Active: back with the<br/>new version
```

*Figure 13: The state in the middle is the one that hasty scripts leave out.*

The order matters:

1. **Tell the ones in front**, with the control that's made for it. In IPVS each machine has a weight, its share of the new connections, and it's set to 0 (with a rule like Maglev's that takes one more setting, see [Direct Server Return on Linux](#wp-18)). At AWS the command is "deregister". New connections go elsewhere from then on. Many let the health check fail on purpose instead. That's risky: AWS's balancer on layer 4 cuts all open connections of a machine that fails its check, unless you turn that off [[6]](#r6).
2. **Keep the door open until all of them know.** A node that hasn't heard it yet still sends new connections. If the door is shut already, they fail. The wait is the interval of the check times the number of failures that it needs.
3. **Ask those inside to go**: HTTP/1.1 has the header `Connection: close`, HTTP/2 has the message GOAWAY. A chat gets a message of its own protocol.
4. **Wait, but not forever.** At the deadline the rest is cut.

| System | Waits by default |
|---|---|
| AWS, both balancers | 300 s [[6]](#r6)[[7]](#r7). The one on layer 4 leaves open connections alone after that, unless you turn on termination [[6]](#r6) |
| NGINX, HAProxy | until the last connection ends. A limit has to be set: `worker_shutdown_timeout` [[8]](#r8), `hard-stop-after` [[9]](#r9) |

Which deadline is right depends on how long connections live. [Drain Deadlines](#rq-24) has the numbers.

<a id="op-14"></a>
## `OP-14` Two-Tier Load Balancing
<!-- In Operation |  | Router, node, proxy, backend, and which failure each one hides -->
Large sites put both kinds in a row, for the same reason as the castle. The proxies do expensive work, so there must be many of them, and they come and go. Something has to stand in front that is cheap, that hides their coming and going, and that needs no reading.

| Tier | Chooses by | Hides |
|---|---|---|
| Router | a hash of the five-tuple, over paths of equal cost | that there are several nodes |
| Node, layer 4 | the five-tuple, and a rule or a table | that proxies come and go |
| Proxy, layer 7 | the request | that backends come and go, are slow, or fail |
| Backend | | |

Each tier is the answer to a problem of the one behind it. Who balances the balancers? The router, which can do it because it does even less. Each node tells it "the way to 198.51.100.80 leads through me", in BGP, the language in which routers exchange ways, and the router spreads packets over all that say so. Wikimedia's nodes do that [[2]](#r2). And if a whole data center is lost, another address or another route has to lead people to the next one. That choice is made before the first packet arrives here.

**You may not need it.** Up to a few machines, one pair of proxies with a shared address is enough. In a cloud you rent the first tier: AWS calls the kinds Network Load Balancer (layer 4) and Application Load Balancer (layer 7).

<a id="op-15"></a>
## `OP-15` Choosing a Layer
<!-- In Operation |  | Eight cases, and the two questions that decide most of them -->
Two questions settle most cases. Does somebody have to read the request? And do connections live long and carry very different amounts?

```mermaid
flowchart TB
    A["Is it HTTP, and must somebody<br/>choose, repeat or refuse by request?"] -->|yes| B["More than a few proxies,<br/>or connections that must<br/>survive their coming and going?"]
    A -->|no| C["Few long connections<br/>with very different load?"]
    B -->|yes| D["Layer 4 in front of layer 7"]
    B -->|no| E["Layer 7 alone"]
    C -->|no| F["Layer 4 alone"]
    C -->|yes| G["Clients that spread<br/>their own load"]
```

*Figure 14: Reading is the expensive decision, so it comes first.*

| Case | Take | Because |
|---|---|---|
| Website, public API | layer 7, from some size on with layer 4 in front | paths, repeats, one certificate |
| Calls between your own programs (gRPC) | layer 7, or clients that know all servers | one connection carries thousands of calls. [gRPC](../../../apis-backend/request-response-styles/grpc/README.md) shows both |
| Chat over WebSocket | layer 7 | it starts with an HTTP request, and path and login are checked there. After that the proxy only passes bytes |
| Mail, databases, own protocols | layer 4 | layer 7 doesn't speak them |
| Games, calls over UDP | layer 4 | every packet counts, and nothing is to be read |
| The key must not leave the backend | layer 4 | layer 7 needs it |
| Protection against floods of SYN packets | layer 4 in front, with filter rules and without a table that can fill | the attacker sends first packets without end and never goes on, to fill the memory. The nodes spread them over all proxies, and these can answer without writing anything down ([SYN cookies](../../tcp/three-way-handshake/README.md)) |
| 1,000 requests a second in all | layer 7 alone, two machines for safety | a second tier would only be one more thing that can fail |

**Clients that spread their own load** need no machine in the middle at all: each keeps connections to several servers and takes turns. It saves a hop, and it moves the work into every program: each must know the list of servers, in every language that the company uses. It suits the inside of a company, not browsers.

Now you know what each kind can do. How does a packet look when two addresses are wrapped around it, what does a node remember for a million connections, and how do you take away a machine without breaking one of them?

# Level 3: Under the hood
The way of one request with its addresses and bytes, the memory of the nodes and what happens without it, the load that nobody sees, the bill, and three cases in which open connections or one file decided.

| Setting | Value | Origin |
|---|---|---|
| Nodes | wrap packets, IP in IP. Where a default or a setting is named, it's that of IPVS in Linux 6.18 | set |
| Rule of the nodes | Maglev's, with 65,537 rows as in Google's paper. IPVS has the same rule with tables of other sizes, such as 65,521 [[26]](#r26) | set |
| Largest packet on the cables inside | 1,500 bytes | set |
| What a node passes on, with reserve | 5 million packets/s | set |
| What a proxy or a node sends | at most half of its card's 25 Gbit/s | set |
| Memory for one connection at a node | 288 bytes, stored in 320 ([counted here](../../network-models/tcp-ip-model/README.md)) | calc |
| Memory for one connection at a proxy, sockets only | 3,200 bytes per end ([same page](../../network-models/tcp-ip-model/README.md)) | calc |

<a id="wp-16"></a>
## `WP-16` One Request Through Both Layers
<!-- On the Wire | Addresses, times and bytes | Which addresses a packet carries at each station, and who holds which connection -->
Bus 41 drives up three times before the first child can say what it wants. A connection does the same: of the 606 ms that the browser waits, 600 are three trips to the data center and back. The stations inside cost less than one.

![Animation in eleven steps. SYN goes from the client to node 3 and proxy 4, the answer goes straight back, and so do the two halves of the key exchange. The encrypted request comes the same way, proxy 4 opens it and sends it to backend 17, and the answer goes from proxy 4 straight to the client](./figures/walk.svg)
*Figure 15: Watch what node 3 never gets: an answer from proxy 4. And watch when the text of the request can be read for the first time: at 500.75 ms. Times from `walk.py`.*

```text
$ python3 walk.py
      ms  arrives at  what, and the addresses on it
  100.00  node 3      SYN                              192.0.2.10:51000 > 198.51.100.80:443
  100.25  proxy 4     SYN                              [10.40.1.3 > 10.40.2.4] 192.0.2.10:51000 > 198.51.100.80:443
  200.25  client      SYN-ACK                          198.51.100.80:443 > 192.0.2.10:51000
  300.25  node 3      ACK, ClientHello                 192.0.2.10:51000 > 198.51.100.80:443
  300.50  proxy 4     ACK, ClientHello                 [10.40.1.3 > 10.40.2.4] 192.0.2.10:51000 > 198.51.100.80:443
  400.50  client      ServerHello to Finished          198.51.100.80:443 > 192.0.2.10:51000
  500.50  node 3      Finished, GET (sealed)           192.0.2.10:51000 > 198.51.100.80:443
  500.75  proxy 4     Finished, GET (sealed)           [10.40.1.3 > 10.40.2.4] 192.0.2.10:51000 > 198.51.100.80:443
  501.00  backend 17  GET (readable)                   10.40.2.4:40112 > 10.40.3.17:8080
  506.25  proxy 4     200 OK                           10.40.3.17:8080 > 10.40.2.4:40112
  606.25  client      200 OK, first bytes (sealed)     198.51.100.80:443 > 192.0.2.10:51000
layer 4 alone: 605.75 ms. The second layer costs 0.50 ms, one round trip inside, 0.08% of the wait
```

What stands in square brackets is the second envelope that node 3 puts around the packet. Three things are worth a look:

- **Between browser and proxy the addresses never change.** The browser asked `198.51.100.80:443`, and that's who answers. It can't know that a node was involved.
- **At 501.00 ms both addresses are new.** That's a different connection. The browser's address survives only in the header that proxy 4 has written into the request.
- **By hand**: 6 ways of 100 ms, 5 ways of 0.25 ms inside, 5 ms of work: 606.25 ms. With layer 4 alone there are 3 ways inside, so 605.75. The difference is half a millisecond, one round trip inside, and not even a thousandth of the whole. If proxy 4 had to open a new connection to the backend first, it would be another half.

That holds for a distant browser. For a call between two programs in the same building, which takes 1 ms in all, half a millisecond is a lot. The time for computing is left out here. HAProxy's author measured it with small answers on a machine with 64 cores under full load: 160 µs without, 560 µs with the proxy, the extra hop included [[10]](#r10).

<a id="wp-17"></a>
## `WP-17` Packet & PROXY Header Bytes
<!-- On the Wire |  | The same SYN as it arrives, rewritten and wrapped, and the note about the client -->
The browser's first packet has 60 bytes: 20 for IP, 40 for TCP. Node 3 can do two things with it, and the bytes show why wrapping is the more comfortable one.

```text
$ python3 packets.py
1 as it arrives: 60 bytes
  4500 003c 1c46 4000 3306 3ee8 c000 020a c633 6450
  c738 01bb 5eed 0001 0000 0000 a002 faf0 389b 0000
  0204 05b4 0402 080a 0000 0001 0000 0000 0103 030a
2 rewritten (DNAT): 60 bytes
  4500 003c 1c46 4000 3206 5e40 c000 020a 0a28 0204
  c738 20fb 5eed 0001 0000 0000 a002 faf0 37b3 0000
  0204 05b4 0402 080a 0000 0001 0000 0000 0103 030a
3 wrapped (IP in IP): 80 bytes
  4500 0050 1c46 4000 4004 070e 0a28 0103 0a28 0204
  4500 003c 1c46 4000 3306 3ee8 c000 020a c633 6450
  c738 01bb 5eed 0001 0000 0000 a002 faf0 389b 0000
  0204 05b4 0402 080a 0000 0001 0000 0000 0103 030a
4 wrapped (GUE): 92 bytes
  4500 005c 1c46 4000 4011 06f5 0a28 0103 0a28 0204
  c012 17c0 0048 0000 0004 0000 4500 003c 1c46 4000
  3306 3ee8 c000 020a c633 6450 c738 01bb 5eed 0001
  0000 0000 a002 faf0 389b 0000 0204 05b4 0402 080a
  0000 0001 0000 0000 0103 030a
form 2 differs from form 1 in 11 bytes, forms 3 and 4 contain form 1 unchanged: True
largest packet inside, if the cable takes 1,500: 1,480 with IP in IP, 1,468 with GUE
PROXY protocol 1, 47 bytes: b'PROXY TCP4 192.0.2.10 198.51.100.80 51000 443\r\n'
PROXY protocol 2: 28 bytes
  0d0a 0d0a 000d 0a51 5549 540a 2111 000c c000 020a
  c633 6450 c738 01bb
```

In form 1, `c000 020a` is 192.0.2.10 and `c633 6450` is 198.51.100.80. `c738` is port 51000, `01bb` is 443.

- **Rewritten** (form 2): the target is now `0a28 0204` = 10.40.2.4, port `20fb` = 8443. The node also has to correct both checksums and lower the TTL, the number of routers that the packet may still pass: 11 bytes in all. And it has to undo it in every answer.
- **Wrapped** (form 3): 20 new bytes in front, addresses, ports and content untouched. A node counts as a router on the way, though, and IPVS lowers the TTL inside as well: `33` becomes `32`, and the checksum next to it `3fe8` instead of `3ee8` [[33]](#r33). `packets.py` leaves that out.
- **Wrapped with UDP** (form 4): 32 new bytes: 20 for IP, 8 for UDP, 4 for GUE, a small header that says what's inside. Why pay 12 more? Routers and network cards spread UDP by its ports. The node can put a different number into the sender's port for each connection, and the load spreads over cables and cores. With IP in IP many devices see only two addresses that are always the same. GUE also has room for a note, which [GitHub and Cloudflare use](#cs-21).

![Three rows of bytes. A new envelope of 20 bytes from 10.40.1.3 to 10.40.2.4, the old one from 192.0.2.10 to 198.51.100.80 untouched, and 40 bytes of TCP](./figures/wrapped.svg)
*Figure 16: Form 3, byte by byte. Only the blue row is new. A 4 in the outer envelope says "another IP packet is inside". From `packets.py`.*

**The scale at the entrance.** 20 more bytes are harmless for a SYN. A full packet of 1,500 bytes becomes 1,520 and doesn't fit any more. Packets from the browser are the only ones that matter here, because answers aren't wrapped. The cure is to say it in time: in its SYN-ACK proxy 4 announces the largest piece of data that it wants to get. Normally that's 1,460 bytes. With 1,440 the packet has 1,440 + 40 = 1,480 bytes, and 1,500 with the envelope. Wikimedia limits the size on its servers for this reason [[2]](#r2). The other cure is a larger limit on the cables inside. If you forget both, every large upload depends on a message: IPVS refuses the packet that's too large, and tells the browser so with "too big" [[15]](#r15). Where a firewall swallows that message, small requests work and large uploads hang.

**The other direction has a trap too.** If an answer is too large for a cable on its way, a router there sends back a small message, ICMP "too big". It goes to the public address, but it comes from that router and has no ports. The hash sends it to any node, and by the outside alone it would reach the wrong proxy. The message quotes the beginning of the packet that was too large. So the node has to look into that quote, find the two addresses and ports, and choose by them. GLB does [[17]](#r17). IPVS looks into the quote too, but by default only finds connections that stand in its own table. For the others it needs the setting `schedule_icmp` [[14]](#r14). Whoever filters these messages gets downloads that hang for some visitors.

**The PROXY protocol** says the same in two forms. Version 1 is one line of text, 47 bytes here and never more than 107 [[3]](#r3). Version 2 is binary: 12 fixed bytes that can't be the start of any usual protocol, then `21` (version 2, "with address"), `11` (IPv4, TCP), `000c` (12 bytes follow), and the four values. The specification demands that the receiver is set to expect it and doesn't guess, and that only trusted machines may send it [[3]](#r3). Otherwise every stranger could write a slip.

<a id="wp-18"></a>
## `WP-18` Direct Server Return on Linux
<!-- On the Wire |  | How twelve machines own the same address without a fight -->
The back gate has a condition: all proxies must accept packets for `198.51.100.80`, although in a local network only one machine may answer for an address. Computers in a local network ask each other "who has this address?" (ARP). If twelve proxies answer, the last answer wins, and all traffic lands at one of them, past the nodes.

So the proxies get the address on their internal device `lo`, and are told to keep quiet about it:

```bash
modprobe ipip
sysctl -w net.ipv4.conf.all.arp_ignore=1
sysctl -w net.ipv4.conf.all.arp_announce=2
ip link set tunl0 up
sysctl -w net.ipv4.conf.all.rp_filter=0
sysctl -w net.ipv4.conf.tunl0.rp_filter=0
ip route change default via 10.40.0.1 advmss 1440
ip addr add 198.51.100.80/32 dev lo
```

These lines need Linux and weren't run for this page. `arp_ignore=1` answers only for addresses of the card on which the question came. `arp_announce=2` never uses the public address as the sender of a question [[11]](#r11). `tunl0` unwraps the packets. The module `ipip` brings it. `rp_filter` is a check that, in its strict form, drops a packet if the way back to its sender leads through another device, which is always so here. The kernel's default is off, but some distributions switch it on, and the higher value of `all` and the device counts [[11]](#r11). Whoever turns it off must keep forged senders out elsewhere, and the firewall should take wrapped packets only from the four nodes. The line with `advmss` announces 1,440 instead of 1,460, for the envelope [[32]](#r32). It replaces the default route, so look at the old one first with `ip route show default`: what you don't repeat is lost. **The most common accident is the order**: if the address is there before the first two settings, the proxy may answer for it in between. The second one is a restart. All these lines are gone after it, and whoever has stored only the address gets a proxy that isn't quiet.

Only when a proxy has all this, and its program is running, is it entered at the nodes. That's done with `ipvsadm`, here with one of the twelve. These lines were held against the manual, not run:

```bash
modprobe ip_vs
ip addr add 198.51.100.80/32 dev lo
sysctl -w net.ipv4.vs.sloppy_tcp=1
sysctl -w net.ipv4.vs.schedule_icmp=1
ipvsadm -A -t 198.51.100.80:443 -s mh -b mh-fallback,mh-port
ipvsadm -a -t 198.51.100.80:443 -r 10.40.2.4 -i -w 1
```

The node needs the address as well, or its kernel wouldn't take these packets in. It's also the only one that announces it to the router, which isn't shown here and comes last, when all proxies are entered. `mh` is Maglev's rule, `mh-port` lets the sender's port count too, `-i` means wrapping [[27]](#r27). The next topic explains `sloppy_tcp`. When proxy 4 has to leave, its weight is set to 0 (`ipvsadm -e -t 198.51.100.80:443 -r 10.40.2.4 -i -w 0`): nothing new, and the old ones go on [[27]](#r27).

**That works only with `mh-fallback`.** IPVS leaves the rows of a proxy with weight 0 in Maglev's table. With the flag, a new connection that hits such a row is given to another proxy. Without it, it's refused: one new connection in twelve would fail for as long as proxy 4 is leaving [[26]](#r26). When its last connection has ended, it's deleted with `-d`. Deleting it earlier is the other accident. By default the packets of its open connections are then dropped without a word [[15]](#r15).

What direct return costs in operation:

- **The node sees half of each conversation.** It knows what the browser sends, never what it gets. Whether a connection ended well, it has to guess. It can't count errors or measure answer times.
- **A capture on the node shows only one direction.** That isn't a fault.
- **The proxy needs its own way out**, with room for all answers: 23.4 Gbit/s / 12 = 1.95 Gbit/s each.

![A rack full of servers, with bundles of blue, green and black cables and small blue lights](./figures/wikimedia-servers.jpg)
*Figure 17: Servers of the Wikimedia Foundation, the people behind Wikipedia, in 2012. They publish how their two layers work, down to the commands. Photo: Victorgrigas, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Wikimedia_Foundation_Servers-8055_03_square.jpg). Scaled down.*

<a id="cs-19"></a>
## `CS-19` Connection Tables & Lost Nodes
<!-- Memory & Change | What a node remembers, and what happens without it | What the notebook costs, when its lines expire, and who loses it -->
Bogdan's notebook is a table in the node: for each five-tuple one entry with the proxy that got it. With 320 bytes each, a million connections need 320 MB, 80 MB per node. That's little. The difficulties lie elsewhere.

**Entries expire.** A node can't know for sure when a connection has ended, so each entry has a clock.

| Balancer | Silent connection | Half-open one (only a SYN came) |
|---|---|---|
| Linux, IPVS | 15 minutes [[12]](#r12) | 1 minute [[12]](#r12) |
| AWS, layer 4 | 350 s, can be changed for TCP [[13]](#r13) | |

A chat that says nothing for 20 minutes is gone from the table, while both ends believe in it. The cure is a sign of life from one end that comes more often than the shortest clock on the way.

**Entries can be forged.** An attacker sends a million SYN packets a second, each with another invented sender. Each makes an entry, and stays for a minute: 1,000,000 × 60 × 320 bytes = 19.2 GB. Then the memory is full, and new connections find no place. Maglev in that case chooses by the rule alone [[1]](#r1). A table that throws out its oldest lines, like Katran's [[22]](#r22), can lose real connections. IPVS can throw out half-open ones, if you turn it on (`drop_entry`) [[15]](#r15). A node without a table has nothing to fill.

**A node dies.** The router has to notice first. A node that leaves on purpose takes back its announcement. One that crashes just falls silent, and BGP waits for 90 seconds by the standard's suggestion [[31]](#r31), unless it's set shorter or a faster check runs beside it. So long a quarter of all packets goes nowhere. Then the router has three nodes instead of four. If it divides like Bogdan, three quarters of all connections change their node, not only the quarter that has to. Routers with a finer table move only that quarter. Either way packets arrive at a node that has no entry for them. What it does then depends on one thing: can it compute the same proxy as the node before?

- If all nodes use the same rule and the same list of proxies, the new node finds the same proxy. Nobody notices. That's Svea at noon.
- If the node chose in turn or by load, no other one can know the choice. All these connections break.
- **Linux has a trap here.** By default IPVS makes an entry only for a SYN. A packet from the middle of a connection isn't scheduled at all, even if the rule would give the right proxy. It goes on to the node's own kernel, which knows no such connection. That can be changed with the setting `sloppy_tcp` [[12]](#r12)[[14]](#r14).
- IPVS can also send its entries to a second node. By default it does that only at the third packet of a connection and then at every fiftieth [[15]](#r15), so the youngest are missing.

<a id="cs-20"></a>
## `CS-20` Connection Remapping
<!-- Memory & Change |  | Five designs, three events, and the share of connections that lands on a stranger -->
A packet from the middle of a connection that lands at the wrong proxy gets a RST. For the user the download breaks off. How many are hit depends on how the node chooses, and on what has changed. This program tries it with 200,000 connections:

```text
$ python3 remap.py
connections that land on a stranger        a node   a node*  a proxy  proxy leaves,  two proxies
                                           is lost  is lost  leaves   a node is lost  in a row
in turn, own table                           75.0%    25.0%     0.0%          75.0%         0.0%
remainder, no table                           0.0%     0.0%    91.6%          91.6%        87.0%
Maglev rule, no table                         0.0%     0.0%     8.5%           8.5%        13.2%
Maglev rule, own table                        0.0%     0.0%     0.0%           6.4%         0.0%
second chance, no table                       0.0%     0.0%     0.0%           0.0%         0.4%
* with a router that moves only the flows of the lost node
by hand: 1 - 1/4 = 75.0%, 1 - 1/12 = 91.7%, 1/12 = 8.3%, 75.0% x 8.5% = 6.4%
a 13th proxy is added, no table: Maglev rule 7.9%, remainder 92.3%
the page's connection: node 3, proxy 4
```

![Bars for five designs and three events. In turn with own table: 75 % break if a node is lost. Remainder without table: 91.6 % if a proxy leaves. Maglev rule without table: 8.5 %. With table: only 6.4 % if both happen at once. Second chance: 0.4 % if two proxies leave in a row](./figures/strangers.svg)
*Figure 18: Each design has an event that breaks it. Rule and table cover each other's gaps, except when both things happen at the same time. Second chance fails only if a second proxy leaves before the first is done. Computed by remap.py.*

Read it by row:

- **In turn, with a table of its own**: perfect as long as no node is lost. Then 75 %, or 25 % with a careful router.
- **Remainder**, Bogdan's first rule: with 12 proxies, one that leaves moves 11 of 12 connections. Only one of twelve had to move.
- **Maglev's rule** has a table with 65,537 rows, in which each proxy owns about a twelfth. When one leaves, its rows are given to others and nearly all the rest stays. [Consistent Hashing](../../../distributed-systems/sharding-strategies/consistent-hashing/README.md) explains how such rules work. 8.5 % is close to the 8.3 % that can't be avoided.
- **Rule and table together** is what Google's Maglev does, and what the castle did in its last year. New connections follow the rule, known ones the table. What's left is the case in which a proxy leaves and a node is lost: 75 % of the connections meet a node without memory, and 8.5 % of those get another answer. Together 6.4 %.
- **Second chance** needs no memory in the node and breaks nothing in the first four columns. The last column shows its limit: if a second proxy leaves before the first one is finished, 0.4 % are lost. By hand: half of the connections are older than both changes, a twelfth of those was at proxy 7, and for an eleventh of them proxy 8 comes next: 1/2 × 1/12 × 1/11 = 0.38 %.

**A machine that's added is the same event backwards.** A thirteenth proxy takes over the rows of 7.9 % of all connections with Maglev's rule, and of 92.3 % with the remainder. The old connections among them live elsewhere, so here too only a table or a second chance saves them. And a node that comes back makes the router spread anew, as when one is lost.

All of this is about a proxy that leaves politely and still works. If it crashes, its own twelfth of the connections is lost in every design. No node can save a connection whose end is gone. And the zeros in the first two columns are true only for nodes that accept a packet from the middle of a connection: with IPVS, `sloppy_tcp` has to be on.

**HTTP/3 needs another rule.** It runs over [QUIC](../../udp-quic/quic/README.md), which uses UDP instead of TCP. A phone that changes from Wi-Fi to mobile gets a new address and port, and a QUIC connection is made to survive that: it's named by a number in the packet, the connection ID [[28]](#r28). A node that goes by the five-tuple would send the phone to a stranger after the change. So the proxy writes its own number into the IDs that it gives out, and the node chooses by that. Katran has a setting for it, `QUIC_VIP` [[29]](#r29).

<a id="cs-21"></a>
## `CS-21` Second Chance & Daisy Chaining
<!-- Memory & Change |  | How the proxies' own memory replaces the table in the nodes -->
Why should Bogdan keep a notebook, if each desk has the list of its schools anyway? Each proxy knows its own connections, because its kernel has to. GitHub's balancer GLB, Cloudflare's Unimog and the research system Beamer build on that. If a proxy gets a packet that isn't a SYN and belongs to no connection it knows, it doesn't say RST. It passes the packet on to the one that was responsible before. Beamer calls that daisy chaining [[16]](#r16).

```text
$ python3 stranger.py
rule alone
     0.00 ms  all nodes  proxy 4 is leaving and gets no new connections
    10.00 ms  node 3     next packet of the download. By the new table: proxy 9
    10.25 ms  proxy 9    no SYN, and not mine: RST
   110.25 ms  client     the download breaks off
with a second chance
     0.00 ms  all nodes  proxy 4 is leaving and gets no new connections
    10.00 ms  node 3     next packet of the download. By the new table: proxy 9
    10.25 ms  proxy 9    no SYN, and not mine: on to proxy 4, says the note
    10.50 ms  proxy 4    mine: here is the next piece
   110.50 ms  client     the download goes on
```

![Animation in eight steps. By the rule alone the next packet of a download reaches proxy 9, which answers RST, and the download breaks. With a second chance proxy 9 passes the packet on to proxy 4, and the download goes on](./figures/stranger.svg)
*Figure 19: Bus 41 with milliseconds. The page's own connection is a download over proxy 4, and proxy 4 is told to leave. First the rule alone, then the same moment with a second chance. Times from stranger.py.*

![A node sends a packet of an old connection to proxy 9, with a note that proxy 4 is next. Proxy 9 doesn't know it and passes it on. Proxy 4 is leaving but knows it, and answers the client directly](./figures/second.svg)
*Figure 20: The node forgets everything, and the note in the packet is enough.*

How GLB does it [[17]](#r17)[[18]](#r18):

1. All nodes compute the same table with 65,536 rows. Each row names two proxies, a first and a second. Four bytes per address: 65,536 × 2 × 4 = 512 KB.
2. A hash of the packet picks the row. The packet is wrapped in GUE. The second address stands in the header's free space.
3. The first proxy looks: is it a SYN, or a connection of mine? If yes, it keeps it. If not, it goes to the second.
4. When a proxy is to leave, the two are swapped in its rows. From then on the other one gets the new connections, and the old ones reach the leaving proxy through the note.

The price is a detour of one hop for old connections, for as long as they live. And there are only two places in a row. So GLB allows only one proxy at a time to be in a state other than "active", and the change takes as long as the longest connection that is to survive [[18]](#r18). Unimog also keeps two places per row, the current server and the one before [[19]](#r19).

<a id="rq-22"></a>
## `RQ-22` Skewed Long Connections
<!-- Requests & Time | What goes wrong inside open connections | One backend at its limit, 39 bored, and a balancer that says all is fair -->
This is the fault that takes hours, because every instrument is right. Backend 17 is overloaded. The node's page shows 50 connections for each backend. The average load is 50 %. More backends are started, and nothing changes: no client opens a new connection, so the new ones stay empty.

![Forty dots, one per backend. Thirty-one lie at 1,759 requests a second, eight at 4,724, and backend 17 at 7,688, above the limit of 5,000. A line at 2,500 shows the same load by request](./figures/skew.svg)
*Figure 21: All dots have the same 50 connections. What differs is what's inside them. Computed by skew.py.*

```text
$ python3 skew.py
...
busiest: backend 17. Backends with a big client: 9
in 700 of 1,000 orders of arrival at least one backend is over the limit, by chance alone 71%
by hand: small client 35.2/s, 50 small ones 1,759/s, one big and 49 small 4,724/s, two big and 48 small 7,688/s
```

It isn't bad luck. With ten large clients and 40 backends, two of them meet at the same backend in about 71 % of all orders of arrival. By hand: the second large client avoids the first with 39/40, the third the first two with 38/40, and so on. The product of all nine is 0.29.

**How to find it:**

1. Compare requests per second by backend, not connections. If your balancer shows only connections, ask the backends.
2. On the hot backend, count requests by connection or by client. A few will stand out.
3. Close one of the large connections. If the load jumps to another backend, that's the proof.

**What helps**, sorted by how much of it is solved:

| Cure | What it does | When it fails |
|---|---|---|
| Choose by request, on layer 7 | 2,500/s for everybody | requests that differ a hundredfold in work. Then count running requests, not dealt-out ones |
| Clients with connections to several backends | a client of 3,000/s with four connections brings 750/s to each | clients that you don't control |
| End connections after some minutes, at slightly different times | new backends fill up, unlucky pairs don't last | there will be new unlucky pairs. And each new connection costs a handshake |
| More backends | nothing here | always, until connections are opened anew |

<a id="rq-23"></a>
## `RQ-23` Retries, Budgets & Hedges
<!-- Requests & Time |  | When a proxy may ask a second backend, and what stops it from asking too often -->
If a guide is gone, Lucinda asks another one. A proxy can do the same, because it still holds the request. Two questions decide whether it may.

**Can the work have been done already?** If no connection came about, the backend never saw the request, and any repeat is safe. If the connection broke off after the request was sent, nobody knows. HTTP calls a method **idempotent** if doing it twice has the same intended effect as once, such as GET, PUT and DELETE. A proxy must not repeat others by itself, says the standard [[20]](#r20).

| Proxy | Repeats by default | Limit |
|---|---|---|
| NGINX | after an error or a time limit, but not POST once it was sent [[5]](#r5) | all servers of the group once, as long as nothing has gone to the client. `proxy_next_upstream_tries` sets a number [[5]](#r5) |
| HAProxy 3.2 | only if no connection came about [[9]](#r9) | 3 [[9]](#r9) |
| Envoy | nothing, until a route asks for it | a budget can be set. Its defaults: at any moment repeats may be 20 % of the running requests, and always 3 [[21]](#r21) |

**How much extra load can the backends take?** A repeat is harmless when one of 40 backends is gone: 2.5 % more. If all are slow, every request runs into its time limit, and three tries turn 100,000 requests a second into 300,000, at the worst moment. A **budget** counts all repeats together. With 20 % the worst case is 120,000. It must not save up without end: after a quiet day a budget that only counts would allow a storm. So it looks at the running requests, or at the last seconds, or has an upper limit like the purse in [step 3](#by-32). [Retries with Backoff & Jitter](../../../reliability-performance/resilience-patterns/retries-with-backoff-jitter/README.md) goes further.

**A dead backend attracts work.** It refuses at once, so it never has a running request, and "the one with the fewest" is nearly always the dead one. The program in [Build your own](#by-32) shows it: with one of two guides gone, the budget is empty after three children, and 7 of 20 get an error although a guide is free. So repeating isn't enough. The proxy also has to remember who failed, and leave them out for a while.

**Hedging** is the impatient relative: if an answer takes longer than usual, the proxy asks a second backend too and takes whichever comes first. It cuts rare slow answers, and is only for requests that may be done twice.

<a id="rq-24"></a>
## `RQ-24` Drain Deadlines
<!-- Requests & Time |  | How long to wait, and why no deadline fits a chat -->
The last class in courtyard 3 needs half an hour. How long should a proxy wait? That depends on how long its connections live, and here they differ by a factor of a hundred.

![Three curves over ten minutes. After five minutes 5 % of the web pages' connections are open, 61 % of the large downloads, and 97.9 % of the chats](./figures/drain.svg)
*Figure 22: Five minutes are plenty for web pages and nothing for chats. Computed by drain.py, with connections that end by chance. Real ones have more very long ones, so the ends of the curves are too low.*

```text
$ python3 drain.py
still open after                   30 s   5 min     1 h     8 h
web pages, mean 100 s             74.1%    5.0%    0.0%    0.0%
large downloads, mean 10 min      95.1%   60.7%    0.2%    0.0%
chat, mean 4 h                    99.8%   97.9%   77.9%   13.5%
one of 12 proxies holds 83,333 connections
all closed in one second: 83,333 handshakes/s for the other 11, the normal rate is 10,000/s
closed evenly over 300 s: 278/s
```

By hand, for web pages: e^(−300/100) = e^(−3) = 5.0 %.

For chats waiting is no solution. What helps is to **ask them to come back**, spread over the time that you have. If one proxy cuts 83,333 chats in the same second, the other eleven get that many handshakes at once, on top of 10,000 a second. Spread over 300 seconds it's 278 a second, and nobody notices. That needs a client that comes back by itself and picks up where it was, and it needs a random delay, or all come in step.

A client that drops off for another reason, a tunnel or a new Wi-Fi, needs the same ability. So build it into the client first. After that, draining is easy.

<a id="cc-25"></a>
## `CC-25` Cost per Packet, Connection & Request
<!-- The Bill | What reading costs, in time and memory | Nanoseconds for a plate, microseconds for a child, and where they go -->
Bogdan needs five seconds, Lucinda half a minute. How is it with machines? This program measures the pieces on one core: the rule, a look into a table with a million entries, the calculations of a TLS handshake, and passing on and encrypting the bytes of one request.

```text
$ python3 cost.py
per packet      rule from the five numbers        9.9 ns
                find 1 of 1,000,000 entries     132.8 ns
per connection  one signature (P-256)            22.4 us
                two key steps (X25519)           84.8 us
per request     pass on 1,000 bytes               0.9 us
                pass on 29,250 bytes              2.8 us
                seal 29,250 bytes (AES-GCM)       5.5 us, 5.3 GB/s
one request with a tenth of a handshake: 19.9 us, so 50,181 per second and core at best
as many packets by the table in that time: 150
```

Measured on an Apple M1 Max with macOS 27 and OpenSSL 4.1.1, one core, best of five rounds for the first two lines. Network card, TCP and the reading of HTTP are left out.

- **A packet costs a look into memory.** The rule alone takes 9.9 ns. Finding one of a million entries takes 132.8 ns, because the entry isn't in the processor's cache and has to come from main memory. Google gives about 350 ns for what Maglev does with one packet: compare, look up, wrap [[1]](#r1). Taking packets from the card and putting them back is the work of other threads and isn't in that number.
- **A handshake costs a hundred microseconds.** The signature with the site's key and the two steps of the key exchange take 22.4 + 84.8 µs. That's the most expensive single thing a proxy does, and the reason to keep connections open.
- **Encrypting is cheap**, because processors have instructions for it: 5.3 GB/s.

One request needs about 12.6 packets on the way in: itself, 11 acknowledgments for the answer, and its tenth of opening and closing the connection. By Google's number that's 12.6 × 0.35 = 4.4 µs at the node against at least 19.9 µs at the proxy, without its TCP and HTTP. (Two machines, so only the order of size counts.) Or on one machine: while a core does the proxy's part of one request, it could find the entries of 150 packets. That part alone would allow 50,181 requests a second per core, more than any real proxy reaches, because TCP and HTTP are missing.

**Memory** differs more: 320 bytes against 3,200 for the socket alone, plus keys and buffers. A million connections are 320 MB in all nodes together, and 3.2 GB in the proxies. If the proxy also keeps a buffer of 16 KB for each silent connection, it's 19.6 GB. That's why good proxies give buffers back when nothing is happening.

<a id="cc-26"></a>
## `CC-26` Tier Sizing
<!-- The Bill |  | How many machines for 100,000 and for 10 million requests a second -->
How many does it take? The sums come first, then the surprise.

```text
$ python3 sums.py
requests at work at any moment                      500, 12.5 per backend
open client connections                             1,000,000, 83,333 per proxy
busy connections of one proxy to one backend        1.04 on average
all kept ones busy, if 2, 3 or 4 are kept           36%, 10%, 2%
traffic in, bytes of requests                       0.8 Gbit/s
traffic out, bytes of answers                       23.4 Gbit/s, 29 times as much
packets in                                          1.26 million/s, 0.32 per node, 0.42 if one is lost
packets out                                         2.15 million/s, never seen by layer 4 with direct return
layer 4 memory, 320 bytes per connection            320 MB in all, 80 MB per node
layer 7 memory, sockets of 3,200 bytes              3.2 GB in all, 267 MB per proxy
one buffer of 16 KB for each idle connection too    19.6 GB in all
proxy cores for HTTP at 31,875 requests/s each      3.1
the same with 100 times the load
packets in                                          126 million/s = 26 nodes at 5 million/s
traffic out                                         2.34 Tbit/s = 188 proxies at 12.5 Gbit/s
nodes without direct return, both ways to send on   2.42 Tbit/s = 194 nodes
proxy cores for HTTP                                314
```

HAProxy reached 2.04 million requests a second on 64 cores, with small answers and without encryption [[10]](#r10): 2,040,000 / 64 = 31,875 per core. By that number four cores would do for the whole service. With the pieces of the last topic, encryption included, it's still only a handful. So why twelve proxies?

- **What one of them takes along when it dies**: 83,333 connections. With two proxies it would be half a million handshakes at once.
- **One has to be missing at any time**, for a new version or a repair, and a whole data hall may be missing on top.
- **Real proxies do more**: they check rules, write logs, compress, look for attacks. Each of these can cost more than the passing on.
- **An average isn't a peak.**

That's the usual result at this size: the number of machines follows from what may fail, not from the work. With 100 times the load it turns around. Then answers alone are 2.34 Tbit/s. If a proxy with a card of 25 Gbit/s may be half full, that's 188 of them, and the cable decides, not the core.

For the nodes the number of packets counts. Google's Maglev was built to fill a cable of 10 Gbit/s with small packets, 9.06 million a second at 100 bytes [[1]](#r1). With 5 million a second per node 126 million packets need 26 nodes. Without direct return the nodes would have to send on the answers too, 2.42 Tbit/s in both directions together. At 12.5 Gbit/s each that's 194 nodes instead of 26. Then the bytes decide, not the packets.

Nodes don't even need machines of their own. Facebook runs Katran, and Cloudflare runs Unimog, on the same servers that do the work behind it. Unimog takes less than 1 % of the processor there [[19]](#r19)[[22]](#r22).

<a id="rc-27"></a>
## `RC-27` GitHub: Clones That Can't Resume
<!-- Real Cases | Three decisions and what they were made of | Why GitHub built a balancer that remembers nothing -->
**What was at stake.** Whoever fetches a large project from GitHub runs `git clone`, over one connection that can last many minutes. If it's cut, git can't go on where it was, and has to begin again. For years a small set of very large machines with HAProxy had stood in front. In September 2016, after a year of work, GitHub presented what had replaced them, on many ordinary ones [[23]](#r23).

**What would have broken them.** GitHub went through the usual designs and wrote down for each when it cuts connections [[17]](#r17)[[18]](#r18)[[23]](#r23):

| Design | Cuts when |
|---|---|
| Router spreads directly over the proxies | the set of proxies changes, also for planned maintenance |
| IPVS nodes with tables, without exchange | a node comes or goes and the proxies change with it |
| IPVS nodes that exchange their tables | the exchange is late. It needed multicast, which GitHub didn't want to support, and it doubles what must be remembered |

GitHub notes that most who run such a design simply accept broken connections when a node fails or is serviced [[23]](#r23).

**What they built.** Nodes without any memory of connections, and proxies that pass on what isn't theirs: the [second chance](#cs-21). In 2016 it was already in production. In August 2018 GitHub released the nodes' part as open source, GLB Director. At that time GitHub served tens of thousands of requests a second with it [[17]](#r17).

**What it costs.** Only one proxy at a time may be on its way in or out. And in version 1.0.6 the row is chosen by a hash of the sender's address alone [[18]](#r18). So everybody behind the same address, for example a whole company, lands at the same proxy.

In the castle's words: they threw the notebook away, because every desk has its own list, and gave each bus a note: "If they don't know you there, try the other one."

<a id="rc-28"></a>
## `RC-28` Slack: Chats That Never End
<!-- Real Cases |  | Why a new list of servers left old processes running for hours -->
**What people would have seen.** With Slack open, a connection stays open all day, a WebSocket, over which messages arrive at once. At peak times there are millions of them. If one is cut, the program has to connect again [[24]](#r24).

**What happened inside.** HAProxy stood in front and ended these connections. Its list of backends stood in a file. Backends came and went all the time, and every change was written into the file and made with a reload. A reload starts new processes for new connections, and the old ones stay until their connections end. With chats that's many hours.

![Five bars in steps. Each reload starts a new process with a new list, while all earlier ones go on with their old list](./figures/slack.svg)
*Figure 23: After four reloads five generations are running, and four of them send to servers from an old list. Drawn after Slack's description. The number of generations is an example.*

**The cause** was a combination: long connections, a list that changes often, and the way in which Slack changed it on these machines. HAProxy can also take changes while it runs, through its Runtime API. Slack used that for another set of machines, and by its account either way needed extra tools. Here Slack had to end old processes from time to time and limit how often a reload may happen.

**What was changed.** In 2019 Slack decided for Envoy, which gets its list over the network while it runs, without a restart. The new proxies were set up next to the old ones. DNS moved the users over by weight: 10, 25, 50, 75, 100 % in the first regions. Several times they went back because time limits or headers differed. After six months all WebSockets ran over Envoy, by Slack's account without any effect on customers. During that time they paid for double the machines [[24]](#r24).

In the castle's words: the desk shouldn't have to close because a guide has changed.

<a id="rc-29"></a>
## `RC-29` Google Cloud: One File for Everybody
<!-- Real Cases |  | How a damaged rule file turned customers' websites into error pages on November 16, 2021 -->
**What people saw.** On Tuesday, 16 November 2021, from 09:35 Pacific time, websites of Google Cloud customers behind this balancer answered with an error page of Google: 404, not found. The servers behind weren't named as a cause in the report. The balancer in front of them had answered [[25]](#r25).

![Time line. 09:35 a damaged file goes out, 404 answers until 10:08, when the old file is back. Alarm at 09:50. At 11:28 customers may change their settings again](./figures/google.svg)
*Figure 24: The errors lasted 33 minutes. The alarm came after 15. Times from Google's report.*

**What happened inside.** Google's balancer on layer 7 serves many customers. Their rules, which site and path goes where, are gathered and sent out as a file. For six months there had been a fault in that process: if two steps met at an unlucky moment, a damaged file could go out. There were many checks, but the damage happened near the end, after them.

**The bitter part.** An engineer had found the fault four days earlier, on 12 November. By the 13th there were two repairs. A removed the fault itself. B made the balancers refuse a damaged file. Both were rolled out step by step from Monday, because the fault had been there for months and haste seemed the greater risk. B was everywhere by Monday evening. A was within 30 minutes of its end on Tuesday when the fault struck in one of the last unrepaired places. And B didn't help: the file was damaged in another way than in the tests, and passed.

**What was changed.** At 10:08 the last good file was back everywhere. From 10:04 to 11:28 customers couldn't change any rules, so that it couldn't happen again before the repair was confirmed. Google counts 1 hour and 53 minutes in all. It added faster alarms and announced further safeguards.

**What it teaches.** A machine that reads requests needs rules, and with many customers they change all the time. That makes layer 7 the place where one mistake reaches everyone. A check before sending isn't the same as a check on arrival, and a check on arrival has to ask "is this good?", not "does it have the damage I know?" A receiver that keeps its last good file when in doubt is safer than one that takes what comes.

In the castle's words: all desks got the same wrong plan of the tours, and told every child that there's no dungeon.

# Build your own
Three small programs and a fourth that closes the door: Bogdan with a rule, Bogdan with a notebook, Lucinda with four guides, and a download that must survive the evening. They need Python 3.9 or later and nothing else. They only use your own computer, `127.0.0.1`. Save them in one folder under the names above each program (`step1.py`, `step2.py` ...), and run them from there in a terminal, for example with `python3 step1.py`. The second one uses the first, and exercise 3 uses the third.

<a id="by-30"></a>
## `BY-30` Forward by Plate
<!-- Build Your Own | Both kinds, from the first packet to the last | A node in twenty lines that wraps packets and never sees an answer -->
`step1.py`: Bogdan. Forwarding real packets needs special rights. So the packets here are UDP messages that carry their own little header: two bytes for the plate and one that says what kind it is. The rest is real: the node reads only the plate, wraps the message, and the yard answers from the public address, past the node.

```python
# Step 1: Bogdan. He reads the plate, wraps the packet and waves it on. Run: python3 step1.py
import socket, struct, threading

SYN, DATA, RST = 1, 2, 3                                # open a connection, go on with it, "I don't know you"

def udp():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.bind(("127.0.0.1", 0))
    return s

class Yard(threading.Thread):                           # a machine behind the gate. It knows only connections opened here
    def __init__(self, name, street):
        super().__init__(daemon=True)
        self.name, self.street, self.inside, self.known = name, street, udp(), {}
        self.start()

    def run(self):
        while True:
            box = self.inside.recv(2048)                # 6 bytes from Bogdan (who asked), then the packet, untouched
            if len(box) < 9:                            # not from Bogdan
                continue
            client = socket.inet_ntoa(box[:4]), struct.unpack("!H", box[4:6])[0]
            plate, kind = struct.unpack("!HB", box[6:9])
            if kind == SYN:
                self.known[plate] = 0
            if plate in self.known:
                self.known[plate] += 1
                answer = struct.pack("!HB", plate, kind) + f"{self.name}, packet {self.known[plate]}".encode()
            else:
                answer = struct.pack("!HB", plate, RST) + f"{self.name} doesn't know plate {plate}".encode()
            self.street.sendto(answer, client)          # by the back gate: sent from the public address, past Bogdan

class Gate(threading.Thread):                           # layer 4: it reads 2 bytes and never the rest
    def __init__(self, yards, choose):
        super().__init__(daemon=True)
        self.street, self.yards, self.choose, self.seen = udp(), yards, choose, 0
        self.address = self.street.getsockname()

    def run(self):
        while True:
            packet, client = self.street.recvfrom(1400)
            if len(packet) < 3:                         # too short to have a plate
                continue
            self.seen += 1
            yard = self.choose(struct.unpack("!H", packet[:2])[0])
            box = socket.inet_aton(client[0]) + struct.pack("!H", client[1]) + packet
            yard.inside.sendto(box, yard.inside.getsockname())

class Bus:                                              # a client with one connection
    def __init__(self, plate, gate):
        self.plate, self.gate, self.sock = plate, gate, udp()
        self.sock.settimeout(5)

    def ride(self, kind, text=b""):
        self.sock.sendto(struct.pack("!HB", self.plate, kind) + text, self.gate)
        answer, sender = self.sock.recvfrom(2048)
        assert sender == self.gate                      # the client only ever sees the public address
        return "RST: " * (answer[2] == RST) + answer[3:].decode()

def rule(plate, yards):                                 # the remainder: 41 / 4 leaves 1, so yard 1
    return yards[(plate - 1) % len(yards)]

def castle(choose=None, n=4):
    yards = []
    gate = Gate(yards, choose or (lambda plate: rule(plate, yards)))
    yards += [Yard(f"yard {i + 1}", gate.street) for i in range(n)]
    gate.start()
    return gate, yards

if __name__ == "__main__":
    gate, yards = castle()
    for plate in (41, 38, 39):
        bus = Bus(plate, gate.address)
        print(f"plate {plate}:", "  |  ".join([bus.ride(SYN), bus.ride(DATA, b"the dungeon, please"), bus.ride(DATA, b"the tower")]))
    print(f"Bogdan saw {gate.seen} packets come in and 0 answers go out. He remembers nothing")
```

```text
$ python3 step1.py
plate 41: yard 1, packet 1  |  yard 1, packet 2  |  yard 1, packet 3
plate 38: yard 2, packet 1  |  yard 2, packet 2  |  yard 2, packet 3
plate 39: yard 3, packet 1  |  yard 3, packet 2  |  yard 3, packet 3
Bogdan saw 9 packets come in and 0 answers go out. He remembers nothing
```

A yard in these programs is one machine behind the gate, as on Level 2. `Yard.known` is what every server's kernel has: the list of its own connections. `Gate` has no such list. The line `assert sender == self.gate` is direct server return as the client sees it: the answer comes from the address that it asked. Here it's possible because yard and gate share one socket. In a real network it takes the settings of [WP-18](#wp-18). The rule is the scene's own. Real ports aren't spread as evenly as these plates, so real nodes hash first.

<a id="by-31"></a>
## `BY-31` Close a Courtyard
<!-- Build Your Own |  | The same twelve plates as in the scene, with four ways to choose -->
`step2.py`: now courtyard 3 closes while twelve schools are inside. The program knows four ways to go on.

```python
# Step 2: yard 3 closes while 12 schools are inside. How does Bogdan choose now?
# Run: python3 step2.py rule (or: signs, notebook, relief)
import sys
from step1 import DATA, SYN, Bus, castle, rule

def main(way):
    signs, book, closing = {}, {}, set()

    def choose(plate):
        if way in ("notebook", "relief") and plate in book:
            return book[plate]                              # seen before: the same yard as last time
        if way == "rule":                                   # divide by the number of open yards
            yard = rule(plate, [y for y in yards if y not in closing])
        else:                                               # four signs stay, only the sign of a closed yard changes
            yard = rule(plate, yards)
            if yard in closing:
                yard = rule((plate - 1) // len(yards) + 1, [y for y in yards if y not in closing])
        book[plate] = yard
        return yard

    gate, yards = castle(choose)
    buses = [Bus(plate, gate.address) for plate in range(1, 13)]
    first = [bus.ride(SYN).split(",")[0] for bus in buses]
    closing.add(yards[2])                                   # four o'clock
    if way == "relief":
        book.clear()                                        # Svea takes over, and nobody gave her the notebook
    second = [bus.ride(DATA) for bus in buses]
    for plate, a, b in zip(range(1, 13), first, second):
        print(f"plate {plate:>2}: {a}, then {b}")
    lost = sum(b.startswith("RST") for b in second)
    print(f"{lost} of 12 connections broken. A new school, plate 15: {Bus(15, gate.address).ride(SYN)}")
    return lost

if __name__ == "__main__":
    ways = {"rule": 9, "signs": 3, "notebook": 0, "relief": 3}
    if len(sys.argv) != 2 or sys.argv[1] not in ways:
        sys.exit("Say how Bogdan chooses: " + ", ".join(ways))
    assert main(sys.argv[1]) == ways[sys.argv[1]]
```

```text
$ python3 step2.py rule
plate  1: yard 1, then yard 1, packet 2
plate  2: yard 2, then yard 2, packet 2
plate  3: yard 3, then RST: yard 4 doesn't know plate 3
plate  4: yard 4, then RST: yard 1 doesn't know plate 4
plate  5: yard 1, then RST: yard 2 doesn't know plate 5
plate  6: yard 2, then RST: yard 4 doesn't know plate 6
plate  7: yard 3, then RST: yard 1 doesn't know plate 7
plate  8: yard 4, then RST: yard 2 doesn't know plate 8
plate  9: yard 1, then RST: yard 4 doesn't know plate 9
plate 10: yard 2, then RST: yard 1 doesn't know plate 10
plate 11: yard 3, then RST: yard 2 doesn't know plate 11
plate 12: yard 4, then yard 4, packet 2
9 of 12 connections broken. A new school, plate 15: yard 4, packet 1
```

Nine of twelve, as in Figure 6. Only the last line differs for the other three:

```text
$ python3 step2.py signs
...
3 of 12 connections broken. A new school, plate 15: yard 1, packet 1
```

```text
$ python3 step2.py notebook
...
0 of 12 connections broken. A new school, plate 15: yard 1, packet 1
```

```text
$ python3 step2.py relief
...
3 of 12 connections broken. A new school, plate 15: yard 1, packet 1
```

`relief` is the interesting one: the notebook was right, and it's gone. The three that are lost are exactly those that needed it. The other nine are saved by the rule. That's the 6.4 % of [CS-20](#cs-20) in small.

<a id="by-32"></a>
## `BY-32` Requests & Retries
<!-- Build Your Own |  | A proxy that chooses by path, keeps connections, repeats, and has a budget -->
`step3.py`: Lucinda ends the connection. She speaks real HTTP, so you could put a browser in front of her. She knows two tours with two guides each.

```python
# Step 3: Lucinda. She ends the connection, reads every request, chooses a guide, and asks another one if he has gone.
# Run: python3 step3.py one (or: gone, storm)
import sys, threading
from http.client import HTTPConnection, HTTPException
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

TOURS = {"/dungeon": ("Tarik", "Milena"), "/kitchen": ("Fabrice", "Jorun")}     # path -> guides
GONE = OSError, HTTPException                           # refused, too slow, or broken off in the middle of an answer
START, MOST, PRICE = 15, 50, 5                          # the purse for retries: each request puts in 1, a retry takes 5

class Quiet(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"                       # keeps a connection open for the next request
    def log_message(self, *_): pass
    def answer(self, code, text):
        body = text.encode()
        self.send_response(code)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

def serve(handler):
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    server.daemon_threads = True
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server

def guide(name):
    class Guide(Quiet):
        def do_GET(self):
            self.answer(200, f"{name} shows {self.path} to {self.headers.get('X-Forwarded-For', 'nobody')}")
    return serve(Guide)

class Desk:                                             # layer 7
    def __init__(self, guides):
        self.port = {name: server.server_address[1] for name, server in guides.items()}
        self.busy, self.asked = dict.fromkeys(guides, 0), dict.fromkeys(guides, 0)
        self.idle = {name: [] for name in guides}       # open connections that wait for the next request
        self.requests = self.retries = self.opened = 0; self.purse = START
        self.lock = threading.Lock()

    def ask(self, name, path, child):
        with self.lock:
            line = self.idle[name].pop() if self.idle[name] else None
            self.busy[name] += 1; self.asked[name] += 1
        new = line is None
        line = line or HTTPConnection("127.0.0.1", self.port[name], timeout=5)
        try:
            line.request("GET", path, headers={"X-Forwarded-For": child})       # a new request, on the desk's own line
            reply = line.getresponse(); answer = reply.status, reply.read().decode()
            with self.lock: self.idle[name].append(line); self.opened += new
            return answer
        except GONE:
            line.close()
            raise
        finally:
            with self.lock: self.busy[name] -= 1

    def handle(self, path, child):
        names = TOURS.get(path)
        if names is None:
            return 404, "no such tour"
        with self.lock: self.requests += 1; self.purse = min(MOST, self.purse + 1)
        left = list(names)
        while left:
            with self.lock:                             # who has the fewest children? If equal: who was asked least often?
                name = min(left, key=lambda n: (self.busy[n], self.asked[n]))
            try:
                return self.ask(name, path, child)
            except GONE:
                left.remove(name)
                with self.lock:
                    if not left or self.purse < PRICE:
                        break
                    self.retries += 1; self.purse -= PRICE   # GET may be repeated. A purchase may not
        return 502, "no guide"

def front(desk):
    class Front(Quiet):
        timeout = 30                                    # whoever connects and says nothing is let go
        def do_GET(self):
            body = "Content-Length" in self.headers or "Transfer-Encoding" in self.headers
            if body or len(self.headers.get_all("Host", [])) != 1:
                self.close_connection = True            # a body that nobody reads would pass for the next request
                return self.answer(400, "one Host and no body, please")
            self.answer(*desk.handle(self.path, self.client_address[0]))
    return serve(Front)

def main(way, children=20):
    guides = {name: guide(name) for pair in TOURS.values() for name in pair}
    gone = {"one": (), "gone": ("Tarik",), "storm": ("Tarik", "Milena")}[way]
    for name in gone:
        guides[name].shutdown(); guides[name].server_close()
    desk = Desk(guides)
    bus = HTTPConnection("127.0.0.1", front(desk).server_address[1], timeout=5)  # one connection for all children
    codes = []
    for i in range(children):
        bus.request("GET", "/dungeon" if way != "one" or i % 2 else "/kitchen", headers={"X-Forwarded-For": "the king"})
        answer = bus.getresponse(); text = answer.read().decode(); codes.append(answer.status)
        if i < 4: print(answer.status, text)
    print(f"1 connection from outside, {desk.requests} requests, {sum(desk.asked.values())} tries, {desk.retries} retries, "
          f"{desk.opened} connections to guides, {codes.count(200)} good answers")
    return desk, codes

if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in ("one", "gone", "storm"):
        sys.exit("Say what happens: one, gone, storm")
    desk, codes = main(sys.argv[1])
    assert codes.count(200) == {"one": 20, "gone": 13, "storm": 0}[sys.argv[1]] and PRICE * desk.retries <= START + 20
```

```text
$ python3 step3.py one
200 Fabrice shows /kitchen to 127.0.0.1
200 Tarik shows /dungeon to 127.0.0.1
200 Jorun shows /kitchen to 127.0.0.1
200 Milena shows /dungeon to 127.0.0.1
1 connection from outside, 20 requests, 20 tries, 0 retries, 4 connections to guides, 20 good answers
```

One connection from outside, and all four guides had work. That's what a node can't do. The client claims to be "the king", and the guides still see its true address, because the desk writes the header anew. Four connections to the guides served 20 requests. The desk refuses what it can't pass on safely: a request with a body, or without exactly one `Host`. If a guide dies in the middle of an answer, the desk notices that the text is too short, and asks the other one.

Now Tarik goes home without telling anybody:

```text
$ python3 step3.py gone
200 Milena shows /dungeon to 127.0.0.1
200 Milena shows /dungeon to 127.0.0.1
200 Milena shows /dungeon to 127.0.0.1
502 no guide
1 connection from outside, 20 requests, 26 tries, 6 retries, 1 connections to guides, 13 good answers
```

Milena could have taken all 20. But Tarik refuses at once and never has a child. Nobody is ever busy here, so the desk asks the one who was asked least, and after each repeat that's Tarik again. So the first three children cost a repeat each, and then the purse is empty: 15 to start with, 3 put in, 15 taken out. The fourth gets an error. From there on it's a mixture: a failed try makes Milena the next one, and now and then the purse has enough for a repeat. Of the last 17 children 7 get an error. Exercise 3 repairs that.

If both are gone, the budget shows what it's for:

```text
$ python3 step3.py storm
502 no guide
502 no guide
502 no guide
502 no guide
1 connection from outside, 20 requests, 27 tries, 7 retries, 0 connections to guides, 0 good answers
```

20 requests cost 27 tries: 15 + 20 = 35 in the purse, and 35 / 5 = 7 repeats. Without the budget there would be 40 tries. The purse holds 50 at most. So even after a quiet day only 10 repeats are saved up, and after that a fifth of the requests.

<a id="by-33"></a>
## `BY-33` Drain a Download
<!-- Build Your Own |  | Kill, drain and deadline, with the same half-finished download -->
`step4.py`: a download has 3 of 10 pieces when its proxy has to go. The client asks for each piece, so that the result doesn't depend on speed.

```python
# Step 4: five o'clock. A download of 10 pieces has got 3 when its proxy has to go.
# Run: python3 step4.py kill (or: drain, deadline)
import socket, sys, threading

PIECES = 10

class Desk:                                             # sends the next piece when the client asks for it
    def __init__(self):
        self.door = socket.create_server(("127.0.0.1", 0))
        self.door.settimeout(0.02)                      # look up from the door now and then
        self.closing, self.shut = threading.Event(), threading.Event()
        self.address, self.open, self.free = self.door.getsockname(), set(), threading.Condition()
        threading.Thread(target=self.accept, daemon=True).start()

    def accept(self):
        while not self.closing.is_set():
            try: line, _ = self.door.accept()
            except socket.timeout: continue
            line.settimeout(None)
            with self.free: self.open.add(line)
            threading.Thread(target=self.work, args=(line,), daemon=True).start()
        self.door.close(); self.shut.set()

    def work(self, line):
        try:
            for i in range(PIECES):
                if line.recv(1) != b"?": break
                line.sendall(b"%d" % i)
        except OSError: pass
        with self.free:
            self.open.discard(line); line.close(); self.free.notify_all()

    def leave(self, wait):                              # shut the door, wait for those inside, but not forever
        self.closing.set(); self.shut.wait()
        with self.free:
            self.free.wait_for(lambda: not self.open, timeout=wait)
            cut = list(self.open)
        for line in cut: line.shutdown(socket.SHUT_RDWR)
        return len(cut)

def main(way):
    desk, got, result = Desk(), 0, []
    client = socket.create_connection(desk.address, timeout=5)
    def piece():
        try: client.sendall(b"?"); return len(client.recv(1))
        except OSError: return 0
    for _ in range(3): got += piece()
    wait = {"kill": 0, "drain": 30, "deadline": 0.3}[way]
    leaving = threading.Thread(target=lambda: result.append(desk.leave(wait)))
    leaving.start()
    if way != "drain": leaving.join()                   # killed, or a client that sits still until the deadline
    else:
        desk.shut.wait()
        try: socket.create_connection(desk.address, timeout=5); print("a new client got in")
        except OSError: print("a new client: refused here, the gate sends it to another proxy")
    while got < PIECES and piece(): got += 1
    leaving.join()
    print(f"{way}: the download has {got} of {PIECES} pieces, {result[0]} cut off")
    return got

if __name__ == "__main__":
    ways = {"kill": 3, "drain": 10, "deadline": 3}
    if len(sys.argv) != 2 or sys.argv[1] not in ways:
        sys.exit("Say how the desk closes: " + ", ".join(ways))
    assert main(sys.argv[1]) == ways[sys.argv[1]]
```

```text
$ python3 step4.py kill
kill: the download has 3 of 10 pieces, 1 cut off
```

```text
$ python3 step4.py drain
a new client: refused here, the gate sends it to another proxy
drain: the download has 10 of 10 pieces, 0 cut off
```

```text
$ python3 step4.py deadline
deadline: the download has 3 of 10 pieces, 1 cut off
```

In the third run the client says nothing until the deadline has passed, like a chat. Waiting longer wouldn't have helped it. Look at the order in `leave`: shut the door, wait for those inside, cut the rest. What's missing in this toy is the first step of [OP-13](#op-13), telling the ones in front. That's why the new client is refused here instead of being sent elsewhere.

**Break it yourself**: `python3 step2.py rule` and `python3 step4.py kill` are the two mistakes that users notice. The other programs print the tables of Levels 2 and 3: `skew.py`, `walk.py`, `packets.py`, `remap.py`, `drain.py`, `sums.py`, and `cost.py`, which needs a C compiler and OpenSSL.

<a id="by-34"></a>
## `BY-34` Exercises
<!-- Build Your Own |  | Four exercises with answers, from the rule by hand to a plan for a week -->
**1. (easy)** Bogdan's first rule moves 9 of 12 plates when 4 courtyards become 3. How many does it move when 12 proxies become 11, and 40 become 39? Compute it by hand first: when does a number leave the same remainder for n and for n − 1?

<details><summary>Answer</summary>

Among n × (n − 1) numbers in a row only n − 1 keep their remainder. So 1/n stays and 1 − 1/n moves.

`ex1.py`:

```python
# Exercise 1: from n to n - 1 servers, which share of the connections changes its server?
def moved(n):
    plates = range(n * (n - 1) * 100)
    return sum(p % n != p % (n - 1) for p in plates) / len(plates)
for n in (4, 12, 40):
    print(f"{n} to {n - 1}: {moved(n):.1%} move, {1 / n:.1%} have to, {moved(n) - 1 / n:.1%} for nothing")
```

```text
$ python3 ex1.py
4 to 3: 75.0% move, 25.0% have to, 50.0% for nothing
12 to 11: 91.7% move, 8.3% have to, 83.3% for nothing
40 to 39: 97.5% move, 2.5% have to, 95.0% for nothing
```

The more machines there are, the worse the simple rule gets, and the less it would have to move.
</details>

**2. (medium)** Write a function that reads the binary form of the PROXY protocol from [WP-17](#wp-17). It must refuse a cut header, another protocol, and a sender that it doesn't trust.

<details><summary>Answer</summary>

`ex2.py`:

```python
# Exercise 2: read a header of the PROXY protocol, version 2, and refuse everything else.
import socket, struct
def read(data, sender, trusted=("10.40.1.3",)):
    if sender not in trusted: return "refused: a stranger may not say who he is"
    if data[:12] != b"\r\n\r\n\0\r\nQUIT\n" or len(data) < 16: return "refused: no header"
    size = struct.unpack("!H", data[14:16])[0]
    if data[12] != 0x21 or data[13] != 0x11 or size < 12 or len(data) < 16 + size: return "refused: not IPv4 over TCP, or cut off"
    a, b, p, q = struct.unpack("!4s4sHH", data[16:28])
    return f"{socket.inet_ntoa(a)}:{p} wanted {socket.inet_ntoa(b)}:{q}, then {data[16 + size:]!r}"
head = bytes.fromhex("0d0a0d0a000d0a515549540a 2111000c c000020a c6336450 c738 01bb")
print(read(head + b"GET /", "10.40.1.3"))
print(read(head[:20], "10.40.1.3"))
print(read(b"GET / HTTP/1.1\r\n", "10.40.1.3"))
print(read(head, "203.0.113.9"))
```

```text
$ python3 ex2.py
192.0.2.10:51000 wanted 198.51.100.80:443, then b'GET /'
refused: not IPv4 over TCP, or cut off
refused: no header
refused: a stranger may not say who he is
```

The check of the sender comes first. Everything after it is only what somebody claims. This version refuses IPv6, which a real one has to know.
</details>

**3. (medium)** Repair the desk of step 3: with Tarik gone, all 20 children should get their tour.

<details><summary>Answer</summary>

The desk counts failures in a row, and after three it no longer asks that guide as long as somebody else is left.

`ex3.py`:

```python
# Exercise 3: Lucinda remembers who was gone. After 3 failures in a row she doesn't ask that guide again.
import step3
class Desk(step3.Desk):
    failed = {}
    def ask(self, name, path, child):
        if self.failed.get(name, 0) >= 3 and sum(self.failed.get(n, 0) < 3 for n in step3.TOURS[path]):
            name = next(n for n in step3.TOURS[path] if self.failed.get(n, 0) < 3)       # somebody else is left
        try:
            answer = super().ask(name, path, child)
            self.failed[name] = 0
            return answer
        except step3.GONE:
            self.failed[name] = self.failed.get(name, 0) + 1
            raise
step3.Desk = Desk
desk, codes = step3.main("gone")
assert codes.count(200) == 20 and desk.retries == 3
```

```text
$ python3 ex3.py
200 Milena shows /dungeon to 127.0.0.1
200 Milena shows /dungeon to 127.0.0.1
200 Milena shows /dungeon to 127.0.0.1
200 Milena shows /dungeon to 127.0.0.1
1 connection from outside, 20 requests, 23 tries, 3 retries, 1 connections to guides, 20 good answers
```

Three children cost a repeat, the rest go straight to Milena. What's still missing is the way back: a real proxy tries the guide again after a while, with a single request or a health check. And if all have failed, this one still asks them, because perhaps they're only slow.
</details>

**4. (hard)** All 12 proxies need a new version, one after the other. Each holds 83,333 chats with a mean length of 4 hours. How long does it take if you wait until 1 % is left? And how long if each proxy asks 100 clients a second to connect again?

<details><summary>Answer</summary>

e^(−t/4 h) = 0.01, so t = 4 h × ln 100 = 18.4 hours.

`ex4.py`:

```python
# Exercise 4: 12 proxies with 83,333 chats each are replaced one by one. Mean length of a chat: 4 hours.
from math import exp, log
MEAN, EACH = 4 * 3600, 83_333
print(f"wait until 1 % is left: {log(100) * MEAN / 3600:.1f} h per proxy, {12 * log(100) * MEAN / 86_400:.1f} days for 12")
left = EACH * exp(-300 / MEAN)
print(f"wait 5 minutes, then cut: {left:,.0f} chats per proxy are cut")
print(f"ask 100 a second to come back: {EACH / 100 / 60:.0f} minutes per proxy, {12 * EACH / 100 / 3600:.1f} h for 12, nobody is cut")
```

```text
$ python3 ex4.py
wait until 1 % is left: 18.4 h per proxy, 9.2 days for 12
wait 5 minutes, then cut: 81,615 chats per proxy are cut
ask 100 a second to come back: 14 minutes per proxy, 2.8 h for 12, nobody is cut
```

A client that has to come back lands on another proxy, and maybe on one that's still to be replaced. The unlucky ones are asked several times. It gets better if the first proxies are replaced quickly and new connections prefer the new version.
</details>

# Reference
What people mix up, the formulas in one place, the words, and the sources.

<a id="rf-35"></a>
## `RF-35` What People Get Wrong
<!-- Reference | To look things up | Eleven sentences that sound right, and what's true -->
| Sentence | What's true |
|---|---|
| "The balancer spreads the load evenly." | A node spreads connections evenly. The load inside them it can't see |
| "Fewest connections first solves it." | Not for long connections: all backends have 50, and one has four times the work of most others |
| "New backends will take the pressure off." | Only new connections go there. With long ones, nothing happens |
| "Layer 4 is always faster for the user." | By half a millisecond here, of 606. What counts is the distance and whether connections are kept open |
| "NGINX in `stream` mode is like IPVS." | It reads as little, but it ends the connection and opens a second one |
| "With layer 4 the backend always sees the client's address." | If the node also rewrites the sender, or is a TCP proxy, it doesn't |
| "Consistent hashing keeps all connections." | It keeps those of the machines that stay. The connections of the one that leaves need a table or a second chance |
| "If a node has a table, nothing can break." | The table dies with the node. Only a rule that all share survives it |
| "We drain for five minutes, so nobody notices." | True for web pages. Of the chats 98 % are still there |
| "Repeating a request is harmless." | Only if the work can't have been done, or may be done twice. And only within a budget |
| "We need twelve proxies because of the load." | The work here would fit a handful of cores. The number follows from what may fail |

<a id="rf-36"></a>
## `RF-36` Formulas & Glossary
<!-- Reference |  | The sums and the words of this page in one place -->
| To find | Formula | Here |
|---|---|---|
| Requests at work | rate × time | 100,000 × 0.005 = 500 |
| Open connections | new per second × lifetime | 10,000 × 100 = 1,000,000 |
| Moved by the remainder rule, n to n − 1 | 1 − 1/n | 1 − 1/12 = 91.7 % |
| Moved at best | 1/n | 8.3 % |
| Broken with rule and table, node and proxy at once | moved nodes × moved proxies | 75 % × 8.5 % = 6.4 % |
| Still open after t | e^(−t / mean) | e^(−3) = 5 % |
| Two of k large clients meet at one of n backends | 1 − n/n × (n−1)/n × ... × (n−k+1)/n | 71 % for 10 and 40 |
| Largest piece of data inside an envelope | 1,500 − envelope − 40 | 1,440 with 20 bytes |
| Worst load with a budget b | rate × (1 + b) | 120,000 at 20 % |

| Word | Meaning |
|---|---|
| Backend | a server that does the work behind a balancer |
| Direct server return | answers go to the client without passing the node |
| Draining | taking nothing new and finishing what's there |
| ECMP | a router spreads packets over several paths of equal cost, by a hash |
| Five-tuple | two addresses, two ports, protocol: the name of a connection |
| GUE | an envelope with UDP and room for extra notes |
| Idempotent | doing it twice has the same intended effect as once |
| IPVS | the balancer on layer 4 in the Linux kernel |
| MSS | the largest piece of data that a side of a TCP connection wants to get in one packet |
| Pass-through | the encrypted connection is passed on unopened |
| PROXY protocol | a short head that names the client, before the first byte |
| Retry budget | a limit for all repeats together |
| RST | "I don't know this connection" |
| SNI | the site's name in the first TLS message, readable for all |
| Termination | a machine is the end of the client's connection |
| VIP | virtual IP address: a public address that several machines accept |

<a id="rf-37"></a>
## `RF-37` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Eisenbud and others, "Maglev: A Fast and Reliable Software Network Load Balancer", *NSDI* 2016 [link](https://www.usenix.org/system/files/conference/nsdi16/nsdi16-paper-eisenbud.pdf) | `read` |
| <a id="r2"></a>2 | Wikimedia, *Wikitech: LVS*, opened 30 December 2026 [link](https://wikitech.wikimedia.org/wiki/LVS), and *Liberica* [link](https://wikitech.wikimedia.org/wiki/Liberica) | `read` |
| <a id="r3"></a>3 | Tarreau, *The PROXY protocol, versions 1 and 2*, HAProxy 3.2 [link](https://www.haproxy.org/download/3.2/doc/proxy-protocol.txt) | `read` |
| <a id="r4"></a>4 | NGINX, *Module ngx_http_upstream_module*, opened 30 December 2026 [link](https://nginx.org/en/docs/http/ngx_http_upstream_module.html) | `read` |
| <a id="r5"></a>5 | NGINX, *Module ngx_http_proxy_module*, opened 30 December 2026 [link](https://nginx.org/en/docs/http/ngx_http_proxy_module.html) | `read` |
| <a id="r6"></a>6 | AWS, *Edit target group attributes for your Network Load Balancer*, opened 30 December 2026 [link](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/edit-target-group-attributes.html) | `read` |
| <a id="r7"></a>7 | AWS, *Edit target group attributes for your Application Load Balancer*, opened 30 December 2026 [link](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/edit-target-group-attributes.html) | `read` |
| <a id="r8"></a>8 | NGINX, *Core functionality*, `worker_shutdown_timeout`, opened 30 December 2026 [link](https://nginx.org/en/docs/ngx_core_module.html) | `read` |
| <a id="r9"></a>9 | HAProxy 3.2, *Configuration Manual*, `retries`, `retry-on`, `hard-stop-after` [link](https://docs.haproxy.org/3.2/configuration.html) | `read` |
| <a id="r10"></a>10 | Tarreau, "HAProxy Forwards Over 2 Million HTTP Requests per Second on a Single Arm-based AWS Graviton2 Instance", 8 April 2021 [link](https://www.haproxy.com/blog/haproxy-forwards-over-2-million-http-requests-per-second-on-a-single-aws-arm-instance) | `read` |
| <a id="r11"></a>11 | Linux, *IP Sysctl*, `arp_ignore`, `arp_announce`, `rp_filter` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/Documentation/networking/ip-sysctl.rst) | `read` |
| <a id="r12"></a>12 | Linux 6.18, `net/netfilter/ipvs/ip_vs_proto_tcp.c`, `tcp_timeouts` and `tcp_conn_schedule` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/netfilter/ipvs/ip_vs_proto_tcp.c) | `read` |
| <a id="r13"></a>13 | AWS, *Network Load Balancers*, connection idle timeout, opened 30 December 2026 [link](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/network-load-balancers.html) | `read` |
| <a id="r14"></a>14 | Linux 6.18, `net/netfilter/ipvs/ip_vs_core.c` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/netfilter/ipvs/ip_vs_core.c) | `read` |
| <a id="r15"></a>15 | Linux 6.18, `Documentation/networking/ipvs-sysctl.rst`, `sync_threshold`, `pmtu_disc`, `expire_nodest_conn` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/Documentation/networking/ipvs-sysctl.rst) | `read` |
| <a id="r16"></a>16 | Olteanu, Agache, Voinescu, Raiciu, "Stateless Datacenter Load-balancing with Beamer", *NSDI* 2018 [link](https://www.usenix.org/system/files/conference/nsdi18/nsdi18-olteanu.pdf) | `read` `exp` |
| <a id="r17"></a>17 | Julienne, "GLB: GitHub's open source load balancer", 8 August 2018 [link](https://github.blog/engineering/infrastructure/glb-director-open-source-load-balancer/) | `read` |
| <a id="r18"></a>18 | GitHub, *glb-director* 1.0.6, `glb-hashing.md` [link](https://raw.githubusercontent.com/github/glb-director/v1.0.6/docs/development/glb-hashing.md), `gue-header.md` [link](https://raw.githubusercontent.com/github/glb-director/v1.0.6/docs/development/gue-header.md) and `second-chance-design.md` [link](https://raw.githubusercontent.com/github/glb-director/v1.0.6/docs/development/second-chance-design.md) | `read` |
| <a id="r19"></a>19 | Wragg, "Unimog - Cloudflare's edge load balancer", 9 September 2020 [link](https://blog.cloudflare.com/unimog-cloudflares-edge-load-balancer/) | `read` |
| <a id="r20"></a>20 | RFC 9110, *HTTP Semantics*, 2022, section 9.2.2 [link](https://www.rfc-editor.org/rfc/rfc9110.txt) | `read` |
| <a id="r21"></a>21 | Envoy 1.40.2, *Circuit breakers (proto)*, `RetryBudget` [link](https://www.envoyproxy.io/docs/envoy/v1.40.2/api-v3/config/cluster/v3/circuit_breaker.proto) | `read` |
| <a id="r22"></a>22 | Shirokov, Dasineni, "Open-sourcing Katran, a scalable network load balancer", 22 May 2018 [link](https://engineering.fb.com/2018/05/22/open-source/open-sourcing-katran-a-scalable-network-load-balancer/) | `read` |
| <a id="r23"></a>23 | Williams, Julienne, "Introducing the GitHub Load Balancer", 22 September 2016 [link](https://github.blog/engineering/infrastructure/introducing-glb/) | `read` |
| <a id="r24"></a>24 | van der Steldt, Kumari, "Migrating Millions of Concurrent Websockets to Envoy", *Slack Engineering*, 15 March 2021 [link](https://slack.engineering/migrating-millions-of-concurrent-websockets-to-envoy/) | `read` |
| <a id="r25"></a>25 | Google Cloud, *Incident report: Global: Experiencing Issue with Cloud networking*, 16 November 2021 [link](https://status.cloud.google.com/incidents/6PM5mNd43NbMqjCZ5REh) | `read` |
| <a id="r26"></a>26 | Linux 6.18, `net/netfilter/ipvs/ip_vs_mh.c` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/netfilter/ipvs/ip_vs_mh.c), and `ip_vs_ctl.c`, `last_weight` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/netfilter/ipvs/ip_vs_ctl.c) | `read` |
| <a id="r27"></a>27 | *ipvsadm(8)*, manual page, Arch Linux, opened 30 December 2026 [link](https://man.archlinux.org/man/ipvsadm.8.en) | `read` |
| <a id="r28"></a>28 | RFC 9000, *QUIC: A UDP-Based Multiplexed and Secure Transport*, 2021, section 5.1 [link](https://www.rfc-editor.org/rfc/rfc9000.txt) | `read` |
| <a id="r29"></a>29 | Facebook, *Katran*, `USAGE.md`, opened 30 December 2026 [link](https://raw.githubusercontent.com/facebookincubator/katran/d84f57067e4f9cea4629550c9d48c35eb37e0e7f/USAGE.md) | `read` |
| <a id="r30"></a>30 | NGINX, *Module ngx_stream_ssl_preread_module*, opened 31 December 2026 [link](https://nginx.org/en/docs/stream/ngx_stream_ssl_preread_module.html) | `read` |
| <a id="r31"></a>31 | RFC 4271, *A Border Gateway Protocol 4 (BGP-4)*, 2006, section 10 [link](https://www.rfc-editor.org/rfc/rfc4271.txt) | `read` |
| <a id="r32"></a>32 | *ip-route(8)*, Linux manual page, `advmss`, opened 31 December 2026 [link](https://man7.org/linux/man-pages/man8/ip-route.8.html) | `read` |
| <a id="r33"></a>33 | Linux 6.18, `net/netfilter/ipvs/ip_vs_xmit.c`, `decrement_ttl` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/netfilter/ipvs/ip_vs_xmit.c) | `read` |
