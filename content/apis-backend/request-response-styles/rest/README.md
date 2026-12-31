<!-- ENG-14.01 | deep | L -->
# REST
`ENG-14.01` [Backend & APIs](../../README.md) › API Contracts › Request-Response Styles · about 73 minutes

REST is a set of rules for how programs ask each other for things over the internet. The rules are so few and so general that a program in the middle, which has never heard of your shop, can still answer a question from a copy, repeat it when the line breaks, or hand it to any free server. After this page you can say what each rule buys and costs, protect a record that two people change at the same time, build a small REST server with a cache in front, and decide when another style is the better choice.

**Needs**: [HTTP/1.1](../../../networking/http-versions/http-1-1/README.md). **Leads to**: [Resource Modeling & Naming](../../contract-design/resource-modeling-naming/README.md), [GET (Retrieve data, safe, idempotent)](../../http-methods/get/README.md), [HTTP Caching (ETag, Cache-Control)](../../http-messages/http-caching/README.md), [gRPC](../grpc/README.md), [Backward Compatibility](../../contract-design/backward-compatibility/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 10 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Counter at the Town Hall Archive</a></td><td>How four forms are enough for thousands of folders</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Clerk Who Remembers</a></td><td>What happens when a clerk knows you by heart and then goes home</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Two Changes to One Folder</a></td><td>How a correct form wipes out somebody else's change, and how a number stops it</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Look Form That Destroys</a></td><td>Why everybody must be able to trust that looking changes nothing</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">From Archive to Web Shop</a></td><td>Which part of a web shop is the folder, the form, the clerk and the shelf</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 23 minutes</td></tr>
    <!-- Resources & Methods -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Resources & Methods</h3>
    <h8>Addresses, copies and forms</h8></td>
    <td nowrap><code>RR-06</code></td><td><a href="#rr-06">Resource & Representation</a></td><td>Why the row, the order and the JSON are three different things</td></tr>
    <tr><td nowrap><code>RR-07</code></td><td><a href="#rr-07">URL as Identifier</a></td><td>What must stay true about an address for ten years</td></tr>
    <tr><td nowrap><code>RR-08</code></td><td><a href="#rr-08">Methods & Status Codes</a></td><td>What each form promises to everybody who carries it</td></tr>
    <!-- Constraints -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Constraints</h3>
    <h8>Rules of the counter</h8></td>
    <td nowrap><code>AC-09</code></td><td><a href="#ac-09">Fielding's Six Constraints</a></td><td>Which rules make a system REST, and what each one costs</td></tr>
    <tr><td nowrap><code>AC-10</code></td><td><a href="#ac-10">Statelessness</a></td><td>What travels with each request, and what the server may remember</td></tr>
    <tr><td nowrap><code>AC-11</code></td><td><a href="#ac-11">Cacheability</a></td><td>What the stamp on an answer says, and what happens if it's missing</td></tr>
    <tr><td nowrap><code>AC-12</code></td><td><a href="#ac-12">Client-Server & Layered System</a></td><td>What each side can replace, and why the client can't tell how many boxes answered</td></tr>
    <tr><td nowrap><code>AC-13</code></td><td><a href="#ac-13">Hypermedia (HATEOAS)</a></td><td>What links in an answer replace, and why most clients still hard-code URLs</td></tr>
    <!-- Designing an API -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Designing an API</h3>
    <h8>From rules to endpoints</h8></td>
    <td nowrap><code>AP-14</code></td><td><a href="#ap-14">Order Life Cycle</a></td><td>Which requests take an order from the cart to the archive</td></tr>
    <tr><td nowrap><code>AP-15</code></td><td><a href="#ap-15">Actions & Reified State Changes</a></td><td>How to capture, cancel or refund with only a few methods</td></tr>
    <tr><td nowrap><code>AP-16</code></td><td><a href="#ap-16">Richardson Maturity Model</a></td><td>Which of the four levels Orchard needs, and what the last one buys</td></tr>
    <!-- Choosing a Style -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Choosing a Style</h3>
    <h8>Compared with numbers</h8></td>
    <td nowrap><code>ST-17</code></td><td><a href="#st-17">RPC, GraphQL & REST by Size</a></td><td>How many bytes the same order costs in five styles</td></tr>
    <tr><td nowrap><code>ST-18</code></td><td><a href="#st-18">Chatty Clients</a></td><td>What seven small requests cost on a phone, and three ways out</td></tr>
    <tr><td nowrap><code>ST-19</code></td><td><a href="#st-19">API Style Selection</a></td><td>Who calls, and which counter fits</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 27 minutes</td></tr>
    <!-- Two Writers -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Two Writers</h3>
    <h8>In slow motion</h8></td>
    <td nowrap><code>SM-20</code></td><td><a href="#sm-20">Lost Update in Slow Motion</a></td><td>How one comparison at 30.040 s saves a phone number</td></tr>
    <tr><td nowrap><code>SM-21</code></td><td><a href="#sm-21">ETag & If-Match on the Wire</a></td><td>The whole messages, and four ways in which the comparison fails</td></tr>
    <!-- Boxes in the Middle -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Boxes in the Middle</h3>
    <h8>What helpers do with a message</h8></td>
    <td nowrap><code>BX-22</code></td><td><a href="#bx-22">Sessions During a Deploy</a></td><td>How many logins are lost when six servers restart in turn</td></tr>
    <tr><td nowrap><code>BX-23</code></td><td><a href="#bx-23">Blind Proxy Experiment</a></td><td>What a proxy that knows no orders may answer, repeat and must not repeat</td></tr>
    <tr><td nowrap><code>BX-24</code></td><td><a href="#bx-24">Cache Lifetime & Origin Load</a></td><td>How many requests a copy saves that is good for one second</td></tr>
    <!-- Real APIs -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Real APIs</h3>
    <h8>What became of the rules</h8></td>
    <td nowrap><code>RA-25</code></td><td><a href="#ra-25">Links of GitHub</a></td><td>How a public API uses "see also", and what it weighs</td></tr>
    <tr><td nowrap><code>RA-26</code></td><td><a href="#ra-26">Public REST APIs</a></td><td>What Stripe, GitHub and Kubernetes kept of REST, and what they left out</td></tr>
    <tr><td nowrap><code>RA-27</code></td><td><a href="#ra-27">Fielding's Definition vs Usage</a></td><td>What the dissertation says and what people quote</td></tr>
    <tr><td nowrap><code>RA-28</code></td><td><a href="#ra-28">API Longevity</a></td><td>What the choice of a noun still costs ten years later</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What broke, and why</h8></td>
    <td nowrap><code>RC-29</code></td><td><a href="#rc-29">Google Web Accelerator, May 2005</a></td><td>How a helper that only looked deleted people's pages</td></tr>
    <tr><td nowrap><code>RC-30</code></td><td><a href="#rc-30">GitHub & Mass Assignment, March 2012</a></td><td>How one extra line on a form gave a stranger the key to a famous project</td></tr>
    <tr><td nowrap><code>RC-31</code></td><td><a href="#rc-31">Steam, Christmas 2015</a></td><td>How a shelf handed out other people's account pages</td></tr>
    <tr><td nowrap><code>RC-32</code></td><td><a href="#rc-32">Kubernetes Nodes & GET, January 2026</a></td><td>How a permission to look became a permission to run commands</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 10 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>A counter in four steps</h8></td>
    <td nowrap><code>BY-33</code></td><td><a href="#by-33">Look & File</a></td><td>A server that keeps sheets under addresses, in 55 lines</td></tr>
    <tr><td nowrap><code>BY-34</code></td><td><a href="#by-34">Replace With a Version</a></td><td>How to lose Ines's phone number, and how one comparison protects it</td></tr>
    <tr><td nowrap><code>BY-35</code></td><td><a href="#by-35">Cache in Front</a></td><td>A shelf that answers without knowing what an order is</td></tr>
    <tr><td nowrap><code>BY-36</code></td><td><a href="#by-36">Break It: GET That Deletes</a></td><td>How a helper empties your archive in four requests</td></tr>
    <tr><td nowrap><code>BY-37</code></td><td><a href="#by-37">Exercises</a></td><td>Four changes, from one line to eight clerks at once</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-38</code></td><td><a href="#rf-38">Common Mistakes</a></td><td>Which beliefs about REST are wrong, and why</td></tr>
    <tr><td nowrap><code>RF-39</code></td><td><a href="#rf-39">Formulas</a></td><td>The sums of this page in one table</td></tr>
    <tr><td nowrap><code>RF-40</code></td><td><a href="#rf-40">Glossary</a></td><td>Terms with their place in the archive</td></tr>
    <tr><td nowrap><code>RF-41</code></td><td><a href="#rf-41">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
The archive of a town hall. No computer needed.

<a id="id-01"></a>
## `ID-01` Counter at the Town Hall Archive
<!-- The Idea | A scene | How four forms are enough for thousands of folders -->
The archive in the cellar of the town hall keeps thousands of folders: building permits, leases, garden plots. Every folder has a number that never changes. Folder 2041 belongs to the Mill Garden, a small garden that a few neighbors share. On its sheet stand a phone number and the place where the key is kept.

![A narrow aisle between two high shelves full of old folders and bound papers, each with its place](./figures/archive-shelves.jpg)
*Figure 1: The part that visitors never see. Nobody could find a paper here by looking around, so each has a number and a place. This archive is on St Helena. Photo: Luke McKernan, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0), [source](https://commons.wikimedia.org/wiki/File:Archive_shelves_%2841054237191%29.jpg). Scaled down.*

Visitors never enter the cellar. They stand at a counter, and on the counter lie four kinds of forms:

- **LOOK**: show me a folder.
- **FILE NEW**: here's a new sheet, give it a number.
- **REPLACE**: here's a new sheet for this folder, take the old one out.
- **DESTROY**: this folder isn't needed any more.

![A counter with the four forms look, file new, replace and destroy. Ines asks for folder 2041, and Vera stands behind the counter. Behind a wall are a shelf with copies and the cellar with the folders](./figures/counter.svg)
*Figure 2: Four forms serve every folder. Ines can't see whether Vera goes to the cellar or only to the shelf with copies.*

A lease and a building permit have nothing in common, and still the same four forms serve both. Whoever has learned them once can use every folder in the house, and next week the archive in another town as well.

What Ines gets at the counter is a **copy** of the sheet. The folder stays in the cellar. The copy has a stamp: "good until Friday", or "ask again before you use it". And at the bottom of the sheet it says "see also: lease, folder 2077". So Ines finds the next folder without a map of the cellar.

Sometimes Vera is back after ten seconds. Then she had a copy on the shelf behind the wall and didn't go down at all. Ines doesn't notice, and she doesn't have to.

<a id="id-02"></a>
## `ID-02` Clerk Who Remembers
<!-- The Idea |  | What happens when a clerk knows you by heart and then goes home -->
Otto is a friendly clerk, and he remembers people. That's exactly what goes wrong.

![Four pictures. Ines asks Otto for folder 2041, and he keeps her in mind. At twelve Otto goes home. Ines asks Vera for page 2, and Vera knows nothing. With a complete form Vera can help at once](./figures/clerk.svg)
*Figure 3: What a clerk keeps in the head goes home with the clerk. What stands on the form can be read by any of them.*

1. At 11:55 Ines asks Otto for folder 2041, page 1.
2. At 12:00 Otto goes home. What he knew about Ines leaves with him.
3. At 12:05 Ines says "now page 2" to Vera. Page 2 of what? Ines has to start again.
4. So the archive makes a rule: **each form says everything that's needed**, who is asking, which folder, which page.

Ines writes a few more words each time. In return she can go to any clerk who's free. On a busy day the archive simply puts five more clerks at the counter, and on the first morning they can serve everybody.

<a id="id-03"></a>
## `ID-03` Two Changes to One Folder
<!-- The Idea |  | How a correct form wipes out somebody else's change, and how a number stops it -->
Tom belongs to the Mill Garden too. One morning he and Ines both want to change the sheet: Ines has a new phone number, and Tom moves the key from the baker to the florist.

![Four pictures. Vera gives Ines a copy, and later Tom gets the same one. Ines hands in a sheet with the new phone 5020. Tom hands in a sheet with the new key place, and it still has the old phone 4010. In the folder the phone is 4010 again](./figures/two-changes.svg)
*Figure 4: Both forms were correct, and one change is lost. Tom's sheet carried the old phone number back into the folder.*

Nobody was careless. Tom's copy had been out of date for ten minutes, and he couldn't see that. A REPLACE form replaces the whole sheet. The bad part is the silence: neither of them is told.

The cure is one more line on the form. Every sheet gets a **version number**, which grows by one with each change. This morning it stands at 7. And whoever replaces it writes down which version they had in front of them.

![Four pictures. Ines's form says version 7 and is accepted, the sheet becomes version 8. Tom's form also says 7 and is refused. He takes a new copy with version 8 and adds his change. The sheet becomes version 9 with both changes](./figures/version.svg)
*Figure 5: The clerk only compares two numbers. She doesn't need to understand phones or keys to protect both changes.*

Tom has to come back with a new sheet, which costs him ten minutes. In exchange he learns that something had changed, and both changes are in the folder.

<a id="id-04"></a>
## `ID-04` Look Form That Destroys
<!-- The Idea |  | Why everybody must be able to trust that looking changes nothing -->
An errand boy works for the offices upstairs. Early each morning he hands in a LOOK form for every folder he has heard of, so that the copies are ready when somebody asks. He doesn't know what's in the folders. He knows one thing: *looking changes nothing*.

![Four pictures. The errand boy looks at the folders 2041, 2042 and 2043 every morning. Otto prints a look form that also burns folder 2042. The next morning the boy uses it like all the others, and the folder is gone. The rule: look forms only look, burning needs the destroy form](./figures/errand.svg)
*Figure 6: The boy did nothing wrong. The form told him that it was harmless.*

Then Otto wants to save paper and prints a LOOK form that also burns the folder. The next morning folder 2042 is ash.

The cure is a rule for whoever prints the forms: a LOOK form only looks. Burning needs the DESTROY form, and the boy never hands that one in.

This really happened, with computers, in May 2005. [Level 3](#rc-29) tells it.

<a id="id-05"></a>
## `ID-05` From Archive to Web Shop
<!-- The Idea |  | Which part of a web shop is the folder, the form, the clerk and the shelf -->
A web shop also keeps thousands of things: orders, products, customers. Its app on your phone fills in forms, and computers in a data center answer them. Behind them stands a **database**, the cellar of the shop, where everything is kept for good. Every order has an address of its own, like a folder number. **REST** is the name for running such a counter by the rules above.

![Ines and Tom send forms to a shelf with copies. Behind it two servers work as clerks, and both use the same database as cellar](./figures/web-shop.svg)
*Figure 7: The same archive as a computer system. Any server can take any form, because the form says everything and the folders are in one place behind them.*

| Word | In the archive | In plain words |
|---|---|---|
| **Resource** | what folder 2041 is about: the Mill Garden | a thing that has an address and keeps it |
| **URL** | the folder number | the address, such as `shop.example/orders/2041` |
| **Representation** | the copy you take home | a message that says how the thing is right now |
| **Method** | the form: look, file new, replace, destroy | what you want to happen. There are only a few |
| **Server** | the clerk | a computer that takes requests and answers them |
| **Stateless** | the clerk doesn't have to remember you | every request says everything that's needed |
| **Cache** | the shelf with copies | a place that answers from a copy while the copy may be used |
| **Helper that fetches ahead** | the errand boy | a program that opens links by itself, such as a search engine or a browser that loads pages early |
| **Version** | the number on the sheet | tells whether the thing has changed since you looked |
| **API** | the counter with its rules | the way in for programs, as a website is the way in for people |

**Where the picture stops being true.** A clerk serves one visitor at a time and needs minutes. A server handles many requests at once, and an answer takes a fraction of a second. The clerks in the picture know which folder is secret, and they see who's in front of them. A server knows only what's written on the form, so the form has to carry a proof of who's asking, every single time. And not every shop that says "REST" keeps all the rules. Most leave out the "see also" lines.

**Where you've met it.** When a weather app opens, it usually sends a LOOK form like this one. When you press "back" and the page is there at once, it probably came from a shelf in your own phone. And when an online form asks "do you want to send this again?", your browser knows that this form wasn't a LOOK.

**In one breath**: with REST, every thing in a system has an address of its own, and the same few forms work for all of them. Each form says everything that's needed, so any clerk can take it, and what comes back is a copy that says how long it can be used. Looking must never change anything, because helpers in the middle, who know nothing about the folders, rely on it when they save everybody work.

What do these forms look like when a program fills them in, and what does each rule cost?

# Level 2: How it works
The archive grows: 4,000 forms a second instead of one a minute, and the visitors are programs.

One question and one answer travel as text between two programs. The one that asks is the **client**, for example an app. The one that answers is the **server**. Everything else in this level is a part of that text.

```text
GET /v1/orders/ord_7Q2M9KX4 HTTP/1.1          method, path, version of the language
Host: api.orchard.example                     header fields: name, colon, value
Accept: application/json
                                              an empty line ends the headers
HTTP/1.1 200 OK                               the answer starts with a status code
Content-Type: application/json
ETag: "7"

{"id":"ord_7Q2M9KX4","status":"paid", ...}    the body
```

| Word | Meaning |
|---|---|
| **HTTP** | the language of the web: a request with a method and a path, an answer with a status code |
| **Header field** | one line about the message: who asks, which format, how long a copy can be used |
| **Body** | the content itself, after the empty line. A GET usually has none |
| **Status code** | three digits. 2xx: done. 3xx: look elsewhere, or your copy is still right. 4xx: the client has to change something. 5xx: the server failed |
| **JSON** | a way to write data as text: `{"name":"value"}` |
| **Database, table, row** | the program that keeps the data for good. It sorts them into tables, and one row holds one order |
| **HTTP/2** | a newer way to pack the same messages: many at a time over one connection, and repeated headers are shortened |
| **TCP, TLS** | what stands below HTTP: TCP connects two computers, TLS encrypts. Each needs a round trip before the first request |
| **Token** | a long secret text that proves who's asking |
| **ETag** | the version of a representation, as text in quotation marks |
| **`max-age`** | how many seconds a copy may be used without asking |
| **`If-Match`** | a condition in a request: "do it only if the version is still this one". If it isn't, the answer is 412 |
| **Proxy** | a program in the middle that passes requests on. If it also keeps copies, it's a **shared cache**. A **CDN** is such a cache in many cities |
| **Gateway** | the entrance of a company's servers. It checks the token and picks a server |
| **Instance** | one of several equal copies of a server program |
| **Round trip** | the time until a message has gone there and an answer has come back |
| **Idempotent** | doing it twice leaves the same state as doing it once, like pressing the lift button again |

The meanings are those of the HTTP standard. [[3]](#r3)

## Reference API
Orchard, a fictional API for online shops, host `api.orchard.example`.

| Parameter | Value | Origin |
|---|---|---|
| Integrations (programs of other companies that call it) | 12,000, the oldest from March 2016 | set |
| Requests | 4,000/s on average = 345.6 million a day | set, calc |
| Round trip from a phone or an office | 80 ms, 40 ms each way | set |
| Order service | 6 instances behind a gateway | set |
| One order as JSON | 261 bytes (B) | calc |
| Token | 274 characters, 223 B in each request over HTTP/2 with Node.js | set, calc |
| Time in which Orchard answers | 5 ms | set |
| A product page that many people open | 50 requests/s, `Cache-Control: public, max-age=60` | set |
| A sheet that many people edit | 60 saves an hour | set |
| Quantity at which it fails | 26 s between reading and saving, and one shared cache rule that ignores who's asking | set |

**The example.** A teapot shop gets the order `ord_7Q2M9KX4`: 3 items, 129.90 EUR. Folder 2041 of Level 1 is its **delivery sheet**, at the address `/v1/orders/ord_7Q2M9KX4/delivery`. The numbers stay: version 7, phone 4010, and the parcel is left at the baker. Ines and Tom now work in the shop's office, and each has it open on a screen.

```json
{"id":"ord_7Q2M9KX4","status":"paid","currency":"EUR","total":12990,"items":[
 {"sku":"MUG-01","quantity":2,"unit_price":2495},{"sku":"TEAPOT-03","quantity":1,"unit_price":6500},
 {"sku":"TEA-12","quantity":1,"unit_price":1500}],"created_at":"2026-03-14T09:26:53Z"}
```

Amounts are in cents, so 2 × 2,495 + 6,500 + 1,500 = 12,990 (**calc**).

<a id="rr-06"></a>
## `RR-06` Resource & Representation
<!-- Resources & Methods | Addresses, copies and forms | Why the row, the order and the JSON are three different things -->
Ines never holds the folder, only a copy. A program never holds an order either. It holds a message about the order, which was true at the moment when it was written.

![The URL names the order. The order is kept as four rows in a database, and it can be shown as JSON with 261 bytes or as Protobuf with 80 bytes](./figures/representation.svg)
*Figure 8: The URL names the order in the middle, not the rows and not the JSON. That's why both can change without a new URL.*

| Thing | For `ord_7Q2M9KX4` | Changes when |
|---|---|---|
| Resource | what the URL means: this order of this shop | never |
| Stored state | 1 row in the table `orders`, 3 in `order_items` | someone pays or edits, or you redesign the tables |
| Representation | 261 B of JSON, or 80 B of [Protocol Buffers](../../../data-engineering/serialization-formats/protocol-buffers/README.md), a compact binary format | the order changes, or the client asks for another format |

- **The client sends representations too.** HTTP says that one reflects "a past, current, or desired state" of a resource [[3]](#r3). "Desired" is the interesting word: the sheet that Ines hands in says how things *should* be.
- **The client says what it can read.** `Accept: application/json` in a request asks for JSON. A server that can't deliver it may answer 406, and 415 means that it can't read the format of what you sent.
- **A resource needs no row.** Roy Fielding, who described REST in the year 2000 and gave it its name, has the example "today's weather in Los Angeles" [[1]](#r1). `/v1/orders?status=paid` is a resource as well, and the orders in it change every second.

<a id="rr-07"></a>
## `RR-07` URL as Identifier
<!-- Resources & Methods |  | What must stay true about an address for ten years -->
A folder number that has left the building stands in letters and notebooks of people you don't know. It's the same with a URL. It has to mean the same order for as long as anyone may ask.

| In the URL | Still true in ten years? |
|---|---|
| `/v1/orders/ord_7Q2M9KX4` | yes, the id says nothing that can change |
| `/v1/customers/cus_51/orders/ord_7Q2M9KX4` | no, if two customer accounts are merged |
| `/v1/paid-orders/ord_7Q2M9KX4` | no, a refund ends it |
| `/v1/eu-west/orders/ord_7Q2M9KX4` | no, if the shop's data moves to another region |

The rule: only what identifies goes into the path. What describes goes into the body. For a client the URL is one piece of text to keep and send back, not a pattern to take apart. How to choose the nouns is the subject of [Resource Modeling & Naming](../../contract-design/resource-modeling-naming/README.md).

An id is no permission. Whoever knows the URL still has to be allowed to read it, and the server checks that on every request.

The rows are **set**. Fielding goes further: the server alone controls its names, and clients shouldn't build URLs from a rule they've read somewhere. [[2]](#r2)

<a id="rr-08"></a>
## `RR-08` Methods & Status Codes
<!-- Resources & Methods |  | What each form promises to everybody who carries it -->
The four forms of the archive are HTTP methods. What makes them useful is that their meaning doesn't depend on the folder. So a proxy that knows nothing about orders knows from the first word what it may do.

| Form | Method | Safe: asks for no change | Idempotent: twice = once | A program in the middle may |
|---|---|---|---|---|
| LOOK | `GET` (`HEAD`: only the headers) | yes | yes | answer from a copy, repeat it |
| FILE NEW | `POST` | no | no | pass it on once, and has to forget its copy |
| REPLACE | `PUT` | no | yes | repeat it, and has to forget its copy |
| change some lines | `PATCH` | no | no | pass it on once, and has to forget its copy |
| DESTROY | `DELETE` | no | yes | repeat it, and has to forget its copy |

The promises are part of the standard [[3]](#r3), and so is forgetting the copy [[4]](#r4). "Its copy" means the copy of the URL that was written to. A POST to `.../capture` doesn't make a proxy forget the order.

- **"Idempotent" speaks about the effect, not about the answer.** The second DELETE finds nothing and may say 404. The state is the same as after the first.
- **The status code is the other half.** A 404 means the same to every program in the world. An answer `200` with `{"error":"not found"}` in the body looks like a success to a cache, a monitor and a client library.
- **Codes you'll meet on this page**: 200 done, 201 created, 204 done and nothing to show, 304 your copy is still right, 401 I don't know who you are, 404 no such thing, 405 not this method, 409 conflict, 412 your condition isn't true, 422 I understand it and can't accept it, 428 please send a condition, 502 no usable answer from the server behind me.

[GET](../../http-methods/get/README.md), [POST](../../http-methods/post/README.md), [PUT](../../http-methods/put/README.md), [PATCH](../../http-methods/patch/README.md) and [DELETE](../../http-methods/delete/README.md) have pages of their own.

Sources: [[3]](#r3)[[4]](#r4)

<a id="ac-09"></a>
## `AC-09` Fielding's Six Constraints
<!-- Constraints | Rules of the counter | Which rules make a system REST, and what each one costs -->
Fielding was one of the authors of HTTP. In the year 2000 he wrote down in his dissertation why the web works for millions of machines that nobody coordinates. He called the style *Representational State Transfer*. It has six rules, and he names a price for most of them. [[1]](#r1)

| Constraint | At the counter | What it buys | What it costs |
|---|---|---|---|
| **Client-server** | visitors stay in front of the counter | each side can be rebuilt alone | (none named) |
| **Stateless** | the form says everything | any server can answer, a dead one is easily replaced, and an observer understands one request alone | the same bytes again and again, and less control over the client |
| **Cache** | the stamp on the copy | requests that nobody has to send | a copy can be out of date |
| **Uniform interface** | the same few forms for every folder | helpers in the middle, and programs that never met | less efficient than a form made for one purpose |
| **Layered system** | the wall behind the counter | shelves, guards and more clerks can be added unseen | each layer adds delay |
| **Code on demand** (optional) | the clerk hands you a small machine that fills in the form | clients can learn something new | nobody in the middle can see what the code will do |

The uniform interface has four parts of its own: resources have identifiers, they're changed through representations, each message describes itself, and links lead from one state to the next.

Code on demand is JavaScript in a web page. APIs for programs almost never use it.

What most job adverts call REST is less than that. [Fielding's Definition vs Usage](#ra-27) compares the two.

<a id="ac-10"></a>
## `AC-10` Statelessness
<!-- Constraints |  | What travels with each request, and what the server may remember -->
Otto remembered Ines and went home. A server that keeps a login in its own memory does the same when it's restarted, and servers are restarted with every new version of the program.

[Stateless](../../../system-design/core-trade-offs/stateless-vs-stateful-services/README.md) doesn't mean "no database". It means that the server remembers nothing about the *conversation*. There are two kinds of state, and only one of them moves to the client:

| State | Example | Where |
|---|---|---|
| Resource state | the order is paid | server, for everyone who may see it |
| Session state | "I'm Ines, I'm at page 3" | client: a token and a page mark in each request |

- **It buys freedom.** Any of the 6 instances can answer. One can die in the night, and the next request simply goes to another.
- **It costs bytes.** The token has 223 B, on 345.6 million requests a day. That's 77.1 GB a day, or 7.1 Mbit/s (**calc**).
- **It costs control.** A signed token stays valid until it expires, whatever you've learned since. To end it earlier, the server has to ask a list, and that's shared memory again. The usual middle is tokens that live for minutes: [OAuth 2.0 & 2.1](../../../security/authorization/oauth-2-0-2-1/README.md).

**The middle way** is one shared store for sessions, a fast database such as Redis that all instances ask. Restarts are harmless again, and the [Twelve-Factor App](../../../system-design/code-organization-styles/twelve-factor-app/README.md) recommends exactly that instead of tying each visitor to one server ([sticky sessions](../../../networking/load-balancing/sticky-sessions/README.md)) [[6]](#r6). By Fielding's words it isn't stateless, because a request can't be understood without the store. You notice it when the store is down: every instance is healthy, and nobody is logged in.

What a restart costs with logins in memory is computed in [Sessions During a Deploy](#bx-22).

<a id="ac-11"></a>
## `AC-11` Cacheability
<!-- Constraints |  | What the stamp on an answer says, and what happens if it's missing -->
The fastest request is the one that nobody sends. For that, each copy needs its stamp. REST demands that every answer is labeled as reusable or not [[1]](#r1). The label has to be in the answer, because a cache doesn't know what an order is.

| Resource | Label (`Cache-Control`) | At the counter | What a shared cache may do |
|---|---|---|---|
| product `MUG-01` | `public, max-age=60` | "good for one minute" | answer for 60 s without asking |
| order, delivery sheet | `private, no-cache` | "for Ines only, and ask before each use" | nothing. Only Ines's own program may keep it |
| capture of a payment | `no-store` | "don't copy" | nothing, and nobody else keeps it |

- **`no-cache` doesn't mean "don't store".** It means "ask before you use it". If nothing has changed, the answer is 304 without a body.
- **No label doesn't mean no.** A cache may then guess a lifetime. The standard names 10 % of the time since the last change as typical. A page that was last changed 100 days ago could so be kept for 10 days (**calc**). Label every answer. [[4]](#r4)
- **One URL, two formats, one shelf.** A copy is found by its URL. If Orchard answers with JSON or Protocol Buffers depending on `Accept`, it has to say so with `Vary: Accept`. Otherwise the shelf hands the binary copy to a program that wants JSON. Each format needs a tag of its own. [[3]](#r3)[[4]](#r4)
- **A request with a token is protected by default**: a shared cache may only hand its answer to others if the label allows that, for example with `public`, which means "for everybody" [[4]](#r4). One careless `public` on `/v1/me` removes that protection.

Lifetimes, tags and their traps belong to [HTTP Caching (ETag, Cache-Control)](../../http-messages/http-caching/README.md).

<a id="ac-12"></a>
## `AC-12` Client-Server & Layered System
<!-- Constraints |  | What each side can replace, and why the client can't tell how many boxes answered -->
Ines doesn't know whether Vera goes to the shelf or to the cellar. A client sees only the next box. So boxes can be added and replaced behind the wall without asking 12,000 integrations.

```mermaid
flowchart LR
  A["App or<br/>integration"] --> B["CDN<br/>keeps copies<br/>added 2019"]
  B --> C["Gateway<br/>token, limits<br/>added 2021"]
  C --> D["Order service<br/>6 instances<br/>rewritten in Go"]
  D --> E[("Database")]
```
*Figure 9: Everything to the right of the app was changed at least once. The app still sends the request of 2016. The years are set.*

- **The price** is one more box in the way, with its own time limit and its own errors. A 502 is often written by a box whose name the client has never heard.
- **What leaks through the wall**: the client's address, the limit on header sizes, and the time after which a silent connection is cut. [Headers](../../http-messages/headers/README.md) follows one request through the boxes.

<a id="ac-13"></a>
## `AC-13` Hypermedia (HATEOAS)
<!-- Constraints |  | What links in an answer replace, and why most clients still hard-code URLs -->
At the bottom of the garden's sheet it said "see also: lease, folder 2077". On a website nobody types the address of the "cancel" button. The page brings it, and only if canceling is possible now. Fielding asks the same of an API: the client starts from one URL and follows what the server offers. The long name is "hypermedia as the engine of application state", in short HATEOAS.

```json
{"id":"ord_7Q2M9KX4","status":"authorized","total":12990,
 "links":{"self":"/v1/orders/ord_7Q2M9KX4","capture":"/v1/payments/pay_3K8D2WQ7/capture",
          "cancel":"/v1/orders/ord_7Q2M9KX4/cancel"}}
```

- **What the links replace** isn't mainly the URL. It's the rule. A client that shows the button if `cancel` is there never has to know when canceling is allowed.
- **What they cost**: the three links are 131 B, half the size of the order (**calc**).
- **Why it stayed rare**: a program that discovers a new link doesn't know what to do with it. Someone has to write that code, and then the URL might as well be in it.
- **Where it pays**: the `next` link of a long list. The server can change how it finds the next page whenever it likes. [Links of GitHub](#ra-25) shows a real one.

Sources: [[1]](#r1)[[2]](#r2)

<a id="ap-14"></a>
## `AP-14` Order Life Cycle
<!-- Designing an API | From rules to endpoints | Which requests take an order from the cart to the archive -->
One order, six forms. In each one, look at what a program in the middle or a client can conclude without knowing Orchard.

```mermaid
stateDiagram-v2
  direction LR
  [*] --> authorized: 1 POST /orders
  authorized --> paid: 3 POST .../capture
  authorized --> canceled: POST .../cancel
  paid --> archived: 6 PATCH archived=true
```
*Figure 10: The states of the order. Each arrow is one request, and the numbers are those of the table.*

| # | Request | Answer | Whom the header helps |
|---:|---|---|---|
| 1 | `POST /v1/orders`, `Idempotency-Key: cart-88121` | `201`, `Location: /v1/orders/ord_7Q2M9KX4` | the client may repeat it after a broken connection |
| 2 | `GET /v1/orders/ord_7Q2M9KX4` | `200`, `ETag: "1"`, `Cache-Control: private, no-cache` | the client's cache |
| 3 | `POST /v1/payments/pay_3K8D2WQ7/capture`, `Idempotency-Key: ...` | `200`. The order is now `paid`, version 7 | the client |
| 4 | `GET` with `If-None-Match: "1"` | `200`, 261 B, `ETag: "7"`. Unchanged it would be `304` without a body | the client's cache |
| 5 | `PATCH` with `If-Match: "7"`, `{"reference":"cart-88121-b"}` | `200`, `ETag: "8"` | whoever else is editing: with `"7"` they now get `412` |
| 6 | `PATCH` with `If-Match: "8"`, `{"archived":true}` | `200`, `ETag: "9"`. The URL keeps answering, the lists leave the order out | everyone who stored the URL |

- **Step 1 repeats safely** only because of the key. The client makes it up once and sends it again with each repeat, so Orchard recognizes the same wish and creates one order: [Idempotency](../../correctness-patterns/idempotency/README.md).
- **Step 6 isn't a DELETE.** An order that was paid belongs in the books, and a URL that ten systems have stored shouldn't turn into 404 because someone tidied up a list.
- **From version 1 to version 7**: between steps 2 and 3 the shop's own programs changed the order five times, for example when the goods were reserved. The capture is the sixth change.
- **The order and its delivery sheet are two resources**, so each counts its own versions. Both happen to be at 7.

Values are **set**, the meaning of the headers is HTTP's own. [[3]](#r3)

<a id="ap-15"></a>
## `AP-15` Actions & Reified State Changes
<!-- Designing an API |  | How to capture, cancel or refund with only a few methods -->
There's no form called "refund". There are two honest ways: give the action a URL and POST to it, or turn the event into a thing with its own folder. The second is called *reifying*: making a thing of it.

| Question | Action: `POST /v1/payments/pay_3K8D2WQ7/capture` | Thing: `POST /v1/refunds` with `{"payment":"pay_3K8D2WQ7","amount":5600}` |
|---|---|---|
| Can it happen more than once? | no, the second call finds it captured | yes, a payment can have five refunds |
| Does it have its own state? | no | yes: pending, failed, done |
| Will someone ask about it later? | the payment answers | `GET /v1/refunds/{id}`, and a list for accounting |

If one answer in the right column fits, make it a thing. A field `status: "refunded"` has no place for the second refund, for its date or for the bank's refusal. With the thing, the arithmetic stays visible: 129.90 captured - 56.00 refunded = 73.90 EUR left for later refunds (**calc**).

What an action returns the second time is in [POST](../../http-methods/post/README.md).

<a id="ap-16"></a>
## `AP-16` Richardson Maturity Model
<!-- Designing an API |  | Which of the four levels Orchard needs, and what the last one buys -->
Leonard Richardson sorted web APIs by how many of the counter's rules they use. An article by Martin Fowler made the sorting famous. [[5]](#r5)

| Level | Cancel an order | What the boxes in the middle gain |
|---:|---|---|
| 0, one address | `POST /api` with `{"action":"cancel","order":"ord_7Q2M9KX4"}` | nothing |
| 1, resources | `POST /orders/ord_7Q2M9KX4` with `{"action":"cancel"}` | logs and limits per resource |
| 2, methods and status codes | `POST /v1/orders/ord_7Q2M9KX4/cancel`, reads are GET, errors are 4xx | cache, retry, monitoring |
| 3, hypermedia | the URL for canceling came with the order | nothing more. The client gains freedom from URLs |

Orchard is at level 2, with a `next` link in its lists. The step from 0 to 2 pays off in every proxy. The step to 3 pays only if clients exist that follow links.

**It isn't a grade.** Fowler himself says that the model doesn't define levels of REST, and that for Fielding level 3 is the entry condition [[5]](#r5).

<a id="st-17"></a>
## `ST-17` RPC, GraphQL & REST by Size
<!-- Choosing a Style | Compared with numbers | How many bytes the same order costs in five styles -->
There are other counters. **RPC** (remote procedure call) looks like a phone line to a colleague: "run `GetOrder` with this id". [JSON-RPC](../json-rpc/README.md) and [gRPC](../grpc/README.md) are of that kind. With [GraphQL](../graphql/README.md) the visitor writes a shopping list of exactly the lines wanted. [SOAP](../soap/README.md) puts each letter into a standard envelope.

"JSON is big, gRPC is small" is true for the body and misleading for the call. [styles.mjs](styles.mjs) reads the order in all five over [HTTP/2](../../../networking/http-versions/http-2/README.md), with the same token, and counts each byte that passes: headers and frames included, encryption not.

![Stacked bars of the bytes per call. REST 551, JSON-RPC 649, GraphQL 704, gRPC 410, SOAP 1,105. The token takes 223 bytes in each](./figures/sizes.svg)
*Figure 11: The response body of gRPC is a third of REST's, the whole call still three quarters. The blue part, the token, is the same for all, because this library sends it in full each time. Drawn from the output of styles.mjs.*

| Style | Request body | Response body | First call, up + down | Tenth call, up + down | Not body, in the tenth |
|---|---:|---:|---:|---:|---:|
| REST | 0 B | 261 B | 296 + 337 | 262 + 289 = **551 B** | 290 B |
| JSON-RPC | 76 B | 295 B | 379 + 351 | 333 + 316 = **649 B** | 278 B |
| GraphQL | 143 B | 280 B | 449 + 336 | 403 + 301 = **704 B** | 281 B |
| gRPC | 19 B | 85 B | 350 + 162 | 294 + 116 = **410 B** | 306 B |
| SOAP 1.1 | 219 B | 606 B | 564 + 668 | 478 + 627 = **1,105 B** | 280 B |

One row by hand: gRPC sends 5 B of its own frame and 14 B of message, and gets 5 + 80 B. The tenth call has 410 - 19 - 85 = 306 B around that (**calc**). The first call is larger, because HTTP/2 then still sends headers that both sides remember later.

- **The token is a large fixed part**: 223 B in every style, 40 % of the REST call and 54 % of the gRPC call (**calc**). Node's HTTP/2 library, nghttp2, sends it in full every time, as a protection. A client that lets both sides remember it needs about 1 B instead. Then REST has about 551 - 222 = 329 B, gRPC 410 - 222 = 188 B, and gRPC is down to 57 % (**calc**, not measured).
- **With 100 orders the picture turns.** Then the body rules: 100 × 80 B against 100 × 261 B. Measure your own typical answer, not one small object.
- **GraphQL's advantage isn't here.** It asked for all fields. It wins when it asks for three.
- **Bytes aren't time.** All five fit into one packet each way, and on an 80 ms line each costs one round trip. Size matters for long lists, for paid mobile data, and at 345.6 million calls a day, where 551 - 410 = 141 B less per call are 48.7 GB (**calc**).
- **Compression** with gzip takes this JSON from 261 to 188 B, and a list of similar orders by far more.

<a id="st-18"></a>
## `ST-18` Chatty Clients
<!-- Choosing a Style |  | What seven small requests cost on a phone, and three ways out -->
A folder is small, and a screen is big. To show one order the app needs the order, its customer, its payment, three products and the state of the delivery. That's 7 forms. What hurts isn't their number but how many have to wait for another.

![Three timelines. Seven requests in a row end after 560 milliseconds. By need, five run at the same time, and it ends after 240. One combined answer ends after 80](./figures/screen.svg)
*Figure 12: The same seven answers. Sending what can be sent together saves 320 ms, without any change to the API.*

1. **In a row**: 7 × 80 = 560 ms.
2. **By need**: the order first, then five at once, then the delivery, whose id comes with the payment: 3 × 80 = 240 ms. HTTP/2 makes it easy, because the five share a connection.
3. **One answer**: `order?expand=customer,payment,products,delivery` lets the server collect everything: 80 ms.

These are waits for the network only (**calc**). A new connection adds two round trips, one for TCP and one for encryption (TLS 1.3): 160 ms.

- **`expand` has a price in the cache**: the big answer is stale as soon as one of its parts is. [GET](../../http-methods/get/README.md) works that out.
- **An endpoint made for the screen** is right when you own the client: [Backend for Frontend](../../api-gateway/backend-for-frontend/README.md).
- **GraphQL was built for this.** When GitHub added it in 2016, the company wrote that its REST API made over 60 % of the requests to its database tier, and that one view sometimes needed two or three calls. [[7]](#r7)

<a id="st-19"></a>
## `ST-19` API Style Selection
<!-- Choosing a Style |  | Who calls, and which counter fits -->
Ask first who stands at the counter. Fielding himself writes that the interface is made for "large-grain hypermedia data transfer", and that it's "not optimal for other forms of architectural interaction" [[1]](#r1).

```mermaid
flowchart TB
  A["Who calls?"] -->|"strangers, over<br/>the internet"| R["REST"]
  A -->|"your own services"| B["Many small calls<br/>per request?"]
  B -->|"yes"| G["gRPC"]
  B -->|"no"| R
  A -->|"your own apps"| C["Every screen needs<br/>another cut?"]
  C -->|"yes"| Q["GraphQL"]
  C -->|"no"| R
  A -->|"the server<br/>speaks first"| W["WebSocket, SSE,<br/>webhook"]
```
*Figure 13: The caller decides, not the fashion. Strangers lead straight to REST. Your own services and apps leave it only for a need that they really have.*

| Situation | Why REST is awkward | Take |
|---|---|---|
| Strangers integrate over the internet | it isn't: any language, any proxy, any cache | **REST** |
| Your own services call each other 50 times per request | no contract in code, each library does it differently | [gRPC](../grpc/README.md) |
| Many screens of your own apps, each with another cut through the data | 7 requests, or one endpoint per screen | [GraphQL](../graphql/README.md) |
| The server speaks first: chat, prices | GET can only ask again | [WebSockets](../../push-streaming-styles/websockets/README.md), [Server-Sent Events](../../push-streaming-styles/server-sent-events/README.md) |
| 10,000 price changes at once | 10,000 PATCH, or a batch with 10,000 results | [Bulk Operations](../../contract-design/bulk-operations/README.md) |
| Two programs on one machine | there's no URL and no cache | [JSON-RPC](../json-rpc/README.md) over a pipe |

**A mix is normal.** Orchard has REST for its 12,000 integrations and gRPC between its 40 services (**set**). The border is the gateway.

So far each form was filled in alone. What happens, to the millisecond, when two of them arrive for the same folder, and what do the boxes in the middle really do?

# Level 3: Under the hood
Forty seconds of one morning in slow motion, the bytes, the boxes in the middle, and four real cases.

<a id="sm-20"></a>
## `SM-20` Lost Update in Slow Motion
<!-- Two Writers | In slow motion | How one comparison at 30.040 s saves a phone number -->
It's the morning of Ines and Tom again, with seconds instead of minutes. Both have the delivery sheet of `ord_7Q2M9KX4` open in the shop's office. A message needs 40 ms to Orchard and 40 ms back, and Orchard needs 5 ms to answer.

![Slow motion in ten steps. Ines and Tom fetch version 7. Ines's PUT with the condition 7 is accepted and makes version 8. Tom's PUT with the condition 7 is refused with 412. He fetches version 8, adds his change, and his PUT with the condition 8 makes version 9 with both changes](./figures/race.svg)
*Figure 14: At 30.040 s Orchard compares "7" with "8" and writes nothing. That's Vera saying "it's 8 now".*

| Seconds | What happens | Sheet with the comparison | Sheet without it |
|---:|---|---|---|
| 0.000 | Ines's program sends GET. At 0.085 it has the sheet and `ETag: "7"` | 7: 4010, baker | 7: 4010, baker |
| 4.000 | Tom's program does the same, `"7"` too | 7: 4010, baker | 7: 4010, baker |
| 20.000 | Ines saves: PUT with the phone 5020, `If-Match: "7"` | 7: 4010, baker | 7: 4010, baker |
| 20.040 | Orchard writes her sheet | **8**: 5020, baker | **8**: 5020, baker |
| 20.085 | she gets `200`, `ETag: "8"` | 8: 5020, baker | 8: 5020, baker |
| 30.000 | Tom saves: PUT with the key place florist, and still with 4010 | 8: 5020, baker | 8: 5020, baker |
| 30.040 | his PUT arrives, `If-Match: "7"` | 8: 5020, baker. Refused | **9**: **4010**, florist |
| 30.085 | Tom gets | `412` | `200`, and Ines's number is gone |
| 30.100 | his program sends GET, and at 30.185 it has version 8 | 8: 5020, baker | |
| 40.000 | Tom has seen both, saves with `If-Match: "8"` | 8: 5020, baker | |
| 40.040 | Orchard writes it | **9**: 5020, florist | |

Both columns end with version 9. Only the content differs, so no counter and no error log will ever show you the lost phone number. The accident is called a *lost update*.

**How often does it happen?** What counts is the time from the moment when Orchard reads the sheet for you to the moment when it writes your sheet. For Tom that's 30.040 - 4.040 = 26 s. If others save λ times a second at random moments, the chance that at least one falls into those 26 s is 1 - e^(-λ × 26).

![Three rising curves over the time between reading and saving. With 60 saves an hour the chance is 35 percent after 26 seconds, with 12 saves an hour 8 percent, with one save an hour under 1 percent](./figures/clash.svg)
*Figure 15: The risk grows with the time in which a person thinks. Computed and simulated by sums.py.*

By hand for a busy sheet with 60 saves an hour: 60 / 3,600 × 26 = 0.433 expected saves, and 1 - e^(-0.433) = 35 % (**calc**). With one save an hour it's 0.7 %. Rare enough that no test finds it, and often enough that somebody will call you.

Sources: [[3]](#r3)

<a id="sm-21"></a>
## `SM-21` ETag & If-Match on the Wire
<!-- Two Writers |  | The whole messages, and four ways in which the comparison fails -->
Here are the forms of the three decisive moments, whole. They come from the server of [Build your own](#by-34), captured by [messages.py](messages.py). The first one is Ines saving at 20.000 s, 178 B up and 173 B down:

```text
PUT /v1/orders/ord_7Q2M9KX4/delivery HTTP/1.1
Host: api.orchard.example
If-Match: "7"
Content-Type: application/json
Content-Length: 35

{"phone":"5020","leave_at":"baker"}

HTTP/1.1 200 OK
Server: archive/1
Date: Tue, 22 Dec 2026 23:16:35 GMT
Content-Type: application/json
ETag: "8"
Content-Length: 35

{"phone":"5020","leave_at":"baker"}
```

Tom at 30.000 s, 180 B up and 177 B down. His body carries the old 4010:

```text
PUT /v1/orders/ord_7Q2M9KX4/delivery HTTP/1.1
Host: api.orchard.example
If-Match: "7"
Content-Type: application/json
Content-Length: 37

{"phone":"4010","leave_at":"florist"}

HTTP/1.1 412 Precondition Failed
Server: archive/1
Date: Tue, 22 Dec 2026 23:16:35 GMT
Content-Type: application/json
Content-Length: 33

{"error":"the sheet has changed"}
```

And Ines, later, asking whether her copy of version 9 is still right:

```text
GET /v1/orders/ord_7Q2M9KX4/delivery HTTP/1.1
Host: api.orchard.example
Accept: application/json
If-None-Match: "9"

HTTP/1.1 304 Not Modified
Server: archive/1
Date: Tue, 22 Dec 2026 23:16:36 GMT
ETag: "9"
Cache-Control: private, no-cache
```

| Line | What it does |
|---|---|
| `If-Match: "7"` | "do it only if the current version is 7". Protects a write, a failure is 412 |
| `If-None-Match: "9"` | "send it only if it isn't 9 any more". Saves a read, no change is 304 |
| `ETag: "8"` | the tag of the sheet as it is after this request. The quotation marks belong to it |
| `Cache-Control: private, no-cache` | only Ines's program may keep it, and has to ask each time |

**The 304 isn't always worth it.** The full answer has 207 B, the 304 has 130 B, and the question is 20 B longer. That saves 57 B on a sheet of 35 B (**calc**). On a page of 100 orders with 26,210 B it saves practically everything.

**Compare and write in one piece.** If the server reads the version, compares, and then writes in a second step, two requests can both pass the comparison. The database has to do both at once:

```sql
UPDATE delivery SET phone = '4010', leave_at = 'florist', version = version + 1
 WHERE order_id = 'ord_7Q2M9KX4' AND version = 7;     -- 1 row changed: 200.  0 rows: 412 (or 404)
```

In a run with SQLite, Ines's statement changed 1 row and Tom's 0. No lock is held while a person thinks, which is why this is called *optimistic* locking.

Four ways in which it fails in practice:

- **The tag has become weak.** NGINX compresses an answer on the way and turns `"7"` into `W/"7"`, since version 1.7.3 [[21]](#r21). `W/` means "same meaning, maybe other bytes". `If-Match` has to compare strictly, and a weak tag never passes [[3]](#r3). Every save then ends with 412. Compare your own version number from the body, or remove the `W/` where you know that only the compression changed.
- **The answer is lost.** Ines's PUT was written, and the line broke before the 200. Her program repeats it with `"7"` and gets 412, although her change is in. The standard allows the server to say 200 if the sheet already looks as requested [[3]](#r3). Otherwise the client reads again and compares.
- **The client forgets the condition.** Then the old accident is back. Orchard can insist on it with `428 Precondition Required`, made for exactly this [[22]](#r22).
- **The program "solves" the 412 by itself.** It fetches version 8, takes the new tag, and sends the old sheet again. That's the lost update with one more round trip. The change has to be put onto the *new* sheet.

**PATCH helps, and doesn't cure.** If Ines sends only the phone and Tom only the key place, nothing is lost without any version. But two changes of the same field still overwrite each other silently, and so do two changes that are only right together.

The full set of conditions is in [Conditional Requests](../../correctness-patterns/conditional-requests/README.md).

Sources: [[3]](#r3)[[21]](#r21)[[22]](#r22)

<a id="bx-22"></a>
## `BX-22` Sessions During a Deploy
<!-- Boxes in the Middle | What helpers do with a message | How many logins are lost when six servers restart in turn -->
Otto goes home at noon. Now six Ottos go home one after the other, and each takes the visitors in his head with him. That's a *rolling deploy*: Orchard replaces its 6 order instances in turn. Suppose they kept logins in memory, so that each client is tied to one instance.

![Six bars. A client that starts on instance 1 loses its login 2.49 times on average, on instance 6 once. The mean is 1.655](./figures/logins.svg)
*Figure 16: Whoever flees from the first instance often lands on one that restarts next. Computed by sums.py, confirmed with a million simulated clients by styles.mjs.*

A client of instance 6 loses its session once. A client of instance 5 loses it and logs in on one of the other five. In 1 of 5 cases that's instance 6, which restarts next: 1 + 1/5 = 1.2. So each earlier instance has 1.2 times as many, and the mean is (1.2⁶ - 1) / 0.2 / 6 = 1.655 logins per client. For 12,000 clients that's 19,860 logins in one deploy (**calc**).

With a token in each request it's 0, and an instance that dies at 03:00 looks the same as a deploy. The price was computed above: 223 B per request, 77.1 GB a day.

Fielding saw both sides in 2000. Stateless requests ease "the task of recovering from partial failures", and they may lower performance through "repetitive data" [[1]](#r1).

<a id="bx-23"></a>
## `BX-23` Blind Proxy Experiment
<!-- Boxes in the Middle |  | What a proxy that knows no orders may answer, repeat and must not repeat -->
The errand boy and the shelf don't know what's in the folders. This experiment shows how far that carries. A request has two readers: the boxes on the way read what the standard defines, and only Orchard reads the rest.

| Bytes on an HTTP/1.1 connection | Who understands them |
|---|---|
| `GET` | everyone: a question that changes nothing |
| ` /v1/orders/ord_7Q2M9KX4` | everyone as a name to compare, only Orchard as an order |
| ` HTTP/1.1␍␊Host: api.orchard.example␍␊` | everyone: where it goes |
| `Accept: application/json␍␊␍␊` | everyone: which format is wanted, and the end of the message |

These are 3 + 24 + 38 + 28 = 93 B (**calc**). `␍␊` are the two invisible characters that end a line. Compare `POST /rpc` with `{"method":"order.get"}`. It asks the same question, but the part that says "this is only a read" has moved into the body, where no proxy looks.

[blind_proxy.mjs](blind_proxy.mjs) has a small Orchard and a proxy of 30 lines. The word "order" doesn't occur in the proxy's rules. This is all it decides:

```js
if (hit && Date.now() < hit.until) return say('reused, origin not asked', hit);
const extra = hit ? { 'if-none-match': hit.h.etag } : {};
try { a = await forward(q, extra); } catch {
  if (!IDEMPOTENT.includes(q.method)) return say('no answer, NOT repeated', { status: 502, b: '' });
  a = await forward(q, extra); did = 'no answer, repeated';
}
if (a.status === 304 && hit) return say('revalidated, body from store', hit);
if (!['GET', 'HEAD'].includes(q.method) && a.status < 400) store.delete(q.url);
const cc = a.h['cache-control'] ?? '';
if (q.method === 'GET' && a.status === 200 && cc.includes('public'))
  store.set(q.url, { ...a, until: Date.now() + 1000 * (/max-age=(\d+)/.exec(cc)?.[1] ?? 0) });
```

The last three lines say what it keeps: only a successful GET that's labeled `public`. Its real output, with Node.js 26.14, for Ines and for Eve, a stranger with an invented token. "origin" counts how often Orchard was asked. A `*` means that Orchard did the work and the connection broke before the answer. In this test the order is labeled `public, no-cache`, so that the shared proxy may keep it but has to ask each time:

```text
ines GET   /products/MUG-01                200  origin: 1  passed on                     sku:MUG-01,price:2495
ines GET   /products/MUG-01                200  origin: 0  reused, origin not asked      sku:MUG-01,price:2495
ines GET   /products?q=mug                 200  origin: 1  passed on                     sku:MUG-01,price:2495
ines PATCH /products/MUG-01                200  origin: 1  passed on                     sku:MUG-01,price:2695
ines GET   /products/MUG-01                200  origin: 1  passed on                     sku:MUG-01,price:2695
ines GET   /products?q=mug                 200  origin: 0  reused, origin not asked      sku:MUG-01,price:2495
ines GET   /orders/ord_7Q2M9KX4            200  origin: 1  passed on                     id:ord_7Q2M9KX4,status:authorized
ines GET   /orders/ord_7Q2M9KX4            200  origin: 1  revalidated, body from store  id:ord_7Q2M9KX4,status:authorized
eve  GET   /orders/ord_7Q2M9KX4            401  origin: 1  passed on
ines GET   /orders/ord_7Q2M9KX4          * 200  origin: 2  revalidated, body from store  id:ord_7Q2M9KX4,status:authorized
ines POST  /payments/pay_3K8D2WQ7/capture* 502  origin: 1  no answer, NOT repeated
ines GET   /orders/ord_7Q2M9KX4            200  origin: 1  passed on                     id:ord_7Q2M9KX4,status:paid
ines GET   /orders/ord_7Q2M9KX4/cancel   * 200  origin: 2  no answer, repeated           id:ord_7Q2M9KX4,status:canceled
```

- **Lines 1 to 4**: the first GET fills the store, the second is answered from it. The list is stored under a URL of its own, and the PATCH goes through.
- **Line 5**: the price is right again at once. The PATCH went through the proxy, so it dropped its copy, as the standard demands [[4]](#r4).
- **Line 6**: the list still says 2495, for up to 60 s. The proxy can't know that this list contains that mug. Two URLs are two strangers.
- **Lines 7 and 8**: an order has to be asked for each time. The store saves the body, not the question.
- **Line 9**: Eve gets 401. The proxy holds the body, but `no-cache` made it ask, and Orchard looked at Eve's token.
- **Line 10**: the connection broke, the proxy asked again, and Ines noticed nothing. Orchard only read twice.
- **Line 11**: 502, and the money *was* captured. The proxy did right, because it can't know. The client settles it with a GET (line 12) or with an [idempotency key](../../correctness-patterns/idempotency/README.md).
- **Line 13**: someone made cancel a GET, and it ran twice. The proxy did right again. It was lied to, like the errand boy.

The moment of line 11, message by message:

```mermaid
sequenceDiagram
  autonumber
  participant A as Ines's program
  participant P as Proxy
  participant O as Orchard
  A->>P: POST .../capture
  P->>O: POST .../capture
  Note over O: money captured,<br/>order is paid
  O--xP: answer lost
  Note over P: POST isn't idempotent:<br/>don't repeat
  P-->>A: 502
  A->>P: GET /orders/ord_7Q2M9KX4
  P->>O: GET
  O-->>P: 200, status paid
  P-->>A: 200, status paid
```
*Figure 17: After message 3 only Orchard knows the truth. The proxy says "I don't know", and a question that changes nothing clears it up.*

Which real programs repeat what (NGINX, Go, Chromium, Node.js) is measured in [POST](../../http-methods/post/README.md).

Sources: [[3]](#r3)[[4]](#r4)

<a id="bx-24"></a>
## `BX-24` Cache Lifetime & Origin Load
<!-- Boxes in the Middle |  | How many requests a copy saves that is good for one second -->
How long should the stamp be valid? For something that many people ask for, a very short time already does nearly all the work.

A copy is fetched once. Then it answers everybody for `max-age` seconds, and the next request after that fetches again. With r requests per second, each fetch serves 1 + r × max-age requests, so r / (1 + r × max-age) reach Orchard.

![Two falling curves on log axes. A product with 50 requests per second sends 59 requests a minute to Orchard at one second of lifetime and one at 60 seconds. A product with one request a minute hardly gains below a minute](./figures/lifetime.svg)
*Figure 18: The busy product gains from the first second on, the quiet one only when the copy lives longer than the pause between two visitors. Both axes have a log scale. Computed and simulated by sums.py.*

| `max-age` | 50 requests/s: reach Orchard per minute | saved | 1 request/minute: reach Orchard per minute | saved |
|---:|---:|---:|---:|---:|
| 0 | 3,000 | 0 % | 1.00 | 0 % |
| 1 s | 58.8 | 98.04 % | 0.98 | 1.6 % |
| 10 s | 5.99 | 99.80 % | 0.86 | 14 % |
| 60 s | 1.00 | 99.97 % | 0.50 | 50 % |
| 3,600 s | 0.017 | 99.999 % | 0.016 | 98.4 % |

By hand for 60 s: 1 + 50 × 60 = 3,001 requests share one fetch, and 3,000 / 3,001 = 1.00 a minute (**calc**).

- **The other side of the scale**: after a price change, people can see the old price for up to `max-age`. From 1 s to 60 s the busy product saves only 1.9 points more and is wrong up to 60 times longer.
- **It holds for one cache.** A CDN with copies in 100 cities fetches once per city, unless its cities share a copy.
- **When a copy ends, 50 requests/s arrive at once**, and a simple cache lets several of them through. [Cache Stampede](../../../system-design/cache-operations/cache-stampede/README.md) has the cure.

Sources: [[4]](#r4)

<a id="ra-25"></a>
## `RA-25` Links of GitHub
<!-- Real APIs | What became of the rules | How a public API uses "see also", and what it weighs -->
GitHub is the best-known API that still prints "see also" lines. It does so in two places.

**In the header, for pages.** This is the example from GitHub's documentation, on page 3 of the issues of a repository [[8]](#r8):

```text
link: <https://api.github.com/repositories/1300192/issues?page=2>; rel="prev",
      <https://api.github.com/repositories/1300192/issues?page=4>; rel="next",
      <https://api.github.com/repositories/1300192/issues?page=515>; rel="last",
      <https://api.github.com/repositories/1300192/issues?page=1>; rel="first"
```

On the wire it's one line. Look at the path: the reader asked for `/repos/octocat/Spoon-Knife/issues`, and the links say `/repositories/1300192/issues`. A client that follows them doesn't notice. A client that builds its own URLs doesn't profit. GitHub asks its users not to take URLs apart or to guess them [[23]](#r23).

**In the body, everywhere.** The answer for the small repository `octocat/Hello-World`, fetched on 22 December 2026, has 5,107 characters. It contains 54 addresses, and they take 4,034 characters with their names. That's 79 % of the answer (**calc**). [[24]](#r24) Three of them:

```json
"url":"https://api.github.com/repos/octocat/Hello-World",
"forks_url":"https://api.github.com/repos/octocat/Hello-World/forks",
"keys_url":"https://api.github.com/repos/octocat/Hello-World/keys{/key_id}"
```

The part in braces is a *URI template*: the client fills in a value. 27 of the 54 have one.

**What GitHub breaks on purpose.** The links say where, and not which method or whether it's allowed now. That stands in the documentation. In Fielding's sense it isn't enough, and most clients read the documentation anyway.

**Kubernetes went the other way.** It once put a `selfLink` into each object and then took it out. The client had to know that URL anyway to get the object, and building it cost memory in every answer [[9]](#r9).

<a id="ra-26"></a>
## `RA-26` Public REST APIs
<!-- Real APIs |  | What Stripe, GitHub and Kubernetes kept of REST, and what they left out -->
Three famous counters answer the same questions differently. None of them is REST in Fielding's strict sense, and each departure has a reason.

| Question | Stripe (v1) | GitHub | Kubernetes |
|---|---|---|---|
| How do I change an object? | `POST /v1/customers/{id}` [[10]](#r10) | `PATCH /repos/{owner}/{repo}/pulls/{number}` [[11]](#r11) | PUT, or PATCH [[12]](#r12) |
| What protects two writers? | no version in the call for a customer | `sha` in the call for a merge | `resourceVersion` in the object, 409 if it's old [[12]](#r12) |
| How do I start an action? | `POST /v1/payment_intents/{id}/capture` [[13]](#r13) | `PUT .../pulls/{number}/merge` [[11]](#r11) | write to a subresource such as `eviction` [[12]](#r12) |
| Format of a request body | form fields, as from a web page [[14]](#r14) | JSON | JSON, or Protocol Buffers for built-in types [[12]](#r12) |
| Related objects | an id, or the object with `expand`, four levels deep [[15]](#r15) | dozens of `*_url` fields | names and labels |
| How do I learn of changes? | webhooks | webhooks, and polling with conditional requests | `watch`, an open GET that streams changes [[12]](#r12) |

- **All three kept** resources with URLs, GET for reads, status codes, and no session. Proxies, logs and client libraries live on that part.
- **Stripe left out PUT and PATCH.** A POST with some fields changes only these. It's easy to call with curl, and since POST promises nothing, the client sends an idempotency key for repeats.
- **GitHub's merge is a PUT, and it's a good one.** Merging twice merges once. If the branch can't be merged it answers 405, and if `sha` isn't the newest commit any more, 409 [[11]](#r11).
- **Kubernetes uses 409 where HTTP has 412**, because its version travels in the body and not in `If-Match`. The mechanism is the one of Ines and Tom.
- **Kubernetes added its own verbs.** `watch` and `list` are both GET for HTTP, but different permissions. If you watch from a version that's too old, you get 410 Gone and have to list again. History is kept for 5 minutes by default [[12]](#r12).

So "is it RESTful?" isn't a useful question in a review. Better ask: **which box gets a wrong idea from this method, this status or this label?**

<a id="ra-27"></a>
## `RA-27` Fielding's Definition vs Usage
<!-- Real APIs |  | What the dissertation says and what people quote -->
Two people can say REST and mean two things, and most quarrels come from mixing them. Fielding's REST is an architectural style with six constraints. What a job advert calls REST is "JSON over HTTP with nouns and methods". In October 2008 he wrote: "I am getting frustrated by the number of people calling any HTTP-based interface a REST API" [[2]](#r2).

| People say | The text says |
|---|---|
| "REST means HTTP" | the style isn't tied to one protocol [[1]](#r1)[[2]](#r2) |
| "REST means create, read, update, delete with POST, GET, PUT, DELETE" | the dissertation demands one interface for all resources. It assigns no method to an operation |
| "REST means JSON" | any format. JSON has no links of its own, which makes the last constraint harder |
| "Good REST has pretty URLs" | a REST API "must not define fixed resource names or hierarchies" [[2]](#r2). The server hands them out |
| "Stateless means no database" | the *session* lives with the client, resource state on the server [[1]](#r1) |
| "Our API is REST, level 2" | without hypermedia it isn't REST for him. It's still a good HTTP API |
| "REST is the efficient way" | the uniform interface "degrades efficiency" for the sake of independence [[1]](#r1) |

ETag, `If-Match` and the status codes aren't in his six constraints. They're parts of HTTP, which he helped to write, and they put the constraints into practice.

Use the word as your readers do, and know which constraint you left out. If a colleague insists on the strict meaning, say "HTTP API". That's exact, and nobody can argue with it.

<a id="ra-28"></a>
## `RA-28` API Longevity
<!-- Real APIs |  | What the choice of a noun still costs ten years later -->
Folder numbers and the headings on the sheets are in other people's notebooks. Fielding calls REST "software design on the scale of decades" [[2]](#r2). In practice the nouns decide. A field can be added on any day. A wrong noun stays in the code of every customer.

Stripe has described its own case [[20]](#r20):

1. **2011**: a `Charge` is a card payment that succeeds or fails at once.
2. Bank debits take days, so `Charge` gets the state `pending`. Bitcoin needs the customer to act first, so it gets a noun of its own beside `Charge`.
3. **By 2018** `Charge` has grown from 11 to 36 properties, and creating one from 5 to 14 parameters.
4. **2018**: a new noun, `PaymentIntent`, for the whole process. Building it was quick. Bringing it to the users took almost two years.
5. Under each `PaymentIntent` there is still a `Charge`, because reports and exports of customers read it.

The noun of 2011 named one *result* of a payment. The process had no name, and each new payment method needed one. Before you publish a noun, ask what it would be called if it took three days and failed in the middle.

A field that nobody documented is also part of the contract, as soon as someone reads it: [Hyrum's Law in Backward Compatibility](../../contract-design/backward-compatibility/README.md).

<a id="rc-29"></a>
## `RC-29` Google Web Accelerator, May 2005
<!-- Real Cases | What broke, and why | How a helper that only looked deleted people's pages -->
This is the errand boy, for real. The rule that would have prevented it is in [Methods & Status Codes](#rr-08): a GET asks for no change.

**What people saw.** On 5 May 2005 the company 37signals got reports that pages in its web app Backpack were "disappearing". Nobody had deleted them.

**What happened inside.** Google had just released the Web Accelerator, a free addition to the browser. It read each page the user opened and fetched the links on it ahead of time, so that the next click would be fast. In Backpack, "delete" was a link.

```mermaid
sequenceDiagram
  autonumber
  participant U as Browser
  participant G as Web Accelerator
  participant B as Backpack
  U->>G: GET the page
  G->>B: GET the page, with the login cookie
  B-->>G: page with the link "delete this"
  G-->>U: page
  G->>B: GET the "delete" link
  Note over B: page deleted
  Note over U: nobody has clicked
```
*Figure 19: Message 5 is an honest look at a link. The web app had given the link another meaning. Order as described by 37signals, the messages themselves aren't public.*

**The cause.** A link in a web page is always fetched with GET. The app asked "are you sure?" in JavaScript, and the accelerator doesn't run that question. It just fetches.

**What was changed.** 37signals recognized the accelerator's requests and refused them, and recommended that others answer 403 when a request carries the prefetch mark [[16]](#r16). Google stopped the downloads about a week after the release. Its stated reason was that the trial had reached its "maximum capacity of users" [[25]](#r25). Whether the deleted pages played a part isn't public.

**What stayed.** Today's HTTP standard describes this case without naming it. If the purpose of a resource is an unsafe action, the owner "MUST disable or disallow that action when it is accessed using a safe request method" [[3]](#r3). Links are still fetched without a click today: by search engines, by chat programs that show a preview, by mail filters that test links. So an "unsubscribe" or "confirm" link leads to a page with a button, and the button sends a POST.

In the language of the scene: somebody printed a LOOK form that burns the folder, and the boy came by.

<a id="rc-30"></a>
## `RC-30` GitHub & Mass Assignment, March 2012
<!-- Real Cases |  | How one extra line on a form gave a stranger the key to a famous project -->
A clerk gets a REPLACE form and copies every line of it into the folder, also the line "belongs to", which visitors were never meant to fill in.

**What people saw.** On Sunday, 4 March 2012, a new file appeared in the repository of Ruby on Rails, the framework that GitHub itself was built with. It came from Egor Homakov, who wasn't a member of the project. He had warned the Rails team about this kind of hole before.

**What happened inside.** On GitHub, a *public key* tells which person a computer speaks for. Homakov opened the form that changes his own key and added one field to it in the browser: `public_key[user_id]` with the value 4223, the number of the Rails account. By his guess the program behind it looked like this [[26]](#r26):

```ruby
@key = PublicKey.find(params[:id])
@key.update_attributes(params[:public_key])     # every field that came in, also user_id
```

![A form with the fields title and key and an added field user_id 4223. The function update_attributes takes every field, and the row of the key now belongs to user 4223](./figures/form.svg)
*Figure 20: The third field was never on the form that GitHub sent out. The server didn't compare. Title and key are example values, the field user_id and 4223 are from Homakov's report.*

After that his key counted as a key of the Rails account, and he could write to its repositories.

| Pacific time | What happened [[27]](#r27) |
|---|---|
| 08:49 | the key is attached to the Rails organization. A file is pushed as proof |
| as soon as detected | GitHub removes the key and suspends the user |
| 09:53 | a fix is running, 64 minutes after the attack (**calc**) |
| later that day | the logs show three compromised accounts: Rails and two that seem to be tests |

**The cause.** GitHub's words: "a failure to properly check incoming form parameters", known as mass assignment [[27]](#r27).

**What was changed.** GitHub searched its whole code for the same mistake. On 30 March, Rails 3.2.3 made new projects list the fields that may be set from outside [[28]](#r28). Rails 4.0 removed the old switches and has the controller name the allowed fields, under the name *strong parameters* [[29]](#r29).

**Why it belongs on this page.** REST makes it easy to confuse the representation with the row. A client may send any field in a PUT or PATCH. The sheet is a *wish*, and the server decides line by line. Exercise 2 below has the hole and its repair.

In the language of the scene: the visitor wrote "belongs to: me" on the form, and the clerk copied it.

<a id="rc-31"></a>
## `RC-31` Steam, Christmas 2015
<!-- Real Cases |  | How a shelf handed out other people's account pages -->
The clerk puts a copy on the shelf without reading its stamp "for Ines only". The next visitor asks for "my own page" and gets hers.

**What people saw.** On 25 December 2015 visitors of the Steam store saw the store in a foreign language, or the account page of somebody else. [[17]](#r17)

**What happened inside.** An attack flooded the store with requests. Traffic was up by 2,000 % compared with the average of the Steam sale. A partner company that ran the caches in front of the store installed new rules to take load off the servers. During a second wave it installed another set, and that one kept answers for logged-in users.

| Pacific time | |
|---|---|
| early morning | the attack begins |
| 11:50 | from now on, answers for one person can be shown to others |
| 13:20 | the end of that window, after 90 minutes. The store is shut down and comes back when all rules are checked and all copies deleted |
| 30 December | Valve publishes the report |

About 34,000 people had sent requests with personal information in that time: some answers held a billing address, the purchase history, or the last two digits of a card. Nobody could buy with a foreign account, because the pages were only copies.

**The cause.** In Valve's words, a caching configuration that "incorrectly cached web traffic for authenticated users". Which rule it was, and what Valve's own servers said in `Cache-Control`, isn't public. The likely way: "my account" has the same URL for everybody, and a cache that finds copies by the URL alone gives everybody the first one.

**What was changed.** New rules, all copies deleted, and a promise to improve how rules are set. The topic that prevents it is [Cacheability](#ac-11): the label belongs to whoever writes the answer, `private` or `no-store` on everything personal, and a rule at the edge may never overrule it.

In the language of the scene, if it was so: the shelf gave out Ines's copy to everyone who asked for "mine".

<a id="rc-32"></a>
## `RC-32` Kubernetes Nodes & GET, January 2026
<!-- Real Cases |  | How a permission to look became a permission to run commands -->
A guard at the counter lets everybody pass who holds a LOOK form, and doesn't ask what the visitor does inside.

**What people saw.** On 26 January 2026 the security researcher Graham Helton showed that a permission meant for reading was enough to run commands inside other people's containers. Two things are needed: a token with this permission, and a network path to the node's own port, 10250. [[18]](#r18)

**What happened inside.** Kubernetes runs programs in containers on many machines (*nodes*). On each node works an agent, the kubelet, with an HTTP interface of its own. It derives the needed permission from the method: GET means "read". But running a command needs a connection that stays open in both directions, a [WebSocket](../../push-streaming-styles/websockets/README.md), and a WebSocket always starts with a GET.

```mermaid
flowchart LR
  A["Monitoring tool<br/>may read nodes/proxy"] -->|"port 10250<br/>GET .../exec<br/>as WebSocket"| K["Kubelet<br/>GET = read: allowed"]
  K -->|"open line in<br/>both directions"| C["Container<br/>runs the command"]
```
*Figure 21: The check looks at the first word of the connection. What follows is no reading.*

**The cause.** GET says something about *intent*, and the kubelet used it as a proof. The report was closed as "working as intended" [[18]](#r18).

**What was changed.** Kubernetes 1.36 of April 2026 gives monitoring tools finer permissions, so that they don't need the wide one any more [[19]](#r19). Who still grants `nodes/proxy` grants the right to run commands on every node that the holder can reach. So limit both: the permission, and who reaches port 10250. Commands sent straight to a node also don't show up in the audit log of Kubernetes [[18]](#r18).

The rule: the method tells honest helpers what they may do. A permission has to be checked for the *action*.

In the language of the scene: he came in with a LOOK form, and then he stayed and worked.

# Build your own
An archive in four steps, with nothing but Python 3.9 or later. Put the files `step1.py` to `step4.py` into one folder, with exactly these names, because each one uses the ones before ([build](build)). Open a terminal, the window in which you type commands (Terminal on a Mac, PowerShell on Windows). Go into that folder with `cd`, and check with `python3 --version` that you have 3.9 or later. On Windows the command is often `python`. Each step starts with `python3 stepN.py` and ends by itself. The server and its visitors all run on your own computer. A *port* is the number of a door there, and the system picks a free one.

<a id="by-33"></a>
## `BY-33` Look & File
<!-- Build Your Own | A counter in four steps | A server that keeps sheets under addresses, in 55 lines -->
The cellar is a dictionary: address to sheet. The server reads the method and the path, and everything else is packing and unpacking.

```python
# Step 1: look at a sheet, file a new one. Run: python3 step1.py
import http.client, itertools, json, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

folders = {}                                    # the cellar: path -> sheet
numbers = itertools.count(2041)                 # the next free folder number

class Archive(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    def version_string(self): return "archive/1"
    def log_message(self, *args): pass          # keep the terminal quiet

    def sheet(self):                            # what the client handed in, None if it isn't a JSON object
        size = self.headers.get("Content-Length", "0")
        try: sheet = json.loads(self.rfile.read(int(size)) or "{}") if size.isdecimal() else None
        except ValueError: sheet = None
        if isinstance(sheet, dict): return sheet
        self.close_connection = True            # who knows what else is on this line
    def answer(self, status, sheet=None, **fields):
        body = b"" if sheet is None else json.dumps(sheet, separators=(",", ":")).encode()
        self.send_response(status)              # status line, Server and Date
        if sheet is not None: self.send_header("Content-Type", "application/json")
        for name, value in fields.items(): self.send_header(name.replace("_", "-"), value)
        if status not in (204, 304): self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def store(self, path, sheet): folders[path] = sheet

    def do_GET(self):                           # look
        if self.path in folders: self.answer(200, folders[self.path])
        else: self.answer(404, {"error": "no such folder"})
    def do_POST(self):                          # file something new
        sheet = self.sheet()
        if sheet is None: return self.answer(400, {"error": "hand in a JSON object"})
        path = f"{self.path}/{next(numbers)}"
        self.store(path, sheet)
        self.answer(201, folders[path], Location=path)

def open_counter(handler):                      # port 0: the system picks a free one
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server.server_port

def call(port, method, path, sheet=None, **fields):     # one question, one answer
    line = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
    line.request(method, path, None if sheet is None else json.dumps(sheet, separators=(",", ":")),
                 {name.replace("_", "-"): value for name, value in fields.items()})
    reply = line.getresponse(); body = reply.read(); line.close()
    return reply.status, reply.headers, json.loads(body or "null")

def send(port, who, method, path, sheet=None, **fields):    # the same, and print it
    status, got, body = call(port, method, path, sheet, **fields)
    shown = " ".join(f"{name}: {got[name]}" for name in ("Location", "ETag", "Allow", "Shelf") if name in got)
    print(f"{who:5} {method:6} {path:12} {' '.join(fields.values()):4} -> {status} {shown} {'' if body is None else json.dumps(body)}")
    return status, got, body

if __name__ == "__main__":
    port = open_counter(Archive)
    send(port, "Ines", "POST", "/orders", {"phone": "4010", "leave_at": "baker"})
    send(port, "Tom", "GET", "/orders/2041")
    send(port, "Tom", "GET", "/orders/9999")
```

```text
Ines  POST   /orders           -> 201 Location: /orders/2041 {"phone": "4010", "leave_at": "baker"}
Tom   GET    /orders/2041      -> 200  {"phone": "4010", "leave_at": "baker"}
Tom   GET    /orders/9999      -> 404  {"error": "no such folder"}
```

- **`do_GET` and `do_POST` don't contain the word "order".** The address is just a key. That's the uniform interface.
- **The client doesn't choose the number.** The answer 201 brings it in `Location`, and Tom can use it at once.
- **No line remembers a visitor.** Start two of these servers with a shared dictionary, and nobody could tell them apart.

`call` is the client. `send` does the same and prints a line.

<a id="by-34"></a>
## `BY-34` Replace With a Version
<!-- Build Your Own |  | How to lose Ines's phone number, and how one comparison protects it -->
Now REPLACE. The server counts versions and sends them as `ETag`. The class `Versioned` gets the condition and ignores it, `Guarded` compares.

```python
# Step 2: replace a sheet, first without and then with its version. Run: python3 step2.py
import threading
from step1 import Archive, folders, open_counter, send

versions, lock = {}, threading.Lock()

class Versioned(Archive):
    guard, label = False, "max-age=1"
    def store(self, path, sheet):
        folders[path], versions[path] = sheet, versions.get(path, 0) + 1
    def do_GET(self):
        with lock: sheet, tag = folders.get(self.path), f'"{versions.get(self.path)}"'
        if sheet is None: self.answer(404, {"error": "no such folder"})
        elif self.headers.get("If-None-Match") == tag: self.answer(304, ETag=tag, Cache_Control=self.label)
        else: self.answer(200, sheet, ETag=tag, Cache_Control=self.label)
    def do_PUT(self):                           # replace
        sheet, seen = self.sheet(), self.headers.get("If-Match")
        with lock:                              # compare and write in one piece
            now = f'"{versions.get(self.path)}"'
            if sheet is None: status = 400
            elif self.path not in folders: status = 404
            elif self.guard and seen is None: status = 428
            elif self.guard and seen != now: status = 412
            else:
                self.store(self.path, sheet)
                status, now = 200, f'"{versions[self.path]}"'
        if status == 200: self.answer(200, sheet, ETag=now)
        else: self.answer(status, {"error": {400: "hand in a JSON object", 404: "no such folder", 428: "which version did you see?",
                                             412: "the sheet has changed"}[status]})

class Guarded(Versioned): guard = True

def two_people(port):
    folders["/orders/2041"], versions["/orders/2041"] = {"phone": "4010", "leave_at": "baker"}, 7
    sheets, tags = {}, {}
    for who in ("Ines", "Tom"):
        _, fields, sheets[who] = send(port, who, "GET", "/orders/2041")
        tags[who] = fields["ETag"]
    sheets["Ines"]["phone"], sheets["Tom"]["leave_at"] = "5020", "florist"
    for who in ("Ines", "Tom"):
        status, _, _ = send(port, who, "PUT", "/orders/2041", sheets[who], If_Match=tags[who])
    if status == 412:                           # Tom looks again and puts his change on the new sheet
        _, fields, sheet = send(port, "Tom", "GET", "/orders/2041")
        send(port, "Tom", "PUT", "/orders/2041", {**sheet, "leave_at": "florist"}, If_Match=fields["ETag"])
    print("in the cellar:", folders["/orders/2041"], "version", versions["/orders/2041"])

if __name__ == "__main__":
    print("--- the clerk ignores the version"); two_people(open_counter(Versioned))
    print("--- the clerk compares"); two_people(open_counter(Guarded))
```

```text
--- the clerk ignores the version
Ines  GET    /orders/2041      -> 200 ETag: "7" {"phone": "4010", "leave_at": "baker"}
Tom   GET    /orders/2041      -> 200 ETag: "7" {"phone": "4010", "leave_at": "baker"}
Ines  PUT    /orders/2041 "7"  -> 200 ETag: "8" {"phone": "5020", "leave_at": "baker"}
Tom   PUT    /orders/2041 "7"  -> 200 ETag: "9" {"phone": "4010", "leave_at": "florist"}
in the cellar: {'phone': '4010', 'leave_at': 'florist'} version 9
--- the clerk compares
Ines  GET    /orders/2041      -> 200 ETag: "7" {"phone": "4010", "leave_at": "baker"}
Tom   GET    /orders/2041      -> 200 ETag: "7" {"phone": "4010", "leave_at": "baker"}
Ines  PUT    /orders/2041 "7"  -> 200 ETag: "8" {"phone": "5020", "leave_at": "baker"}
Tom   PUT    /orders/2041 "7"  -> 412  {"error": "the sheet has changed"}
Tom   GET    /orders/2041      -> 200 ETag: "8" {"phone": "5020", "leave_at": "baker"}
Tom   PUT    /orders/2041 "8"  -> 200 ETag: "9" {"phone": "5020", "leave_at": "florist"}
in the cellar: {'phone': '5020', 'leave_at': 'florist'} version 9
```

- **First half**: the phone is 4010 again, and all four answers are 200. You've just lost an update.
- **Second half**: 412, a new look, and both changes are in.
- **`with lock`** around comparison and writing is the important line. Take it away, and exercise 4 can go wrong even with the comparison. In a real system the database does it, as in [ETag & If-Match](#sm-21).

The answer 304 is in there too: ask with `If_None_Match='"9"'`.

<a id="by-35"></a>
## `BY-35` Cache in Front
<!-- Build Your Own |  | A shelf that answers without knowing what an order is -->
The shelf is a server for the visitor and a client for the cellar. It reads the method, `Cache-Control` and `ETag`, and never the body.

```python
# Step 3: a shelf behind the wall, a cache that knows HTTP and no orders. Run: python3 step3.py
import http.client, re, time
from http.server import BaseHTTPRequestHandler
from step1 import folders, open_counter, send
from step2 import Guarded, versions

class Shelf(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    cellar, copies = None, {}                   # port of the origin, path -> (good until, fields, body)
    def log_message(self, *args): pass

    def ask(self, **extra):                     # carry the request on, unread
        size = self.headers.get("Content-Length", "0")
        if not (size.isdecimal() and len(size) < 9 and self.path.isascii()): return 400, {"Content-Length": "0"}, b""
        body = self.rfile.read(int(size))
        line = http.client.HTTPConnection("127.0.0.1", self.cellar, timeout=5)
        line.request(self.command, self.path, body or None, {**dict(self.headers), **extra})
        reply = line.getresponse(); answer = reply.status, dict(reply.getheaders()), reply.read()
        line.close()
        return answer
    def seconds(self, fields):                  # how long may a copy be used?
        life = re.search(r"max-age=(\d+)", fields.get("Cache-Control", ""))
        return int(life[1]) if life else 0
    def give(self, did, status, fields, body):
        self.send_response_only(status)
        for name, value in fields.items(): self.send_header(name, value)
        self.send_header("Shelf", did); self.end_headers(); self.wfile.write(body)

    def do_GET(self):
        until, fields, body = self.copies.get(self.path, (0, {}, b""))
        if time.monotonic() < until: return self.give("copy", 200, fields, body)
        mine = {"If-None-Match": fields["ETag"]} if "ETag" in fields and "If-None-Match" not in self.headers else {}
        status, new, text = self.ask(**mine)
        did = "asked"
        if status == 304 and mine: status, new, text, did = 200, {**fields, **new}, body, "still good"
        life = self.seconds(new)
        if status == 200 and life: self.copies[self.path] = time.monotonic() + life, new, text
        self.give(did, status, new, text)
    def do_PUT(self):                           # not a look: pass it on, forget the copy
        answer = self.ask()
        if answer[0] < 400: self.copies.pop(self.path, None)
        self.give("passed on", *answer)
    do_POST = do_DELETE = do_PUT

if __name__ == "__main__":
    folders["/orders/2041"], versions["/orders/2041"] = {"phone": "4010", "leave_at": "baker"}, 7
    Shelf.cellar = cellar = open_counter(Guarded)
    shelf = open_counter(Shelf)
    send(shelf, "Ines", "GET", "/orders/2041")
    send(shelf, "Tom", "GET", "/orders/2041")
    time.sleep(1.1); print("... 1.1 seconds later")
    send(shelf, "Tom", "GET", "/orders/2041")
    send(shelf, "Ines", "PUT", "/orders/2041", {"phone": "5020", "leave_at": "baker"}, If_Match='"7"')
    send(shelf, "Tom", "GET", "/orders/2041")
    send(cellar, "Vera", "PUT", "/orders/2041", {"phone": "6030", "leave_at": "baker"}, If_Match='"8"')
    send(shelf, "Tom", "GET", "/orders/2041")
```

```text
Ines  GET    /orders/2041      -> 200 ETag: "7" Shelf: asked {"phone": "4010", "leave_at": "baker"}
Tom   GET    /orders/2041      -> 200 ETag: "7" Shelf: copy {"phone": "4010", "leave_at": "baker"}
... 1.1 seconds later
Tom   GET    /orders/2041      -> 200 ETag: "7" Shelf: still good {"phone": "4010", "leave_at": "baker"}
Ines  PUT    /orders/2041 "7"  -> 200 ETag: "8" Shelf: passed on {"phone": "5020", "leave_at": "baker"}
Tom   GET    /orders/2041      -> 200 ETag: "8" Shelf: asked {"phone": "5020", "leave_at": "baker"}
Vera  PUT    /orders/2041 "8"  -> 200 ETag: "9" {"phone": "6030", "leave_at": "baker"}
Tom   GET    /orders/2041      -> 200 ETag: "8" Shelf: copy {"phone": "5020", "leave_at": "baker"}
```

- **Line 2** is answered from the shelf. The cellar noticed nothing.
- **"still good"**: after 1.1 s the stamp has run out. The shelf asks with `If-None-Match`, gets 304, and hands out the old body.
- **Ines's PUT** passes the shelf, so the shelf forgets its copy. Tom sees 5020 at once.
- **The last two lines are the catch.** Vera changes the sheet at another door, directly at the cellar. The shelf still has version 8 and gives Tom 5020, although 6030 is true. It ends after at most one second, because the sheet said `max-age=1`.

One gap is left in for simplicity: a slow GET that arrives after a PUT can put an old sheet back on the shelf. [Cache-Aside](../../../system-design/caching-strategies/cache-aside/README.md) shows this race and its cure.

<a id="by-36"></a>
## `BY-36` Break It: GET That Deletes
<!-- Build Your Own |  | How a helper empties your archive in four requests -->
Now you rebuild the accident of [May 2005](#rc-29) in small. The list of orders offers two links for each, and a helper fetches all links "to save time".

```python
# Step 4: break it with a GET that deletes, then repair it. Run: python3 step4.py
import http.client, json
from step1 import folders, open_counter, send
from step2 import Guarded, lock, versions

class Careless(Guarded):
    def do_GET(self):
        if self.path.endswith("/delete"):       # a look that destroys
            with lock: folders.pop(self.path[:-len("/delete")], None)
            return self.answer(200, {"deleted": True})
        if self.path != "/orders": return super().do_GET()
        self.answer(200, [{"self": path, "delete": path + "/delete"} for path in sorted(folders)])

class Honest(Guarded):
    def do_GET(self):
        if self.path != "/orders": return super().do_GET()
        self.answer(200, [{"self": path, "delete": path} for path in sorted(folders)])
    def do_DELETE(self):                        # destroy, with a form of its own
        with lock: known = folders.pop(self.path, None)
        self.answer(204 if known else 404)

def eager_helper(port, start):                  # fetches everything that a page links to, "to save time"
    line = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
    line.request("GET", start); page = json.loads(line.getresponse().read())
    for row in page:
        for link in row.values():
            line.request("GET", link); reply = line.getresponse(); reply.read()
            print("  helper GET", link, "->", reply.status)

if __name__ == "__main__":
    for counter in (Careless, Honest):
        for number in ("2041", "2042"):
            folders["/orders/" + number], versions["/orders/" + number] = {"phone": "4010", "leave_at": "baker"}, 7
        port = open_counter(counter)
        print(f"--- {counter.__name__}: {len(folders)} folders"); eager_helper(port, "/orders")
        print("folders left:", len(folders))
    send(port, "Ines", "DELETE", "/orders/2042")
    send(port, "Ines", "DELETE", "/orders/2042")
    print("folders left:", len(folders))
```

```text
--- Careless: 2 folders
  helper GET /orders/2041 -> 200
  helper GET /orders/2041/delete -> 200
  helper GET /orders/2042 -> 200
  helper GET /orders/2042/delete -> 200
folders left: 0
--- Honest: 2 folders
  helper GET /orders/2041 -> 200
  helper GET /orders/2041 -> 200
  helper GET /orders/2042 -> 200
  helper GET /orders/2042 -> 200
folders left: 2
Ines  DELETE /orders/2042      -> 204
Ines  DELETE /orders/2042      -> 404
folders left: 1
```

- **Careless**: 2 folders, 4 harmless-looking requests, 0 folders left. The log of the server shows nothing but successful GETs.
- **Honest**: the same helper, unchanged, and nothing is lost. "delete" now names the same address, and the destroying form is `DELETE`, which no link can send.
- **DELETE twice**: 204, then 404. The state is the same, and that's what idempotent means.

<a id="by-37"></a>
## `BY-37` Exercises
<!-- Build Your Own |  | Four changes, from one line to eight clerks at once -->
All answers are in [answers.py](build/answers.py) and run together with `python3 answers.py`. If you type along, start your file with these lines. They import the steps and put order 2041 back, now with a price:

```python
import threading
from http.server import ThreadingHTTPServer
from step1 import Archive, call, folders, open_counter, send
from step2 import Guarded, Versioned, versions
from step3 import Shelf
ThreadingHTTPServer.request_queue_size = 64     # room for eight clerks who all knock at once
folders["/orders/2041"], versions["/orders/2041"] = {"phone": "4010", "leave_at": "baker", "total": 12990}, 7
```

**1. A form that doesn't exist here.** `DELETE` on the server of step 2 gives 501, "I don't know this method at all". Say instead that this *folder* can't be destroyed, and which forms it has.

<details><summary>Answer</summary>

```python
class Polite(Guarded):
    def do_DELETE(self): self.answer(405, {"error": "not for this folder"}, Allow="GET, PUT")

send(open_counter(Polite), "Tom", "DELETE", "/orders/2041")
```

```text
Tom   DELETE /orders/2041      -> 405 Allow: GET, PUT {"error": "not for this folder"}
```

405 has to come with `Allow`. So a client learns what's possible without reading documentation.
</details>

**2. The hole of GitHub.** Add a PATCH that changes only the fields that were sent. Then send `{"phone": "5020", "total": 1}` and buy a teapot for a cent. Repair it.

<details><summary>Answer</summary>

```python
class Loose(Guarded):
    allowed = {"phone", "leave_at", "total", "owner"}
    def do_PATCH(self):
        change = self.sheet()
        if change is None or self.path not in folders: return self.answer(400 if change is None else 404, {"error": "a JSON object, for a folder that exists"})
        if set(change) - self.allowed:
            return self.answer(422, {"error": f"not yours: {sorted(set(change) - self.allowed)}"})
        self.store(self.path, {**folders[self.path], **change})
        self.answer(200, folders[self.path])
class Strict(Loose): allowed = {"phone", "leave_at"}

for counter in (Loose, Strict):
    send(open_counter(counter), "Eve", "PATCH", "/orders/2041", {"phone": "5020", "total": 1})
```

```text
Eve   PATCH  /orders/2041      -> 200  {"phone": "5020", "leave_at": "baker", "total": 1}
Eve   PATCH  /orders/2041      -> 422  {"error": "not yours: ['total']"}
```

The list names what's *allowed*. A list of forbidden fields would forget the field that somebody adds next year. This short PATCH has no lock and no condition, so for two writers it needs both, as in step 2.
</details>

**3. The hole of Steam.** The address `/me` answers with the name of whoever asks. Put the shelf of step 3 in front and ask as Ines, then as Tom. Which *two* things have to be right so that Tom gets his own page?

<details><summary>Answer</summary>

```python
class Me(Archive):
    label = "max-age=60"
    def do_GET(self): self.answer(200, {"you_are": self.headers["Authorization"]}, Cache_Control=self.label)
class PrivateMe(Me): label = "private, max-age=60"
class CarefulShelf(Shelf):
    def seconds(self, fields):
        return 0 if "private" in fields.get("Cache-Control", "") else super().seconds(fields)

for counter, shelf in ((Me, Shelf), (Me, CarefulShelf), (PrivateMe, CarefulShelf)):
    Shelf.cellar, shelf.copies = open_counter(counter), {}
    port = open_counter(shelf)
    print(counter.__name__, "behind", shelf.__name__)
    for who in ("Ines", "Tom"): send(port, who, "GET", "/me", Authorization=who)
```

```text
Me behind Shelf
Ines  GET    /me          Ines -> 200 Shelf: asked {"you_are": "Ines"}
Tom   GET    /me          Tom  -> 200 Shelf: copy {"you_are": "Ines"}
Me behind CarefulShelf
Ines  GET    /me          Ines -> 200 Shelf: asked {"you_are": "Ines"}
Tom   GET    /me          Tom  -> 200 Shelf: copy {"you_are": "Ines"}
PrivateMe behind CarefulShelf
Ines  GET    /me          Ines -> 200 Shelf: asked {"you_are": "Ines"}
Tom   GET    /me          Tom  -> 200 Shelf: asked {"you_are": "Tom"}
```

The origin has to say `private`, and the shelf has to obey. One of the two isn't enough. A real shared cache has a second belt: it doesn't reuse an answer to a request with `Authorization` unless a word such as `public` allows it. Our shelf ignores that rule, and a website that recognizes its visitors by a cookie can't count on it, because HTTP has no such rule for cookies.
</details>

**4. Eight clerks, one sheet.** Eight threads each add 25 visits to `{"visits": 0}`: look, add one, replace. How many visits does the sheet show with `Versioned`, and how many with `Guarded` if each clerk tries again after a 412?

<details><summary>Answer</summary>

```python
def add_visits(port):
    for _ in range(25):
        while True:
            _, fields, sheet = call(port, "GET", "/orders/2041")
            status, _, _ = call(port, "PUT", "/orders/2041", {"visits": sheet["visits"] + 1}, If_Match=fields["ETag"])
            if status == 200: break
            refused.append(status)

for counter in (Versioned, Guarded):
    folders["/orders/2041"], refused, port = {"visits": 0}, [], open_counter(counter)
    clerks = [threading.Thread(target=add_visits, args=(port,)) for _ in range(8)]
    for clerk in clerks: clerk.start()
    for clerk in clerks: clerk.join()
    print(f"{counter.__name__}: 200 visits added, the sheet says {folders['/orders/2041']['visits']}, refused: {len(refused)}")
```

```text
Versioned: 200 visits added, the sheet says 43, refused: 0
Guarded: 200 visits added, the sheet says 200, refused: 671
```

One run, and the numbers change a little each time. Without the comparison about four of five visits are lost, and every request got a 200. With it none is lost, and the price is several hundred refused attempts. If so many people write to one sheet, a version is the wrong tool: give the server a form "add one" (`POST /orders/2041/visits`), so that nobody has to look first.
</details>

The page's other programs, of which two need [Node.js](https://nodejs.org): `node styles.mjs` prints the table of the five styles, `node blind_proxy.mjs` the thirteen lines of the proxy, `python3 sums.py` the tables behind the graphs, and `python3 messages.py` all seven messages of the slow motion.

# Reference
For looking something up.

<a id="rf-38"></a>
## `RF-38` Common Mistakes
<!-- Reference | Look it up | Which beliefs about REST are wrong, and why -->
| People think | In truth | Where |
|---|---|---|
| PUT is safe because it's idempotent | safe means "changes nothing". Idempotent means "twice is like once". PUT is only the second | [Methods](#rr-08) |
| A repeated request with an ETag loses nothing | only if the change was put onto the new version. The new tag on the old sheet overwrites | [If-Match](#sm-21) |
| `no-cache` forbids keeping a copy | it demands a question before each use. `no-store` forbids keeping | [Cacheability](#ac-11) |
| Without `Cache-Control` nothing is cached | a cache may guess a lifetime | [Cacheability](#ac-11) |
| Caching for one second is pointless | at 50 requests a second it saves 98 % | [Lifetime](#bx-24) |
| A stateless API has no logins | it has them, in each request | [Statelessness](#ac-10) |
| A secret, long id protects an order | an address isn't a permission | [URL](#rr-07) |
| "Are you sure?" protects a delete link | that question is asked in the browser. Helpers fetch the link without it | [2005](#rc-29) |
| A proxy that answers 502 did nothing | the server behind may have finished the work | [Blind proxy](#bx-23) |
| gRPC needs a third of the bytes | a third for the body. For a small call with a token three quarters, or 57 % if the library remembers the token | [Sizes](#st-17) |

<a id="rf-39"></a>
## `RF-39` Formulas
<!-- Reference |  | The sums of this page in one table -->
| Question | Formula | On this page |
|---|---|---|
| Requests that still reach the origin | r / (1 + r × max-age) | 50/s, 60 s: 1.00 a minute |
| Chance that somebody else saves in between | 1 - e^(-saves per second × seconds open) | 60 an hour, 26 s: 35 % |
| Logins lost per client in a rolling deploy of n instances | (qⁿ - 1) / (q - 1) / n with q = n / (n - 1) | n = 6: 1.655 |
| Wait for a chain of requests | longest chain × round trip | 3 × 80 = 240 ms |
| Cost of the token | bytes × requests a day | 223 × 345.6 M = 77.1 GB |

All of them are **calc**, and [sums.py](sums.py) and [styles.mjs](styles.mjs) print them.

<a id="rf-40"></a>
## `RF-40` Glossary
<!-- Reference |  | Terms with their place in the archive -->
| Term | Meaning | In the archive |
|---|---|---|
| Resource | what a URL stands for, whatever its state is now | what folder 2041 is about |
| Representation | a message that describes a state of the resource | the copy, or the sheet you hand in |
| Safe | the client asks for no change | LOOK |
| Idempotent | several equal requests are meant to have the effect of one | destroying a folder that's already ash |
| Stateless | each request can be understood alone | a form that says everything |
| Uniform interface | the same few methods for all resources | four forms for every folder |
| Intermediary | a proxy, cache or gateway between client and server | the shelf, the guard, the errand boy |
| Origin | the server that has the last word about a resource | the cellar |
| Hypermedia | the answer contains the possible next steps | "see also: folder 2077" |
| Validator | a value that shows whether something has changed, such as an ETag | the version number |
| Lost update | a write that wipes out another one without anybody noticing | the phone number 5020 |
| Mass assignment | writing every field that came in | the clerk copies "belongs to: me" |
| Rolling deploy | replacing instances one after the other while the service runs | one clerk after the other goes home |

<a id="rf-41"></a>
## `RF-41` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Fielding, *Architectural Styles and the Design of Network-based Software Architectures*, chapter 5, dissertation, UC Irvine, 2000 [link](https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm) | `read` |
| <a id="r2"></a>2 | Fielding, "REST APIs must be hypertext-driven", with his comments, October 2008 [link](https://roy.gbiv.com/untangled/2008/rest-apis-must-be-hypertext-driven) | `read` |
| <a id="r3"></a>3 | RFC 9110, *HTTP Semantics*, sections 3.2 and 9.2, June 2022 [link](https://www.rfc-editor.org/rfc/rfc9110.txt) | `read` |
| <a id="r4"></a>4 | RFC 9111, *HTTP Caching*, sections 3.5, 4 and 4.4, June 2022 [link](https://www.rfc-editor.org/rfc/rfc9111.txt) | `read` |
| <a id="r5"></a>5 | Fowler, "Richardson Maturity Model", 18 March 2010 [link](https://martinfowler.com/articles/richardsonMaturityModel.html) | `read` |
| <a id="r6"></a>6 | *The Twelve-Factor App*, "Processes" [link](https://12factor.net/processes) | `read` |
| <a id="r7"></a>7 | GitHub, "The GitHub GraphQL API", 2016 [link](https://github.blog/developer-skills/github/the-github-graphql-api/) | `read` |
| <a id="r8"></a>8 | GitHub Docs, "Using pagination in the REST API", opened December 2026 [link](https://docs.github.com/en/rest/using-the-rest-api/using-pagination-in-the-rest-api) | `read` |
| <a id="r9"></a>9 | Kubernetes, KEP-1164, "Deprecate and Remove SelfLink" [link](https://raw.githubusercontent.com/kubernetes/enhancements/4bc1288ebf599c39a74161294769689f713618f7/keps/sig-api-machinery/1164-remove-selflink/README.md) | `read` |
| <a id="r10"></a>10 | Stripe API Reference, "Update a customer", opened December 2026 [link](https://docs.stripe.com/api/customers/update.md) | `read` |
| <a id="r11"></a>11 | GitHub Docs, "REST API endpoints for pull requests", opened December 2026 [link](https://docs.github.com/en/rest/pulls/pulls) | `read` |
| <a id="r12"></a>12 | Kubernetes documentation, "Kubernetes API Concepts", opened December 2026 [link](https://kubernetes.io/docs/reference/using-api/api-concepts/) | `read` |
| <a id="r13"></a>13 | Stripe API Reference, "Capture a PaymentIntent", opened December 2026 [link](https://docs.stripe.com/api/payment_intents/capture.md) | `read` |
| <a id="r14"></a>14 | Stripe API Reference, introduction, opened December 2026 [link](https://docs.stripe.com/api.md) | `read` |
| <a id="r15"></a>15 | Stripe Docs, "Expanding responses" [link](https://docs.stripe.com/expand?locale=en-US) | `read` |
| <a id="r16"></a>16 | 37signals, "Google Web Accelerator: Hey, not so fast", 6 May 2005 [link](https://signalvnoise.com/archives2/google_web_accelerator_hey_not_so_fast_an_alert_for_web_app_designers.php) | `read` |
| <a id="r17"></a>17 | Valve, "Update on Christmas Issues", December 2015 [link](https://store.steampowered.com/oldnews/19852) | `read` |
| <a id="r18"></a>18 | Helton, "Kubernetes Remote Code Execution Via Nodes/Proxy GET Permission", 26 January 2026 [link](https://grahamhelton.com/blog/nodes-proxy-rce) | `read` |
| <a id="r19"></a>19 | Kubernetes blog, "Kubernetes v1.36: Fine-Grained Kubelet API Authorization Graduates to GA", 24 April 2026 [link](https://kubernetes.io/blog/2026/04/24/kubernetes-v1-36-fine-grained-kubelet-authorization-ga) | `read` |
| <a id="r20"></a>20 | Bu, "Stripe's payments APIs: The first 10 years", 15 December 2020 [link](https://stripe.com/blog/payment-api-design) | `read` |
| <a id="r21"></a>21 | NGINX, "Changes", entry for 1.7.3, 8 July 2014 [link](https://nginx.org/en/CHANGES) | `read` |
| <a id="r22"></a>22 | RFC 6585, *Additional HTTP Status Codes*, section 3, April 2012 [link](https://www.rfc-editor.org/rfc/rfc6585.txt) | `read` |
| <a id="r23"></a>23 | GitHub Docs, "Best practices for using the REST API", opened December 2026 [link](https://docs.github.com/en/rest/using-the-rest-api/best-practices-for-using-the-rest-api) | `read` |
| <a id="r24"></a>24 | GitHub REST API, the repository octocat/Hello-World, opened 22 December 2026 [link](https://api.github.com/repos/octocat/Hello-World) | `read` |
| <a id="r25"></a>25 | Leyden, "Google puts the brake on Web Accelerator", The Register, 13 May 2005 [link](https://www.theregister.co.uk/2005/05/13/google_accelerator_suspended/) | `read` |
| <a id="r26"></a>26 | Homakov, "Hacking rails/rails repo", 4 March 2012 [link](http://homakov.blogspot.com/2012/03/how-to.html) | `read` |
| <a id="r27"></a>27 | Preston-Werner, "Public Key Security Vulnerability and Mitigation", GitHub, 4 March 2012 [link](https://github.blog/news-insights/company-news/public-key-security-vulnerability-and-mitigation/) | `read` |
| <a id="r28"></a>28 | Ruby on Rails, "Rails 3.2.3 has been released!", 30 March 2012 [link](https://rubyonrails.org/2012/3/30/ann-rails-3-2-3-has-been-released) | `read` |
| <a id="r29"></a>29 | Ruby on Rails Guides 4.0, "A Guide for Upgrading Ruby on Rails" [link](https://guides.rubyonrails.org/v4.0/upgrading_ruby_on_rails.html) | `read` |
