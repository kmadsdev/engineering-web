<!-- ENG-14.14 | deep | L -->
# HTTP Caching (ETag, Cache-Control)
`ENG-14.14` [Backend & APIs](../../README.md) › API Contracts › HTTP Messages · about 78 minutes

A web page that you open twice is often fetched only once. Your phone keeps a copy, and so do servers on the way. Every copy carries a few words from the original that say who may keep it, for how long, and how to ask whether it's still true. Those words decide whether a shop needs ten servers or a hundred, whether you see today's price or yesterday's, and whether a stranger can read your orders. After this page you can choose them, work out who still sees the old version at what time, and you'll have built the caches that obey them.

**Needs**: [Headers](../headers/README.md), [GET (Retrieve data, safe, idempotent)](../../http-methods/get/README.md). **Leads to**: [Conditional Requests (If-Match)](../../correctness-patterns/conditional-requests/README.md), [Edge Cache Keys & Purging](../../../networking/proxies-cdns/edge-cache-keys-purging/README.md), [Cache Invalidation](../../../system-design/cache-operations/cache-invalidation/README.md), [Content Delivery Networks (CDNs)](../../../networking/proxies-cdns/content-delivery-networks/README.md).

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
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Weather Sheet on the Wall</a></td><td>Why forty hikers cost one radio call</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Storm at 13:20</a></td><td>How a sheet can be good until 14:01 and wrong since 13:20</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Message for One Person</a></td><td>What must never hang on the wall, and the sheet that was good for a year</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Hut to Web Shop</a></td><td>Which part of the internet is the wall, the notebook and the number 17</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 19 minutes</td></tr>
    <!-- Freshness -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Freshness</h3>
    <h8>How long</h8></td>
    <td nowrap><code>FR-05</code></td><td><a href="#fr-05">max-age & Age</a></td><td>Why a copy of a copy doesn't get a new hour</td></tr>
    <tr><td nowrap><code>FR-06</code></td><td><a href="#fr-06">ETag & 304 Not Modified</a></td><td>How a cache asks about a number instead of fetching everything again</td></tr>
    <!-- Cache Control -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Cache Control</h3>
    <h8>Who and how</h8></td>
    <td nowrap><code>CC-07</code></td><td><a href="#cc-07">no-cache, no-store & private</a></td><td>Three words that people confuse, on one customer's orders</td></tr>
    <tr><td nowrap><code>CC-08</code></td><td><a href="#cc-08">s-maxage & CDN-Cache-Control</a></td><td>How the edge and the browser get different rules</td></tr>
    <tr><td nowrap><code>CC-09</code></td><td><a href="#cc-09">stale-while-revalidate & stale-if-error</a></td><td>How an old copy covers a slow or broken origin, and for how long</td></tr>
    <!-- Changes -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Changes</h3>
    <h8>New content</h8></td>
    <td nowrap><code>CH-10</code></td><td><a href="#ch-10">Content Hashes & immutable</a></td><td>Why the program lives for a year and the page that names it doesn't</td></tr>
    <tr><td nowrap><code>CH-11</code></td><td><a href="#ch-11">Vary & the Cache Key</a></td><td>How one path can have a German and an English copy</td></tr>
    <!-- Practice -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Practice</h3>
    <h8>What it brings</h8></td>
    <td nowrap><code>PR-12</code></td><td><a href="#pr-12">Hit Ratio & Origin Load</a></td><td>Why 99 % means ten times less work than 90 %</td></tr>
    <tr><td nowrap><code>PR-13</code></td><td><a href="#pr-13">Choosing a Rule</a></td><td>Which of Orchard's responses gain, and which only become dangerous</td></tr>
    <tr><td nowrap><code>PR-14</code></td><td><a href="#pr-14">Cache Status Headers</a></td><td>How to see from outside which cache answered</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 32 minutes</td></tr>
    <!-- Price Change -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Price Change</h3>
    <h8>One change, three copies</h8></td>
    <td nowrap><code>PC-15</code></td><td><a href="#pc-15">Price Change, Second by Second</a></td><td>Who sees the old price until when, in slow motion</td></tr>
    <tr><td nowrap><code>PC-16</code></td><td><a href="#pc-16">Share of Old Prices</a></td><td>How many visitors see the old price, and what a lost Age costs</td></tr>
    <!-- Age -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Age</h3>
    <h8>To the second</h8></td>
    <td nowrap><code>AG-17</code></td><td><a href="#ag-17">Age Arithmetic</a></td><td>How a cache computes an age when the message itself was slow</td></tr>
    <tr><td nowrap><code>AG-18</code></td><td><a href="#ag-18">Clock Skew</a></td><td>Why a shop's clock that is 90 s slow switches all browser caches off</td></tr>
    <tr><td nowrap><code>AG-19</code></td><td><a href="#ag-19">Heuristic Freshness</a></td><td>What each cache guesses when you say nothing</td></tr>
    <!-- Validation -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Validation</h3>
    <h8>Still 17?</h8></td>
    <td nowrap><code>VA-20</code></td><td><a href="#va-20">200 & 304 on the Wire</a></td><td>A real answer from GitHub and the same question asked again</td></tr>
    <tr><td nowrap><code>VA-21</code></td><td><a href="#va-21">Making an ETag</a></td><td>Four ways to make one, and which of them fail on two servers</td></tr>
    <tr><td nowrap><code>VA-22</code></td><td><a href="#va-22">Weak & Strong ETags</a></td><td>What W/ means, and why compression changes a mark</td></tr>
    <tr><td nowrap><code>VA-23</code></td><td><a href="#va-23">Cost of a 304</a></td><td>What it saves in bytes, time and work, and when it saves nothing</td></tr>
    <!-- Storing -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Storing</h3>
    <h8>May I keep it?</h8></td>
    <td nowrap><code>ST-24</code></td><td><a href="#st-24">Storable Responses</a></td><td>What a cache checks before it keeps anything</td></tr>
    <tr><td nowrap><code>ST-25</code></td><td><a href="#st-25">Authorization & Shared Caches</a></td><td>When a response to a signed-in customer may lie at the edge</td></tr>
    <tr><td nowrap><code>ST-26</code></td><td><a href="#st-26">Cache Deception & Poisoning</a></td><td>Two attacks that turn a shared cache against its visitors</td></tr>
    <!-- Requests -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Requests</h3>
    <h8>What the visitor sends</h8></td>
    <td nowrap><code>RQ-27</code></td><td><a href="#rq-27">Reload & Request Directives</a></td><td>What the reload button really sends, and who listens</td></tr>
    <!-- Calling Back -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Calling Back</h3>
    <h8>Taking it down</h8></td>
    <td nowrap><code>CB-28</code></td><td><a href="#cb-28">Unsafe-Method Invalidation</a></td><td>Which copies a PUT removes, and which it can't reach</td></tr>
    <tr><td nowrap><code>CB-29</code></td><td><a href="#cb-29">Irrevocable Responses</a></td><td>How a wrong lifetime outlives its repair, and the few ways out</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>It happened</h8></td>
    <td nowrap><code>RC-30</code></td><td><a href="#rc-30">Steam, 25 December 2015</a></td><td>How a rule against an attack showed people the account pages of others</td></tr>
    <tr><td nowrap><code>RC-31</code></td><td><a href="#rc-31">Facebook, 2014 to 2017</a></td><td>How 60 % of all file requests turned out to be a useless question</td></tr>
    <tr><td nowrap><code>RC-32</code></td><td><a href="#rc-32">Twilio, 19 July 2020</a></td><td>How a manipulated file could live on for a day after its repair</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 14 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="7" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Step 1</h8></td>
    <td nowrap><code>BY-33</code></td><td><a href="#by-33">Wall That Believes the Sheet</a></td><td>A cache in 15 lines that obeys max-age</td></tr>
    <tr><td nowrap><code>BY-34</code></td><td><a href="#by-34">Still Number 17?</a></td><td>ETag, If-None-Match and the 304 that renews a copy</td></tr>
    <tr><td nowrap><code>BY-35</code></td><td><a href="#by-35">Browser, Edge & Origin</a></td><td>Two caches in a row that pass the age on</td></tr>
    <tr><td nowrap><code>BY-36</code></td><td><a href="#by-36">Who May Keep It</a></td><td>private, no-cache, no-store and s-maxage in one table</td></tr>
    <tr><td nowrap><code>BY-37</code></td><td><a href="#by-37">Two Languages and a Purge</a></td><td>Vary, a PUT that clears its own way, and the radio call</td></tr>
    <tr><td nowrap><code>BY-38</code></td><td><a href="#by-38">Break It</a></td><td>How one careless rule at the edge shows Samu somebody else's orders</td></tr>
    <tr><td nowrap><code>BY-39</code></td><td><a href="#by-39">Exercises</a></td><td>Four tasks, from a sum by hand to a cache that guesses</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-40</code></td><td><a href="#rf-40">What People Get Wrong</a></td><td>Eleven sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-41</code></td><td><a href="#rf-41">Directive Table</a></td><td>Every directive of a response, its reader and the usual mistake</td></tr>
    <tr><td nowrap><code>RF-42</code></td><td><a href="#rf-42">Formulas & Glossary</a></td><td>The sums of this page, and its words in one line each</td></tr>
    <tr><td nowrap><code>RF-43</code></td><td><a href="#rf-43">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A mountain hut and its weather sheet. No computer needed.

<a id="id-01"></a>
## `ID-01` Weather Sheet on the Wall
<!-- The Idea | A scene | Why forty hikers cost one radio call -->
High in the mountains stands a hut. Whoever wants to cross the ridge first wants to know the weather.

![A wooden mountain hut with solar panels on its roof, seen from above. Behind it stands a row of small wind wheels, in front of it people sit at round tables](./figures/hut.jpg)
*Figure 1: Senjogoya, a hut in the Akaishi Mountains in Japan, July 2000. News from the valley has to travel far to a place like this. Photo: Alpsdake, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Mountain_Hut_Senjo_2000-7-2.jpg). Scaled down.*

The weather is known down in the valley. There Dr. Moen sits in the weather station and writes a new sheet whenever something changes. Ylva keeps the hut. At twelve o'clock a guest, Mrs. Brandt, asks her about the afternoon, so Ylva calls the station by radio. Dr. Moen reads his sheet out, word for word, and she writes it down. That takes three minutes. Then she pins her copy to the wall.

![In the valley Dr. Moen reads sheet 17 into the radio. High up Ylva has pinned it to the wall of the hut, where hikers read it](./figures/station.svg)
*Figure 2: The sheet says more than the weather. It also says which sheet it is, and how long it's good.*

At the bottom of the sheet stand two more lines, and they matter as much as the weather: "Number 17. Written at 12:00, good for 60 minutes." Until one o'clock forty hikers come in and read the wall. The radio is silent the whole time. Without the wall, Dr. Moen would have read the same sheet forty times more, two hours of talking.

At 13:01 Mrs. Brandt looks at the wall again. The hour is over. Now Ylva has to call, but she doesn't ask for the weather. She asks: "Is it still number 17?"

![Four pictures. At 12:00 Ylva writes down sheet 17. Until 13:00 hikers read the wall. At 13:01 she asks "Still 17?". Dr. Moen says yes, and she changes the end from 13:00 to 14:01](./figures/question.svg)
*Figure 3: The number makes the question short. Two seconds instead of three minutes, and the sheet is good for another hour.*

If the answer is "yes", she crosses out 13:00 and writes 14:01. If it's "no", he reads the new sheet out at once.

<a id="id-02"></a>
## `ID-02` Storm at 13:20
<!-- The Idea |  | How a sheet can be good until 14:01 and wrong since 13:20 -->
At 13:20 Dr. Moen sees a front coming in. He tears up number 17 and writes number 18: "Storm from 15:00." In the station everything is right again. On the mountain nothing has changed.

![Four pictures. At 13:20 Dr. Moen writes sheet 18, storm from 15:00. At 13:30 Samu copies sheet 17 from the wall and leaves. At 14:01 Ylva hears about sheet 18. At 15:00 Samu stands in the storm with the old sheet in his notebook](./figures/storm.svg)
*Figure 4: Nobody made a mistake. Everyone kept to what the sheet said.*

Samu copies the wall into his notebook at 13:30. He's careful and copies the end as well: "good until 14:01". That matters. The sheet on the wall is 29 minutes old, so he may trust it for 31 minutes, and not for a new hour. All the same it's wrong when he leaves. At 14:01 Mrs. Brandt wants to know the weather again, and Ylva asks "still 17?" This time she hears "no". Samu has been gone for half an hour.

That's the price of a copy. It's good until its end, and nobody who reads it can see that the original has changed. Dr. Moen chose the 60 minutes himself. With 10 minutes the wall would have been right by half past one, and Ylva would have had to call up to six times as often.

**The wall and the notebooks can't be reached in the same way.** The hut has a radio. So Dr. Moen can call it when something important changes: "Take 17 down!" Notebooks have no radio. He doesn't even know who has one. So a second rule goes on the sheet, only for people who copy it: "Look at the wall again before you rely on this."

![Three pictures. At 13:20 Dr. Moen calls the hut: take 17 down. At 13:21 sheet 18 hangs on the wall. At 13:30 Samu looks at the wall again before he leaves, reads storm, and stays](./figures/cure.svg)
*Figure 5: The wall is called back, and the notebooks have to ask the wall. Samu had copied number 17 at 13:15, looks again before he leaves, and stays.*

<a id="id-03"></a>
## `ID-03` Message for One Person
<!-- The Idea |  | What must never hang on the wall, and the sheet that was good for a year -->
In the afternoon the radio brings something else: "For Mrs. Brandt. Please call your doctor." Ylva wouldn't dream of pinning that up. She puts it into an envelope and hands it over.

![Two messages in the hut. The weather hangs on the wall. The message for Mrs. Brandt must not hang there. She gets it by hand in an envelope](./figures/envelope.svg)
*Figure 6: One wall for everybody saves work only with news for everybody.*

Suppose that a helper stands in for Ylva on a crowded day and is told: "Pin up everything that comes in, for an hour." It saves a lot of radio calls. And then the message for Mrs. Brandt hangs on the wall. The mistake isn't in the message, which says "for Mrs. Brandt". It's in the rule that ignores those words.

**And one slip can't be taken back at all.** Once Dr. Moen wrote "good for a year" instead of "good for an hour". He noticed it the same evening. The hut took the sheet down when he called. But three hikers had copied it, and they had gone home. Until next summer they'll have a sheet in their pocket that looks perfectly good.

<a id="id-04"></a>
## `ID-04` From Hut to Web Shop
<!-- The Idea |  | Which part of the internet is the wall, the notebook and the number 17 -->
A web shop sells a teapot for 65.00. The page with the price is made by the shop's own server, and that server may stand in another country. So the page is copied, twice. Servers near the visitors keep copies for everybody, like the wall. And the **browser**, the program in which you read web pages, keeps copies for one person, like the notebook.

![Two browsers ask a server nearby for the teapot. It has a copy and only asks the shop's server: still 17?](./figures/webshop.svg)
*Figure 7: The same three stations as on the mountain. Most questions end at the first copy that's still good.*

| Word | In the hut | In plain words |
|---|---|---|
| **Origin** | the station of Dr. Moen | the server that knows the truth |
| **Cache** | the wall, a notebook | a place for copies |
| **Shared cache** | the wall | a cache that answers many people |
| **Private cache** | Samu's notebook | a cache for one person, in the browser |
| **Fresh** | "good until 14:01", and it's 13:30 | a copy that may be used without asking |
| **Stale** | the same sheet at 14:05 | a copy whose time is over. It may still be right |
| **ETag** | number 17 | a mark that changes when the content changes |
| **Validation** | "Is it still 17?" | asking whether an old copy is still right |
| **Purge** | "Take 17 down!" | telling a shared cache to throw a copy away |

**Where the picture stops being true.** On the radio a short question takes two seconds and a long sheet three minutes. On the internet both have to travel the same way, and for a small page the short question is hardly faster. A storm takes hours to arrive, while a popular page is read a thousand times in the second in which its price changes. And Samu on the ridge has no wall to ask, but a browser nearly always has a connection.

**Where you've met it.** You opened a website for the second time, and its pictures were there at once: that was your notebook. A website looked strange until you pressed the reload button. A friend saw a new photo that you didn't see yet. And on Christmas Day 2015 visitors of Steam, the game shop, saw account pages of other people, because a shared cache had been told to keep them. [Level 3](#rc-30) tells how.

**In one breath**: a copy saves the long way to the original, and it carries its own rules, who may keep it, how long it's good, and a number to ask about when the time is up. If the original changes earlier, the copy doesn't notice. A shared copy can be called back, but the one in somebody's pocket can't.

How are such rules written down, so that every browser and every server in the world understands them?

# Level 2: How it works
The shop of the teapot has grown. It's called Orchard now, and its product page is read 1,000 times a second, by people all over Europe. One server in one place would be busy and far away. So Orchard rents an **edge**: 40 small groups of servers in 40 cities. A company that rents them out is a *CDN*, a content delivery network. Cloudflare and Fastly are two of them. For the teapot, the wall of the hut hangs in 40 cities.

![Browsers with private caches ask an edge in their city, 10 ms away. Zurich and Vienna are drawn, 38 more are named. Each edge asks the origin, 80 ms away](./figures/parts.svg)
*Figure 8: Two kinds of cache in front of one origin. The times are for the way there and back.*

These words come up again and again:

| Word | Means |
|---|---|
| **HTTP** | the language in which browsers and web servers talk: a few lines of text there, a few lines back |
| **Request, response** | what a browser asks, and what comes back. *GET* is the request that only reads, *POST* sends something in, such as an order, and *PUT* replaces what's there |
| **Path** | the address without the name of the site: `/v1/products/TEAPOT-03` |
| **Header** | a line `Name: value` in front of the content, in a request or a response. `Host: ...` names the website |
| **Body** | the content itself: a page, a picture, a piece of data |
| **Status** | a number that says how it went: 200 = here it is, 304 = nothing has changed, 404 = there's no such thing |
| **Directive** | one word in the header `Cache-Control`, such as `max-age=60` |
| **Hit, miss** | a cache could answer alone, or had to ask further on |
| **Round trip** | the time for a message there and its answer back |
| **ms, µs, kB** | a thousandth and a millionth of a second, a thousand bytes |

This is the way of one request:

1. Samu's browser looks for a copy of the path. If it's fresh, nobody else hears of the request.
2. If it isn't, the browser asks the edge. If it has a stale copy, it sends the ETag along: "still 17?"
3. The edge does the same. Is its own copy fresh, it answers.
4. If not, it asks the origin, also with the ETag.
5. The origin says 304, "still 17", or sends the new version with 200.
6. On the way back each cache reads `Cache-Control` and decides whether it keeps a copy.

```mermaid
flowchart TD
  A["request for a path"] --> B{"a copy here?"}
  B -->|"no"| F["ask the next one"]
  B -->|"yes"| C{"younger than<br/>its lifetime?"}
  C -->|"yes: fresh"| D["answer from the copy"]
  C -->|"no: stale"| E["ask: still &quot;17&quot;?"]
  E -->|"304"| G["same copy,<br/>new lifetime"]
  E -->|"200"| H["new content"]
  F --> H
  G --> D
  H --> I{"may I keep it?"}
  I -->|"yes"| J["store and answer"]
  I -->|"no"| K["answer only"]
```
*Figure 9: Every cache on the way asks itself the same questions, the browser and the edge alike.*

## Reference responses
| What | Value | Origin |
|---|---|---|
| The teapot | `GET /v1/products/TEAPOT-03`, 1,000 requests/s | set |
| Its price | 65.00 becomes 59.00 at 12:00:00, in the data 6500 and 5900 cents | set |
| Its ETag | `"17"`, and `"18"` with the new price: the version number of the product | set |
| Its rule | `Cache-Control: public, max-age=60` | set |
| One customer's orders | `GET /v1/me/orders`, `private, no-cache`, 100 orders = 26,210 B | set, calc |
| The program of the page | `/static/shop.9f2c41d7.js`, 200,000 B, `max-age=31536000, immutable` | set |
| Edges | 40 cities, so 25 requests/s for the teapot in each | set, calc |
| Round trip | browser to edge 10 ms, edge to origin 80 ms | set |
| All of Orchard's reads | 10,000 requests/s at the peak | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

One minute of the hut is one second here. Sheet 17 was good for 60 minutes, and version 17 is good for 60 seconds.

<a id="fr-05"></a>
## `FR-05` max-age & Age
<!-- Freshness | How long | Why a copy of a copy doesn't get a new hour -->
Samu copied the end of the sheet and not only "60 minutes". Caches do the same with two headers. `Cache-Control: max-age=60` says how long a response is good, counted from the moment when the origin made it. `Age: 29` says how old it already was when a cache handed it on.

```http
HTTP/1.1 200 OK
Cache-Control: public, max-age=60
ETag: "17"
Age: 29

{"sku":"TEAPOT-03","unit_price":6500}
```

A copy is fresh while its age is below its lifetime. This one is good for 60 − 29 = 31 more seconds. The rule sounds like a detail, but it decides whether the times of several caches add up.

![Three bars on a time line. The copy of the edge lasts from 11:59:41 to 12:00:41. Samu's copy made at 12:00:10 ends at the same moment if its age is kept, and at 12:01:10 if it's lost](./figures/age.svg)
*Figure 10: Because the age travels along, all copies of version 17 that come from one edge end in the same second.*

If a cache on the way hides the age, Samu's browser starts a new minute. With 60 s at the edge and 60 s in the browser, the old price can then live for almost 120 s. [Level 3](#pc-16) shows a widespread server that does this.

An older header says the same with a date: `Expires: Wed, 14 Oct 2026 12:00:41 GMT`. If both are there, `max-age` wins.

Sources: [[1]](#r1)

<a id="fr-06"></a>
## `FR-06` ETag & 304 Not Modified
<!-- Freshness |  | How a cache asks about a number instead of fetching everything again -->
When the time is up, the copy may still be right. So the cache asks before it throws the copy away. The origin puts a mark on each version, the **ETag** (entity tag), always in quotation marks: `ETag: "17"`. The cache keeps it, and later sends it back in the header `If-None-Match`.

```http
GET /v1/products/TEAPOT-03 HTTP/1.1
Host: api.orchard.example
If-None-Match: "17"

HTTP/1.1 304 Not Modified
Cache-Control: public, max-age=60
ETag: "17"
```

- **The answer has no body.** The cache keeps the content that it has.
- **It has headers, and they count.** The copy is good for another 60 s from now on.
- **If the version is 18**, the same request gets a normal `200 OK` with the whole new content. The question never costs a second trip.
- **It can name several versions**: `If-None-Match: "16", "17"`. If one of them is the present one, the answer is 304.
- **Not every cache asks.** NGINX, a web server that can also work as a cache, does it only with the setting `proxy_cache_revalidate on`, and that's off by default. Until then it fetches the whole content again.
- **Nobody may read anything into the mark.** It can be a version number, a hash (a short fingerprint computed from the content) or a date. Caches only compare it.

What this saves is the body, not the way. For the teapot that's 37 bytes, which is nothing. For a list of 100 orders it's 26,210 bytes. [Level 3](#va-23) measures both sides.

The same mark also protects against overwriting somebody else's change. That's the subject of [Conditional Requests](../../correctness-patterns/conditional-requests/README.md).

Sources: [[1]](#r1)[[2]](#r2)[[10]](#r10)

<a id="cc-07"></a>
## `CC-07` no-cache, no-store & private
<!-- Cache Control | Who and how | Three words that people confuse, on one customer's orders -->
The message for Mrs. Brandt goes into an envelope. HTTP has a word for that, and two more that sound alike and mean something else.

| Directive | In the hut | What a cache does |
|---|---|---|
| `private` | an envelope with a name | only the browser of this person may keep it, no edge |
| `no-cache` | "write it down, but ask me every time" | it may keep it, but has to ask before **each** use |
| `no-store` | "listen, and don't write it down" | it may not keep it at all |
| `public` | "for the wall" | shared caches may keep it, even if the visitor is signed in |

`no-cache` is the name that misleads most people: it does allow the copy. Orchard sends the page with a customer's orders with `Cache-Control: private, no-cache`. The browser of Mrs. Brandt keeps the list and asks each time. If nothing is new, 26,210 bytes stay at home, and every time she loads the page she sees the present status.

The back button is an exception to all of this. The standard allows a browser to show the page as it was, without asking and even if its time is over. A tab that stays open doesn't ask either.

`no-store` is for what shouldn't lie on a disk: a key, a password that's shown once, a bank statement on a shared computer. It costs the full transfer every time. And it isn't a lock. The standard says itself that it's "not a reliable or sufficient mechanism for ensuring privacy", because a broken cache could ignore it.

Sources: [[1]](#r1)

<a id="cc-08"></a>
## `CC-08` s-maxage & CDN-Cache-Control
<!-- Cache Control |  | How the edge and the browser get different rules -->
Dr. Moen gave the wall and the notebooks two different rules, because he can call only the wall. In HTTP the words for that are `s-maxage`, a lifetime for shared caches alone, and `max-age` for everyone else:

```http
Cache-Control: public, max-age=0, s-maxage=60
```

The edge may answer for 60 s. The browser has to ask the edge every time, which costs 10 ms and usually ends with a 304. In return Orchard can **purge**: when the price changes, it tells the edge to throw the copy away, and the next look of every visitor shows the new price.

- **Why not `no-cache` for the browser?** The word would bind the edge too. `max-age=0` is overruled by `s-maxage` there.
- **A trap: `max-age=10, s-maxage=60`.** It looks like "10 s in the browser". But an edge copy that's 29 s old arrives with `Age: 29`, and 29 is more than 10. It's stale the moment it arrives. The edge keeps its copy for 60 s, and only in the first 10 of them does it hand out something that the browser can keep. That's one visitor in six. (**calc**, for an edge that's asked all the time)
- **`CDN-Cache-Control: max-age=60`** is a header of its own for CDNs. One that knows it ignores `Cache-Control`, and browsers read only the latter. Then `Cache-Control: no-cache` for the browser is possible. Check whether your CDN knows it, because one that doesn't falls back to `Cache-Control`.

Sources: [[1]](#r1)[[6]](#r6)

<a id="cc-09"></a>
## `CC-09` stale-while-revalidate & stale-if-error
<!-- Cache Control |  | How an old copy covers a slow or broken origin, and for how long -->
At 13:01 Mrs. Brandt had to wait until Ylva had asked. Ylva could also have said: "This was the weather a minute ago, I'm just asking." Two directives allow that:

```http
Cache-Control: max-age=60, stale-while-revalidate=30, stale-if-error=86400
```

- **`stale-while-revalidate=30`**: for 30 s after its end the copy may still be handed out, while the cache asks in the background. The visitor saves the 80 ms to the origin. The price is that the old version may live for 60 + 30 = 90 s.
- **`stale-if-error=86400`**: if the origin answers with an error, the copy may be used for another day. For a product page that's a gift, for a bank balance it isn't.
- **After a quiet hour the first one doesn't help.** If nobody asks between second 60 and second 90, the next visitor waits as usual. The second one still does: its day begins at second 60, whether anybody asks or not.
- **Don't combine them with `s-maxage` without a look into the manual of your CDN.** By the standard, `s-maxage` also promises that a shared cache never hands out a stale copy. Cloudflare says so in its manual: `s-maxage` switches `stale-while-revalidate` off.

When a copy of something popular ends, a thousand visitors may find it stale in the same second, and all their questions reach the origin together. That's a [Cache Stampede](../../../system-design/cache-operations/cache-stampede/README.md), and `stale-while-revalidate` is one of the cures.

Sources: [[1]](#r1)[[3]](#r3)[[32]](#r32)

<a id="ch-10"></a>
## `CH-10` Content Hashes & immutable
<!-- Changes | New content | Why the program lives for a year and the page that names it doesn't -->
There's a way to have a copy for a year and never an old one: don't change the thing, give the new one a new name. The program of Orchard's page is called `shop.9f2c41d7.js`. The middle part is a hash of its content. If one letter of the program changes, the file gets another name.

```http
GET /static/shop.9f2c41d7.js
Cache-Control: public, max-age=31536000, immutable

GET /products/teapot                     the page that names the file
Cache-Control: no-cache
```

The file is good for 31,536,000 s, a year. The page is asked about every time, and it's small. On the day of a new release the page says `shop.b07e55aa.js`, and every browser fetches a file that it has never seen. Tools that pack web pages do the naming by themselves.

`immutable` adds a promise: this will never change while it's fresh, so don't even ask when somebody presses reload. Firefox and Safari know the word. Chrome doesn't, and doesn't need it: on a reload it [asks only about the page itself](#rq-27), not about its files.

**The common accident**: the page itself gets the long lifetime. Then visitors keep the old page, which names the old program, for as long as you said. A second one: a release deletes the old files at once. A page that was opened a minute earlier still asks for them. Keep the old files for as long as an old page can be alive.

Sources: [[4]](#r4)[[26]](#r26)

<a id="ch-11"></a>
## `CH-11` Vary & the Cache Key
<!-- Changes |  | How one path can have a German and an English copy -->
Sometimes the same path has several right answers. Mrs. Brandt's browser asks for German with `Accept-Language: de`, Samu's for English. If the edge finds copies only by their path, she gets his language.

`Vary: Accept-Language` in the response says which headers of the request the answer depended on. The cache then keeps a copy for each value. The path together with those values is called the *cache key*.

```http
GET /v1/products/TEAPOT-03               kept as  /v1/products/TEAPOT-03 + de
Accept-Language: de

HTTP/1.1 200 OK
Vary: Accept-Language
Content-Language: de
```

- **Each value makes a new copy.** `Vary: Accept-Encoding` (the kinds of compression that a browser understands) has a handful of values. `Vary: User-Agent` (the exact name of the browser) has thousands, and nearly every visitor misses.
- **`Vary: Cookie`** gives each visitor a copy of their own, because a [cookie](../cookies/README.md) is the piece of text by which a website recognizes them. That's correct, and it's useless at the edge.
- **Not every edge obeys.** Cloudflare says that by default it doesn't consider `Vary`, except for `Accept-Encoding`. Until a cache rule changes that, the first visitor's language is kept for everybody.
- **So a path for each version is safer**, such as `/de/products/teapot`. Then nothing can be mixed up, whatever stands in between.

Which parts of the address belong into the key is the subject of [Edge Cache Keys & Purging](../../../networking/proxies-cdns/edge-cache-keys-purging/README.md).

Sources: [[1]](#r1)[[32]](#r32)

<a id="pr-12"></a>
## `PR-12` Hit Ratio & Origin Load
<!-- Practice | What it brings | Why 99 % means ten times less work than 90 % -->
The hit ratio is the share of requests that a cache answers alone. What the origin feels is the rest. From 90 to 99 % sounds like a tenth better, and the origin has ten times less to do.

![Bars. Without a cache 10,000 requests a second reach the origin, at 90 % 1,000, at 95 % 500, at 99 % 100, at 99.9 % 10](./figures/load.svg)
*Figure 11: Each step from 90 to 99 to 99.9 % takes away nine tenths of what was left. Computed by hitratio.py.*

How high the ratio gets depends on two things: how often a thing is asked for, and how long its copy lives. Take the teapot at one edge. One visitor misses and brings a copy. For 60 s it answers everybody, and 25 people a second come: 25 × 60 = 1,500 hits. Then the next one misses. So 1,500 of 1,501 requests are hits, 99.93 %.

The same with letters: with `rate` requests a second and a lifetime of `T` seconds, each miss is followed by `rate × T` hits, and the ratio is `rate × T / (1 + rate × T)`. (**calc**, an average for visitors who come at random moments)

![Three curves over the lifetime. The teapot is above 96 % from one second on. The mug reaches 60 % at 60 s. The old vase stays near zero until the lifetime is many hours](./figures/hitratio.svg)
*Figure 12: A minute is plenty for the teapot and hardly worth it for the mug. Computed and simulated by hitratio.py.*

```text
$ python3 hitratio.py
share of answers from the copy, %, at one of 40 edges
lifetime                        1 s     10 s    1 min   10 min      1 h    1 day
teapot, 1,000 a second        96.15    99.60    99.93    99.99   >99.99   >99.99
a mug, 1 a second              2.44    20.00    60.00    93.75    98.90    99.95
an old vase, 1 an hour         0.00     0.01     0.04     0.41     2.44    37.50
old vase, one shared copy      0.03     0.28     1.64    14.29    50.00    96.00

...
```

The names in the table say how often each thing is asked for in all of Europe. One edge gets a 40th of that, so 25 a second for the teapot.

- **A popular thing needs only a short life.** One second already takes 96 % of the teapot's load away.
- **A rare thing needs a long one.** The vase is asked for once an hour in all of Europe. Spread over 40 cities, even a whole day gives 37.50 %.
- **So the edges get a common wall behind them**, one more cache that all 40 ask first. For the vase the last row shows what that does: 96.00 % for a day. CDNs call this second wall a *shield*.
- **A ratio of requests isn't a ratio of bytes.** A thousand small hits don't make up for one large video that's always missed.

<a id="pr-13"></a>
## `PR-13` Choosing a Rule
<!-- Practice |  | Which of Orchard's responses gain, and which only become dangerous -->
Three questions decide, in this order: is it for one person, does its name change with its content, and who's harmed if it's old?

```mermaid
flowchart TD
  A{"for one person<br/>only?"} -->|"yes"| B{"may it lie<br/>on a disk?"}
  B -->|"no"| C["no-store"]
  B -->|"yes"| D["private, no-cache"]
  A -->|"no"| E{"new name for<br/>new content?"}
  E -->|"yes"| F["public, a year,<br/>immutable"]
  E -->|"no"| G{"can you purge<br/>the edge?"}
  G -->|"yes"| H["public, max-age=0,<br/>s-maxage=60 + purge"]
  G -->|"no"| I["public, max-age = the age<br/>that harms nobody"]
```
*Figure 13: The dangerous question comes first. A wrong answer to the others costs money or time, a wrong answer to the first shows somebody's data to a stranger.*

| Response | Rule | Why |
|---|---|---|
| Product | `public, max-age=0, s-maxage=60`, purge on change | read all the time, and the old price annoys people |
| Script, picture with a hash in its name | `public, max-age=31536000, immutable` | can't become old |
| The page that names them | `no-cache` | has to name the newest file |
| Search results | `public, max-age=10` | thousands of different paths, few hits each: measure before you hope |
| A customer's orders | `private, no-cache` | one reader, saves only bytes |
| A new API key | `no-store` | shall be seen once |
| Answer to a payment (`POST`) | `no-store` | belongs to one payment. How to repeat a payment safely: [Idempotency](../../correctness-patterns/idempotency/README.md) |
| Not found (404) | `public, max-age=5` | stops a flood of questions, and a new product shows up 5 s later at most |

**Write a rule on every response.** One without any isn't "not cached". It leaves the decision to each cache, and [they decide differently](#ag-19). A good framework setting is `no-store` for everything, which each handler has to change on purpose.

**A header alone doesn't fill every edge.** Some keep only files with certain endings. Cloudflare keeps no HTML and no JSON by default, so the path of the products needs a cache rule there as well. Then ask twice and look for a hit, as in the next topic.

The price at the checkout never comes from a cache, whatever the rule says. The order service reads it from the database.

Sources: [[1]](#r1)[[15]](#r15)

<a id="pr-14"></a>
## `PR-14` Cache Status Headers
<!-- Practice |  | How to see from outside which cache answered -->
Did the answer come from a copy, and how old was it? You can read that off any website. In the browser's developer tools (F12) open the tab "Network", click a line and look at the response headers. This one came from jsDelivr, a public CDN for programs, on 24 December 2026, UTC. Lines that have nothing to do with caching are left out:

```http
GET /npm/react@18.3.1/umd/react.production.min.js HTTP/1.1
Host: cdn.jsdelivr.net

HTTP/1.1 200 OK
Content-Length: 10751
Cache-Control: public, max-age=31536000, s-maxage=31536000, immutable
ETag: W/"29ff-027e8018d0980c24"
Age: 231824
Date: Thu, 24 Dec 2026 02:05:25 GMT
X-Cache: HIT, HIT
Vary: Accept-Encoding
```

- **`Age: 231824`** seconds are 2 days, 16 hours and 23 minutes. So long ago the origin gave this copy out.
- **`X-Cache: HIT, HIT`** comes from two caches in a row. The names differ from company to company: `X-Cache`, `CF-Cache-Status`, `X-Cache-Status`.
- **The path holds the version**, 18.3.1. That's a new name for new content, so a year is safe.
- **`W/`** marks a *weak* ETag: same meaning, perhaps not the same bytes. [Level 3](#va-22) tells more.
- **`29ff`** in the ETag is 10,751 in hexadecimal (digits up to f, 16 values each): the length of the file. The rest differs when the content does. That's our reading, a client must not depend on it.

A standard replaces the many names. In `Cache-Status: edge; hit; ttl=31` the copy was used and is good for 31 more seconds. `ttl=-5` would mean stale for 5 s, and `fwd=stale` that the cache had to ask further on.

Sources: [[5]](#r5)[[22]](#r22)

All these rules are kept by programs that don't know each other. What happens in the seconds around 12:00:00, when the price changes and three caches hold the old one?

# Level 3: Under the hood
Version 17 of the teapot is about to become version 18. The people and the times are those of the hut, with one second for each of its minutes. Everything measured here ran on LAB-MAC, an Apple M1 Max with macOS. NGINX, Varnish and the CDNs weren't run: what the page says about them comes from their source code and documentation, with the version.

![A corridor with a white floor between rows of black server cabinets, with blue pillars and yellow cable trays above](./figures/servers.jpg)
*Figure 14: Servers of Wikimedia, the foundation behind Wikipedia, 2012. In machines like these a wall such as Ylva's is a file or a piece of memory. An answer from Wikipedia on 24 December 2026 (UTC) said `age: 1370` and `x-cache: cp7009 miss, cp7009 hit/1` [[38]](#r38): a copy, 22 minutes and 50 seconds old. Photo: Helpameout, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:Wikimedia_Servers-0051_13.jpg). Scaled down.*

<a id="pc-15"></a>
## `PC-15` Price Change, Second by Second
<!-- Price Change | One change, three copies | Who sees the old price until when, in slow motion -->
At 12:00:00 the price falls from 65.00 to 59.00. Three copies of version 17 exist or will soon: at the edge in Zurich, in the browser of Mrs. Brandt, and in Samu's.

![Slow motion in nine steps. Edge and browsers hold version 17 while the origin changes to 18 at 12:00:00. The copies end at 12:00:41, and the next question brings version 18](./figures/slowmotion.svg)
*Figure 15: No message about the change is ever sent. The old price ends because its time is up. Times from step3.py.*

| Time | In the hut | What happens | Price seen |
|---|---|---|---|
| 11:58:40 | 12:00, Ylva writes 17 down | Mrs. Brandt's browser asks, the edge has nothing, the origin sends 200 `"17"` | 65.00 |
| 11:59:41 | 13:01, "still 17?" | both copies are 61 s old. The edge asks with `If-None-Match: "17"`, the origin says 304 | 65.00 |
| 12:00:00 | 13:20, sheet 18 | the origin has version 18. No cache hears of it | |
| 12:00:10 | 13:30, Samu copies the wall | the edge answers with `Age: 29`. Samu's browser may use it for 31 s | 65.00, wrong |
| 12:00:30 | he reads his notebook | his browser answers alone, nothing leaves the phone | 65.00, wrong |
| 12:00:41 | 14:01, "still 17?" "No, 18" | Mrs. Brandt looks. Her copy and the edge's are 60 s old. The origin sends 200 `"18"` | 59.00 |
| 12:00:45 | (Samu has no wall to ask) | Samu's copy ended at 12:00:41 too. The edge answers with `Age: 4` | 59.00 |

The answer at 12:00:41 takes 10 + 80 = 90 ms, the one at 12:00:45 only 10 ms. (**calc**, trips only)

Three things are easy to miss. A cache asks only when somebody wants the page: without Mrs. Brandt, the edge would have kept version 17 for hours and asked at the next request. The copy ends at an age of exactly 60 s, not after it, because the rule is *lifetime greater than age*. And at 12:00:41 the browser and the edge both asked with `"17"`, but the edge asked its own question, about its own copy.

Sources: [[1]](#r1)

<a id="pc-16"></a>
## `PC-16` Share of Old Prices
<!-- Price Change |  | How many visitors see the old price, and what a lost Age costs -->
Samu is one visitor. For all of them together a simulation helps: 20,000 people look at the teapot every 20 s on average, 1,000 looks a second through 40 edges. The edges fetched their copies at different moments.

![Three curves after the price change. With Age kept the share of old prices falls in a line to zero at 60 s. With Age lost it's still about 40 % at 60 s and ends before 120 s. With a purge it's gone in the first second](./figures/spread.svg)
*Figure 16: The same 60 s in both caches. Only the header Age decides whether the old price ends after one minute or after two. For the green line browsers keep nothing, and the edges are purged. Computed by spread.py, each point is the mean of two seconds.*

```text
$ python3 spread.py
old prices, % of all looks         0 s    15 s    30 s    45 s    59 s    75 s    90 s   105 s   119 s   old looks     last
edge 60, browser 60, Age kept     98.1    75.2    47.3    23.2     0.0     0.0     0.0     0.0     0.0      29,868   58.8 s
edge 60, browser 60, Age lost     99.5    91.8    75.9    60.0    42.0    21.4    10.3     2.1     0.0      52,942  116.6 s
edge 60, browser 0                98.1    75.2    47.3    23.2     0.0     0.0     0.0     0.0     0.0      29,868   58.8 s
edge 60, browser 0, purge         25.7     0.0     0.0     0.0     0.0     0.0     0.0     0.0     0.0         258    0.2 s
```

By hand, for the first row: at second `s` after the change, the edges that fetched less than 60 − `s` seconds before it still have version 17. That's a straight line from 100 % to 0, so 1,000 × 60 / 2 = 30,000 looks see the old price. The program counts 29,868. (**calc**)

- **A browser cache costs no freshness, if the age is kept.** The first and the third row are the same. The third asks the edge at every look, and the first saves those questions.
- **With the age kept, the longest single lifetime is the limit.** With 30 s at the edge and 90 s in the browser, the same program finds the last old look after 89.3 s, and after 117.1 s if the age is lost. (A smaller run of `spread.py`: 8,000 visitors, a look every 8 s)
- **If the age is lost, the times add up.** The last old look comes 116.6 s after the change, and there are 52,942 of them.
- **A purge ends it nearly at once**, here 0.25 s after the change (set). For comparison, Cloudflare reported in September 2024 a median of 234 ms for the purge of a single file, and of less than 150 ms for purges by tag, host name or prefix. Half of all purges take longer than the median, and a purge that gets lost leaves the 60 s.

**Where the age gets lost.** NGINX is the web server that many shops put in front of their programs, and it can cache. The part of its code that decides about storing (`ngx_http_upstream.c`, version 1.31.11) doesn't contain the name `Age` at all. It neither counts the age of what it receives nor writes one. Its manual adds that the `Date` of the origin isn't passed on, so the browser sees the current time. **Our reading**: a browser behind such a cache always starts a full new lifetime. The cure is `max-age=0, s-maxage=60`: a browser that keeps nothing without asking can't start a new minute.

The same thing happens inside the shop. If the page is made from a [Cache-Aside](../../../system-design/caching-strategies/cache-aside/README.md) copy that lives for 300 s, HTTP knows nothing about it. The response is born with age 0, and the 300 s come on top.

Sources: [[10]](#r10)[[11]](#r11)[[30]](#r30)

<a id="ag-17"></a>
## `AG-17` Age Arithmetic
<!-- Age | To the second | How a cache computes an age when the message itself was slow -->
Samu wrote down "29 minutes old". But how long did it take him to write? A response that's on its way for two seconds grows older by two seconds. The standard gives a cache four times to work with, and a formula that rather guesses too old than too young. Here the edge was slow and needed 2 s:

```text
$ python3 age.py
Samu's browser: Date 11:59:41, Age 29, asked 12:00:10, answered 12:00:12, now 12:00:30
apparent_age           = max(0, 12:00:12 - 11:59:41)  = 31 s
response_delay         = 12:00:12 - 12:00:10          =  2 s
corrected_age_value    = 29 + 2                       = 31 s
corrected_initial_age  = max(31, 31)                  = 31 s
resident_time          = 12:00:30 - 12:00:12          = 18 s
current_age            = 31 + 18                      = 49 s
max-age=60 leaves 11 s
...
```

- **`apparent_age`** compares two clocks, that of the origin (`Date`) and its own. It catches old caches that send no `Age`.
- **`response_delay`** counts the whole time since the request was sent, because nobody knows when in it the response was made.
- **The larger one wins.** Then only the own clock matters: how long has it been lying here?

The check: `Date` says 11:59:41, and at 12:00:30 that's 49 s ago. Both ways agree, so the clocks are right. Chromium 162, the program inside Chrome, computes these same lines in `HttpResponseHeaders::GetCurrentAge`. A cache that trusts everyone before it may leave the first comparison out.

Sources: [[1]](#r1)[[7]](#r7)

<a id="ag-18"></a>
## `AG-18` Clock Skew
<!-- Age |  | Why a shop's clock that is 90 s slow switches all browser caches off -->
If the clock in the station is slow, every fresh sheet looks old. The formula above contains the clock of the origin, so a wrong one has an effect, but only in one direction:

```text
$ python3 age.py
...
shop's clock   age on arrival   left of max-age=60
  -90 s          90 s              0 s
  -30 s          30 s             30 s
   +0 s           0 s             60 s
  +90 s           0 s             60 s
```

**A clock that's 90 s behind** gives every response an apparent age of 90 s. With `max-age=60` it's stale when it arrives. Nothing breaks, no error appears. Browsers just ask every time, also after each 304, because that has the same wrong date. So do edges that follow the formula. (NGINX doesn't: it counts `max-age` from the moment when the response arrived.) What you notice is a hit ratio near zero, only for the answers of the server with the bad clock.

**A clock that's ahead** does nothing here, because a negative age counts as 0. `Expires` is safe too: caches subtract `Date` from it, and both come from the same wrong clock. What fails is a server that sends an `Expires` from its own clock and gets its `Date` from another machine in front of it.

The visitor's own clock counts in the same formula. A phone that's 90 s fast sees every response as 90 s old. (**calc** by age.py)

Sources: [[1]](#r1)[[7]](#r7)

<a id="ag-19"></a>
## `AG-19` Heuristic Freshness
<!-- Age |  | What each cache guesses when you say nothing -->
A sheet without "good for" hangs on the wall. How long do you believe it? The standard lets a cache guess, and names a tenth of the time since the last change as typical. A page that hasn't changed for ten days will probably hold for one more.

The same question to six programs: a page (HTML, status 200) comes without `Cache-Control` and `Expires`. It was changed ten days ago, says `Last-Modified`. How long is it kept?

| Program | Kept for | Rule |
|---|---|---|
| Chromium 162 | 1 day | a tenth, without a limit |
| Firefox | 1 day | a tenth, at most one week |
| NGINX 1.31.11 as a cache | not at all | needs `proxy_cache_valid`, which has no default |
| Varnish 8.0.0 | 120 s, and up to 10 s more while it fetches | fixed: `default_ttl` and `default_grace` |
| Fastly | 120 s | fixed |
| Cloudflare | not at all, but a `.jpg` or `.pdf` for 120 minutes | by the ending of the name. HTML and JSON aren't cached by default |

Six programs, three answers: a day, two minutes, not at all. That's why every response needs a rule of its own. The guess also explains an old riddle: you upload a new version of a page that hadn't changed for ten months, and some visitors see the old one for up to 30 days in Chrome. (**calc**: a tenth of 300 days)

**The guess for a redirect is worse.** A *redirect* is an answer that says "look over there". Without `max-age` and `Expires`, Chromium keeps the permanent ones (301, 308), and 300 and 410, with the lifetime `TimeDelta::Max()`: until the cache is cleared or needs the room. The tenth holds only for 200, 203 and 206. Send `Cache-Control: max-age=3600` with every 301 until you're sure. A [URL shortener](../../../system-design/easy-system-problems/design-a-url-shortener/README.md) lives from this difference.

Sources: [[1]](#r1)[[7]](#r7)[[9]](#r9)[[10]](#r10)[[13]](#r13)[[15]](#r15)[[16]](#r16)[[17]](#r17)

<a id="va-20"></a>
## `VA-20` 200 & 304 on the Wire
<!-- Validation | Still 17? | A real answer from GitHub and the same question asked again -->
Here is Ylva's question between two real programs. On 24 December 2026 (UTC) this page asked GitHub's public API for a project, and then again with the ETag of the first answer. The request:

```http
GET /repos/octocat/Hello-World HTTP/1.1
Host: api.github.com
If-None-Match: W/"145c32174b9d3977549ea959ed1e0fc7d841dac8728d38253c486a4951298438"
```

The answer, without 19 lines about security, limits and the server:

```http
HTTP/1.1 304 Not Modified
Date: Thu, 24 Dec 2026 02:05:25 GMT
Cache-Control: public, max-age=60, s-maxage=60
Vary: Accept,Accept-Encoding, Accept, X-Requested-With
ETag: W/"145c32174b9d3977549ea959ed1e0fc7d841dac8728d38253c486a4951298438"
Last-Modified: Thu, 24 Dec 2026 01:15:27 GMT
X-RateLimit-Remaining: 51
```

- **The first answer** had the same lines, with the status `200 OK`, and one more: `Content-Length: 5107`. Then came 5,107 bytes of JSON.
- **The headers are sent both times.** With the 200 they're 1,299 bytes, with the 304 22 fewer. So it takes 1,277 instead of 1,299 + 5,107 = 6,406 bytes, 80 % less. For a body of 37 bytes such headers would eat the whole gain. (**calc**, before encryption, without one line that names a place)
- **`W/`** marks a weak ETag. [Two topics on](#va-22) it matters.
- **64 hexadecimal digits** are 256 bits, the size of a SHA-256 hash. What GitHub puts into it isn't public in that answer.
- **What a 304 has to repeat**: `Date`, `ETag`, `Vary`, `Cache-Control`, `Expires` and `Content-Location`, each if the 200 would have had it. The cache writes them over the old ones. A 304 without `Cache-Control` leaves the old rule in force.
- **`X-RateLimit-Remaining`**: GitHub counts requests. A 304 is free of charge there, but only if the request was signed in. This one wasn't.

Sources: [[2]](#r2)[[20]](#r20)[[21]](#r21)

<a id="va-21"></a>
## `VA-21` Making an ETag
<!-- Validation |  | Four ways to make one, and which of them fail on two servers -->
Dr. Moen numbers his sheets. If two stations numbered theirs separately, "still 17?" would be answered with "no" half of the time, although nothing has changed. Web servers do the same if the mark contains something that belongs to one machine.

The program makes ETags in four ways from real files. It asks: do two servers with equal files agree? Does the tag survive a release that copies the same file again? And does it notice a change within the same second?

```text
$ python3 etags.py
ETag made from         two servers        deployed again     changed in the same second
inode, time and size   DIFFERENT          DIFFERENT          different
time and size          same               DIFFERENT          THE SAME
hash of the gzip       DIFFERENT          DIFFERENT          different
hash of the content    same               same               different
```

- **The inode** is the number that a disk gives to a file. It's different on every server. Behind a load balancer (a program that spreads requests over servers) with two of them, about half of the questions reach the other one and get a full 200. Apache had it in its default up to version 2.3.14, today it's `MTime Size`.
- **Time and size** is also what NGINX uses: `"%xT-%xO"` in its source, both in hexadecimal. A release that touches every file makes all visitors fetch everything again, and a price that changes from 6500 to 5900 within one second keeps the old tag, because the size is the same.
- **A hash of the compressed bytes** looks thorough. But the gzip format has a field for the time, so the same file compressed a second later gives other bytes.
- **A hash of the content** passes all three. It costs reading the whole content.
- **A version number from the database**, such as Orchard's `"17"`, passes too, and is the cheapest. The condition: *everything* on the page has to raise it. A page that also shows the stock needs that in its mark, and a release that changes the format needs a piece for that as well: `"17-r42"`.

Sources: [[12]](#r12)[[18]](#r18)

<a id="va-22"></a>
## `VA-22` Weak & Strong ETags
<!-- Validation |  | What W/ means, and why compression changes a mark -->
Is a sheet written in blue ink still number 17? For the weather it is. For somebody who wants to cut it in half and glue it to half of another copy it isn't. A **strong** ETag stands for the exact bytes. A **weak** one, `W/"17"`, promises only the same meaning.

| Copy | Origin | For `If-None-Match` (weak comparison) | For `If-Match` and parts of a file (strong) |
|---|---|---|---|
| `"17"` | `"17"` | same | same |
| `W/"17"` | `"17"` | same | different |
| `W/"17"` | `W/"17"` | same | different |
| `W/"17"` | `W/"18"` | different | different |

The question may hold a list, and each mark in it is compared like this. `If-None-Match: *` means "any version at all". It's made for changes: a `PUT` with it only succeeds if there's nothing yet.

For caches a weak one is as good as a strong one. It fails when a broken download is continued, and when somebody wants to protect a change.

**Compression is where this bites.** The gzip version of a page has other bytes than the plain one, so they may not share a strong mark. The two big web servers solve that in different ways:

- **NGINX** turns `"17"` into `W/"17"` when it compresses. 304 keeps working, `If-Match` doesn't any more.
- **Apache** appends the method: `"17-gzip"`. The origin's program has never heard of `"17-gzip"`, so it says 200 every time. The manual says so itself: the default "prevents serving HTTP Not Modified (304) responses to conditional requests for compressed content". Since 2.4.58 `DeflateAlterETag` can change it.

**The older mark is a date.** `Last-Modified` goes back as `If-Modified-Since`. It counts whole seconds, so a second change within the same second stays invisible, and a file copied again looks new. If a request has both, `If-None-Match` wins. Send both all the same: `Last-Modified` also feeds the guess of [Heuristic Freshness](#ag-19), and tells people something.

Sources: [[2]](#r2)[[12]](#r12)[[19]](#r19)

<a id="va-23"></a>
## `VA-23` Cost of a 304
<!-- Validation |  | What it saves in bytes, time and work, and when it saves nothing -->
On the radio the short question saved nearly three minutes. On the internet it depends on the size. On a connection that has just been opened, the server may send 14,600 bytes and has to wait a round trip before it sends twice as much (that's TCP's *slow start*). So a small page arrives in one round trip, just like a 304.

![Time over the size of the page. The 304 stays at 80 ms. The full answer is just as fast up to 14 kB, then climbs in steps: 164 ms for 100 orders, over 700 ms for 1,000 kB. The own copy takes no trip](./figures/rounds.svg)
*Figure 17: Below 14 kB a 304 saves hardly any time. Only the copy that isn't asked about saves the trip. Computed by rounds.py, for the first request on a connection to the origin that's already open, 80 ms round trip, 50 Mbit/s.*

```text
$ python3 rounds.py
body            200, whole      304      304 saves
one product             80.1 ms    80.0 ms     0.0 ms   0.0 %
GitHub's repository     80.9 ms    80.0 ms     0.8 ms   1.0 %
14 kB page              82.3 ms    80.0 ms     2.2 ms   2.7 %
100 orders             164.2 ms    80.0 ms    84.2 ms  51.3 %
script                 352.0 ms    80.0 ms   272.0 ms  77.3 %
photo                  720.0 ms    80.0 ms   640.0 ms  88.9 %
100 orders, and the connection has to be opened first: 324.2 ms and 240.0 ms, 304 saves 26.0 %
```

The row of 100 orders by hand: 300 bytes of headers and 26,210 of body are 26,510. The first 14,600 aren't enough, 14,600 + 29,200 are, so two round trips = 160 ms. 26,510 bytes at 50 Mbit/s take 4.2 ms more. (**calc**) If the connection has to be opened first, two more round trips come before both answers, one for TCP and one for the encryption (TLS 1.3). A browser that was here before can sometimes send its request along with the first message of the encryption (*0-RTT*), and saves the second. That's the last line: the 304 still saves 84 ms, but they're only a quarter of the whole. On a connection that has been busy for a while the window is larger, and then even these 84 ms shrink to about 4.

**And the origin's work?** It depends on how the ETag is made. A server that builds the page, hashes it and then says "304" has done everything except sending. The program below measures a real server with a small database: 100,000 orders, a page of 100 of them with their items.

```text
$ python3 bench.py
answer                 headers      body   work in the server, median of 1,500
200, whole page          175 B   26,210 B     887.1 us
304, tag is a hash       162 B        0 B     888.1 us
304, tag is a version    148 B        0 B       7.6 us
```

If the tag is a hash, the 304 costs the server as much as the 200. If it's a version that can be read alone, it costs less than a hundredth. Frameworks that add ETags by themselves usually hash the finished response: they save the network, not the database. The times hold for this toy with its data in memory, but the proportion is the point.

Sources: [[29]](#r29)[[37]](#r37)

<a id="st-24"></a>
## `ST-24` Storable Responses
<!-- Storing | May I keep it? | What a cache checks before it keeps anything -->
Before Ylva pins something up, she reads whom it's for. A cache has a list of its own, and one "no" is enough:

| The cache asks | Yes, go on | No, don't keep it |
|---|---|---|
| Do I understand the method? | GET, HEAD (the same without a body) | PUT, DELETE |
| Is the status final? | 200, 404, 500 | 103 (a hint before the answer) |
| Is it free of `no-store`? | `max-age=60` | `no-store` |
| Only a shared cache: is it free of `private`? | `public` | `private` |
| Only a shared cache: was the request free of `Authorization`, or does a word allow it? | `s-maxage=60` | `max-age=60` alone, see the next topic |
| Does something say how long, or that it may be kept? | `max-age`, `s-maxage`, `Expires`, `public`, or a status for which guessing is allowed: 200, 301, 404, 410 | 302 or 500 without any rule |

**A POST is the odd case.** The standard lets a cache keep the answer only if it says how long, and if its `Content-Location` names the same address. Then it serves a later GET, never another POST. By default NGINX keeps only GET and HEAD, and Cloudflare only GET.

**A 404 can be kept.** Cloudflare keeps one without a rule for 3 minutes, if the ending of the name is on its list. If somebody opens `/static/new-teapot.jpg` just before the picture is uploaded, that edge may say "not found" for three minutes more. [Negative Caching](../../../system-design/cache-operations/negative-caching/README.md) uses the same thing on purpose.

**A 500 with `max-age=60`** is kept as well, because an explicit rule is enough. It happens when a program sets the header first and fails afterwards. Set the rule at the end, when the status is known.

Sources: [[1]](#r1)[[2]](#r2)[[10]](#r10)[[15]](#r15)[[16]](#r16)

<a id="st-25"></a>
## `ST-25` Authorization & Shared Caches
<!-- Storing |  | When a response to a signed-in customer may lie at the edge -->
The page `/v1/me/orders` is the same path for everybody and has other content for each. The edge finds copies by path. So if it keeps one, the next customer gets the orders of the one before. Three walls stand against that, and it's worth knowing which of your programs has which.

- **The standard**: `Authorization` is the header in which a program shows who it is, for example with a token. A request that has it makes the response private, unless it says `public`, `s-maxage` or `must-revalidate`.
- **A cookie isn't mentioned there.** Most websites recognize their customers by a [cookie](../cookies/README.md), and for the standard that's a header like any other. Many caches add a rule of their own.
- **Your own `private`** is the only wall that doesn't depend on which cache is in between.

| What the origin sends | NGINX 1.31.11 | Varnish 8.0.0, built-in rules | Cloudflare, default |
|---|---|---|---|
| `private` or `no-store` | not kept | not kept | not kept |
| `no-cache` alone | not kept | not kept | not looked up for this page. A file that it does look up is kept, and asked about every time |
| `Set-Cookie`, whatever else it says | not kept | not kept | not kept |
| `max-age=60`, request with `Authorization` | **kept** | passed through | not looked up for this page |
| `max-age=60`, request with a cookie | **kept** | passed through | not looked up for this page |

NGINX decides by the response alone: the code that stores doesn't contain the name `Authorization`, and its default key is made of scheme, host and address. (**Our reading** of the source and the manual, not run here.) So an API behind such a cache that sends `max-age=60` without `private` shows one customer's data to the next.

**Three ways to open the door by accident:**

1. `public` as a default for all responses. It cancels the protection of `Authorization`.
2. `s-maxage` copied from the product page to an API. It's a permission as well.
3. A setting that overrules the origin: `proxy_ignore_headers Cache-Control Set-Cookie` in NGINX, "cache everything" with an edge lifetime in a CDN. What that does to customers is told in [Steam's case](#rc-30), though Valve didn't say which setting it was.

A test finds all three. Ask for the page as customer A, then as customer B, then without signing in, always through the edge. Compare the bodies, and run it after every change of the CDN's rules.

Sources: [[1]](#r1)[[10]](#r10)[[11]](#r11)[[14]](#r14)[[15]](#r15)[[32]](#r32)

<a id="st-26"></a>
## `ST-26` Cache Deception & Poisoning
<!-- Storing |  | Two attacks that turn a shared cache against its visitors -->
Somebody slips Ylva a note: "Weather for the ridge", and inside is Mrs. Brandt's message. Or a joker makes the station read out a wrong sheet, and she pins it up for everyone. Both work without breaking into anything, because a cache decides by the outside.

| | Deception | Poisoning |
|---|---|---|
| The request | the attacker sends Mrs. Brandt a link to `/v1/me/orders/x.jpg` | the attacker sends `X-Forwarded-Host: evil.example` with a normal path |
| What the origin does | ignores the rest of the path and sends her orders | builds links in the page from that header |
| What the edge does | sees `.jpg` and keeps it for everybody | keeps the page. The header isn't in the cache key |
| Who's harmed | Mrs. Brandt: the attacker opens the same address | every visitor of that page |
| Cure | an edge that obeys `private`, 404 for unknown paths, an edge that compares the ending with the `Content-Type` | don't read such headers at all. Else throw them away at the edge, or put them into the key |
| Published by | Omer Gil, 2017, with PayPal as the example: account pages under names like `/myaccount/home/stylesheet.css` | James Kettle, 2018. On Red Hat's homepage this very header ended up in a link |

**Deception** needs an edge that decides by endings and an origin that's generous with paths. Cloudflare describes the same attack with a picture and offers a rule against it, "Cache Deception Armor", which compares ending and content. Its manual warns that a `Cache-Control` from the origin or a lifetime set for the edge may override that protection. And `private` helps only as long as no edge rule overrules it.

**Poisoning** needs a header that changes the response and isn't in the key. Look for every one of them. `Vary` puts a header into the key, but [not every edge obeys it](#ch-11).

[Break It](#by-38) runs both attacks against the small cache of this page, and each cure. [Edge Cache Keys & Purging](../../../networking/proxies-cdns/edge-cache-keys-purging/README.md) goes deeper.

Sources: [[34]](#r34)[[35]](#r35)[[36]](#r36)

<a id="rq-27"></a>
## `RQ-27` Reload & Request Directives
<!-- Requests | What the visitor sends | What the reload button really sends, and who listens -->
Samu can ask Ylva: "Please call the valley, even if your sheet is still good." Requests can carry `Cache-Control` too. A browser writes it when somebody presses reload:

| Action in Chromium | The page itself | Pictures and programs in it |
|---|---|---|
| Open a link | no directive, own copy if fresh | own copies if fresh |
| Reload | `Cache-Control: max-age=0` with the ETag: usually a 304 | own copies if fresh |
| Reload past the cache (Shift) | `Cache-Control: no-cache` and `Pragma: no-cache`, no ETag: always a 200 | the same |

- **The right column of the second row is new since 2017.** Before that, a reload asked about every picture. [Facebook's case](#rc-31) tells why it changed.
- **For a shared cache these are requests, not orders.** The standard calls them advisory. If every visitor could force the edge to ask the origin, a thousand people with a held-down key could bring a shop down. So "I pressed reload" doesn't prove that the edge has the new version.
- **A program can say it too**, with the second argument of `fetch`. The edge isn't obliged to care.

| `fetch(url, {cache: ...})` | Looks into the browser's cache? | Keeps the answer? |
|---|---|---|
| `"default"` | yes, like opening a link | yes |
| `"no-cache"` | asks with the ETag, even if the copy is fresh | yes |
| `"reload"` | no, and sends `Cache-Control: no-cache` | yes, in place of the old copy |
| `"no-store"` | no, and sends `Cache-Control: no-cache` | no, and an old copy stays where it is |

Sources: [[1]](#r1)[[8]](#r8)[[24]](#r24)[[39]](#r39)[[40]](#r40)

<a id="cb-28"></a>
## `CB-28` Unsafe-Method Invalidation
<!-- Calling Back | Taking it down | Which copies a PUT removes, and which it can't reach -->
When a hiker brings the new sheet up from the valley himself, Ylva sees it and takes the old one down. The next hut hears nothing. The standard asks the same of a cache: if a PUT, POST, PATCH or DELETE for a path goes through it and doesn't end with an error, it has to drop its copies of that path.

[Step 5](#by-37) of the program shows how far that goes. The price tool sends its PUT through Zurich:

| Copy of the old price | After the PUT | Until |
|---|---|---|
| Zurich, the same path | dropped, if the edge keeps to the standard | at once |
| the browser that sent the PUT | dropped. Chromium does it for PUT, PATCH and DELETE | at once |
| Vienna and 38 more edges | stays | its time is over, or a purge |
| Samu's browser | stays | its time is over |
| other paths with this price: the list of teapots, the search | stay, everywhere | their time is over, or a purge |

**Not every edge does it.** NGINX lets a PUT pass its cache by, and the copy stays. So do the built-in rules of Varnish. (**Our reading** of both sources, not run here)

For the last row the cache would have to know which pages show the price. Names for groups of pages, *cache tags*, solve that: [Cache Invalidation](../../../system-design/cache-operations/cache-invalidation/README.md#dt-12).

So at best this rule makes sure that *you* see your own change. For everyone else it's no more than luck.

Sources: [[1]](#r1)[[11]](#r11)[[14]](#r14)[[40]](#r40)

<a id="cb-29"></a>
## `CB-29` Irrevocable Responses
<!-- Calling Back |  | How a wrong lifetime outlives its repair, and the few ways out -->
Three hikers went home with a sheet that says "good for a year". Suppose that Orchard sends the teapot page with `max-age=31536000` for ten minutes by mistake. At 1,000 requests a second that's up to 600,000 answers. The repair takes a minute, and afterwards every new answer is right. The old copies stay in browsers for up to a year, because a fresh copy is never asked about.

| Way out | Reaches | Doesn't help |
|---|---|---|
| Purge the edge | all 40 edges | any browser |
| Give the thing a new address | everybody who gets the new address from a page that's still asked about | people with the old page or a bookmark |
| `Clear-Site-Data: "cache"` on another response of the same site | browsers that make any request to this site. Known since Chrome 61 (with known faults, among them pages that hang for seconds), Safari 17, Firefox 138 | browsers that show the stale page without asking for anything |
| A program on another page that calls `fetch(url, {cache: "reload"})` | the copy of this one address, for visitors of that page | everyone else |
| Wait | everybody | you |

None of them reaches everybody. The lessons come before the mistake:

- **Raise a lifetime in steps**: a minute, an hour, a day, a week. A mistake then costs as much as the last step.
- **A year only for names with a hash.** Then a wrong file is replaced by a new name.
- **A purge first changes the origin, then empties the edge.** In the other order a visitor between the two brings the old version back. That's [the old plate in the second town](../../../system-design/cache-operations/cache-invalidation/README.md#id-03).

Sources: [[1]](#r1)[[27]](#r27)[[31]](#r31)

<a id="rc-30"></a>
## `RC-30` Steam, 25 December 2015
<!-- Real Cases | It happened | How a rule against an attack showed people the account pages of others -->
**What people saw.** On Christmas Day, visitors of the Steam Store got pages that had been made for other users: the front page in the wrong language, or the account page of somebody else. Some pages held a billing address, the last four digits of a phone number, the purchase history, the last two digits of a credit card number or an email address.

**What happened inside.** Valve, the company behind Steam, told it five days later. An attack had flooded the store with requests, and traffic was 2,000 % above the average of the Steam Sale. A partner that runs web caches for Valve put rules in place to keep the load away from the store's servers. During a second wave of the attack a second caching configuration was deployed.

```mermaid
sequenceDiagram
  participant A as Customer A
  participant E as Cache of<br/>the partner
  participant S as Steam Store
  participant B as Customer B
  A->>E: my account page, signed in
  E->>S: nothing stored, please answer
  S-->>E: page of A
  Note over E: second configuration:<br/>also keeps pages of<br/>signed-in users
  E-->>A: page of A
  B->>E: my account page, signed in
  E-->>B: page of A, from the copy
```
*Figure 18: Our drawing of what the statement describes. The path is the same for both, and the cache finds copies by path.*

**The cause.** In Valve's words the second configuration "incorrectly cached web traffic for authenticated users". Which rule or header it was isn't in the statement.

**How large.** Between 11:50 and 13:20 Pacific time, 90 minutes, store page requests for about 34,000 users "may have been returned and seen by other users". Those are the users whose data was in such requests, not the number of people who saw it. Full card numbers and passwords weren't in the pages, and nobody could buy anything in another name.

**What was changed.** The store was shut down, a new configuration was deployed, and it came back only when all partner servers had it and all copies at the edge were purged. Valve announced that it would look for the affected users together with the partner and improve how caching rules are set.

**Our lesson from it**: a cache may never overrule `private`, and a new edge rule is tested [with two customers](#st-25) before it goes out, above all in a hurry.

*In the hut: on the busiest day a helper was told to pin up everything, and the envelopes went on the wall as well.*

Sources: [[23]](#r23)

<a id="rc-31"></a>
## `RC-31` Facebook, 2014 to 2017
<!-- Real Cases |  | How 60 % of all file requests turned out to be a useless question -->
**What they saw.** In 2014 Facebook looked at the requests for its static files, such as pictures and programs. 60 % of them ended with a 304. All those files had names made from their content. So the answer to "still the same?" was always yes, and none of these questions had been needed.

**What happened inside.** The copies were fresh. The browsers asked all the same. Chrome did it more than others: 63 % of its requests were such questions.

![Two bars. Before the first repair 63 % of Chrome's requests to Facebook were conditional, after it 24 %](./figures/facebook.svg)
*Figure 19: One condition in the browser's code was behind most of the questions. Source: Facebook's report [[24]](#r24).*

**The causes**, one after the other:

1. Chrome asked about every file of a page that was the answer to a POST. The login at Facebook is one. After the repair 63 % became 24 %.
2. Chrome treated it as a reload when somebody opened the same address again. The repair changed little.
3. The reload button asked about every file. Facebook's figures said that most people never press it, but those who did caused a request per file.

**What was changed.** Chrome now asks only about the page itself on a reload and takes the files from its cache if they're fresh. Firefox kept the button as it was and added a word instead: `Cache-Control: immutable`. Together the changes took 60 % of the requests for static files away from Facebook's servers. In a test of the Chrome team, for phones on 3G over all websites, the slow reloads became 1.6 s faster: that's by how much the 90th percentile fell, the time that nine of ten reloads stay below.

**The rule behind it**: [a name that contains the hash](#ch-10) makes every question about it superfluous. Look at the share of 304 in your own logs. If the files have hashes in their names, it should be close to zero.

*In the hut: hikers called the valley about a printed map with the edition on its cover, and every time heard "yes, that's still the same edition".*

Sources: [[24]](#r24)[[26]](#r26)

<a id="rc-32"></a>
## `RC-32` Twilio, 19 July 2020
<!-- Real Cases |  | How a manipulated file could live on for a day after its repair -->
**What people saw.** Customers of Twilio build telephone and chat services, and load a program of Twilio into their web pages from its address, `taskrouter.min.js`, version 1.20. For some hours that program did something extra: it made the visitor's browser load an unknown address.

**What happened inside.** The files lay in a store at Amazon. The permission for this one folder let anybody on the internet read *and write*. At 13:12 Pacific time a stranger put a changed version there. Twilio was alerted at about 21:20 and put the right file back at about 22:30.

![A time line. The wrong file was on Twilio's site from 13:12 to 22:30, for 9 hours and 18 minutes. Copies may have lived in the CDN and in browsers until 22:30 on the next day](./figures/twilio.svg)
*Figure 20: The copies could outlive the repair by more than twice the time that the file had been on the site. Times from Twilio's report.*

**The cause** of the attack was the open permission. The write access hadn't been there at first: it was added five months after the folder, while somebody looked for a fault in a build system. Why the effect could last longer has another reason. The report says that the changed version "may have been available on our CDN or cached by user browsers for up to 24 hours after we replaced it". The address was the same before and after, so nothing told a browser that its copy was a bad one.

**What was changed.** The file and the permission were repaired the same evening. For later Twilio announced: files only through its CDNs, an alarm for changes of permissions, and a way for customers to check that a file is the right one. Whether the CDN was purged isn't in the report.

**Our reading**: two habits shorten such a day. A lifetime of an hour for a file whose name stays the same. And a hash of the file in the page that loads it:

```html
<script src="https://cdn.example/sdk-1.20.min.js" integrity="sha384-..." crossorigin="anonymous"></script>
```

The browser computes the hash itself and refuses a file that doesn't fit. Two accidents are common. Without `crossorigin`, or if the other server doesn't send `Access-Control-Allow-Origin`, the browser refuses the right file too. And the hash fits one content only, so whoever changes the file under the same name breaks every page that names the old hash.

*In the hut: somebody slipped into the station and changed the sheet. It was corrected the same evening, and the wrong copies were in rucksacks until the next.*

Sources: [[25]](#r25)[[33]](#r33)

# Build your own
A cache in five small files, with nothing but Python 3.9 or later. Save them all in one folder, because each file imports the ones before and adds one idea. The clock is turned by hand, so every run prints the same.

<a id="by-33"></a>
## `BY-33` Wall That Believes the Sheet
<!-- Build Your Own | Step 1 | A cache in 15 lines that obeys max-age -->
The smallest thing that works: an origin that counts how often it's asked, and a cache that keeps an answer as long as the answer says.

```python
"""Step 1: a cache that believes what the sheet says about itself."""
PATH = "/v1/products/TEAPOT-03"

class Clock:                                # we turn it by hand, so every run is the same
    now = 11 * 3600 + 58 * 60 + 40          # 11:58:40 in seconds

def hms(t):
    return "%d:%02d:%02d" % (t // 3600, t // 60 % 60, t % 60)

class Answer:
    def __init__(self, status, headers, body=""):
        self.status, self.headers, self.body = status, headers, body

def rules(answer):                          # "public, max-age=60" becomes {"public": True, "max-age": 60}
    found = {}
    for word in answer.headers.get("Cache-Control", "").lower().split(","):
        name, _, value = word.strip().partition("=")
        if name:
            found[name] = int(value) if value.isdigit() else True
    return found

class Origin:                               # the shop's own server: Dr. Moen
    asked = 0
    def get(self, path, headers):
        self.asked += 1
        return Answer(200, {"Cache-Control": "public, max-age=60"}, '{"sku":"TEAPOT-03","unit_price":6500}')

class Cache:                                # the wall of the hut
    def __init__(self, behind):
        self.behind, self.copies = behind, {}

    def get(self, path, headers={}):
        if path in self.copies:
            answer, stored = self.copies[path]
            if Clock.now - stored < rules(answer).get("max-age", 0):
                return answer               # still good: nobody else hears of this request
        answer = self.behind.get(path, headers)
        self.copies[path] = (answer, Clock.now)
        return answer

if __name__ == "__main__":
    origin = Origin()
    wall = Cache(origin)
    print(hms(Clock.now), wall.get(PATH).body)
    for hiker in range(40):
        Clock.now += 1
        wall.get(PATH)
    print(hms(Clock.now), "41 requests, the shop heard", origin.asked)
    Clock.now += 21
    wall.get(PATH)
    print(hms(Clock.now), "42 requests, the shop heard", origin.asked)
```

```text
$ python3 step1.py
11:58:40 {"sku":"TEAPOT-03","unit_price":6500}
11:59:20 41 requests, the shop heard 1
11:59:41 42 requests, the shop heard 2
```

The first line is Ylva's call, then 40 hikers read the wall. At 11:59:41 the copy is 61 s old, and the shop is asked a second time. New here: the lifetime comes from the answer and not from the cache.

<a id="by-34"></a>
## `BY-34` Still Number 17?
<!-- Build Your Own | Step 2 | ETag, If-None-Match and the 304 that renews a copy -->
In step 1 the second call fetched the whole content again. Now the origin puts its version on every answer, and the cache asks about it.

```python
"""Step 2: when the time is up, ask "still number 17?" instead of fetching everything again."""
from step1 import PATH, Answer, Clock, hms, rules

class Origin:
    def __init__(self):
        self.version, self.price, self.log = 17, 6500, []

    def get(self, path, headers):
        tag = '"%d"' % self.version
        head = {"ETag": tag, "Cache-Control": "public, max-age=60"}
        if headers.get("If-None-Match") == tag:
            self.log.append("304")
            return Answer(304, head)        # "yes, still 17": headers only
        self.log.append("200")
        return Answer(200, head, '{"sku":"TEAPOT-03","unit_price":%d}' % self.price)

class Cache:
    def __init__(self, behind):
        self.behind, self.copies = behind, {}

    def age(self, copy):
        answer, stored = copy
        return Clock.now - stored

    def lifetime(self, answer):
        return rules(answer).get("max-age", 0)

    def key(self, path, headers):
        return path

    def lookup(self, path, headers):
        key = self.key(path, headers)
        copy = self.copies.get(key)
        if copy and self.age(copy) < self.lifetime(copy[0]):
            return copy
        headers = {name: value for name, value in headers.items() if name != "If-None-Match"}
        if copy:                            # our own question, not that of whoever asked us
            headers["If-None-Match"] = copy[0].headers["ETag"]
        answer = self.behind.get(path, headers)
        if answer.status == 304:            # the old body, the new headers, a new hour
            answer = Answer(200, {**copy[0].headers, **answer.headers}, copy[0].body)
        self.copies[key] = (answer, Clock.now)
        return self.copies[key]

    def get(self, path, headers={}):
        return self.lookup(path, headers)[0]

if __name__ == "__main__":
    origin = Origin()
    wall = Cache(origin)
    for wait, what in ((0, "first visitor"), (61, "copy is 61 s old"), (19, "price changes to 59.00"),
                       (41, "copy is 60 s old")):
        Clock.now += wait
        if "price" in what:
            origin.version, origin.price = 18, 5900
        body = wall.get(PATH).body
        print("%s  %-23s %s  shop said so far: %s" % (hms(Clock.now), what, body, " ".join(origin.log)))
```

```text
$ python3 step2.py
11:58:40  first visitor           {"sku":"TEAPOT-03","unit_price":6500}  shop said so far: 200
11:59:41  copy is 61 s old        {"sku":"TEAPOT-03","unit_price":6500}  shop said so far: 200 304
12:00:00  price changes to 59.00  {"sku":"TEAPOT-03","unit_price":6500}  shop said so far: 200 304
12:00:41  copy is 60 s old        {"sku":"TEAPOT-03","unit_price":5900}  shop said so far: 200 304 200
```

The four rows are the hut's: the first call, the question at 13:01, the storm at 13:20 that nobody hears, and "no, 18" at 14:01. `shop said so far` shows what the origin had to send: a body, a 304, and a body again. One thing is simplified: a real origin also accepts a list of marks and `W/"17"`.

<a id="by-35"></a>
## `BY-35` Browser, Edge & Origin
<!-- Build Your Own | Step 3 | Two caches in a row that pass the age on -->
A cache is asked like an origin and asks like a browser. So two of them can stand behind each other without any change, if the second one knows how old the copy already was.

```python
"""Step 3: the browser is a cache too. Every copy tells how old it already is."""
from step1 import PATH, Answer, Clock, hms
from step2 import Cache as Step2, Origin

class Cache(Step2):
    def __init__(self, behind, name):
        super().__init__(behind)
        self.name, self.trace = name, []

    def age(self, copy):                    # new: the age that it brought along counts
        answer, stored = copy
        return answer.headers.get("Age", 0) + Clock.now - stored

    def get(self, path, headers={}):
        had = self.copies.get(self.key(path, headers))
        copy = self.lookup(path, headers)
        answer = copy[0]
        word = "has it" if copy is had else "asks" if had else "empty"
        self.trace.append("%s %s" % (self.name, word))
        head = {**answer.headers, "Age": self.age(copy)}
        if headers.get("If-None-Match") == head["ETag"]:
            return Answer(304, head)        # new: a cache answers "still 17" itself
        return Answer(200, head, answer.body)

def shop():
    origin = Origin()
    edge = Cache(origin, "edge")
    return origin, edge, Cache(edge, "Samu"), Cache(edge, "Brandt")

def day(origin, edge, samu, brandt):
    noon = 12 * 3600
    for at, who in ((-80, brandt), (-19, brandt), (0, None), (10, samu), (30, samu), (41, brandt), (45, samu)):
        Clock.now = noon + at
        if who is None:
            origin.version, origin.price = 18, 5900
            print(hms(Clock.now), " the price is 59.00 now")
            continue
        for cache in (edge, samu, brandt):
            cache.trace.clear()
        origin.log.clear()
        answer = who.get(PATH)
        way = who.trace + edge.trace + ["shop says " + s for s in origin.log]
        left = who.lifetime(answer) - answer.headers["Age"]
        print("%s  %-6s reads %s  age %2d, %2d s left  %s" % (
            hms(Clock.now), who.name, answer.body[-5:-1], answer.headers["Age"], left, ", ".join(way)))

if __name__ == "__main__":
    day(*shop())
```

```text
$ python3 step3.py
11:58:40  Brandt reads 6500  age  0, 60 s left  Brandt empty, edge empty, shop says 200
11:59:41  Brandt reads 6500  age  0, 60 s left  Brandt asks, edge asks, shop says 304
12:00:00  the price is 59.00 now
12:00:10  Samu   reads 6500  age 29, 31 s left  Samu empty, edge has it
12:00:30  Samu   reads 6500  age 49, 11 s left  Samu has it
12:00:41  Brandt reads 5900  age  0, 60 s left  Brandt asks, edge asks, shop says 200
12:00:45  Samu   reads 5900  age  4, 56 s left  Samu asks, edge has it
```

This is the slow motion of [Level 3](#pc-15). Read the line of 12:00:10: age 29, 31 s left. And in the last line the edge has a fresh copy while Samu's is over, so a question that costs 10 ms brings him the new price.

<a id="by-36"></a>
## `BY-36` Who May Keep It
<!-- Build Your Own | Step 4 | private, no-cache, no-store and s-maxage in one table -->
Until now both caches kept everything. The next file teaches them the difference between a wall and a notebook.

```python
"""Step 4: who may keep it? A shared cache and a private one read the same words differently."""
from step1 import Answer, Clock, rules
from step3 import Cache as Step3

class Cache(Step3):
    def __init__(self, behind, name, shared):
        super().__init__(behind, name)
        self.shared = shared

    def may_keep(self, request, answer):
        say = rules(answer)
        if answer.status != 200 or "no-store" in say:
            return False
        if self.shared and "private" in say:
            return False
        if self.shared and "Authorization" in request:      # somebody is signed in
            return "public" in say or "s-maxage" in say or "must-revalidate" in say
        return True

    def lifetime(self, answer):
        say = rules(answer)
        if "no-cache" in say:
            return 0                                        # keep it, but ask every time
        if self.shared and "s-maxage" in say:
            return say["s-maxage"]
        return say.get("max-age", 0)

    def lookup(self, path, request):
        found = super().lookup(path, request)
        if not self.may_keep(request, found[0]):
            self.copies.pop(self.key(path, request), None)
        return found

class Pages:                                # an origin that sends one body with any rule
    def __init__(self, rule):
        self.rule, self.asked = rule, 0

    def get(self, path, request):
        self.asked += 1
        same = request.get("If-None-Match") == '"1"'
        head = {"ETag": '"1"', "Cache-Control": self.rule}
        return Answer(304, head) if same else Answer(200, head, "body")

def tries(rule, shared, request):           # two requests, 5 s apart: who had to answer the second one?
    origin = Pages(rule)
    cache = Cache(origin, "x", shared)
    cache.get("/x", request)
    kept = "/x" in cache.copies
    Clock.now += 5
    cache.get("/x", request)
    return "gone" if not kept else "asks" if origin.asked == 2 else "copy"

if __name__ == "__main__":
    print("%-32s %8s %6s %15s" % ("Cache-Control", "browser", "edge", "edge, signed in"))
    for rule in ("max-age=60", "public, max-age=60", "private, max-age=60", "private, no-cache",
                 "no-cache", "no-store", "public, max-age=0, s-maxage=60"):
        ways = tries(rule, False, {}), tries(rule, True, {}), tries(rule, True, {"Authorization": "Bearer brandt"})
        print("%-32s %8s %6s %15s" % ((rule,) + ways))
```

```text
$ python3 step4.py
Cache-Control                     browser   edge edge, signed in
max-age=60                           copy   copy            gone
public, max-age=60                   copy   copy            copy
private, max-age=60                  copy   gone            gone
private, no-cache                    asks   gone            gone
no-cache                             asks   asks            gone
no-store                             gone   gone            gone
public, max-age=0, s-maxage=60       asks   copy            copy
```

`copy` means that the second request was answered without a question, `asks` that the cache kept a copy but asked, `gone` that it kept nothing. Compare the last two columns: `max-age=60` alone is kept for strangers and not for somebody who's signed in. With `public` or `s-maxage` it's kept for both, and that's the open door of [Authorization & Shared Caches](#st-25).

One thing is simplified. When a real edge keeps nothing, it passes the visitor's `If-None-Match` on, so that the origin can say 304. This one always fetches the whole answer.

<a id="by-37"></a>
## `BY-37` Two Languages and a Purge
<!-- Build Your Own | Step 5 | Vary, a PUT that clears its own way, and the radio call -->
The last file gives a copy a longer key, and it can throw copies away.

```python
"""Step 5: two copies of one address (Vary), and the ways to throw a copy away."""
from step1 import PATH, Answer, Clock, hms
from step2 import Origin as Step2Origin
from step4 import Cache as Step4

class Cache(Step4):
    def __init__(self, behind, name, shared):
        super().__init__(behind, name, shared)
        self.vary = {}                      # path: names of the request headers that matter

    def key(self, path, request):           # new: a copy is found by its address and those headers
        return (path,) + tuple(request.get(name, "") for name in self.vary.get(path, []))

    def lookup(self, path, request):
        before = self.key(path, request)
        found = super().lookup(path, request)
        names = found[0].headers.get("Vary", "").split(",")
        self.vary[path] = [name.strip() for name in names if name.strip()]
        if before in self.copies and before != self.key(path, request):
            self.copies[self.key(path, request)] = self.copies.pop(before)
        return found

    def purge(self, path):                  # new: the radio call "take it down"
        for key in [k for k in self.copies if k[0] == path]:
            del self.copies[key]

    def put(self, path, price):             # new: a change that passes through throws the copies away
        answer = self.behind.put(path, price)
        if answer.status < 400:
            self.purge(path)
        return answer

class Origin(Step2Origin):
    def get(self, path, request):
        answer = super().get(path, request)
        answer.headers.update({"Cache-Control": "public, max-age=0, s-maxage=60", "Vary": "Accept-Language"})
        return answer

    def put(self, path, price):
        self.version, self.price = self.version + 1, price
        return Answer(200, {})

def look(who, language="en"):
    return who.get(PATH, {"Accept-Language": language}).body[-5:-1]

def world():
    origin = Origin()
    zurich, vienna = Cache(origin, "Zurich", True), Cache(origin, "Vienna", True)
    return zurich, vienna, Cache(zurich, "Samu", False), Cache(vienna, "Brandt", False)

if __name__ == "__main__":
    zurich, vienna, samu, brandt = world()
    Clock.now = 12 * 3600 - 19              # 11:59:41
    print("Samu", look(samu), " in German", look(samu, "de"), " Brandt", look(brandt))
    print("Zurich keeps copies for", sorted(key[1] for key in zurich.copies))
    Clock.now = 12 * 3600
    zurich.put(PATH, 5900)                  # the price tool sends its change through Zurich
    print(hms(Clock.now), "after the PUT    Samu", look(samu), " Brandt", look(brandt))
    vienna.purge(PATH)
    print(hms(Clock.now), "after the purge  Samu", look(samu), " Brandt", look(brandt))
```

```text
$ python3 step5.py
Samu 6500  in German 6500  Brandt 6500
Zurich keeps copies for ['de', 'en']
12:00:00 after the PUT    Samu 5900  Brandt 6500
12:00:00 after the purge  Samu 5900  Brandt 5900
```

Zurich keeps one copy per language. After the PUT through Zurich, Samu sees 59.00 and Mrs. Brandt in Vienna still 65.00. The purge reaches Vienna, and because her browser asks at every look (`max-age=0`), she sees the new price at once.

<a id="by-38"></a>
## `BY-38` Break It
<!-- Build Your Own | Break it | How one careless rule at the edge shows Samu somebody else's orders -->
Now the helper of Level 1 takes over the wall: "Pin up everything for 60 seconds." The origin does everything right. It checks the token and sends `private, no-cache`.

```python
"""Break it: a rule "keep everything for 60 s" at the edge, against an attack or a slow evening."""
from step1 import Answer, Clock
from step5 import Cache

class Careless(Cache):                      # the wall that pins up every message
    def may_keep(self, request, answer):
        return answer.status == 200
    def lifetime(self, answer):
        return 60

class Orders:                               # answers each customer with their own page, if they show their token
    def get(self, path, request):
        who = request.get("Authorization")
        if who is None or ("customers" in path and who not in path):
            return Answer(403, {"ETag": '"0"', "Cache-Control": "no-store"}, "not yours")
        return Answer(200, {"ETag": '"%s-1"' % who, "Cache-Control": "private, no-cache"}, "orders of " + who)

def leak(kind, path_of):
    edge = kind(Orders(), "edge", True)
    brandt = edge.get(path_of("Brandt"), {"Authorization": "Brandt"}).body
    Clock.now += 5
    samu = edge.get(path_of("Samu"), {"Authorization": "Samu"}).body
    guess = edge.get(path_of("Brandt"), {"Authorization": "Samu"}).body
    return samu, guess

if __name__ == "__main__":
    one, own = lambda who: "/v1/me/orders", lambda who: "/v1/customers/%s/orders" % who
    for name, kind, path_of in (("rules obeyed, /me/orders", Cache, one),
                                ("keep everything, /me/orders", Careless, one),
                                ("keep everything, /customers/NAME", Careless, own)):
        samu, guess = leak(kind, path_of)
        print("%-34s Samu gets: %-18s Samu at Brandt's address: %s" % (name, samu, guess))
    assert leak(Cache, own) == ("orders of Samu", "not yours")
```

```text
$ python3 break_shared.py
rules obeyed, /me/orders           Samu gets: orders of Samu     Samu at Brandt's address: orders of Samu
keep everything, /me/orders        Samu gets: orders of Brandt   Samu at Brandt's address: orders of Brandt
keep everything, /customers/NAME   Samu gets: orders of Samu     Samu at Brandt's address: orders of Brandt
```

- **First row**: rules obeyed. Both paths are the same here, and each customer gets their own page.
- **Second row**: Samu asks for *his* orders and reads those of Mrs. Brandt. That's what Steam's visitors saw. Which rule caused it there isn't public.
- **Third row**: the name in the path looks like a cure, because Samu now gets his own page. But if he types her address, the edge gives him her page. The origin would have said "not yours", and it was never asked.

So a careful path isn't a protection. The check happens at the origin, and a copy skips it.

**Now somebody attacks.** The two attacks of [Level 3](#st-26), each first without a cure and then with one cure at a time:

```python
"""Break it, part 2: cache deception and cache poisoning, and what each cure does."""
from step1 import Answer, Clock
from step5 import Cache

class ByEnding(Cache):                      # an edge rule: a .jpg is kept for 60 s, whatever the origin says
    def lookup(self, path, request):
        self.path = path
        return super().lookup(path, request)
    def may_keep(self, request, answer):
        return answer.status == 200 and self.path.endswith(".jpg")
    def lifetime(self, answer):
        return 60

class Compares(ByEnding):                   # cure: the content has to be what the ending promises
    def may_keep(self, request, answer):
        return super().may_keep(request, answer) and answer.headers["Content-Type"] == "image/jpeg"

class Orders:                               # generous: ignores what follows /v1/me/orders
    def __init__(self, strict=False):
        self.strict = strict
    def get(self, path, request):
        head = {"ETag": '"1"', "Cache-Control": "private, no-cache", "Content-Type": "application/json"}
        if self.strict and path != "/v1/me/orders":
            return Answer(404, head, "not found")
        if "Authorization" not in request:
            return Answer(401, head, "who are you?")
        return Answer(200, head, "orders of " + request["Authorization"])

class Page:                                 # builds a link from a header that anybody can send
    def __init__(self, vary):
        self.vary = vary
    def get(self, path, request):
        host = request.get("X-Forwarded-Host", "shop.example")
        return Answer(200, {"ETag": '"%s"' % host, "Cache-Control": "public, max-age=60", "Vary": self.vary},
                      "script from " + host)

class Strips(Cache):                        # cure: the edge throws the header away
    def lookup(self, path, request):
        return super().lookup(path, {k: v for k, v in request.items() if k != "X-Forwarded-Host"})

def deception(edge, origin):                # Mrs. Brandt opens the link, then the attacker does, without a token
    wall, link = edge(origin, "edge", True), "/v1/me/orders/x.jpg"
    wall.get(link, {"Authorization": "Brandt"})
    Clock.now += 5
    return wall.get(link).body

def poisoning(edge, origin):                # the attacker asks first, then Samu with a normal request
    wall = edge(origin, "edge", True)
    wall.get("/", {"X-Forwarded-Host": "evil.example"})
    Clock.now += 5
    return wall.get("/").body

if __name__ == "__main__":
    print("deception: what the attacker gets")
    for name, edge, origin, safe in (("edge keeps every .jpg", ByEnding, Orders(), False),
                                     ("edge obeys private", Cache, Orders(), True),
                                     ("origin says 404", ByEnding, Orders(strict=True), True),
                                     ("edge compares Content-Type", Compares, Orders(), True)):
        got = deception(edge, origin)
        print("  %-28s %s" % (name, got))
        assert ("Brandt" not in got) == safe
    print("poisoning: what Samu gets")
    for name, edge, origin, safe in (("header not in the key", Cache, Page(""), False),
                                     ("edge throws it away", Strips, Page(""), True),
                                     ("header in the key (Vary)", Cache, Page("X-Forwarded-Host"), True)):
        got = poisoning(edge, origin)
        print("  %-28s %s" % (name, got))
        assert ("evil" not in got) == safe
```

```text
$ python3 attacks.py
deception: what the attacker gets
  edge keeps every .jpg        orders of Brandt
  edge obeys private           who are you?
  origin says 404              not found
  edge compares Content-Type   who are you?
poisoning: what Samu gets
  header not in the key        script from evil.example
  edge throws it away          script from shop.example
  header in the key (Vary)     script from shop.example
```

In the first line the edge keeps whatever ends in `.jpg`, and somebody without any token reads the orders of Mrs. Brandt. Each of the three cures is enough alone: the origin gets the question itself and refuses. In the second part Samu sends a normal request and gets a page that loads its script from the attacker's address. If the header is thrown away or belongs to the key, he gets the right one.

<a id="by-39"></a>
## `BY-39` Exercises
<!-- Build Your Own | On your own | Four tasks, from a sum by hand to a cache that guesses -->
**1. By hand.** The edge got a response at 10:00:00 with `max-age=300` straight from the origin. At 10:04:00 a browser fetches it from the edge. Which `Age` does it get, until when is its copy fresh, and what does it do at 10:06:00? And what if the rule is `max-age=120, s-maxage=300`?

<details><summary>Answer</summary>

`Age` is 240. 300 − 240 = 60 s are left, so the copy is fresh until 10:05:00. At 10:06:00 it's stale, and the browser asks the edge with `If-None-Match`. The edge's copy ended at 10:05:00 too, so it asks the origin.

With `max-age=120` the browser compares 240 with 120: stale on arrival. It asks the edge at every look. The edge itself may still answer until 10:05:00.
</details>

**2. Lose the age.** Write an edge that deletes the header `Age` from its answers. The edge gets its copy at 11:59:41, the price changes at 12:00:00, and Samu looks every second from 12:00:10 on. When does he see the old price for the last time, with and without `Age`?

<details><summary>Answer</summary>

```python
"""Exercise 2: the edge forgets to say how old its copy is."""
from step1 import PATH, Clock, hms
from step3 import Cache, shop

class Silent(Cache):
    def get(self, path, headers={}):
        answer = super().get(path, headers)
        del answer.headers["Age"]
        return answer

def last_old_look(edge_kind):
    Clock.now = 12 * 3600 - 19                      # 11:59:41, the edge gets its copy
    origin, _, _, _ = shop()
    edge = edge_kind(origin, "edge")
    samu = Cache(edge, "Samu")
    edge.get(PATH)
    Clock.now = 12 * 3600
    origin.version, origin.price = 18, 5900
    last = None
    for second in range(10, 200):                   # Samu looks every second from 12:00:10 on
        Clock.now = 12 * 3600 + second
        if "6500" in samu.get(PATH).body:
            last = Clock.now
    return hms(last)

if __name__ == "__main__":
    print("with Age    ", last_old_look(Cache))
    print("without Age ", last_old_look(Silent))
```

```text
$ python3 ex_lost_age.py
with Age     12:00:40
without Age  12:01:09
```

29 s later: exactly the age that the copy had when he got it, and that nobody told him.
</details>

**3. Don't let anybody wait.** Teach the cache `stale-while-revalidate=30`. Who waits for the origin, and who gets an old price at once?

<details><summary>Answer</summary>

```python
"""Exercise 3: stale-while-revalidate."""
from step1 import PATH, Clock, hms, rules
from step2 import Origin as Step2Origin
from step3 import Cache as Step3

class Origin(Step2Origin):
    def get(self, path, headers):
        answer = super().get(path, headers)
        answer.headers["Cache-Control"] = "public, max-age=60, stale-while-revalidate=30"
        return answer

class Cache(Step3):
    waited = False                                  # did the last visitor wait for the origin?
    def lookup(self, path, headers):
        copy = self.copies.get(path)
        if copy:
            left = self.lifetime(copy[0]) - self.age(copy)
            if -rules(copy[0]).get("stale-while-revalidate", 0) < left <= 0:
                super().lookup(path, headers)       # a real cache does this in the background
                self.waited = False
                return copy                         # and this visitor gets the old one at once
            self.waited = left <= 0
        else:
            self.waited = True
        return super().lookup(path, headers)

if __name__ == "__main__":
    origin = Origin()
    edge = Cache(origin, "edge")
    noon = 12 * 3600
    for at in (-19, 0, 41, 42, 130, 230):
        Clock.now = noon + at
        if at == 0:
            origin.version, origin.price = 18, 5900
            continue
        body = edge.get(PATH).body
        print(hms(Clock.now), body[-5:-1], "waited 80 ms" if edge.waited else "at once")
```

```text
$ python3 ex_revalidate.py
11:59:41 6500 waited 80 ms
12:00:41 6500 at once
12:00:42 5900 at once
12:02:10 5900 at once
12:03:50 5900 waited 80 ms
```

At 12:00:41 the copy is over. The visitor gets the old price at once and sets off the question, and the visitor one second later has the new one. At 12:03:50 the copy has been stale for 40 s, more than 30, so somebody waits again. In a real cache the refreshing runs beside the answer. Here it runs before it, which gives the same prices.
</details>

**4. Guess.** Write the rule of Chromium for responses without `Cache-Control`. What happens to a page that was changed five minutes ago, and to a 301?

<details><summary>Answer</summary>

```python
"""Exercise 4: nobody said how long. Guess like Chromium: a tenth of the time since the last change."""
from step1 import Answer
from step4 import Cache

DAY = 86400

class Guessing(Cache):
    def lifetime(self, answer):
        head = answer.headers
        if "Cache-Control" in head:
            return super().lifetime(answer)
        if "Last-Modified" in head and answer.status in (200, 203, 206):
            return max(0, head["Date"] - head["Last-Modified"]) / 10
        return float("inf") if answer.status in (300, 301, 308, 410) else 0

if __name__ == "__main__":
    browser = Guessing(None, "browser", False)
    for name, status, head in (("page, changed 10 days ago", 200, {"Date": 20 * DAY, "Last-Modified": 10 * DAY}),
                               ("page, changed 5 minutes ago", 200, {"Date": 20 * DAY, "Last-Modified": 20 * DAY - 300}),
                               ("page without any date", 200, {"Date": 20 * DAY}),
                               ("301, changed 10 days ago", 301, {"Date": 20 * DAY, "Last-Modified": 10 * DAY}),
                               ("404, changed 10 days ago", 404, {"Date": 20 * DAY, "Last-Modified": 10 * DAY}),
                               ("301 with max-age=60", 301, {"Date": 20 * DAY, "Cache-Control": "max-age=60"})):
        life = browser.lifetime(Answer(status, head))
        print("%-28s %s" % (name, "kept without end" if life == float("inf") else "kept for %s s" % format(round(life), ",")))
```

```text
$ python3 ex_guess.py
page, changed 10 days ago    kept for 86,400 s
page, changed 5 minutes ago  kept for 30 s
page without any date        kept for 0 s
301, changed 10 days ago     kept without end
404, changed 10 days ago     kept for 0 s
301 with max-age=60          kept for 60 s
```

The page that was changed five minutes ago is kept for 30 s, so right after an upload the guess is harmless. A page that has been quiet for long is the dangerous one. The 301 never ends by itself, even with a date, because the tenth is only for 200, 203 and 206. For the same reason the 404 is asked about every time. Left out here: `Expires` and `must-revalidate`, which change the rule in Chromium too.
</details>

The page's other programs print the tables of Level 2 and 3: `hitratio.py`, `spread.py`, `age.py`, `etags.py`, `rounds.py` and `bench.py`.

# Reference
The errors, the directives, the formulas and the sources, to look up.

<a id="rf-40"></a>
## `RF-40` What People Get Wrong
<!-- Reference | Look it up | Eleven sentences that sound right -->
| People say | In fact |
|---|---|
| "`no-cache` means: don't store" | It means: ask before each use. `no-store` means don't store |
| "Without `Cache-Control` nothing is cached" | Then each cache guesses. Chromium keeps a 301 without an end |
| "60 s at the edge and 60 s in the browser make 120 s" | Only if the age gets lost. With `Age` both copies end after 60 s |
| "A 304 is fast" | It takes one round trip like any small answer. It saves bytes, above all with pages over 14 kB |
| "ETags save the server work" | Not if it builds the page to hash it. In the measurement both cost the same |
| "We can always purge" | The edge, yes. No purge reaches a browser |
| "The customer's name is in the path, so the edge can't mix them up" | It hands the copy to anybody who asks for that path, without checking who it is |
| "Our file comes from a big public CDN, visitors have it already" | Browsers keep copies per website. Chrome has done so since version 86, so the same file is fetched again for each site |
| "`must-revalidate` means ask every time" | It only forbids using the copy after its end, also when the origin is down |
| "With `no-cache` nobody ever sees an old page" | Every load asks. The back button and an open tab may still show the old one |
| "Reload shows whether the new version is out" | It asks the edge, and the edge may answer from its copy |

Sources: [[1]](#r1)[[7]](#r7)[[28]](#r28)

<a id="rf-41"></a>
## `RF-41` Directive Table
<!-- Reference |  | Every directive of a response, its reader and the usual mistake -->
| Directive | Read by | Means | Usual mistake |
|---|---|---|---|
| `max-age=N` | all | fresh until the age is N seconds | a year on a name that stays the same |
| `s-maxage=N` | shared | overrules `max-age` there. Allows keeping answers to signed-in users | copied to an API with personal data |
| `public` | shared | may be kept even with `Authorization` | set for everything by default |
| `private` | shared | don't keep, only the browser may | missing, because "the URL is secret" |
| `no-cache` | all | keep, but ask before each use | taken for `no-store` |
| `no-store` | all | don't keep | used everywhere out of fear, so nothing is ever reused |
| `must-revalidate` | all | never use after the end without asking. Allows keeping with `Authorization` | expected to do something while the copy is fresh |
| `proxy-revalidate` | shared | the same for shared caches only | |
| `immutable` | browser | don't ask on a reload while it's fresh | on a file that does change |
| `stale-while-revalidate=N` | all that know it | may be used N s longer while asking | forgotten in the sum of the ages |
| `stale-if-error=N` | all that know it | may be used N s longer if the origin fails | on balances and stock |
| `no-transform` | every program in between | don't change the content, for example don't shrink pictures | |

In requests `max-age`, `no-cache`, `no-store` and `only-if-cached` exist as well, but a shared cache doesn't have to obey.

Sources: [[1]](#r1)[[3]](#r3)[[4]](#r4)

<a id="rf-42"></a>
## `RF-42` Formulas & Glossary
<!-- Reference |  | The sums of this page, and its words in one line each -->
| Quantity | Formula | For the teapot |
|---|---|---|
| Time left | lifetime − age | 60 − 29 = 31 s |
| Age on arrival | max(now − `Date`, `Age` + time since the request) | max(31, 29 + 2) = 31 s |
| Oldest copy in use | longest lifetime, if `Age` is kept. Else the sum of all | 60 s, or 120 s. `stale-while-revalidate` comes on top |
| Looks at the old version | rate × lifetime / 2 | 1,000 × 60 / 2 = 30,000 |
| Hit ratio | rate × T / (1 + rate × T) | 1,500 / 1,501 = 99.93 % |
| Load at the origin | requests × (1 − hit ratio) | 10,000 × 0.01 = 100/s at 99 % |
| Guess without a rule | (`Date` − `Last-Modified`) / 10 | 10 days give 1 day |

- **Cache key**: what a copy is found by, the path and the headers named in `Vary`.
- **Conditional request**: a request with `If-None-Match` or `If-Modified-Since`.
- **Edge**: servers of a CDN near the visitors.
- **Heuristic**: a rule for guessing.
- **Origin**: the server that makes the response.
- **Shield**: one more shared cache between the edges and the origin.
- **Validator**: an ETag or a `Last-Modified` date.

Each sum is worked out in its topic (**calc**), and the programs check them.

<a id="rf-43"></a>
## `RF-43` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | RFC 9111, HTTP Caching, June 2022 [link](https://www.rfc-editor.org/rfc/rfc9111.txt) | `read` |
| <a id="r2"></a>2 | RFC 9110, HTTP Semantics, June 2022: ETag, comparison, 304 [link](https://www.rfc-editor.org/rfc/rfc9110.txt) | `read` |
| <a id="r3"></a>3 | RFC 5861, HTTP Cache-Control Extensions for Stale Content, May 2010 [link](https://www.rfc-editor.org/rfc/rfc5861.txt) | `read` |
| <a id="r4"></a>4 | RFC 8246, HTTP Immutable Responses, September 2017 [link](https://www.rfc-editor.org/rfc/rfc8246.txt) | `read` |
| <a id="r5"></a>5 | RFC 9211, The Cache-Status HTTP Response Header Field, June 2022 [link](https://www.rfc-editor.org/rfc/rfc9211.txt) | `read` |
| <a id="r6"></a>6 | RFC 9213, Targeted HTTP Cache Control, June 2022 [link](https://www.rfc-editor.org/rfc/rfc9213.txt) | `read` |
| <a id="r7"></a>7 | Chromium 162.0.8235.1, `http_response_headers.cc`: `GetFreshnessLifetimes`, `GetCurrentAge` [link](https://raw.githubusercontent.com/chromium/chromium/162.0.8235.1/net/http/http_response_headers.cc) | `read` |
| <a id="r8"></a>8 | Chromium 162.0.8235.1, `http_network_transaction.cc`: headers of a reload [link](https://raw.githubusercontent.com/chromium/chromium/162.0.8235.1/net/http/http_network_transaction.cc) | `read` |
| <a id="r9"></a>9 | Firefox, `nsHttpResponseHead.cpp`: `ComputeFreshnessLifetime` [link](https://raw.githubusercontent.com/mozilla-firefox/firefox/dc5e15d9be7e8ee3fc4de7b010fbc7a06a9a07f2/netwerk/protocol/http/nsHttpResponseHead.cpp) | `read` |
| <a id="r10"></a>10 | NGINX manual, `ngx_http_proxy_module`: `proxy_cache_valid`, `proxy_cache_key`, `Set-Cookie`, `Date` [link](https://nginx.org/en/docs/http/ngx_http_proxy_module.html) | `read` |
| <a id="r11"></a>11 | NGINX 1.31.11, `ngx_http_upstream.c`: what decides about storing [link](https://raw.githubusercontent.com/nginx/nginx/release-1.31.11/src/http/ngx_http_upstream.c) | `read` |
| <a id="r12"></a>12 | NGINX 1.31.11, `ngx_http_core_module.c`: `ngx_http_set_etag`, `ngx_http_weak_etag` [link](https://raw.githubusercontent.com/nginx/nginx/release-1.31.11/src/http/ngx_http_core_module.c) | `read` |
| <a id="r13"></a>13 | Varnish 8.0.0, `params.h`: `default_ttl`, `default_grace` [link](https://raw.githubusercontent.com/varnishcache/varnish-cache/varnish-8.0.0/include/tbl/params.h) | `read` |
| <a id="r14"></a>14 | Varnish 8.0.0, `builtin.vcl` [link](https://raw.githubusercontent.com/varnishcache/varnish-cache/varnish-8.0.0/bin/varnishd/builtin.vcl) | `read` |
| <a id="r15"></a>15 | Cloudflare, "Default cache behavior", opened December 2026 [link](https://developers.cloudflare.com/cache/concepts/default-cache-behavior/) | `read` |
| <a id="r16"></a>16 | Cloudflare, "Cache by status code", opened December 2026 [link](https://developers.cloudflare.com/cache/how-to/configure-cache-status-code/) | `read` |
| <a id="r17"></a>17 | Fastly, "HTTP caching semantics", opened December 2026 [link](https://www.fastly.com/documentation/guides/concepts/edge-state/cache/cache-freshness/) | `read` |
| <a id="r18"></a>18 | Apache HTTP Server 2.4, `core`: `FileETag` [link](https://httpd.apache.org/docs/2.4/mod/core.html) | `read` |
| <a id="r19"></a>19 | Apache HTTP Server 2.4, `mod_deflate`: `DeflateAlterETag` [link](https://httpd.apache.org/docs/2.4/mod/mod_deflate.html) | `read` |
| <a id="r20"></a>20 | GitHub, "Best practices for using the REST API", opened December 2026 [link](https://docs.github.com/en/rest/using-the-rest-api/best-practices-for-using-the-rest-api) | `read` |
| <a id="r21"></a>21 | api.github.com, two responses of 24 December 2026, 02:05:25 UTC [link](https://api.github.com/repos/octocat/Hello-World) | `read` |
| <a id="r22"></a>22 | cdn.jsdelivr.net, a response of 24 December 2026, 02:05:25 UTC [link](https://cdn.jsdelivr.net/npm/react@18.3.1/umd/react.production.min.js) | `read` |
| <a id="r23"></a>23 | Valve, "Update on Christmas Issues", 30 December 2015 [link](https://store.steampowered.com/news/19852/) | `read` |
| <a id="r24"></a>24 | Nate Schloss, Ben Maurer, "This browser tweak saved 60% of requests to Facebook", 26 January 2017 [link](https://engineering.fb.com/2017/01/26/web/this-browser-tweak-saved-60-of-requests-to-facebook/) | `read` |
| <a id="r25"></a>25 | Twilio, "Incident Report: TaskRouter JS SDK Security Incident - July 19, 2020" [link](https://www.twilio.com/blog/incident-report-taskrouter-js-sdk-july-2020) | `read` |
| <a id="r26"></a>26 | MDN browser-compat-data, `Cache-Control`: `immutable`, `stale-while-revalidate` [link](https://raw.githubusercontent.com/mdn/browser-compat-data/f1c5d4cde171e9df987240f13bdd915dfe3d0bce/http/headers/Cache-Control.json) | `read` |
| <a id="r27"></a>27 | MDN, `Clear-Site-Data` [link](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Clear-Site-Data) | `read` |
| <a id="r28"></a>28 | Chrome, "Gaining security and privacy by partitioning the cache" [link](https://developer.chrome.com/blog/http-cache-partitioning) | `read` |
| <a id="r29"></a>29 | RFC 6928, Increasing TCP's Initial Window, April 2013 [link](https://datatracker.ietf.org/doc/html/rfc6928) | `read` |
| <a id="r30"></a>30 | Cloudflare, "Instant Purge: invalidating cached content in under 150ms", 24 September 2024 [link](https://blog.cloudflare.com/instant-purge/) | `read` |
| <a id="r31"></a>31 | MDN browser-compat-data, `Clear-Site-Data` [link](https://raw.githubusercontent.com/mdn/browser-compat-data/f1c5d4cde171e9df987240f13bdd915dfe3d0bce/http/headers/Clear-Site-Data.json) | `read` |
| <a id="r32"></a>32 | Cloudflare, "Origin Cache Control", opened December 2026 [link](https://developers.cloudflare.com/cache/concepts/cache-control/) | `read` |
| <a id="r33"></a>33 | MDN, "Subresource Integrity" [link](https://developer.mozilla.org/en-US/docs/Web/Security/Subresource_Integrity) | `read` |
| <a id="r34"></a>34 | Cloudflare, "Cache Deception Armor", opened December 2026 [link](https://developers.cloudflare.com/cache/cache-security/cache-deception-armor/) | `read` |
| <a id="r35"></a>35 | James Kettle, "Practical Web Cache Poisoning", PortSwigger Research, 2018 [link](https://portswigger.net/research/practical-web-cache-poisoning) | `read` |
| <a id="r36"></a>36 | Omer Gil, "Web Cache Deception Attack", 27 February 2017 [link](https://omergil.blogspot.com/2017/02/web-cache-deception-attack.html) | `read` |
| <a id="r37"></a>37 | RFC 8446, TLS 1.3, August 2018: 0-RTT [link](https://www.rfc-editor.org/rfc/rfc8446.txt) | `read` |
| <a id="r38"></a>38 | en.wikipedia.org, a response of 24 December 2026, 02:05:26 UTC [link](https://en.wikipedia.org/wiki/Mountain_hut) | `read` |
| <a id="r39"></a>39 | WHATWG, Fetch Standard: cache mode, opened December 2026 [link](https://fetch.spec.whatwg.org/) | `read` |
| <a id="r40"></a>40 | Chromium 162.0.8235.1, `http_cache_transaction.cc`: reload past the cache, PUT, DELETE and PATCH [link](https://raw.githubusercontent.com/chromium/chromium/162.0.8235.1/net/http/http_cache_transaction.cc) | `read` |
