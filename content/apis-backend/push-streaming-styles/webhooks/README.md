<!-- ENG-14.06 | deep | L -->
# Webhooks
`ENG-14.06` [Backend & APIs](../../README.md) › API Contracts › Push & Streaming Styles · about 92 minutes

A webhook is a call that a platform makes to your server when something has happened: an order is paid, a parcel is on its way, a colleague has changed a file. You don't ask again and again, you're told. That sounds simple, and it is, until you call 9,000 servers that belong to other people. Some are closed, some are slow, some hear you twice, and one gives you a number that rings inside your own building. After this page you can receive such calls without doing anything twice, and you can build the side that makes them.

**Needs**: [POST](../../http-methods/post/README.md), [Idempotency](../../correctness-patterns/idempotency/README.md). **Leads to**: [Webhook Signatures & Retries](../../developer-facing-apis/webhook-signatures-retries/README.md), [Event Contracts](../../contract-design/event-contracts/README.md), [Server-Side Request Forgery](../../../security/web-vulnerabilities/server-side-request-forgery/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Harbor Office</a></td><td>Why 396 calls can carry less news than eleven</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Sanna's Knee</a></td><td>How one person who won't hang up keeps the news from ten others</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Second Van</a></td><td>Why Runa must call again, and how Bo makes sure that it does no harm</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Number of the Lock Gate</a></td><td>What happens when a stranger leaves a number that rings inside your own building</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">Paid Order</a></td><td>Where you used this today, and the words that the page needs</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 21 minutes</td></tr>
    <!-- The Call -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Call</h3>
    <h8>From a phone number to a request</h8></td>
    <td nowrap><code>EV-06</code></td><td><a href="#ev-06">Registering an Endpoint</a></td><td>How a shop tells the platform where, and about what, it wants to be called</td></tr>
    <tr><td nowrap><code>EV-07</code></td><td><a href="#ev-07">Request Format</a></td><td>Which eight lines and 368 bytes tell a shop that an order is paid</td></tr>
    <tr><td nowrap><code>EV-08</code></td><td><a href="#ev-08">Fat vs Thin Payloads</a></td><td>Whether to say everything on the phone or only "please call the harbor"</td></tr>
    <!-- The Receiver -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Receiver</h3>
    <h8>Bo's side</h8></td>
    <td nowrap><code>RE-09</code></td><td><a href="#re-09">Acknowledge First</a></td><td>Why "got it" comes before the work, and what must come before "got it"</td></tr>
    <tr><td nowrap><code>RE-10</code></td><td><a href="#re-10">Duplicate Deliveries</a></td><td>Why no sender in the world can promise you exactly one call</td></tr>
    <tr><td nowrap><code>RE-11</code></td><td><a href="#re-11">Out-of-Order Events</a></td><td>What to do when "canceled" arrives before "paid"</td></tr>
    <!-- The Sender -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Sender</h3>
    <h8>Runa's side</h8></td>
    <td nowrap><code>SC-12</code></td><td><a href="#sc-12">Answers & What They Mean</a></td><td>What the sender does after 200, 302, 410, 429, 500 and after silence</td></tr>
    <tr><td nowrap><code>SC-13</code></td><td><a href="#sc-13">Retry Schedule & Disabling</a></td><td>How late the news comes after six closed hours, and when to stop calling</td></tr>
    <tr><td nowrap><code>SC-14</code></td><td><a href="#sc-14">Webhooks, Polling & Streams</a></td><td>Which one fits a customer with 5 or with 5 million events a day</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 42 minutes</td></tr>
    <!-- One Call -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>One Call</h3>
    <h8>Fifteen seconds with a clock</h8></td>
    <td nowrap><code>SM-15</code></td><td><a href="#sm-15">Lost Answer in Slow Motion</a></td><td>What the slip and the notebook say at each moment while an answer gets lost</td></tr>
    <tr><td nowrap><code>WI-16</code></td><td><a href="#wi-16">Real Deliveries, Line by Line</a></td><td>Where GitHub, Stripe and Standard Webhooks put the ID, the type and the time</td></tr>
    <!-- The Tray -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Tray</h3>
    <h8>Tables, claims and leases</h8></td>
    <td nowrap><code>ST-17</code></td><td><a href="#st-17">Event & Delivery Tables</a></td><td>Which rows are written together, and what goes wrong if the event isn't among them</td></tr>
    <tr><td nowrap><code>ST-18</code></td><td><a href="#st-18">Claiming the Next Slip</a></td><td>Why the obvious query gets a thousand times slower when one shop is dead</td></tr>
    <tr><td nowrap><code>ST-19</code></td><td><a href="#st-19">Leases & Killed Workers</a></td><td>What happens to a slip in the hand of a worker that no longer exists</td></tr>
    <!-- The Lines -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Lines</h3>
    <h8>One bad shop among 9,000</h8></td>
    <td nowrap><code>IS-20</code></td><td><a href="#is-20">Slow Endpoints</a></td><td>Why a closed door costs nothing and a patient listener costs everything</td></tr>
    <tr><td nowrap><code>IS-21</code></td><td><a href="#is-21">Shared Queue vs Endpoint Limits</a></td><td>How late 8,999 healthy shops get their news while the biggest one is silent</td></tr>
    <tr><td nowrap><code>IS-22</code></td><td><a href="#is-22">Time Limit That Isn't One</a></td><td>How a shop keeps a connection for 4 seconds although the limit is 0.5</td></tr>
    <!-- The Lock Gate -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Lock Gate</h3>
    <h8>Numbers that lead inside</h8></td>
    <td nowrap><code>SE-23</code></td><td><a href="#se-23">Blocked Address Ranges</a></td><td>Fifteen ways to write an address inside, and a list of forbidden words that stops two</td></tr>
    <tr><td nowrap><code>SE-24</code></td><td><a href="#se-24">DNS Rebinding</a></td><td>Why an address that was checked a millisecond ago can be another one now</td></tr>
    <tr><td nowrap><code>SE-25</code></td><td><a href="#se-25">Redirects & Egress Proxies</a></td><td>What a redirect does to a checked call, and where companies put the check in the end</td></tr>
    <tr><td nowrap><code>SE-26</code></td><td><a href="#se-26">Endpoint Verification</a></td><td>How a handshake keeps a prankster from sending your calls to somebody else</td></tr>
    <!-- For the Customer -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>For the Customer</h3>
    <h8>Tools that save both sides a phone call</h8></td>
    <td nowrap><code>CU-27</code></td><td><a href="#cu-27">Delivery Log & Local Testing</a></td><td>What Bo's developer needs to see at three in the morning</td></tr>
    <tr><td nowrap><code>CU-28</code></td><td><a href="#cu-28">Recovery Surge</a></td><td>How the events of six hours return without knocking the shop over again</td></tr>
    <tr><td nowrap><code>CU-29</code></td><td><a href="#cu-29">Event List & Reconciliation</a></td><td>How a board at the quay finds the news that no call has ever brought</td></tr>
    <!-- Capacity -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Capacity</h3>
    <h8>The bill for ten million calls a day</h8></td>
    <td nowrap><code>CA-30</code></td><td><a href="#ca-30">Capacity Arithmetic</a></td><td>Rows, bytes and connections, the five formulas, and what breaks first at ten times that</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What Sanna's knee looks like in a real report</h8></td>
    <td nowrap><code>RC-31</code></td><td><a href="#rc-31">WorkOS, September 10, 2025</a></td><td>How one customer's outage delayed the webhooks of all</td></tr>
    <tr><td nowrap><code>RC-32</code></td><td><a href="#rc-32">GitHub, October 21, 2018</a></td><td>How five million waiting events were saved, and 200,000 of them thrown away</td></tr>
    <tr><td nowrap><code>RC-33</code></td><td><a href="#rc-33">Five Platforms & a Dead Endpoint</a></td><td>What GitHub, Stripe, Shopify and Slack do if your server is down over a weekend</td></tr>
    <tr><td nowrap><code>RC-34</code></td><td><a href="#rc-34">GitLab, 2018 to 2019</a></td><td>How the same gate had to be closed four times in sixteen months</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 15 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Six steps</h8></td>
    <td nowrap><code>BY-35</code></td><td><a href="#by-35">Call, Tray & Notebook</a></td><td>From a call that gets lost to a notebook that turns two calls into one parcel</td></tr>
    <tr><td nowrap><code>BY-36</code></td><td><a href="#by-36">Kill a Worker</a></td><td>Three ways to die in the middle of a call, and what the shop notices of them</td></tr>
    <tr><td nowrap><code>BY-37</code></td><td><a href="#by-37">Switchboard</a></td><td>One rule of one line that saves ten shops from Sanna's knee</td></tr>
    <tr><td nowrap><code>BY-38</code></td><td><a href="#by-38">Lock Gate</a></td><td>Five addresses, two callers, and a gate that opens for one of them</td></tr>
    <tr><td nowrap><code>BY-39</code></td><td><a href="#by-39">Exercises</a></td><td>From an old message to a board at the quay</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Looking things up</h8></td>
    <td nowrap><code>RF-40</code></td><td><a href="#rf-40">Common Mistakes</a></td><td>Which beliefs about webhooks are wrong, and why</td></tr>
    <tr><td nowrap><code>RF-41</code></td><td><a href="#rf-41">Glossary</a></td><td>Terms with their place at the harbor</td></tr>
    <tr><td nowrap><code>RF-42</code></td><td><a href="#rf-42">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A harbor, a telephone and a lot of fish. No computer needed.

<a id="id-01"></a>
## `ID-01` Harbor Office
<!-- The Idea | A scene | Why 396 calls can carry less news than eleven -->
Runa sits in the office of a small harbor. Eleven fishmongers in the town are waiting for the same boat, the Solveig. As soon as she's in, each of them wants to send a van, because the first fish on the counter sells best.

![The white harbor master's office of North Berwick, with a window full of notices and lobster pots in front of the wall](./figures/harbor-office.jpg)
*Figure 1: An office like Runa's. Everything that happens at the quay is known here first. The question is how the town gets to know it. Photo: Bob Jones, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0), [source](https://commons.wikimedia.org/wiki/File:Harbour_Master%27s_Office,_North_Berwick_-_geograph.org.uk_-_2566677.jpg). Scaled down.*

In the past, Runa's phone rang all morning. Each of the eleven fishmongers called *her*, every ten minutes. "Is the Solveig in?" "No." From six in the morning until ten to twelve that makes 36 calls each, 396 in all, and the answer was no every time. The Solveig came in at noon.

One day Runa turns it around: "Give me your number. I'll phone *you* when she's in." Now her phone is quiet all morning. At noon she makes eleven calls, and each one is news.

![Three pictures. Bo asks Runa whether the Solveig is in, 396 calls get the answer no. Runa asks for his number and writes a list. At noon she phones eleven people and says the Solveig is in](./figures/asking.svg)
*Figure 2: The same news, once fetched and once brought. Runa's list of numbers is the whole invention.*

**Before, eleven people called one. Now one calls eleven, and only when there's news.** That's the idea of this page, and it's finished here. The rest is about the telephones of a real town. When the fishmongers phoned Runa, *they* had to dial again if nobody picked up. Now that's her problem, eleven times.

<a id="id-02"></a>
## `ID-02` Sanna's Knee
<!-- The Idea |  | How one person who won't hang up keeps the news from ten others -->
Sanna is the first name on the list. She picks up at once, and she's glad to hear a voice.

![Four pictures. At 12:00 Runa has eleven people to call and starts with Sanna. At 12:01 Sanna talks about her knee. At 12:40 she's still talking and ten people wait. In his shop, Bo tells a customer that there is no fresh fish yet](./figures/knee.svg)
*Figure 3: Nobody did anything wrong. Sanna was friendly, Runa was polite, and ten shops have no fish.*

A closed shop would have been better. If Bo is at lunch and nobody picks up, Runa hears it ring, puts the phone down and writes a slip for her tray: "Bo, again in five minutes." That costs her half a minute. Sanna costs her forty, and she never says the one thing that Runa needs, "got it".

So Runa buys a small switchboard with four lines and makes two rules. **No call takes longer than two minutes**, whatever is being said. And **nobody ever has two of her lines**, or on a day with four boats all four would end up with Sanna.

![Runa sits at a box with four lines. One goes to Sanna for two minutes, three go to Bo and two others who say got it. In the tray lies a slip: Sanna, again at 12:07](./figures/four-lines.svg)
*Figure 4: Sanna can still talk about her knee. She now does it on one line, for two minutes, and then she's a slip in the tray like everybody who didn't say "got it".*

The slips have times on them. The first says "in five minutes", the next one "in half an hour", the one after that "in two hours". Somebody who didn't pick up twice is probably not just in the back room.

<a id="id-03"></a>
## `ID-03` Second Van
<!-- The Idea |  | Why Runa must call again, and how Bo makes sure that it does no harm -->
Bo hears the news and shouts "got it!" In the same moment the line breaks.

![Four pictures. Bo hears that the Solveig is in and sends a van. He says got it, but Runa hears nothing. Five minutes later she calls again. Bo sends a second van for one load of fish](./figures/second-van.svg)
*Figure 5: Runa hears the same silence as if Bo had never picked up. So she does the right thing, and the right thing sends a second van.*

Could Runa simply not call again? Then a shop that really didn't hear her gets no fish. A second call is annoying, a missing one is worse, so she calls again. The cure lies with Bo, and it has two parts. Runa gives every piece of news a number of its own, and uses the same number when she has to call again. Bo writes the number into a notebook **before** he says "got it", and sends the van after that.

![Three pictures. Runa says news 417, Bo writes 417 into his notebook. The line breaks again. Five minutes later Runa calls again, and Bo answers: 417, I have it, got it](./figures/notebook.svg)
*Figure 6: The line still breaks, and Runa still calls twice. But the notebook knows the number, and there's one van.*

If you remember one sentence of this page for the day when you *receive* such calls, take this one: **write it down, say "got it", then work.**

**News can overtake each other, too.** On another day Runa has two messages for Bo. At eleven: "The Solveig is late." He doesn't pick up, and he doesn't at five past and at twenty-five to twelve either, so the slip says "again in two hours". At noon: "The Solveig is in!" This time he hears her. At twenty-five to two the old slip is due, and she reads out: "The Solveig is late." If Bo believes the last thing he heard, he calls his van back. The notebook doesn't help here, because these are two different pieces of news with two different numbers. So Runa also counts what she has to say about each boat: "Solveig, first news: late", "Solveig, second news: in".

![Three pictures. At eleven Runa calls with the Solveig's first news, late, and nobody picks up. At noon she calls with the second news, in, and Bo sends the van. At twenty-five to two she reads out the old slip, first news, late, and Bo answers that he already knows the second](./figures/overtaking.svg)
*Figure 7: The old slip isn't a repetition, it's news that Bo has never heard. Only the count tells him that it's older than what he knows.*

<a id="id-04"></a>
## `ID-04` Number of the Lock Gate
<!-- The Idea |  | What happens when a stranger leaves a number that rings inside your own building -->
A stranger comes to the window: "I have a shop as well. My number is 12." Runa writes it down. At noon she dials 12.

![Runa sits inside the harbor, in a dashed frame. She dials 12, the number on the new card. It is the extension of the lock gate, a machine, which says: it rang, so I open. The stranger stands outside the frame](./figures/lock-gate.svg)
*Figure 8: From outside, nobody can dial 12. The stranger didn't have to. He let Runa do it, because she sits inside.*

12 isn't a shop. It's an extension in the harbor's own telephone system, and at the other end hangs the motor of the lock gate. Whoever built it thought: "Only we can dial this number, so it needs no password." The phone rings, the gate opens.

So Runa has one more rule. Before she dials, she looks where the number really leads. If it's inside the harbor, she doesn't dial.

![Two pictures. Runa looks up number 12 in the harbor's directory and finds: inside, lock gate. She doesn't dial and puts the card aside](./figures/gate-cure.svg)
*Figure 9: The name on the card doesn't matter, and what the stranger said doesn't either. What counts is where the line ends. She looks each time, because the directory can change.*

<a id="id-05"></a>
## `ID-05` Paid Order
<!-- The Idea |  | Where you used this today, and the words that the page needs -->
You buy a teapot in Bo's web shop and pay by card. Bo's shop doesn't move the money, a big platform does that for thousands of shops. When the money has arrived, the platform's computer calls the computer of Bo's shop: "Order paid." That call is the webhook. Bo's computer writes it down, says "got it", and prints the label for your parcel. (Sanna has a web shop as well. Her computer picks up, and then takes ages to say anything.)

```mermaid
sequenceDiagram
    participant Y as You
    participant P as Platform<br/>(Runa)
    participant B as Bo's shop<br/>(Bo's computer)
    Y->>P: pay for the teapot
    Note over P: money has arrived,<br/>event 417
    P->>B: 417: order paid
    Note over B: writes 417 down
    B->>P: got it
    Note over B: now packs the parcel
```
*Figure 10: The arrow in the middle is the webhook. Usually shops ask platforms. Here the platform speaks first.*

| Word on this page | At the harbor | In plain words |
|---|---|---|
| **Event** | the Solveig is in | something that has happened, with a number of its own |
| **Endpoint** | a telephone number on Runa's list | the address at which a shop's computer wants to be called |
| **Delivery** | one slip: this news for this shop | the task of telling one event to one endpoint, until it's done |
| **Attempt** | one phone call | one try. A delivery can need several |
| **Acknowledgment** | "got it" | the short answer that ends the delivery |
| **Timeout** | the two minutes | how long the caller listens before hanging up |
| **Event ID** | news 417 | the number by which the receiver spots a repeated call |
| **Version** | "Solveig, second news" | a count for each thing. It tells old news from new |
| **Internal address** | extension 12 | a number that only works from inside the caller's own network |

**Where the picture stops being true.** Runa knows Bo's voice, and Bo knows hers. A computer hears no voice: anybody can call Bo's shop and claim to be the platform, so real calls carry a seal, the *signature*. Runa has four lines, a platform has a hundred or many more. And a boat comes in once, while an order goes on changing: paid, packed, canceled. That's why news overtaken by other news is rarer at the harbor than in a computer.

**Where you've met it.** The mail "we've received your payment", a moment after you paid. The message in your team's chat when somebody changes a document. The door of a rented flat that knows your code as soon as the booking is made. Behind each of them, one company's computer may have called another's, without being asked.

**In one breath.** All morning the shops used to call the harbor: "Is the boat in?" Now the shops leave their number and stop calling. The harbor calls them, once, when the boat is there. A webhook is the same between two computers: you leave an address, and you get called when something has happened. The caller has to live with every phone in town: closed ones, slow ones, broken lines, false numbers. And the one who's called writes the news down first, says "got it", and works afterwards, because the same news may come twice.

How does a computer do that for 9,000 shops and ten million calls a day?

# Level 2: How it works
The harbor grows. Runa is now a system of programs called **Orchard Events**, a part of Orchard, a fictional platform for online shops. It makes 116 calls a second, to 9,000 shops. Bo and Sanna each have a server.

| Word | Meaning |
|---|---|
| **Server** | a computer, or a program on it, that waits for requests and answers them |
| **HTTP** | the language of the web: a request goes one way, an answer comes back |
| **URL** | the address in a request, such as `https://hooks.bo.example/orchard` |
| **`POST`** | the kind of request that brings something. A webhook is a `POST` |
| **Header** | one line about the message, name and value, in front of the content |
| **Body** | the content of the message |
| **JSON** | a way to write data as text: `{"type":"order.paid"}` |
| **Status code** | the number at the start of an answer. 200 to 299, short **2xx**, means "got it". **3xx**: "I've moved, ask at this other address", a *redirect*. **4xx**: "your request is wrong". **5xx**: "something broke on my side" |
| **Connection** | the open line between two programs. It costs memory on both sides as long as it's open |
| **Table, row** | how a database keeps things: a slip is a row in the table of slips |
| **Primary key** | the column that tells the rows apart. The database refuses a second row with the same value |
| **Transaction** | several changes in a database that happen together or not at all |
| **Worker** | a program that takes the next task, does it, and takes the next one |

![The order service hands an event to the dispatcher. The dispatcher puts one slip per shop into the table of slips. Workers take what is due and send POST requests to Sanna's server, Bo's server and 8,998 others](./figures/parts.svg)
*Figure 11: The harbor office as programs. The order service only says what has happened. Everything that can go wrong with a shop stays to the right of the tray.*

One event goes this way:

1. The **order service** marks the order as paid and writes down the event, in one transaction.
2. The **dispatcher** looks up which endpoints want this kind of event, and puts one slip per endpoint into the table. A slip is a *delivery*.
3. A **worker** takes a slip that's due and sends the `POST`. It skips shops that already have 10 calls open, and it also looks where the address leads, and calls nothing inside Orchard.
4. A 2xx within ten seconds: the slip is done. Anything else, or silence: a later time goes on the slip, and it's back in the tray.

## Reference sender
| Parameter | Value | Origin |
|---|---|---|
| Endpoints | 9,000 shops | set |
| Deliveries | 10 million a day = 116 a second on average, 289 in the busiest minutes (2.5 times) | set, calc |
| The biggest shop | 10 % of all deliveries = 1 million a day = 11.6 a second. An average one of the others gets 1,000 a day | set, calc |
| A normal call | 200 ms from dialing to 2xx | set |
| Limit for a call | 10 s, everything included | set, the same as GitHub's [[1]](#r1) |
| Open connections | at most 100, and at most 10 to one shop | set |
| Pauses after a failure | 5 s, 5 min, 30 min, 2 h, 5 h, 10 h, 14 h, 20 h, 24 h = 10 attempts | the example schedule of Standard Webhooks [[2]](#r2) |
| Lease: how long one worker may keep a slip. If it hasn't written a result by then, another worker may take the slip | 20 s, twice the limit | set |
| Event `order.paid` | 368 B with the whole order, 121 B with its number only | calc, `capacity.py` |
| Events and slips are kept | 30 days | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

Runa had four lines, two minutes for a call, and one line per person. Here it's 100 connections, 10 seconds, and 10 per shop: with so many lines, a fair share is more than one.

Her 5 minutes, 30 minutes and 2 hours are in the list of pauses. A computer puts one more call in front, after five seconds, because a broken line often works again at once.

<a id="ev-06"></a>
## `EV-06` Registering an Endpoint
<!-- The Call | From a phone number to a request | How a shop tells the platform where, and about what, it wants to be called -->
Before Runa can call, somebody has to leave a number. Bo does that once, with a request to Orchard's API (the address at which programs can ask Orchard for something), or by filling in a form:

```http
POST /v1/webhook_endpoints HTTP/1.1
Host: api.orchard.example
Content-Type: application/json

{"url":"https://hooks.bo.example/orchard","events":["order.paid","order.canceled"]}
```

The answer is `201 Created` with an ID for the endpoint and a **secret**, a long random text that only Bo and Orchard know. Orchard will seal every call with it.

- **Only the events that you need.** Stripe advises the same: extra events, or simply "all of them", put strain on your server for nothing [[3]](#r3).
- **`https`, never `http`.** The body contains what your customers bought.
- **One URL per purpose.** If the warehouse and the bookkeeping both want to know, they get an endpoint each. Then a broken bookkeeping doesn't cause second calls to the warehouse.
- **Only public addresses.** Orchard refuses a URL that leads into its own network, extension 12, and looks again before every single call. [How that check is made](#se-23) is harder than it sounds.
- **The secret isn't part of the URL.** URLs end up in logs, in screenshots and in the lists of other programs.

**calc**: with two endpoints, one event makes two deliveries. They fail, repeat and end independently of each other.

<a id="ev-07"></a>
## `EV-07` Request Format
<!-- The Call |  | Which eight lines and 368 bytes tell a shop that an order is paid -->
Here's Runa's call as Bo's server really gets it. The program `request.py` builds it, seal included:

```text
$ python3 request.py
POST /orchard HTTP/1.1
Host: hooks.bo.example
User-Agent: Orchard-Events/1
Content-Type: application/json
Webhook-Id: evt_5C8W2NTR
Webhook-Timestamp: 1773480414
Webhook-Signature: v1,znSz4D3MMJ1QYbyVWUCxF2nUD6DfeTBxdWmjKQDGjVU=
Content-Length: 368

{"id":"evt_5C8W2NTR","type":"order.paid","created_at":"2026-03-14T09:26:54Z","data":{"version":7
,"order":{"id":"ord_7Q2M9KX4","status":"paid","currency":"EUR","total":12990,"items":[{"sku":"MU
G-01","quantity":2,"unit_price":2495},{"sku":"TEAPOT-03","quantity":1,"unit_price":6500},{"sku":
"TEA-12","quantity":1,"unit_price":1500}],"created_at":"2026-03-14T09:26:53Z"}}}

258 B of headers + 368 B of body = 626 B
```

(The body is one long line. The program breaks it every 96 letters so that it fits on the page.)

| Line | At the harbor | Why it's there |
|---|---|---|
| `POST /orchard` | the phone rings | The path is Bo's choice. Orchard only knows the URL |
| `Webhook-Id` | "news 417" | The same on every attempt. Bo's notebook needs it |
| `Webhook-Timestamp` | the time of this *call* | Seconds since 1970. New on every attempt |
| `Webhook-Signature` | Runa's voice | The seal: a short code computed from ID, time, body and secret. If one letter changes, the code no longer fits, and without the secret nobody can compute a new one |
| `"type"` | "she's in", "she's late" | Bo decides by this word what to do |
| `"created_at"` | when she came in | The time of the *event*. Hours can lie between the two times |
| `"version":7` | "Solveig, second news" | How many times this order has changed. It tells old news from new |

The three `Webhook-` lines follow **Standard Webhooks**, an open rule that several platforms agreed on so that receivers don't have to learn a new form for each of them [[2]](#r2). [RE-09](#re-09) shows how Bo checks the seal. More about it, and about its relatives with two keys, belongs to [Webhook Signatures & Retries](../../developer-facing-apis/webhook-signatures-retries/README.md). For this page one sentence is enough: **a receiver that doesn't check the signature ships goods to anybody who knows its URL.**

Sources: [[2]](#r2)

<a id="ev-08"></a>
## `EV-08` Fat vs Thin Payloads
<!-- The Call |  | Whether to say everything on the phone or only "please call the harbor" -->
Runa can say "the Solveig is in, with 300 kg of cod, 80 of plaice and two crates of crab". Or just "news about the Solveig, please ask". The first is a *fat* payload (content), the second a *thin* one. In a thin event, `data` is only `{"version":7,"order":"ord_7Q2M9KX4"}`, and Bo's server then asks Orchard's API for the order.

| | Fat, 368 B | Thin, 121 B |
|---|---|---|
| Work for the receiver | none, everything is there | one more request to the API, and a key for it |
| How old is what you act on? | as old as the event. After an outage that can be days | as fresh as your question |
| Order of the calls | matters: an old call brings an old state | hardly matters: every call leads to the present state |
| If the URL is wrong or the log is read by others | they see the order | they see a number |
| Load for the platform | 3.68 GB of bodies a day | 1.21 GB, and up to 116 extra questions a second |
| Good for | logs, audits: "what was true at that moment?" | acting on it: "what's true now?" |

**calc**: Orchard's API answers 1,500 questions about orders a second. If every thin event leads to one more, that's 116 / 1,500 = 7.7 % more. If all shops came back from an outage at once and asked, it would be a flood, so the platform still has to limit its pace.

Stripe offers both and calls them *thin* and *snapshot* events. For new integrations it recommends the thin ones, and the snapshot ones for other people's tools that expect the complete object [[4]](#r4). Standard Webhooks leaves the choice open, reminds you that there are forms in between, and recommends less than 20 kB [[2]](#r2). GitHub sends fat events, and doesn't send one at all if it's larger than 25 MB [[5]](#r5).

A good middle way is what Figure 5 needed: number, type, ID and *version* always, plus the two or three fields that nearly everybody asks for.

Sources: [[2]](#r2)[[4]](#r4)[[5]](#r5)

<a id="re-09"></a>
## `RE-09` Acknowledge First
<!-- The Receiver | Bo's side | Why "got it" comes before the work, and what must come before "got it" -->
Write it down, say "got it", then work. On Bo's side that's four steps, and their order is everything:

```python
def on_webhook(headers, raw_body):
    if not signature_is_good(headers, raw_body, SECRETS): return 401      # 1. who's calling?
    event = json.loads(raw_body)
    db.execute("INSERT INTO notebook (id, body) VALUES (%s, %s) ON CONFLICT (id) DO NOTHING",
               (event["id"], raw_body))                          # 2. write it down ...
    db.commit()                                                  #    ... for good: without this line it's gone after a crash
    return 200                                                   # 3. got it
# 4. another program reads the notebook and packs parcels
```

**The first line** is the one that's most often written wrong, so here it is in full, from `seal.py`:

```python
def seal(secret, number, when, raw_body):
    key = base64.b64decode(secret.removeprefix("whsec_"))
    return "v1," + base64.b64encode(hmac.new(key, f"{number}.{when}.".encode() + raw_body, hashlib.sha256).digest()).decode()

def signature_is_good(headers, raw_body, secrets, now=None, tolerance=300):
    """raw_body: the bytes exactly as they came. secrets: Bo's own ones for this URL, two of them during a change."""
    number, when, seals = (headers.get("Webhook-" + name) or "" for name in ("Id", "Timestamp", "Signature"))
    if not (when.isascii() and when.isdigit() and len(when) <= 12): return False
    if abs((time.time() if now is None else now) - int(when)) > tolerance: return False      # too old, or from the future
    good = False
    for secret in secrets:
        right = seal(secret, number, when, raw_body).encode()
        for one in seals.split(" "): good |= hmac.compare_digest(right, one.encode())        # takes the same time for each wrong seal
    return good
```

- **What's signed** is the event's number, the time of the call and the body, joined by dots. The key is what stands behind `whsec_`, decoded from base64 [[2]](#r2).
- **The body is taken as bytes, before anything reads it as JSON.** Many web frameworks hand over an object that's already been read. Written again, it has other spaces, and the seal no longer fits.
- **The time is checked in both directions.** Five minutes is what Stripe's libraries allow too [[3]](#r3). It works because each attempt gets a new time and a new seal. The notebook catches what's played again within the five minutes.
- **Two secrets during a change.** The sender puts two seals into the line, or Bo accepts two secrets, until both sides have the new one.
- **`compare_digest` and not `==`**, which stops at the first wrong letter and so tells a patient stranger how far they've got.

```text
$ python3 seal.py
the real call                                       good
one digit of the total changed                      401
the JSON read and written again                     401
another event number                                401
the real call, played again 6 minutes later         401
a clock that is 6 minutes ahead                     401
no seal at all                                      401
the secret of another shop                          401
secret is being changed, Bo knows only the old one  good
secret is being changed, Bo knows only the new one  good
```

If Bo runs several shops, each with an endpoint of its own, the *path* that was called decides which secret counts, never a field in the body.

Look at the two ways to get the order wrong:

- **Work first, then answer.** Printing a label takes 12 seconds today, because the parcel service is slow. Runa listens for 10. She hangs up, calls again, and the work begins a second time. The [program of Build your own](#by-35) does it: five calls, five parcels, and the slip says "failed" in the end.
- **Answer first, then write it down.** Bo says "got it" and drops the phone. If his server stops between the two, the event is gone: Runa has crossed him off.

So the 200 is a promise: *I have it, you may forget it.* It doesn't mean that the parcel is packed. If the work fails later, that's Bo's own problem, with his own repetitions. He can't ask Runa for another call by answering late.

Shopify gives a receiver five seconds, Slack three, and both advise to put the event into a queue (a line of tasks for later) and to answer at once [[6]](#r6)[[7]](#r7).

Sources: [[2]](#r2)[[3]](#r3)[[6]](#r6)[[7]](#r7)

<a id="re-10"></a>
## `RE-10` Duplicate Deliveries
<!-- The Receiver |  | Why no sender in the world can promise you exactly one call -->
Bo's van left twice because Runa couldn't tell "he didn't hear me" from "I didn't hear him". A computer has the same trouble. After ten seconds of silence, the sender knows nothing about the shop.

| The sender's rule | What happens when the answer gets lost | Name |
|---|---|---|
| Call once, never again | sometimes the shop never hears it | *at most once* |
| Call again until you hear 2xx | sometimes the shop hears it twice | *at least once* |

There's no third row. Every webhook system that repeats calls belongs to the second one, so the notebook isn't an extra, it's a part of the receiver. The primary key of its table does the work: the database refuses a second row with the same ID, also when both calls arrive in the same millisecond.

Four details decide whether it holds:

- **The ID comes from the event, not from the attempt.** GitHub's `X-GitHub-Delivery` stays the same if you ask for a redelivery [[1]](#r1). Stripe's `evt_` number does too.
- **The notebook is older than the last possible repetition.** Orchard repeats for 75.6 hours, and shops can ask for events of the last 30 days. So Bo keeps the numbers for more than 30 days.
- **Two platforms can use the same number.** If one server hears several of them, the key is the platform *and* the event's ID.
- **Two events can mean the same.** Stripe says that in some cases it creates two separate events for one thing, and advises to compare the type and the ID of the object as well [[3]](#r3). Be careful with that rule: `parcel.sent` may truly happen twice for one order, with two parcels.

If the work itself goes to another company, such as "charge this card", the notebook protects only your half. The other half is an *idempotency key*, a word that you send along with your request so that the other company does it only once, however often you ask. The event's ID is a good one. [Idempotency](../../correctness-patterns/idempotency/README.md) tells how that works on their side.

Sources: [[1]](#r1)[[3]](#r3)

<a id="re-11"></a>
## `RE-11` Out-of-Order Events
<!-- The Receiver |  | What to do when "canceled" arrives before "paid" -->
"The Solveig is late" reached Bo after "the Solveig is in". With orders it happens every day, because each delivery has its own slip and its own bad luck:

```mermaid
sequenceDiagram
    participant O as Orchard
    participant B as Bo's server
    O--xB: version 7: paid<br/>(attempt 1, no answer)
    Note over O: again in 5 s
    O->>B: version 8: canceled
    B->>O: 200
    O->>B: version 7: paid<br/>(attempt 2)
    B->>O: 200
    Note over B: paid or canceled?
```
*Figure 12: Both calls are honest, and the second one is old. A server that believes the last call packs a parcel for a canceled order.*

| What Bo's program does | "canceled" comes before "paid" | "new address" comes before "paid" |
|---|---|---|
| packs whenever it hears `order.paid` | packs, **wrong** | packs, right |
| the same, but ignores calls with a smaller version | doesn't pack, right | **doesn't pack, wrong**: "paid" was the older call |
| keeps the newest *state*, and packs if it says "paid" and there's no parcel yet | right | right |
| asks the API for the present state each time | right | right |

The second row looks like the cure and isn't. The version says which *state* is the newest. It doesn't say that an older piece of news may be ignored. So don't act on the news, act on the state: "this order is paid, and there's no parcel, so pack one." For the third row every event must carry the whole state, like the fat one above. The fourth works with thin events too, at the price of one request each. Two calls can also arrive at the same moment, so the database has to decide and not the program: store a state only `WHERE version < ` the new one, and make the order the key of its first parcel. The table is the output of [exercise 1](#by-39). Stripe says plainly that it doesn't guarantee the order, and warns against sorting by `created`: it counts whole seconds, so two events can have the same [[3]](#r3).

**Can't the sender keep the order?** It could make one call at a time per shop and never overtake. Then one event that Bo's server can't digest stops all the news behind it, for 75 hours. Some systems offer that for groups, such as all events of one order. For most shops, late news about one order is better than none about all of them. [Message Ordering](../../../distributed-systems/delivery-guarantees/message-ordering/README.md) has the general case.

Sources: [[3]](#r3)

<a id="sc-12"></a>
## `SC-12` Answers & What They Mean
<!-- The Sender | Runa's side | What the sender does after 200, 302, 410, 429, 500 and after silence -->
Runa understands one sentence: "got it". Bo's server can say much more, and most of it means the same to the sender: not yet.

| The sender hears | What it does | Because |
|---|---|---|
| `200` to `299` | done | That's the promise "I have it" |
| `301`, `302`, other 3xx | failure, no following | [A redirect can lead inside](#se-25). Stripe treats it as a failure, Shopify too [[3]](#r3)[[6]](#r6). Slack follows up to two [[7]](#r7) |
| `410 Gone` | switches the endpoint off | "Never call this number again." Standard Webhooks recommends it [[2]](#r2) |
| `429` "too many", or `503` "overloaded" | waits as many seconds as the header `Retry-After` says, with all slips of this shop | the shop is there and can't keep up |
| other 4xx | failure, tries again | `401` and `404` are often a mistake in the shop's last release, repaired an hour later |
| other 5xx | failure, tries again | |
| connection refused | failure, tries again | The cheapest one: known after one round trip |
| nothing for 10 s | failure, tries again | **The dearest one**: a connection was busy for ten seconds |

**Who decides that 400 is final?** In ordinary calls, a 4xx means "don't repeat, the request is wrong" ([4xx Client Errors](../../http-status-codes/4xx-client-errors/README.md)). Here the request was made by a program that's the same for 9,000 shops, and the server at fault is the one that's answering. So the sender repeats it all the same.

The body of the answer isn't needed. Orchard reads the status and the headers, because `Retry-After` is one of them, at most 1 kB together, and closes the connection.

Sources: [[2]](#r2)[[3]](#r3)[[6]](#r6)[[7]](#r7)

<a id="sc-13"></a>
## `SC-13` Retry Schedule & Disabling
<!-- The Sender |  | How late the news comes after six closed hours, and when to stop calling -->
Runa's slips say five minutes, half an hour, two hours. The pauses grow, because a shop that's been closed for an hour is probably closed for a few more, and because calling a broken server all the time doesn't mend it. Why pauses should grow, and why each one is made a little longer or shorter by chance (so that 1,000 shops that failed together don't all get called in the same second), is told in [Retries with Backoff & Jitter](../../../reliability-performance/resilience-patterns/retries-with-backoff-jitter/README.md). Here's what the schedule does to a shop. The first table says how long after the event each attempt comes. The second one is for a shop that was closed for some time and opens again: how much later the oldest news arrives, and how long it takes until half of all news, and 90 of 100, are there.

```text
$ python3 schedule.py
attempt  after
      1   0:00:00
      2   0:00:05
      3   0:05:05
      4   0:35:05
      5   2:35:05
      6   7:35:05
      7  17:35:05
      8  31:35:05
      9  51:35:05
     10  75:35:05

Outage of   the oldest news comes   half of all have come   90 of 100 have come
 0.25 h      0:20:05 later         0:22:29 later           0:28:30 later
    1 h      1:35:05 later         0:24:54 later           1:54:00 later
    6 h      1:35:05 later         1:59:59 later           4:24:00 later
   24 h      7:35:05 later         4:42:27 later          11:36:00 later
```

(Counted from the event, without the seconds that the attempts take themselves.)

**One row by hand.** Bo's server is down for six hours, from the moment of the event. The attempt after 2:35:05 fails, the next one comes after 7:35:05. So the news arrives 7:35:05 − 6:00:00 = 1:35:05 after he's back (**calc**).

![A graph with teeth like a saw. The wait after the reopening against the length of the outage. After 6 hours of outage it is 1 hour 35 minutes. After 7.6 hours it jumps to 10 hours](./figures/late.svg)
*Figure 13: Being back a minute before an attempt or a minute after it makes a difference of ten hours. The jumps continue to the right, up to 24 hours. After 75.6 hours there are no more attempts. Computed by schedule.py.*

Read the third column too. In an outage of six hours, new events come in all the time, and each has a schedule of its own. Half of them arrive within 1:59 hours of the reopening, and one in ten needs more than 4:24 hours. A shop that's back at noon is still getting the morning's orders at five in the afternoon. That's why a good sender doesn't rely on the schedule alone: it [notices that a shop is back](#cu-28), and it lets the shop ask.

**When to stop calling.** Some numbers are dead for good. The shop has closed, the developer has left, and nobody has told Runa. Without a rule she'd phone them for years.

Orchard's rule has three parts:

1. **When.** No 2xx for five days in a row, although there were attempts. Count days, not calls: the biggest shop collects 100 failures in nine seconds.
2. **Whom.** A mail to the shop's owner after one day, and again when the endpoint is switched off. Not through the webhook, for obvious reasons.
3. **How back.** One button "on again", after a test call has had a 2xx. The events of the last 30 days are still there, and [the shop can fetch them](#cu-29).

Two details:

- **"Failed" is a state, not an end.** A slip whose tenth attempt has failed stays in the table with its reason, so that it can be sent again by hand.
- **The rule needs a protection against yourself.** If *your* network has a bad day, all 9,000 endpoints look dead. So nothing is switched off if more than a few percent would go on the same day.

What the big platforms do is very different, from "never repeats" to "deletes your registration after four hours". [RC-33](#rc-33) puts them side by side.

**calc**: 1 million deliveries a day are 11.6 a second, and 100 / 11.6 = 8.6 s.

Sources: [[2]](#r2)

<a id="sc-14"></a>
## `SC-14` Webhooks, Polling & Streams
<!-- The Sender |  | Which one fits a customer with 5 or with 5 million events a day -->
The morning with 396 calls wasn't stupid. Asking again and again is called *polling*, and it has two strengths that Runa's calls don't have: the fishmonger decides when, and nobody has to be able to call *him*.

**calc**: if all 9,000 shops ask every 10 seconds "anything new?", Orchard gets 9,000 / 10 = 900 questions a second, and most answers are no. Asking once a minute makes 150 a second, and the news is 30 seconds old on average. The calls themselves are 116 a second.

An **open stream** is the third way: the customer's program opens a connection and simply keeps it, and the platform sends each event through it.

| | Webhook | Polling a list | Open stream ([SSE](../server-sent-events/README.md), [WebSocket](../websockets/README.md)) |
|---|---|---|---|
| Who opens the connection | the platform | the customer | the customer, and it stays open |
| The customer needs | a public server with a certificate | any program, also behind a router at home | a program that runs all the time |
| Delay | a fraction of a second | up to one interval | a fraction of a second |
| Nothing happens for an hour | costs nothing | costs every question | costs an open connection |
| Customer is down | slips, repetitions, late news | it asks again from where it stopped | it connects again, and needs a list for the gap |
| Who carries the trouble | the platform | the customer | both |

- **5 events a day**: webhook. Polling every 10 seconds would ask 8,640 times for five answers.
- **5 million a day** = 58 a second, all day long: polling a list, 100 events at a time, is one question every 1.7 seconds and gives an order and a pace that the customer chooses. Webhooks would be 58 separate calls a second.
- **When money or goods depend on it**: both. The webhook is quick, and a nightly question to the list finds what never came. [CU-29](#cu-29) shows how.

The best webhook systems don't choose: every event also stands on a list that can be read. The call says "now", the list says "all".

**In one breath.** A sender writes down one slip per event and shop, tries until it hears a 2xx, waits longer after each failure, and gives up at some point. A receiver checks the seal, writes the number down, answers, and works afterwards.

What does it take to do that 116 times a second, if one shop holds the line, a worker dies in the middle, and somebody registers the address of your own database?

# Level 3: Under the hood
A sender of webhooks is a queue whose workers wait for strangers. This level follows one call by its clock, then looks at the tray, the lines, the numbers that lead inside, and the days on which it went wrong.

| For engineers | Value | Origin |
|---|---|---|
| One way through the internet | 40 ms | set |
| One write that's safe on disk | 3 ms | set |
| Orchard's API answers a question about an order | 5 ms, plus the way | set |
| A worker looks into the tray | 20 ms after a slip is due | set |
| New connection with encryption (TCP and TLS 1.3) | 2 round trips = 160 ms | calc |
| Measurements | Apple M1 Max, macOS, Python 3.9, PostgreSQL 17 | `claim.py` |

<a id="sm-15"></a>
## `SM-15` Lost Answer in Slow Motion
<!-- One Call | Fifteen seconds with a clock | What the slip and the notebook say at each moment while an answer gets lost -->
This is Bo's second van again, with programs in place of people. The order was paid a moment ago, and the clock starts when its slip is written. The shop hears the news, the "got it" gets lost, and the platform calls once more. This time Bo has his notebook.

![Slow motion in eleven steps. The slip is taken, the POST reaches Bo's server, the ID goes into the notebook, the answer 200 gets lost, after ten seconds the worker gives up, five seconds later the same event comes again, the notebook knows it, and the slip becomes delivered](./figures/lost-answer.svg)
*Figure 14: For 15 seconds the two sides disagree. The shop knows that it has the event, and the sender doesn't. Times computed by timeline.py from the set values.*

```text
$ python3 timeline.py
     time  what happens                                    the slip says
  0.000 s  the dispatcher has committed event and slip     waiting, attempts 0
  0.023 s  a worker takes the slip                         sending, attempts 1, lease 20 s
  0.183 s  connection and encryption stand, POST goes out  the same
  0.223 s  Bo's server has the event                       the same
  0.226 s  it's in the notebook, 200 goes back             the same
  0.246 s  the answer gets lost                            the same
 10.023 s  10 s are over, the worker hangs up              the same
 10.026 s  it writes: no answer                            waiting, attempts 1, next in 5 s
 15.049 s  a worker takes the slip again                   sending, attempts 2, lease 20 s
 15.249 s  Bo's server has the event again                 the same
 15.252 s  the number is in the notebook, 200 goes back    the same
 15.292 s  the worker hears 200                            the same
 15.295 s  it writes: delivered                            delivered, attempts 2
```

**calc**: 20 ms until a worker looks + 3 ms to take the slip + 160 ms for the connection + 40 ms for the way = 223 ms from the slip to Bo's server.

- **Bo loses nothing.** He had the event after 0.223 s, and his parcel didn't wait for the second call.
- **The slip is wrong for five seconds**, from the "no answer" at 10.026 s to the end: "no answer" is what the sender *heard*, not what happened. Never show it to a customer as "your server didn't get it".
- **The limit starts with the connection**, not with the `POST`. Otherwise a server that's slow to open would get its time on top.

<a id="wi-16"></a>
## `WI-16` Real Deliveries, Line by Line
<!-- One Call |  | Where GitHub, Stripe and Standard Webhooks put the ID, the type and the time -->
Three platforms bring the same four things and put them in three different places. This is GitHub's example from its documentation, an issue that was opened [[5]](#r5):

```http
POST /payload HTTP/1.1
X-GitHub-Delivery: 72d3162e-cc78-11e3-81ab-4c9367dc0958
X-Hub-Signature: sha1=7d38cdd689735b008b3c702edd92eea23791c5f6
X-Hub-Signature-256: sha256=d57c68ca6f92289e6987922ff26938930f6e66a2d161ef06abdf1859230aa23c
User-Agent: GitHub-Hookshot/044aadd
Content-Type: application/json
Content-Length: 6615
X-GitHub-Event: issues
X-GitHub-Hook-ID: 292430182
X-GitHub-Hook-Installation-Target-ID: 79929171
X-GitHub-Hook-Installation-Target-Type: repository

{"action":"opened","issue":{"url":"https://api.github.com/repos/octocat/Hello-World/issues/1347","number":1347, ...
```

And this is the frame of an event of Stripe, shortened from its documentation. The object in the middle has about 30 more lines [[4]](#r4):

```json
{
  "id": "evt_1NG8Du2eZvKYlo2CUI79vXWy",
  "object": "event",
  "api_version": "2019-02-19",
  "created": 1686089970,
  "data": { "object": { "id": "seti_1NG8Du2eZvKYlo2C9XMqbR0x", "object": "setup_intent" } },
  "type": "setup_intent.created"
}
```

| | GitHub | Stripe | Standard Webhooks |
|---|---|---|---|
| Event ID | header `X-GitHub-Delivery` | `id` in the body | header `webhook-id` |
| Type | header `X-GitHub-Event`, plus `action` in the body | `type` in the body | `type` in the body |
| Time of the call | not in the example | `t=` inside `Stripe-Signature` | header `webhook-timestamp` |
| Seal | `X-Hub-Signature-256` | `v1=` inside `Stripe-Signature` | `webhook-signature` |
| Shape of the content | the version isn't named in the example | `api_version` says which one | left to the platform |

- **An ID that only stands in a header gets lost easily**, for example when a program puts just the body into its queue. Store the headers with it.
- **`Content-Length: 6615` for one opened issue.** A fat event is as large as its object, not as large as its news.
- **`api_version` matters for years.** A fat event has the shape that was current when the endpoint was set up. [Event Contracts](../../contract-design/event-contracts/README.md) deals with changing it.

Sources: [[2]](#r2)[[3]](#r3)[[4]](#r4)[[5]](#r5)

<a id="st-17"></a>
## `ST-17` Event & Delivery Tables
<!-- The Tray | Tables, claims and leases | Which rows are written together, and what goes wrong if the event isn't among them -->
Runa writes "Solveig, 12:00" into her log in the same moment in which she notes the landing. If she did it later, a coffee could come between.

| The program does | Then it stops, or the order is undone | The shop |
|---|---|---|
| commits the order, then sends the event | after the commit | never hears of a paid order |
| sends the event, then commits the order | before the commit | packs a parcel for an order that doesn't exist |
| **writes order and event in one transaction, sends later** | anywhere | hears it, perhaps late, perhaps twice |

The second row does harm without any crash, too. A quick shop asks the API for the order and has its answer 85 ms after the call (**calc**: 40 ms for the question, 5 to look, 40 for the answer). If the transaction is still open, it reads "not paid" and may throw the event away as an error. If the event is about something that the same transaction creates, it gets a `404`.

The third row is the *transactional outbox*. How the event gets from the database of the orders to another one is told in [Transactional Outbox](../../../distributed-systems/transaction-protocols/transactional-outbox/README.md). In Orchard two databases are involved, so there are two transactions:

1. In the database of the **orders**: the order becomes `paid`, and the event gets its row.
2. In the database of **Orchard Events**: the event is copied, with its ID as the key, and one slip per endpoint is written. If the copy comes twice, the key refuses the second one.

The slips and the shops look like this in PostgreSQL. It's the first half of `tray.sql`, and [the next topic](#st-18) needs the second table:

```sql
-- The tray of Orchard Events in PostgreSQL 17: slips, one row per shop, and four functions
CREATE TABLE deliveries (
  id           bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
  event_id     text NOT NULL,
  endpoint_id  int  NOT NULL,
  state        text NOT NULL DEFAULT 'waiting',   -- waiting, sending, delivered, failed
  attempts     int  NOT NULL DEFAULT 0,
  next_at      timestamptz DEFAULT now(),         -- when it's due
  lease_until  timestamptz,                       -- until when a worker may keep it
  heard        text,                              -- 200, 503, "no answer"
  UNIQUE (event_id, endpoint_id)                  -- one slip per event and shop
);
CREATE INDEX due_by_shop ON deliveries (endpoint_id, next_at) WHERE state = 'waiting';
CREATE INDEX leased      ON deliveries (lease_until)          WHERE state = 'sending';

CREATE TABLE lanes (                              -- one row per shop
  endpoint_id  int PRIMARY KEY,
  open         int NOT NULL DEFAULT 0 CHECK (open BETWEEN 0 AND 10),   -- calls at this moment
  next_at      timestamptz                        -- when its first waiting slip is due, empty if none waits
);
CREATE INDEX next_lane ON lanes (next_at) WHERE open < 10;   -- a full shop isn't in this index at all
```

```mermaid
stateDiagram-v2
    [*] --> waiting: event is written
    waiting --> sending: taken
    sending --> delivered: 2xx
    sending --> waiting: no 2xx,<br/>or lease over
    sending --> failed: tenth attempt
    failed --> waiting: sent again by hand
    delivered --> [*]
```
*Figure 15: The life of a slip. "Lease over" is the arrow that's easy to forget: the worker that had the slip has died, so nobody else will ever end the state "sending". [ST-19](#st-19) is about it.*

`UNIQUE (event_id, endpoint_id)` is the quiet hero. The dispatcher may run twice, on two machines, after a crash, and there's still one slip.

<a id="st-18"></a>
## `ST-18` Claiming the Next Slip
<!-- The Tray |  | Why the obvious query gets a thousand times slower when one shop is dead -->
"Which slip is due next?" is the question that the workers ask all day. In PostgreSQL several of them can ask at once, because `FOR UPDATE SKIP LOCKED` jumps over rows that somebody else holds. The manual itself names queues as its purpose [[8]](#r8).

The rule "at most 10 lines per shop" makes the question harder: *the next one that's due, but not of a shop that's full*. Now imagine that the biggest shop has been dead for six hours. It gets 11.6 new slips a second. Ten connections that each wait ten seconds make one attempt a second. So 10.6 slips a second are left over, and after six hours 229,000 of them are due, all older than everybody else's.

With one index, sorted by time, the database walks past each of them before it finds a slip that it may take. `claim.py` builds this situation in a real PostgreSQL 17:

```text
$ python3 claim.py
a delivered slip takes 169 bytes, table and indexes
the next slip of a healthy shop    middle of 10    pages of 8 KB
one index by time, skip the full     23.642 ms         2,772
first the shop, then its slip         0.017 ms             9
with the one index, one session finds 42 slips a second
```

The last line is 1,000 ms divided by the time for one question. One database session finds 42 slips a second that way, and 116 are needed. So the rule that protects the other shops from the dead one has moved the trouble from the lines into the database.

**The cure is to ask in two steps**: first which *shop* is next, then which of its slips. That's what the table `lanes` is for. A shop with ten open calls isn't in its index at all, so nobody walks past it. The second half of `tray.sql` is the whole tray, in four functions:

```sql
-- A new slip. The second copy of an event changes nothing.
CREATE FUNCTION add_slip(event text, shop int) RETURNS void LANGUAGE plpgsql AS $$ BEGIN
  INSERT INTO deliveries (event_id, endpoint_id) VALUES (event, shop) ON CONFLICT DO NOTHING;
  IF FOUND THEN INSERT INTO lanes (endpoint_id, next_at) VALUES (shop, now())      -- also for a shop that's new
    ON CONFLICT (endpoint_id) DO UPDATE SET next_at = least(lanes.next_at, now()); END IF;
END $$;

-- First the shop, then its slip. Whoever holds the shop's row is the only one who changes its slips.
CREATE FUNCTION claim() RETURNS SETOF deliveries LANGUAGE plpgsql AS $$ DECLARE shop int; slip deliveries; BEGIN
  SELECT endpoint_id INTO shop FROM lanes WHERE open < 10 AND next_at <= now()
    ORDER BY next_at LIMIT 1 FOR UPDATE SKIP LOCKED;
  IF NOT FOUND THEN RETURN; END IF;
  UPDATE deliveries SET state = 'sending', attempts = attempts + 1, lease_until = now() + interval '20 s'
    WHERE id = (SELECT id FROM deliveries WHERE endpoint_id = shop AND state = 'waiting' AND next_at <= now() ORDER BY next_at LIMIT 1)
    RETURNING * INTO slip;
  UPDATE lanes SET open = open + CASE WHEN slip.id IS NULL THEN 0 ELSE 1 END,
    next_at = (SELECT min(next_at) FROM deliveries WHERE endpoint_id = shop AND state = 'waiting') WHERE endpoint_id = shop;
  IF slip.id IS NOT NULL THEN RETURN NEXT slip; END IF;
END $$;

-- What was heard. again = the pause until the next attempt, or empty: then new_state is the end. False: the slip belongs to somebody else by now.
CREATE FUNCTION finish(slip bigint, attempt int, answer text, new_state text, again interval) RETURNS boolean LANGUAGE plpgsql AS $$ DECLARE shop int; BEGIN
  SELECT endpoint_id INTO shop FROM deliveries WHERE id = slip;
  PERFORM 1 FROM lanes WHERE endpoint_id = shop FOR UPDATE;
  UPDATE deliveries SET state = CASE WHEN again IS NULL THEN new_state ELSE 'waiting' END, heard = answer, next_at = now() + again, lease_until = NULL
    WHERE id = slip AND attempts = attempt AND state = 'sending';
  IF NOT FOUND THEN RETURN false; END IF;
  UPDATE lanes SET open = open - 1, next_at = least(next_at, now() + again) WHERE endpoint_id = shop;
  RETURN true;
END $$;

-- Every few seconds: slips of dead workers go back into the tray, and the shop gets its line back.
CREATE FUNCTION reap() RETURNS int LANGUAGE plpgsql AS $$ DECLARE shop int; n int; total int := 0; BEGIN
  FOR shop IN SELECT DISTINCT endpoint_id FROM deliveries WHERE state = 'sending' AND lease_until < now() ORDER BY 1 LOOP
    PERFORM 1 FROM lanes WHERE endpoint_id = shop FOR UPDATE;
    UPDATE deliveries SET state = 'waiting', next_at = now(), heard = 'worker died', lease_until = NULL
      WHERE endpoint_id = shop AND state = 'sending' AND lease_until < now();
    GET DIAGNOSTICS n = ROW_COUNT;
    UPDATE lanes SET open = open - n, next_at = least(next_at, now()) WHERE endpoint_id = shop AND n > 0;
    total := total + n;
  END LOOP;
  RETURN total;
END $$;
```

Four things are easy to get wrong:

- **`next_at` of the shop is the time of its *first waiting* slip**, computed again with each claim. If a failed slip simply set it to "now", its pause of five hours would be over at once.
- **`least(next_at, ...)` stands there without a condition.** With `WHERE next_at > now()` the update could look at the shop's row a moment before a worker empties it, find nothing to do, and the new slip would sleep until somebody else wakes the shop.
- **The dispatcher writes the slips of one event in the order of the shops' numbers.** Each `add_slip` holds the row of its shop until the transaction ends. Two dispatchers that go through shops 1 and 2 in opposite order wait for each other, and PostgreSQL ends one of them with "deadlock detected".
- **`CHECK (open BETWEEN 0 AND 10)`** makes a wrong count loud. A line that's never given back would close the shop quietly.

`tray.py` attacks the functions, at the end with eight workers at once that add, claim, fail and repeat:

```text
$ python3 tray.py
the same event twice, slips in the tray:                      1
a shop that had no row in lanes yet, its slip goes to shop:   99
a slip due in 5 minutes is handed out now:                    no
12 slips for shop 1, 1 for shop 2. Twelve claims give shops:  1 1 1 1 1 1 1 1 1 1 2
its worker is dead and the lease is over, claimed at once:    no
after reap(), slips that came back, and lines in use:         1, 0
claimed again, as attempt:                                    2
the dead worker wakes up and writes 'no answer', accepted:    no
8 workers at once, 16,000 slips, delivered:                   16000
lines still in use, and shops that still wait:                0|0
```

It has a price. Each slip changes its shop's row three times, when it's added, claimed and finished, and meanwhile nobody else can. With 3 ms per write that's 9 ms, so one shop can't have more than 1,000 / 9 = 111 slips a second (**calc**). The biggest one has 11.6, and 28.9 in the busiest minutes. Beyond that, a big shop gets several rows in `lanes`, each with a part of its connections, or a worker claims ten slips at once.

Sources: [[8]](#r8)

<a id="st-19"></a>
## `ST-19` Leases & Killed Workers
<!-- The Tray |  | What happens to a slip in the hand of a worker that no longer exists -->
Runa takes a slip out of the tray, and in that moment she's called away. The slip is in her pocket. It isn't in the tray, and nobody is phoning.

So a slip is never *taken*, only *borrowed*. The worker writes a time on it, `lease_until`, and when that time is over, the slip counts as lying in the tray again. [Build your own](#by-36) kills a worker at three points:

```text
$ python3 step4.py
killed when       calls  parcels  slip       attempts
slip taken            1        1  delivered         2
answer heard          2        1  delivered         2
answer noted          1        1  delivered         1
```

- **Killed before the call**: one call, by the second worker. The slip counts two attempts, because the count is written when the slip is taken.
- **Killed after the answer, before it's noted**: two calls. The shop had said 200, but the only one who'd heard it is dead. That's why a duplicate can't be avoided even in a perfect network.
- **Killed after the note**: nothing left to do.

| The lease is | Then |
|---|---|
| shorter than a call may take | a healthy worker is still on the phone while a second one dials the same number |
| 20 s, twice the limit | a killed worker costs 20 s for the slips it held |
| ten minutes | after each release of the software, some shops wait ten minutes |

**Somebody has to look.** In the small program the workers do it: "waiting, or sending with the lease over". In `tray.sql` it's a function of its own, `reap()`, that runs every few seconds. It puts the slip back, and it gives the shop its line back. If you forget the second part, ten dead workers close a shop for good.

**A worker that comes back.** A machine can stand still for a minute and then go on as if nothing had happened. It holds an old slip and writes "no answer", although another worker has delivered it in the meantime. The cure is one condition: `WHERE id = ... AND attempts = 1 AND state = 'sending'`. The number of the attempt works as a *fencing token*: whoever has an old one changes nothing. [Leases](../../../distributed-systems/coordination-services/leases/README.md) explains why the clock alone can't protect you, and [exercise 2](#by-39) shows both versions.

**Never keep a transaction open during the call.** It looks elegant: lock the row, phone, write the result, commit. Then every slow shop holds a database connection and a lock for ten seconds. In May 2026 Buildkite named exactly that among the causes of an incident: a small number of slow webhook endpoints kept workers busy inside long transactions, which added load to a shared database that had no room left [[9]](#r9). With a lease there are two short transactions, and the phone call lies between them.

Sources: [[9]](#r9)

<a id="is-20"></a>
## `IS-20` Slow Endpoints
<!-- The Lines | One bad shop among 9,000 | Why a closed door costs nothing and a patient listener costs everything -->
This is a switchboard, as Runa's town may have had one. Every little hole in the black field is a subscriber. The red plugs in front are the cords, and a cord is busy for as long as two people talk.

![An old telephone switchboard in a museum. A black field with more than a hundred holes, and in front of it a double row of red plugs. Two black telephones stand on the desk](./figures/switchboard.jpg)
*Figure 16: Many more holes than cords. Whoever bought it had to know how many people talk at the same time, not how many have a telephone. Photo: TricksterWildcat, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Telephone_exchange_at_Nagyv%C3%A1zsony_post_museum_2.jpg). Scaled down.*

How many cords does Orchard need? [Little's Law](../../../reliability-performance/performance-laws/littles-law/README.md) says: open connections = calls per second × seconds per call.

- **A normal day**: 115.7 × 0.2 s = 23. **In the busiest minutes**: 289 × 0.2 s = 58.
- **Everybody runs into the limit**, because Orchard's own network is broken, for example: 115.7 × 10 s = 1,157.
- **Only the biggest shop does**: 104.2 × 0.2 s + 11.6 × 10 s = 20.8 + 115.7 = 137. The 100 connections aren't enough. In the busiest minutes it would be 341.

```text
$ python3 capacity.py
rate                        115.7 a second
share that runs into the limit      connections with a limit of 3 s    5 s   10 s   30 s
      0%                                               23     23     23     23
      1%                                               26     29     34     58
      5%                                               39     51     80    196
     10%                                               56     79    137    368
    100%                                              347    579   1157   3472
busiest minutes, 289 a second: 58 connections, with a silent biggest shop 341
the biggest shop outgrows its 10 connections above 0.86 s per answer, in the busiest minutes above 0.35 s
...
```

![Open connections against the share of calls that run into the limit, for limits of 3, 5, 10 and 30 seconds. With 10 seconds, 10 percent of slow calls need 137 connections, more than the 100 that exist](./figures/connections.svg)
*Figure 17: The limit decides how steep the line is. One slow call of 10 s weighs as much as 50 normal ones. Computed by capacity.py.*

Now compare the two kinds of trouble. A **closed** shop refuses the connection after one round trip, 80 ms: 11.6 × 0.08 s = 0.9 connections, less than when it was healthy. A shop that **picks up and says nothing** costs 115.7. So watch the seconds, not the errors: a chart of failed calls shows both shops as the same line.

A shorter limit helps, and it isn't free. With 3 s, the biggest shop alone needs 35 connections in place of 116. But a shop that truly needs 4 s for its answer now fails every time, and gets every event ten times. Standard Webhooks recommends 15 to 30 s [[2]](#r2), Slack takes 3, Shopify 5, GitHub 10.

**calc**: 11.574 × 3 = 34.7 and 11.574 × 10 = 115.7.

Sources: [[1]](#r1)[[2]](#r2)[[6]](#r6)[[7]](#r7)

<a id="is-21"></a>
## `IS-21` Shared Queue vs Endpoint Limits
<!-- The Lines |  | How late 8,999 healthy shops get their news while the biggest one is silent -->
Sanna's knee, at full size. In minute 5 the biggest shop stops answering, in minute 35 it's back. `queues.py` simulates every single call, once with one line for all, once with at most 10 connections per shop:

![Two lines over 64 minutes. With one line for all, the wait of the healthy shops climbs from minute 5 to more than 15 minutes for news due in minute 19, and falls to zero at minute 40. With at most 10 connections per shop it stays at zero](./figures/shared-line.svg)
*Figure 18: 8,999 shops that did nothing wrong wait a quarter of an hour. With a limit per shop they notice nothing. Computed by queues.py.*

```text
$ python3 queues.py
by hand, without retries: 20.8 + 115.7 = 136.6 connections wanted, 100 there
by hand the news of minute 20 waits 340 s, simulated 325 s

median wait in seconds of healthy news, by the minute in which it was due
minute                          4      6     10     20     34     40     50     60
one line for all                0     71    296    892    260      0      0      0
at most 10 per shop             0      0      0      0      0      0      0      0
one line, door closed           0      0      0      0      0      0      0      0
one line, average shop          0      0      0      0      0      0      0      0
```

**One value by hand.** Without repetitions, 136.6 connections are wanted and 100 are there. So in each second the line grows by 0.366 seconds of work. The news of the middle of minute 20 comes 930 seconds after the beginning: 930 × 0.366 = 340 s. The simulation says 325, a little less, because the first ten-second calls had to begin before they could block anything.

**Why the real curve is much worse.** With repetitions the news of minute 20 waits 892 s. Every failed call comes back after five seconds and again after five minutes, and stands in the same line. The downhill part after minute 19 isn't recovery either: this news simply waits until the shop is back in minute 35, and the later they were due, the shorter that is.

The last two rows are the surprise:

- **"Door closed"**: the same shop, dead for the same half hour, but it refuses the connection. Nobody waits at all.
- **"Average shop"**: a shop with 1,000 events a day that says nothing for ten seconds. It needs 0.0129 × 10 = 0.13 connections. Nobody notices, and nobody notices in your tests either. **The danger comes from the biggest customer, and only from a silent one.**

| Cure | Helps against | Loses when |
|---|---|---|
| At most 10 connections per shop | one silent shop | ten big shops go silent at once: 10 × 10 = 100, and that's every connection there is. After a failure of a cloud region that's possible |
| Two pools: shops without recent failures, and the others | many silent shops | in the first seconds, until they've been noticed |
| Stop calling after some failures, test with one call a minute ([Circuit Breaker](../../../reliability-performance/resilience-patterns/circuit-breaker/README.md)) | long outages, and full databases | a shop that fails every other call flips between the two |
| More connections | bad days that are a little too big | the silent shop takes them as well |

Orchard uses the first three together. The limit per shop also has a price for the shop: 10 connections at 200 ms are 50 calls a second. The biggest one needs 11.6, so it has room. But in the busiest minutes it needs 28.9, and then its line grows as soon as an answer takes longer than 10 / 28.9 = 0.35 s. Only its own line, but it's your biggest customer who'll ask. So the 10 isn't the same for everybody forever: whoever answers quickly may get more.

<a id="is-22"></a>
## `IS-22` Time Limit That Isn't One
<!-- The Lines |  | How a shop keeps a connection for 4 seconds although the limit is 0.5 -->
Runa hangs up after two minutes. But what does her clock measure? If it starts again with every word, Sanna can talk all day.

That's how the time limit of many HTTP libraries works. It counts the silence between two pieces of data, not the whole call. Python's manual says that `timeout` is for "blocking operations like the connection attempt" [[10]](#r10), and each waiting for a piece is such an operation. `drip.py` is a shop that sends its answer one letter at a time:

```text
$ python3 drip.py
The answer has 38 letters, one every 0.1 s. Both callers have a limit of 0.5 s.
Limit of the library (step 1):   heard 200 after 4 s
One clock for the whole call:    heard no answer after 0.5 s
The same, and the name server needs 3 s: heard no answer after 0.5 s
```

With a limit of 10 s and one letter every 9 s, the same 38 letters hold a connection for almost six minutes (**calc**: 38 × 9 = 342 s). Somebody who sends 1 kB of headers that way holds it for two and a half hours. A lease of 20 s ends long before, a second worker calls, and now two connections are stuck.

So the sender needs **one clock for the whole call**: before each step it computes what's left, and it stops at zero. The first step is the one that's easily forgotten, the lookup of the name. The computer that answers it belongs to the customer too, and can take its time. The function `safe_post` in [Build your own](#by-38) puts all of them under one clock. (A lookup that's given up goes on in its thread until the system's own limit ends it, so a large sender also limits how many run at once.) It also stops after 1,024 bytes, because an answer can be endless as well.

Sources: [[10]](#r10)

<a id="se-23"></a>
## `SE-23` Blocked Address Ranges
<!-- The Lock Gate | Numbers that lead inside | Fifteen ways to write an address inside, and a list of forbidden words that stops two -->
Extension 12 is an address such as `127.0.0.1` ("this computer itself") or `10.20.0.8` (a computer in Orchard's own network). The sender stands inside that network. If a customer registers `http://10.20.0.8/`, it calls its own neighbor. The attack is called *server-side request forgery*, and [its own page](../../../security/web-vulnerabilities/server-side-request-forgery/README.md) tells it for all kinds of programs. Webhooks are its purest form: calling addresses that strangers type in is their whole job.

The favorite target is `169.254.169.254`. At this address many cloud providers give each machine news about itself, up to the keys of its account. Amazon's newer version asks for a `PUT` and a header with a token first, which a webhook can't send, and its authors name exactly this kind of attack as a reason [[11]](#r11). Google and Microsoft demand a header of their own, `Metadata-Flavor: Google` and `Metadata: true` [[30]](#r30)[[31]](#r31). So a sender never lets a customer choose the headers of a call.

"Then I forbid 127, 10, 192.168 and 169.254." Here's what the operating system makes of some texts, next to such a list and to the rule of this page:

```text
$ python3 addresses.py
in the URL          the system reads    list of words   rule of step 6
127.0.0.1           127.0.0.1           stopped         stopped
0                   0.0.0.0             goes through    stopped
127.1               127.0.0.1           stopped         stopped
2130706433          127.0.0.1           goes through    stopped
0x7f000001          127.0.0.1           goes through    stopped
0177.0.0.1          177.0.0.1           goes through    goes through
::ffff:127.0.0.1    ::ffff:127.0.0.1    goes through    stopped
::                  ::                  goes through    stopped
0xa9fea9fe          169.254.169.254     goes through    stopped
100.64.0.1          100.64.0.1          goes through    stopped
fd00::1             fd00::1             goes through    stopped
2002:7f00:1::       2002:7f00:1::       goes through    stopped
64:ff9b::7f00:1     64:ff9b::7f00:1     goes through    stopped
224.0.0.1           224.0.0.1           goes through    stopped
168.63.129.16       168.63.129.16       goes through    stopped
8.8.8.8             8.8.8.8             goes through    goes through
2606:4700::1111     2606:4700::1111     goes through    goes through
The same text, two readers on one computer: 0177.0.0.1 is 177.0.0.1 for getaddrinfo and 127.0.0.1 for inet_aton.
```

- **`0`, `2130706433` and `0x7f000001`** are all the computer itself. An address is a number of 32 bits, and the four parts with dots are only the usual way to write it.
- **`::ffff:127.0.0.1`** is the old address in the new format (IPv6). `2002:7f00:1::` and `64:ff9b::7f00:1` carry it inside, for networks that translate between the two.
- **`0177.0.0.1`** is the worst one. The table shows macOS. The older reading, with a 0 in front for numbers to the base 8, makes 127.0.0.1 out of it. The last line of the output shows that two functions of the *same* computer disagree. If your check uses one and your connection the other, you've checked a different address from the one you call. `177.0.0.1` is a public address, so the rule lets it through, and it's right to do so, as long as the call goes there as well.

In 2017 the security researcher Orange Tsai walked into GitHub Enterprise that way. A filter kept webhooks away from inside addresses, and `http://0/` went through it. The call was always a `POST`, without a choice of its content. Even so, `http://0:9200/_shutdown/` would have stopped a search database. Together with three more bugs it became full control over the server. GitHub released the fix eight days later and paid 12,500 dollars [[12]](#r12).

**The rule**: turn the text into an address first. Then ask whether the *address* is public, with a library that knows the official list of special ranges [[13]](#r13), and refuse what isn't. For IPv6 allow only `2000::/3`, minus the two formats that carry an old address. And test the library: its list is as old as its release. Python 3.9.6 lets `192.0.0.8` through and 3.14.7 still lets `192.88.99.2` through, both listed as not reachable from everywhere. So `step6.py` blocks three more ranges itself. A list of what's allowed has holes that annoy a customer. A list of what's forbidden has holes that open the gate.

**Public isn't always outside.** `168.63.129.16` looks like any public address, and each list of special ranges lets it pass. In Microsoft's cloud it leads from every machine to the platform itself, and the usual network rules don't apply to it [[32]](#r32). `step6.py` blocks it too. Add the public addresses of your own company, if your firewall trusts calls that come from inside.

**calc**: 7,500 + 5,000 = 12,500 dollars, a bounty and a prize for the best report.

Sources: [[11]](#r11)[[12]](#r12)[[13]](#r13)[[30]](#r30)[[31]](#r31)[[32]](#r32)

<a id="se-24"></a>
## `SE-24` DNS Rebinding
<!-- The Lock Gate |  | Why an address that was checked a millisecond ago can be another one now -->
Runa looks up the number in the town's directory: "Two Faces Ltd., 555-0142." Fine, that's outside. She puts the book down, picks up the receiver, looks again because she's forgotten it, and now it says 12.

A name such as `twoface.example` belongs to the customer, and so does the computer that answers the question "which address does it have?" (its *DNS server*). It may answer differently each time:

```mermaid
sequenceDiagram
    participant S as Sender
    participant D as Name server<br/>of the attacker
    participant I as Machine inside
    S->>D: twoface.example?
    D->>S: a public address
    Note over S: checked: fine
    Note over S: the HTTP library<br/>looks up again
    S->>D: twoface.example?
    D->>S: 10.20.0.8
    S->>I: POST /open
    Note over I: "it rang,<br/>so I open"
```
*Figure 19: The check was right and useless. It looked at one answer, and the call used another.*

The table that [Build your own](#by-38) prints tries it, with its own programs on one computer:

```text
$ python3 step6.py
the customer's address          check, then call        one lookup, one address
Bo's real shop                  200                     200
the inside address itself       stopped                 stopped
a name for it                   stopped                 stopped
a name that changes its mind    200, GATE OPENS         no answer
a redirect to it                200, GATE OPENS         302
```

**The cure**: one lookup, one check, and a connection to *exactly that address*. The name is still needed, but only as text: in the `Host` line, and for the certificate. With `https`, two lines come between the connection and the first byte:

```python
plain.settimeout(max(0.001, end - time.monotonic()))         # what's left on the one clock
with ssl.create_default_context().wrap_socket(plain, server_hostname=parts.hostname) as line:
```

`plain` is the connection to the checked address, and `server_hostname` is the *name* and never the address: it goes to the server in the greeting, and the certificate has to match it. Tried against a small server with a certificate for `hooks.bo.example`: the right name gets its 200, `other.example` and the bare address end with `CERTIFICATE_VERIFY_FAILED`, and a server that never answers the greeting is given up after the 0.5 s.

- **Checking only when Bo registers isn't enough.** The attacker registers a public address and changes it afterwards.
- **Remembering the first answer for a while isn't enough either**, if the HTTP library has a memory of its own and asks again when that runs out.
- **A name can have several addresses.** Check the one you use, or refuse if any of them is inside.

<a id="se-25"></a>
## `SE-25` Redirects & Egress Proxies
<!-- The Lock Gate |  | What a redirect does to a checked call, and where companies put the check in the end -->
"I've moved. Please call 12." That's a redirect, an answer such as `302` with another address in it. In the last table the good address passed the check, and the library then followed the redirect by itself, past every check.

The standard allows a program to turn a `POST` into a `GET` when it follows a `302` [[14]](#r14). Python's library does so, and the gate in our program logs a `GET`. So a redirect gives the attacker something that webhooks alone don't offer: requests that *read*. If the delivery log then shows the customer "what your server answered", it shows them the inside.

So: **never follow, and keep little.** A redirect is a failure, and the mail to the customer says "please register the new address". The log keeps the status and the time, and at most the first letters of an answer, for the shop that sent it.

**Where to put the check.** In the code of the sender it protects this one program, until somebody adds a second one. Larger companies send all calls to the outside through one gate of their own, an *egress proxy*:

| Layer | Stops | Doesn't stop |
|---|---|---|
| Check in the program | the usual attacks, with a good error message for the customer | the next program that forgets it |
| Egress proxy such as Stripe's Smokescreen | everything that goes through it: it looks up each name and allows only public addresses | programs that don't use it |
| A network of its own for the workers, without a way to the inside | also bugs in the first two, for all other machines | the workers' own machine, `127.0.0.1`, and in a cloud usually `169.254.169.254`, the machine's source of news about itself. Google and Microsoft say that this traffic never leaves the host, so no gate in the network sees it [[33]](#r33)[[31]](#r31) |

So the workers' machines also get no rights in the cloud account that are worth stealing, and their metadata service answers only with the token from [SE-23](#se-23).

Stripe says why it built Smokescreen: to prevent that its own webhooks are used to scan its internal network [[15]](#r15). Standard Webhooks recommends such a proxy, and a separate network for the workers [[2]](#r2).

The proxy brings a second gift: **fixed addresses**. Many customers let only known callers through their firewall. Stripe publishes its addresses and promises seven days' notice before a change [[16]](#r16). GitHub's list had nine ranges for webhooks in December 2026, seven of them IPv4 [[17]](#r17). Such a list is a promise for years: every new data center now needs a mail to thousands of customers. And it's no replacement for the signature. It says from which building the call comes, not who's speaking.

Sources: [[2]](#r2)[[14]](#r14)[[15]](#r15)[[16]](#r16)[[17]](#r17)[[31]](#r31)

<a id="se-26"></a>
## `SE-26` Endpoint Verification
<!-- The Lock Gate |  | How a handshake keeps a prankster from sending your calls to somebody else -->
A prankster leaves the number of the town's doctor. It's a normal public number, no rule of the last three topics is broken, and now Runa phones the doctor all day.

With 1,000 registrations of the same address, a platform becomes a weapon against a third party. So the platform asks the endpoint once whether it *wants* to be called. The answer has to prove that somebody there reads the question:

| System | Question | Right answer |
|---|---|---|
| Slack | a `POST` of the type `url_verification` with a random `challenge` | the same `challenge` [[7]](#r7) |
| CloudEvents, an open standard for events | `OPTIONS` with the header `WebHook-Request-Origin` | a permission, and how many calls a minute are welcome [[18]](#r18) |
| Orchard | a test event with a random text | the text, then the endpoint is switched on |

- **A 200 alone proves nothing.** Many servers answer every request with 200, the doctor's too.
- **It says nothing about identity.** The CloudEvents text stresses that the handshake protects only against calls to places that don't expect them [[18]](#r18). Who's calling is the signature's job.
- **It's done again when the URL changes**, and it goes through the same address check, because it's a call to an address that a stranger typed in.

Sources: [[7]](#r7)[[18]](#r18)

<a id="cu-27"></a>
## `CU-27` Delivery Log & Local Testing
<!-- For the Customer | Tools that save both sides a phone call | What Bo's developer needs to see at three in the morning -->
"Your webhooks don't work" is the most frequent mail that Orchard Events gets, and in most cases the shop's server has answered 500. Bo's developer can find that out alone, if they can see what Runa heard.

| In the log | Example | Answers |
|---|---|---|
| Event and type | `evt_5C8W2NTR`, `order.paid` | Was there an event at all? |
| Each attempt with its time | 09:26:54, 09:27:09 | Are you still trying? |
| What was heard, and after how long | `no answer`, 10.0 s | Is it my server, or the way there? |
| The next attempt | 09:32:19 | Do I have to do anything? |
| A button | "send again" | Is it fixed now? |

"Send again" makes a new attempt with the **same event ID**. With a new one, Bo's notebook would let it pass, and there's the second van. GitHub lets you redeliver what's at most 3 days old [[19]](#r19), Stripe 15 days in its web page and 30 with its command-line tool [[3]](#r3).

**And while Bo's developer is still writing the program?** It runs on a laptop behind a router, and nobody can call it. A *tunnel* turns the direction around: a small program on the laptop opens a connection to a public server and keeps it open, and that server passes each call on through it. GitHub's guide uses such a service, smee.io [[20]](#r20). Use it with test data only: whoever runs the tunnel reads along.

Sources: [[3]](#r3)[[19]](#r19)[[20]](#r20)

<a id="cu-28"></a>
## `CU-28` Recovery Surge
<!-- For the Customer |  | How the events of six hours return without knocking the shop over again -->
Bo opens again after six hours, and Runa has a pile of slips for him. If she reads them all out at once, he drops the phone.

Two things decide how this goes: when the sender notices, and how fast it sends.

**Noticing.** With the schedule alone, half of the news comes two hours after the reopening or later ([SC-13](#sc-13)). So Orchard makes one test call a minute to a shop that's marked as down, with a real slip. As soon as one gets a 2xx, *all* slips of this shop become due.

**Pace.** For the biggest shop, six hours are 11.6 × 21,600 = 250,000 slips, and new ones keep coming:

| Shop | Slips after 6 h | Pace | Done after |
|---|---:|---|---|
| the biggest, all 10 connections, 200 ms each | 250,000 | 50/s, of which 11.6 are new ones | 250,000 / (50 − 11.6) = 6,506 s = 1.8 h |
| the same, but it comes back in the busiest minutes | 250,000 | 50/s, of which 28.9 are new ones | 250,000 / 21.1 = 3.3 h, if they lasted that long |
| the same, if its answers take 0.8 s after the restart | 250,000 | 12.5/s | 250,000 / 0.93 = 3 days |
| an average one, all 10 connections | 250 | 50/s | 5 s, and perhaps down again |
| the same, starting with 1 connection | 250 | 5/s | 50 s |

(**calc**.) The third row shows how narrow it is: at 0.8 s for an answer, 10 connections carry 12.5 slips a second, hardly more than the new ones, and less than one a second is left for the pile. And the last two show that 10 connections are a present for the big shop and an attack on a small one. So the pace starts with one connection and grows with every success, as long as the answers stay quick.

- **New before old?** If the newest news is the most useful, send it first and use the rest of the pace for the pile. Nothing breaks if the receiver goes by the newest state ([RE-11](#re-11)). [Message Queues](../../../distributed-systems/messaging-models/message-queues/README.md) compares the orders.
- **Offer a way without calls.** For 250,000 events, reading a list is better for both sides. That's the next topic.

<a id="cu-29"></a>
## `CU-29` Event List & Reconciliation
<!-- For the Customer |  | How a board at the quay finds the news that no call has ever brought -->
At the quay hangs a board: every landing with number and time. Runa's calls are quick, the board is complete. Bo looks at it every evening and compares it with his notebook.

```http
GET /v1/events?after=evt_5C8W2NTR&limit=100 HTTP/1.1
Host: api.orchard.example
```

For each event on the list, Bo's program does exactly what it does for a call: into the notebook, unless it's there. [Exercise 3](#by-39) is this program. It gets three events back that five attempts each hadn't delivered.

The nightly comparison finds what nobody else can: events whose slips were given up, an endpoint that was switched off by mistake, a type that Bo forgot to register, a bug that says 200 and throws away. Shopify calls such a *reconciliation job* a common practice [[6]](#r6). Stripe's list can be filtered for undelivered events and goes back 30 days [[21]](#r21).

**A trap in the list.** "Everything after number 417" sounds safe. But two transactions can take the numbers 418 and 419, and 419 commits first. Whoever reads in this moment sees 419, remembers it, and never sees 418. So the reader starts a few minutes *before* its last position each time. The notebook makes the overlap harmless. [Pagination](../../contract-design/pagination/README.md) has more about such positions, called cursors.

Sources: [[6]](#r6)[[21]](#r21)

<a id="ca-30"></a>
## `CA-30` Capacity Arithmetic
<!-- Capacity | The bill for ten million calls a day | Rows, bytes and connections, the five formulas, and what breaks first at ten times that -->
How large does the harbor office have to be? Smaller than most people guess:

| | 10 million a day | 100 million a day | How |
|---|---:|---:|---|
| Calls a second, average | 116 | 1,157 | / 86,400 |
| in the busiest minutes | 289 | 2,894 | × 2.5 |
| Open connections, normal day | 23 | 231 | × 0.2 s |
| in the busiest minutes | 58 | 579 | × 2.5 |
| if a tenth is silent for 10 s | 137 | 1,366 | [IS-20](#is-20) |
| Row changes a second | 694 | 6,944 | each slip is written, taken and finished, and each time its shop's row changes too |
| Slips of 30 days | 51 GB | 507 GB | 169 B each, measured with its indexes |
| Bodies of 30 days, fat | 110 GB | 1.1 TB | 368 B each, if each event goes to one shop |

(**calc**, `capacity.py` and `claim.py`. The size counts freshly written rows. Rows that are changed twice leave gaps behind, so plan for more.)

The same sums as formulas, to use with your own numbers:

| Question | Formula | Orchard |
|---|---|---|
| Open connections | calls per second × seconds per call | 115.7 × 0.2 = 23 |
| with a silent share s | rate × ((1 − s) × normal + s × limit) | 115.7 × (0.9 × 0.2 + 0.1 × 10) = 137 |
| Most calls a shop can get | connections per shop / its seconds per call | 10 / 0.2 = 50 a second |
| Time to catch up | slips waiting / (pace − new ones) | 250,000 / (50 − 11.6) = 1.8 h |
| Growth of a full line, in seconds of wait per second | (connections wanted − there) / there | (136.6 − 100) / 100 = 0.366 |

(**calc**, checked by `capacity.py` and `queues.py`.)

**What breaks first at 100 million?** The limit of 100 connections, on the first day. It has to go up to 600 at least, and more for bad days. That's a setting: programs that wait for thousands of connections with one thread have existed for decades. What's hard to raise is the table. 6,944 changes a second, and the deletion of 100 million old rows a day. The first thing to break is a single row: the biggest shop now has 116 slips a second, and its row in `lanes` can take 111 ([ST-18](#st-18)). It needs several rows. Then two steps help, in this order:

1. **One partition (a part of the table) per day.** Then a day is thrown away in one step, in place of 100 million deletions. But PostgreSQL accepts a `UNIQUE` or a primary key on such a table only if it contains the column by which it's divided. So the slip gets the time of the *event*, the primary key becomes `(id, event_time)`, and the rule against doubles `UNIQUE (event_id, endpoint_id, event_time)`. With the time at which the slip was written, a dispatcher that runs twice around midnight would make two slips.
2. **Only failures get a slip.** The first attempt comes straight out of a queue, and only if it fails is a row written. With 1 % of failures, the table gets a hundredth of the rows. The price: "was it delivered?" now needs another place, and a worker that dies must give its task back to the queue.

<a id="rc-31"></a>
## `RC-31` WorkOS, September 10, 2025
<!-- Real Cases | What Sanna's knee looks like in a real report | How one customer's outage delayed the webhooks of all -->
**What people saw.** WorkOS connects programs with the employee directories of companies, and sends webhooks when somebody joins or leaves. From 14:54 UTC they came late. For 26 customers at least a tenth of the webhooks was delayed by more than 10 minutes. Across the whole system the 90th percentile reached 49 minutes: one webhook in ten took at least that long [[22]](#r22).

![A time line of the afternoon. 14:54 a customer's system times out and webhooks are late for everyone. 16:50 first alarm. 17:19 source found. 17:46 normal again](./figures/workos.svg)
*Figure 20: It took 116 minutes until the first alarm, and 27 from finding the source to normal. Times from the report of WorkOS.*

**What happened inside.** A customer with many webhooks had an outage of its own. The calls to it ran into the time limit and were repeated. All webhooks of this kind shared one pool of workers.

**The cause**, in the words of the report, was the shared pool: slow failures and repeated attempts used up its capacity, and the trouble of one spread to all.

**What was announced.** A new architecture that isolates failures was being tested, [load shedding](../../../reliability-performance/resilience-patterns/load-shedding/README.md) (refusing work in time) "will" be implemented, better alarms were being developed. The report of September 17 tells these as plans.

**Our reading.** It's the blue line of Figure 18: a big customer, a silence instead of a refusal, one line for all. The alarm that was missing is easy to name: *the age of the oldest slip that's due*. The number of errors doesn't show it, because the healthy shops had no errors. They had nothing.

At the harbor: Sanna had a lot to tell that day, and one call in ten reached its shop 49 minutes late or later.

Sources: [[22]](#r22)

<a id="rc-32"></a>
## `RC-32` GitHub, October 21, 2018
<!-- Real Cases |  | How five million waiting events were saved, and 200,000 of them thrown away -->
**What people saw.** For 24 hours and 11 minutes GitHub showed old or contradictory data. For most of that time no webhooks were sent at all, so tests didn't start and bots didn't answer [[23]](#r23).

![A time line. 22:52 43 seconds without a link between two places. 23:19 webhooks are paused on purpose. 16:45 on the next day sending begins again, over 5 million wait and about 200,000 are dropped. 23:03 all are out](./figures/github.svg)
*Figure 21: The pause was a decision, the loss wasn't. Times and counts from GitHub's analysis.*

**What happened inside**, step by step:

1. **22:52 UTC.** Work on a cable cuts the connection between two places for 43 seconds. Meanwhile the databases of several services choose a new main copy, on the other coast. Now each side has writes that the other doesn't have.
2. **23:19.** The team stops the jobs that write extra data, such as about pushes, and pauses the webhooks. It says why: the integrity of the data comes first, the usability second.
3. **16:24 on the next day.** The databases are in order. From about 16:45 the waiting work is done: more than five million events.
4. **While sending**, somebody notices that about 200,000 payloads are being dropped. They have outlived an internal *TTL* (time to live), an age after which the system throws a task away. The team pauses, raises the value, and goes on.
5. **23:03.** All pending events are processed.

**The cause of the loss** is one number that made sense on every other day. After some hours a waiting event is worthless, so a queue may drop it: a good rule against old rubbish. Here the queue stood still *on purpose*, and the clock on every task went on ticking. The value of the TTL isn't public.

**calc**: 200,000 of 5 million are 4 %. Sending took from 16:45 to 23:03 = 22,680 s, so at least 5,000,000 / 22,680 = 220 a second, on top of the day's new events. The report also says what limited it: too much at once might have overloaded GitHub's partners. That's the [recovery surge](#cu-28) of a whole ecosystem.

**The rule for your sender**: a slip has an end, but it's counted in attempts, not in hours. Whoever pauses the sender also pauses the end. And before a big pile is sent, look at the oldest slip and ask what the first worker will do with it.

At the harbor: Runa put the telephone aside for a good reason. When she came back, a tidy colleague had emptied the part of the tray that was older than yesterday.

Sources: [[23]](#r23)

<a id="rc-33"></a>
## `RC-33` Five Platforms & a Dead Endpoint
<!-- Real Cases |  | What GitHub, Stripe, Shopify and Slack do if your server is down over a weekend -->
Your server breaks on Friday evening, and you notice on Monday morning. What's left of your events? That depends on a line in the documentation that hardly anybody reads. All values are from December 2026:

| | Limit | Repeats | Gives up on you | On Monday, after 60 hours |
|---|---|---|---|---|
| **GitHub** [[1]](#r1)[[24]](#r24) | 10 s | never by itself | not named there | Everything failed. You can redeliver what's at most 3 days old, by hand or with a script |
| **Stripe** [[3]](#r3) | not named there | up to 3 days in live mode, with growing pauses. In a test sandbox only 3 times in a few hours | not named there | Much comes by itself. The rest by hand |
| **Shopify** [[6]](#r6) | 5 s, 1 s of it for the connection | 8 times in 4 hours | after 8 failures in a row the subscription is deleted, if it was made through the Admin API | **No more events, not even new ones.** A mail has warned you |
| **Slack** [[7]](#r7) | 3 s | 3 times: almost at once, after 1 and after 5 minutes. With the setting *Delayed Events*, then every hour for 24 hours | if more than 95 % fail within 60 minutes. Apps with less than 1,000 events an hour are spared | still on if you get less than 1,000 events an hour, otherwise probably switched off. Friday's events are gone from this way, with that setting too |
| **Standard Webhooks** [[2]](#r2) | 15 to 30 s advised | 10 attempts in 75.6 h as an example | advised, with a message by another way | for Friday's events one attempt is still ahead, 15.6 hours away |

**The case in this table is Shopify's line.** On April 19, 2024 its documentation still said 19 repetitions in 48 hours [[25]](#r25). Today it's 8 in 4 hours. A shop's program that slept through a night was safe under the old rule and loses its subscription under the new one, without a change in its own code.

**Our reading**: nobody here is careless. Each platform moved the same burden to a different place. Whoever repeats little needs a good list to read from, and all four have an API that you can ask. So three things belong on your side, whatever the platform promises: an alarm if *no* event has come for unusually long, a nightly comparison, and a program that registers the endpoint again if it's missing. For Slack, also switch *Delayed Events* on: without it, Slack by default doesn't deliver what's more than two hours late.

At the harbor: some offices call for three days, some for four hours, one calls once. All of them have a board at the quay.

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)[[6]](#r6)[[7]](#r7)[[24]](#r24)[[25]](#r25)

<a id="rc-34"></a>
## `RC-34` GitLab, 2018 to 2019
<!-- Real Cases |  | How the same gate had to be closed four times in sixteen months -->
**What people saw.** Nothing. These holes were reported by researchers and closed in security releases. GitLab is a platform for source code that many companies run in their own network, and its webhooks call any address that a user types in.

| When | What was wrong, in the words of the releases | Number |
|---|---|---|
| March 20, 2018 | several holes let an attacker make requests to servers in the same network, from version 8.3 on [[26]](#r26) | CVE-2018-8801 |
| November 28, 2018 | webhooks let an attacker make requests to any resource in the local network that the server can reach [[27]](#r27) | CVE-2018-19571 |
| June 3, 2019 | several features don't check well enough against DNS rebinding [[28]](#r28) | CVE-2019-12443 |
| July 29, 2019 | the protection against DNS rebinding, in `url_blocker.rb`, is flawed itself [[29]](#r29) | CVE-2019-5464 |

**What happened inside.** The releases name the kind of hole and not the exact request that used it. The order is telling enough: first the address, then the name behind the address, then the check of the name.

**What was changed.** Each release closed its hole. The one of June 2019 also added a switch: whoever runs GitLab can turn the protection against DNS rebinding off [[28]](#r28).

**Our reading.** A check that lives next to the call gets a new hole with each new way to write an address. That's the argument for [SE-24](#se-24) and [SE-25](#se-25): connect only to the address that was checked, and let a second layer, the network, forbid the rest.

**calc**: from March 20, 2018 to July 29, 2019 are 16 months.

At the harbor: first Runa learned not to dial 12. Then not to dial a name that leads to 12. Then to look at the number under her finger while she dials.

Sources: [[26]](#r26)[[27]](#r27)[[28]](#r28)[[29]](#r29)

# Build your own
You build Orchard Events in six steps: one call, a tray, a notebook, workers that may die, a switchboard, and a check of the number. Everything runs on your computer, with Python 3.9 or later and nothing else. The times are shortened: Runa listens for 0.5 s in place of 10. The events are thin ones, with the order's number and version.

Save each program under the name above its output, `step1.py`, `step2.py` and so on, all in one folder. Each step imports from the ones before it. A few words come up again and again: `127.0.0.1` and `::1` are two addresses by which a computer calls *itself*, a *port* is the number of a door on that computer, and port 0 means "any free one".

<a id="by-35"></a>
## `BY-35` Call, Tray & Notebook
<!-- Build Your Own | Six steps | From a call that gets lost to a notebook that turns two calls into one parcel -->
**Step 1** is the smallest thing that works: a shop with a door, and a function that calls it once.

```python
"""Step 1: Runa phones once. One event, one POST, and nothing is written down."""
import json, socketserver, threading, urllib.error, urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

class Handler(BaseHTTPRequestHandler):
    """The door of a shop. It reads one event and asks the shop what to answer."""
    timeout = 5                                              # a caller who sends nothing is not waited for
    def do_POST(self):
        size = self.headers.get("Content-Length", "")
        if not (size.isascii() and size.isdigit()): return self.answer(411)
        if len(size) > 6 or int(size) > 65536: return self.answer(413)
        try: event = json.loads(self.rfile.read(int(size)))
        except (ValueError, RecursionError): return self.answer(400)
        data = event.get("data") if isinstance(event, dict) else None
        good = isinstance(data, dict) and isinstance(event.get("id"), str) and isinstance(data.get("order"), str)
        self.answer(self.server.on_event(event) if good else 400)

    def answer(self, status):
        if status is None: return                            # the line breaks: no answer at all
        self.send_response(status)
        self.send_header("Content-Length", "0")
        self.end_headers()

    def log_message(self, *words): pass

class Server(ThreadingHTTPServer):
    request_queue_size, daemon_threads = 64, True
    def server_bind(self):                                   # without the slow search for this computer's name
        socketserver.TCPServer.server_bind(self)
        self.server_name, self.server_port = self.server_address[:2]
    def handle_error(self, *what): pass                      # the caller has hung up: nothing to do

def open_shop(on_event, port=0):
    """Starts a shop on this computer and returns its server. Port 0 means: any free one."""
    server = Server(("127.0.0.1", port), Handler)
    server.on_event = on_event
    threading.Thread(target=server.serve_forever, args=(0.01,), daemon=True).start()
    return server

def post(url, event, limit=0.5):
    """One call. Returns what Runa hears: a status, or why there is none."""
    head = {"Content-Type": "application/json", "Webhook-Id": event["id"]}
    request = urllib.request.Request(url, json.dumps(event).encode(), head)
    try:
        with urllib.request.urlopen(request, timeout=limit) as answer: return answer.status
    except urllib.error.HTTPError as error: return error.code
    except OSError as error:                                 # refused, broken, or nothing within the limit
        why = getattr(error, "reason", error)
        return "refused" if isinstance(why, ConnectionRefusedError) else "no answer"
    except Exception: return "no answer"                     # it closed the line without a word

EVENT = {"id": "evt_5C8W2NTR", "type": "order.paid", "data": {"order": "ord_7Q2M9KX4", "version": 7}}

if __name__ == "__main__":
    parcels = []
    def bo(event):
        parcels.append(event["data"]["order"])
        return 200
    shop = open_shop(bo)
    url = f"http://127.0.0.1:{shop.server_port}/orchard"
    print("Bo's shop is open:   Orchard hears", post(url, EVENT), " parcels:", len(parcels))
    shop.shutdown(); shop.server_close()
    second = {"id": "evt_9H4T7KQB", "type": "order.paid", "data": {"order": "ord_8R3N4LY5", "version": 3}}
    print("Bo's shop is closed: Orchard hears", post(url, second), " parcels:", len(parcels))
    print("The second order is paid, and nobody will ever call Bo again.")
```

```text
$ python3 step1.py
Bo's shop is open:   Orchard hears 200  parcels: 1
Bo's shop is closed: Orchard hears refused  parcels: 1
The second order is paid, and nobody will ever call Bo again.
```

The first order arrives, the second is lost, and nobody will ever know. (This door believes everybody. Only programs on your own computer can reach it. On a real server, `signature_is_good` from [RE-09](#re-09) comes before `json.loads`.) That's what most first versions of webhooks look like.

**Step 2** adds the tray. The order, the event and one slip per shop are written in one transaction, and a worker tries until it hears a 2xx.

```python
"""Step 2: the tray with slips. Order, event and delivery are written together, and a worker tries until somebody says 2xx."""
import sqlite3, tempfile, time, json, os
from step1 import open_shop, post

TABLES = """
CREATE TABLE orders     (id TEXT PRIMARY KEY, status TEXT, version INTEGER);
CREATE TABLE endpoints  (id INTEGER PRIMARY KEY, name TEXT, url TEXT);
CREATE TABLE events     (id TEXT PRIMARY KEY, body TEXT);
CREATE TABLE deliveries (id INTEGER PRIMARY KEY, event TEXT, endpoint INTEGER, state TEXT DEFAULT 'waiting',
                         attempts INTEGER DEFAULT 0, next_at REAL DEFAULT 0, lease_until REAL DEFAULT 0, heard TEXT,
                         UNIQUE (event, endpoint));
CREATE INDEX due ON deliveries (next_at) WHERE state = 'waiting';"""
PAUSES = [0.05, 0.3, 0.6, 1.2]                               # Orchard's 5 s, 5 min, 30 min, 2 h, much shortened

def connect(path):
    db = sqlite3.connect(path, timeout=10, isolation_level=None)       # we say BEGIN and COMMIT ourselves
    db.execute("PRAGMA journal_mode = WAL")
    return db

def new_db():
    folder = tempfile.TemporaryDirectory()
    path = os.path.join(folder.name, "orchard.db")
    connect(path).executescript(TABLES)
    return folder, path

def order_paid(db, order, event, version=7):
    """One transaction: the order, the event, and one slip for each shop that wants to know."""
    body = json.dumps({"id": event, "type": "order.paid", "data": {"order": order, "version": version}})
    db.execute("BEGIN IMMEDIATE")
    db.execute("INSERT INTO orders VALUES (?, 'paid', ?)", (order, version))
    db.execute("INSERT INTO events VALUES (?, ?)", (event, body))
    db.execute("INSERT INTO deliveries (event, endpoint) SELECT ?, id FROM endpoints", (event,))
    db.execute("COMMIT")

def claim(db):
    """Takes the slip that is due, or returns None."""
    db.execute("BEGIN IMMEDIATE")
    row = db.execute("""SELECT d.id, d.attempts + 1, p.url, e.body FROM deliveries d JOIN endpoints p ON p.id = d.endpoint
                        JOIN events e ON e.id = d.event WHERE d.state = 'waiting' AND d.next_at <= ? ORDER BY d.next_at LIMIT 1""", (time.time(),)).fetchone()
    if row: db.execute("UPDATE deliveries SET state = 'sending', attempts = ? WHERE id = ?", (row[1], row[0]))
    db.execute("COMMIT")
    return row

def note(db, slip, attempt, heard):
    """Writes down what came back, and when to try again."""
    good = isinstance(heard, int) and 200 <= heard < 300
    state = "delivered" if good else "waiting" if attempt <= len(PAUSES) else "failed"
    pause = 0 if good or state == "failed" else PAUSES[attempt - 1]
    db.execute("UPDATE deliveries SET state = ?, next_at = ?, heard = ? WHERE id = ? AND attempts = ? AND state = 'sending'",
               (state, time.time() + pause, str(heard), slip, attempt))
    return state

def work(db, say=print):
    """Works until no slip is waiting."""
    while db.execute("SELECT 1 FROM deliveries WHERE state = 'waiting'").fetchone():
        job = claim(db)
        if not job: time.sleep(0.01); continue
        slip, attempt, url, body = job
        heard = post(url, json.loads(body))
        say(f"  attempt {attempt}: {heard!s:9} -> {note(db, slip, attempt, heard)}")

if __name__ == "__main__":
    folder, path = new_db(); db = connect(path)
    parcels, calls = [], []
    def bo(event):
        calls.append(event["id"])
        parcels.append(event["data"]["order"])               # he sends the parcel ...
        return None if len(calls) == 1 else 200              # ... and the first time the line breaks
    shop = open_shop(bo); port = shop.server_port; shop.shutdown(); shop.server_close()
    db.execute("INSERT INTO endpoints VALUES (1, 'Bo', ?)", (f"http://127.0.0.1:{port}/orchard",))
    order_paid(db, "ord_7Q2M9KX4", "evt_5C8W2NTR")
    print("Bo's shop is closed when the order is paid.")
    def say(line):
        print(line)
        if "attempt 2" in line: print("Bo opens his shop."); open_shop(bo, port)
    work(db, say)
    print("Parcels that Bo sent for one order:", len(parcels))
```

```text
$ python3 step2.py
Bo's shop is closed when the order is paid.
  attempt 1: refused   -> waiting
  attempt 2: refused   -> waiting
Bo opens his shop.
  attempt 3: no answer -> waiting
  attempt 4: 200       -> delivered
Parcels that Bo sent for one order: 2
```

Two attempts meet a closed door. The third gets through, but the answer is lost, and the fourth gets a 200. Nothing got lost, and Bo has sent two parcels for one order. That's Figure 5.

**Step 3** is Bo's side. His server writes the event into a table whose key is the event's ID, answers, and packs in another thread.

```python
"""Step 3: Bo's notebook. He writes the event down, says "got it", and packs the parcel afterwards."""
import json, os, sqlite3, sys, threading, time
from step1 import open_shop
from step2 import connect, new_db, order_paid, work

PACKING = 0.8                                                # seconds. Runa listens for 0.5

class Bo:
    """A shop with a notebook. The event's number is its key, so a second line with it is impossible."""
    def __init__(self, path, lose_first=False):
        self.path, self.lose_next, self.calls = path, lose_first, 0
        self.open().executescript("CREATE TABLE IF NOT EXISTS notebook (id TEXT PRIMARY KEY, body TEXT, state TEXT DEFAULT 'new');"
                                  "CREATE TABLE IF NOT EXISTS parcels (order_id TEXT);")
        threading.Thread(target=self.pack, daemon=True).start()

    def open(self): return connect(self.path)

    def on_event(self, event):
        self.calls += 1
        self.open().execute("INSERT OR IGNORE INTO notebook (id, body) VALUES (?, ?)", (event["id"], json.dumps(event)))
        if self.lose_next: self.lose_next = False; return None
        return 200                                           # only after the line is in the notebook

    def pack(self):
        """Runs beside the door. Parcel and "done" are one transaction."""
        db = self.open()
        while True:
            row = db.execute("SELECT id, body FROM notebook WHERE state = 'new' LIMIT 1").fetchone()
            if not row: time.sleep(0.01); continue
            time.sleep(PACKING)
            db.execute("BEGIN IMMEDIATE")
            db.execute("INSERT INTO parcels VALUES (?)", (json.loads(row[1])["data"]["order"],))
            db.execute("UPDATE notebook SET state = 'done' WHERE id = ?", (row[0],))
            db.execute("COMMIT")

    def count(self, what): return self.open().execute(f"SELECT count(*) FROM {what}").fetchone()[0]

def wait_for(what, limit=8):
    """Waits for a state, never for a fixed time."""
    end = time.time() + limit
    while not what():
        assert time.time() < end, "this never happened"
        time.sleep(0.01)

if __name__ == "__main__":
    folder, path = new_db(); db = connect(path)
    if sys.argv[1:] == ["first-work"]:                       # break it: pack first, answer afterwards
        parcels = []
        def on_event(event):
            time.sleep(PACKING); parcels.append(event["data"]["order"]); return 200
        shop = open_shop(on_event)
        print("Bo packs first and answers afterwards.")
    else:
        bo = Bo(os.path.join(folder.name, "bo.db"), lose_first=True)
        shop = open_shop(bo.on_event)
        print("Bo writes it down and answers. The first answer gets lost.")
    db.execute("INSERT INTO endpoints VALUES (1, 'Bo', ?)", (f"http://127.0.0.1:{shop.server_port}/orchard",))
    order_paid(db, "ord_7Q2M9KX4", "evt_5C8W2NTR")
    work(db)
    if sys.argv[1:] == ["first-work"]:
        wait_for(lambda: len(parcels) == 5)
        print("Parcels:", len(parcels), " and Orchard's slip says:", db.execute("SELECT state FROM deliveries").fetchone()[0])
    else:
        wait_for(lambda: bo.count("notebook WHERE state = 'done'") == 1)
        print(f"Calls: {bo.calls}  lines in the notebook: {bo.count('notebook')}  parcels: {bo.count('parcels')}")
```

```text
$ python3 step3.py
Bo writes it down and answers. The first answer gets lost.
  attempt 1: no answer -> waiting
  attempt 2: 200       -> delivered
Calls: 2  lines in the notebook: 1  parcels: 1
```

Two calls, one line, one parcel. Packing takes 0.8 s, longer than Runa listens, and it doesn't matter, because she isn't waiting for it.

**Break it.** Now Bo packs first and answers afterwards:

```text
$ python3 step3.py first-work
Bo packs first and answers afterwards.
  attempt 1: no answer -> waiting
  attempt 2: no answer -> waiting
  attempt 3: no answer -> waiting
  attempt 4: no answer -> waiting
  attempt 5: no answer -> failed
Parcels: 5  and Orchard's slip says: failed
```

Every call *worked*, and every one was too late. Five parcels for one order, and Orchard's log says that Bo's server never answered. Both sides will swear that the fault is on the other one.

<a id="by-36"></a>
## `BY-36` Kill a Worker
<!-- Build Your Own |  | Three ways to die in the middle of a call, and what the shop notices of them -->
So far, the worker was a part of the same program. To see it die, it has to be a program of its own.

**Step 4** goes like this, three times:

1. `main` starts a worker and tells it at which point to stand still: with the slip in its hand, with the answer in its ear, or with the answer written down.
2. The worker says "I'm there", and `main` kills it. The signal for that is `SIGKILL` (`kill -9` in a terminal): the system removes the program at once, without asking it, so it can't put the slip back.
3. The slip still says "sending". A second worker starts, waits until the lease is over, and takes it.

```python
"""Step 4: a slip is only borrowed. Workers are killed in the middle of their work, and nothing gets lost."""
import atexit, json, os, signal, subprocess, sys, time
from step1 import open_shop, post
from step2 import connect, new_db, note, order_paid
from step3 import Bo, wait_for

LEASE = 1.0                                                  # seconds. More than one whole call (0.5)

def claim(db):
    """Like step 2, but the slip comes back by itself: "sending" ends when the lease ends."""
    now = time.time()
    db.execute("BEGIN IMMEDIATE")
    row = db.execute("""SELECT d.id, d.attempts + 1, p.url, e.body FROM deliveries d JOIN endpoints p ON p.id = d.endpoint
                        JOIN events e ON e.id = d.event
                        WHERE (d.state = 'waiting' AND d.next_at <= ?) OR (d.state = 'sending' AND d.lease_until <= ?)
                        ORDER BY d.next_at LIMIT 1""", (now, now)).fetchone()
    if row: db.execute("UPDATE deliveries SET state = 'sending', attempts = ?, lease_until = ? WHERE id = ?", (row[1], now + LEASE, row[0]))
    db.execute("COMMIT")
    return row

def worker(path, stop_at):
    """A program of its own. At the point `stop_at` it says so and stands still, so that it can be killed exactly there."""
    def point(name):
        if name == stop_at: print(name, flush=True); sys.stdin.read()
    db = connect(path)
    while db.execute("SELECT 1 FROM deliveries WHERE state IN ('waiting', 'sending')").fetchone():
        job = claim(db)
        if not job: time.sleep(0.01); continue
        slip, attempt, url, body = job
        point("slip taken")
        heard = post(url, json.loads(body))
        point("answer heard")
        note(db, slip, attempt, heard)
        point("answer noted")

children = []
def start(path, stop_at="never"):
    child = subprocess.Popen([sys.executable, os.path.abspath(__file__), "worker", path, stop_at], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    children.append(child)
    return child

def clean_up():
    for child in children:
        if child.poll() is None: child.kill()
        child.wait()

def main():
    atexit.register(clean_up)
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))
    print("killed when       calls  parcels  slip       attempts")
    for place in ("slip taken", "answer heard", "answer noted"):
        folder, path = new_db(); db = connect(path)
        bo = Bo(os.path.join(folder.name, "bo.db")); shop = open_shop(bo.on_event)
        db.execute("INSERT INTO endpoints VALUES (1, 'Bo', ?)", (f"http://127.0.0.1:{shop.server_port}/orchard",))
        order_paid(db, "ord_7Q2M9KX4", "evt_5C8W2NTR")
        first = start(path, place)
        assert first.stdout.readline().strip() == place      # the worker stands exactly there
        first.send_signal(signal.SIGKILL); first.wait()      # kill -9: no goodbye, no clean-up
        second = start(path)
        assert second.wait(10) == 0
        wait_for(lambda: bo.count("notebook WHERE state = 'done'") == 1)
        state, attempts = db.execute("SELECT state, attempts FROM deliveries").fetchone()
        print(f"{place:16}  {bo.calls:5}  {bo.count('parcels'):7}  {state:9}  {attempts:8}")
        assert (state, bo.count("parcels")) == ("delivered", 1)

if __name__ == "__main__":
    if sys.argv[1:2] == ["worker"]: worker(sys.argv[2], sys.argv[3])
    else: main()
```

```text
$ python3 step4.py
killed when       calls  parcels  slip       attempts
slip taken            1        1  delivered         2
answer heard          2        1  delivered         2
answer noted          1        1  delivered         1
```

What's new is one line in the question: `OR (state = 'sending' AND lease_until <= now)`. Take it out, and in the first two rows the second worker waits forever.

<a id="by-37"></a>
## `BY-37` Switchboard
<!-- Build Your Own |  | One rule of one line that saves ten shops from Sanna's knee -->
**Step 5** has four workers at once, as threads. Sanna has twelve slips in front of everybody, and each call to her runs into the limit.

```python
"""Step 5: a small switchboard with four lines, and the rule that nobody may hold more than one of them."""
import json, sys, threading, time
from step1 import open_shop, post
from step2 import connect, new_db, note, order_paid
from step3 import wait_for

LINES, LEASE = 4, 1.0
RULE = """AND (SELECT count(*) FROM deliveries s WHERE s.endpoint = d.endpoint AND s.state = 'sending' AND s.lease_until > :now) < 1"""

def claim(db, rule):
    now = time.time()
    db.execute("BEGIN IMMEDIATE")
    row = db.execute(f"""SELECT d.id, d.attempts + 1, p.url, e.body FROM deliveries d JOIN endpoints p ON p.id = d.endpoint
                         JOIN events e ON e.id = d.event
                         WHERE ((d.state = 'waiting' AND d.next_at <= :now) OR (d.state = 'sending' AND d.lease_until <= :now)) {rule}
                         ORDER BY d.next_at, d.id LIMIT 1""", {"now": now}).fetchone()
    if row: db.execute("UPDATE deliveries SET state = 'sending', attempts = ?, lease_until = ? WHERE id = ?", (row[1], now + LEASE, row[0]))
    db.execute("COMMIT")
    return row

def line(path, rule, closing_time):
    """One telephone line: a thread with its own connection to the database."""
    db = connect(path)
    while not closing_time.is_set():
        job = claim(db, rule)
        if not job: time.sleep(0.01); continue
        note(db, job[0], job[1], post(job[2], json.loads(job[3])))

def morning(rule):
    """Twelve boats for Sanna, who talks about her knee, then the Solveig for the ten others. Returns when the tenth knew it."""
    folder, path = new_db(); db = connect(path)
    heard_at = []
    def sanna(event): time.sleep(0.7); return 200            # she always gets there in the end, after the 0.5 s
    def other(event): heard_at.append(time.time()); return 200
    slow, good = open_shop(sanna), open_shop(other)
    db.execute("INSERT INTO endpoints VALUES (1, 'Sanna', ?)", (f"http://127.0.0.1:{slow.server_port}/",))
    for boat in range(12): order_paid(db, f"ord_sanna_{boat}", f"evt_sanna_{boat}")
    db.execute("DELETE FROM endpoints")
    db.executemany("INSERT INTO endpoints VALUES (?, ?, ?)", [(1, 'Sanna', f"http://127.0.0.1:{slow.server_port}/")]
                   + [(n, f"shop {n}", f"http://127.0.0.1:{good.server_port}/") for n in range(2, 12)])
    order_paid(db, "ord_solveig", "evt_solveig")
    start, closing_time = time.time(), threading.Event()
    threads = [threading.Thread(target=line, args=(path, rule, closing_time)) for _ in range(LINES)]
    for t in threads: t.start()
    wait_for(lambda: len(heard_at) == 10)
    closing_time.set()
    for t in threads: t.join()
    return max(heard_at) - start

if __name__ == "__main__":
    print(f"By hand, one line for all: 12 calls x 0.5 s / {LINES} lines = {12 * 0.5 / LINES} s")
    shared, own = morning(""), morning(RULE)
    print(f"One line for all:          the ten others know it after about {round(shared * 2) / 2} s")
    print(f"One call per shop:         the ten others know it after less than 0.5 s")
    assert 1.4 < shared < 3 and own < 0.5
```

```text
$ python3 step5.py
By hand, one line for all: 12 calls x 0.5 s / 4 lines = 1.5 s
One line for all:          the ten others know it after about 1.5 s
One call per shop:         the ten others know it after less than 0.5 s
```

`RULE` is the whole cure: a slip counts only if its shop has less than one call open. For a real sender the 1 becomes a 10, and the question goes to a table of shops first ([ST-18](#st-18)).

<a id="by-38"></a>
## `BY-38` Lock Gate
<!-- Build Your Own |  | Five addresses, two callers, and a gate that opens for one of them -->
**Step 6** checks the number. On one computer everything is inside, so the program plays: `::1` is the internet, `127.0.0.1` is Orchard's own network, and there stands a gate that opens for anybody who calls. The names and their changing answers come out of a small table. Nothing leaves your computer.

```python
"""Step 6: the number of the lock gate. The address is checked, and the call goes to exactly the address that was checked."""
import http.client, ipaddress, json, socket, threading, time, urllib.request
from http.server import BaseHTTPRequestHandler
from urllib.parse import urlsplit
from step1 import EVENT, Handler, Server

# On this computer every address is "inside". So we play: ::1 is the internet, 127.0.0.1 is Orchard's own network.
PLAYS_INTERNET = {"::1"}
NAMES = {}                                                   # name -> the answers of the name service, one after the other

def lookup(name):
    """What the name service says now. A customer controls the answers for their own name, and may change them."""
    answers = NAMES.get(name)
    if answers: return answers.pop(0) if len(answers) > 1 else answers[0]
    try: return socket.getaddrinfo(name, None, type=socket.SOCK_STREAM)[0][4][0]      # the real name service
    except (OSError, UnicodeError): return ""

ALSO_BLOCKED = [ipaddress.ip_network(n) for n in ("192.0.0.0/24", "192.88.99.0/24", "3fff::/20", "168.63.129.16")]   # some versions of the library miss three of them. The last is Azure's own, inside though it looks public

def outside(address):
    """The real rule, plus the exception for our play."""
    if address in PLAYS_INTERNET: return True
    try: ip = ipaddress.ip_address(address)
    except ValueError: return False                          # not an address: don't guess
    if any(ip in net for net in ALSO_BLOCKED): return False
    if ip.version == 6 and ip not in ipaddress.ip_network("2000::/3"): return False
    if ip.version == 6 and (ip.sixtofour or ip.teredo): return False      # an old IPv4 address in disguise
    return ip.is_global and not ip.is_multicast

class ByName(http.client.HTTPConnection):
    def connect(self): self.sock = socket.create_connection((lookup(self.host), self.port), self.timeout)
class ByNameHandler(urllib.request.HTTPHandler):
    def http_open(self, request): return self.do_open(ByName, request)

def check_then_call(url, event):
    """Looks safe: the address is checked first. Then a normal HTTP library makes the call."""
    if not outside(lookup(urlsplit(url).hostname)): return "stopped"
    request = urllib.request.Request(url, json.dumps(event).encode(), {"Content-Type": "application/json"})
    with urllib.request.build_opener(ByNameHandler).open(request, timeout=0.5) as answer: return answer.status

def lookup_within(name, seconds):
    """The customer's name server may be slow too, so nobody waits for it longer than that."""
    found = []
    asking = threading.Thread(target=lambda: found.append(lookup(name)), daemon=True)
    asking.start(); asking.join(seconds)
    return found[0] if found else None

def safe_post(url, event, limit=0.5):
    """One lookup, one check, one connection to that address. No redirect, and one clock for the whole call."""
    end = time.monotonic() + limit
    try: parts = urlsplit(url); port = parts.port or 80
    except ValueError: return "stopped"
    if parts.scheme != "http" or not parts.hostname or not all("!" <= c <= "~" for c in url): return "stopped"
    address = lookup_within(parts.hostname, limit)
    if address is None: return "no answer"
    if not outside(address): return "stopped"
    body = json.dumps(event).encode()
    target = (parts.path or "/") + ("?" + parts.query if parts.query else "")
    head = (f"POST {target} HTTP/1.1\r\nHost: {parts.netloc.rpartition('@')[2]}\r\nContent-Type: application/json\r\n"
            f"Webhook-Id: {event['id']}\r\nContent-Length: {len(body)}\r\nConnection: close\r\n\r\n")
    try:
        with socket.create_connection((address, port), max(0.001, end - time.monotonic())) as line:
            line.settimeout(max(0.001, end - time.monotonic()))
            line.sendall(head.encode() + body)
            heard = b""
            while b"\n" not in heard and len(heard) < 1024:  # three digits are enough, the rest isn't read
                left = end - time.monotonic()
                if left <= 0: return "no answer"
                line.settimeout(left)
                piece = line.recv(1024 - len(heard))
                if not piece: break
                heard += piece
        words = heard.split(b" ")
        return int(words[1][:3]) if len(words) > 1 and words[0].startswith(b"HTTP/1.") and words[1][:3].isdigit() else "no answer"
    except OSError: return "no answer"

opened = []
class Gate(BaseHTTPRequestHandler):
    """A machine inside. It has no password, because "nobody from outside can reach it"."""
    def do_GET(self): opened.append(self.command); self.send_response(200); self.send_header("Content-Length", "0"); self.end_headers()
    do_POST = do_GET
    def log_message(self, *words): pass
class Server6(Server): address_family = socket.AF_INET6

def run(server):
    threading.Thread(target=server.serve_forever, args=(0.01,), daemon=True).start()
    return server.server_port

def main():
    gate = run(Server(("127.0.0.1", 0), Gate))
    class Mover(Handler):                                    # "please call this other number"
        def answer(self, status):
            self.send_response(302); self.send_header("Location", f"http://127.0.0.1:{gate}/open"); self.send_header("Content-Length", "0"); self.end_headers()
    honest, mover = Server6(("::1", 0), Handler), Server6(("::1", 0), Mover)
    honest.on_event = mover.on_event = lambda event: 200
    p, m = run(honest), run(mover)
    cases = [("Bo's real shop", f"http://hooks.bo.example:{p}/orchard", {"hooks.bo.example": ["::1"]}),
             ("the inside address itself", f"http://127.0.0.1:{gate}/open", {}),
             ("a name for it", f"http://shop.example:{gate}/open", {"shop.example": ["127.0.0.1"]}),
             ("a name that changes its mind", f"http://twoface.example:{gate}/open", {"twoface.example": ["::1", "127.0.0.1"]}),
             ("a redirect to it", f"http://moved.example:{m}/", {"moved.example": ["::1"]})]
    print("the customer's address          check, then call        one lookup, one address")
    for what, url, names in cases:
        cells = []
        for call in (check_then_call, safe_post):
            NAMES.clear(); NAMES.update({k: list(v) for k, v in names.items()}); opened.clear()
            heard = call(url, EVENT)
            cells.append(f"{heard}, GATE OPENS" if opened else f"{heard}")
            assert not (opened and call is safe_post)
        print(f"{what:30}  {cells[0]:22}  {cells[1]}")

if __name__ == "__main__": main()
```

```text
$ python3 step6.py
the customer's address          check, then call        one lookup, one address
Bo's real shop                  200                     200
the inside address itself       stopped                 stopped
a name for it                   stopped                 stopped
a name that changes its mind    200, GATE OPENS         no answer
a redirect to it                200, GATE OPENS         302
```

The left caller does what many programs do: check, then call with a normal library. It stops the two obvious attacks and falls for the two clever ones. The right one makes one lookup and connects to that address. "No answer" in the fourth row means that it called the *public* address, where nobody listens on this port. The `302` in the last row counts as a failure, and that's the end of it. This small caller reads only the status, so it can't obey a `Retry-After`. A real one reads the headers too, under the same clock and the same 1,024 bytes.

`lookup` asks the table `NAMES` first and then the real name service, so the function is nearly ready for real calls. Before that, remove `NAMES` and the exception `PLAYS_INTERNET`, allow only `https` and port 443 (also as the default), wrap the line as [SE-24](#se-24) says, and send the seal of `seal.py` in the headers.

<a id="by-39"></a>
## `BY-39` Exercises
<!-- Build Your Own |  | From an old message to a board at the quay -->
**1. Easy.** "Paid" (version 7) arrives late, once after "canceled" (version 8), once after "new address" (version 8, still paid). Write four shops: one packs at every `order.paid`, one does the same but ignores smaller versions, one keeps the newest state, one asks the API. Which of them are right both times?

<details><summary>Answer</summary>

```python
"""Exercise 1: "paid" (version 7) got stuck in the tray and arrives after version 8. Who packs a parcel?"""
from step1 import open_shop, post
def event(number, kind, version, status): return {"id": number, "type": kind, "data": {"order": "ord_7Q2M9KX4", "version": version, "status": status}}
PAID = event("evt_5C8W2NTR", "order.paid", 7, "paid")
CASES = [("canceled, then paid", event("evt_6D9X3PVS", "order.canceled", 8, "canceled"), 0),
         ("new address, then paid", event("evt_7F2Y4QWT", "order.address_changed", 8, "paid"), 1)]

def every_paid(shop, e, api): return e["type"] == "order.paid"
def ignores_older(shop, e, api): return newest(shop, e["data"]) and e["type"] == "order.paid"
def newest_state(shop, e, api): newest(shop, e["data"]); return shop["status"] == "paid"
def asks_the_api(shop, e, api): return api["status"] == "paid"
def newest(shop, data):
    if data["version"] <= shop.get("version", 0): return False
    shop.update(data); return True

print(f"{'rule':16}{CASES[0][0]:26}{CASES[1][0]}")
for rule in (every_paid, ignores_older, newest_state, asks_the_api):
    cells = []
    for _, other, right in CASES:
        shop, parcels = {}, []
        def on_event(e):
            if rule(shop, e, other["data"]) and not parcels: parcels.append(e["data"]["order"])      # never a second one
            return 200
        door = open_shop(on_event)
        for e in (other, PAID): assert post(f"http://127.0.0.1:{door.server_port}/", e) == 200
        cells.append(f"{len(parcels)} parcel{'s' * (len(parcels) != 1)}, {'right' if len(parcels) == right else 'WRONG'}")
    print(f"{rule.__name__:16}{cells[0]:26}{cells[1]}")
```

```text
$ python3 ex1.py
rule            canceled, then paid       new address, then paid
every_paid      1 parcel, WRONG           1 parcel, right
ignores_older   0 parcels, right          0 parcels, WRONG
newest_state    0 parcels, right          1 parcel, right
asks_the_api    0 parcels, right          1 parcel, right
```

The last two. The first packs a canceled order, the second forgets a paid one. The third needs the whole state and a version in each event, the fourth needs nothing but the order's number.
</details>

**2. Medium.** Worker A takes a slip and falls asleep for longer than the lease. B takes over and delivers. Then A wakes up and writes "no answer". What must the `UPDATE` look like so that it does no harm?

<details><summary>Answer</summary>

```python
"""Exercise 2: worker A falls asleep with a slip in its hand. B takes over and delivers. Then A wakes up."""
import time
import step4
from step2 import connect, new_db, note, order_paid
from step3 import wait_for
step4.LEASE = 0.2

def careless(db, slip, attempt, heard):
    db.execute("UPDATE deliveries SET state = 'waiting', next_at = ?, heard = ? WHERE id = ?", (time.time(), heard, slip))

for write in (careless, note):
    folder, path = new_db(); a, b = connect(path), connect(path)
    a.execute("INSERT INTO endpoints VALUES (1, 'Bo', 'http://not-called.example/')")
    order_paid(a, "ord_7Q2M9KX4", "evt_5C8W2NTR")
    old = step4.claim(a)
    assert step4.claim(b) is None                            # as long as the lease holds, B gets nothing
    wait_for(lambda: a.execute("SELECT lease_until < ? FROM deliveries", (time.time(),)).fetchone()[0])
    new = step4.claim(b)
    note(b, new[0], new[1], 200)
    write(a, old[0], old[1], "no answer")
    print(f"{write.__name__:9} A had attempt {old[1]}, B attempt {new[1]}. The slip says:", *a.execute("SELECT state, heard FROM deliveries").fetchone())
```

```text
$ python3 ex2.py
careless  A had attempt 1, B attempt 2. The slip says: waiting no answer
note      A had attempt 1, B attempt 2. The slip says: delivered 200
```

The careless version puts a delivered slip back into the tray, and the shop is called once more. `note` from step 2 has two more conditions, the attempt's number and the state, so A's update matches no row.
</details>

**3. Medium.** Bo was closed for so long that Orchard gave up on three slips. Give Orchard a list, `GET /v1/events?after=...`, and let Bo compare it with his notebook. Why may he use the same function as for a call?

<details><summary>Answer</summary>

```python
"""Exercise 3: the board at the quay. Bo was closed for too long, and compares his notebook with Orchard's list of events."""
import json, os, urllib.request
from urllib.parse import parse_qs, urlsplit
from step1 import Handler, open_shop
from step2 import connect, new_db, order_paid, work
from step3 import Bo, wait_for

folder, path = new_db(); db = connect(path)
class Board(Handler):
    def do_GET(self):
        after = parse_qs(urlsplit(self.path).query).get("after", ["0"])[0]
        if not (after.isascii() and after.isdigit() and len(after) < 16): return self.answer(400)
        rows = connect(path).execute("SELECT rowid, body FROM events WHERE rowid > ? ORDER BY rowid LIMIT 2", (int(after),)).fetchall()
        body = json.dumps({"events": [json.loads(b) for _, b in rows], "next": rows[-1][0] if rows else None}).encode()
        self.send_response(200); self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body)

bo = Bo(os.path.join(folder.name, "bo.db"))
shop = open_shop(bo.on_event); port = shop.server_port
db.execute("INSERT INTO endpoints VALUES (1, 'Bo', ?)", (f"http://127.0.0.1:{port}/",))
order_paid(db, "ord_1", "evt_1"); work(db, lambda line: None)
shop.shutdown(); shop.server_close()
for n in (2, 3, 4): order_paid(db, f"ord_{n}", f"evt_{n}")
work(db, lambda line: None)                                  # five attempts each, and nobody is there
print("Slips given up:", db.execute("SELECT count(*) FROM deliveries WHERE state = 'failed'").fetchone()[0], " in Bo's notebook:", bo.count("notebook"))
board = open_shop(None); board.RequestHandlerClass = Board
after = 0
while after is not None:
    with urllib.request.urlopen(f"http://127.0.0.1:{board.server_port}/v1/events?after={after}", timeout=2) as page: page = json.load(page)
    for event in page["events"]: bo.on_event(event)          # the same door as a call: known numbers change nothing
    after = page["next"]
wait_for(lambda: bo.count("notebook WHERE state = 'done'") == 4)
print("After reading the board:", bo.count("notebook"), "lines,", bo.count("parcels"), "parcels")
```

```text
$ python3 ex3.py
Slips given up: 3  in Bo's notebook: 1
After reading the board: 4 lines, 4 parcels
```

`on_event` ignores numbers that it knows, so reading the list from the very beginning is harmless: `evt_1` comes a second time and stays one parcel.
</details>

**4. On paper.** The biggest shop is slow after a release and takes 2 s for each answer. It gets 11.574 events a second, on at most 10 connections. What happens to it, and what to the others?

<details><summary>Answer</summary>

10 connections / 2 s = 5 calls a second. 11.574 − 5 = 6.574 slips a second are left over, about 23,700 in an hour. To keep up it would need 11.574 × 2 = 23.1 connections. The others need 20.8 connections and have 90, so they notice nothing. And the shop's own log shows no error at all, only news that gets older and older. That's why the age of its oldest slip belongs on its page.
</details>

The other programs of this page print the tables of Levels 2 and 3: `request.py`, `schedule.py`, `capacity.py`, `timeline.py`, `queues.py`, `addresses.py`, `drip.py`, `seal.py`, and with PostgreSQL 17 `claim.py` and `tray.py`.

# Reference
What people get wrong, the words, and the sources.

<a id="rf-40"></a>
## `RF-40` Common Mistakes
<!-- Reference | Looking things up | Which beliefs about webhooks are wrong, and why -->
| Belief | What's true |
|---|---|
| "A webhook is a special protocol" | It's an ordinary `POST`. Only the direction is unusual |
| "200 means that the shop has done its work" | It means "I have it". The work comes afterwards |
| "A good sender delivers exactly once" | It can't know whether a lost answer was a yes. It can call at least once, and the receiver makes it once |
| "The events come in the right order" | Each slip has its own repetitions, so an old one can overtake a new one |
| "A dead shop is the danger" | A shop that refuses costs 80 ms. The one that picks up and says nothing costs 10 s |
| "I've set a timeout of 10 s" | Of silence, in many libraries. The whole call needs a clock of its own |
| "I checked the URL when it was saved" | The name can lead somewhere else today. Check at each call, and connect to what you checked |
| "The caller's address proves who it is" | It proves the building. The signature proves the caller |
| "The platform will keep trying" | GitHub never repeats by itself, Shopify stops after 4 hours |

<a id="rf-41"></a>
## `RF-41` Glossary
<!-- Reference |  | Terms with their place at the harbor -->
| Term | At the harbor |
|---|---|
| **Webhook** | "I'll phone you when she's in" |
| **Polling** | "Is the Solveig in?" every ten minutes |
| **Endpoint** | a telephone number on the list |
| **Delivery, slip** | "Bo, news 417, again in five minutes" |
| **Fan-out** | one landing, eleven slips |
| **At least once** | call again until you hear "got it" |
| **Lease** | the slip is borrowed, and falls back into the tray |
| **Fencing token** | "this is the second time that this slip is out, so your old one doesn't count" |
| **Limit per endpoint** | nobody has two of the four lines |
| **Server-side request forgery** | a stranger's number rings at the lock gate |
| **DNS rebinding** | the directory says something else when you look again |
| **Egress proxy** | one switchboard for all calls to the outside |
| **Reconciliation** | comparing the notebook with the board every evening |
| **TTL** | an age after which a slip is thrown away |

<a id="rf-42"></a>
## `RF-42` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | GitHub, Best practices for using webhooks, read December 2026 [link](https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks) | `read` |
| <a id="r2"></a>2 | Standard Webhooks, specification [link](https://raw.githubusercontent.com/standard-webhooks/standard-webhooks/0b7180a233eee5cc91dfaed6bef7d87379fe5ddc/spec/standard-webhooks.md) | `read` |
| <a id="r3"></a>3 | Stripe, Receive Stripe events in your webhook endpoint, read December 2026 [link](https://docs.stripe.com/webhooks.md?locale=en-US) | `read` |
| <a id="r4"></a>4 | Stripe, How events work, read December 2026 [link](https://docs.stripe.com/event-destinations.md?locale=en-US) | `read` |
| <a id="r5"></a>5 | GitHub, Webhook events and payloads, read December 2026 [link](https://docs.github.com/en/webhooks/webhook-events-and-payloads) | `read` |
| <a id="r6"></a>6 | Shopify, Verify webhook deliveries, read December 2026 [link](https://shopify.dev/docs/apps/build/webhooks/subscribe/https) | `read` |
| <a id="r7"></a>7 | Slack, The Events API, read December 2026 [link](https://docs.slack.dev/apis/events-api/) | `read` |
| <a id="r8"></a>8 | PostgreSQL 17, SELECT, "The Locking Clause" [link](https://www.postgresql.org/docs/17/sql-select.html) | `read` |
| <a id="r9"></a>9 | Buildkite, report on the incident of May 7, 2026, posted May 21, 2026 [link](https://www.buildkitestatus.com/incidents/98sd15lxsxr3) | `read` |
| <a id="r10"></a>10 | Python 3.14, `urllib.request` [link](https://docs.python.org/3.14/library/urllib.request.html) | `read` |
| <a id="r11"></a>11 | AWS Security Blog, Add defense in depth ... with enhancements to the EC2 Instance Metadata Service [link](https://aws.amazon.com/blogs/security/defense-in-depth-open-firewalls-reverse-proxies-ssrf-vulnerabilities-ec2-instance-metadata-service/) | `read` |
| <a id="r12"></a>12 | Orange Tsai, How I Chained 4 vulnerabilities on GitHub Enterprise, July 2017 [link](https://blog.orange.tw/posts/2017-07-how-i-chained-4-vulnerabilities-on/) | `read` |
| <a id="r13"></a>13 | IANA, IPv4 Special-Purpose Address Registry [link](https://www.iana.org/assignments/iana-ipv4-special-registry/iana-ipv4-special-registry-1.csv) | `read` |
| <a id="r14"></a>14 | RFC 9110, HTTP Semantics, June 2022, section 15.4.3 [link](https://www.rfc-editor.org/rfc/rfc9110.txt) | `read` |
| <a id="r15"></a>15 | Stripe, Smokescreen, README [link](https://raw.githubusercontent.com/stripe/smokescreen/05f967da62becd36a3eff60c02af8ffe7383f839/README.md) | `read` |
| <a id="r16"></a>16 | Stripe, Domains and IP addresses, read December 2026 [link](https://docs.stripe.com/ips.md?locale=en-US) | `read` |
| <a id="r17"></a>17 | GitHub, `GET /meta`, field `hooks`, read December 23, 2026 [link](https://api.github.com/meta) | `read` |
| <a id="r18"></a>18 | CloudEvents, HTTP 1.1 Web Hooks for Event Delivery, 1.0.3-wip [link](https://raw.githubusercontent.com/cloudevents/spec/71ff3feb715c1b4fec8ef2b7e647ae1fa4b13089/cloudevents/http-webhook.md) | `read` |
| <a id="r19"></a>19 | GitHub, Redelivering webhooks, read December 2026 [link](https://docs.github.com/en/webhooks/testing-and-troubleshooting-webhooks/redelivering-webhooks) | `read` |
| <a id="r20"></a>20 | GitHub, Handling webhook deliveries, read December 2026 [link](https://docs.github.com/en/webhooks/using-webhooks/handling-webhook-deliveries) | `read` |
| <a id="r21"></a>21 | Stripe, Process undelivered webhook events, read December 2026 [link](https://docs.stripe.com/webhooks/process-undelivered-events.md?locale=en-US) | `read` |
| <a id="r22"></a>22 | WorkOS, Elevated Webhook Delays, postmortem of September 17, 2025 [link](https://status.workos.com/incidents/f5yz2l096rzl) | `read` |
| <a id="r23"></a>23 | GitHub, October 21 post-incident analysis, October 30, 2018 [link](https://github.blog/news-insights/company-news/oct21-post-incident-analysis/) | `read` |
| <a id="r24"></a>24 | GitHub, Handling failed webhook deliveries, read December 2026 [link](https://docs.github.com/en/webhooks/using-webhooks/handling-failed-webhook-deliveries) | `read` |
| <a id="r25"></a>25 | Shopify, HTTPS webhook delivery, copy of April 19, 2024 [link](https://web.archive.org/web/20240419014225/https://shopify.dev/docs/apps/webhooks/configuration/https) | `read` |
| <a id="r26"></a>26 | GitLab Critical Security Release 10.5.6, March 20, 2018 [link](https://web.archive.org/web/20200101/https://about.gitlab.com/releases/2018/03/20/critical-security-release-gitlab-10-dot-5-dot-6-released/) | `read` |
| <a id="r27"></a>27 | GitLab Security Release 11.5.1, November 28, 2018 [link](https://web.archive.org/web/20200101/https://about.gitlab.com/releases/2018/11/28/security-release-gitlab-11-dot-5-dot-1-released/) | `read` |
| <a id="r28"></a>28 | GitLab Security Release 11.11.1, June 3, 2019 [link](https://web.archive.org/web/20200101/https://about.gitlab.com/releases/2019/06/03/security-release-gitlab-11-dot-11-dot-1-released/) | `read` |
| <a id="r29"></a>29 | GitLab Security Release 12.1.2, July 29, 2019 [link](https://web.archive.org/web/20200101/https://about.gitlab.com/releases/2019/07/29/security-release-gitlab-12-dot-1-dot-2-released/) | `read` |
| <a id="r30"></a>30 | Google Cloud, View and query VM metadata, read December 2026 [link](https://docs.cloud.google.com/compute/docs/metadata/querying-metadata) | `read` |
| <a id="r31"></a>31 | Microsoft, Azure Instance Metadata Service, read December 2026 [link](https://learn.microsoft.com/en-us/azure/virtual-machines/instance-metadata-service) | `read` |
| <a id="r32"></a>32 | Microsoft, What is IP address 168.63.129.16?, read December 2026 [link](https://learn.microsoft.com/en-us/azure/virtual-network/what-is-ip-address-168-63-129-16) | `read` |
| <a id="r33"></a>33 | Google Cloud, About VM metadata, read December 2026 [link](https://docs.cloud.google.com/compute/docs/metadata/overview) | `read` |
