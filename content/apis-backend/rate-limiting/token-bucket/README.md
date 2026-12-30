<!-- ENG-14.53 | deep | L -->
# Token Bucket
`ENG-14.53` [Backend & APIs](../../README.md) › Traffic Policy › Rate Limiting · about 78 minutes

A token bucket decides who may go now and who has to wait. It fills at a steady pace, every request takes something out, and an empty bucket says no. Websites, cloud disks and network cards use it, because it gives a good customer a busy second and still holds the average. After this page you can choose the two numbers, keep them right on eight machines at once, and build the whole thing yourself.

**Needs**: [Headers](../../http-messages/headers/README.md) for Level 2, nothing for Level 1. **Leads to**: [Leaky Bucket](../leaky-bucket/README.md), [Sliding Window Counter](../sliding-window-counter/README.md), [429 & Retry-After](../429-retry-after/README.md), [Design a Distributed Rate Limiter](../../../system-design/easy-system-problems/design-a-distributed-rate-limiter/README.md), [Load Shedding](../../../reliability-performance/resilience-patterns/load-shedding/README.md).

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
    <h8>A ride for free</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Jars at the Carousel</a></td><td>How a jar lets six children ride at once and still leaves horses for others</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Note on the Lid</a></td><td>How Casimir keeps thirty jars without ever filling one</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Two Helpers, One Lid</a></td><td>How one token pays for two rides, and what ends that</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Limits on the Web</a></td><td>Where you met a bucket this week, and the words that the page needs</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 21 minutes</td></tr>
    <!-- Algorithm -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Algorithm</h3>
    <h8>Two numbers</h8></td>
    <td nowrap><code>AL-05</code></td><td><a href="#al-05">Rate & Burst</a></td><td>What 100/s with 200 allows in the first second, and what per minute</td></tr>
    <tr><td nowrap><code>AL-06</code></td><td><a href="#al-06">Lazy Refill</a></td><td>How one subtraction replaces a timer for 12,000 customers</td></tr>
    <tr><td nowrap><code>AL-07</code></td><td><a href="#al-07">429 & Retry-After</a></td><td>What a refused request gets back, and why "1 second" is a rough answer</td></tr>
    <tr><td nowrap><code>AL-08</code></td><td><a href="#al-08">Weighted Requests</a></td><td>When a search should take 10 tokens and a read 1</td></tr>
    <!-- Bucket Placement -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Bucket Placement</h3>
    <h8>One shelf or eight</h8></td>
    <td nowrap><code>BP-09</code></td><td><a href="#bp-09">Bucket Location</a></td><td>Why 100/s becomes 800/s, or 12.5/s for the unlucky</td></tr>
    <!-- Limit Policy -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Limit Policy</h3>
    <h8>Whose jar</h8></td>
    <td nowrap><code>LP-10</code></td><td><a href="#lp-10">Limit Keys</a></td><td>By what to count, and how each of them is avoided</td></tr>
    <tr><td nowrap><code>LP-11</code></td><td><a href="#lp-11">Limit Sizing</a></td><td>From real traffic and capacity to 100 and 200</td></tr>
    <tr><td nowrap><code>LP-12</code></td><td><a href="#lp-12">Oversubscription</a></td><td>Why 12,000 limits add up to 1,200,000/s with room for 20,000/s</td></tr>
    <tr><td nowrap><code>LP-13</code></td><td><a href="#lp-13">Shadow Mode</a></td><td>How to watch who would be refused before refusing anyone</td></tr>
    <tr><td nowrap><code>LP-14</code></td><td><a href="#lp-14">NGINX Configuration</a></td><td>The reference limit in a few lines, and the five traps in them</td></tr>
    <tr><td nowrap><code>LP-15</code></td><td><a href="#lp-15">Rate Limiter Comparison</a></td><td>Four algorithms on the same 60 seconds of traffic</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 34 minutes</td></tr>
    <!-- Slow Motion -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Slow Motion</h3>
    <h8>Second by second</h8></td>
    <td nowrap><code>SM-16</code></td><td><a href="#sm-16">Burst of 350 in Slow Motion</a></td><td>What the bucket holds after each step of the example</td></tr>
    <!-- Races -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Races</h3>
    <h8>Pia and Oskar</h8></td>
    <td nowrap><code>RA-17</code></td><td><a href="#ra-17">Check-Then-Act Race</a></td><td>How two gateways spend the same last token within half a millisecond</td></tr>
    <tr><td nowrap><code>RA-18</code></td><td><a href="#ra-18">Locks, Compare-and-Swap & Sharding</a></td><td>Three ways to make it atomic, with their cost when eight threads want the same bucket</td></tr>
    <tr><td nowrap><code>RA-19</code></td><td><a href="#ra-19">Bucket in One Number</a></td><td>How tokens and time become a single point in time that one instruction can swap</td></tr>
    <!-- Time -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Time</h3>
    <h8>Halves and clocks</h8></td>
    <td nowrap><code>TI-20</code></td><td><a href="#ti-20">Fractional Tokens</a></td><td>How rounding can take all tokens away from the busiest customer</td></tr>
    <tr><td nowrap><code>TI-21</code></td><td><a href="#ti-21">Clock Steps & Time Source</a></td><td>Why a clock that is 5 ms ahead triples the limit, and whose clock should count</td></tr>
    <!-- Shared Store -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Shared Store</h3>
    <h8>One shelf</h8></td>
    <td nowrap><code>ST-22</code></td><td><a href="#st-22">Redis Lua Script</a></td><td>Stripe's published script line by line, four things to change, and the bytes</td></tr>
    <tr><td nowrap><code>ST-23</code></td><td><a href="#st-23">Store Round Trips & Hot Keys</a></td><td>What 0.25 ms per request costs, and how one refused customer fills the store</td></tr>
    <tr><td nowrap><code>ST-24</code></td><td><a href="#st-24">Token Leasing</a></td><td>How a gateway takes 20 tokens at once, and how far the limit slips</td></tr>
    <tr><td nowrap><code>ST-25</code></td><td><a href="#st-25">Store Outage</a></td><td>Allow, refuse or fall back, what each costs, and who decides it</td></tr>
    <tr><td nowrap><code>ST-26</code></td><td><a href="#st-26">Bucket Memory & Eviction</a></td><td>1.5 MB for 12,000 keys, 12.8 GB for 100 million, and when a note may go</td></tr>
    <!-- Implementations -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Implementations</h3>
    <h8>Five programs</h8></td>
    <td nowrap><code>IM-27</code></td><td><a href="#im-27">Limiters in Real Code</a></td><td>The same two questions put to five real programs</td></tr>
    <tr><td nowrap><code>IM-28</code></td><td><a href="#im-28">Client-Side Throttling</a></td><td>How a client uses the same bucket to never see a 429</td></tr>
    <tr><td nowrap><code>IM-29</code></td><td><a href="#im-29">Traffic Shaping in Linux</a></td><td>The same bucket for bytes, and why it can be too small to work</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What it looks like outside</h8></td>
    <td nowrap><code>RC-30</code></td><td><a href="#rc-30">Stripe's Four Limiters</a></td><td>How often each of four limiters said no in one month</td></tr>
    <tr><td nowrap><code>RC-31</code></td><td><a href="#rc-31">Google Cloud, June 2025</a></td><td>How the program that checks every quota took the APIs down with it</td></tr>
    <tr><td nowrap><code>RC-32</code></td><td><a href="#rc-32">Google Login, December 2020</a></td><td>How a limit that was computed automatically fell far below what was needed</td></tr>
    <tr><td nowrap><code>RC-33</code></td><td><a href="#rc-33">Burst Credits of a Cloud Disk</a></td><td>Why a job on a small disk takes five hours instead of one</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 10 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From a jar to eight gateways</h8></td>
    <td nowrap><code>BY-34</code></td><td><a href="#by-34">Jar in Memory</a></td><td>Step 1: the whole algorithm in three lines, first in minutes, then in seconds</td></tr>
    <tr><td nowrap><code>BY-35</code></td><td><a href="#by-35">Eight Threads & a Lock</a></td><td>Steps 2 and 3: eight helpers spend one token, then a lock ends it</td></tr>
    <tr><td nowrap><code>BY-36</code></td><td><a href="#by-36">Shared Store</a></td><td>Step 4: one store over a real connection, and what GET and SET do to it</td></tr>
    <tr><td nowrap><code>BY-37</code></td><td><a href="#by-37">Leases</a></td><td>Step 5: 18 trips instead of 350, and the price of it</td></tr>
    <tr><td nowrap><code>BY-38</code></td><td><a href="#by-38">Break the Clock</a></td><td>Step 6: a clock that jumps back locks an honest customer out</td></tr>
    <tr><td nowrap><code>BY-39</code></td><td><a href="#by-39">Exercises</a></td><td>Four questions from easy to hard, with answers that ran</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look things up</h8></td>
    <td nowrap><code>RF-40</code></td><td><a href="#rf-40">Common Mistakes</a></td><td>What people believe about limits, and why it's wrong</td></tr>
    <tr><td nowrap><code>RF-41</code></td><td><a href="#rf-41">Formulas & Programs</a></td><td>The arithmetic of the page, and which file computes what</td></tr>
    <tr><td nowrap><code>RF-42</code></td><td><a href="#rf-42">Glossary</a></td><td>Terms with an everyday image</td></tr>
    <tr><td nowrap><code>RF-43</code></td><td><a href="#rf-43">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A carousel, a shelf of jars and some wooden tokens. No computer needed.

<a id="id-01"></a>
## `ID-01` Jars at the Carousel
<!-- The Idea | A ride for free | How a jar lets six children ride at once and still leaves horses for others -->
Casimir runs an old carousel in a park. It has twelve horses. His guests pay, but the children of the neighborhood may ride for free. One Saturday a girl came with twelve cousins, they took every horse, ride after ride, and the paying guests went home.

![An old carousel with two floors, wooden horses, a stairway and a painted roof on a square](./figures/carousel.jpg)
*Figure 1: An old carousel in La Rochelle, with stairs and two floors. A small booth stands on the right. Casimir sits in one like it. Photo: Jebulon, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:Man%C3%A8geLR1.jpg). Scaled down.*

He doesn't want to forbid the free rides. He wants them to be **fair**. So he puts a shelf into his booth, with a jar for each child, and makes three rules:

1. Every ten minutes one wooden token goes into each jar.
2. A jar holds six tokens. If it's full, the new token stays in the box.
3. A ride costs one token. No token, no ride.

![Four jars on a shelf in the booth. Nell's jar holds six tokens and is full, Tom's holds two, Ida's is empty, Sam's holds five. A token comes to each jar every ten minutes](./figures/jars.svg)
*Figure 2: Each child has their own jar. Whoever empties theirs takes nothing from the others.*

On Saturday at two o'clock Nell comes with five friends. Her jar has been filling up since the morning and is full: six tokens, six riders, all at once. They have a great time. At five past two they want to ride again, and the jar is empty. "The next token comes at ten past two," says Casimir.

So the jar does two things that seem to contradict each other. It lets Nell have **six rides in one moment**, and it still gives her only **one ride every ten minutes** in the long run. The size of the jar decides the first, the pace of the tokens the second.

<a id="id-02"></a>
## `ID-02` Note on the Lid
<!-- The Idea |  | How Casimir keeps thirty jars without ever filling one -->
Thirty children, thirty jars, every ten minutes: Casimir would do nothing else all day. On the second Saturday he has a better idea. He puts nothing into the jars any more. He writes a note on the lid instead: how many tokens were left, and when. And he only does the sum **when somebody comes**.

![Four pictures of Nell and Casimir. At two o'clock six ride and the lid goes from 6 to 0. At five past two he says: next one at 2:10. At ten past three the lid goes from 6 to 2. At twenty to four it goes from 5 to 2 for the swing boat](./figures/saturday.svg)
*Figure 3: The lid changes only when Nell stands there. Between her visits nobody has to do anything.*

- At **ten past three** Nell is back. Seventy minutes have passed, so seven tokens would have come. Only six fit. Four of the children ride, and Casimir writes "2 left at 3:10".
- At **twenty to four** he reads the note: 2 left, and 30 minutes have passed, so 3 more. That makes 5.
- The **swing boat** next to the carousel needs a helper and takes longer, so it costs three tokens. Nell pays 3 of her 5, and he writes "2 left at 3:40".

Two numbers per child, and one small sum per visit. Tom hasn't come for weeks, and his jar costs no work at all. When he comes, it's full.

<a id="id-03"></a>
## `ID-03` Two Helpers, One Lid
<!-- The Idea |  | How one token pays for two rides, and what ends that -->
A week later the park is so full that Casimir needs help. Pia and Oskar each open a window of the booth, and they share the shelf. On Nell's lid stands "1 left at 4:00". A minute later two of her friends arrive, one at each window.

![Four pictures. Pia reads 1 on Nell's lid. Oskar reads 1 on the same lid. Pia writes 0 and gives a token away. Oskar writes 0 too and gives a second one away](./figures/two-helpers.svg)
*Figure 4: Nobody cheated and nobody miscounted. Both read the lid before one of them wrote.*

The cure is a rule for the hands and not for the head: whoever wants to look at a lid **takes it off the shelf**, reads, counts, writes, and puts it back. The other one waits those few seconds.

![Three pictures. Pia takes the lid with 1. She writes 0 and puts it back. Oskar takes the lid, sees 0 and says: empty, next one at 4:10](./figures/one-lid.svg)
*Figure 5: Reading, counting and writing are now one thing. Oskar reads what Pia wrote.*

And then the park gets a **second booth** on its other side, with its own shelf and its own jars. Now Nell can get six rides here and six there. Both booths are honest, and together they give twice as much as Casimir wanted. There are two ways out. The booths share one shelf, and somebody walks across the park for each child. Or each booth fetches a few tokens in advance and keeps them in a drawer.

![Three pictures. With two shelves Nell gets six rides at each booth. With one shelf Oskar walks across the park for each child. With three tokens in his drawer he walks once for three children](./figures/second-booth.svg)
*Figure 6: Two shelves are quick and too generous, one shelf is right and slow, a drawer lies between them.*

<a id="id-04"></a>
## `ID-04` Limits on the Web
<!-- The Idea |  | Where you met a bucket this week, and the words that the page needs -->
A website has the same trouble as the carousel. Many customers use the same computers. One day the program of a single customer has a mistake and asks for something 1,000 times a second, all night long. Without a limit it takes every horse, and all the others wait.

So the website keeps a jar for each customer, usually as two numbers: how many tokens were left, and when.

```mermaid
flowchart TB
  N["Nell's program<br/>asks"] --> L["Look at the note:<br/>how many were left, and when?"]
  L --> S["Add what came since,<br/>but never more than fits"]
  S --> Q{"Is there<br/>a token?"}
  Q -->|yes| P["Take it, write a new note,<br/>do the work"]
  Q -->|no| R["Say: too many.<br/>Try again in 1 second"]
```
*Figure 7: The same steps as at the booth. The computer does them for each request, in less than a thousandth of a second.*

| Word on this page | At the carousel | In a computer |
|---|---|---|
| **Request** | a child who wants a ride | one message that asks for something: a page, a price, an order |
| **Token** | the wooden token | the right to one request. Nothing is really stored but a number |
| **Bucket** | Nell's jar | the tokens of one customer |
| **Rate** | one every ten minutes | how fast tokens come back. This is the average that you can't beat for long |
| **Burst** | six riders at once | many requests in one moment. The size of the bucket is the largest one that passes |
| **Key** | the name on the jar | what the limit counts by: a customer, a user, an address |
| **Refuse** | "empty, next one at 2:10" | a short answer that says no, and when to come back |
| **Limiter** | Casimir | the part of the program that does all this |

**Where the picture stops being true.** Casimir's tokens are whole, and at five past two he says "none". A computer counts "half a token". Nell is sad, but she goes to the swings and waits. A program that's refused can ask again in the same thousandth of a second, thousands of times. Casimir knows her face, but a computer knows only the name on the jar, and one person can come with ten names. And the jars protect him from **one** greedy child, not from all of them: thirty full jars are 180 rides, and he has twelve horses.

**Where you've met it**

- **Holidays at work**: two days come with each month, and at most 30 can be saved. You may take ten at once, and then you wait for new ones. The monthly data of a phone plan is different: it comes back all at once, on one day.
- **"Too many attempts, try again later"** after a wrong password is a small bucket. This one protects your account from people who guess.
- **A game with energy hearts** that come back one by one, five at most, is a token bucket that you can see.

**In one breath.** Every customer has a jar with room for a few tokens, one token comes back every so often, and every request costs one. A full jar allows a busy moment, an empty one says "wait", and so nobody can take everything from the others. And nobody has to fill the jars, because it's enough to write down how many were left and when, and to do the sum when somebody comes.

That works with thirty children and one shelf. How does it work with 12,000 callers, eight entrances and 10,000 requests a second?

# Level 2: How it works
The park is now **Orchard**, a company whose computers keep the orders of 500,000 web shops. 12,000 programs of other people call it, and each has a key of its own. One of them is the program of Nell's shop. It sends a request each time an order changes, and it always sends its key along, so Orchard knows whose bucket to look at.

- A **server** is a computer that answers requests. A **client** is the program that sends them, here Nell's shop.
- An **API** is the set of requests that a server offers to programs. A person clicks, a program calls the API.
- A **gateway** is the entrance: a server that looks at each request first and passes it on to the right one behind it. Casimir's booth is a gateway. Orchard has eight.
- A **load balancer** stands before the gateways and picks one of them for each request or connection. A **proxy** is any server that passes requests on for somebody else, so a gateway is one too.
- A **key** (or [API key](../../../security/authentication/api-keys/README.md)) is a long secret word that a client sends with each request. It says who is asking.
- **HTTP** is the language of these requests. Every answer has a **status code**, a number of three digits: 200 means fine, 429 means too many requests. **Headers** are the lines above the content, such as `Retry-After: 1`. `GET` in front of an address means "show me", `PATCH` "change this".
- **Envoy** and **NGINX** are widely used programs for such a gateway.
- A **store** is a server that only keeps small notes and gives them back very fast. **Redis** is the best-known program for it.
- **ms** is a thousandth of a second, **µs** a millionth, **ns** a billionth.

![Nell's shop and other shops send requests to eight gateways. The gateways ask a limit store for a token. What passes goes to the order service](./figures/parts.svg)
*Figure 8: The eight gateways are eight booths. The limit store is the one shelf that they share. Behind them stands what has to be protected.*

One request takes this way:

1. Nell's shop sends `PATCH /orders/ord_7Q2M9KX4` with its key.
2. One of the eight gateways gets it, reads the key and finds the limit that belongs to it.
3. The gateway asks the limit store: one token from the bucket of this key, please.
4. The store reads the note, adds what came since, takes one token if there is one, writes the new note and answers yes or no.
5. **Yes**: the request goes on to the order service. **No**: the gateway answers 429 itself, and the order service never hears of it.

## Reference limit
| Parameter | Value | Origin |
|---|---|---|
| Rate | 100 tokens/s per key | set |
| Size of the bucket | 200 tokens per key | set |
| From empty to full | 200 / 100 = 2 s | calc |
| One new token | every 10 ms | calc |
| Keys | 12,000, one for each program that calls | set |
| Gateways | 8, on this page all in one region | set |
| All requests | 4,000/s on average, 10,000/s at the peak | set |
| Order service | can do 20,000/s | set |
| Work of the order service | reading one order 1 ms, a search through all of them 10 ms | set |
| Largest shop on a normal day | 40/s in its busiest minute, bursts of 120 | set |
| Way to the store and back | 0.25 ms | set |
| Longest wait for the store | 20 ms, the default of the [Envoy proxy](../../../systems/envoy-proxy/README.md) [[8]](#r8) | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

**The example.** Nell's shop is quiet for a while. Then a sale ends, 350 prices change, and her program sends **350 requests at once**. 200 pass, 150 don't. This page follows those 350.

<a id="al-05"></a>
## `AL-05` Rate & Burst
<!-- Algorithm | Two numbers | What 100/s with 200 allows in the first second, and what per minute -->
How many rides does Nell get in an hour, if her jar is full at the start? Six at once, and then one every ten minutes. Every token bucket keeps this promise:

> In any stretch of T seconds at most **size + rate × T** requests pass.

The [Linux kernel](../../../systems/linux-kernel/README.md) states it the same way in the source of its own token bucket: the data sent in an interval from t_i to t_f doesn't exceed B + R × (t_f − t_i), with B for the size and R for the rate. [[1]](#r1) For the reference limit (**calc**):

| In any | at most | per second on average |
|---|---:|---:|
| instant | 200 | |
| second | 200 + 100 × 1 = 300 | 300 |
| 10 seconds | 200 + 100 × 10 = 1,200 | 120 |
| minute | 200 + 100 × 60 = 6,200 | 103 |
| hour | 200 + 100 × 3,600 = 360,200 | 100 |

So "100 a second" is true for the hour, and wrong by a factor of three for the worst second. Whoever protects a server that can't do 300 in a second has to know that.

![Tokens over time. The line drops from 200 to 0 at the start, climbs to 100 after one second, drops to 0, climbs to 50 at 1.5 seconds, drops to 0, and is back at 200 at 3.5 seconds](./figures/tokens.svg)
*Figure 9: The climb is always the same, 100 tokens per second. The drops are the requests. Computed with the rule of the next topic, the same values that step1.py prints.*

**How long does a busy phase last?** While requests come at r per second, the bucket loses r − 100 per second. It's empty after size / (r − rate). At 400/s that's 200 / 300 = **0.67 s**, at 150/s 200 / 50 = **4 s**, and at 100/s or less never (**calc**).

<a id="al-06"></a>
## `AL-06` Lazy Refill
<!-- Algorithm |  | How one subtraction replaces a timer for 12,000 customers -->
Casimir's note on the lid is the whole trick. A timer that adds tokens for 12,000 keys, 100 times a second, would do 1.2 million additions a second (**calc**), most of them for programs that sleep. The note needs one sum per request:

```text
tokens = min(size, tokens + (now - last) × rate)     what came since the last visit, but never more than fits
last   = now
if tokens >= price:  tokens = tokens - price, pass
else:                refuse, and the wait is (price - tokens) / rate
```

By hand, for the moment when Nell's 150 refused requests come back (**calc**): the note says 0 tokens at 0.0 s, now it's 1.0 s. min(200, 0 + 1.0 × 100) = 100. So 100 pass and 50 don't.

- **Two numbers are enough**: tokens and time. With 8 bytes each that's 16 bytes per key, 192 kB for all 12,000 (**calc**).
- **A customer who stays away costs nothing.** After 2 s without a request a bucket is full, whatever the note says. The store may throw the note away, and a missing note means "full".
- **The wait is exact.** With 0 tokens the next one is there in (1 − 0) / 100 = 10 ms (**calc**). Few other limiters can say that so easily.

<a id="al-07"></a>
## `AL-07` 429 & Retry-After
<!-- Algorithm |  | What a refused request gets back, and why "1 second" is a rough answer -->
"Empty, the next one comes at 2:10" is a better answer than "no". HTTP has the status code 429 for it, and a header that says when to come back. [[2]](#r2)[[3]](#r3)

```http
HTTP/1.1 429 Too Many Requests
Retry-After: 1
Content-Type: application/problem+json

{"type":"https://api.orchard.example/problems/rate-limit","title":"Too many requests","status":429,
 "detail":"The limit of this key is 100 requests per second with bursts of 200."}
```

- `Retry-After` counts in **whole seconds**. [[3]](#r3) Nell's next token is there after 10 ms, but the smallest useful value is 1. Then 100 tokens are waiting.
- All 150 refused requests got the same number, so all 150 come back in the same moment. A good client adds a random time to each, called jitter: [Retries with Backoff & Jitter](../../../reliability-performance/resilience-patterns/retries-with-backoff-jitter/README.md).
- **Refuse early.** The refusal has to be much cheaper than the work, or the limiter protects nothing. That's why it stands in the gateway and not behind the database.
- **429 or 503?** 429 says "you sent too much", 503 says "we can't right now". Clients treat them differently: [4xx Client Errors](../../http-status-codes/4xx-client-errors/README.md).

**A real answer.** GitHub's API tells you with every request how much you have left. This came on December 24, 2026, other headers left out:

```http
GET /zen HTTP/1.1
Host: api.github.com

HTTP/1.1 200 OK
Date: Thu, 24 Dec 2026 02:03:43 GMT
X-RateLimit-Limit: 60
X-RateLimit-Remaining: 59
X-RateLimit-Used: 1
X-RateLimit-Resource: core
X-RateLimit-Reset: 1798081433
```

60 requests an hour without a login, counted by address. [[4]](#r4) `Reset` is a moment, in seconds since 1970: 03:03:53 on the same day, 3,610 s after the `Date` (**calc**). So the counter goes back to 60 at **one** moment. That's a window and not a bucket: a token bucket with the same numbers would give back one request every 60 s.

A shared form for such headers, `RateLimit-Policy` (the rule) and `RateLimit` (what's left), is still a draft of the IETF, the group that writes the standards of the internet. The newest is number 12 of November 20, 2026. In its example `RateLimit-Policy: burst;q=100;w=60,"daily";q=1000;w=86400`, `q` is how much is allowed and `w` in how many seconds. It also proposes a shared problem type, `quota-exceeded`. [[5]](#r5) Until it's done, every API has its own names, and Orchard's `rate-limit` is one of them.

<a id="al-08"></a>
## `AL-08` Weighted Requests
<!-- Algorithm |  | When a search should take 10 tokens and a read 1 -->
The swing boat costs three tokens because it's more work. An API has swing boats too: reading one order takes 1 ms of a server, searching through all of them 10 ms. If both cost one token, the searches decide how much the limit is worth.

With a price of 10 per search the same bucket allows (**calc**):

| Mix | at once | for ever |
|---|---:|---:|
| only reads, 1 token | 200 | 100/s |
| only searches, 10 tokens | 20 | 10/s |
| half and half, 5.5 tokens on average | 36 | 18/s |

GitHub does this with "points": most GET requests cost 1, most requests that change something cost 5, and 900 points a minute are allowed. [[4]](#r4)

- **A price above the size never passes.** An export for 250 tokens is refused for ever, and `Retry-After` promises a moment that never comes. Check it when the prices are set, and refuse such a request with another error than 429.
- **A rate of 0** doesn't mean "blocked". A full bucket still lets 200 pass, and then the wait is 1 / 0, which is an error in most languages. If the limiter lets everybody pass after an error, the blocked customer is free. Refuse such a customer before the sum.
- **Some prices are known only afterwards**, such as the time that a query took. Then take 1 before and the rest after. The bucket may go below zero for that, and the customer pays the debt with waiting.

<a id="bp-09"></a>
## `BP-09` Bucket Location
<!-- Bucket Placement | One shelf or eight | Why 100/s becomes 800/s, or 12.5/s for the unlucky -->
The second booth in the park is the hardest part of the whole subject. Orchard has eight gateways, and a request of Nell's shop can arrive at any of them. Where does her bucket stand?

[`gateways.py`](gateways.py) sends 1,000 requests a second from one shop for 10 s, once spread evenly over all eight gateways and once over a single connection that ends at one of them. "Trips" are questions to the store, "last s" is what passes in the last second, when the first burst is over.

```text
$ python3 gateways.py
10,000 requests in 10 s                  over all 8 gateways         over one connection
                                   passed  last s   trips      passed  last s   trips
each its own, 100/s and 200          9592     800       0        1199     100       0
each its own, 12.5/s and 25          1192      96       0         149      12       0
one shared store                     1199     100   10000        1199     100   10000
leases of 20 tokens                  1180     100     457        1180     100     108

...
```

![Bars. Own full buckets let 800 a second pass, own buckets of an eighth 96 or 12, a shared store 100, leases of 20 tokens 100](./figures/gateways.svg)
*Figure 10: The limit is 100. Buckets of their own are either eight times too generous or eight times too strict. Computed by gateways.py.*

| Where | What it costs | Take it when |
|---|---|---|
| **Each gateway its own, full limit** | the limit is up to 8 times as high, and grows when you add gateways | the limit only has to stop disasters |
| **Each gateway its own, an eighth** | nothing, if requests are spread evenly. A shop with one long connection gets 12.5/s instead of 100 | a load balancer deals out every single request in turn |
| **One shared store** | 0.25 ms for each request, and a new thing that can fail | the limit is a promise, or somebody pays for it |
| **Leases**: tokens on loan, the drawer of the booth | a gateway fetches 20 tokens and serves them alone. 457 trips instead of 10,000, and the limit can slip by up to 152 | many requests per key, or a store that's far away |

Amazon describes the same choice for its own services, with the same weakness of the divided limit: it assumes that requests are spread evenly over the servers. [[6]](#r6) Level 3 follows the store and the leases down to single commands.

<a id="lp-10"></a>
## `LP-10` Limit Keys
<!-- Limit Policy | Whose jar | By what to count, and how each of them is avoided -->
Casimir writes names on the jars. If he wrote "blue jacket", two children would share a jar, and one with two jackets would have two.

| Count by | Good for | How it's avoided, or whom it hits by mistake |
|---|---|---|
| **API key** | programs of known customers | one customer makes ten keys. So count by account, and give keys their share of it |
| **User** | people who are logged in | free accounts are cheap. Limit how many can be made |
| **Address** | requests before the login | a whole school or mobile network shares one address. And with IPv6, the newer and longer kind of address, one home has more of them than anybody can count. All of a home begin with the same 64 bits, so count by those |
| **Endpoint and customer** (an endpoint is one kind of request, such as "search orders") | one expensive kind of request | the sum over all endpoints can still be too much. Keep a second bucket for everything |

An address is only as good as the header it comes from. Behind a proxy all requests seem to come from the proxy, so **one** bucket serves the whole world and fills up at once. Proxies therefore write the real address into a header, `X-Forwarded-For`. But a client can send this header too, with any address in it. Take only what your own proxy added.

**A login** gets two small buckets, one per account and one per address. Only the first one stops ten thousand machines that try the same account, and only the second one stops a machine that tries ten thousand accounts. The first one also has a price: a stranger can lock you out by guessing wrong on purpose.

<a id="lp-11"></a>
## `LP-11` Limit Sizing
<!-- Limit Policy |  | From real traffic and capacity to 100 and 200 -->
Why one token every ten minutes, and why six? Casimir watched for two Saturdays before he wrote it down. For an API it's the same order:

1. **Look at the busiest normal customer.** Orchard's largest shop needs 40/s in its busiest minute, and its largest burst is 120.
2. **The rate** comes from the minute: 40 with room for growth, so 100.
3. **The size** comes from the burst: 120 with room, so 200. Ask also how long it lasts: 200 are 2 s at the full rate.
4. **Hold it against what you protect.** The order service does 20,000/s. One shop with 100/s takes 0.5 % of it, and its full bucket 1 % of one second (**calc**).
5. **Say it in public.** Stripe writes 100 requests a second for a live account into its documentation, and 25 a second for most single endpoints. [[7]](#r7)

A large size with a small rate suits people: they click, wait, click. A small size suits programs that can wait. If both matter, use two buckets: a large one with a slow rate, and a small one with a fast rate that limits the worst second. Amazon combines buckets this way. [[6]](#r6)

**Two buckets: both or none.** A child may need a token **and** a ticket for the day. If Casimir takes the token first and then sees that the ticket is used up, he has to give the token back. So refill all buckets, look at all of them, and only then take. In exercise 2 the naive way burns 200 tokens for 50 requests that pass. And tell the client **which** limit said no: "wait 1 second" and "come back tomorrow" are different answers.

<a id="lp-12"></a>
## `LP-12` Oversubscription
<!-- Limit Policy |  | Why 12,000 limits add up to 1,200,000/s with room for 20,000/s -->
Thirty full jars are 180 rides, and Casimir has twelve horses. He knows it, and sleeps well, because thirty children never come in the same minute. Orchard bets in the same way.

![Three bars. All 12,000 limits together are 1,200,000 requests a second, the servers can do 20,000, the usual peak is 10,000](./figures/promised.svg)
*Figure 11: Orchard has promised sixty times what it has. Every shared service does that, and it works as long as the customers don't move together. Values from the reference table.*

The arithmetic says when it stops working (**calc**):

- 10,000/s are free at the peak. **100 callers** that use their full rate at the same time fill them. That's 0.8 % of all.
- Full buckets are worse. If 100 callers send 200 requests in the same moment, 20,000 requests arrive at once. The 10,000/s that are free need 2 s for them.

And customers do move together: on Black Friday, at midnight, or when a library that 500 programs use has a mistake. Nobody breaks a limit then. So limits per customer protect the customers **from each other**, and something else has to protect the service: a limit on all requests together, or on those that run at the same time, which refuses the least important first. That's [Load Shedding](../../../reliability-performance/resilience-patterns/load-shedding/README.md).

<a id="lp-13"></a>
## `LP-13` Shadow Mode
<!-- Limit Policy |  | How to watch who would be refused before refusing anyone -->
Before the first child is sent away, Casimir only makes a mark in his notebook: "would have said no". A new limit starts the same way. It counts, writes down whom it would refuse, and lets everybody pass.

- **What you look for**: who would be hit, how often, and is it a mistake in their program or their normal day?
- **Who does it**: Stripe advises it for every limiter and calls it a dark launch. [[9]](#r9) Some systems at Amazon first run changed limits in an "evaluation mode". [[6]](#r6) NGINX has a switch, `limit_req_dry_run on`. [[10]](#r10)
- **What it can't show**: a crash in the limiter itself, since the same code runs. And what the clients do once they're refused. A program that repeats at once turns 150 refusals into thousands of requests.

Afterwards two things stay: a switch that turns each limit off within seconds, and a graph of refusals per customer. A limit that nobody watches is found by the customers.

<a id="lp-14"></a>
## `LP-14` NGINX Configuration
<!-- Limit Policy |  | The reference limit in a few lines, and the five traps in them -->
NGINX, a widely used web server, has a limiter built in. The reference limit looks like this, per value of the header `X-Api-Key`:

```nginx
limit_req_zone $http_x_api_key zone=shops:10m rate=100r/s;     # notes for all keys in 10 MB, shared by the processes of this server
limit_req_zone $binary_remote_addr zone=addresses:10m rate=500r/s;  # second line of defense
server {
    location / {
        limit_req zone=shops burst=200 nodelay;                # nodelay: refuse or pass at once, never hold back
        limit_req zone=addresses burst=1000 nodelay;           # set: one address may be several shops
        limit_req_status 429;                                  # the default is 503
        proxy_pass http://orders;
    }
}
```

- **Without `nodelay`** excess requests are held back and sent on at 100/s. [[10]](#r10) The last one of a burst waits 2 s, and it holds a connection for that long.
- **Without the status line** a client gets 503 and believes that your server is broken.
- **The client writes this header.** NGINX doesn't know which keys are real. A new made-up key in each request always finds a full bucket, and without a key nothing is counted at all. The second zone, by address, still counts both. Better still, the keys are checked in a layer before this one.
- **Each server has its own zone.** Eight of them allow 800/s, the first row of Figure 10.

One detail from the source: the first request of a new key costs nothing, each further one costs 1, and 200 fit. So the real number is 1 + 200 = **201** at once and not 200 (**calc**, from the code [[11]](#r11)). This file wasn't run here.

<a id="lp-15"></a>
## `LP-15` Rate Limiter Comparison
<!-- Limit Policy |  | Four algorithms on the same 60 seconds of traffic -->
Is the jar the best way to be fair? Four common limiters get the same minute of one shop, all set to 100/s:

- **Token bucket**: a request takes a token, or is refused.
- **Leaky bucket** as a queue: requests wait in line and leave at an even pace, one every 10 ms. If 200 wait already, the next one is refused.
- **Fixed window**: count to 100, and start again at 0 with every full second.
- **Sliding window counter**: like the fixed one, but a part of the last second still counts.

The shop sends 40/s all the time, 350 at once at second 10, 400/s for 15 seconds because of a mistake, and 200 around the edge between two seconds. [`limiters.py`](limiters.py) prints:

```text
$ python3 limiters.py
8,950 requests in 60 s               passed  refused  of the 350  worst 1 s  worst 50 ms  longest wait
token bucket, 100/s and 200            3898     5052         200        299          202        0.00 s
leaky bucket, 100/s, queue of 200      3898     5052         200        100            5        2.00 s
fixed window, 100 per second           3480     5470         100        199          161        0.00 s
sliding counter, 100 per second        3403     5547          60         99           61        0.00 s
sliding counter, 100 requests 1 ms before the edge and then one per ms: 199 pass within 1 s
```

![Requests per second around second 10. Asked for are 390, the token bucket lets 239 pass in that second, the leaky bucket 100 per second for three seconds and 59 in the fourth](./figures/limiters.svg)
*Figure 12: The token bucket passes the burst at once, the leaky bucket stretches it over four seconds. Computed by limiters.py.*

- **Token and leaky bucket let exactly the same number pass**: 3,898. It's the same arithmetic. One lets the burst through, the other one makes it wait up to 2 s.
- **The worst second** of the token bucket is 299, close to the 300 of the promise. If what's behind it breaks at 150/s, it's the wrong tool. Take the leaky one, or a smaller bucket.
- **The fixed window** is set to 100 per second and lets 199 through in one. 161 of them came within 50 ms, on both sides of the edge.
- **The sliding counter** stays under 100 in this minute, and gives the honest burst the least: 60 of 350. The 40 of the second before still count. But it only **estimates**, as if the last second had been even. The last row shows traffic that fools it: 199.

| Take | When |
|---|---|
| **Token bucket** | the customers are people or programs with busy moments, and the service can take a burst |
| **[Leaky bucket](../leaky-bucket/README.md)** | what's behind it wants an even stream: a printer, a partner's API, a network line |
| **[Fixed window](../fixed-window-counter/README.md)** | the limit is a contract, such as 10,000 a month, and has to be easy to explain |
| **[Sliding window counter](../sliding-window-counter/README.md)** | the limit should hold closely in any second, and two counters per key have to be enough |

**No second may ever go over 100?** Then take the leaky queue, or a token bucket whose size and rate together stay below it, such as 50/s with 50.

**None of them limits how much runs at the same time.** If 100 come in each second and each stays for 10 s, then those of the last 10 seconds are all still there: 100 × 10 = 1,000 at once ([Little's Law](../../../reliability-performance/performance-laws/littles-law/README.md)). For that you need a limit on requests in progress, the second limiter of Stripe in `Real Cases`.

Now the two numbers, their place and their size are known. What's left is what the park never had: two gateways that ask within a tenth of a millisecond, clocks that disagree, and a store that doesn't answer. What happens then?

# Level 3: Under the hood
The same 350 requests, now with the time in milliseconds, the real commands, and everything that can go wrong between two lines of code.

**For engineers, the values that only this level needs**

| Parameter | Value | Origin |
|---|---|---|
| Machine of the measurements | Apple M1 Max, macOS, 8 fast cores and 2 slow ones | the only machine used here |
| Work of the store per command | 5.55 µs, from 180,180 `SET`s a second in Redis's own benchmark. A script does more, so it's a lower bound | [[12]](#r12) |
| Source code | Redis 8.12.2, NGINX 1.31.11, Envoy 1.40.2, Linux 6.18, Go `x/time` 0.16.0 | read at these versions |
| Redis | **not on this machine**. What's said about it comes from its documentation and source. The steps run in the small store of `Build your own` | |

<a id="sm-16"></a>
## `SM-16` Burst of 350 in Slow Motion
<!-- Slow Motion | Second by second | What the bucket holds after each step of the example -->
Nell and her five friends come at two o'clock, and at five past two the jar is empty. Now it's 350 requests and a bucket of 200. The next token, "ten past two", comes after only 10 ms. But the shop is told "in 1 second", because `Retry-After` counts whole seconds, and by then 100 tokens are waiting.

![Slow motion in nine steps: 350 requests reach a bucket of 200. 200 pass, 150 are refused, the bucket fills, 100 and then 50 pass, and after 3.5 seconds it's full again](./figures/burst.svg)
*Figure 13: Four seconds of Nell's bucket. The same steps stand in the table below, printed by slowmotion.py.*

```text
$ python3 slowmotion.py
t in ms   what happens                      pass  refused  tokens  next token in
      0   request 1                            1        0     199           0 ms
      0   requests 2 to 200                  199        0       0          10 ms
      0   requests 201 to 350                  0      150       0          10 ms
     10   nobody asks                          0        0       1           0 ms
    500   nobody asks                          0        0      50           0 ms
  1,000   Retry-After: 1 is over             100       50       0          10 ms
  1,500   the last 50 come back               50        0       0          10 ms
  3,500   nobody asks                          0        0     200           0 ms
```

- **Three rows at 0 ms.** The 350 are served one after the other. With 0.25 ms per question and many at once it takes some milliseconds in reality, and each 10 ms bring one more token. So a real run passes 200 or a few more.
- **10 ms**: there's a token, and nobody knows it. It exists only as a difference of two times.
- **1,000 ms**: the 150 come back together and find 100 tokens. If the header could say "1.5 s" to the last 50, they'd save a refusal.
- **1,500 ms** is the earliest moment for number 350: (350 − 200) / 100 = 1.5 s (**calc**). No behavior of the client can beat it.
- **3,500 ms**: 2 s without a request, and the bucket is full.

<a id="ra-17"></a>
## `RA-17` Check-Then-Act Race
<!-- Races | Pia and Oskar | How two gateways spend the same last token within half a millisecond -->
Pia and Oskar read the same lid before one of them wrote. Here they're two gateways, the lid is a note in the store, and reading and writing are two commands: `GET`, then `SET`.

![Slow motion in eight steps: gateway A reads 1, gateway B reads 1, both let a request pass, both write 0](./figures/race.svg)
*Figure 14: Between A's GET and A's SET the store has a quarter of a millisecond in which anybody may read the old number. Times from slowmotion.py.*

```text
$ python3 slowmotion.py race
t in ms   what happens                               tokens in the store
  0.000   gateway A sends GET                                   1
  0.100   gateway B sends GET                                   1
  0.125   the store does A's GET                                1
  0.225   the store does B's GET                                1
  0.250   A sees 1, says yes and sends SET 0                    1
  0.350   B sees 1, says yes and sends SET 0                    1
  0.375   the store does A's SET                                0
  0.475   the store does B's SET                                0
2 requests passed with 1 token
```

The store did nothing wrong. It answered four commands in the order in which they came. The mistake is that a **decision** lies between two of them, and the decision is made far away.

**How bad is it?** The gap is one way there and back, 0.25 ms. Every request of the same key that's read in this time sees the old number. A shop with one request a second never notices it. A shop that sends 350 at once over eight gateways finds the gap open all the time. So this limiter is loose exactly when it's needed. The same race inside one program is worse, see the last line of the next topic.

The cure is the rule of the booth: read, count and write have to be one thing. In one program a lock does it, in a store a command that nobody can interrupt.

<a id="ra-18"></a>
## `RA-18` Locks, Compare-and-Swap & Sharding
<!-- Races |  | Three ways to make it atomic, with their cost when eight threads want the same bucket -->
Inside one gateway several **threads** work at the same time, on several **cores** of the processor. For them the lid is a place in memory. There are three ways to keep them apart:

- **A lock**: one thread takes the lid off the shelf, the others wait.
- **Compare-and-swap**, in short CAS: read, compute, and then tell the processor "write this, but only if the old value is still there". If it isn't, start again. This needs a bucket in **one** number, the next topic.
- **A lock for each bucket**: threads that work for different customers never meet.

[`contention.c`](contention.c) takes a token as often as it can. The refill is so fast here that every request passes and has to write.

```text
$ python3 bench.py
                                      1 thread             8 threads
one bucket, one lock                  30 ns/op      62 ns/op =  16 M/s
one bucket, compare-and-swap          24 ns/op     334 ns/op =   3 M/s
12,000 buckets, a lock each           26 ns/op      15 ns/op =  69 M/s
no lock, 1,000,000 tokens, 8 threads ask 1,000,000 times each: 7.6 to 8.0 million pass
```

- **Without a rival** all three cost about the same, 30, 24 and 26 ns. Reading the clock is part of that.
- **Eight threads on one bucket** can't go faster than one after the other. Here compare-and-swap was the slowest, 334 ns against 62 with the lock: whoever loses has worked for nothing and reads the clock again. That's this program on this machine, and four earlier runs gave between 103 and 263 ns for it. So take the order and not the number. How a lock hands over to the next thread differs between systems, so measure it on yours.
- **A lock for each of the 12,000 buckets** needs 15 ns per request with eight threads. Different customers don't stand in each other's way.
- **Without a lock** there were 1,000,000 tokens, and 7.6 to 8.0 million requests passed. The lost writes aren't a rare accident. With real rivals they're the normal case.

Why does compare-and-swap vary so much? The first suspect was the two slow cores. `bench.py spread` runs eight threads eleven times, first as they come and then marked as urgent, which asks macOS for the fast cores:

```text
$ python3 bench.py spread
ns per request, 8 threads, one bucket, 11 rounds
                                     quickest   middle  slowest
lock              as they come             63       67       73
compare-and-swap  as they come             72      244      318
lock              marked as urgent         65       70       78
compare-and-swap  marked as urgent        120      224      325
```

Also with that mark the slowest round of compare-and-swap takes far longer than the quickest, while the lock varies much less. So the slow cores aren't the whole reason, and the rest is **not explained** here. The mark is a wish and no guarantee: macOS has no command that ties a thread to a core.

A gateway that handles 1,250 requests a second (10,000 / 8) needs none of these to be fast. It needs one of them to be **right**. More about the instruction: [Compare-and-Swap](../../../low-level-design/synchronization-primitives/compare-and-swap/README.md).

<a id="ra-19"></a>
## `RA-19` Bucket in One Number
<!-- Races |  | How tokens and time become a single point in time that one instruction can swap -->
"2 left at 3:10" says the same as "empty since 2:50". Two tokens are twenty minutes of saved time. If Casimir writes only this one time, he needs no second number.

![A time axis from 8 to 10 seconds. The stretch from 9.7 to now is saved time, worth 30 tokens. The 1.7 seconds before it are spent](./figures/one-number.svg)
*Figure 15: The bucket is the distance between empty_at and now. Refilling needs no step at all, because now moves by itself.*

```text
base = max(empty_at, now - 2 s)           never more than a full bucket saved
new  = base + 10 ms                       the price of one request, in time
if new > now: refuse, wait = new - now
else:         empty_at = new, pass
```

By hand (**calc**): now = 10.000 s, `empty_at` = 9.700 s. Saved are 0.3 s, so 0.3 × 100 = 30 tokens. One request moves it to 9.710 s, and 29 tokens are left.

Envoy keeps its bucket this way: one floating-point number with a time, moved by a compare-and-swap loop. Its source names the `TokenBucket.h` of Facebook's library Folly as the model. [[13]](#r13) The Linux kernel does half of it: it keeps two numbers, but its tokens are nanoseconds. [[1]](#r1) In exercise 3 both forms answer 200,000 random questions, and never differently.

**GCRA**, the generic cell rate algorithm, is the same arithmetic, from the telephone networks of the 1990s. It keeps the time at which the bucket would be **full** again, called TAT, so TAT = `empty_at` + 2 s. A cell (a small packet) that comes at t passes unless TAT > t + L, and then TAT = max(TAT, t) + I. [[25]](#r25) With I = 10 ms and L = 2 s − 10 ms = 1.99 s that's the rule above, with 2 s added on both sides (**calc**).

The standard gives a second form with the same answers and calls it a "continuous-state leaky bucket". That one is a **meter**: it says yes or no, like the token bucket. The [leaky bucket](../leaky-bucket/README.md) of Level 2 is a **queue**: it makes requests wait. So ask which one is meant.

<a id="ti-20"></a>
## `TI-20` Fractional Tokens
<!-- Time | Halves and clocks | How rounding can take all tokens away from the busiest customer -->
At five past two there's half a token in Nell's jar. Suppose Casimir drops halves and writes "0 left at 2:05". Then she asks again at 2:10. Five minutes have passed, half a token, dropped again. If she asks every five minutes, she never rides again.

[`rounding.py`](rounding.py) does this to an empty bucket with 100 tokens a second, for 10 s:

```text
$ python3 rounding.py
asks every    whole tokens    floating point    whole nanoseconds    allowed
      1 ms               0               999                 1000       1000
      5 ms               0              1000                 1000       1000
      9 ms               0               999                  999        999
     12 ms             833               833                  833        833
     19 ms             526               526                  526        526
     25 ms             400               400                  400        400
ten times 0.1 = 0.9999999999999999
```

- **Whole tokens** look harmless, since a token comes every 10 ms. But a program that asks every 9 ms or faster gets **nothing**, for ever. At 12 and 25 ms the numbers happen to be right, because those programs ask less often than tokens come.
- **[Floating point](../../../languages-compilers/data-representation/floating-point/README.md)** loses one request in some rows, not one per second. Ten times 0.1 isn't quite 1, so a request passes a step later, and what's left over isn't lost.
- **Whole nanoseconds** are exact in every row: 10 ms are 10,000,000, and there's nothing to round.

The rule: if you round the tokens down, don't write "now" as the new time, but only the time that you've really turned into tokens. Or don't round. NGINX counts in thousandths of a request, and when not even one millisecond has passed, it leaves the old time in the note. [[11]](#r11)

<a id="ti-21"></a>
## `TI-21` Clock Steps & Time Source
<!-- Time |  | Why a clock that is 5 ms ahead triples the limit, and whose clock should count -->
The two booths have a clock each. If Oskar's is ten minutes fast, he finds a token more on every lid than Pia does, honestly computed.

![A small green circuit board with a silver metal can, a few resistors and two pins](./figures/crystal.jpg)
*Figure 16: An oscillator board taken out of its case, made for 27 MHz. Photo: Mister rf, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:KSS_1-577-597-11_case_opened.jpg). Scaled down.*

Every computer counts its time from a crystal in a part like this one, and no two crystals swing equally fast. 20 millionths too fast or too slow is a common tolerance, and makes 0.00002 × 86,400 = 1.7 s a day (**calc**). So computers ask a time server again and again and correct themselves ([Clock Skew & NTP](../../../distributed-systems/time-order/clock-skew-ntp/README.md)). What stays is well below 1 ms with the time service of a cloud provider, and a few ms with public servers over the internet (**typ**). It grows without a limit on a machine whose time service has stopped, and nobody notices.

**One clock that jumps back.** If it's set back by 5 s, `now - last` is −5 s, and the simple formula takes 500 tokens away. A shop that keeps to its limit is locked out. Step 6 of `Build your own` shows it. Inside one program the cure is a **monotonic clock**, which only ever counts forward: [Monotonic vs Wall Clocks](../../../distributed-systems/time-order/monotonic-vs-wall-clocks/README.md).

**Two clocks that disagree** are worse, because nothing looks broken. [`clock.py`](clock.py) lets two gateways take turns at one bucket in a store, 1,000 requests a second for 10 s, and one clock is ahead:

```text
$ python3 clock.py
one clock ahead by      write my time      keep the newest      ask the store
            0 ms          1199 pass            1199 pass          1199 pass
            1 ms          1200 pass            1200 pass          1199 pass
            2 ms          1700 pass            1200 pass          1199 pass
            5 ms          3200 pass            1200 pass          1199 pass
           20 ms         10000 pass            1200 pass          1199 pass
         5000 ms         10000 pass            1200 pass          1199 pass

the only clock goes 5 s back, 850 honest requests:
write my time: 0 refused   keep the newest: 350 refused   the newest, if at most 50 ms ahead: 0 refused
```

![The passed requests per second climb in a straight line from 100 at 1 ms to 1,000 at 19 ms ahead. With the clock of the store they stay at 100](./figures/skew.svg)
*Figure 17: A clock that is 19 ms ahead switches the limit off. Points simulated by clock.py, the line is the formula below.*

The first column is a script that writes the caller's time into the note, also when it's **older** than the one that stands there. By hand, for 5 ms (**calc**): the slow gateway writes 100 ms, and 1 ms later the fast one says 106. That's 6 ms more. Then the slow one says 102, less than 106, which counts as 0, but the note goes back to 102. So each pair of requests takes 2 ms and brings 6 ms of tokens: 100 × 6 / 2 = **300/s** instead of 100.

- **Ask the store**: only one clock counts. Redis has the command `TIME` for it, which gives seconds and microseconds. [[14]](#r14) The booth's shelf has its own clock on the wall. This is the cure to take.
- **Keep the newest**: never write an older time. Then a fast clock can win its lead only once, at most one full bucket.

**And if the store's own clock goes back?** That happens when a replacement with another clock takes over (a failover). "Keep the newest" then locks honest customers out: no token comes until the new clock has caught up with the note. The last line of the output shows it, 350 of 850 honest requests refused after a step of 5 s. So give the rule a limit: a note that's up to 50 ms ahead of the clock stays, and one that's further ahead is set to now.

By hand (**calc**), after a step of 5 s: the note says 10.0 s and the clock 5.0 s. That's more than 50 ms, so the note becomes 5.0 s with its tokens unchanged, and refilling goes on. After a step of 30 ms the note stays, and for 30 ms no token comes: at most 3 are missing, and never more than 5. If the clock jumps **forward** by 5 s, every bucket is full, once: up to 200 tokens too many per key.

This works with **one** clock. With the clocks of many callers it opens the hole again as soon as two of them differ by more than 50 ms: the last column of the first table would then be 10,000 and not 1,199.

<a id="st-22"></a>
## `ST-22` Redis Lua Script
<!-- Shared Store | One shelf | Stripe's published script line by line, four things to change, and the bytes -->
How do you tell a store "take the lid, read, count, write, put it back"? In Redis you send it a small program in the language Lua. Redis runs a script whole: while it runs, no other command does. [[15]](#r15)

Stripe published the one behind its article about limiters, "based on the code we actually use in production". [[9]](#r9)[[16]](#r16)

```lua
local tokens_key = KEYS[1]                                        -- the note is two entries: tokens ...
local timestamp_key = KEYS[2]                                     -- ... and time
local rate = tonumber(ARGV[1])                                    -- 100
local capacity = tonumber(ARGV[2])                                -- 200
local now = tonumber(ARGV[3])                                     -- the clock of the gateway, in whole seconds
local requested = tonumber(ARGV[4])                               -- 1
local fill_time = capacity/rate                                   -- 2
local ttl = math.floor(fill_time*2)                               -- forget the note after 4 seconds
local last_tokens = tonumber(redis.call("get", tokens_key))
if last_tokens == nil then
  last_tokens = capacity                                          -- no note means full
end
local last_refreshed = tonumber(redis.call("get", timestamp_key))
if last_refreshed == nil then
  last_refreshed = 0
end
local delta = math.max(0, now-last_refreshed)                     -- never negative
local filled_tokens = math.min(capacity, last_tokens+(delta*rate))
local allowed = filled_tokens >= requested
local new_tokens = filled_tokens
if allowed then
  new_tokens = filled_tokens - requested
end
redis.call("setex", tokens_key, ttl, new_tokens)
redis.call("setex", timestamp_key, ttl, now)
return { allowed, new_tokens }
```

The comments are from this page. It's a good script: lazy refill, a limit on the size, and notes that delete themselves. [`stripe.py`](stripe.py) is a copy of it in Python, with a dictionary instead of Redis, and shows where it needs care:

```text
$ python3 stripe.py
350 at once:                           200 pass
400 at 0.999 s and 400 at 1.000 s:     200 and 100 pass, 1 ms apart
limit 100/s with a burst of 40:        an error, because SETEX refuses 0 seconds
```

| What to change | Why |
|---|---|
| **Milliseconds or finer** instead of whole seconds | tokens come in portions of 100. Within 1 ms around a full second 300 requests pass, not 200 |
| **`redis.call("time")`** instead of `ARGV[3]` | the clocks of the gateways, see `Clock Steps & Time Source` |
| **At least 1 s for `ttl`** | with a burst of less than half a second `math.floor` gives 0, and Redis refuses that expiry time with an error. [[24]](#r24) The calling code catches errors and lets everybody pass, so the limit is silently off |
| **One entry with two fields** instead of two entries | two entries can lie on different nodes of a cluster, and then the script fails. Or put the same `{shop_77}` in both names |

The changed lines, after `last_refreshed` is read:

```lua
local t = redis.call("time")
local now = tonumber(t[1]) + tonumber(t[2]) / 1000000             -- one clock, with microseconds
if last_refreshed > now + 0.05 then last_refreshed = now end      -- note from a store whose clock was ahead
now = math.max(now, last_refreshed)
local ttl = math.max(1, math.ceil(fill_time * 2))                 -- never 0
```

Three things from the documentation:

- **`TIME` before a write needs Redis 5 or newer.** Since then a copy of the store gets the finished writes and not the script, so it doesn't matter that its own clock says something else. [[15]](#r15)
- **The answer is cut to whole numbers.** Redis turns a Lua number into an integer, so 99.7 tokens arrive as 99. [[26]](#r26) In the note the fraction stays, because `setex` gets it as text. A gateway that needs the exact rest returns `tostring(new_tokens)`.
- **`allowed` arrives as 1 or as nothing.** Lua's `true` becomes the number 1, `false` an empty answer. [[26]](#r26)

These lines **weren't run**, since there's no Redis on this machine. Their rule for the time ran in [`clock.py`](clock.py). The store of step 4 has the fine time, its own clock and one entry per key, but it never forgets a note.

**What goes over the wire.** The gateway doesn't send the script each time. It sends its fingerprint, 40 characters, and Redis looks up the rest. A command is a list of texts, and before each text stands its length. [[17]](#r17)

```text
$ python3 stripe.py bytes
*9\r\n
$7\r\n
EVALSHA\r\n
$40\r\n
e0b1c2d3e0b1c2d3e0b1c2d3e0b1c2d3e0b1c2d3\r\n
$1\r\n
2\r\n
$35\r\n
request_rate_limiter.shop_77.tokens\r\n
$38\r\n
request_rate_limiter.shop_77.timestamp\r\n
$3\r\n
100\r\n
$3\r\n
200\r\n
$10\r\n
1782000000\r\n
$1\r\n
1\r\n
200 bytes
```

The fingerprint and the time are made up for the example, the lengths are real. `*9` announces nine parts, `$7` a text of 7 bytes, and `\r\n` ends each line. The `2` after the fingerprint says that two of the texts are names of entries.

So one question is 200 bytes, or 2 MB/s for 10,000 a second (**calc**). If Redis was restarted, it doesn't know the fingerprint any more and answers `NOSCRIPT`. Then the gateway has to send the whole script once. A gateway that treats this as "store is down" lets everybody pass until somebody notices.

<a id="st-23"></a>
## `ST-23` Store Round Trips & Hot Keys
<!-- Shared Store |  | What 0.25 ms per request costs, and how one refused customer fills the store -->
Somebody walks across the park for each child. How many walkers does that need?

- **Each request** gets 0.25 ms slower. That's a quarter of the time that reading an order takes (1 ms), and 2.5 % of a search (10 ms).
- **On the way at any moment** are 10,000 × 0.00025 = **2.5** questions (**calc**).
- **The store** is busy for 10,000 × 5.55 µs = 55.5 ms in each second, **5.6 %** of its one thread (**calc**). That's a lower bound, because a script does more than a `SET`.
- **Against a bucket in memory** it's a different world: 30 ns there, 250,000 ns here.

So at 10,000 a second the store isn't the problem. Three other things are. It's one more part that can fail. A second region is 80 ms away, and 80 ms per request is no longer small. And one single customer can fill the store.

**One customer can fill the store.** A child who asks "now?" every second gets no ride, but Casimir does nothing else any more. **A refusal costs the store as much as a yes.**

A shop with a broken program sends 100,000 requests a second. All its questions go to the same entry, so to the same node of the store: 100,000 × 5.55 µs = **56 %** of its thread, at least (**calc**), for one customer whose requests are nearly all refused. More nodes don't help, since one entry lies on one node. See [Hot Keys](../../../system-design/cache-operations/hot-keys/README.md).

What helps is that a gateway remembers a "no". The store said when the next token comes, and before that moment every answer is no. Then each gateway asks at most twice per 10 ms, once for the token and once for the next no: 8 × 200 = **1,600 a second** instead of 100,000, less than 1 % of the thread (**calc**).

<a id="st-24"></a>
## `ST-24` Token Leasing
<!-- Shared Store |  | How a gateway takes 20 tokens at once, and how far the limit slips -->
The second booth sends somebody for 20 tokens in advance and puts them into its own drawer. Then it serves 20 children without a walk.

```mermaid
sequenceDiagram
    participant N as Nell's shop
    participant G as Gateway 1<br/>(drawer: 0)
    participant S as Limit store<br/>(200 tokens)
    N->>G: request 1
    G->>S: TAKE shop_77 20
    S->>G: yes (180 left)
    G->>N: passes, 19 in the drawer
    N->>G: requests 2 to 20
    G->>N: pass, no question to the store
    N->>G: request 21
    G->>S: TAKE shop_77 20
    S->>G: yes (160 left)
    Note over N,S: requests 22 to 200:<br/>8 more leases, 0 left
    N->>G: request 201
    G->>S: TAKE shop_77 20
    S->>G: no, next 20 in 200 ms
    G->>N: 429, and the next 200 ms no question
```
*Figure 18: One question for 20 requests. A "no" is remembered too, and that saves the most when a shop runs wild.*

**What it saves.** In step 5 of `Build your own` the 350 requests need 18 trips instead of 350. In the long run ([`gateways.py`](gateways.py), 1,000 requests a second for 10 s):

```text
$ python3 gateways.py
...
lease   trips in 10 s   tokens that can lie in 8 gateways
    1            9023                                   0
    5            1807                                  32
   20             457                                 152
   50             183                                 392
```

By hand for 20 (**calc**): 20 tokens come back every 200 ms, so five times a second. In each round one gateway gets them, and each of the eight hears one "no". 5 × 8 × 10 s = 400 times no, plus (200 + 1,000) / 20 = 60 leases, about 460. Larger portions save more trips.

**What it costs.** Tokens that lie in drawers aren't in the store, and the store fills up again behind them. If each gateway has 19 left and the bucket is full again, 8 × 19 = 152 more can pass at once: **352 instead of 200**. Over a long time not one token too many is spent, since every token came from the store.

It also fails the other way: gateway 3 refuses, while 19 tokens lie in the drawer of gateway 5. So choose the portion from the **smallest** customer. For a bucket of 200, 20 is fine. For one of 10, take 1. Give the tokens in a drawer an end, for example 1 s, or a drawer keeps yesterday's tokens.

**Who does it.** In Amazon's DynamoDB each router has its own bucket and gets new tokens from a central service every few seconds. The service computes its state from what the routers ask, so its servers can be stopped and started without harm. [[18]](#r18)

<a id="st-25"></a>
## `ST-25` Store Outage
<!-- Shared Store |  | Allow, refuse or fall back, what each costs, and who decides it -->
One morning the shelf is gone. Does Casimir let every child ride, or none? Neither answer is right for every booth, and the program needs one before it happens.

| When the store doesn't answer | What it costs | Right for |
|---|---|---|
| **Pass all** (fail open) | no limit until it's back. On a normal day nobody notices, 10,000/s with room for 20,000 | most APIs. The limiter must not be the reason for an outage |
| **Refuse all** (fail closed) | 10,000 refused requests a second: the outage of the store becomes yours | logins and codes that somebody could guess, calls that cost money |
| **Own buckets** in each gateway | rougher limits, the first two rows of Figure 10 | everything, if you build it before you need it |

Stripe advises to catch every error and pass. [[9]](#r9) Envoy does the same unless you set `failure_mode_deny`. [[8]](#r8)

**The slow store is worse than the dead one.** If only the program has stopped, its machine refuses the connection at once. A slow store makes every request wait for its time limit, and so does a machine that's gone, because nothing answers. With 20 ms and 10,000 requests a second, 10,000 × 0.02 = **200** requests hang in the gateways instead of 2.5 (**calc**). With 1 s it's 10,000, more than most gateways can hold. So choose a time limit close to the normal time, and stop asking after a few failures ([Circuit Breaker](../../../reliability-performance/resilience-patterns/circuit-breaker/README.md)).

**And when it comes back empty**, all notes are gone, and no note means full. That sounds worse than it is. A bucket is full after 2 s anyway, so the lost notes give back only what was spent in the last 2 s: at 10,000 requests a second at most 20,000 extra, once (**calc**). With a bucket that needs a day to fill, such as 1,000 a day, a restart gives everybody a new day. Such counts belong into a database.

**The limiter's own mistakes** need the same answer. Three rules, and the second case below shows why:

- An error inside the check is caught and treated like a missing store: the request passes.
- A new check, **and also a new rule or limit**, reaches one region first, behind a switch.
- Programs that restart wait a random time before they read their rules, or they overload the place where the rules lie.

<a id="st-26"></a>
## `ST-26` Bucket Memory & Eviction
<!-- Shared Store |  | 1.5 MB for 12,000 keys, 12.8 GB for 100 million, and when a note may go -->
Two numbers are 16 bytes, but a note needs a name and a place in an index too. NGINX says that one note takes 128 bytes on a 64-bit machine. [[10]](#r10)

- 12,000 keys × 128 bytes = **1.5 MB** (**calc**). Nobody thinks about it.
- 100 million addresses × 128 bytes = **12.8 GB** (**calc**). An attacker with an IPv6 network can make as many as they like.

**When may a note go?** When the bucket is full, because no note means full. That's after size / rate = 2 s without a request. So the store needs only the keys of the last 2 s, and at 10,000 requests a second that's at most 20,000 (**calc**), however many customers there are. The script above keeps them for twice that time.

**Forgetting too early is a hole.** If a note disappears after 1 s, a client empties its bucket, waits 1 s, and gets a full one: 200/s instead of 100. Exercise 4 measures it. The same happens when a full memory pushes out the oldest notes: NGINX removes the one that wasn't used for the longest time. [[10]](#r10) A flood of new addresses can push out the note of the attacker.

<a id="im-27"></a>
## `IM-27` Limiters in Real Code
<!-- Implementations | Five programs | The same two questions put to five real programs -->
What does the lid say exactly, and what happens when the clock goes back? Five programs that are used every day give five answers:

| Program | What it stores | Which clock | The clock goes back |
|---|---|---|---|
| Linux `tbf`, 6.18 [[1]](#r1) | saved nanoseconds and a time, whole numbers | since the start of the machine | can't happen |
| Go `x/time/rate`, 0.16.0 [[19]](#r19) | tokens as floating point and a time, behind a lock | the caller gives the time | counts as 0. If the request passes, the older time is written |
| Envoy, 1.40.2 [[13]](#r13) | one floating-point number, a time | monotonic | can't happen |
| NGINX, 1.31.11 [[11]](#r11) | the **excess** in thousandths of a request and a time in ms | its own counter in ms | up to 60 s back: 0 ms, and the note keeps its time. More than that: 1 ms, and the new time is written |
| Stripe's script [[16]](#r16) | tokens and a time in whole seconds | the caller's | counts as 0, and the older time is written |

The last one shares its notes between machines, so only there the last column matters every day. In the others all threads read the same clock. Go's rule is the same as Stripe's, and in Go it's harmless for this reason.

<a id="im-28"></a>
## `IM-28` Client-Side Throttling
<!-- Implementations |  | How a client uses the same bucket to never see a 429 -->
Nell could also look at her own watch. If she knows the rule, she comes at ten past two and never hears a "no".

A client library does it with a bucket of its own, a little smaller than the server's, and it **waits** where the server would refuse. With 100/s and 200 the 350 requests go out as 200 at once and 150 spread over the next 1.5 s. The last one is through at the same moment as in Figure 13, without 200 refusals (150 and then 50).

- It works only for **one** process. Ten workers of the same shop with a bucket each send ten times as much.
- Take 90 instead of 100 per second. The clocks and the ways differ a little, and the server's answer is the one that counts.
- A bucket for **retries** is a cousin with another purpose: there a token comes with each success and not with time, so that repeating stops when nothing works any more. See [Retries with Backoff & Jitter](../../../reliability-performance/resilience-patterns/retries-with-backoff-jitter/README.md).

<a id="im-29"></a>
## `IM-29` Traffic Shaping in Linux
<!-- Implementations |  | The same bucket for bytes, and why it can be too small to work -->
A network line has a carousel too: it carries a fixed number of bytes a second. Linux can slow a line down with a token bucket in which a token is a byte:

```bash
tc qdisc add dev eth0 root tbf rate 10mbit burst 10kb latency 50ms     # not run here: needs Linux and root
```

At most 10 Mbit a second on average, 10 kB at once, and a packet that would wait longer than 50 ms is dropped. That's the difference to the gateway: `tbf` **holds packets back** instead of refusing them. Try it on a test machine. On a remote one a wrong value slows down your own connection.

The bucket can be **too small**. Older kernels looked only at fixed moments, for example 100 times a second. 10 Mbit/s are 12,500 bytes per look (**calc**), and what didn't fit into the bucket was lost. The manual still gives this rule, rate / looks per second. [[20]](#r20) Linux 6.18 sets a timer in nanoseconds instead. [[1]](#r1) What's left of the rule: the bucket has to hold the largest packet, or that packet never passes.

An API has a trap of the same kind: with 100/s and a size of 1, a client whose requests arrive 9 and 11 ms apart instead of 10 is refused, although it keeps its average.

<a id="rc-30"></a>
## `RC-30` Stripe's Four Limiters
<!-- Real Cases | What it looks like outside | How often each of four limiters said no in one month -->
**What people saw.** Stripe, a payment company, described in 2017 which limiters its API uses and how often each one refused something in that month. [[9]](#r9) A customer sees little of it: status 429, or 503.

**What works inside.** Four of them, one behind the other:

| Limiter | What it asks | Refused in that month |
|---|---|---|
| Request rate | did this customer send more than N per second? A token bucket | **millions**, above all from test scripts gone wild |
| Concurrent requests | does this customer have more than, say, 20 running at once? | 12,000 |
| Fleet usage | is there still a reserved part free for critical calls, such as creating a charge? | "a very small fraction" |
| Worker utilization | is this server too full? Then drop test traffic first, then `GET`s, then `POST`s | 100 |

**The decision behind it.** The first two are about **one** customer, the last two about the state of the **whole** service. The article calls the last two load shedders. The first works every day, the last one only in serious incidents. Before the second limiter, expensive endpoints were regularly overloaded by customers who asked too much at once, and a limit per second hadn't stopped that.

**What they advise**: pass if the limiter itself fails, have a switch for each one, watch before you refuse. The comment in the code gives a number for the first: calls to Redis fail in 0.01 % of the cases. [[16]](#r16)

At the carousel: a jar for each child, a rule for how many may sit on horses at once, horses that stay free for paying guests, and a rope across the entrance for the worst day.

<a id="rc-31"></a>
## `RC-31` Google Cloud, June 2025
<!-- Real Cases |  | How the program that checks every quota took the APIs down with it -->
**What people saw.** On June 12, 2025, requests to the APIs of Google Cloud, Google Workspace and Google Security Operations failed with 503, all over the world. [[21]](#r21)

**What happened inside.** Each API request at Google first goes through a program called Service Control. It checks whether the request is allowed, also against quotas. It runs in every region and reads its rules from a database in that region. The rules are copied around the world within seconds.

| Time (US Pacific) | What happened |
|---|---|
| May 29 | a new kind of quota check arrives in all regions, step by step. The new code never ran during that, since no rule used it |
| June 12, about 10:45 | a rule with empty fields is written, and is everywhere within seconds. The new code reads it, meets a null pointer and crashes, again and again, in every region |
| within 2 minutes | engineers are at work |
| within 10 minutes | the cause is known. The new code has an off switch, and they prepare to use it |
| about 25 minutes | the switch is ready to be rolled out |
| within 40 minutes | it's rolled out, and smaller regions recover |
| up to 2 h 40 min | in `us-central1` all the restarting programs read the same table at once and overload the database. Google slows down the restarts and sends traffic to other databases |

**The cause** in the report's words: the code had no "appropriate error handling" and wasn't behind a [feature flag](../../../devops-platform/release-strategies/feature-flags/README.md). And the restarting programs didn't wait random times ("randomized exponential backoff"). The report's end times differ: the first summary says 13:49, the status page counts until 18:18, because some products took longer.

**What Google announced**: Service Control will be split up so that a check that fails lets requests **pass**, copies around the world will go step by step, and changes to important programs will start switched off.

At the carousel: a sheet with the new rules had an empty line, and Casimir fainted when he read it. In every park of the city, in the same minute. Nobody could ride, although all the horses were there. Nobody had tried the sheet in one park first, and he had no rule for a sheet that he can't read. Those are the three rules at the end of `Store Outage`.

<a id="rc-32"></a>
## `RC-32` Google Login, December 2020
<!-- Real Cases |  | How a limit that was computed automatically fell far below what was needed -->
**What people saw.** On December 14, 2020, Google services that need a login were unavailable for 47 minutes, says the first report. A correction of December 22 says it more exactly: all of them were affected, but not all equally. [[22]](#r22)

**What happened inside.** The service that stores the accounts gets its limits from an automatic system. In October it was moved to a new one, but parts of the old one stayed and reported its usage as **0**. A grace period held the result back. When it ended, the system lowered the limit to match. The account database could no longer write, its data became outdated, and the service refuses to answer with outdated data.

**The decision that made it possible.** There were checks against such a change, and the report lists why each stayed silent. One of them was to stop limits **below the usage**. The usage was reported as 0, so nothing was below it.

**What was done.** The cause and a possible cure were found at 04:08. At 04:22 enforcement was switched off in one data center, at 04:27 in all, and by 04:33 errors were back to normal.

The report doesn't say what this quota counts, so it need not be a token bucket. The lesson holds for any limit that a program computes from usage: **zero is more likely a broken meter than a customer who needs nothing.** At the carousel: somebody counted Nell's rides at the wrong gate, saw none, and took her jar away.

<a id="rc-33"></a>
## `RC-33` Burst Credits of a Cloud Disk
<!-- Real Cases |  | Why a job on a small disk takes five hours instead of one -->
**What people see.** A database on a small Amazon disk of the type `gp2` is fast on every test. Then a nightly job starts, runs well for half an hour, and suddenly gets ten times slower. Nothing is broken, and no error appears.

**What happens inside.** The disk has a token bucket, and Amazon documents its numbers. [[23]](#r23) A token is one operation, called an I/O credit:

- **Rate**: 3 credits a second for each GiB, at least 100. A disk of 100 GiB gets 300.
- **Size**: 5.4 million credits. A new disk starts full.
- **Fastest**: 3,000 operations a second, as long as there are credits.

[`disk.py`](disk.py) gives such disks a job that needs 3,000 operations a second for an hour, so 10.8 million:

```text
$ python3 disk.py
size GiB   always   3,000/s lasts   the hour of work takes   empty bucket is full after
     100    300/s         2,000 s               5.00 h                    5.0 h
     250    750/s         2,400 s               2.00 h                    2.0 h
     500   1500/s         3,600 s               1.00 h                    1.0 h
    1000   3000/s        for ever               1.00 h                    0.5 h
100 GiB: the cliff comes at 2000 s, then 4,800,000 operations are left at 300/s = 16,000 s
```

By hand for 100 GiB (**calc**): the bucket loses 3,000 − 300 = 2,700 a second, so it lasts 5,400,000 / 2,700 = **2,000 s**. Until then 6 million are done. The other 4.8 million run at 300 a second and take 16,000 s. Together 18,000 s, **5 hours**. Amazon's table has the same 2,000 s for this size, and 18,000 s for filling an empty bucket. The guide of today gives the same numbers. [[27]](#r27)

![Operations per second over time. The 100 GiB disk runs at 3,000 for 2,000 seconds and then at 300 until 18,000 seconds. The 500 GiB disk runs at 3,000 and is done after 3,600](./figures/disk.svg)
*Figure 19: The cliff. For the first 2,000 s both disks are equally fast, and their lines lie on each other. A test of ten minutes on the small disk shows nothing of it. Computed by disk.py.*

**The value that decides** is the size of the disk. 500 GiB get 1,500 a second and finish in one hour, although the job fills only a part of them. **What changes it**: a larger disk, or the newer type `gp3`, whose basic 3,000 operations a second don't depend on the size or on credits. And an alarm on `BurstBalance`, which shows how full the bucket is.

At the carousel: a jar with room for 5.4 million tokens. Nell rides for half an hour as if there were no rule, and only then learns the pace. The larger the jar, the later the surprise.

# Build your own
Six small programs in Python. Each one adds a single idea to the one before. Save each one under the name in its first line's command (`step1.py`, `step2.py` and so on), all in one folder, because the later ones use the earlier ones.

<a id="by-34"></a>
## `BY-34` Jar in Memory
<!-- Build Your Own | From a jar to eight gateways | Step 1: the whole algorithm in three lines, first in minutes, then in seconds -->
The class doesn't ask for the time. You tell it. That makes it easy to test, and a Saturday at the carousel takes no time at all.

```python
# Step 1: a jar is two numbers. Run: python3 step1.py        (the carousel, in minutes)
#                                or: python3 step1.py shop   (the web shop, in seconds)
import sys

class Bucket:
    def __init__(self, rate, size, now):
        self.rate, self.size = rate, size        # tokens per unit of time, and the most that fit
        self.tokens, self.last = size, now       # the note on the lid: "6 left at 2:00"

    def take(self, n, now):
        self.tokens = min(self.size, self.tokens + (now - self.last) * self.rate)
        self.last = now
        if self.tokens < n:
            return False
        self.tokens -= n
        return True

if __name__ == "__main__":
    if sys.argv[1:] == ["shop"]:
        jar = Bucket(rate=100, size=200, now=0)
        for now, ask in (0, 350), (1, 150), (1.5, 50), (3.5, 0):
            passed = sum(jar.take(1, now) for _ in range(ask))
            jar.take(0, now)
            print(f"t = {now:3} s  {ask:3} requests: {passed:3} pass, {ask - passed:3} refused, {jar.tokens:3.0f} tokens left")
    else:
        jar = Bucket(rate=1 / 10, size=6, now=0)       # minute 0 is two o'clock
        for minute, what, n in (0, "Nell and five friends", 6), (5, "Nell again", 1), (70, "four riders", 4), \
                               (100, "the swing boat", 3):
            ok = jar.take(n, minute)
            print(f"{2 + minute // 60}:{minute % 60:02}  {what:21} {n} tokens: {'yes' if ok else 'no ':3}  on the lid: {jar.tokens:g} left")
```

First Nell's Saturday, the same numbers as in Figure 3:

```text
$ python3 step1.py
2:00  Nell and five friends 6 tokens: yes  on the lid: 0 left
2:05  Nell again            1 tokens: no   on the lid: 0.5 left
3:10  four riders           4 tokens: yes  on the lid: 2 left
3:40  the swing boat        3 tokens: yes  on the lid: 2 left
```

At 2:05 it says "0.5 left". That's the half token that Casimir doesn't see. Now the shop, with the numbers of Figure 9:

```text
$ python3 step1.py shop
t =   0 s  350 requests: 200 pass, 150 refused,   0 tokens left
t =   1 s  150 requests: 100 pass,  50 refused,   0 tokens left
t = 1.5 s   50 requests:  50 pass,   0 refused,   0 tokens left
t = 3.5 s    0 requests:   0 pass,   0 refused, 200 tokens left
```

<a id="by-35"></a>
## `BY-35` Eight Threads & a Lock
<!-- Build Your Own |  | Steps 2 and 3: eight helpers spend one token, then a lock ends it -->
Step 2 pulls `take` apart into reading and writing and puts a pause between them. In the pause, all eight helpers wait for each other, so that the accident happens every time and not only on a bad day.

```python
# Step 2: break it. Eight helpers read the same lid before one of them writes. Run: python3 step2.py
import threading
from step1 import Bucket

class SlowBucket(Bucket):
    pause = staticmethod(lambda: None)           # what happens between reading and writing

    def take(self, n, now):
        tokens = min(self.size, self.tokens + (now - self.last) * self.rate)     # read
        self.pause()
        if tokens < n:
            return False
        self.tokens, self.last = tokens - n, now                                 # write
        return True

def crowd(bucket, helpers, requests_each):
    """All helpers at once, and the clock stands still. Returns how many requests passed."""
    passed = []
    def work():
        for _ in range(requests_each):
            passed.append(bucket.take(1, 0))
    threads = [threading.Thread(target=work, daemon=True) for _ in range(helpers)]
    for t in threads: t.start()
    for t in threads: t.join(30)
    return sum(passed)

if __name__ == "__main__":
    jar = SlowBucket(rate=100, size=200, now=0)
    jar.tokens = 1                                                               # "1 left"
    jar.pause = threading.Barrier(8, timeout=10).wait                            # wait until all eight have read
    print(f"1 token, 8 helpers: {crowd(jar, 8, 1)} requests pass, and the lid says {jar.tokens} left")
```

```text
$ python3 step2.py
1 token, 8 helpers: 8 requests pass, and the lid says 0 left
```

Eight rides for one token, and the lid says 0 as if everything were right. That's why nobody finds this mistake by looking at the note.

Step 3 changes one thing: `with self.lock` around the whole of it.

```python
# Step 3: one at a time. Run: python3 step3.py
import threading, time
from step2 import SlowBucket, crowd

class LockedBucket(SlowBucket):
    def __init__(self, *args, **kw):
        super().__init__(*args, **kw)
        self.lock = threading.Lock()

    def take(self, n, now):
        with self.lock:                          # read, compute and write belong to one helper
            return super().take(n, now)

if __name__ == "__main__":
    jar = LockedBucket(rate=100, size=200, now=0)
    jar.tokens = 1
    jar.pause = lambda: time.sleep(0.01)         # 10 ms in which the others could come in
    print(f"1 token, 8 helpers: {crowd(jar, 8, 1)} request passes, and the lid says {jar.tokens} left")
    jar = LockedBucket(rate=100, size=200, now=0)
    passed = crowd(jar, 8, 50)
    print(f"200 tokens, 8 helpers with 50 requests each: {passed} of 400 pass")
    assert passed == 200
```

```text
$ python3 step3.py
1 token, 8 helpers: 1 request passes, and the lid says 0 left
200 tokens, 8 helpers with 50 requests each: 200 of 400 pass
```

The pause is still there, 10 ms long, and it does no harm any more.

<a id="by-36"></a>
## `BY-36` Shared Store
<!-- Build Your Own |  | Step 4: one store over a real connection, and what GET and SET do to it -->
Now the shelf stands on its own. The store is a server that understands three commands, one per line. It has its own clock, and it handles one command at a time, like Redis. The gateways here are threads of one program, but they share nothing with each other except their connection to the store.

```python
# Step 4: one store for eight gateways, over a real socket. Run: python3 step4.py        (TAKE, one command)
#                                                            or: python3 step4.py split  (GET, then SET)
import socket, socketserver, sys, threading, time

class Store(socketserver.ThreadingTCPServer):
    daemon_threads, allow_reuse_address = True, True

    def __init__(self, rate, size, clock=time.monotonic):
        self.rate, self.size, self.clock = rate, size, clock
        self.notes, self.trips, self.one_at_a_time = {}, 0, threading.Lock()
        super().__init__(("127.0.0.1", 0), Handler)                    # port 0: any free one
        threading.Thread(target=self.serve_forever, daemon=True).start()

    def command(self, words):
        now = self.clock()                                             # the store's own clock
        tokens, last = self.notes.get(words[1], (self.size, now))
        tokens = min(self.size, tokens + (now - last) * self.rate)
        if words[0] == "GET":
            return f"{tokens}"
        if words[0] == "SET":
            self.notes[words[1]] = (float(words[2]), now)
            return "OK"
        n = int(words[2])                                              # TAKE key n
        ok = tokens >= n
        self.notes[words[1]] = (tokens - n if ok else tokens, now)
        return f"{int(ok)} {0 if ok else (n - tokens) / self.rate}"    # and how long to wait

class Handler(socketserver.StreamRequestHandler):
    def handle(self):
        for line in self.rfile:
            with self.server.one_at_a_time:                            # like Redis: one command, whole
                self.server.trips += 1
                answer = self.server.command(line.decode().split())
            self.wfile.write((answer + "\n").encode())

class Gateway:
    def __init__(self, store, pause=lambda: None):
        self.line = socket.create_connection(store.server_address, timeout=10).makefile("rw")
        self.pause = pause

    def ask(self, *words):
        print(*words, file=self.line, flush=True)
        return self.line.readline().split()

    def take(self, key, n=1):
        return self.ask("TAKE", key, n)[0] == "1"

    def take_split(self, key, n=1):
        tokens = float(self.ask("GET", key)[0])
        self.pause()                                                   # another gateway is as fast
        if tokens < n:
            return False
        self.ask("SET", key, tokens - n)
        return True

def at_once(jobs):
    """Runs all jobs at the same time and adds up what they return."""
    results = []
    threads = [threading.Thread(target=lambda j=j: results.append(j()), daemon=True) for j in jobs]
    for t in threads: t.start()
    for t in threads: t.join(30)
    return sum(results)

if __name__ == "__main__":
    store = Store(rate=100, size=200, clock=lambda: 0)                 # the clock stands still
    if sys.argv[1:] == ["split"]:
        store.notes["nell"] = (1, 0)
        meet = threading.Barrier(2, timeout=10).wait
        booths = [Gateway(store, meet) for _ in range(2)]
        passed = at_once([lambda g=g: g.take_split("nell") for g in booths])
        print(f"1 token, 2 gateways, GET then SET: {passed} requests pass")
    else:
        gateways = [Gateway(store) for _ in range(8)]
        shares = [44] * 6 + [43] * 2                                   # 350 requests, dealt out in turn
        passed = at_once([lambda g=g, k=k: sum(g.take("nell") for _ in range(k)) for g, k in zip(gateways, shares)])
        print(f"350 requests over 8 gateways: {passed} pass, {store.trips} trips to the store")
        assert passed == 200
```

```text
$ python3 step4.py
350 requests over 8 gateways: 200 pass, 350 trips to the store
```

350 requests over eight gateways, and exactly 200 pass. Each one cost a trip. Now the same store with `GET` and `SET` instead of `TAKE`, the race of Figure 14:

```text
$ python3 step4.py split
1 token, 2 gateways, GET then SET: 2 requests pass
```

<a id="by-37"></a>
## `BY-37` Leases
<!-- Build Your Own |  | Step 5: 18 trips instead of 350, and the price of it -->
The gateway gets a pocket for each customer, takes 20 tokens at a time, and remembers a "no".

```python
# Step 5: take 20 at a time. Run: python3 step5.py        (the burst of 350)
#                            or: python3 step5.py late   (a pause, then a second burst)
import sys
from step4 import Gateway, Store

class LeasingGateway(Gateway):
    def __init__(self, store, clock, portion=20):
        super().__init__(store)
        self.clock, self.portion = clock, portion
        self.pocket, self.empty_until = {}, {}                         # both per customer

    def take(self, key, n=1):
        if self.pocket.get(key, 0) < n:
            if self.clock() < self.empty_until.get(key, 0):
                return False                                           # known to be empty: no trip
            ok, wait = self.ask("TAKE", key, self.portion)
            if ok != "1":
                self.empty_until[key] = self.clock() + float(wait)
                return False
            self.pocket[key] = self.pocket.get(key, 0) + self.portion
        self.pocket[key] -= n
        return True

if __name__ == "__main__":
    now = 0
    clock = lambda: now
    store = Store(rate=100, size=200, clock=clock)
    gateways = [LeasingGateway(store, clock) for _ in range(8)]
    def burst(count):
        before = store.trips
        passed = sum(gateways[i % 8].take("nell") for i in range(count))
        kept = sum(g.pocket.get("nell", 0) for g in gateways)
        print(f"t = {now:2} s  {count} requests: {passed} pass, {store.trips - before} trips, {kept} tokens still in the gateways")
        return passed
    if sys.argv[1:] == ["late"]:
        burst(8)                                                       # one request at each gateway
        now = 10
        assert burst(500) == 200 + 8 * 19
    else:
        assert burst(350) == 200
```

```text
$ python3 step5.py
t =  0 s  350 requests: 200 pass, 18 trips, 0 tokens still in the gateways
```

By hand (**calc**): 200 tokens are 10 leases. Then each of the 8 gateways hears "no" once. 10 + 8 = 18. Now the price, with a pause of 10 s in the middle:

```text
$ python3 step5.py late
t =  0 s  8 requests: 8 pass, 8 trips, 152 tokens still in the gateways
t = 10 s  500 requests: 352 pass, 18 trips, 0 tokens still in the gateways
```

352 at once, although the bucket holds 200. The 152 were in the pockets.

<a id="by-38"></a>
## `BY-38` Break the Clock
<!-- Build Your Own |  | Step 6: a clock that jumps back locks an honest customer out -->
An honest shop sends 50 requests every half second, exactly its rate. After one second somebody sets the clock back by 5 s.

```python
# Step 6: break the clock. Run: python3 step6.py          (after 1 s somebody sets it back by 5 s)
#                          or: python3 step6.py guarded  (the same with one more line)
import sys
from step1 import Bucket

class GuardedBucket(Bucket):
    def take(self, n, now):
        self.last = min(self.last, now)          # a note from the future counts as written now
        return super().take(n, now)

guarded = sys.argv[1:] == ["guarded"]
jar = (GuardedBucket if guarded else Bucket)(rate=100, size=200, now=1000)
refused = 0
for tick in range(17):                           # 50 requests every half second: exactly the rate
    true = tick / 2
    clock = 1000 + true - (5 if true >= 1 else 0)
    passed = sum(jar.take(1, clock) for _ in range(50))
    refused += 50 - passed
    if tick in (1, 2, 3, 10, 11, 16):
        print(f"t = {true} s  clock {clock:6}  {passed:2} of 50 pass, {jar.tokens:4.0f} tokens left")
print(f"refused in all: {refused}")
assert (refused == 0) == guarded
```

```text
$ python3 step6.py
t = 0.5 s  clock 1000.5  50 of 50 pass,  150 tokens left
t = 1.0 s  clock  996.0   0 of 50 pass, -300 tokens left
t = 1.5 s  clock  996.5   0 of 50 pass, -250 tokens left
t = 5.0 s  clock 1000.0  50 of 50 pass,    0 tokens left
t = 5.5 s  clock 1000.5  50 of 50 pass,    0 tokens left
t = 8.0 s  clock 1003.0  50 of 50 pass,    0 tokens left
refused in all: 350
```

350 honest requests refused. The clock now stands 4.5 s behind the note, which takes 450 tokens away: 150 − 450 = −300 (**calc**), and the bucket has to climb back from there. With one more line:

```text
$ python3 step6.py guarded
t = 0.5 s  clock 1000.5  50 of 50 pass,  150 tokens left
t = 1.0 s  clock  996.0  50 of 50 pass,  100 tokens left
t = 1.5 s  clock  996.5  50 of 50 pass,  100 tokens left
t = 5.0 s  clock 1000.0  50 of 50 pass,  100 tokens left
t = 5.5 s  clock 1000.5  50 of 50 pass,  100 tokens left
t = 8.0 s  clock 1003.0  50 of 50 pass,  100 tokens left
refused in all: 0
```

**This line helps with one clock. With several clocks it's the hole of Figure 17**: it accepts every older time. The store of step 4 needs neither, because it uses `time.monotonic()`, and only its own.

<a id="by-39"></a>
## `BY-39` Exercises
<!-- Build Your Own |  | Four questions from easy to hard, with answers that ran -->
**1. (easy)** Nell's shop has 1,000 requests to send, and its bucket is full. When does the last one pass, at the earliest?

<details><summary>Answer</summary>

200 pass at once. The other 800 need a new token each, and 100 come per second: (1,000 − 200) / 100 = 8 s.

```python
# Exercise 1: how long until 1,000 requests are through? Run: python3 ex_wait.py
from step1 import Bucket
jar, left, ms = Bucket(rate=100, size=200, now=0), 1000, 0
while True:
    while left and jar.take(1, ms / 1000 + 1e-9): left -= 1        # the billionth hides the rounding of 0.01
    if not left: break
    ms += 10
print(f"the last one passes after {ms / 1000} s")
assert ms / 1000 == (1000 - 200) / 100
```

```text
$ python3 ex_wait.py
the last one passes after 8.0 s
```

</details>

**2. (medium)** A free account has 100/s with 200, and 50 requests per day. What goes wrong if you call `take` on the first bucket and then on the second? Write a version that does it right.

<details><summary>Answer</summary>

Every request that the day refuses has already taken a token from the first bucket. Refill both, look at both, and take only then. With several threads all of it has to stand under one lock.

```python
# Exercise 2: a limit per second and one per day. Run: python3 ex_two.py
from step1 import Bucket

def take_both(first, second, now):
    first.take(0, now); second.take(0, now)                        # refill both, take nothing
    if first.tokens < 1 or second.tokens < 1:
        return False
    return first.take(1, now) and second.take(1, now)

def day():
    return Bucket(rate=100, size=200, now=0), Bucket(rate=0, size=50, now=0)

second, whole_day = day()
passed = sum(second.take(1, 0) and whole_day.take(1, 0) for _ in range(300))
print(f"one after the other: {passed} pass, {second.tokens} tokens left in the first bucket")
second, whole_day = day()
passed = sum(take_both(second, whole_day, 0) for _ in range(300))
print(f"both or none:        {passed} pass, {second.tokens} tokens left in the first bucket")
assert (passed, second.tokens) == (50, 150)
```

```text
$ python3 ex_two.py
one after the other: 50 pass, 0 tokens left in the first bucket
both or none:        50 pass, 150 tokens left in the first bucket
```

In both versions 50 pass. But in the first one the shop has nothing left for its other calls.

</details>

**3. (hard)** Write the bucket with one number, as in `Bucket in One Number`, and show that it always gives the same answer as the one with two.

<details><summary>Answer</summary>

Count in whole nanoseconds, so that nothing is rounded. Then ask both the same random questions, also some with a price of 10 and some after a long pause.

```python
# Exercise 3: the same bucket with one number, in whole nanoseconds. Run: python3 ex_one.py
import random
PRICE, SAVED = 10_000_000, 2_000_000_000                           # 10 ms per token, 2 s of saved time

class OneNumber:
    def __init__(self, now): self.empty_at = now - SAVED
    def take(self, n, now):
        base = max(self.empty_at, now - SAVED)                     # never more than 2 s saved
        if base + n * PRICE > now: return False
        self.empty_at = base + n * PRICE
        return True

class TwoNumbers:
    def __init__(self, now): self.saved, self.last = SAVED, now
    def take(self, n, now):
        self.saved, self.last = min(SAVED, self.saved + now - self.last), now
        if self.saved < n * PRICE: return False
        self.saved -= n * PRICE
        return True

random.seed(53)
now, a, b, passed = 0, OneNumber(0), TwoNumbers(0), 0
for _ in range(200_000):
    now += random.choice([0, 0, 1_000_000, 7_654_321, 30_000_000]) if random.random() < 0.999 else 3_000_000_000
    n = random.choice([1, 1, 1, 10])
    x, y = a.take(n, now), b.take(n, now)
    assert x == y
    passed += x
print(f"200,000 random questions, {passed:,} times yes, and never a different answer")
```

```text
$ python3 ex_one.py
200,000 random questions, 136,830 times yes, and never a different answer
```

</details>

**4. (hard)** To save memory, a store forgets every note after a fixed time without a request. A client knows this time. What does it get in a minute?

<details><summary>Answer</summary>

It empties the bucket, waits until it's forgotten, and finds a full one.

```python
# Exercise 4: a store that forgets quiet customers too early. Run: python3 ex_forget.py
from step1 import Bucket

def attack(forget_after):
    """Empties the bucket, waits just long enough to be forgotten, and comes back. 60 seconds long."""
    jar, now, passed = None, 0.0, 0
    while now < 60:
        if jar is None or now - jar.last >= forget_after: jar = Bucket(100, 200, now)
        while jar.take(1, now): passed += 1
        now += forget_after
    return passed

for seconds in 0.5, 1, 2, 4:
    print(f"forgotten after {seconds:3} s: {attack(seconds):6} requests in 60 s")
print(f"allowed in 60 s:        {200 + 100 * 60:6}")
assert attack(2) <= 200 + 100 * 60 < attack(1)
```

```text
$ python3 ex_forget.py
forgotten after 0.5 s:  24000 requests in 60 s
forgotten after   1 s:  12000 requests in 60 s
forgotten after   2 s:   6000 requests in 60 s
forgotten after   4 s:   3000 requests in 60 s
allowed in 60 s:          6200
```

At 2 s, the time from empty to full, the trick brings nothing any more: that much would have come back anyway. Below it, the limit is as high as the client likes. Above it, waiting only costs the client requests.

</details>

**Go on**: `python3 gateways.py`, `limiters.py`, `clock.py`, `rounding.py`, `disk.py`, `stripe.py` and `slowmotion.py` print the tables of Levels 2 and 3. `bench.py` needs a Mac with a C compiler.

# Reference
The page in short: what people get wrong, the formulas, the words and the sources.

<a id="rf-40"></a>
## `RF-40` Common Mistakes
<!-- Reference | Look things up | What people believe about limits, and why it's wrong -->
| What people say | What's true |
|---|---|
| "100/s means never more than 100 in a second" | With a size of 200 it's up to 300 in the worst second. The rate is an average, the size decides the moment |
| "A timer has to fill the buckets" | Nobody fills anything. The tokens are computed when somebody asks |
| "A token bucket slows requests down" | It says yes or no. Holding back is what a queue does, such as a leaky bucket that's built as one, or `tbf` |
| "The limit protects my servers" | It protects customers from each other. 12,000 limits add up to sixty times what the servers can do |
| "Our limit is 100/s", with a bucket in each of 8 gateways | It's up to 800, and grows with every gateway that you add |
| "Redis is atomic, so `GET` and `SET` are safe" | Each command is. The decision between them isn't |
| "A few milliseconds of clock difference don't matter" | At 1,000 requests a second over two gateways, 5 ms triple the limit if the script writes the caller's time |
| "Refused requests are free" | Each one costs a trip to the store, unless the gateway remembers the "no" |
| "If the limiter fails, we refuse, to be safe" | Then its outage is your outage. Refuse only where a guess or a call costs more than the outage |

<a id="rf-41"></a>
## `RF-41` Formulas & Programs
<!-- Reference |  | The arithmetic of the page, and which file computes what -->
| Question | Formula | Reference limit |
|---|---|---|
| Tokens at time t | min(size, tokens + (t − last) × rate) | 0 tokens + 1 s: 100 |
| Most requests in T seconds | size + rate × T | 1 s: 300, 1 minute: 6,200 |
| How long a burst of r per second lasts | size / (r − rate) | 400/s: 0.67 s |
| Wait for n tokens | (n − tokens) / rate | 1 token: 10 ms |
| N requests are through after | (N − size) / rate | 350: 1.5 s, 1,000: 8 s |
| From empty to full, and earliest moment to forget | size / rate | 2 s |
| Leases: tokens that can lie around | gateways × (portion − 1) | 8 × 19 = 152 |
| Two gateways in turn, one clock ahead by d, requests g apart | rate × (g + d) / 2g, if d is larger than g | g = 1 ms, d = 5 ms: 300/s |

| Program | What it shows |
|---|---|
| `build/step1.py` to `step6.py`, `build/ex_*.py` | the steps and answers of `Build your own` |
| [`slowmotion.py`](slowmotion.py) | both slow motions |
| [`limiters.py`](limiters.py) | four limiters on the same 60 s |
| [`gateways.py`](gateways.py) | five places for the bucket, and the size of a lease |
| [`clock.py`](clock.py), [`rounding.py`](rounding.py) | clocks that disagree, tokens that get rounded away |
| [`stripe.py`](stripe.py) | the published script in Python, and the bytes of a call |
| [`disk.py`](disk.py) | the burst credits of a `gp2` disk |
| [`bench.py`](bench.py), [`contention.c`](contention.c) | the cost of locks and compare-and-swap |

<a id="rf-42"></a>
## `RF-42` Glossary
<!-- Reference |  | Terms with an everyday image -->
| Term | Meaning | At the carousel |
|---|---|---|
| Token bucket | a limit with an average and a burst | the jar |
| Rate, refill rate | tokens per second | one every ten minutes |
| Size, capacity, burst | most tokens that a bucket holds | six |
| Lazy refill | compute the tokens when somebody asks | the note on the lid |
| Key | what a limit counts by | the name on the jar |
| 429, `Retry-After` | "too many", and when to come back | "empty, next one at 2:10" |
| Race, check-then-act | two decide on the same old number | Pia and Oskar |
| Atomic | happens whole or not at all, nobody sees the middle | the lid is taken off the shelf |
| Compare-and-swap | write only if the old value is still there | "still says 1? Then I write 0" |
| Lease | tokens fetched in advance | the drawer of the second booth |
| Fail open, fail closed | pass all or refuse all when the limiter is broken | no shelf: all ride, or nobody |
| Load shedding | refuse the least important when everything is full | the rope across the entrance |
| Monotonic clock | a clock that only counts forward | a stopwatch, not a wall clock |
| Shadow mode, dark launch | count, but refuse nobody | a mark in the notebook |

<a id="rf-43"></a>
## `RF-43` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Linux 6.18, `net/sched/sch_tbf.c` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/sched/sch_tbf.c) | `read` |
| <a id="r2"></a>2 | RFC 6585, "Additional HTTP Status Codes", section 4, 2012 [link](https://www.rfc-editor.org/rfc/rfc6585.txt) | `read` |
| <a id="r3"></a>3 | RFC 9110, "HTTP Semantics", section 10.2.3, 2022 [link](https://www.rfc-editor.org/rfc/rfc9110.txt) | `read` |
| <a id="r4"></a>4 | GitHub, "Rate limits for the REST API", opened December 24, 2026 [link](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api) | `read` |
| <a id="r5"></a>5 | IETF, "RateLimit header fields for HTTP", draft 12 [link](https://www.ietf.org/archive/id/draft-ietf-httpapi-ratelimit-headers-12.txt) | `read` |
| <a id="r6"></a>6 | David Yanacek, "Fairness in multi-tenant systems", Amazon Builders' Library [link](https://aws.amazon.com/builders-library/fairness-in-multi-tenant-systems/) | `read` |
| <a id="r7"></a>7 | Stripe, "Rate limits", documentation, opened December 24, 2026 [link](https://docs.stripe.com/rate-limits?locale=en-US) | `read` |
| <a id="r8"></a>8 | Envoy 1.40.2, `rate_limit.proto` [link](https://raw.githubusercontent.com/envoyproxy/envoy/v1.40.2/api/envoy/extensions/filters/http/ratelimit/v3/rate_limit.proto) | `read` |
| <a id="r9"></a>9 | Paul Tarjan, "Scaling your API with rate limiters", Stripe, 2017 [link](https://stripe.com/blog/rate-limiters) | `read` |
| <a id="r10"></a>10 | NGINX, "Module ngx_http_limit_req_module" [link](https://nginx.org/en/docs/http/ngx_http_limit_req_module.html) | `read` |
| <a id="r11"></a>11 | NGINX 1.31.11, `ngx_http_limit_req_module.c` [link](https://raw.githubusercontent.com/nginx/nginx/release-1.31.11/src/http/modules/ngx_http_limit_req_module.c) | `read` |
| <a id="r12"></a>12 | Redis, "Redis benchmark" [link](https://redis.io/docs/latest/operate/oss_and_stack/management/optimization/benchmarks/) | `read` |
| <a id="r13"></a>13 | Envoy 1.40.2, `token_bucket_impl.h` [link](https://raw.githubusercontent.com/envoyproxy/envoy/v1.40.2/source/common/common/token_bucket_impl.h) | `read` |
| <a id="r14"></a>14 | Redis, "TIME" [link](https://redis.io/docs/latest/commands/time/) | `read` |
| <a id="r15"></a>15 | Redis, "Scripting with Lua" [link](https://redis.io/docs/latest/develop/programmability/eval-intro/) | `read` |
| <a id="r16"></a>16 | Paul Tarjan, code for the article of Stripe, GitHub gist [link](https://gist.github.com/ptarjan/e38f45f2dfe601419ca3af937fff574d) | `read` |
| <a id="r17"></a>17 | Redis, "Redis serialization protocol specification" [link](https://redis.io/docs/latest/develop/reference/protocol-spec/) | `read` |
| <a id="r18"></a>18 | Elhemali et al., "Amazon DynamoDB: A Scalable, Predictably Performant, and Fully Managed NoSQL Database Service", USENIX ATC 2022, section 4 [link](https://www.usenix.org/system/files/atc22-elhemali.pdf) | `read` |
| <a id="r19"></a>19 | Go, `golang.org/x/time` 0.16.0, `rate/rate.go` [link](https://raw.githubusercontent.com/golang/time/v0.16.0/rate/rate.go) | `read` |
| <a id="r20"></a>20 | Linux manual, `tc-tbf(8)` [link](https://man7.org/linux/man-pages/man8/tc-tbf.8.html) | `read` |
| <a id="r21"></a>21 | Google Cloud, incident report of June 13, 2025 [link](https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW) | `read` |
| <a id="r22"></a>22 | Google Cloud, incident 20013, December 2020 [link](https://status.cloud.google.com/incident/zall/20013) | `read` |
| <a id="r23"></a>23 | Amazon EC2 User Guide, "General Purpose SSD volumes", state of the public copy [link](https://raw.githubusercontent.com/awsdocs/amazon-ec2-user-guide/e3707c431483ec0ffffcabebd36cf799ba682cd0/doc_source/general-purpose.md) | `read` |
| <a id="r24"></a>24 | Redis 8.12.2, `t_string.c` [link](https://raw.githubusercontent.com/redis/redis/8.12.2/src/t_string.c) | `read` |
| <a id="r25"></a>25 | ATM Forum, "Traffic Management Specification Version 4.0", af-tm-0056.000, section 4.4.2 and Figure 4-1, 1996 [link](https://www.broadband-forum.org/download/af-tm-0056.000.pdf) | `read` |
| <a id="r26"></a>26 | Redis, "Redis Lua API reference", conversion of types [link](https://redis.io/docs/latest/develop/programmability/lua-api/) | `read` |
| <a id="r27"></a>27 | Amazon EBS User Guide, "General Purpose SSD volumes", state of December 2026 [link](https://docs.aws.amazon.com/ebs/latest/userguide/general-purpose.html) | `seen` |
