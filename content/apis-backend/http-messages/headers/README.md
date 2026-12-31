<!-- ENG-14.10 | deep | M -->
# Headers
`ENG-14.10` [Backend & APIs](../../README.md) › API Contracts › HTTP Messages · about 66 minutes

Every message on the web carries short lines in front of its content: for whom it is, who's asking, how long it is. Every machine on the way can read these lines, change them, drop them or invent them. After this page you can say for each line who wrote it, who may be believed, what it costs, and how two servers that read the same lines differently let a stranger in.

**Needs**: [HTTP/1.1](../../../networking/http-versions/http-1-1/README.md). **Leads to**: [Body](../body/README.md), [Cookies](../cookies/README.md), [HTTP Caching (ETag, Cache-Control)](../http-caching/README.md), [Security Headers (HSTS)](../../../security/web-defenses/security-headers/README.md), [Correlation IDs](../../../reliability-performance/monitoring-practice/correlation-ids/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 9 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Suitcase with Tags</a></td><td>How a suitcase finds its way although nobody on the way knows whose it is</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Two Destination Tags</a></td><td>How a suitcase ends up in Rome although everybody at the belts read correctly</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Cardboard CREW Tag</a></td><td>Why a word on a tag proves nothing about who wrote it</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Rules at the Counter</a></td><td>Which three rules at the first counter make tags worth believing</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">From Suitcase to Web Request</a></td><td>Which part of a web shop is the suitcase, the tag, the counter and the belt</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 24 minutes</td></tr>
    <!-- Message Fields -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Message Fields</h3>
    <h8>Names, lines and values</h8></td>
    <td nowrap><code>MF-06</code></td><td><a href="#mf-06">Header Fields & Combined Values</a></td><td>What a field is when its name comes on more than one line</td></tr>
    <tr><td nowrap><code>MF-07</code></td><td><a href="#mf-07">Header vs Query vs Body</a></td><td>Where an API key, a page size and an amount belong</td></tr>
    <tr><td nowrap><code>MF-08</code></td><td><a href="#mf-08">Custom Field Names</a></td><td>Why the X- prefix was given up, and why a misspelled name stays for thirty years</td></tr>
    <!-- Proxy Path -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Proxy Path</h3>
    <h8>What each machine removes, adds and believes</h8></td>
    <td nowrap><code>PP-09</code></td><td><a href="#pp-09">End-to-End & Hop-by-Hop Fields</a></td><td>Which fields a proxy passes on, and which end at the next machine</td></tr>
    <tr><td nowrap><code>PP-10</code></td><td><a href="#pp-10">X-Forwarded-For & Client IP</a></td><td>Which of three addresses is the caller's, counted from which side</td></tr>
    <tr><td nowrap><code>PP-11</code></td><td><a href="#pp-11">Untrusted Field Stripping</a></td><td>How a stranger becomes somebody else with one line, and who has to prevent it</td></tr>
    <tr><td nowrap><code>PP-12</code></td><td><a href="#pp-12">Via, Request IDs & Trace Context</a></td><td>How one request is found again in the logs of five programs</td></tr>
    <!-- Limits & Cost -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Limits & Cost</h3>
    <h8>What a handle can carry</h8></td>
    <td nowrap><code>LC-13</code></td><td><a href="#lc-13">Header Size Limits</a></td><td>What answers when a header field is too large: 431, 400 or nothing</td></tr>
    <tr><td nowrap><code>LC-14</code></td><td><a href="#lc-14">Header Overhead & HPACK</a></td><td>What the lines weigh against the content, and what HTTP/2 saves</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 20 minutes</td></tr>
    <!-- On the Wire -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>On the Wire</h3>
    <h8>Lines, bytes and types</h8></td>
    <td nowrap><code>OW-15</code></td><td><a href="#ow-15">One Request in Slow Motion</a></td><td>What each machine does to the lines, millisecond by millisecond</td></tr>
    <tr><td nowrap><code>OW-16</code></td><td><a href="#ow-16">Field Line Grammar & Header Injection</a></td><td>Which bytes are legal, and how a line end in a value writes a second line</td></tr>
    <tr><td nowrap><code>OW-17</code></td><td><a href="#ow-17">Response Headers of a Real API</a></td><td>What 25 lines of a GitHub answer say, and to whom each of them speaks</td></tr>
    <tr><td nowrap><code>OW-18</code></td><td><a href="#ow-18">Structured Fields</a></td><td>How lists, numbers and dates get one parser instead of forty</td></tr>
    <!-- Split Readings -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Split Readings</h3>
    <h8>When two machines read the same lines</h8></td>
    <td nowrap><code>SF-19</code></td><td><a href="#sf-19">Doubled Fields</a></td><td>What four servers do with two Host lines, two lengths and a blank</td></tr>
    <tr><td nowrap><code>SF-20</code></td><td><a href="#sf-20">Connection Field Tricks</a></td><td>How a stranger makes a proxy remove its own line</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Tags that were believed</h8></td>
    <td nowrap><code>RC-21</code></td><td><a href="#rc-21">Next.js Middleware Bypass (2025)</a></td><td>How one line that was meant for inside switched off the login check</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">New Relic's Internal API (2019)</a></td><td>How a hidden request and two internal lines made a stranger an administrator</td></tr>
    <tr><td nowrap><code>RC-23</code></td><td><a href="#rc-23">Stack Overflow's Admin Menu (told in 2012)</a></td><td>How a harmless proxy made a visitor an administrator by accident</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 10 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From a parser to a chain</h8></td>
    <td nowrap><code>BY-24</code></td><td><a href="#by-24">Header Parser</a></td><td>A reader for header lines that refuses what two machines could read differently</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Two Machines, Two Readings</a></td><td>Rui takes the first tag, Tiago the last: a chain that you can break</td></tr>
    <tr><td nowrap><code>BY-26</code></td><td><a href="#by-26">Strict Front</a></td><td>Joana's three rules as a function: refuse, remove, then write</td></tr>
    <tr><td nowrap><code>BY-27</code></td><td><a href="#by-27">Client IP Behind Two Proxies</a></td><td>The whole way of one request, and who the caller is at its end</td></tr>
    <tr><td nowrap><code>BY-28</code></td><td><a href="#by-28">Exercises</a></td><td>Four small changes, with complete answers that all run</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Lookup, terms and sources</h8></td>
    <td nowrap><code>RF-29</code></td><td><a href="#rf-29">Common Misconceptions</a></td><td>What people believe about headers, and what they see when it goes wrong</td></tr>
    <tr><td nowrap><code>RF-30</code></td><td><a href="#rf-30">Header Field Table</a></td><td>The fields an API meets: who writes them, list or single, and what they decide</td></tr>
    <tr><td nowrap><code>RF-31</code></td><td><a href="#rf-31">Formulas & Glossary</a></td><td>The sums of this page, and its terms with the suitcase next to them</td></tr>
    <tr><td nowrap><code>RF-32</code></td><td><a href="#rf-32">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A suitcase on its way from Recife to Oslo. No computer needed.

<a id="id-01"></a>
## `ID-01` Suitcase with Tags
<!-- The Idea | A scene | How a suitcase finds its way although nobody on the way knows whose it is -->
Livia flies from Recife in Brazil over Lisbon to Oslo in Norway. Her red suitcase flies with her, but on its own way: over belts, through back rooms, on small cars. A dozen people touch it. None of them has ever seen Livia, and nobody opens the suitcase to find out where it should go. They read the **tags**.

![A long paper strip from 1993 with the letters DTM and the word Dortmund at both ends, the name of an airline in the middle, and the number VG 75 45 43](./figures/bag-tag.jpg)
*Figure 1: A real tag from a flight from Berlin to Dortmund in 1993. The destination stands on it in three big letters, twice, so that it can be read from either side. Photo: Airline, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:RFG_Regionalflug_-_bag_tag_Berlin-Dortmund_1993-03-10.jpg). Scaled down.*

At the counter in Recife, Joana hangs four tags on the handle: "to: OSL" for Oslo, "23 kg", "fragile", and "load last", because the first plane will be unloaded in a hurry. In Lisbon, Rui takes off "load last". That one was meant for the first flight only. And he adds a sticker of his own: "seen in Lisbon, 6:10".

![The red suitcase at three airports with a list of its tags. In Recife: to OSL, 23 kg, fragile, load last. In Lisbon load last is gone, and seen LIS 6:10 is new. In Oslo the tags are the same as after Lisbon](./figures/three-airports.svg)
*Figure 2: Some tags are for the whole journey, one is for a single flight, and one was added on the way. The suitcase itself stays closed.*

So there are three kinds of tags. Some stay on until Oslo. Some are for the next stretch and come off there. And some are written by the people on the way.

If the suitcase gets lost, the sticker helps too: somebody in Lisbon saw it at ten past six.

<a id="id-02"></a>
## `ID-02` Two Destination Tags
<!-- The Idea |  | How a suitcase ends up in Rome although everybody at the belts read correctly -->
Last summer Livia was in Rome. The old tag still hangs on the handle, behind the new one: "to: ROM".

![Four pictures. Joana hangs on the tag to Oslo and doesn't see the old tag to Rome. In Lisbon Rui reads the first tag, Oslo, and lets the suitcase pass. Tiago reads the last tag, Rome, and sends it through another door. Livia waits in Oslo, the suitcase is in Rome](./figures/two-belts.svg)
*Figure 3: Rui and Tiago both read a real tag, and both did what it said. With two tags, "read the tag" isn't a clear instruction any more.*

1. At 21:00 in Recife, Joana hangs on the new tag. She doesn't notice the old one.
2. In Lisbon, Rui stands at the first belt. He takes the tag that he finds first: Oslo. Oslo is on his list of allowed flights, so the suitcase may pass.
3. Tiago stands at the second belt. He's used to taking the last tag: Rome. He opens another door.
4. At 14:00 Livia stands in Oslo without a suitcase.

Rui checked, and his check was worth nothing, because Tiago read something else. If both had the same habit, the suitcase would at least have gone where Rui's list allowed it.

<a id="id-03"></a>
## `ID-03` Cardboard CREW Tag
<!-- The Idea |  | Why a word on a tag proves nothing about who wrote it -->
At a side door in Lisbon, bags of the airline's own crew pass without a check. They're easy to know: they have a tag that says "CREW".

![Three pictures. Bruno writes CREW on a piece of cardboard. At the side door Rui follows the rule that crew bags need no check. Bruno's bag is behind the door and was never looked at](./figures/crew.svg)
*Figure 4: The door asks what the tag says. It never asks who hung it there.*

Bruno isn't crew. He owns a pen and a piece of cardboard, and that's enough. The rule at the door was made for tags that only the airline writes. But everybody can write on cardboard, and the word looks the same.

There's a third way to cause trouble, and it needs no lie at all. If somebody hangs so many tags on a suitcase that they get caught in the belt, the belt stops.

<a id="id-04"></a>
## `ID-04` Rules at the Counter
<!-- The Idea |  | Which three rules at the first counter make tags worth believing -->
The cure is at the first counter where the airline itself has the suitcase in its hands. Joana gets three rules.

![Four pictures. Joana takes off the tag CREW. She sees two destinations and asks, and Livia tears off Rome. A suitcase with too many tags is refused. In Lisbon Rui and Tiago both read Oslo](./figures/counter-rule.svg)
*Figure 5: After the counter there's one destination, and no staff tag that a stranger wrote. Now it doesn't matter who reads the first tag and who reads the last.*

1. **Staff tags from outside come off.** Whoever is crew gets the tag from her, after showing a pass.
2. **One destination, or the suitcase stays.** If there are two, she doesn't guess which one is meant. She asks Livia.
3. **There's a limit.** What doesn't fit on the handle isn't accepted, and she says so at once.

The rules only help if every suitcase goes past the counter. A back entrance without a Joana makes all three worthless.

<a id="id-05"></a>
## `ID-05` From Suitcase to Web Request
<!-- The Idea |  | Which part of a web shop is the suitcase, the tag, the counter and the belt -->
When Livia opens her order in a shop's app, her phone sends a message. It passes several computers before it arrives, and each of them handles thousands of messages a second. They work like the people at the airports: they look at the lines in front, and rarely at the content.

![Livia's phone sends a request to a CDN, which cuts off false lines, like Joana. From there it goes to a gateway, which checks the pass, like Joana, and then to the order service, which is like Signe in Oslo. CDN and gateway together are Joana's counter, the trust border](./figures/web.svg)
*Figure 6: The same journey as a computer system. Two machines share Joana's work. The answer comes back the same way, with header lines of its own.*

Rui and Tiago stand for any two machines in a row that read the same line, each with its own habit.

| Word | In the scene | In plain words |
|---|---|---|
| **Content** (or body) | what's in the suitcase | the thing itself: an order, a photo, a page |
| **Header field** | a tag | a name and a value in front of the content, such as "Host: shop.example" |
| **Proxy** | Rui and Tiago at their belts | a computer in the middle that passes messages on |
| **CDN** (content delivery network) | Joana, when she cuts off tags | a proxy in many cities, close to the person who asks |
| **Gateway** | Joana, when she checks a pass and writes a staff tag | the entrance to a company's own computers |
| **Service** | Signe in Oslo, who hands out the suitcase | the program that finally does the work |
| **End-to-end** | "to: OSL", "fragile" | meant for the last one who gets the message |
| **Hop-by-hop** | "load last" | meant for the next machine only |
| **Trust border** | Joana's counter | the first machine that belongs to the company and checks what strangers wrote |

**Where the picture stops being true.** A tag that's torn off leaves a bit of string. A header field that was changed on the way looks like any other. Two suitcases on a belt are two things that everybody can see. Two messages on a line are one long row of letters without a gap, and only a header field says how long the first one is. If that number is wrong, a piece of one message ends up in the next one. That's much worse than a trip to Rome, as Level 3 shows. And the machines at the belts could open the suitcase. They usually leave it closed because it costs time.

**Where you've met it.** When a website greets you in your own language on the first visit, your browser may have sent a header field with the languages you prefer. When a shop "remembers" that you're logged in, a header field carries the proof. And when an online form keeps failing with "header too large" until you delete your cookies, too many tags were hanging on the suitcase.

**In one breath**: every message on the web has short lines in front of its content, like tags on a suitcase, and the machines on the way act on the lines. Everybody on the way can read and write them, and no line says whether it's true. So the first machine that belongs to you has to cut off what strangers may not say, refuse a message with two destinations, set a limit, and write the important lines itself.

What do these lines look like, and which ones does a machine on the way have to keep, remove or replace?

# Level 2: How it works
The airport grows: 4,000 suitcases a second instead of one, and the people at the belts are programs.

An online shop's program asks another company's computers for an order. Every machine on the way adds header fields, and the last one reads them all.

![A client, a CDN, a gateway and an order service in a row. The client writes 8 fields with 530 bytes, the CDN begins 3 with 124 bytes, the gateway writes 3 with 146 bytes, and the service reads 14 fields with 800 bytes](./figures/who-writes.svg)
*Figure 7: Of the 14 header fields that arrive, the client wrote 8. The other 6 were written on the way.*

1. The client writes 8 fields and sends them to the CDN.
2. The CDN removes what was meant for this one connection, and adds where the request came from.
3. The gateway checks the token, a long secret text that proves who's asking. Then it writes the result into a field of its own, `Orchard-Account`.
4. The service reads `Orchard-Account` and answers. It never sees the client's connection, only the gateway's.

This is what arrives at the service. The first line says what's wanted (`GET` means "show me"), the lines after it are the header fields, and an empty line ends them.

```text
GET /v1/orders/ord_7Q2M9KX4 HTTP/1.1                       what is wanted
Host: api.orchard.example                                  "to: OSL"
User-Agent: orchard-python/9.4.0
Accept: application/json
Accept-Encoding: gzip, br
Authorization: Bearer eyJhbGciOiJFUzI1Ni...                 274 characters, shortened here
Orchard-Version: 2026-09-15
Orchard-Client: os=linux, runtime=python/3.14, tls=1.3
If-None-Match: "ord_7Q2M9KX4-7"
X-Forwarded-For: 198.51.100.7, 203.0.113.20                begun by the CDN: "seen in Lisbon"
X-Forwarded-Proto: https
Via: 2 cdn.orchard.example, 1.1 gw3.orchard.example
X-Request-Id: req_51c09e2ab47f3d8810cc6e24                 written by the gateway
traceparent: 00-4bf92f3577b34da6a3ce929d0e0e4736-00f067aa0ba902b7-01
Orchard-Account: acct_5H8T2LWC                             the "CREW" tag, a real one
                                                           an empty line, and here no content
```

| Word | Meaning |
|---|---|
| **API** | the set of requests that a program offers to other programs, as a website is made for people |
| **HTTP** | the language of the web: a request, then an answer. HTTP/1.1 sends the header fields as text lines, HTTP/2 and HTTP/3 pack the same fields in fewer bytes |
| **Field line** | one line: a name, a colon, a value |
| **Field** | a name together with everything that the message says under it. If the name is on three lines, it's still one field |
| **Header section** | all field lines in front of the content. People say "the headers". Field lines *after* the content are the **trailer section** |
| **Client** | the program that sends the request: an app, a browser, another company's server |
| **Hop** | the stretch from one machine to the next |
| **Connection** | the line between two neighboring machines. One connection carries many requests, often of different people |
| **IP address** | the number under which a machine is reached, such as `198.51.100.7` |
| **Peer** | the machine at the other end of the connection. Its address is known without asking it |
| **Token** | a long secret text that proves who's asking. It travels in the field `Authorization`, after the word `Bearer`, which means "whoever carries this may enter" |
| **`Content-Length`** | the field that says how many bytes of content follow |
| **Cookie** | a short text that a website gives to the browser, and the browser sends back with each request |
| **Encryption, HTTPS** | the message is made unreadable for listeners between two machines. The machine at the end of the connection turns it back, and there the encryption ends |
| **JSON** | a way to write data as text: `{"status":"paid"}` |
| **Buffer** | a piece of memory in which a program puts what has just arrived |
| **NGINX, Node.js, Go** | an often used proxy and web server, and two languages or systems in which people write servers |
| **Status code** | three digits in the answer. 200: here it is. 400: the request is wrong. 401: who are you? All that begin with 4 (**4xx**) mean that the client has to change something. 431: too many or too long header fields |
| **Cache** | a store of answers that may be used again |
| **B, KiB, MiB, KB, GB** | byte, 1,024 bytes, 1,024 KiB, 1,000 bytes, a billion bytes. One plain letter takes 1 byte |
| **ms** | a thousandth of a second |
| **HPACK** | the way in which HTTP/2 shortens header fields: "the same as last time" |

## Reference request
Orchard, a fictional API for online shops, answers this request.

| Parameter | Value | Origin |
|---|---|---|
| Way of a request | client, CDN, gateway, order service. Three machines belong to Orchard or work for it | set |
| Requests | 4,000/s on average = 345.6 million a day | set, calc |
| Caller's address | `198.51.100.7` | set |
| CDN, its network | `203.0.113.20`, `203.0.113.0/24` (`/24`: all addresses that begin with 203.0.113) | set |
| Gateway, its network | `10.20.0.8`, `10.20.0.0/24` | set |
| Address that Bruno invents | `192.0.2.66` | set |
| Header fields that arrive at the service | 14 fields, 800 B as text | calc |
| Written by the client, begun by the CDN, written by the gateway | 530 + 124 + 146 B | calc |
| Token | 274 characters. With name and "Bearer" the line has 298 B | set, calc |
| Content of the answer | one order as JSON, 261 B | calc |
| Requests allowed per address | 100. The service counts the requests of each address and refuses those above 100 | set |
| Time from client to CDN, CDN to gateway, gateway to service | 5, 35 and 0.5 ms, one way | set |
| Quantity at which it fails | one field line over 8 KiB, one name on two lines, or one internal field that a stranger may write | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="mf-06"></a>
## `MF-06` Header Fields & Combined Values
<!-- Message Fields | Names, lines and values | What a field is when its name comes on more than one line -->
Two tags with the same word on them are one of two things: a list, or a mistake. HTTP says which, field by field.

The words are exact in the standard, and mixing them up causes real bugs [[1]](#r1). A **field line** has a name and a *field line value*. The **field value** is what all lines with that name say together: their values in order, joined by a comma. The name has no upper or lower case: `Accept`, `accept` and `ACCEPT` are one name.

```text
X-Forwarded-For: 192.0.2.66              X-Forwarded-For: 192.0.2.66, 198.51.100.7
X-Forwarded-For: 198.51.100.7     =
two field lines                          one field line, the same field value
```

- **A receiver may join** the lines with a comma and a space, and nothing has changed. That's why the order of lines with the *same* name matters, and a proxy may not change it. The order of lines with different names means nothing.
- **A sender may write a name twice only if the field is defined as a list.** `Accept`, `Via` and `X-Forwarded-For` are lists. `Host`, `Content-Length` and `Authorization` aren't.
- **`Set-Cookie` is the exception.** It comes on several lines and isn't a list, because the date in it already has a comma. The standard says to treat it as a special case. [Exercise 4](#by-28) joins it anyway and gets three pieces out of two. [Cookies](../cookies/README.md) owns the rest.

- **`Host` has another name in HTTP/2**: the host stands in `:authority`, in front of the other fields. A proxy that speaks HTTP/1.1 to the next machine makes a `Host` line out of it. If a request brings both and they name different hosts, the server should refuse it as malformed [[6]](#r6). Otherwise it's Livia's two destinations again.

What a program should do with two lines of a field that is *not* a list: refuse the message. [Doubled fields](#sf-19) shows what programs really do.

Sources: [[1]](#r1)[[6]](#r6)

<a id="mf-07"></a>
## `MF-07` Header vs Query vs Body
<!-- Message Fields |  | Where an API key, a page size and an amount belong -->
The weight belongs on the tag, the pajamas belong in the suitcase. A value belongs where the machine that needs it can read it, and where nobody else keeps it. Proxies read header fields without opening the content, and addresses of pages are stored in logs and browsers.

| Value | Place | Reason |
|---|---|---|
| API key, token | header field `Authorization` | URLs end up in logs ([GET](../../http-methods/get/README.md)) |
| Page size, filter | query, the part of the URL after `?` | it's part of what is asked, and a cache tells answers apart by it |
| Amount, items | body | it's the order itself, and it's signed, stored and checked as one piece |
| API version | header field `Orchard-Version` | the same thing in another shape |
| Checksum of a long stream | trailer section, after the content | it's only known after the last byte |

- **A field that changes the answer must be named in `Vary`**, the list of fields that a cache has to compare before it uses an answer again. Otherwise it gives Livia's version to somebody who asked for another one ([HTTP Caching](../http-caching/README.md)).
- **A field of your own has a price in browsers.** When a page of another site sends it, the browser first asks for permission with an extra request ([Same-Origin Policy & CORS](../../../security/web-defenses/same-origin-policy-cors/README.md)).
- **Trailers are the weak place.** A field may stand there only if its definition allows it, and never if it's needed before the content: length, address, proof of identity [[1]](#r1). Test your whole path before you rely on one, because machines in the middle can drop them. [Range & Chunked Transfers](../range-chunked-transfers/README.md) owns them.

Sources: [[1]](#r1)

<a id="mf-08"></a>
## `MF-08` Custom Field Names
<!-- Message Fields |  | Why the X- prefix was given up, and why a misspelled name stays for thirty years -->
A tag that every airport in the world can read can't be renamed. The same holds for field names.

The best-known example is a spelling mistake. `Referer` tells a server from which page the visitor comes. The English word is "referrer". On 10 March 1995 people on the mailing list of HTTP had noticed it. "That's okay, neither one (referer or referrer) is understood by 'spell' anyway", stands in the mail, and "I say we should just blame it on France" [[2]](#r2). The spell checker didn't know either word. RFC 1945, the first description of HTTP as an RFC, has it as `Referer` [[3]](#r3), and today's standard still writes: "`Referer` [sic]" [[1]](#r1). By then programs on both sides knew the wrong name.

The prefix `X-` was meant to avoid such trouble: private names begin with it, public ones don't. Then private names became public, and dropping the `X-` would have broken everybody who used them. Since 2012 the advice is to use no `X-` for new names, and to conclude nothing from it [[4]](#r4).

| Name | Verdict |
|---|---|
| `X-Orchard-Version` | works, and if it ever becomes a standard, it has two names |
| `Version` | short, and somebody else will define it with another meaning |
| `Orchard-Version` | good: the owner is in the name, and there's no prefix to lose |
| `orchard_version` | NGINX drops names with an underscore by default. The client isn't told [[5]](#r5) |

`X-Forwarded-For` and `X-Request-Id` stay as they are. A new name would only be a second one. For a field that others should use too, write down whether it's a list, take a type from [Structured Fields](#ow-18), and register the name.

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)[[4]](#r4)[[5]](#r5)

<a id="pp-09"></a>
## `PP-09` End-to-End & Hop-by-Hop Fields
<!-- Proxy Path | What each machine removes, adds and believes | Which fields a proxy passes on, and which end at the next machine -->
"Fragile" is for everybody until Oslo. "Load last" was for the first plane, and in Lisbon it would be wrong. HTTP makes the same difference:

- An **end-to-end** field is meant for all receivers on the way, up to the last one. A proxy passes it on, even if it has never heard of the name.
- A **hop-by-hop** field says something about one connection. It ends at the next machine, which may write its own for the next stretch.

![A client, a CDN, a gateway and a service in a row. Above all of them: end-to-end fields such as Host, Accept, Authorization and If-None-Match. On each arrow between two machines stands a field that ends at the next machine: Connection, Transfer-Encoding, Keep-Alive](./figures/hops.svg)
*Figure 8: The upper fields travel with the message. The lower ones belong to a stretch of the way and are written anew for each.*

How does a proxy know which is which? The field `Connection` holds a list of names. A proxy removes every field that's named there, and then `Connection` itself [[1]](#r1). Besides, it should remove some fields that are known to be hop-by-hop even when nobody names them:

| Field | What it says about this one connection |
|---|---|
| `Connection` | which other fields end here, and whether the connection stays open (`close`) |
| `Keep-Alive`, `Proxy-Connection` | old ways to talk about keeping it open |
| `Transfer-Encoding` | in which form the content travels on this stretch, for example in pieces ([HTTP/1.1](../../../networking/http-versions/http-1-1/README.md)) |
| `TE` | which forms and trailers the sender of it can take |
| `Upgrade` | "let's switch to another protocol on this connection" |

[HTTP/2](../../../networking/http-versions/http-2/README.md) doesn't use these fields, and a message with one of them is invalid there. The one exception is `TE: trailers` in a request [[6]](#r6).

**End-to-end doesn't mean untouched.** `Via` and `X-Forwarded-For` travel to the end, and every proxy adds to them. Nor does it mean secret: each machine that ends the encryption reads all fields.

Sources: [[1]](#r1)[[6]](#r6)

<a id="pp-10"></a>
## `PP-10` X-Forwarded-For & Client IP
<!-- Proxy Path |  | Which of three addresses is the caller's, counted from which side -->
Signe in Oslo sees that the suitcase came out of a plane from Lisbon. Where it was before, she only knows from the stickers. A service is in the same position: its connection comes from the gateway, for every caller in the world.

So each proxy writes the address that it has seen itself behind the list in `X-Forwarded-For`. The left end of the list is what the caller claims, the right end is what your own machines saw.

![Four addresses in a row. 192.0.2.66 was written by the caller and is only a claim. 198.51.100.7 was seen by the CDN and is the caller. 203.0.113.20 was seen by the gateway, 10.20.0.8 is the peer of the service. The first two addresses from the right are the shop's own](./figures/from-the-right.svg)
*Figure 9: Read from the right until the first address that isn't yours. What stands left of it was there before your first machine saw the request.*

**By hand**, with an address that Bruno invented:

1. The service's peer is `10.20.0.8`. It's in the gateways' network, so its last entry can be believed.
2. The last entry is `203.0.113.20`, in the CDN's network. So its entry can be believed too.
3. The next one is `198.51.100.7`. It isn't in any trusted network, so it's the caller.
4. `192.0.2.66` isn't even looked at.

The function for it is short ([step 4](#by-27)). If no caller is left, because a line is missing or an entry isn't an address, it returns nothing, and the service refuses. Compare addresses in one form: a server that listens on IPv6 may show its peer as `::ffff:10.20.0.8`, and that isn't in the network `10.20.0.0/24`. Many programs take the leftmost address instead. Then a limit of 100 requests per address is no limit for somebody who writes a new address into each request ([Token Bucket](../../rate-limiting/token-bucket/README.md)):

```text
$ python3 step4.py leftmost
leftmost : 20,000 of 20,000 requests of one caller pass a limit of 100 per address
client_ip:    100 of 20,000 requests of one caller pass a limit of 100 per address
```

- **A fixed count in the field** ("always the second entry of `X-Forwarded-For` from the right", here `198.51.100.7`) is right until somebody adds a third proxy. Then everybody has the CDN's address. A list of trusted networks survives that, if the new machine is in it ([exercise 2](#by-28)).
- **What the list can't see**: the CDN's network belongs to all customers of the CDN. If Bruno is one of them, he can send requests through it to your gateway with fields that he chose, unless the gateway also checks that they came through *your* setup of the CDN, for example by a secret or a certificate.
- **NGINX** has the same method as `set_real_ip_from` with `real_ip_recursive on`. The default is `off`: it takes the last address, which behind two proxies is the CDN [[7]](#r7).
- **`Forwarded`** is the standardized form: `Forwarded: for=198.51.100.7;proto=https`. It keeps what one proxy knows together, and it can be forged just as easily: its own RFC says that it "cannot be relied upon to be correct" [[8]](#r8).

Sources: [[7]](#r7)[[8]](#r8)

<a id="pp-11"></a>
## `PP-11` Untrusted Field Stripping
<!-- Proxy Path |  | How a stranger becomes somebody else with one line, and who has to prevent it -->
`Orchard-Account` is the real "CREW" tag. The gateway has checked the token and tells the services who's asking. The services believe it without a check of their own. So it must be impossible for Bruno to send this field himself.

```text
Bruno sends:           Orchard-Account: acct_1ADMIN00        (nothing else needed)

passed on as it came   the service reads acct_1ADMIN00       wrong: anybody is anybody
gateway appends        acct_1ADMIN00, acct_9BRUNO77          wrong: many programs take the first
gateway replaces       acct_9BRUNO77                         right
no valid token         field removed, or answer 401          right, also on the public addresses
```

In NGINX the rule looks like this:

```nginx
location /v1/ {
    auth_request      /internal/check-token;
    auth_request_set  $account $upstream_http_orchard_account;
    proxy_set_header  Orchard-Account   $account;             # replaces. An empty value removes the field
    proxy_set_header  Host              api.orchard.example;  # a fixed name, not the caller's
    proxy_set_header  X-Request-Id      $request_id;          # made by NGINX, 32 hex digits
    proxy_set_header  X-Forwarded-For   $proxy_add_x_forwarded_for;   # appends the address that NGINX sees
    proxy_set_header  X-Forwarded-Proto https;                # only if callers can't come over plain HTTP
    proxy_set_header  X-Forwarded-Host  "";                   # nobody here reads these two: remove them
    proxy_set_header  Forwarded         "";
    proxy_pass        http://orders;
}
```

NGINX passes on every field that no line names. So each field that a service believes needs a line of its own. Without the line for `Host`, the service gets the name behind `proxy_pass`, here `orders` [[9]](#r9). The program behind `/internal/check-token` sees the caller's fields too. It has to answer from the token alone, and never repeat an `Orchard-Account` that came in.

- **Without the line for `X-Forwarded-For`** NGINX passes on the caller's own list as it came. Whoever reaches the gateway around the CDN could then write any address, and reading from the right would find it. The address `/internal/check-token` needs a `location` of its own with `internal;`, which isn't shown.
- **The most common accident with it**: these lines are inherited from the level above only if the inner `location` has no `proxy_set_header` of its own [[9]](#r9). Somebody adds one harmless line for one address, and the protection of that address is gone. Remove all internal names at the border for *every* address, then write the ones you mean, and test it with a request that brings them along.
- **Two spellings, one name.** The older ways to hand a request from a server to a program use names in capitals, and turn `X-Auth-User` and `X-Auth_User` both into `HTTP_X_AUTH_USER`. A proxy that removes only the first lets the second through. Django closed this in 2015 for its development server by dropping names with an underscore (CVE-2015-0219) [[10]](#r10).
- **`Host` is a claim too.** The standard calls it a frequent target for poisoning a shared cache or sending a request to the wrong server [[1]](#r1). A program that builds the link in a "new password" mail from `Host` or `X-Forwarded-Host` lets a stranger choose where the link leads. Take the name from the configuration, or compare it with a list. And if a line that strangers may write changes the answer, a cache has to know it, or one stranger's answer goes to everybody.
- **A field isn't a proof.** Whoever reaches the service around the gateway can write it. Close that way in the network. A signed token, or certificates on both sides, holds even then ([Gateway Offloading](../../api-gateway/gateway-offloading/README.md)).

Sources: [[9]](#r9)[[10]](#r10)

<a id="pp-12"></a>
## `PP-12` Via, Request IDs & Trace Context
<!-- Proxy Path |  | How one request is found again in the logs of five programs -->
"Seen in Lisbon, 6:10" is worth a lot on the day the suitcase is missing. Three fields do that job for requests.

- **`Via`** lists the machines that passed the message on, each with the version of HTTP in which it received it. `Via: 2 cdn.orchard.example, 1.1 gw3.orchard.example` means: the CDN got it as HTTP/2, the gateway as HTTP/1.1. A proxy must write it, and a gateway must for requests [[1]](#r1). A machine that finds its own name in it has found a loop.
- **`X-Request-Id`** is one value that every program writes into its log lines. The first machine you trust makes it, and the answer carries it back, so that a support ticket can quote it.
- **`traceparent`** does the same in a standard format, and also says which step called which:

| Part of `traceparent` | Value in the request | Characters |
|---|---|---:|
| version | `00` | 2 |
| trace id, the same in all programs | `4bf92f3577b34da6a3ce929d0e0e4736` | 32 |
| parent id, new in each step | `00f067aa0ba902b7` | 16 |
| flags, the last bit means "recorded" | `01` | 2 |
| three hyphens | | 3 |
| sum (**calc**) | | 55 |

An id from outside is a claim like any other. A stranger can send the same one a million times, or 7 KB of text that lands in every log line. Accept it only if it fits your pattern (Orchard: `req_` and 24 hex digits), or keep it in a second field and make your own. [Correlation IDs](../../../reliability-performance/monitoring-practice/correlation-ids/README.md) and [Distributed Tracing](../../../reliability-performance/telemetry/distributed-tracing/README.md) own the rest.

Sources: [[1]](#r1)[[11]](#r11)

<a id="lc-13"></a>
## `LC-13` Header Size Limits
<!-- Limits & Cost | What a handle can carry | What answers when a header field is too large: 431, 400 or nothing -->
Too many tags stop the belt. HTTP sets no limit, and says that a server that gets more than it wants must answer with a 4xx status [[1]](#r1). So every server chose its own number and its own answer. A request has to fit through the smallest one on its way.

| Server, default | One field line | All together | Number of field lines | Too many bytes | Too many lines |
|---|---|---|---|---|---|
| NGINX 1.30, HTTP/1.1 | 8 KiB, one buffer | 4 buffers of 8 KiB, after a first one of 1 KiB | 1,000 | **400** | 400 |
| NGINX 1.30, HTTP/2 | 8 KiB in the short form in which it arrives | 4 × 8 KiB = 32 KiB, unpacked | 1,000 | **no status**, the connection ends | 400 |
| Node.js 26 | no own limit | 16 KiB with the address of the request | 1,000 | 431 | 431 |
| Go 1.27 | no own limit | 1 MiB + 4 KiB, with the request line | 500 | 431 | 400 |

Sources: [[5]](#r5)[[12]](#r12)[[13]](#r13)[[14]](#r14)[[15]](#r15). The 431 of Node.js is also [measured](#sf-19).

- **NGINX never says 431.** Inside, it uses a number of its own, 494, and turns it into 400 when it writes the answer [[12]](#r12)[[16]](#r16). A line `error_page 494` can catch it. If the *first* line of the request, with the address, is over 8 KiB, the answer is 414 [[5]](#r5).
- **The limit on the number of lines is young.** NGINX has it since version 1.29.8 (`max_headers`) [[26]](#r26). Many small fields cost a server more memory than a long one of the same size, and a limit on bytes doesn't see that.
- **A CDN in front has its own number.** Cloudflare allows 128 KB for all header fields of a request [[32]](#r32). What passes there can still be too much for the NGINX behind it.
- **On HTTP/2 one long token hurts others.** NGINX treats the oversized field as an error of the connection, and all other requests on that connection end with it [[13]](#r13).
- **The client may see nothing.** Go writes its 431 and hangs up while the client may still be sending. Its source says that the client "may or may not" be able to read it [[15]](#r15).

**How it fails in real life**: tokens grow with the person. Orchard's token carries the names of the groups that a user belongs to. Each name has 30 characters, 33 with quotation marks and comma, and 44 in the form in which tokens are written (base64: 3 bytes become 4 characters). The line starts with 298 B, so (8,192 − 298) / 44 = 179 more groups fit into NGINX's buffer (**calc**). The customer with 200 groups gets 400 on every call over HTTP/1.1. The answer says nothing about a token, and nobody else can repeat it. Over HTTP/2 the same token can pass, because NGINX measures it in its short form there: a token takes about 0.8 B per character. So one program works and the other one doesn't.

Raising the limit moves the wall. Taking the groups out of the token removes it. Microsoft's Entra ID does the second one by itself: above 200 groups it leaves them out of the token, "to stay within the size limit of the HTTP header", and the program has to ask for them [[17]](#r17). With NGINX's default that isn't enough: Entra lists groups by ids of 36 characters, which makes 52 B each, and (8,192 − 298) / 52 = 151 groups already fill the buffer (**calc**). Let the token carry only the groups that the program needs.

Sources: [[1]](#r1)[[5]](#r5)[[12]](#r12)[[13]](#r13)[[15]](#r15)[[16]](#r16)[[17]](#r17)[[26]](#r26)[[32]](#r32)

<a id="lc-14"></a>
## `LC-14` Header Overhead & HPACK
<!-- Limits & Cost |  | What the lines weigh against the content, and what HTTP/2 saves -->
Hang twenty tags on a wallet, and you ship mostly tags. An API answer is often that small.

A page of a shop makes 60 calls, each for one order of 261 B. The browser sends 15 fields with each. The answer has 25 fields, copied from a real one of GitHub's API ([the lines](#ow-17)), with the length set to 261 and five values, such as the id, changing from call to call. The browser's 15 fields are set, so the 879 B are an example and not a measurement. A test on LAB-MAC on December 23, 2026 shows how close they are: a page in Chrome 159 called a small server the same way and sent 15 fields as well. 14 of them have the same names, and the longest, `User-Agent` and `Sec-CH-UA`, have the same form. The 15th was `Connection: keep-alive` instead of `Priority`, because that test ran over HTTP/1.1.

![Two columns. HTTP/1.1, plain: 146 KB, most of it header lines. HTTP/2 with HPACK: 44.2 KB, in which the content of 15.7 KB is the same as before](./figures/sixty-calls.svg)
*Figure 10: The content is the small green part on top. HPACK removes 78 % of the header bytes, and there are still more of them than content. Measured by overhead.py. The fields of the request are set, those of the answer are GitHub's.*

```text
$ python3 overhead.py page
one call: 15 fields up, 25 fields down, content 261 B
                 up B  down B   content B
plain, 60 calls   52740   77801   15660
HPACK, 60 calls   15967   12551   15660
call  1: plain 879 up, 1296 down; HPACK 611 up, 841 down
call  2: plain 879 up, 1296 down; HPACK 260 up, 140 down
call  3: plain 879 up, 1296 down; HPACK 260 up, 144 down
call 60: plain 879 up, 1296 down; HPACK 260 up, 140 down
content    261 B: header lines are 89.3 % plain, 60.5 % with HPACK
content   5107 B: header lines are 29.9 % plain, 7.3 % with HPACK
content 100000 B: header lines are 2.1 % plain, 0.4 % with HPACK
```

The first call sends the long form in both directions. From the second on, HPACK works: both ends keep a table of the fields that they've seen, and a repeated field becomes 1 or 2 bytes, which say "the same as number 62 in the table".

**The 260 B of a later request, by hand.** Method, scheme and host take 1 B each, 13 repeated fields take 1 B each, together 16 B. The new path takes 21 B. The rest is 260 − 16 − 21 = 223 B, and that's one single field: `Authorization`.

It's sent in full every time, although it never changes. That's a decision. nghttp2, the part of Node.js that packs and unpacks HTTP/2, never puts `Authorization` into the table [[18]](#r18). The table is shared by all requests of a connection. An attacker who can add fields to it could guess a secret piece by piece and watch whether the size shrinks. HPACK lets a sender leave such values out and names this field as an example [[19]](#r19).

![A graph with a logarithmic axis. At 261 bytes of content, plain header lines are 89 % of all bytes and 60 % with HPACK. At 5,107 bytes it's 30 % and 7 %. At 100,000 bytes both are close to zero](./figures/share.svg)
*Figure 11: For one order, the header lines are most of the traffic even after compression. For a big answer nobody has to think about them. Computed from a later call of overhead.py.*

- **In a data center**: the 800 B of the reference request make 276.5 GB a day at 4,000 requests/s between the gateway and the service, and 116.8 GB with HPACK (800 B or 338 B × 345.6 million, **calc**). The hops before it carry less, from the client to the CDN 530 B. That's 25.6 against 10.8 Mbit/s, so nobody chooses by it. The token's 223 B alone are 77.1 GB of that a day (223 × 345.6 million, **calc**). A short random key would save most of them and cost a lookup instead.
- **On a phone** it counts, because only a few packets may be sent before the first answer is back.
- **The table lives as long as the connection.** A program that opens a new connection for each call pays the full price each time.
- **What isn't counted here**: 9 B in front of each piece ("frame") that HTTP/2 sends, and encryption.

Sources: [[18]](#r18)[[19]](#r19)

So the lines have a grammar, a direction, a weight and a price. What happens, byte by byte, when two machines read the same lines and disagree?

# Level 3: Under the hood
Now with bytes and milliseconds, and with four real servers that answer the same questions differently.

| For the measurements | Value |
|---|---|
| Computer | Apple M1 Max, macOS. Everything runs on this one machine, over its internal network |
| Servers that are asked | Node.js 26.14.0 (`node:http`), Java 26.0.1 (`com.sun.net.httpserver`), Python 3.14 (`http.server` and `wsgiref`). The two of Python are meant for development, and for learning |
| HPACK | nghttp2, as it's built into Node.js 26.14.0 |
| Source code quoted | NGINX 1.30.9, Go 1.27.0, Node.js 26.14.0, each at its tag |

<a id="ow-15"></a>
## `OW-15` One Request in Slow Motion
<!-- On the Wire | Lines, bytes and types | What each machine does to the lines, millisecond by millisecond -->
Bruno has moved from the side door to the API. He has a real account and a real token. He adds two lines of his own: an address that isn't his, and the word that opens doors, `Orchard-Account: acct_1ADMIN00`.

![Slow motion in seven steps. Bruno sends five lines. The CDN removes Connection and the false account and adds his real address and Via. The gateway checks the token, adds the address of the CDN, and writes the real account and an id. The service reads the addresses from the right and answers for Bruno's own account](./figures/journey.svg)
*Figure 12: Blue comes from Bruno, yellow from the CDN, orange from the gateway. In the list of addresses all three have written. Times and lines are those of journey.py and step4.py.*

| Time | What happens | Lines now | At the airport |
|---:|---|---:|---|
| 0 ms | Bruno sends `Host`, `Authorization`, `Connection`, `X-Forwarded-For: 192.0.2.66` and `Orchard-Account: acct_1ADMIN00` | 5 | cardboard "CREW" |
| 5.0 ms | The CDN receives them. `Connection` was for this hop only. `Orchard-Account` may only be written by the gateway. Both go | 3 | Joana cuts off tags |
| 5.1 ms | The CDN appends the address that it sees, `198.51.100.7`, writes `Via`, and sends on | 4 | the sticker "seen here" |
| 40.1 ms | The gateway receives them and looks up the token | 4 | Joana: "Your pass, please" |
| 40.5 ms | It appends the CDN's address and its own `Via`, and writes `Orchard-Account: acct_9BRUNO77` and `X-Request-Id` | 6 | Joana writes a real staff tag |
| 41.0 ms | The service reads the addresses from the right and finds `198.51.100.7` | 6 | Signe reads the stickers |
| 46.0 ms | It answers for `acct_9BRUNO77`. The answer is with Bruno at 86.7 ms | | |

```text
$ python3 journey.py
  0.0 ms  Bruno sends
  5.0 ms  CDN receives
  5.1 ms  CDN sends on
 40.1 ms  gateway receives
 40.5 ms  gateway sends on
 41.0 ms  service receives
 46.0 ms  service answers
 86.7 ms  answer is there
header lines at each stop: 5, 4, 6
caller: 198.51.100.7
```

**Two protections, not one.** The false account was *removed*, because nobody outside may say it. The false address stayed in the list, because the CDN can't know what's to the left of it. It does no harm, because the service *reads* the list in the right way. A field that strangers may write needs a careful reader. A field that they may not write needs a border.

The idea is older than computers:

![The front of an envelope from 1934, with the typed words "via London" and "Printed mater", a blue label "By air mail", a red label "R Gibraltar No 2333", red marks "Mit Luftschiff Graf Zeppelin", three postmarks and an address in Rio de Janeiro](./figures/zeppelin-letter.jpg)
*Figure 13: A registered letter from Gibraltar to Rio de Janeiro, posted on 20 November 1934 for the airship's Christmas flight. "Via London" was typed by the sender, the number 2333 and the postmarks came from the post. The address is for everybody on the way. Photo: UK Government for their British Overseas Territory of Gibraltar, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Zeppelin_mail-1934_Xmas_flight_Gibraltar-Brazil.jpg).*

On paper you see who wrote what: typewriter, stamp, ink. In a header section all lines look the same.

<a id="ow-16"></a>
## `OW-16` Field Line Grammar & Header Injection
<!-- On the Wire |  | Which bytes are legal, and how a line end in a value writes a second line -->
A reader has to find the end of the name and the end of the value without knowing the field. So all fields have the same frame: a name, a colon directly after it, blanks if you like, the value, a line end.

```text
 41 63 63 65 70 74   3a   20   61 70 70 6c 69 63 61 74 69 6f 6e 2f 6a 73 6f 6e   0d 0a
 A  c  c  e  p  t    :    SP   a  p  p  l  i  c  a  t  i  o  n  /  j  s  o  n    CR LF
 the name            no blank before it, blanks after it don't count             end of line
```

- **Names** are letters, digits and 15 signs: ``! # $ % & ' * + - . ^ _ ` | ~``. HTTP/2 sends them in lower case only [[6]](#r6).
- **Values** are visible characters, blanks and tabs. The line ends CR and LF and the zero byte are invalid. A receiver must refuse the message or replace them with a blank. Bytes from 0x80 on may arrive and mean nothing certain [[1]](#r1).
- **A blank before the colon**: a server must refuse the request with 400, and a proxy must remove the blank from an answer [[20]](#r20). If one machine reads `Transfer-Encoding ` as an unknown name and the next one as the real one, they disagree about where the message ends.
- **NGINX** stops at such a blank and answers 400. A name with an underscore is another case: the line is dropped with a note in the log at level `info`, and the request goes on without it [[5]](#r5)[[12]](#r12).

**Header injection** is what happens when nobody checks the value. Bruno doesn't need a second tag if he can write two lines on one. In HTTP/1.1 only a line end separates two fields. If a value from outside goes into a field with its line ends, the outsider writes the rest.

```text
code:      Location: /shop?back=<value from the URL>
value:     x%0d%0aSet-Cookie:%20admin=1
sent:      Location: /shop?back=x
           Set-Cookie: admin=1                  a second field, written by a stranger
```

The best place for the check is the HTTP library, because it sees every field. Node.js throws `ERR_INVALID_CHAR` when a program tries to set such a value. Code that writes its own bytes into a connection has no such net, and neither has a log file into which values are written as they came.

HTTP/2 separates fields by lengths, so a line end inside a value *can* travel there. The standard forbids it, and a machine that translates to HTTP/1.1 without checking opens the hole again [[6]](#r6).

[HTTP/1.1](../../../networking/http-versions/http-1-1/README.md) owns the bytes around these lines: request line, empty line, length and pieces of the body.

Sources: [[1]](#r1)[[5]](#r5)[[6]](#r6)[[12]](#r12)[[20]](#r20)

<a id="ow-17"></a>
## `OW-17` Response Headers of a Real API
<!-- On the Wire |  | What 25 lines of a GitHub answer say, and to whom each of them speaks -->
An answer has tags too, and most of them aren't for the program that asked. This is what `api.github.com` sent on 24 December 2026 in front of 5,107 B of JSON [[21]](#r21). One more line named a region of its network and is left out.

```text
HTTP/1.1 200 OK
Date: Thu, 24 Dec 2026 02:14:48 GMT
Content-Type: application/json; charset=utf-8
Cache-Control: public, max-age=60, s-maxage=60
Vary: Accept,Accept-Encoding, Accept, X-Requested-With
ETag: W/"145c32174b9d3977549ea959ed1e0fc7d841dac8728d38253c486a4951298438"
Last-Modified: Thu, 24 Dec 2026 01:15:27 GMT
X-GitHub-Media-Type: github.v3; format=json
x-github-api-version-selected: 2022-11-28
Access-Control-Expose-Headers: ETag, Link, Location, Retry-After, X-GitHub-OTP, X-RateLimit-Limit, X-RateLimit-Remaining, X-RateLimit-Used, X-RateLimit-Resource, X-RateLimit-Reset, X-OAuth-Scopes, X-Accepted-OAuth-Scopes, X-Poll-Interval, X-GitHub-Media-Type, X-GitHub-SSO, X-GitHub-Request-Id, Deprecation, Sunset, Warning
Access-Control-Allow-Origin: *
Strict-Transport-Security: max-age=31536000; includeSubdomains; preload
X-Frame-Options: deny
X-Content-Type-Options: nosniff
X-XSS-Protection: 0
Referrer-Policy: origin-when-cross-origin, strict-origin-when-cross-origin
Content-Security-Policy: default-src 'none'
Server: github.com
Accept-Ranges: bytes
X-RateLimit-Limit: 60
X-RateLimit-Remaining: 31
X-RateLimit-Used: 29
X-RateLimit-Resource: core
X-RateLimit-Reset: 1798081433
Content-Length: 5107
X-GitHub-Request-Id: D4BB:D7FE7:5445E8A:8BF9D75:6B2C8017
```

| Speaks to | Lines | What they say |
|---|---|---|
| whoever reads the content | `Content-Type`, `Content-Length`, `X-GitHub-Media-Type`, `x-github-api-version-selected` | how to read it, and where it ends |
| caches | `Cache-Control`, `Vary`, `ETag`, `Last-Modified`, `Date` | how long a copy is good, and for whom |
| browsers | the two `Access-Control-` lines, `Strict-Transport-Security`, `X-Frame-Options`, `X-Content-Type-Options`, `X-XSS-Protection`, `Referrer-Policy`, `Content-Security-Policy` | what a page may do with it |
| the program that asked | the five `X-RateLimit-` lines, `Accept-Ranges` | 31 of 60 calls left, the count starts again at a given second |
| people who search for an error | `X-GitHub-Request-Id`, `Server` | the number for the support ticket |

Three details from this page stand in it. `Vary` names `Accept` twice, which is allowed, because it's a list. `Referrer-Policy` is a younger field and spells the word correctly. And the longest line, `Access-Control-Expose-Headers`, only lists the names of other lines.

Sources: [[21]](#r21)

<a id="ow-18"></a>
## `OW-18` Structured Fields
<!-- On the Wire |  | How lists, numbers and dates get one parser instead of forty -->
Some tags have boxes to fill in, others are free text. Each old field has a grammar of its own, and each grammar has readers that disagree. RFC 9651 defines one set of types with one algorithm for new fields [[22]](#r22).

`Orchard-Client: os=linux, runtime=python/3.14, tls=1.3` is a dictionary with three members: two tokens and a decimal number.

| Type | In the line | Limit or trap |
|---|---|---|
| Integer | `42` | 15 digits, so that a floating-point number holds it exactly |
| Decimal | `4.5` | 12 digits before the point, 3 after it |
| String | `"cart 88121"` | ASCII only |
| Token | `gzip`, `python/3.14` | starts with a letter or `*` |
| Byte Sequence | `:aGVsbG8=:` | base64 between colons |
| Boolean | `?1`, `?0` | as a parameter, true is written as the bare name |
| Date (new in RFC 9651) | `@1789430400` | seconds since 1970: 2026-09-15, 00:00 UTC (**calc**) |
| Display String (new in RFC 9651) | `%"caf%c3%a9"` | for text that people read |

- **Containers**: a list `a, b;q=1`, a dictionary `u=1, i`, an inner list `(a b)`. What follows a semicolon is a parameter.
- **One mistake costs the whole field.** A reader doesn't keep the good half of a list. That's on purpose: half a value is what two machines read differently.
- **Common mistake**: to believe that `Accept` or `Cache-Control` are Structured Fields. They're older. The rules hold only for a field whose definition says so.

Sources: [[22]](#r22)

<a id="sf-19"></a>
## `SF-19` Doubled Fields
<!-- Split Readings | When two machines read the same lines | What four servers do with two Host lines, two lengths and a blank -->
Livia's old tag to Rome, in a message: the same name on two lines, with two values. The standard is clear for the two worst cases. A request with more than one `Host` line must be answered with 400. So must one with two different values of `Content-Length`, and there the server also has to close the connection, because nobody knows where the next request begins [[20]](#r20). This is what four servers do. "sees" is what a program gets when it asks for the field in the usual way, and a dash means that it finds nothing:

```text
$ python3 same_question.py
                              Node 26.14.0        Java 26.0.1         http.server         wsgiref
two Host lines, a and b       200 sees a          200 sees a          200 sees a          200 sees a,b
two Authorization, a and b    200 sees a          200 sees a          200 sees a          200 sees a,b
two X-Forwarded-For, 1 and 2  200 sees 1, 2       200 sees 1          200 sees 1          200 sees 1,2
Content-Length 0 and 5        400                 400                 200 sees 0          200 sees 0
no Host at all                400                 200 sees -          200 sees -          200 sees -
a blank before the colon      400                 400                 200 sees -          200 sees -
the line after such a line    400                 400                 200 sees -          200 sees -
X-Tag: a and X_Tag: b         200 sees b          200 sees b          200 sees b          200 sees a,b
one line of 20,000 B          431                 200                 200                 200
one line of 70,000 B          431                 200                 431                 431
150 fields                    200                 200                 431                 431
1,001 fields                  431                 200                 431                 431
```

- **Two `Host` lines: none of the four refuses.** Node.js, Java and `http.server` hand the first one to the program, `wsgiref` joins both.
- **Two `Authorization` lines: the same picture.** If a gateway checks the last token and a service uses the first, nothing was checked.
- **Two `X-Forwarded-For` lines** are legal, and still two of the usual ways to read them lose something. Java's `getFirst` and Python's `get` return the first line only. If a proxy adds a line of its own instead of appending to the old one, that first line is the caller's claim. Ask for all lines.
- **Two lengths**: Node.js and Java refuse. The two of Python take the first.
- **No `Host`** must be a 400 too [[20]](#r20). Only Node.js says so.
- **A blank before the colon**: refused by Node.js and Java. In both of Python the header section simply ends there. This line and all lines after it are gone, as the next row shows, and the answer is still 200. If a length was among them, the content is taken for the next request.
- **`X-Tag` and `X_Tag`** are two fields everywhere but in `wsgiref`, where they melt into one. That's the hole of [untrusted fields](#pp-11).
- **The last four rows are limits.** Node.js stops at 16 KiB in all and at 1,000 lines, `http.server` and `wsgiref` at 64 KiB per line and 100 lines. Java let all four pass.

**Why it matters: a chain of two.** In 2016 researchers tested 33 programs, from servers and caches to firewalls and CDNs, with requests that name a host in more than one way. Of 396 pairs of neighbors, 202 could be made to disagree about the host [[23]](#r23). The front allows the first host, the back serves the second: the suitcase passes Rui's list and leaves through Tiago's door.

**With two lengths it gets worse**, because the length says where a message *ends*:

![Three rows with the same bytes. What travels: Bruno's head, the word hello, a hidden start of a request, and then Livia's request. The front with length 41 sees Bruno's request and Livia's. The service with length 5 ends Bruno's request after hello, and reads the hidden start and Livia's lines as one request](./figures/two-lengths.svg)
*Figure 14: Bruno sends one request with `Content-Length: 41` and `Content-Length: 5`. Between the front and the service runs one connection for everybody, so his 36 leftover bytes become the beginning of Livia's request. Widths aren't to scale. The bytes are those of step2.py.*

This is **request smuggling**. The variants with `Transfer-Encoding`, and what each cure stops, are in [HTTP/1.1](../../../networking/http-versions/http-1-1/README.md). For this page one sentence is enough: a machine that passes a message on writes the lines about its length itself, and never copies them.

Sources: [[20]](#r20)[[23]](#r23)

<a id="sf-20"></a>
## `SF-20` Connection Field Tricks
<!-- Split Readings |  | How a stranger makes a proxy remove its own line -->
Rui takes off every tag that's marked "for this flight only". What if Bruno marks the sticker "seen in Lisbon" that way?

`Connection` is a list of names, and it comes from a stranger. Nothing stops them from naming a field that the proxy itself is about to write. What happens depends on the order of two steps:

```text
Bruno sends:   Connection: close, X-Forwarded-For

proxy adds, then strips                            proxy strips, then adds
1  X-Forwarded-For: 198.51.100.7   added           1  remove what Connection names   (nothing there yet)
2  Connection names it: removed                    2  X-Forwarded-For: 198.51.100.7   added
3  the service sees no address                     3  the service sees 198.51.100.7
```

[Exercise 3](#by-28) runs both orders.

- **It happened**: Apache HTTP Server up to 2.4.53 could lose its `X-Forwarded-*` fields this way. The advisory says it "may be used to bypass IP based authentication" on the server behind it (CVE-2022-31813, fixed in 2.4.54) [[24]](#r24).
- **Why a missing line is dangerous**: code often reads "no `X-Forwarded-For`" as "a call from inside". The service should treat a missing line as an error, because the gateway always writes it.
- **Go's `ReverseProxy`** depends on how you use it. With `Rewrite`, the named fields and nine known ones are gone before your code writes. With the older `Director`, which is deprecated, they're removed *after* your code ran. Then `Connection: Orchard-Account` removes the field that you've just written [[25]](#r25).
- **NGINX does it differently.** It looks in `Connection` only for `close` and `keep-alive`, and by default sends no `Connection` field to the machine behind it [[12]](#r12)[[26]](#r26). A named field stays, against the letter of the standard, and the trick ends there. It comes back with the line `proxy_set_header Connection $http_connection`, which hands the stranger's list to the next machine.

The other direction exists too. A stranger who writes `Connection: Content-Length` hopes that the proxy removes the length and leaves the content. The program below refuses that ([step 3](#by-26)).

Sources: [[12]](#r12)[[24]](#r24)[[25]](#r25)[[26]](#r26)

<a id="rc-21"></a>
## `RC-21` Next.js Middleware Bypass (2025)
<!-- Real Cases | Tags that were believed | How one line that was meant for inside switched off the login check -->
**What people saw.** Next.js is a framework for websites. Many sites use its **middleware**, a piece of code that runs before a page, to check whether a visitor is logged in. In early 2025 two researchers, Rachid Allam and Yassir Alam, found that one header line made the server skip it [[27]](#r27)[[28]](#r28):

```text
GET /dashboard/admin HTTP/1.1
Host: shop.example
x-middleware-subrequest: middleware:middleware:middleware:middleware:middleware
```

**What happened inside.** Middleware can itself fetch a page of the same site. Then it would run again, fetch again, and never end. So Next.js marked such inner requests with a field of its own, `x-middleware-subrequest`, to say that the middleware had already run. In the newer versions it counted how often the name of the middleware stands in the value. From 5 on it let the request pass without running it [[28]](#r28).

```mermaid
sequenceDiagram
    participant B as Visitor<br/>without login
    participant R as Next.js server
    participant M as Middleware<br/>(login check)
    participant P as Page
    B->>R: GET /dashboard/admin
    R->>M: may they?
    M-->>B: no, go to the login
    B->>R: the same, plus<br/>x-middleware-subrequest
    Note over R: name found 5 times:<br/>"it has already run"
    R->>P: middleware skipped
    P-->>B: the page
```
*Figure 15: The mark was meant for the server's own requests. The server had no way to see that this one came from outside.*

**The cause** was a field that only the server should write, read from requests that anybody can send. The names of the possible values are known, because the file is called `middleware` in every project.

| Time (GMT) | What happened [[27]](#r27) |
|---|---|
| 27 February, 06:03 | The report arrives. It names only old versions, so it gets a lower priority |
| 1 March | A second mail says that newer versions are affected too |
| 14 March, 17:18 | The report goes to the Next.js team, which confirms it |
| 17 March, 22:44 | Version 14.2.25 with the repair, 15.2.3 follows at 00:23 |
| 21 March, 10:17 | CVE-2025-29927 becomes public |
| 22 and 23 March | Repairs for the old versions 13 and 12 |

From the first report to the first repair of a current version it took 18 days and 17 hours, from the confirmation 3 days and 5 hours (**calc**).

**What was changed.** The server now checks the field, and removes it if it isn't its own. For sites that couldn't update, the advice was to filter the field out before the request reaches Next.js. Affected were sites that people ran themselves, with `next start` or `output: 'standalone'`, in all versions from 11.1.4 up to the repairs 12.3.5, 13.5.9, 14.2.25 and 15.2.3 [[33]](#r33). Vercel, the company behind Next.js, writes that its own platform, Netlify and Cloudflare Workers weren't, because the routing there runs in a separate system. It also writes that middleware shouldn't be the only protection of a page [[27]](#r27).

*In the language of the airport*: Rui waved through every bag with "already checked" on it, and the words were printed in the manual.

Sources: [[27]](#r27)[[28]](#r28)[[33]](#r33)

<a id="rc-22"></a>
## `RC-22` New Relic's Internal API (2019)
<!-- Real Cases |  | How a hidden request and two internal lines made a stranger an administrator -->
**What people saw.** In August 2019 James Kettle of PortSwigger published how he had smuggled requests past the front servers of well-known sites, within their programs that pay for such reports. One of them was `login.newrelic.com` [[29]](#r29).

**What happened inside**, step by step:

1. **Two machines disagreed.** His request had two `Transfer-Encoding` lines, `chunked` and `cow`, and a length. One request for the front was two requests for the machine behind it.
2. **The front's own lines leaked.** He placed the hidden request so that the login page printed the beginning of the next one back as the "email address". So he saw what the front adds: `X-Forwarded-For`, `X-Forwarded-Proto`, three lines about the encryption, and `x-nr-external-service: external`.
3. **A missing line was read as "from inside".** His hidden requests hadn't passed the front in the normal way, so they didn't have the mark `external`. His conclusion was that the system took them for its own.
4. **Two lines made him an administrator.** He knew their names from an earlier finding: `Service-Gateway-Account-Id` and `Service-Gateway-Is-Newrelic-Admin: true`. The internal API answered with `"is_newrelic_admin": true`.

```mermaid
sequenceDiagram
    participant K as Kettle
    participant F as Front<br/>(F5 gateway)
    participant S as Systems inside
    K->>F: one request, with<br/>a second one hidden in it
    F->>S: passes on the bytes
    Note over S: sees two requests
    Note over S: the second one says<br/>Is-Newrelic-Admin: true
    S-->>F: answer for an<br/>administrator
    F-->>K: passed back
```
*Figure 16: The front would have been the place to remove the word "Admin". It never saw a second request.*

**What was changed.** New Relic put a quick repair in place and named a weakness in an F5 gateway as the root cause. When Kettle published, he knew of no patch for it. A later note in his post says that F5 issued the advisory K50375550 on 25 August 2019 [[29]](#r29). What New Relic paid isn't in the post. The largest sums that it names are 18,900 and 20,000 dollars from PayPal, for a page that [HTTP/1.1](../../../networking/http-versions/http-1-1/README.md) tells in full, and in all more than 70,000 dollars.

**Our reading**: smuggling opened the door, but the damage came from the second mistake. Everything behind the front believed a plain word. With a signed proof instead of `Is-Newrelic-Admin: true`, the hidden request would have reached the API and got a refusal.

*In the language of the airport*: Bruno's bag had a second bag inside. Behind the counter nobody asked where it came from, and it had "CREW" on it.

Sources: [[29]](#r29)

<a id="rc-23"></a>
## `RC-23` Stack Overflow's Admin Menu (told in 2012)
<!-- Real Cases |  | How a harmless proxy made a visitor an administrator by accident -->
**What people saw.** Anthony Ferrara, a developer, was a regular in the chat of Stack Overflow. One day he noticed detailed error messages on the main site, and then a new item in the chat's menu: "Admin". He clicked, and had full access, with a window to query any of the databases. He told a moderator [[30]](#r30).

```mermaid
sequenceDiagram
    participant B as Ferrara's browser
    participant Q as Squid, his proxy
    participant I as Web server (IIS)
    participant A as Stack Overflow's<br/>program
    B->>Q: request through a tunnel,<br/>seems to come from 127.0.0.1
    Q->>I: adds X-Forwarded-For:<br/>127.0.0.1
    Note over I: replaces the address<br/>of the connection
    I->>A: caller is 127.0.0.1
    A-->>B: page with the item "Admin"
```
*Figure 17: Each program did what it was set up to do. The address of a stranger's browser became "this computer".*

**What happened inside.** He hadn't attacked anything. The firewall at his work broke modern websites, so his browser went through a tunnel to a server of his own, where the proxy Squid ran. From Squid's view, the browser sat on the same machine. So it added, quite correctly:

```text
X-Forwarded-For: 127.0.0.1
```

`127.0.0.1` means "this computer". The programmers of Stack Overflow had done one thing right: they didn't read `X-Forwarded-For`. They asked the web server for the address of the connection. But the web server, IIS, was set up to replace that address with the one from `X-Forwarded-For`, if there was one. So the site saw a visitor who seemed to sit at the server itself, and by his account that was enough for an administrator's rights.

**What was changed.** By his account the cause was found in about 10 minutes, a first protection stood about 10 minutes later, and the full repair took a few hours [[30]](#r30). He wrote it down in November 2012, almost two years later.

Whoever reads from the right would have seen his server's address, which isn't a trusted one. And the application would have needed to know that "the address of the connection" was no longer that.

*In the language of the airport*: his suitcase had a sticker "never left the building", put on by an honest colleague at another airport.

Sources: [[30]](#r30)

# Build your own
You build Joana's counter: a program that reads tags, a chain in which two machines read them differently, and the front that stops it. Python 3.9 or later is enough. All of it runs inside your own computer.

<a id="by-24"></a>
## `BY-24` Header Parser
<!-- Build Your Own | From a parser to a chain | A reader for header lines that refuses what two machines could read differently -->
A reader for tags has to be picky. This one turns bytes into a list of names and values, keeps the order and the doubles, and refuses what's broken. Make a folder, open a terminal in it, and keep all files of this chapter there, because each step uses the ones before it. Save this one as `step1.py` and start it with `python3 step1.py`.

```python
# Step 1: read the header lines of a request. Run: python3 step1.py
import string

TOKEN = set(string.ascii_letters + string.digits + "!#$%&'*+-.^_`|~")

class Bad(Exception):
    """The request is refused with 400."""

def read_head(raw):
    """Bytes up to the empty line -> (start line, [(name, value), ...]), in their order."""
    start, *lines = raw.decode("latin-1").split("\r\n\r\n")[0].split("\r\n")
    fields = []
    for line in lines:
        name, colon, value = line.partition(":")
        if not colon or not name or set(name) - TOKEN:
            raise Bad(f"400 bad name in {line!r}")
        if set(value) & set("\r\n\0"):
            raise Bad(f"400 control byte in {line!r}")
        fields.append((name.lower(), value.strip(" \t")))
    return start, fields

def values(fields, name):
    return [v for n, v in fields if n == name]

if __name__ == "__main__":
    head = "GET /v1/orders/ord_7Q2M9KX4 HTTP/1.1\r\n"
    start, fields = read_head((head + "Host: api.orchard.example\r\naccept:application/json\r\n"
                               "X-Forwarded-For: 192.0.2.66\r\nX-Forwarded-For:  198.51.100.7 \r\n\r\n").encode())
    for name, value in fields:
        print(f"{name:16} {value}")
    print("combined:       ", ", ".join(values(fields, "x-forwarded-for")))
    for wrong in ("Authorization : Bearer a", "no colon here", ": no name", " folded line", "Back: x\nSet-Cookie: admin=1"):
        try:
            read_head((head + wrong + "\r\n\r\n").encode())
            print("accepted", repr(wrong))
        except Bad as why:
            print(why)
```

```text
$ python3 step1.py
host             api.orchard.example
accept           application/json
x-forwarded-for  192.0.2.66
x-forwarded-for  198.51.100.7
combined:        192.0.2.66, 198.51.100.7
400 bad name in 'Authorization : Bearer a'
400 bad name in 'no colon here'
400 bad name in ': no name'
400 bad name in ' folded line'
400 control byte in 'Back: x\nSet-Cookie: admin=1'
```

Two lines stay two lines in the list, and only `", ".join(...)` makes them one value. The five refusals are the grammar of [field lines](#ow-16): a blank before the colon, no colon, no name, a line that begins with a blank (an old way to continue the line above), and a line end inside a value.

<a id="by-25"></a>
## `BY-25` Two Machines, Two Readings
<!-- Build Your Own |  | Rui takes the first tag, Tiago the last: a chain that you can break -->
Now two machines in a row. The front reads a request, checks the host, and passes the bytes on as they came. The service behind it reads them again. Each has its habit: `first` or `last`. Save it as `step2.py`.

```python
# Step 2: two machines in a row, and each reads a doubled field in its own way. Run: python3 step2.py
import socket, threading
from step1 import read_head, values

SHOPS = {"shop.example"}                       # the front lets only this host through
first, last = (lambda found: found[0]), (lambda found: found[-1])

def read_request(stream, rule):
    """One request from a connection -> (start line, fields, head, body), or None at its end."""
    head = b""
    while not head.endswith(b"\r\n\r\n"):
        line = stream.readline()
        if not line:
            return None
        head += line
    start, fields = read_head(head)
    lengths = values(fields, "content-length")
    return start, fields, head, stream.read(int(rule(lengths))) if lengths else b""

def service(connection, rule):
    """The second machine. It answers each request with what it has understood."""
    with connection, connection.makefile("rb") as stream:
        while request := read_request(stream, rule):
            start, fields, head, body = request
            connection.sendall(f"{start.split()[1]} on {rule(values(fields, 'host'))}\n".encode())

class Front:
    """The first machine. It checks the host, then passes the bytes on as they came, all over one connection."""
    def __init__(self, front_rule, service_rule):
        self.rule = front_rule
        self.line, other = socket.socketpair()
        self.answers = self.line.makefile("rb")
        threading.Thread(target=service, args=(other, service_rule), daemon=True).start()

    def handle(self, raw):
        ours, theirs = socket.socketpair()     # the caller's own connection
        with ours, theirs, theirs.makefile("rb") as stream:
            ours.sendall(raw)
            start, fields, head, body = read_request(stream, self.rule)
        if self.rule(values(fields, "host")) not in SHOPS:
            return "403 from the front"
        self.line.sendall(head + body)
        return "200 " + self.answers.readline().decode().strip()

TWO_HOSTS = b"GET /orders HTTP/1.1\r\nHost: shop.example\r\nHost: admin.example\r\n\r\n"
HIDDEN = b"GET /orders?all=1 HTTP/1.1\r\nX-Rest: "
TWO_LENGTHS = (b"POST /note HTTP/1.1\r\nHost: shop.example\r\nContent-Length: %d\r\nContent-Length: 5\r\n\r\nhello" % (5 + len(HIDDEN))) + HIDDEN
LIVIA = b"GET /orders/4 HTTP/1.1\r\nHost: shop.example\r\n\r\n"

if __name__ == "__main__":
    for name, rules in (("both read the first", (first, first)), ("first, then last", (first, last))):
        front = Front(*rules)
        print(name)
        print("  Bruno, two hosts   :", front.handle(TWO_HOSTS))
        print("  Bruno, two lengths :", front.handle(TWO_LENGTHS))
        print("  Livia, /orders/4   :", front.handle(LIVIA))
```

```text
$ python3 step2.py
both read the first
  Bruno, two hosts   : 200 /orders on shop.example
  Bruno, two lengths : 200 /note on shop.example
  Livia, /orders/4   : 200 /orders/4 on shop.example
first, then last
  Bruno, two hosts   : 200 /orders on admin.example
  Bruno, two lengths : 200 /note on shop.example
  Livia, /orders/4   : 200 /orders?all=1 on shop.example
```

With the same habit on both sides Bruno gets nothing. With different habits he gets both: a page of `admin.example`, although the front lets only `shop.example` through, and Livia gets an answer to a question that Bruno wrote. **Break it** the other way around in your head: no line of `service` is wrong, and no line of `Front` either.

Use this against your own two programs only. Against a system of somebody else it's an attack, and it hits strangers like Livia first.

<a id="by-26"></a>
## `BY-26` Strict Front
<!-- Build Your Own |  | Joana's three rules as a function: refuse, remove, then write -->
Joana's rules become one function. It refuses what's there twice, removes what's for this hop or only for insiders, and then writes a new header section. The order matters, and so does the last `if`: the length is counted, never copied. Save it as `step3.py`.

```python
# Step 3: a front that unpacks the tags and writes new ones. Run: python3 step3.py
from step1 import Bad, read_head, values
from step2 import HIDDEN, TWO_HOSTS, TWO_LENGTHS

ONCE = {"host", "content-length", "transfer-encoding", "authorization"}            # twice is an error
THIS_HOP = {"connection", "keep-alive", "proxy-connection", "te", "transfer-encoding", "upgrade"}
OURS = {"orchard-account", "x-request-id"}                                         # only our gateway may write these

def forward(raw_head, body, peer, me, write=()):
    """The head for the next machine: refuse, remove, then add. `write` holds the fields that this machine vouches for."""
    start, fields = read_head(raw_head)
    for name in ONCE:
        if len(values(fields, name)) > 1:
            raise Bad(f"400 {name} twice")
    if len(values(fields, "host")) != 1 or values(fields, "transfer-encoding"):
        raise Bad("400 no host, or a body in pieces (this small front can't read those)")
    named = {n.strip().lower() for v in values(fields, "connection") for n in v.split(",")}
    if named & ONCE:
        raise Bad("400 Connection names a field that everybody needs")
    gone = THIS_HOP | named
    kept = [(n, v) for n, v in fields if n not in gone | OURS and "_" not in n and n != "content-length"]
    path = {n: ", ".join(values(kept, n) + [new]) for n, new in (("x-forwarded-for", peer), ("via", "1.1 " + me))}
    kept = [(n, v) for n, v in kept if n not in path] + list(path.items()) + list(write)
    if body:
        kept.append(("content-length", str(len(body))))                            # counted here, never copied
    return start + "\r\n" + "".join(f"{n}: {v}\r\n" for n, v in kept) + "\r\n"

if __name__ == "__main__":
    for name, raw in (("two hosts", TWO_HOSTS), ("two lengths", TWO_LENGTHS)):
        head, _, body = raw.partition(b"\r\n\r\n")
        try:
            print(forward(head, body, "198.51.100.7", "cdn"))
        except Bad as why:
            print(f"{name:12}: {why}")
    tricks = ("GET /orders HTTP/1.1\r\nHost: shop.example\r\nConnection: close, X-Forwarded-For\r\nX-Forwarded-For: 192.0.2.66\r\n"
              "Orchard-Account: acct_1ADMIN00\r\nOrchard_Account: acct_1ADMIN00")
    out = forward(tricks.encode(), b"", "198.51.100.7", "cdn", [("orchard-account", "acct_9BRUNO77")])
    print(out.strip())
    assert "ADMIN" not in out and "198.51.100.7" in out
    try:
        forward(b"POST /note HTTP/1.1\r\nHost: shop.example\r\nConnection: Content-Length\r\nContent-Length: 5", b"hello", "198.51.100.7", "cdn")
    except Bad as why:
        print("hidden length:", why)
```

```text
$ python3 step3.py
two hosts   : 400 host twice
two lengths : 400 content-length twice
GET /orders HTTP/1.1
host: shop.example
x-forwarded-for: 198.51.100.7
via: 1.1 cdn
orchard-account: acct_9BRUNO77
hidden length: 400 Connection names a field that everybody needs
```

Both tricks of step 2 end with 400. In the third request four things were tried at once: removing the proxy's own address line with `Connection`, a false address, the false account, and the same with an underscore. None is left. This front drops every name with an underscore, as NGINX does, because `X_Forwarded_For` could melt into the real field further back. Because `Connection` named it, even the claim `192.0.2.66` is gone. The last request wanted the length removed and is refused.

**When strictness hurts**: the standard allows a receiver to accept `Content-Length: 5` twice if both values are the same [[20]](#r20). This front refuses that as well. If an old client of yours does it, you'll hear from its owner.

Sources: [[20]](#r20)

<a id="by-27"></a>
## `BY-27` Client IP Behind Two Proxies
<!-- Build Your Own |  | The whole way of one request, and who the caller is at its end -->
The last step joins everything: Bruno's request passes the CDN and the gateway, and the service finds out who he is. Save it as `step4.py`.

```python
# Step 4: the whole way, and who is the caller? Run: python3 step4.py          break it: python3 step4.py leftmost
import sys
from ipaddress import ip_address, ip_network
from step1 import Bad, read_head, values
from step3 import forward

TRUSTED = [ip_network("203.0.113.0/24"), ip_network("10.20.0.0/24")]   # CDN, gateways

ACCOUNTS = {"Bearer bruno-token": "acct_9BRUNO77", "Bearer livia-token": "acct_5H8T2LWC"}

def leftmost(peer, chain):                    # wrong: the left end belongs to the caller
    return chain.split(",")[0].strip()

def client_ip(peer, chain):                   # from the right, until the first machine that isn't ours
    for hop in reversed([h.strip() for h in chain.split(",") if h.strip()] + [peer]):
        try:
            if not any(ip_address(hop) in net for net in TRUSTED):
                return hop
        except ValueError:                    # not an address: stop believing
            break
    return None                               # no caller found: refuse, don't guess

def journey(raw_head, caller):
    """The head at each stop: as sent, as the gateway gets it, as the service gets it."""
    at_gateway = forward(raw_head, b"", caller, "cdn")
    token = values(read_head(at_gateway.encode())[1], "authorization")
    if not token or token[0] not in ACCOUNTS:                          # the gateway looks up the token
        raise Bad("401 no valid token")
    at_service = forward(at_gateway.encode(), b"", "203.0.113.20", "gw3", [("orchard-account", ACCOUNTS[token[0]]), ("x-request-id", "req_51c0")])
    return [raw_head.decode(), at_gateway, at_service]

BRUNO = (b"GET /v1/orders/ord_7Q2M9KX4 HTTP/1.1\r\nHost: api.orchard.example\r\nConnection: keep-alive\r\nAuthorization: Bearer bruno-token\r\n"
         b"X-Forwarded-For: 192.0.2.66\r\nOrchard-Account: acct_1ADMIN00\r\n\r\n")

def limit(who, requests, bucket=100):
    """How many of the requests pass if each address may send 100."""
    used, passed = {}, 0
    for i in range(requests):
        address = who("10.20.0.8", f"192.0.2.{i % 250}, 198.51.100.7, 203.0.113.20")
        used[address] = used.get(address, 0) + 1
        passed += used[address] <= bucket
    return passed

if __name__ == "__main__":
    if sys.argv[1:] == ["leftmost"]:
        for who in (leftmost, client_ip):
            print(f"{who.__name__:9}: {limit(who, 20_000):6,} of 20,000 requests of one caller pass a limit of 100 per address")
        assert limit(client_ip, 20_000) == 100 and limit(leftmost, 20_000) == 20_000
    else:
        assert client_ip("10.20.0.8", "") is client_ip("10.20.0.8", "unknown") is None
        for stop, head in zip(("sent by Bruno", "at the gateway", "at the service"), journey(BRUNO, "198.51.100.7")):
            print(f"--- {stop}\n" + head.strip())
        chain = values(read_head(head.encode())[1], "x-forwarded-for")[0]
        print("--- who is it?")
        for name, peer, line in (("through the gateway", "10.20.0.8", chain), ("around the gateway", "198.51.100.7", "192.0.2.66")):
            print(f"{name}: leftmost {leftmost(peer, line)}, from the right {client_ip(peer, line)}")
            assert client_ip(peer, line) == "198.51.100.7"
        try:
            journey(BRUNO.replace(b"bruno-token", b"guess"), "198.51.100.7")
        except Bad as why:
            print("with a guessed token:", why)
```

```text
$ python3 step4.py
--- sent by Bruno
GET /v1/orders/ord_7Q2M9KX4 HTTP/1.1
Host: api.orchard.example
Connection: keep-alive
Authorization: Bearer bruno-token
X-Forwarded-For: 192.0.2.66
Orchard-Account: acct_1ADMIN00
--- at the gateway
GET /v1/orders/ord_7Q2M9KX4 HTTP/1.1
host: api.orchard.example
authorization: Bearer bruno-token
x-forwarded-for: 192.0.2.66, 198.51.100.7
via: 1.1 cdn
--- at the service
GET /v1/orders/ord_7Q2M9KX4 HTTP/1.1
host: api.orchard.example
authorization: Bearer bruno-token
x-forwarded-for: 192.0.2.66, 198.51.100.7, 203.0.113.20
via: 1.1 cdn, 1.1 gw3
orchard-account: acct_9BRUNO77
x-request-id: req_51c0
--- who is it?
through the gateway: leftmost 192.0.2.66, from the right 198.51.100.7
around the gateway: leftmost 192.0.2.66, from the right 198.51.100.7
with a guessed token: 401 no valid token
```

The three parts are the lines of the [slow motion](#ow-15) at 0, 40.1 and 41.0 ms. "Around the gateway" is a call that reaches the service directly. Its peer isn't trusted, so the list isn't even read. If the list is empty or broken behind a trusted peer, `client_ip` returns `None`, and the service has to refuse. And a guessed token ends at the gateway with 401: the account is written only after the check has succeeded.

**Break it**: `python3 step4.py leftmost` takes the left end, as many programs do. The result stands in [X-Forwarded-For](#pp-10): 20,000 of 20,000 requests pass a limit of 100.

<a id="by-28"></a>
## `BY-28` Exercises
<!-- Build Your Own |  | Four small changes, with complete answers that all run -->
1. **Easy.** Give the front a limit: more than 8,192 B of header lines are refused with 431, before anything is parsed. Does a token with 170 extra groups of 44 characters pass, and one with 200?
2. **Medium.** Orchard puts a third machine, `10.30.0.5`, between the gateway and the service. What does "always the second entry from the right" find? What does `client_ip` find, before and after the new network is in the list?
3. **Medium.** Write a proxy that adds `X-Forwarded-For` first and removes the fields named in `Connection` afterwards. Send it `Connection: close, X-Forwarded-For`. Then swap the two steps.
4. **Harder.** Join these two `Set-Cookie` lines with a comma, and split the result again: `sid=31d4; Expires=Wed, 23 Dec 2026 09:00:00 GMT` and `lang=pt`. How many cookies do you get?

<details>
<summary>Answers</summary>

All four are in one file. Save it as `answers.py` next to the steps.

```python
# The answers to the exercises. Run: python3 answers.py 1 (or 2, 3, 4)
import sys
from ipaddress import ip_network
import step4
from step1 import Bad, read_head, values
from step3 import THIS_HOP, forward

def one():                                          # a limit before anything is parsed
    def limited(raw, peer, most=8192):
        if len(raw) > most:
            raise Bad(f"431 {len(raw):,} B of header lines, {most:,} allowed")
        return forward(raw, b"", peer, "cdn")
    head = "GET /orders HTTP/1.1\r\nHost: shop.example\r\nAuthorization: Bearer "
    for groups in (170, 200):                       # each group name makes the token 44 characters longer
        try:
            limited((head + "t" * (274 + 44 * groups)).encode(), "198.51.100.7")
            print(f"{groups} groups: passed")
        except Bad as why:
            print(f"{groups} groups: {why}")

def two():                                          # a third machine of ours, 10.30.0.5, appears behind the gateway
    chain, peer = "192.0.2.66, 198.51.100.7, 203.0.113.20, 10.20.0.8", "10.30.0.5"
    print("always the 2nd entry from right:", chain.split(", ")[-2])
    print("networks, new one forgotten    :", step4.client_ip(peer, chain))
    step4.TRUSTED.append(ip_network("10.30.0.0/24"))
    print("networks, new one added        :", step4.client_ip(peer, chain))

def three():                                        # Connection: close, X-Forwarded-For
    sent = [("connection", "close, X-Forwarded-For"), ("host", "shop.example")]
    def strip(fields):
        named = {n.strip().lower() for v in values(fields, "connection") for n in v.split(",")}
        return [(n, v) for n, v in fields if n not in named | THIS_HOP]
    add = lambda fields: fields + [("x-forwarded-for", "198.51.100.7")]
    print("adds, then strips:", values(strip(add(sent)), "x-forwarded-for"))
    print("strips, then adds:", values(add(strip(sent)), "x-forwarded-for"))

def four():                                         # Set-Cookie joined with a comma, then taken apart again
    lines = ["sid=31d4; Expires=Wed, 23 Dec 2026 09:00:00 GMT", "lang=pt"]
    print(f"sent {len(lines)} lines, joined and split again: {len(', '.join(lines).split(', '))} parts")
    for part in ", ".join(lines).split(", "):
        print("  ", part)

if __name__ == "__main__":
    {"1": one, "2": two, "3": three, "4": four}[sys.argv[1] if len(sys.argv) > 1 else "1"]()
```

```text
$ python3 answers.py 1
170 groups: passed
200 groups: 431 9,138 B of header lines, 8,192 allowed
```

170 groups fit, 200 don't. The check looks at the bytes as they arrive. A program that parses first has already done the work that the limit should save.

```text
$ python3 answers.py 2
always the 2nd entry from right: 203.0.113.20
networks, new one forgotten    : 10.30.0.5
networks, new one added        : 198.51.100.7
```

The fixed count now finds the CDN for everybody. The list finds the new machine as long as nobody has added it, also for everybody. Both mistakes give all callers one address, and so one shared limit.

```text
$ python3 answers.py 3
adds, then strips: []
strips, then adds: ['198.51.100.7']
```

```text
$ python3 answers.py 4
sent 2 lines, joined and split again: 3 parts
   sid=31d4; Expires=Wed
   23 Dec 2026 09:00:00 GMT
   lang=pt
```

Two cookies went in, three pieces came out, and the first one has lost its date. That's why `Set-Cookie` is never joined.

</details>

The other programs of this page: `python3 same_question.py` asks the four servers, `python3 overhead.py order` and `python3 overhead.py page` count the bytes (both need Node.js, the first one Java too), and `python3 journey.py` prints the times.

# Reference
What people get wrong, where to look when something breaks, and the fields an API meets.

<a id="rf-29"></a>
## `RF-29` Common Misconceptions
<!-- Reference | Lookup, terms and sources | What people believe about headers, and what they see when it goes wrong -->
| People say | In fact |
|---|---|
| "`X-Forwarded-For` tells me the caller" | it's a list, and its left end is written by the caller. Read it from the right ([PP-10](#pp-10)) |
| "Nobody knows the name of our internal header" | names leak in error pages, code and answers. New Relic's did ([RC-22](#rc-22)) |
| "HTTPS protects the headers" | on the way between two machines. Each proxy that ends the encryption reads and writes all of them |
| "HTTP/2 makes headers free" | a token is sent in full each time: 223 of 260 B ([LC-14](#lc-14)) |
| "Two lines with one name are the same as one with a comma" | only if the field is a list, and never for `Set-Cookie` ([MF-06](#mf-06)) |
| "End-to-end fields arrive as they were sent" | a proxy passes them on, and may add to some, such as `Via` |
| "Too large headers give a 431" | NGINX says 400, and on HTTP/2 it ends the connection ([LC-13](#lc-13)) |

Header mistakes show up far from their cause, because each machine alone does something reasonable:

| What people see | Cause | Repair |
|---|---|---|
| A client loses a field after the move to HTTP/2 | it looks for `Orchard-Version` with these capitals, and names now arrive in lower case [[6]](#r6) | compare without case |
| 401 after a redirect to another host | the client drops `Authorization` on purpose. Go keeps it only for the same domain and its subdomains [[31]](#r31) | call the final host directly |
| Internal page open to the world | a missing `X-Forwarded-For` was read as "from inside" ([SF-20](#sf-20)) | missing means refused |
| All callers share one limit | the service uses the address of its peer, the gateway | read the list from the right |
| 400 for one customer only | their token doesn't fit into 8 KiB | [LC-13](#lc-13) |

Sources: [[6]](#r6)[[31]](#r31)

<a id="rf-30"></a>
## `RF-30` Header Field Table
<!-- Reference |  | The fields an API meets: who writes them, list or single, and what they decide -->
Q = in requests, R = in answers. "Writer" is who may be believed.

| Field | | List? | Writer | What it decides | More in |
|---|---|---|---|---|---|
| `Host` | Q | single | client | which site is asked | [HTTP/1.1](../../../networking/http-versions/http-1-1/README.md) |
| `Authorization` | Q | single | client, then checked | who asks | [LC-14](#lc-14) |
| `Accept`, `Accept-Language` | Q | list | client | format of the answer | [Content Negotiation](../content-negotiation/README.md) |
| `Accept-Encoding`, `Content-Encoding` | Q, R | list | both ends | compression | [Response Compression](../response-compression/README.md) |
| `Content-Type`, `Content-Length` | Q, R | single | sender of the content | how to read it, where it ends | [Body](../body/README.md) |
| `ETag` | R | single | service | which version this is | [HTTP Caching](../http-caching/README.md) |
| `Cache-Control`, `Vary` | Q, R | list | service | may an old answer be used | [HTTP Caching](../http-caching/README.md) |
| `If-Match`, `If-None-Match` | Q | list | client | only if unchanged, only if changed | [Conditional Requests](../../correctness-patterns/conditional-requests/README.md) |
| `Cookie`, `Set-Cookie` | Q, R | neither | browser, service | session | [Cookies](../cookies/README.md) |
| `Location` | R | single | service | where the new or moved thing is | [3xx Redirection](../../http-status-codes/3xx-redirection/README.md) |
| `Retry-After` | R | single | service, gateway | when to come back | [429 & Retry-After](../../rate-limiting/429-retry-after/README.md) |
| `Connection`, `Transfer-Encoding`, `Upgrade` | Q, R | list | neighbor | this hop only | [PP-09](#pp-09) |
| `X-Forwarded-For`, `Forwarded`, `Via` | Q | list | your proxies | the way so far | [PP-10](#pp-10) |
| `traceparent`, `X-Request-Id` | Q, R | single | your border | which log lines belong together | [PP-12](#pp-12) |
| `Idempotency-Key` | Q | single | client | same action, sent again | [Idempotency](../../correctness-patterns/idempotency/README.md) |
| `Orchard-Account` | Q | single | gateway only | for whom the service works | [PP-11](#pp-11) |

<a id="rf-31"></a>
## `RF-31` Formulas & Glossary
<!-- Reference |  | The sums of this page, and its terms with the suitcase next to them -->
| Sum | Formula | Example |
|---|---|---|
| Size of a field line | name + 2 + value + 2 | `Host: api.orchard.example` = 4 + 2 + 19 + 2 = 27 B |
| Share of header lines | h / (h + content) | 400 / (400 + 261) = 60.5 % |
| Bytes a day on one hop | bytes × requests/s × 86,400 | 800 × 4,000 × 86,400 = 276.5 GB |
| Groups that fit into a limit | (limit − line without them) / 44 | (8,192 − 298) / 44 = 179 |

| Term | Meaning | At the airport |
|---|---|---|
| Field line | name, colon, value on one line | one tag |
| Field value | what all lines of one name say together | all tags with the same word |
| Header section | all field lines before the content | everything on the handle |
| Trailer section | field lines after the content | a tag that's written after weighing |
| End-to-end | for all receivers up to the last | "fragile" |
| Hop-by-hop | for the next machine only | "load last" |
| Trust border | first machine that's yours and checks | Joana's counter |
| Request smuggling | a hidden request that only the second machine sees | a bag in the bag |
| Structured Field | a field with a type from RFC 9651 | a tag with boxes to fill in |
| HPACK | the field compression of HTTP/2 | "tags as last time" |

<a id="rf-32"></a>
## `RF-32` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | RFC 9110, *HTTP Semantics*, sections 5.1 to 5.5, 6.5.1, 7.6.1, 7.6.3, 10.1.3, 2022 [link](https://www.rfc-editor.org/rfc/rfc9110.txt) | `read` |
| <a id="r2"></a>2 | P. M. Hallam-Baker, answer to R. Fielding on the mailing list of HTTP, "Re: Referer: (sic)", 10 March 1995 [link](https://lists.w3.org/Archives/Public/ietf-http-wg-old/1995JanApr/0109.html) | `read` |
| <a id="r3"></a>3 | RFC 1945, *HTTP/1.0*, section 10.13 Referer, 1996 [link](https://www.rfc-editor.org/rfc/rfc1945.txt) | `read` |
| <a id="r4"></a>4 | RFC 6648, *Deprecating the "X-" Prefix*, sections 2 and 3, 2012 [link](https://www.rfc-editor.org/rfc/rfc6648.txt) | `read` |
| <a id="r5"></a>5 | NGINX 1.30.9, `ngx_http_core_module.c`, defaults [link](https://raw.githubusercontent.com/nginx/nginx/release-1.30.9/src/http/ngx_http_core_module.c), and the manual on `large_client_header_buffers` [link](https://nginx.org/en/docs/http/ngx_http_core_module.html) | `read` |
| <a id="r6"></a>6 | RFC 9113, *HTTP/2*, sections 8.2 to 8.2.2 and 8.3.1, 2022 [link](https://www.rfc-editor.org/rfc/rfc9113.txt) | `read` |
| <a id="r7"></a>7 | NGINX manual, `ngx_http_realip_module` [link](https://nginx.org/en/docs/http/ngx_http_realip_module.html) | `read` |
| <a id="r8"></a>8 | RFC 7239, *Forwarded HTTP Extension*, sections 4 and 8.1, 2014 [link](https://www.rfc-editor.org/rfc/rfc7239.txt) | `read` |
| <a id="r9"></a>9 | NGINX manual, `ngx_http_proxy_module`, `proxy_set_header` [link](https://nginx.org/en/docs/http/ngx_http_proxy_module.html) | `read` |
| <a id="r10"></a>10 | Django, "Security releases issued", 13 January 2015 [link](https://www.djangoproject.com/weblog/2015/jan/13/security/) | `read` |
| <a id="r11"></a>11 | W3C, *Trace Context* [link](https://www.w3.org/TR/trace-context/) | `read` |
| <a id="r12"></a>12 | NGINX 1.30.9, `ngx_http_request.c`, header reading and `ngx_http_process_connection` [link](https://raw.githubusercontent.com/nginx/nginx/release-1.30.9/src/http/ngx_http_request.c), with the parser `ngx_http_parse.c` [link](https://raw.githubusercontent.com/nginx/nginx/release-1.30.9/src/http/ngx_http_parse.c) | `read` |
| <a id="r13"></a>13 | NGINX 1.30.9, `ngx_http_v2.c`, field and header limits [link](https://raw.githubusercontent.com/nginx/nginx/release-1.30.9/src/http/v2/ngx_http_v2.c) | `read` |
| <a id="r14"></a>14 | Node.js 26.14.0, `node_http_parser.cc`, `TrackHeader` and `TrackHeaderPair` [link](https://raw.githubusercontent.com/nodejs/node/v26.14.0/src/node_http_parser.cc), and `http.md`, `server.maxHeadersCount` and `clientError` [link](https://raw.githubusercontent.com/nodejs/node/v26.14.0/doc/api/http.md) | `read` |
| <a id="r15"></a>15 | Go 1.27.0, `net/http/server.go`, `DefaultMaxHeaderBytes`, `DefaultMaxHeaderValueCount`, `errTooLarge` [link](https://raw.githubusercontent.com/golang/go/go1.27.0/src/net/http/server.go) | `read` |
| <a id="r16"></a>16 | NGINX 1.30.9, `ngx_http_special_response.c`, 494 becomes 400 [link](https://raw.githubusercontent.com/nginx/nginx/release-1.30.9/src/http/ngx_http_special_response.c) | `read` |
| <a id="r17"></a>17 | Microsoft Entra documentation, "Access token claims reference", groups overage claim [link](https://learn.microsoft.com/en-us/entra/identity-platform/access-token-claims-reference) | `read` |
| <a id="r18"></a>18 | nghttp2 in Node.js 26.14.0, `nghttp2_hd.c`, `deflate_nv` [link](https://raw.githubusercontent.com/nodejs/node/v26.14.0/deps/nghttp2/lib/nghttp2_hd.c) | `read` |
| <a id="r19"></a>19 | RFC 7541, *HPACK*, section 7.1.3 Never-Indexed Literals, 2015 [link](https://www.rfc-editor.org/rfc/rfc7541.txt) | `read` |
| <a id="r20"></a>20 | RFC 9112, *HTTP/1.1*, sections 3.2, 5.1, 6.1 and 6.3, 2022 [link](https://www.rfc-editor.org/rfc/rfc9112.txt) | `read` |
| <a id="r21"></a>21 | GitHub REST API, `GET /repos/octocat/Hello-World`, answer of 24 December 2026 [link](https://api.github.com/repos/octocat/Hello-World) | `read` |
| <a id="r22"></a>22 | RFC 9651, *Structured Field Values for HTTP*, sections 3 and 4, appendix D, 2024 [link](https://www.rfc-editor.org/rfc/rfc9651.txt) | `read` |
| <a id="r23"></a>23 | J. Chen, J. Jiang, H. Duan and others, "Host of Troubles: Multiple Host Ambiguities in HTTP Implementations", ACM CCS 2016 [link](https://www.icir.org/vern/papers/host-of-troubles.ccs16.pdf) | `read` |
| <a id="r24"></a>24 | Apache HTTP Server 2.4 vulnerabilities, CVE-2022-31813, June 2022 [link](https://httpd.apache.org/security/vulnerabilities_24.html) | `read` |
| <a id="r25"></a>25 | Go 1.27.0, `httputil/reverseproxy.go`, `removeHopByHopHeaders` [link](https://raw.githubusercontent.com/golang/go/go1.27.0/src/net/http/httputil/reverseproxy.go) | `read` |
| <a id="r26"></a>26 | NGINX changes: 1.29.7 (no `Connection` field to the upstream by default), 1.29.8 (`max_headers`) [link](https://nginx.org/en/CHANGES) | `read` |
| <a id="r27"></a>27 | Vercel, "Postmortem on Next.js Middleware bypass", 25 March 2025 [link](https://vercel.com/blog/postmortem-on-next-js-middleware-bypass) | `read` |
| <a id="r28"></a>28 | R. Allam (zhero), "Next.js and the corrupt middleware", March 2025 [link](https://zhero-web-sec.github.io/research-and-things/nextjs-and-the-corrupt-middleware) | `read` |
| <a id="r29"></a>29 | J. Kettle, "HTTP Desync Attacks: Request Smuggling Reborn", PortSwigger, 7 August 2019 [link](https://portswigger.net/research/http-desync-attacks-request-smuggling-reborn) | `read` |
| <a id="r30"></a>30 | A. Ferrara, "Anatomy of an Attack: How I Hacked StackOverflow", November 2012 [link](https://blog.ircmaxell.com/2012/11/anatomy-of-attack-how-i-hacked.html) | `read` |
| <a id="r31"></a>31 | Go 1.27.0, `net/http/client.go`, `shouldCopyHeaderOnRedirect` [link](https://raw.githubusercontent.com/golang/go/go1.27.0/src/net/http/client.go) | `read` |
| <a id="r32"></a>32 | Cloudflare documentation, "Connection limits", request limits, opened in December 2026 [link](https://developers.cloudflare.com/fundamentals/reference/connection-limits/) | `read` |
| <a id="r33"></a>33 | Next.js, advisory GHSA-f82v-jwr5-mffw, "Authorization Bypass in Next.js Middleware", 21 March 2025 [link](https://github.com/vercel/next.js/security/advisories/GHSA-f82v-jwr5-mffw) | `read` |
