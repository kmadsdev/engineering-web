<!-- ENG-14.29 | deep | M -->
# 5xx Server Errors
`ENG-14.29` [Backend & APIs](../../README.md) › API Contracts › HTTP Status Codes · about 61 minutes

When a web page says "502 Bad Gateway", a program on the way has given up. The numbers from 500 to 599 say: the fault isn't yours, it's on our side. But the number tells who noticed something, not what happened, and after some of them the work was done all the same. After this page you can tell which program wrote an error, decide whether it's safe to ask again, set time limits in the right order, find the 502s that come out of nowhere, and explain why three dashboards show three error rates for the same four minutes.

**Needs**: [4xx Client Errors](../4xx-client-errors/README.md), [Forward vs Reverse Proxy](../../../networking/proxies-cdns/forward-vs-reverse-proxy/README.md). **Leads to**: [Timeouts & Deadlines](../../../reliability-performance/resilience-patterns/timeouts-deadlines/README.md), [Retries with Backoff & Jitter](../../../reliability-performance/resilience-patterns/retries-with-backoff-jitter/README.md), [Idempotency](../../correctness-patterns/idempotency/README.md), [Service Level Indicators (SLIs)](../../../reliability-performance/reliability-targets/service-level-indicators/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 9 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Phone Behind the Counter</a></td><td>Why Mr. Pham can only tell what he heard on the phone</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Two Cupboards on Friday</a></td><td>How "no answer" turns into one cupboard too many</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Number on the Order Slip</a></td><td>How a second order for the same cupboard stays harmless</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Kiosk to Web Shop</a></td><td>Which part of a web shop is the phone, the depot and the order book</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 13 minutes</td></tr>
    <!-- Four Codes -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Four Codes</h3>
    <h8>Two know, two were waiting</h8></td>
    <td nowrap><code>FC-05</code></td><td><a href="#fc-05">500 Internal Server Error</a></td><td>What an accident may tell the caller, and what it must not</td></tr>
    <tr><td nowrap><code>FC-06</code></td><td><a href="#fc-06">502 Bad Gateway</a></td><td>Refused, cut off or unreadable, as seen by the program in front</td></tr>
    <tr><td nowrap><code>FC-07</code></td><td><a href="#fc-07">503 Service Unavailable</a></td><td>A server that knows it can't, and may say until when</td></tr>
    <tr><td nowrap><code>FC-08</code></td><td><a href="#fc-08">504 Gateway Timeout</a></td><td>The program that stopped waiting, and the work that goes on behind it</td></tr>
    <!-- Outcome & Repetition -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Outcome & Repetition</h3>
    <h8>What became of the order</h8></td>
    <td nowrap><code>OU-09</code></td><td><a href="#ou-09">Ambiguous Outcomes</a></td><td>Which 5xx may follow a stored order, and how to find out</td></tr>
    <tr><td nowrap><code>OU-10</code></td><td><a href="#ou-10">Timeout Ordering</a></td><td>Why 5, 10, 30 and 60 seconds, and what the wrong order costs</td></tr>
    <tr><td nowrap><code>OU-11</code></td><td><a href="#ou-11">Retryable Responses</a></td><td>Which 5xx may be repeated, by method, and by whom</td></tr>
    <tr><td nowrap><code>OU-12</code></td><td><a href="#ou-12">Dependency Failures</a></td><td>What to answer when the bank behind your service fails</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 25 minutes</td></tr>
    <!-- Two Slow Motions -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Two Slow Motions</h3>
    <h8>Seconds, then milliseconds</h8></td>
    <td nowrap><code>SL-13</code></td><td><a href="#sl-13">504 in Slow Motion</a></td><td>Second by second, how one slow order becomes two</td></tr>
    <tr><td nowrap><code>SL-14</code></td><td><a href="#sl-14">Keep-Alive Race</a></td><td>How two healthy programs make a 502 out of a quiet connection</td></tr>
    <!-- Keep-Alive in Numbers -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Keep-Alive in Numbers</h3>
    <h8>How often it happens</h8></td>
    <td nowrap><code>KA-15</code></td><td><a href="#ka-15">Odds of the Race</a></td><td>Which connections meet the race, and how many orders that costs</td></tr>
    <!-- Authors of an Error -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Authors of an Error</h3>
    <h8>Who wrote this?</h8></td>
    <td nowrap><code>AU-16</code></td><td><a href="#au-16">Error Page Fingerprints</a></td><td>How body, Server and Via show which program is speaking</td></tr>
    <tr><td nowrap><code>AU-17</code></td><td><a href="#au-17">Same Failure, Other Number</a></td><td>What five gateways say when the service refuses, breaks off or stays silent</td></tr>
    <tr><td nowrap><code>AU-18</code></td><td><a href="#au-18">Vendor Codes (499, 520, 524)</a></td><td>What 499 and 520 to 526 mean, and why no standard has them</td></tr>
    <!-- Running It -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Running It</h3>
    <h8>Counting and replacing</h8></td>
    <td nowrap><code>OP-19</code></td><td><a href="#op-19">Error Rate Measurement</a></td><td>Why client, gateway and service report three numbers for the same minutes</td></tr>
    <tr><td nowrap><code>OP-20</code></td><td><a href="#op-20">Deployment 502s</a></td><td>Where the few 502s of every release come from, and how they go away</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Two gateways and a race</h8></td>
    <td nowrap><code>RC-21</code></td><td><a href="#rc-21">Cloudflare, July 2, 2019</a></td><td>27 minutes of 502, written by servers that still had free processors</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">Cloudflare, November 18, 2025</a></td><td>One file, two proxies: one said 5xx, the other one gave wrong answers with 200</td></tr>
    <tr><td nowrap><code>RC-23</code></td><td><a href="#rc-23">Firefox-CI, 2024</a></td><td>40,000 errors a day that no service had logged, and two causes from this page</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 11 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>A depot in five steps</h8></td>
    <td nowrap><code>BY-24</code></td><td><a href="#by-24">Depot & Its Six Days</a></td><td>A client, a gateway, a service and a store that fail on command</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Asking Again, With and Without a Number</a></td><td>Why no client can be careful enough, and one small lock in the store can</td></tr>
    <tr><td nowrap><code>BY-26</code></td><td><a href="#by-26">Break It: Deploy Without Draining</a></td><td>Eight orders, four of them under way, and a new version</td></tr>
    <tr><td nowrap><code>BY-27</code></td><td><a href="#by-27">Exercises</a></td><td>Four tasks, from choosing a number to finding a race</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-28</code></td><td><a href="#rf-28">Symptom Table</a></td><td>From the number and its author to the first things to check</td></tr>
    <tr><td nowrap><code>RF-29</code></td><td><a href="#rf-29">Common Mistakes</a></td><td>Which beliefs about 5xx are wrong, and why</td></tr>
    <tr><td nowrap><code>RF-30</code></td><td><a href="#rf-30">Formulas & Glossary</a></td><td>Waiting orders, the race, orders lost per release, and all terms</td></tr>
    <tr><td nowrap><code>RF-31</code></td><td><a href="#rf-31">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A kiosk with a telephone. No computer needed.

<a id="id-01"></a>
## `ID-01` Phone Behind the Counter
<!-- The Idea | A scene | Why Mr. Pham can only tell what he heard on the phone -->
Mr. Pham's kiosk at the railway station is small. Parcels fit behind the newspapers, a cupboard doesn't. For everything big he phones the depot at the edge of town. Sunniva answers there. She calls into the hall for Ole, who stands at the shelves and keeps the order book.

Mr. Pham has never been to the depot. Whatever he knows about it comes through the phone.

![A red telephone booth stands in tall grass in front of an old gray house](./figures/telephone-booth.jpg)
*Figure 1: Whoever calls from here knows about the other end only what comes through the line. This booth stands in the Scottish Highlands. Photo: Karora, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Telephone_booth_in_the_Scottish_Highlands.jpg). Scaled down.*

![On the left Lotte stands at the kiosk of Mr. Pham. A telephone line leads through a wall to the depot. There Sunniva sits at the phone, and Ole stands at the shelves with the order book](./figures/kiosk-and-depot.svg)
*Figure 2: Lotte sees Mr. Pham. Mr. Pham hears Sunniva. Only Ole sees the cupboard. Everybody knows just the next person.*

Lotte wants a cupboard delivered. On a good day Mr. Pham hears "done, it's in the book", and tells her so. On a bad day he hears one of five things:

![Six small pictures of phone calls. Sunniva says done, she says she spilled coffee over today's list, she says they are full until two. Then the line is dead, then she is cut off in the middle of a word, then there is only silence. Below each stands what Mr. Pham tells Lotte](./figures/six-calls.svg)
*Figure 3: In the upper row Mr. Pham passes on what Sunniva said. In the lower row nobody said anything, and he can only tell what he noticed himself.*

That's the difference this whole page is about. "We're full" comes from somebody who knows. "I got no proper answer" and "they didn't answer in time" come from somebody who was only holding the phone.

<a id="id-02"></a>
## `ID-02` Two Cupboards on Friday
<!-- The Idea |  | How "no answer" turns into one cupboard too many -->
The worst of the five is the silence. Sunniva says "one moment" and calls for Ole. Ole is slow that day, but he isn't idle. After half a minute Mr. Pham can't keep the line busy any longer and hangs up.

![Four pictures. Lotte orders a cupboard. Mr. Pham hangs up after half a minute and says they didn't answer in time. In the hall Ole writes the cupboard into his book. Lotte has ordered again, and on Friday two cupboards stand in front of her door](./figures/two-cupboards.svg)
*Figure 4: Nobody lied, and nobody made a mistake that they could see. "No answer in time" was true, and the cupboard was on its way.*

1. Lotte orders. Mr. Pham phones, and Sunniva says "one moment".
2. After half a minute he hangs up: "They didn't answer in time."
3. A little later Ole has found the cupboard and writes the order into his book. He doesn't know that nobody is listening.
4. Lotte has already ordered again. She hears "no answer in time" a second time and goes home without a cupboard, as she thinks. On Friday two of them stand in front of her door.

**"I heard no answer" isn't the same as "it wasn't done".** Mr. Pham's sentence was about the phone. Lotte heard a sentence about the cupboard.

<a id="id-03"></a>
## `ID-03` Number on the Order Slip
<!-- The Idea |  | How a second order for the same cupboard stays harmless -->
Lotte could ask first: "Is my cupboard in the book?" That's better than nothing, and it helps when Ole is already finished. But if he's still looking for the cupboard, the honest answer is "no, nothing here", she orders again, and Friday brings two.

The cure is a number. Every order slip has one, and Lotte keeps the same slip when she asks again. Ole writes the number into his book **before** he starts to look.

![Four pictures. Lotte's order slip has the number 12. Ole writes 12 into his book before he looks for the cupboard. Lotte orders again with the same slip, and Ole finds number 12 in his book. On Friday one cupboard arrives](./figures/slip-number.svg)
*Figure 5: The second call doesn't make a second cupboard. It only asks about the first one, even while Ole is still looking for it.*

Now Lotte may ask as often as she likes. She doesn't need to find out what happened the first time.

And there's a second cure, for the silence itself: Ole gives up first. If he hasn't found the cupboard after five seconds, he stops, crosses out number 12, and says so. Then Sunniva has something true to tell long before Mr. Pham gets tired.

![Three pictures. After five seconds Ole stops looking and crosses out number 12. Sunniva says that nothing was ordered. Mr. Pham tells Lotte, long before half a minute is over](./figures/ole-stops.svg)
*Figure 6: It's still a no. But it comes early, from somebody who knows, and Lotte doesn't have to guess.*

The number has to be crossed out. If 12 stayed in the book, Lotte's next call would hear "we're on it", and nobody would be.

<a id="id-04"></a>
## `ID-04` From Kiosk to Web Shop
<!-- The Idea |  | Which part of a web shop is the phone, the depot and the order book -->
A web shop is built in the same way. The app on your phone talks to a program at the entrance. That one talks to a second program, and only the second one talks to the store where the orders are kept. Each knows just the next one. If something goes wrong behind the entrance, the app gets a number that begins with a **5**.

![Lotte is the client, Mr. Pham the gateway, Sunniva the service and Ole the database. The numbers 500 and 503 come from the service, 502 and 504 from the gateway](./figures/web-shop.svg)
*Figure 7: The same four people as programs. The number shows who is speaking: 500 and 503 usually come from the one who knows, 502 and 504 from the one who was only waiting.*

| Word | At the kiosk | In plain words |
|---|---|---|
| **Client** | Lotte | the program that asks |
| **Gateway** | Mr. Pham | the program at the entrance. It passes questions on and answers back |
| **Service** | Sunniva | the program that does the work, or has it done |
| **Database** | Ole with his book | the place where orders are kept for good |
| **Connection** | the open phone line | the way on which two programs talk |
| **Time limit** | half a minute, then he hangs up | how long one waits before giving up |
| **500** | "I spilled coffee over today's list" | something broke that nobody had planned for |
| **502** | "I got no proper answer from back there" | the line was dead, or the answer broke off |
| **503** | "We're full, call again at two" | not now. Sometimes with a time |
| **504** | "They didn't answer in time" | silence until the time limit was over |

**Where the picture stops being true.** Lotte hears Mr. Pham's voice and knows that he isn't Sunniva. A program gets only a number and a few lines, and has to look for the author. Sunniva has one phone, a service holds hundreds of calls at once. And Ole would wonder about two cupboards for the same door. A database doesn't wonder, it stores what it's told.

**Where you've met it.** "502 Bad Gateway" on a white page, when a website is down for a few minutes. "We'll be back soon" during maintenance is often a 503. And the warning "please don't press the button twice" at a checkout is there because of the two cupboards.

**In one breath**: a number that begins with 5 says that the fault isn't yours. It tells you who noticed the trouble, and not what became of your order: after "no answer" it may be done, not done, or still under way. So ask again only with the same slip number, and let the one at the back give up first.

Which of the numbers may you trust, and how long should each of the four wait?

# Level 2: How it works
The kiosk grows: instead of one order a day there are 23 orders a second, and the four people are programs. Mr. Pham's counter is again **Orchard**, the fictional API for online shops from [4xx Client Errors](../4xx-client-errors/README.md).

| Word | Meaning |
|---|---|
| **HTTP** | the language of the web: a request, and an answer that begins with a status code |
| **Status code** | the three digits. 2 = done, 4 = the caller has to do something, 5 = the server's side failed |
| **Method** | the first word of a request: `GET` reads, `POST` creates something new |
| **Header field** | one line about the message, name and value: `Retry-After: 7200` |
| **Body** | the content, after the headers |
| **Proxy** | a program that passes requests on. A gateway is one that stands in front of a company's own servers |
| **Upstream** | from the gateway's view: the server behind it that should answer |
| **Instance** | one running copy of a program. The order service has six |
| **Commit** | the moment when a database makes a change final |
| **Idempotent** | doing it twice has the same effect as doing it once |
| **Key** | the number on Lotte's order slip, sent along with the order. Here it's the field `reference` in the body, many APIs use a header `Idempotency-Key` |
| **Idle connection** | an open line on which nobody is speaking. Programs keep it for the next request, because opening a new one costs time |
| **Port** | the door number of a program on its computer. "Refused" means that nobody is behind this door |
| **NGINX** | a widely used gateway program. Apache, HAProxy and Envoy are others |
| **Deploy** | replacing the running program by a new version |

![The way of one order. Lotte's client, the gateway, the order service with six instances and the database stand in a row, with their time limits of 60, 30, 10 and 5 seconds](./figures/path.svg)
*Figure 8: Four programs and three connections. Each connection can fail alone, and each program has its own patience.*

One order goes this way:

1. The client sends `POST /v1/orders` to the gateway and waits.
2. The gateway picks one of the six instances and sends the same request over a connection of its own.
3. The service checks the order and asks the database to store it.
4. The database commits. **From now on the order exists**, whatever happens to the answer.
5. The service answers `201 Created`, and the gateway copies this answer to the client.

Steps 2 to 5 can break at every point. After step 4 a break costs only the answer.

## Reference path
| Parameter | Value | Origin |
|---|---|---|
| The order | `POST /v1/orders` with `{"reference":"slip-12"}`. It creates `ord_7Q2M9KX4`, the order that 4xx Client Errors changes later | set |
| Lotte | the program of Mrs. Duarte's shop, as on that page | set |
| Time limits | client 60 s, gateway 30 s, service 10 s, database 5 s | set |
| The bad day | the search for the cupboard is slow: each order takes Ole 42 s | set |
| Orders | 2,000,000 a day = 23 a second | set, calc |
| Order service | 6 instances. When one stops, the gateways know it 2 s later | set |
| Idle connections | the gateway keeps them for 60 s, the default of NGINX [[4]](#r4). The service closes them after 5 s, near the default of Node.js, which announces 5 s and closes after 6 [[5]](#r5) | source, set |
| A good day | an order takes 0.1 s from the gateway's view | set |
| Way from the gateway to the service and back | 0.5 ms | typ |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="fc-05"></a>
## `FC-05` 500 Internal Server Error
<!-- Four Codes | Two know, two were waiting | What an accident may tell the caller, and what it must not -->
Sunniva's coffee: something happened that nobody had planned for. The HTTP standard (RFC 9110) calls it "an unexpected condition" [[1]](#r1). In a program that's nearly always an error that no line of code caught, so the framework around it answers with 500.

| | Good | Bad |
|---|---|---|
| Body | `{"type":"https://api.orchard.example/problems/our-mistake","status":500,"request":"req_5f1c9a7e3b2d4c6f8a0e1b2c"}` | `KeyError: 'list of today' at /srv/orders/app.py line 88, db=orders-1.internal` |
| The caller learns | it's not my fault, and which number to give to support | your language, your folders, the name of your database |
| Who can use it | you, because the log has the same number | an attacker, who begins by collecting exactly this [[20]](#r20) |

- **Write the details into the log, never into the answer.** The number `request` connects the two.
- **A 500 says nothing about the order.** The bug can sit before the commit or after it.
- **Repeating rarely helps.** The same bug gives the same 500. One more try is enough.
- **501** is a different thing: the server doesn't know this method at all, for any address [[1]](#r1). A method that only this address doesn't allow is `405`. And **505** means that the server doesn't speak this version of HTTP.

The body above is in a common form for errors, a small JSON object with a `type` and a `status`. [Problem Details](../problem-details/README.md) describes it.

<a id="fc-06"></a>
## `FC-06` 502 Bad Gateway
<!-- Four Codes |  | Refused, cut off or unreadable, as seen by the program in front -->
Mr. Pham's "I got no proper answer from back there". A 502 is written by the gateway, and it means: I asked the server behind me, and what came back wasn't a valid answer [[1]](#r1).

| What the gateway noticed | On the phone | Usual cause | Was the order made? |
|---|---|---|---|
| connection refused | the line is dead | the service isn't running, or was just restarted | no, it never arrived |
| connection closed before the answer | hung up in the middle of a word | the service crashed, was stopped, or closed an idle line | **nobody here knows** |
| the answer isn't HTTP | she speaks another language | wrong port, a header that's too large | probably |

- **Your service's log may be empty**, because the service never saw the request, or died before writing a line. The gateway's log has the reason in words. Begin there.
- **Rows 1 and 2 have the same number and opposite consequences.** After "refused" a second try is always safe. After "closed" it isn't.
- **With several instances the client may never see row 1.** NGINX hands a refused order to the next instance by itself, also a `POST`, because nothing had been sent [[3]](#r3). The 502 comes when no instance is left, or from a gateway that doesn't try another one.
- **Not every program says 502 here.** [Level 3](#au-17) shows five that disagree.

<a id="fc-07"></a>
## `FC-07` 503 Service Unavailable
<!-- Four Codes |  | A server that knows it can't, and may say until when -->
Sunniva's "we're full, call again at two". It's the only one of the four that's said on purpose: the server is overloaded or being repaired, and expects that to pass [[1]](#r1).

```http
HTTP/1.1 503 Service Unavailable
Retry-After: 7200
Content-Type: application/problem+json

{"type":"https://api.orchard.example/problems/no-free-place","status":503}
```

7,200 seconds are two hours: Lotte asked at noon.

- **Say it early.** A 503 after 1 ms costs nearly nothing. A 504 after 30 s has occupied a place in three programs for 30 s. [Load Shedding](../../../reliability-performance/resilience-patterns/load-shedding/README.md) decides whom to refuse.
- **Say it before the work, and then keep to it.** Clients like to read a 503 as "nothing was done". Promise that only for the 503s that your own service writes, and mark them, for example with `"by":"service"`. If the service answers 503 after an unclear database call, the body has to say that too.
- **503 or 429?** "Everybody has to wait" is 503. "You alone have asked too often" is another number, `429`, with the problem type `rate-limit`. It begins with a 4 because the [caller has to slow down](../4xx-client-errors/README.md).
- **`Retry-After` says after how many seconds to come back, and it sends everybody back at the same second.** Add a random part, or the depot is full again at two sharp. [429 & Retry-After](../../rate-limiting/429-retry-after/README.md) computes it.

<a id="fc-08"></a>
## `FC-08` 504 Gateway Timeout
<!-- Four Codes |  | The program that stopped waiting, and the work that goes on behind it -->
"They didn't answer in time." Again the gateway speaks, and it speaks about its own patience: it "did not receive a timely response" from the server behind it [[1]](#r1). NGINX waits 60 s by default, counted from one piece of the answer to the next, and not for the whole answer [[3]](#r3).

- **A 504 stops nothing.** The gateway closes its line. The service notices that when it tries to write its answer, and the database doesn't notice at all.
- **It's the most expensive no.** One order occupied a place in the gateway, in the service and in the database for 30 s. Every second 23 new ones arrive, and each stays for 30, so 23 × 30 = 690 orders wait at the same time (**calc**, this is [Little's Law](../../../reliability-performance/performance-laws/littles-law/README.md)). On a good day with 0.1 s each it's about 2.
- **Raising the limit is seldom the cure.** Lotte waits longer and Ole isn't faster. First ask why it takes 30 s.

<a id="ou-09"></a>
## `OU-09` Ambiguous Outcomes
<!-- Outcome & Repetition | What became of the order | Which 5xx may follow a stored order, and how to find out -->
Lotte's real question isn't "what went wrong?" but "do I have a cupboard?" Here's the small depot from [Build your own](#by-24) on six different days. The last column counts the orders in Ole's book when the answer came, and again later:

```text
$ python3 step1.py
day at the depot   Lotte gets   written by   orders in Ole's book: now, later
fine               201          service      1, 1
coffee             500          service      0, 0
full               503          service      0, 0
away               502          gateway      0, 0
hangs up           502          gateway      1, 1
slow               504          gateway      0, 1
```

- **`away` and `hangs up` look exactly the same to Lotte**: 502, written by the gateway. In one case there's no order, in the other there's one.
- **`slow` changes while you look.** At the moment of the 504 the book was empty.
- **`coffee`** had its accident before the order was written. With the bug one line lower, there would be an order here too.

| Answer | The order exists? | What the client should store |
|---|---|---|
| `201` | yes | "ordered" |
| `503`, said before the work | no | "not ordered" |
| `500`, `502`, `504`, or no answer at all | **unknown** | "unknown", never "failed" |

Three ways lead from "unknown" to an answer:

1. **Ask again with the same key**, the slip number from Level 1. The service finds the first order, or makes it now. This works in every case, if the service [stores the key in the same step as the order](../../correctness-patterns/idempotency/README.md).
2. **Look first**: `GET /v1/orders?reference=slip-12`. "It's there" is a safe answer. "It isn't there" only means *not yet*.
3. **Compare later**, once a day, both lists side by side. That's [Reconciliation](../../correctness-patterns/reconciliation/README.md), and it catches what the first two missed.

<a id="ou-10"></a>
## `OU-10` Timeout Ordering
<!-- Outcome & Repetition |  | Why 5, 10, 30 and 60 seconds, and what the wrong order costs -->
If Mr. Pham gives up first, all he can say is "no answer". If Ole gives up first, he can say "I stopped, nothing is written", and this true sentence travels to the front. So the one at the back has to give up first. The same slow day, on which Ole needs 42 s, with five settings:

```text
$ python3 step4.py
store service gateway client   Lotte gets        after   orders at 50 s
    5      10      30     60   503 by service      5 s   0   nothing written
    -      10      30     60   503 by service     10 s   1   database silent, outcome unknown
    -       -      30     60   504 by gateway     30 s   1   no answer in time
    -       -       -     60   201 by service     42 s   1
    5      10      30      4   --- by nobody       4 s   0
```

![Two groups of four bars on an axis from 0 to 60 seconds. In the right order the database stops after 5 seconds and all others end with it. Without the inner limits the gateway stops at 30 seconds, and the database works on until 42](./figures/limits.svg)
*Figure 9: Above, everybody is free after 5 s, and the answer is true. Below, Lotte hears "no answer" at 30 s, and the order is written at 42 s. Values of step4.py.*

- **Row 1**: the database stops the *work* after 5 s and undoes it. The service can say something true: nothing was written.
- **Row 2**: the service stops only the *waiting*. It says 503, and the order comes all the same. An inner limit helps most if it ends the work.
- **Row 3** is Lotte's day.
- **Row 4** shows that no limit at all isn't "wrong order", just slow: 42 s, one order, a true answer. It breaks as soon as Ole needs 61.
- **Row 5**: the client leaves after 4 s and gets no number. This time nothing was written, but only because the database gave up a second later. Lotte can't know that.

The rule: **each limit is longer than everything behind it together**, tries and pauses included. If the gateway asks a second instance after the first one was silent, 2 × 10 s for the service must fit into its 30 s, and they do (**calc**). It may do that for a `GET`, not for Lotte's `POST`. A limit says how long one waits. The better tool is a deadline that travels with the request, described in [Timeouts & Deadlines](../../../reliability-performance/resilience-patterns/timeouts-deadlines/README.md).

Even the right order leaves a gap: the database can commit after 4.9 s, and the line can break on the way back. That's why limits don't replace the key.

<a id="ou-11"></a>
## `OU-11` Retryable Responses
<!-- Outcome & Repetition |  | Which 5xx may be repeated, by method, and by whom -->
Two questions decide, as with any [retry](../../../reliability-performance/resilience-patterns/retries-with-backoff-jitter/README.md): can it work a moment later, and is a second time harmless?

| Answer | `GET`, `PUT`, `DELETE` | `POST` with a key | `POST` without a key |
|---|---|---|---|
| connection refused | yes | yes | yes, nothing arrived |
| `503` | yes, after `Retry-After` | yes, after `Retry-After` | only if the service itself wrote it *and* promises "nothing done". [Some gateways](#au-17) write 503 for a broken connection too: then like 502 |
| `502`, `504`, connection broken | yes | yes, with the **same** key | **no**. Look, then ask a person |
| `500` | once | once, same key | no |
| `501`, `505` | no | no | no |

The standard says it like this: a client shouldn't repeat a non-idempotent request by itself, unless it knows that the first one was never applied, or that twice is harmless [[1]](#r1).

- **Only one program on the way should repeat**, and for a `POST` that's the client. The standard forbids a proxy to repeat it by itself [[1]](#r1). Tries multiply: if both try twice, Ole hears of the cupboard up to 2 × 2 = 4 times, and three programs with three tries each make 3 × 3 × 3 = 27. Exercise 2 plays the four.
- **A key helps only if it stays the same.** A new key for the second try is a second order.
- **Stop after a few tries, and wait longer each time.** An overloaded service gets worse with every repetition.

<a id="ou-12"></a>
## `OU-12` Dependency Failures
<!-- Outcome & Repetition |  | What to answer when the bank behind your service fails -->
Behind Sunniva stand others too: a bank, a carrier. If the bank is down, which number do you give? Not the one the bank gave you. Ask what the *caller* should do.

| What happened | Your answer | Why |
|---|---|---|
| the bank refuses connections, and you can't go on without it | `503`, with `Retry-After` if you know it | the caller should come back. "Bad gateway" would name a part that the caller doesn't know |
| you can go on without it | `201`, with `"payment":"pending"` | the order is safe, the payment follows. The best error is none |
| the bank didn't answer in time, and may have charged the card | `202`, status "unknown", and a way to ask | an error would invite a second order |
| the bank says "card declined" | a 4xx such as `402` or `422` | nothing is broken. The caller has to do something |
| the bank answers 401, because *your* key has expired | `500` | passing on the 401 would tell the caller to log in again |

- **Pass through, or translate?** A gateway passes the service's code on unchanged. A service translates the codes of its helpers. A 4xx from behind is nearly never the caller's 4xx.
- **Never hide a failure behind 200.** Caches keep it, clients believe it, and no alarm rings.

Which answers a gateway may write itself, and when, is in the standard [[1]](#r1). The choice between the rows is yours, and belongs in your API's documentation.

So far the lines broke at bad moments. But the strangest 502s come on quiet days, when every program is healthy. Where do they come from?

# Level 3: Under the hood
Milliseconds instead of minutes, and what real gateways write into their answers.

<a id="sl-13"></a>
## `SL-13` 504 in Slow Motion
<!-- Two Slow Motions | Seconds, then milliseconds | Second by second, how one slow order becomes two -->
Lotte's day from Level 1, now with programs. Nobody behind the gateway has a time limit, and the client repeats without a key. This is the line `blind slow` that [step 2](#by-25) prints.

![Five vertical lines: client, gateway, service, and two searches in the database. Time runs down from 0 to 77 seconds. The first request goes in at 0, the gateway says 504 at 30. The second goes in at 35. At 42 the database commits the first order, at 65 comes the second 504, at 77 the second commit](./figures/slow-504.svg)
*Figure 10: Both answers say 504, and both orders are made. From 35 to 42 s two searches run for one cupboard. Computed from the limits of the reference path.*

| Time | In the programs | At the kiosk |
|---:|---|---|
| 0 s | `POST /v1/orders` goes through gateway and service to the database, which searches slowly | Lotte orders, Ole is at the shelves |
| 30 s | the gateway's limit is over: 504, and it closes its connection to the service | Mr. Pham hangs up |
| 35 s | the client sends the same order again, without a key | "Again, please!" |
| 42 s | the first `COMMIT`: `ord_7Q2M9KX4` exists. The service writes 201 into a closed connection | Ole writes the first cupboard into his book |
| 65 s | the second 504 | "No answer in time." She goes home |
| 77 s | the second `COMMIT`: `ord_8R3N4LY5` | the second cupboard |

- **Both 201s are lost, and the service logs them as successes.** That's the reason why its dashboard stays green ([OP-19](#op-19)).
- **A lookup at 35 s finds nothing.** At 43 s it would have found the order. Those 7 s between 35 and 42 are the hole in "look first, then repeat".
- **With the key**, the second request waits at the first one's entry, and at 42 s it gets the same order as answer: 201, 7 s after it was sent.

What makes the work stop when the caller leaves is a chapter of its own: [Cancellation](../../../reliability-performance/resilience-patterns/timeouts-deadlines/README.md#de-08) in Timeouts & Deadlines measures four ways, and closing the connection isn't one that works by itself (**calc** for the times here: 0 + 30, 30 + 5, 35 + 30, 35 + 42).

<a id="sl-14"></a>
## `SL-14` Keep-Alive Race
<!-- Two Slow Motions |  | How two healthy programs make a 502 out of a quiet connection -->
Opening a line costs time, so Mr. Pham leaves the phone off the hook after an order. The next one can use the same line. But Sunniva doesn't want to hold a silent phone all day: if nobody speaks for a while, she hangs up. One day she hangs up in the very moment in which Mr. Pham begins to speak.

In HTTP this is **keep-alive**: after an answer the connection stays open for the next request. Each side closes it after an idle time of its own. The standard describes the accident: for the server the connection was idle, for the client a request was under way [[2]](#r2).

[`race.py`](race.py) lets it happen on real connections. The service hangs up after 5 s, as set in the reference path. A wire that delays everything by 20 ms stands between the two, so that the steps are far enough apart to be seen:

```text
$ python3 race.py
      0 ms  service  sends its answer and starts to count
     21 ms  gateway  has the answer, keeps the connection open
   4994 ms  gateway  sends the next request, sees nothing wrong
   5001 ms  service  nothing came, it closes the connection
   5015 ms  service  the request arrives at a closed connection
   5022 ms  gateway  learns that the connection is closed: 502
```

![Slow motion. A gateway and a service with an open connection. The gateway sends an order at 4,990 ms. The service closes at 5,000 ms, while the order is still on its way. The order reaches a closed door at 5,010 ms, and the news of the closing reaches the gateway at 5,020 ms](./figures/race.svg)
*Figure 11: The two messages pass each other on the wire. When the gateway sent its order, everything it could know said "open".*

| Time | Gateway | Service | At the kiosk |
|---:|---|---|---|
| 0 ms | | sends an answer and begins to count to 5 s | "Done." |
| 20 ms | has the answer, keeps the connection | | leaves the phone off the hook |
| 4,990 ms | takes the open connection and sends the next order | has counted to 4.99 s | begins to speak |
| 5,000 ms | | nothing came, so it closes | she hangs up |
| 5,010 ms | | the order arrives at a closed connection. The operating system answers "reset" | his words reach a dead phone |
| 5,020 ms | hears "closed" instead of an answer: **502** | | "I got no proper answer" |

The times are the planned ones, the run above shows a few milliseconds more for the work of the programs.

- **No line in the service's log.** Its program never saw the order, only the operating system did.
- **Here nothing was ordered, but the gateway can't prove it.** A service that crashed after the commit looks the same from its side: sent, then closed.
- **That's why it hits `POST`.** For a `GET` many gateways quietly open a new connection and send again. NGINX doesn't do that with a `POST` that was already sent [[3]](#r3). Go's client does it only on a connection that it had used before, as here, and only if the request can be repeated: a safe method, or the header `Idempotency-Key`, and a body that it can read again [[13]](#r13).
- **HTTP/2 closes this gap.** Before a server closes, it sends `GOAWAY` with the number of the last request that it may have worked on. Every later one is safe to send again, also a `POST` [[22]](#r22). A crash sends no `GOAWAY`, so the key is still needed. And between gateway and service many still speak HTTP/1.1.
- **The cure: whoever sends must close first.** AWS gives the same advice for its load balancer: the server's keep-alive has to be longer than the balancer's idle limit [[15]](#r15). Then no order can be on its way while the connection closes.

| Pair | Gateway closes after | Service closes after | Race? |
|---|---:|---:|---|
| NGINX before Node.js, all defaults | 60 s [[4]](#r4) | 6 s: it announces 5 and adds a buffer of 1. Before versions 22.19 and 24.6 it was 5 s [[5]](#r5) | **yes** |
| the same, `keepAliveTimeout = 75_000` | 60 s | 75 s | no |
| Google's load balancer before a server with 60 s | 600 s, fixed [[14]](#r14) | 60 s | **yes** |
| the same, with Google's advice | 600 s | 620 s [[14]](#r14) | no |
| both 60 s | 60 s | 60 s | **yes**: the service starts to count first |

Row 1 is newer than it looks. Until version 1.29.7 NGINX closed the connection to the service after every answer, unless you told it otherwise. Since then it keeps up to 32 of them per worker by default [[4]](#r4). An upgrade of NGINX can bring you 502s that you never had. And check the value in the running program: the Node.js manual gives 5 s for `server.keepAliveTimeout` and 65 s for the same option of `createServer` [[5]](#r5). A `createServer()` without options on Node.js 26.14.0 says 5,000 here.

<a id="ka-15"></a>
## `KA-15` Odds of the Race
<!-- Keep-Alive in Numbers | How often it happens | Which connections meet the race, and how many orders that costs -->
Sunniva hangs up after 5 s of silence. A connection that's used ten times a second never gets there. One that's used once an hour has been closed long before. The race needs a pause that's just as long as the limit.

How exact is "just"? The dangerous moment lasts one round trip: the order was sent before the gateway could hear of the closing, and arrived after it. If the pauses on a connection are random with the mean P, the idle limit is T and the round trip is r, then this share of the requests is lost:

```text
share = e^(-(T - r) / P) - e^(-T / P)          about  r / P x e^(-T / P)
largest when P = T:   r / (T x e) = 0.0005 s / (5 s x 2.718) = 37 in a million
```

`race.py odds` checks the formula with a limit of 100 ms and a round trip of 10 ms, so that the race is frequent enough to be counted:

```text
$ python3 race.py odds
service closes after 100 ms, one round trip is 10 ms, 50 connections, 2,000 requests per line
mean pause   lost (502)   pauses of 90 to 100 ms   computed   found closed in time
     25 ms        27                24                   18        40
     50 ms        61                54                   60       273
    100 ms        88                84                   77       760
    200 ms        61                55                   62      1179
    400 ms        49                44                   39      1573
    100 ms         0                84   the gateway closes first, after 60 ms
in a data center (closes after 5 s, round trip 0.5 ms): at worst 37 in a million
pause 1 s: 3.4, 5 s: 37, 60 s: 7.7 in a million
```

![A curve of lost requests per thousand against the mean pause on a connection. It rises steeply to its highest point at 100 milliseconds, the idle limit, and falls slowly. Five measured dots lie near it](./figures/odds.svg)
*Figure 12: The worst connections are those whose mean pause equals the idle limit. Curve from the formula, dots measured by race.py on real connections.*

- **Read the columns "lost" and "pauses of 90 to 100 ms" together**: the second counts how many of the random pauses fell into the dangerous 10 ms. Where the two differ, the timers of the programs were a millisecond or two late.
- **The last line of the table is the cure.** A gateway that closes after 60 ms loses nothing, although the random pauses still hit the 10 ms: by then it has closed the line itself, and opens a new one.
- **For Orchard**: at most 37 in a million of 2,000,000 orders = 74 a day, if every connection had the worst pause. With pauses of 1 s it's 3.4 in a million = 7 a day (**calc**). Either way it's below 0.004 %, invisible in any error rate, and each one is a customer who doesn't know if they have a cupboard.
- **The share is highest in quiet hours**, if the limit is short: with less traffic the pauses grow towards 5 s. A 502 that comes at three in the morning on a healthy system is a hint at this race.

The formula assumes random pauses. A job that calls exactly every 5 s hits the moment far more often.

<a id="au-16"></a>
## `AU-16` Error Page Fingerprints
<!-- Authors of an Error | Who wrote this? | How body, Server and Via show which program is speaking -->
Four programs may have written the 502 on your screen. Each has its own handwriting. This is NGINX's page, put together as its source does it [[6]](#r6):

```text
$ python3 pages.py
<html>
<head><title>502 Bad Gateway</title></head>
<body>
<center><h1>502 Bad Gateway</h1></center>
<hr><center>nginx/1.30.9</center>
</body>
</html>

502 Bad Gateway                      157 bytes, 150 without the version, 559 for Chrome
503 Service Temporarily Unavailable  197 bytes, 190 without the version, 599 for Chrome
504 Gateway Time-out                 167 bytes, 160 without the version, 569 for Chrome
```

And this came from a real Apache on this computer, when the service behind it closed the connection without a word ([`apache.py`](apache.py)):

```text
$ python3 apache.py page
HTTP/1.1 502 Proxy Error
Date: (now)
Server: Apache/2.4.67 (Unix)
Content-Length: 381
Connection: close
Content-Type: text/html; charset=iso-8859-1

<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01//EN" "http://www.w3.org/TR/html4/strict.dtd">
<html><head>
<title>502 Proxy Error</title>
</head><body>
<h1>Proxy Error</h1>
<p>The proxy server received an invalid
response from an upstream server.<br />
The proxy server could not handle the request<p>Reason: <strong>Error reading from remote server</strong></p></p>
</body></html>
```

| Look at | What it tells | Where it misleads |
|---|---|---|
| **Body** | the centered title with a line below is NGINX. "Proxy Error" with a reason is Apache. Your own JSON is your service | every page can be replaced |
| **`Server`** | the author, if the gateway passes the service's field on. In the last line of the table below it says `service` | NGINX puts its own name there also when it passes on somebody else's answer |
| **`Via`** | the proxies on the way, for answers that were passed on | an error that the proxy wrote itself often has none, like the one above |
| **Length** | 157 bytes is NGINX 1.30.9 with its version. 559 is the same page for Chrome, with six comments that stop old browsers from showing a page of their own | another version number has another length |
| **A request number** | if your service puts one on each answer, its absence means: not from here | only if you really set it everywhere |

The last row is the one to build. Let every program on the way write its name into the errors that it makes itself, such as `"by":"gateway"`. Then nobody has to read handwriting at night.

<a id="au-17"></a>
## `AU-17` Same Failure, Other Number
<!-- Authors of an Error |  | What five gateways say when the service refuses, breaks off or stays silent -->
"502 means refused, 504 means too late" is what most people learn. We asked a real Apache, and read what the others promise:

```text
$ python3 apache.py
the service ...            Apache says                    Server                   Retry-After
isn't listening            503 Service Unavailable        Apache/2.4.67 (Unix)     -
closes without a word      502 Proxy Error                Apache/2.4.67 (Unix)     -
breaks off in line 1       502 Proxy Error                Apache/2.4.67 (Unix)     -
doesn't speak HTTP         200 OK                         Apache/2.4.67 (Unix)     -
says nothing for 1 s       502 Proxy Error                Apache/2.4.67 (Unix)     -
says 503 itself            503 Service Unavailable        service                  7200
```

| The service ... | NGINX 1.30 [[21]](#r21) | Apache 2.4.67 | HAProxy 3.2 [[10]](#r10) | Envoy 1.36 [[11]](#r11) | Go 1.27 `ReverseProxy` [[12]](#r12) |
|---|---:|---:|---:|---:|---:|
| isn't listening | 502 | **503** | **503** | **503** | 502 |
| closes without an answer | 502 | 502 | 502 | **503** | 502 |
| stays silent too long | 504 | **502** | 504 | 504 | **502** |

*Apache's column was run here, the others are from source code and documentation. Without a second try. HAProxy's 503 stands in its code [[25]](#r25), while its manual says "likely a 502 or 503".*

Whether there's a second try, by default, is just as different:

| | NGINX | Apache | HAProxy | Envoy | Go `ReverseProxy` |
|---|---|---|---|---|---|
| A refused order goes to another instance | yes, any method [[3]](#r3) | yes, any method, if the instances form a `balancer://` group [[26]](#r26) | no, it calls the same one again. Another one only with `option redispatch` [[10]](#r10) | no, only with a retry policy [[27]](#r27) | no, it knows one address |
| Something already sent goes out again | `GET` and `PUT` yes, `POST` no [[3]](#r3) | no [[26]](#r26) | no, only with `retry-on` [[10]](#r10) | no, only with a retry policy [[27]](#r27) | `GET` yes, on a connection used before [[13]](#r13) |

The 504 for silence needs a time limit, and not everybody has one. NGINX waits 60 s by default [[3]](#r3). HAProxy without `timeout server` and Go's `ReverseProxy` without a `ResponseHeaderTimeout` wait for ever [[10]](#r10)[[13]](#r13): then no number comes at all.

![A long hall. Some twenty operators sit side by side with their backs to us in front of a wall of sockets](./figures/switchboard.jpg)
*Figure 13: The gateway before computers: the telephone switchboard, here in Salt Lake City on October 6, 1907. The operator connected two lines. If nobody answered at the other end, the caller heard it from her, and she didn't know why either. Photo: The Salt Lake Herald, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Telephone_switchboard_6_Oct_1907_Salt_Lake_City.jpg).*

- **A client must not conclude "nothing was done" from 503 alone.** Behind Envoy a connection that broke off after the commit is a 503 too. The promise "503 = not done" holds only if you know who wrote it.
- **Apache's 502 for silence** is in its source: it notes `proxy_timedout` for the log and sends the same 502 as for a closed connection [[9]](#r9). Its manual only says that `ProxyTimeout` lets you "return a timeout", and not with which number. You'd search for a 504 in vain.
- **The strangest row is "doesn't speak HTTP".** Apache made a `200 OK` out of the noise. An answer without a status line is what HTTP looked like in its first version, 0.9, and Apache still accepts it. A wrong port can so turn into a success.
- **After a refused connection Apache may answer 503 for 60 s without asking again**, if it's told nothing else (`retry=60`) [[9]](#r9). The run above has `retry=0`.

<a id="au-18"></a>
## `AU-18` Vendor Codes (499, 520, 524)
<!-- Authors of an Error |  | What 499 and 520 to 526 mean, and why no standard has them -->
Mr. Pham could also write in his own shorthand. Some gateways do: they need more words than the standard has, and take free numbers.

| Code | Who | Meaning |
|---|---|---|
| 444 | NGINX | close the connection, send nothing [[7]](#r7) |
| **499** | NGINX | the *client* left before the answer. Only in the log, because nobody is there to read it [[7]](#r7) |
| 520 | Cloudflare | the server's answer was empty, unknown or unexpected [[8]](#r8) |
| 521 | Cloudflare | the server refused the connection [[8]](#r8) |
| 522 | Cloudflare | no connection in time, for example no reply to the first packet within 19 s [[23]](#r23) |
| 523 | Cloudflare | no route to the server [[8]](#r8) |
| **524** | Cloudflare | connected, but no answer within 125 s by default [[24]](#r24) |
| 525, 526 | Cloudflare | the encrypted connection failed, or the certificate isn't valid [[8]](#r8) |

- **520 to 526 are 502 and 504 with more detail**, and always Cloudflare's own words about *your* server. Older lists have a 527 too. It's gone from today's [[8]](#r8).
- **Three rare numbers do have a standard**: 507, the server has no room to store it [[28]](#r28). 508, it went round in a loop [[29]](#r29). 511, you have to log in to the network first, as in a hotel. That one comes from the network on the way and never from the shop [[30]](#r30).
- **499 is a 5xx in disguise.** In row 5 of [Timeout Ordering](#ou-10) Lotte left after 4 s. NGINX would write 499 for it, and a graph of "all 5xx" shows nothing. If 499 rises, your callers are losing patience.
- **A client that doesn't know the number treats it by its first digit**: 5xx, so like 500 [[1]](#r1). Never send such a number from your own service.

<a id="op-19"></a>
## `OP-19` Error Rate Measurement
<!-- Running It | Counting and replacing | Why client, gateway and service report three numbers for the same minutes -->
Ask Lotte, Mr. Pham and Sunniva how the day was, and you get three answers. [`count.py`](count.py) sends 100 orders a minute through a real chain, and four minutes go wrong in four ways:

```text
$ python3 count.py
minute   what happens        client   gateway   service
     1   all is well          0/100     0/100     0/100
     2   20 wait 42 s        20/100    20/100     0/100
     3   17 find no one      17/100    17/100      0/83
     4   25 are sent away    25/100    25/100    25/100
     5   10 never arrive     10/100      0/90      0/90
     6   all is well          0/100     0/100     0/100
bad four minutes: client 72/400 = 18.0%, gateway 62/390 = 15.9%, service 25/373 = 6.7%
orders made although the client got an error: 20
at 23 orders/s: 5,520 orders in four minutes, 994 errors, 276 of them were made
```

![Three groups of bars for each of six minutes: errors seen by client, gateway and service. In minute 2 and 3 the service sees none, in minute 4 all three see 25 percent, in minute 5 only the client sees errors](./figures/three-counters.svg)
*Figure 14: In only one of the four bad minutes does the service see that something is wrong. Values of count.py.*

- **Minute 2**: the slow orders end as 504 at the gateway. The service finishes each of them and logs 201.
- **Minute 3**: one of the six instances is gone. Whoever is sent there gets a 502, and an instance that doesn't exist writes no log. (This gateway doesn't try another instance. NGINX would, and the minute would look fine.)
- **Minute 4**: the service says 503 itself. Now all three agree.
- **Minute 5**: the way to the gateway is broken. Only the client knows.
- **18.0, 15.9 and 6.7 %** are all correct. They divide by different numbers too: 400 orders were tried, 390 reached the gateway, 373 the service.

So the alarm belongs at the outermost place that you can measure, which is the gateway, plus a test client outside that orders something every minute. The service's own number tells you *where* to look, not *whether*. [Service Level Indicators](../../../reliability-performance/reliability-targets/service-level-indicators/README.md) turns this into a target.

The last two lines are the bill: at Orchard's pace those four minutes hold 5,520 orders, 994 errors, and 276 orders that exist although the client heard "error" (**calc**, 23 × 240 × 72/400 and × 20/400). Without a key, each of the 276 is a second cupboard waiting to happen.

<a id="op-20"></a>
## `OP-20` Deployment 502s
<!-- Running It |  | Where the few 502s of every release come from, and how they go away -->
Sunniva's shift ends. If she just gets up and leaves, the caller on the line hears a click, and the next ones hear nothing until somebody sits down.

```mermaid
sequenceDiagram
    participant D as Deploy
    participant G as Gateway
    participant O as Old instance
    participant N as New instance
    D->>N: 1. start
    N-->>D: 2. ready
    D->>G: 3. new orders go to the new one
    G->>N: next orders
    O-->>G: 4. finishes what it has
    D->>O: 5. stop
```
*Figure 15: The order of the five steps is the whole cure. Many deploys do step 5 at the same moment as step 3.*

If 3 and 5 happen together, two kinds of orders are lost. The gateways hear the news after 2 s.

| | How many for each release (**calc**) | Was the order made? |
|---|---|---|
| under way when the instance stops | 6 instances × 23/6 a second × 0.1 s = 2.3 | **unknown** |
| sent to the closed door in the 2 s after it | 6 × 23/6 × 2 = 46. None, if the gateway tries another instance, as NGINX does | no |

The small first row is the worse one. At ten releases a day that's 23 orders a day in unknown state, which many teams know as "a few 502s, that's normal".

- **Wait between 3 and 5.** Kubernetes informs the gateways and stops the program independently of each other, so a report from Mozilla's build system recommends a pause before the stop signal (`preStop` with `sleep`) [[19]](#r19).
- **At the stop signal: accept nothing new, finish what's there, then go.** The longest order decides how long: with a limit of 10 s in the service, 15 s are enough.
- **Close idle connections politely.** `Connection: close` on the last answer tells the gateway not to use the line again. Otherwise a deploy is a keep-alive race on all lines at once.

[Step 5](#by-26) lets you do it wrong and right. [Graceful Shutdown](../../../reliability-performance/resilience-patterns/graceful-shutdown/README.md) owns the details.

<a id="rc-21"></a>
## `RC-21` Cloudflare, July 2, 2019
<!-- Real Cases | Two gateways and a race | 27 minutes of 502, written by servers that still had free processors -->
Cloudflare is a gateway in front of millions of websites. On this day its visitors saw "502 Bad Gateway" everywhere.

**What people saw.** For 27 minutes every page behind Cloudflare could answer with a 502. At its worst, traffic fell by 82 % [[17]](#r17).

| Time (UTC) | What happened [[16]](#r16) |
|---|---|
| 13:42 | an engineer releases a small change to the rules that recognize attacks. It goes to all servers in the world at once |
| 13:45 | the first alarm, then many: tests fail, global traffic falls, 502s everywhere |
| 14:00 | the firewall is identified as the cause. An attack is ruled out |
| 14:07 | the firewall rules are switched off worldwide. It took so long because the team's own login and tools ran behind Cloudflare too |
| 14:09 | traffic and processors are back to normal |
| 14:52 | the firewall is on again worldwide, with a fix in place |

**What happened inside.** One rule held a search pattern (a regular expression) that tried an enormous number of combinations. It took all the processor time that was meant for web traffic.

```mermaid
flowchart LR
    V["Visitor"] --> F["Front web server<br/>has free processors"]
    F -- "no answer" --> P["Processes for web traffic<br/>processors at 100 %"]
    P -. "never asked" .-> C["The customer's<br/>own server"]
    F -- "502" --> V
```
*Figure 16: The 502 came from the front, which was healthy enough to say that somebody behind it wasn't.*

The report says so itself: the 502s were made by the front line servers, which still had processor cores free but couldn't reach the processes that serve the traffic [[16]](#r16).

**What was changed.** A protection against such patterns, which had been removed by mistake weeks before, came back, and all 3,868 rules were inspected. Announced in the report: rules that go out in stages, and a search engine for patterns with a guaranteed running time [[16]](#r16).

**The lesson for a site owner**: the 502 with Cloudflare's name on it wasn't about their server. Their own logs showed fewer visitors and no error (our reading: requests that stop at the gateway can't appear behind it).

At the kiosk: Mr. Pham's own head was so busy with a new rule that he told everybody "no proper answer from back there", without having dialed.

<a id="rc-22"></a>
## `RC-22` Cloudflare, November 18, 2025
<!-- Real Cases |  | One file, two proxies: one said 5xx, the other one gave wrong answers with 200 -->
Six years later, the same company, and a more interesting question: what's worse, an error or a wrong answer?

**What people saw.** From about 11:20 UTC visitors got an error page of Cloudflare. The errors came and went, which looked like an attack. Most traffic flowed again at 14:30, everything at 17:06 [[18]](#r18).

**What happened inside.** A list of features for recognizing bots is built anew every five minutes. At 11:05 a change of database permissions made the query behind it return entries twice, and the list doubled in size. The program that reads it had room for 200 features, about 60 were in use. When the larger list arrived, the check failed, and the program ended with a crash instead of an error that somebody handles (`unwrap()` on an error value in Rust) [[18]](#r18). (Twice 60 is only 120. The report says that the bad list had more than 200 entries, and doesn't explain the gap.)

Why did it come and go? Only the updated parts of the database gave the bad list, so every five minutes chance decided between a good and a bad one.

Two versions of the proxy were running, and both got the bad list [[18]](#r18):

| | New proxy (FL2) | Old proxy (FL) |
|---|---|---|
| Reaction | HTTP 5xx | no error at all |
| What customers got | an error page | their traffic with the bot score 0, for everybody |
| Who was hurt | everybody behind it | customers whose rules block bots. The report expects large numbers of false alarms there: people taken for bots |
| Seen in a graph of 5xx | at once | **not at all** |

**What was changed.** That day: the spread of the list was stopped, an old one put in by hand, the proxy restarted. Announced: check files that Cloudflare makes itself as strictly as those from users, and more switches to turn features off worldwide [[18]](#r18).

**The lesson**: a 5xx is loud, and that's its merit. For a feature that isn't vital, a third way is better than both: keep the last good list and raise an alarm (our reading).

At the kiosk: one clerk said "something broke here, sorry". The other one smiled and sent honest customers away as thieves.

(The summary of the report says 11:20 for the start, its timeline 11:28 for the first errors on customer traffic.)

<a id="rc-23"></a>
## `RC-23` Firefox-CI, 2024
<!-- Real Cases |  | 40,000 errors a day that no service had logged, and two causes from this page -->
Mozilla builds and tests Firefox with a system that runs millions of tasks a day. Its machines ask a service for the next task, through NGINX and Google's load balancer.

**What people saw.** 40,000 to 50,000 failed calls a day, more than 95 % of them 502, and almost all of these came only after 30 to 120 s of waiting. The services' own logs said that the calls had succeeded [[19]](#r19).

**What happened inside.** The author describes it for the call that takes a task: the service hands one out and answers, the answer is lost on the way, the machine gets a 502 and asks again. The system believed that the task was taken. That's Lotte's cupboard: done, and reported as an error.

![A bar chart of failed calls a day. 45,000 at the beginning, 4,500 after the keep-alive repair, near zero after the scaling repair](./figures/firefox-ci.svg)
*Figure 17: The first repair removed nine of ten errors. Middle of the ranges in the report: 40,000 to 50,000, then 4,000 to 5,000, then "zero related 502s" in the 24 h after the last change. The size of the steps in between isn't public. Source: [[19]](#r19).*

| Cause that the report names | Repair |
|---|---|
| the load balancer kept idle connections for 600 s, NGINX and the services had no fitting value. More than 85 % of the errors had the reason "backend connection closed before data sent" | longer keep-alive in NGINX and in the services |
| programs were stopped with open connections, whenever the system scaled down | listen to the stop signal, and wait before it (`preStop`) |
| whole machines were removed, with connections running through them | first no scaling of machines, then connections straight to the programs |

The report names smaller ones too, such as programs that were restarted every day on purpose.

**The lesson** in the report's own summary: there was no monitoring from end to end, the application thought that its answer had arrived [[19]](#r19).

At the kiosk: Sunniva hung up while Mr. Pham was speaking, forty thousand times a day, and her own list showed a perfect week.

What does it take to see all this on your own computer? About 90 lines for the first depot.

# Build your own
The whole depot on your laptop: Lotte, Mr. Pham, Sunniva and Ole as four small programs that talk over real connections. One second at the depot takes 20 ms.

<a id="by-24"></a>
## `BY-24` Depot & Its Six Days
<!-- Build Your Own | A depot in five steps | A client, a gateway, a service and a store that fail on command -->
Python 3.9 is enough. Save each step under its name, all in one folder, and start it there with the command in its first line. Later steps use the earlier files.

If you don't program, read the names: each class is one of the four people, `depot()` puts them together for one day, and the output below the program tells what Lotte heard. New for a programmer is only how little there is: a gateway is about twenty lines.

```python
# Step 1: a client, a gateway, a service and a store, on six different days. Run: python3 step1.py
import json, socket, threading, time
from http.client import HTTPConnection, HTTPException
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

SECOND = 0.02                                              # one second at the depot takes 20 ms here
IDS = ["ord_7Q2M9KX4", "ord_8R3N4LY5", "ord_9S4P5MZ6", "ord_2T5Q6NA7"]

class Store:                                               # Ole: finds the thing, then writes the order into his book
    def __init__(self, takes=0): self.takes, self.book = takes, []
    def write(self, slip):
        time.sleep(self.takes * SECOND)
        self.book.append((IDS[len(self.book)], slip))
        return self.book[-1][0]

class Service(BaseHTTPRequestHandler):                     # Sunniva: takes the call and asks Ole
    server_version, sys_version, protocol_version = "service", "", "HTTP/1.1"
    def read(self):                                        # the body, or nothing if its length is missing or wrong
        n = self.headers.get("Content-Length", ""); n = int(n) if n.isdecimal() and len(n) < 5 else -1
        body = self.rfile.read(n) if n >= 0 else b""
        if len(body) == n: return body
        self.close_connection = True                       # what follows on this line can't be trusted
    def do_POST(self):
        try: slip, day = json.loads(self.read())["reference"], self.server.day
        except (TypeError, ValueError, KeyError, RecursionError): slip = None
        if not slip or not isinstance(slip, str): return self.say(400, {"why": "no slip number"})   # the caller's mistake
        try:
            if day == "full": return self.say(503, {"why": "no free place"}, {"Retry-After": "7200"})
            if day == "coffee": {}["list of today"]        # a bug: KeyError
            order = self.server.store.write(slip)
            if day == "hangs up": self.close_connection = True; return self.wfile.write(b"HTTP/1.1 20")
            self.say(201, {"id": order})
        except KeyError: self.say(500, {"why": "a mistake of ours"})
    def say(self, status, body, headers={}):
        text = json.dumps(body).encode(); self.send_response(status)
        for name, value in {"Content-Length": len(text), **headers}.items(): self.send_header(name, str(value))
        self.end_headers()
        try: self.wfile.write(text)
        except OSError: pass                               # the caller has gone
    def log_message(self, *a): pass

class Gateway(Service):                                    # Mr. Pham: passes on what he hears, or says what he noticed
    server_version, patience = "gateway", 30
    def do_POST(self):
        body = self.read()
        self.say(400, {"why": "no proper question"}) if body is None else self.forward("POST", body)
    def forward(self, method, body=None):
        line = HTTPConnection("127.0.0.1", self.server.back, timeout=self.patience * SECOND)
        try:
            line.request(method, self.path, body); r = line.getresponse(); text = r.read()
            self.send_response_only(r.status)
            for name, value in r.getheaders():             # the length is counted again, the line is our own
                if name.lower() not in ("content-length", "transfer-encoding", "connection"): self.send_header(name, value)
            self.send_header("Content-Length", str(len(text))); self.end_headers(); self.wfile.write(text)
        except socket.timeout: self.say(504, {"why": "no answer in time"})
        except (OSError, HTTPException): self.say(502, {"why": "no proper answer"})
        finally: line.close()

class Server(ThreadingHTTPServer):
    daemon_threads, request_queue_size = True, 128
    def handle_error(self, *a): pass                       # a cut connection is no news here

def start(kind, **about):                                  # port 0: the system picks a free one
    server = Server(("127.0.0.1", 0), kind); server.__dict__.update(about)
    threading.Thread(target=server.serve_forever, args=(0.01,), daemon=True).start()
    return server, server.server_address[1]

def ask(port, method="POST", path="/v1/orders", slip="slip-12", patience=60):   # Lotte
    line = HTTPConnection("127.0.0.1", port, timeout=patience * SECOND)
    try:
        line.request(method, path, json.dumps({"reference": slip}) if method == "POST" else None)
        r = line.getresponse(); return r.status, r.getheader("Server").strip(), json.loads(r.read())
    except socket.timeout: return None, "nobody", {}
    finally: line.close()

def depot(day="fine", takes=0, service=Service, gateway=Gateway, store=Store):
    s = store(takes); server, back = start(service, store=s, day=day)
    if day == "away": server.shutdown(); server.server_close()                  # nobody listens on this port any more
    return s, start(gateway, back=back)[1]

if __name__ == "__main__":
    print("day at the depot   Lotte gets   written by   orders in Ole's book: now, later")
    seen = {}
    for day, takes in (("fine", 0), ("coffee", 0), ("full", 0), ("away", 0), ("hangs up", 0), ("slow", 42)):
        store, port = depot(day, takes)
        status, author, body = ask(port); now = len(store.book)
        if takes: time.sleep((takes - 20) * SECOND)         # Ole goes on working
        seen[day] = status, author, now, len(store.book)
        print(f"{day:18} {status}          {author:12} {now}, {len(store.book)}")
    assert seen["away"][:2] == seen["hangs up"][:2] and seen["away"][3] != seen["hangs up"][3]   # one number, two truths
```

```text
$ python3 step1.py
day at the depot   Lotte gets   written by   orders in Ole's book: now, later
fine               201          service      1, 1
coffee             500          service      0, 0
full               503          service      0, 0
away               502          gateway      0, 0
hangs up           502          gateway      1, 1
slow               504          gateway      0, 1
```

- **`Gateway.forward` is the heart**: two `except` lines decide between 504 and 502. If the time was up it's 504, for anything else that went wrong with the line it's 502.
- **A trap that we fell into ourselves**: with `except TimeoutError` Python 3.9 gave a 502 on the slow day. Only since Python 3.10 is the time limit of a connection the same thing as `TimeoutError`. Before, it was just another `OSError`. One word in the source, another number for the world.
- **A question without a slip number gets a 400**, before anything is written: that mistake is the caller's. Without this check the program would crash on it, and Lotte would hear 502, "it's our fault".
- **"hangs up"** writes the order first and then breaks off in the middle of the first line of its answer.

<a id="by-25"></a>
## `BY-25` Asking Again, With and Without a Number
<!-- Build Your Own |  | Why no client can be careful enough, and one small lock in the store can -->
Now Lotte repeats. New are a question, "which orders came from this slip?", and two kinds of clients.

```python
# Step 2: Lotte asks again, first blindly, then after a look into the book. Run: python3 step2.py
import time
from step1 import SECOND, Gateway, Service, ask, depot

class LookService(Service):                                # new: which orders came from this slip?
    def do_GET(self):
        slip = self.path.partition("?reference=")[2]
        if not slip: return self.say(400, {"why": "no slip number"})
        self.say(200, {"orders": [o for o, s in self.server.store.book if s == slip]})
class LookGateway(Gateway):
    def do_GET(self): self.forward("GET")

def blind(port):
    status, _, body = ask(port)
    if status in (502, 504):
        time.sleep(5 * SECOND); status, _, body = ask(port)      # Lotte thinks for 5 s
    return status
def look_first(port):
    status, _, body = ask(port)
    if status in (502, 504):
        time.sleep(5 * SECOND)
        if ask(port, "GET", "/v1/orders?reference=slip-12")[2]["orders"]: return "found it"
        status, _, body = ask(port)
    return status

if __name__ == "__main__":
    results = {}
    for client in (blind, look_first):
        for day, takes in (("hangs up", 0), ("slow", 42)):
            store, port = depot(day, takes, LookService, LookGateway)
            last = client(port); time.sleep(takes * SECOND)
            results[client.__name__, day] = len(store.book)
            print(f"{client.__name__:11} {day:9} last answer {last!s:9} cupboards {len(store.book)}")
    assert results == {("blind", "hangs up"): 2, ("blind", "slow"): 2, ("look_first", "hangs up"): 1, ("look_first", "slow"): 2}
```

```text
$ python3 step2.py
blind       hangs up  last answer 502       cupboards 2
blind       slow      last answer 504       cupboards 2
look_first  hangs up  last answer found it  cupboards 1
look_first  slow      last answer 504       cupboards 2
```

`look_first` saves the day on which the order was already in the book. On the slow day it looks at 35 s, the first order comes at 42 s, and there are two again. **No client can close this hole alone**, however carefully it's written: between its look and its order there's always a moment.

So the store has to do it. It notes the slip before the work, and looking and noting happen in one step:

```python
# Step 3: Ole writes the slip into his book BEFORE he starts, and each slip only once. Run: python3 step3.py
import threading, time
from step1 import IDS, SECOND, Store, ask, depot
from step2 import LookGateway, LookService, blind

class CarefulStore(Store):
    def __init__(self, takes=0): super().__init__(takes); self.slips, self.lock = {}, threading.Lock()
    def write(self, slip):
        while True:
            with self.lock:                                # look and write in one step: nobody gets in between
                first = slip not in self.slips
                if first: self.slips[slip] = threading.Event()
                done = self.slips[slip]
            if first:
                try: return super().write(slip)
                except Exception:                          # nothing was ordered: cross the number out again
                    with self.lock: del self.slips[slip]
                    raise
                finally: done.set()                        # in both cases: whoever waits may look
            done.wait()                                    # the second one waits for the first one's cupboard
            for order, s in self.book:
                if s == slip: return order                 # not there? Then the first one failed, and I try myself

class FallsOnce(Store):                                    # the first search ends with a fall from the ladder
    falls = 1
    def write(self, slip):
        if self.falls: self.falls -= 1; raise KeyError("ladder")
        return super().write(slip)
class CarefulFalls(CarefulStore, FallsOnce): pass

if __name__ == "__main__":
    for day, takes in (("hangs up", 0), ("slow", 42)):
        store, port = depot(day, takes, LookService, LookGateway, CarefulStore)
        last = blind(port); time.sleep(takes * SECOND)
        print(f"blind       {day:9} last answer {last!s:9} cupboards {len(store.book)}")
        assert [order for order, slip in store.book] == IDS[:1]
    store, port = depot("fine", 0, LookService, LookGateway, CarefulFalls)
    first, second, third = (ask(port)[0] for _ in range(3))
    print(f"three calls on the day of the ladder: {first}, {second}, {third}, cupboards {len(store.book)}")
    assert (first, second, third, len(store.book)) == (500, 201, 201, 1)
```

```text
$ python3 step3.py
blind       hangs up  last answer 502       cupboards 1
blind       slow      last answer 201       cupboards 1
three calls on the day of the ladder: 500, 201, 201, cupboards 1
```

- **The blind client is safe now**, with one cupboard on both days.
- **Crossing out is half of the work.** On the day of the ladder the first search fails with an error. Without the three lines after `except`, number 12 would stay in the book, and every later call would wait for ever.
- **Look at the first line**: Lotte still heard 502 twice, because this service hangs up on everybody. The answer is bad, and the order is right. That's the better way round.
- **A real database does the same with a unique index** on the slip number, a rule that no two rows may have the same one: the second `INSERT` waits for the first one and then fails, and the service returns the order that's there. What happens if the first one breaks off, and when an entry may be forgotten, is in [Idempotency](../../correctness-patterns/idempotency/README.md).

[`step4.py`](build/step4.py) adds time limits to store and service. It printed the table in [Timeout Ordering](#ou-10). Change the numbers in its last lines and find a setting in which Lotte gets no true answer:

```python
# Step 4: the same slow day with five settings of the time limits. Run: python3 step4.py
import threading, time
from step1 import SECOND, Gateway, Service, Store, ask, depot

NEVER = 1000
class TooSlow(Exception): pass
class LimitedStore(Store):                                 # the database: stops the WORK, and nothing is written
    limit, busy = 5, 42                                    # the search takes 42 s today
    def write(self, slip):
        time.sleep(min(self.limit, self.busy) * SECOND)
        if self.limit < self.busy: raise TooSlow("nothing written")
        return super().write(slip)
class LimitedService(Service):                             # the service: stops WAITING for the database
    limit = 10
    def do_POST(self):
        self.read(); result = []
        def work():
            try: result.append((201, {"id": self.server.store.write("slip-12")}))
            except TooSlow as why: result.append((503, {"why": str(why)}))
        t = threading.Thread(target=work, daemon=True); t.start(); t.join(self.limit * SECOND)
        self.say(*(result[0] if result else (503, {"why": "database silent, outcome unknown"})))

def run(store, service, gateway, client):
    kinds = [type(k.__name__, (k,), {name: limit}) for k, name, limit in
             ((LimitedStore, "limit", store), (LimitedService, "limit", service), (Gateway, "patience", gateway))]
    book, port = depot(store=kinds[0], service=kinds[1], gateway=kinds[2])
    t = time.monotonic(); status, author, body = ask(port, patience=client); t = (time.monotonic() - t) / SECOND
    time.sleep(max(0, 50 - t) * SECOND)
    return status, author, t, len(book.book), body.get("why", "")

if __name__ == "__main__":
    print("store service gateway client   Lotte gets        after   orders at 50 s")
    seen = []
    for limits in ((5, 10, 30, 60), (NEVER, 10, 30, 60), (NEVER, NEVER, 30, 60), (NEVER, NEVER, NEVER, 60), (5, 10, 30, 4)):
        status, author, t, orders, why = run(*limits); seen.append((status, author, orders))
        due = min(42, *limits); assert due - 0.5 < t < due + 12    # who gave up first, or Ole's 42 s
        cells = [str(x) if x < NEVER else "-" for x in limits]
        print(f"{cells[0]:>5} {cells[1]:>7} {cells[2]:>7} {cells[3]:>6}   {status or '---'} by {author:8} {due:>5} s   {orders}   {why}")
    assert seen == [(503, "service", 0), (503, "service", 1), (504, "gateway", 1), (201, "service", 1), (None, "nobody", 0)]
```

<a id="by-26"></a>
## `BY-26` Break It: Deploy Without Draining
<!-- Build Your Own |  | Eight orders, four of them under way, and a new version -->
Replace the running service. `cut` stops it like a power failure, `drain` starts the new one first and lets the old one finish.

```python
# Step 5: break it with a deploy. Eight orders, four of them under way. Run: python3 step5.py cut, or: python3 step5.py drain
import socket, sys, threading, time
from step1 import Gateway, Service, Store, ask, start

IDS8 = [f"ord_{n}" for n in range(8)]
class SlowOnce(Store):                                     # holds the first four orders until the switch is under way
    def __init__(self): super().__init__(); self.arrived, self.go, self.lock = threading.Semaphore(0), threading.Event(), threading.Lock()
    def write(self, slip):
        self.arrived.release(); self.go.wait(10)
        with self.lock: self.book.append((IDS8[len(self.book)], slip)); return self.book[-1][0]
class Instance(Service):
    def setup(self): super().setup(); self.server.lines.append(self.connection)

def deploy(drain):
    store = SlowOnce(); old, old_port = start(Instance, store=store, day="fine", lines=[])
    gateway, port = start(Gateway, back=old_port)
    answers = []; order = lambda n: answers.append((n, ask(port, slip=f"slip-{n}")[0]))
    first = [threading.Thread(target=order, args=(n,)) for n in range(4)]
    for t in first: t.start()
    for _ in first: store.arrived.acquire()                # four orders are in the hands of the old instance
    if drain:
        gateway.back = start(Instance, store=store, day="fine", lines=[])[1]     # 1. the new one listens, and gets what's new
        store.go.set()
        for t in first: t.join()                           # 2. the old one finishes what it has
        old.shutdown(); old.server_close()                 # 3. only then it goes
    else:
        old.shutdown(); old.server_close()                 # the old one goes, with four orders in its hands
        for line in old.lines: line.shutdown(socket.SHUT_RDWR)
        for t in first: t.join()
        store.go.set()                                     # the database doesn't know about any of this
    for n in range(4, 8): order(n)                         # four more, before the new instance is up in the case "cut"
    end = time.monotonic() + 5
    while len(store.book) < (8 if drain else 4) and time.monotonic() < end: time.sleep(0.01)
    return [s for n, s in sorted(answers)], len(store.book)

if __name__ == "__main__":
    answers, orders = deploy(sys.argv[1:] == ["drain"])
    print("under way", answers[:4], " new", answers[4:], f" errors {sum(s != 201 for s in answers)}, orders in the book {orders}")
    assert (answers, orders) == (([201] * 8, 8) if sys.argv[1:] == ["drain"] else ([502] * 8, 4))
```

```text
$ python3 step5.py cut
under way [502, 502, 502, 502]  new [502, 502, 502, 502]  errors 8, orders in the book 4
```

```text
$ python3 step5.py drain
under way [201, 201, 201, 201]  new [201, 201, 201, 201]  errors 0, orders in the book 8
```

With `cut`, all eight got a 502, and **four of the orders exist**. The first four were in the hands of the database, which knew nothing of the deploy. The last four met a closed door. Lotte's clients see eight equal numbers.

<a id="by-27"></a>
## `BY-27` Exercises
<!-- Build Your Own |  | Four tasks, from choosing a number to finding a race -->
**1. Which number?** a) The order service has a bug and divides by zero. b) The gateway's configuration names a port on which nobody listens, the gateway is NGINX. c) You're moving the database tonight from two to three. d) A shop has sent 101 requests in this second, 100 are allowed. e) The service answered after 31 s.

<details><summary>Answer</summary>

a) `500`, from the service. b) `502`, from NGINX (Apache would say 503). c) `503` with `Retry-After: 3600`, plus a random part. d) `429` with the problem type `rate-limit`: everybody else is served, only this caller has to wait. e) `504`, from the gateway, at 30 s. The answer that came a second later reaches nobody, and the order probably exists.
</details>

**2. Two who mean well.** Mr. Pham breaks the rule for a `POST` and phones a second time by himself when he hears nothing. Lotte still asks twice too. How many cupboards does the plain store make, and how many the careful one? Write a gateway that tries twice, with 14 s for each try.

<details><summary>Answer</summary>

```python
# Exercise 2: Mr. Pham repeats too, and nobody told Lotte. Run: python3 ex2.py
import time
from step1 import SECOND, Gateway, Service, Store, depot
from step2 import blind
from step3 import CarefulStore

class EagerGateway(Gateway):                               # tries every silent call a second time by itself
    patience = 14                                          # 14 s for each of the two, so that both fit into Lotte's patience
    def forward(self, method, body=None):
        say, said = self.say, []
        self.say = lambda *answer: said.append(answer); super().forward(method, body); self.say = say
        if said: super().forward(method, body)

for store in (Store, CarefulStore):
    calls = []
    class Counted(store):
        def write(self, slip): calls.append(slip); return super().write(slip)
    book, port = depot("slow", 42, Service, EagerGateway, Counted)
    blind(port); time.sleep(45 * SECOND)
    print(f"{store.__name__:13} calls to Ole {len(calls)}, cupboards {len(book.book)}")
    assert (len(calls), len(book.book)) == ((4, 4) if store is Store else (3, 1))
```

```text
$ python3 ex2.py
Store         calls to Ole 4, cupboards 4
CarefulStore  calls to Ole 3, cupboards 1
```

Two tries by Lotte times two by Mr. Pham are four calls, at 0, 14, 33 and 47 s, and the plain store makes four cupboards. With the careful store the third call was still waiting at 42 s, when the first order was finished. It got a real answer, so the fourth call never happened. Let only one of them repeat, and give the slip a number anyway.
</details>

**3. Who hangs up first?** Your gateway closes idle connections after 60 s, your service after 60 s as well. A colleague says: "Equal is fine." The round trip is 0.5 ms, and the connections have a mean pause of 60 s. Is it fine? And what does a service limit of 75 s change?

<details><summary>Answer</summary>

It isn't. The service starts to count when it *sends* the answer, the gateway when the answer *arrives*, a quarter of a millisecond later. So the service closes first. The dangerous pauses are those in the last 0.5 ms before 60 s, and in all of them the gateway still uses the line: its own limit saves nothing. With the [formula](#ka-15) for the round trip r, the mean pause P and the idle limit T, the share is r / P × e^(-T/P) = 0.0005 / 60 × e^(-1) = 3 in a million. With 75 s in the service, the gateway has closed 15 s before, and nothing is lost.
</details>

**4. Green dashboard.** Customers call: "Your checkout is broken." The dashboard of the order service shows 0.0 % errors. Name three places to look, in a useful order, and what each could show.

<details><summary>Answer</summary>

First the gateway's errors by code: 504 means that orders take too long, 502 that lines break, and in both cases the service may know nothing. Second the gateway's 499, or its counterpart: callers who left before the answer. Third a test from outside: if the gateway is green too, the way to it is broken, such as the name lookup, the certificate or a network of copies (CDN) in front of you. Then compare how many requests each one *received*: 400, 390 and 373 in [Error Rate Measurement](#op-19) show where they get lost.
</details>

More programs of this page: `python3 count.py` (three counters), `python3 race.py` and `python3 race.py odds` (keep-alive), `python3 pages.py` (NGINX's page), `python3 apache.py` (needs `/usr/sbin/httpd`, which macOS brings along).

# Reference
For the night on which you need it.

<a id="rf-28"></a>
## `RF-28` Symptom Table
<!-- Reference | Look it up | From the number and its author to the first things to check -->
| You see | Written by | Look first at |
|---|---|---|
| 500 | the service | its log, with the request number. The last release |
| 502 at once, for all | the gateway | is the service running? The right port? |
| 502 now and then, on quiet days, mostly `POST` | the gateway | [idle limits](#sl-14): who closes first? |
| 502 in bursts of a few seconds, often after a release | the gateway | [releases](#op-20), scaling, crashes for lack of memory |
| 503 with your own body | the service | its limits, its database |
| 503 without your body | the gateway | [Apache, HAProxy, Envoy](#au-17): the service refuses connections, or its health test fails |
| 504 after a round number of seconds | the gateway | that number is a limit. What's slow behind it? A query, a lock, the bank, a full queue |
| 520 to 526 | Cloudflare | your server as seen from outside [[8]](#r8) |
| 499 rises | NGINX's log | callers lose patience: their limit is shorter than your answer |
| no 5xx, but complaints | nobody | wrong answers with 200, or requests that never arrive |

<a id="rf-29"></a>
## `RF-29` Common Mistakes
<!-- Reference |  | Which beliefs about 5xx are wrong, and why -->
| People think | In truth | Where |
|---|---|---|
| A 5xx means that nothing was done | after 500, 502 and 504 the order may exist | [Outcomes](#ou-09) |
| "Not found" after a timeout means that I may order again | the first order may still be under way | [Client](#by-25) |
| 502 means that the service is down | two healthy programs with the wrong idle limits make it too | [Race](#sl-14) |
| Refused is always 502, too late is always 504 | Apache, HAProxy, Envoy and Go differ | [Other numbers](#au-17) |
| 503 is always safe to repeat | only if the service itself wrote it, before the work | [503](#fc-07) |
| A longer time limit in the gateway cures 504s | it makes more orders wait at the same time | [504](#fc-08) |
| A time limit in the caller stops the work | it stops the waiting. The limit in the database stops the work | [Ordering](#ou-10) |
| Our service has no errors, so there were none | it can't count what never reached it, or what it finished too late | [Counting](#op-19) |
| A few 502s per release are normal | they're orders in unknown state, and avoidable | [Deploys](#op-20) |
| An error is worse than any answer | a wrong answer with 200 is seen by nobody | [2025](#rc-22) |

<a id="rf-30"></a>
## `RF-30` Formulas & Glossary
<!-- Reference |  | Waiting orders, the race, orders lost per release, and all terms -->
| Quantity | Formula | Here |
|---|---|---|
| Orders that wait at the same time | rate × time | 23/s × 30 s = 690 |
| Lost to the race, share | r / P × e^(-T/P), at most r / (T × e) | 0.0005 / (5 × 2.718) = 37 in a million |
| Cut off per release | instances × rate per instance × time of one order | 6 × 23/6 × 0.1 = 2.3 |
| Sent to a closed door per release, if the gateway tries no other | instances × rate per instance × time until the gateways know | 6 × 23/6 × 2 = 46 |
| Calls that arrive at the back | tries of each program, multiplied | 2 × 2 = 4, or 3 × 3 × 3 = 27 |
| Room for tries | limit in front ≥ tries × limit behind + pauses | 30 ≥ 2 × 10 |

All are **calc** with the values of the [reference path](#reference-path).

| Term | Meaning | At the kiosk |
|---|---|---|
| Gateway, proxy | passes requests on and answers back | Mr. Pham |
| Upstream | the server behind the gateway | Sunniva, from where Mr. Pham stands |
| Time limit, timeout | how long one waits | half a minute |
| Keep-alive | the connection stays open for the next request | the phone stays off the hook |
| Idle limit | how long a silent connection is kept | then she hangs up |
| Reset | "this connection doesn't exist any more" | a dead phone |
| Ambiguous outcome | done, not done, or still under way | is there a cupboard? |
| Idempotency key | the number that makes a repetition harmless | order slip 12 |
| Draining | finish what's there, take nothing new | the end of a shift, done politely |
| Commit | the change is final | it's in Ole's book |

<a id="rf-31"></a>
## `RF-31` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | RFC 9110, HTTP Semantics, June 2022, sections 9.2.2, 15 and 15.6 [link](https://www.rfc-editor.org/rfc/rfc9110.txt) | `read` |
| <a id="r2"></a>2 | RFC 9112, HTTP/1.1, June 2022, sections 9.3.1 and 9.5 [link](https://www.rfc-editor.org/rfc/rfc9112.txt) | `read` |
| <a id="r3"></a>3 | NGINX, proxy module, `proxy_read_timeout` and `proxy_next_upstream`, read December 2026 [link](https://nginx.org/en/docs/http/ngx_http_proxy_module.html) | `read` |
| <a id="r4"></a>4 | NGINX, upstream module, `keepalive` and `keepalive_timeout`, read December 2026 [link](https://nginx.org/en/docs/http/ngx_http_upstream_module.html) | `read` |
| <a id="r5"></a>5 | Node.js 26.15.1, HTTP, `server.keepAliveTimeout`, `keepAliveTimeoutBuffer` and `http.createServer` [link](https://nodejs.org/docs/latest-v26.x/api/http.html) | `read` |
| <a id="r6"></a>6 | NGINX 1.30.9, `ngx_http_special_response.c` [link](https://raw.githubusercontent.com/nginx/nginx/release-1.30.9/src/http/ngx_http_special_response.c) | `read` |
| <a id="r7"></a>7 | NGINX 1.30.9, `ngx_http_request.h` [link](https://raw.githubusercontent.com/nginx/nginx/release-1.30.9/src/http/ngx_http_request.h) | `read` |
| <a id="r8"></a>8 | Cloudflare, 5xx errors, with the pages for 520 to 526, read December 2026 [link](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/) | `read` |
| <a id="r9"></a>9 | Apache httpd 2.4.67, `mod_proxy_http.c` [link](https://raw.githubusercontent.com/apache/httpd/2.4.67/modules/proxy/mod_proxy_http.c), and the manual of `mod_proxy` [link](https://httpd.apache.org/docs/2.4/mod/mod_proxy.html) | `read` |
| <a id="r10"></a>10 | HAProxy 3.2.0, configuration manual, status codes [link](https://raw.githubusercontent.com/haproxy/haproxy/v3.2.0/doc/configuration.txt) | `read` |
| <a id="r11"></a>11 | Envoy 1.36.0, access log, response flags [link](https://raw.githubusercontent.com/envoyproxy/envoy/v1.36.0/docs/root/configuration/observability/access_log/usage.rst) | `read` |
| <a id="r12"></a>12 | Go 1.27.0, `httputil/reverseproxy.go`, `defaultErrorHandler` [link](https://raw.githubusercontent.com/golang/go/go1.27.0/src/net/http/httputil/reverseproxy.go) | `read` |
| <a id="r13"></a>13 | Go 1.27.0, `net/http/transport.go`, `shouldRetryRequest` [link](https://raw.githubusercontent.com/golang/go/go1.27.0/src/net/http/transport.go) | `read` |
| <a id="r14"></a>14 | Google Cloud, Troubleshoot external Application Load Balancers, read December 2026 [link](https://docs.cloud.google.com/load-balancing/docs/https/troubleshooting-ext-https-lbs) | `read` |
| <a id="r15"></a>15 | AWS re:Post, How do I troubleshoot Application Load Balancer HTTP 502 errors, read December 2026 [link](https://repost.aws/knowledge-center/elb-alb-troubleshoot-502-errors) | `read` |
| <a id="r16"></a>16 | John Graham-Cumming, Details of the Cloudflare outage on July 2, 2019 [link](https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019/) | `read` |
| <a id="r17"></a>17 | John Graham-Cumming, Cloudflare outage caused by bad software deploy, July 2, 2019 [link](https://blog.cloudflare.com/cloudflare-outage/) | `read` |
| <a id="r18"></a>18 | Matthew Prince, Cloudflare outage on November 18, 2025 [link](https://blog.cloudflare.com/18-november-2025-outage/) | `read` |
| <a id="r19"></a>19 | Yaraslau Kurmyza, Firefox-CI 502 errors post mortem, March 15, 2024 [link](https://lotas.github.io/2024/03/15/gcp-load-balancer-502s.html) | `read` |
| <a id="r20"></a>20 | OWASP, Error Handling Cheat Sheet, read December 2026 [link](https://cheatsheetseries.owasp.org/cheatsheets/Error_Handling_Cheat_Sheet.html) | `read` |
| <a id="r21"></a>21 | NGINX 1.30.9, `ngx_http_upstream.c`, `ngx_http_upstream_next` [link](https://raw.githubusercontent.com/nginx/nginx/release-1.30.9/src/http/ngx_http_upstream.c) | `read` |
| <a id="r22"></a>22 | RFC 9113, HTTP/2, June 2022, sections 6.8 and 8.7 [link](https://www.rfc-editor.org/rfc/rfc9113.txt) | `read` |
| <a id="r23"></a>23 | Cloudflare, Error 522, read December 2026 [link](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-522/) | `read` |
| <a id="r24"></a>24 | Cloudflare, Error 524, read December 2026 [link](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-5xx-errors/error-524/) | `read` |
| <a id="r25"></a>25 | HAProxy 3.2.0, `http_ana.c`, `http_return_srv_error` [link](https://raw.githubusercontent.com/haproxy/haproxy/v3.2.0/src/http_ana.c) | `read` |
| <a id="r26"></a>26 | Apache httpd 2.4.67, `mod_proxy.c`, `proxy_handler` [link](https://raw.githubusercontent.com/apache/httpd/2.4.67/modules/proxy/mod_proxy.c) | `read` |
| <a id="r27"></a>27 | Envoy 1.36.0, router filter, `x-envoy-retry-on` [link](https://raw.githubusercontent.com/envoyproxy/envoy/v1.36.0/docs/root/configuration/http/http_filters/router_filter.rst) | `read` |
| <a id="r28"></a>28 | RFC 4918, WebDAV, June 2007, section 11.5 [link](https://www.rfc-editor.org/rfc/rfc4918.txt) | `read` |
| <a id="r29"></a>29 | RFC 5842, Binding Extensions to WebDAV, April 2010, section 7.2 [link](https://www.rfc-editor.org/rfc/rfc5842.txt) | `read` |
| <a id="r30"></a>30 | RFC 6585, Additional HTTP Status Codes, April 2012, section 6 [link](https://www.rfc-editor.org/rfc/rfc6585.txt) | `read` |
