<!-- NW-11.52 | deep | L -->
# HTTP/2
`NW-11.52` [Networking](../../README.md) › Network Protocols › HTTP Versions · about 89 minutes

HTTP is the language in which browsers and servers talk. Version 2 says the same things as version 1.1, but it cuts every message into small numbered pieces, so that a hundred questions and answers can share one connection without waiting for each other. Half of the requests that Cloudflare counted in 2025, a company in front of millions of websites, travel this way [[5]](#r5). After this page you can read its bytes, say why a page loads faster over one connection than over six, find the setting that makes it slower instead, and explain how a protocol without a single programming error made the largest attack of its time possible.

**Needs**: [HTTP/1.1](../http-1-1/README.md), [Flow Control](../../tcp/flow-control/README.md), [Head-of-Line Blocking](../../tcp/head-of-line-blocking/README.md) (one late piece holds up all behind it). **Leads to**: [HTTP/3](../http-3/README.md), [gRPC](../../../apis-backend/request-response-styles/grpc/README.md), [Layer 4 vs Layer 7 Balancing](../../load-balancing/layer-4-vs-layer-7-balancing/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Numbered Pieces</a></td><td>How six customers share one wire without waiting for each other</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Shared Codebook</a></td><td>How a long phrase becomes one number, and what a missed page does</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Canceled Orders</a></td><td>How one customer keeps a hundred clerks busy with no open order</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">HTTP/2 Connection</a></td><td>The same wire between your browser and a website</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 20 minutes</td></tr>
    <!-- The Connection -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>The Connection</h3>
    <h8>From hello to goodbye</h8></td>
    <td nowrap><code>CO-05</code></td><td><a href="#co-05">ALPN & Connection Preface</a></td><td>How two programs agree on HTTP/2 without an extra trip</td></tr>
    <tr><td nowrap><code>CO-06</code></td><td><a href="#co-06">Frames & Streams</a></td><td>What stands in front of each piece, and what that number allows</td></tr>
    <tr><td nowrap><code>CO-07</code></td><td><a href="#co-07">Settings</a></td><td>The six numbers that each side tells the other, and their defaults</td></tr>
    <tr><td nowrap><code>CO-08</code></td><td><a href="#co-08">Stream & Connection Windows</a></td><td>How a receiver slows down one sender without stopping the others</td></tr>
    <tr><td nowrap><code>CO-09</code></td><td><a href="#co-09">RST_STREAM & GOAWAY</a></td><td>How to end one stream, or all of them, without breaking anything</td></tr>
    <!-- In Use -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>In Use</h3>
    <h8>Choosing and operating</h8></td>
    <td nowrap><code>US-10</code></td><td><a href="#us-10">HTTP/2 vs HTTP/1.1</a></td><td>What one connection saves on a page with 40 files, and when it loses</td></tr>
    <tr><td nowrap><code>US-11</code></td><td><a href="#us-11">Extensible Priorities</a></td><td>How a browser says what it needs first, and what became of the first design</td></tr>
    <tr><td nowrap><code>US-12</code></td><td><a href="#us-12">Load Balancing Long Connections</a></td><td>How ten clients overload ten servers while thirty have nothing to do</td></tr>
    <tr><td nowrap><code>US-13</code></td><td><a href="#us-13">HTTP/2 to Backends</a></td><td>HTTP/2 outside, HTTP/1.1 inside, and what gets lost in the translation</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 39 minutes</td></tr>
    <!-- Bytes on the Wire -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Bytes on the Wire</h3>
    <h8>From the preface to the last DATA frame</h8></td>
    <td nowrap><code>WB-14</code></td><td><a href="#wb-14">Request & Response Bytes</a></td><td>Every byte of GET /photos/42 and of its answer</td></tr>
    <tr><td nowrap><code>WB-15</code></td><td><a href="#wb-15">Frame Types</a></td><td>What the ten kinds of frames are for, and where each may stand</td></tr>
    <tr><td nowrap><code>WB-16</code></td><td><a href="#wb-16">Stream States</a></td><td>When a stream counts as open, and the step at which it stops counting</td></tr>
    <tr><td nowrap><code>WB-17</code></td><td><a href="#wb-17">Multiplexing</a></td><td>The six answers of the telegraph office on a line of 100 Mbit/s, frame by frame</td></tr>
    <!-- The Codebook (HPACK) -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Codebook (HPACK)</h3>
    <h8>How 94 bytes become 14</h8></td>
    <td nowrap><code>HC-18</code></td><td><a href="#hc-18">Static & Dynamic Tables</a></td><td>Which phrases are printed, which are learned, and how a number changes</td></tr>
    <tr><td nowrap><code>HC-19</code></td><td><a href="#hc-19">Huffman & Integer Coding</a></td><td>How /photos/42 fits in 7 bytes, by hand</td></tr>
    <tr><td nowrap><code>HC-20</code></td><td><a href="#hc-20">Compression State Errors</a></td><td>How one skipped block makes every later request say something else</td></tr>
    <tr><td nowrap><code>HC-21</code></td><td><a href="#hc-21">CRIME & Never-Indexed Fields</a></td><td>How the length of a message gave away a secret</td></tr>
    <!-- Windows -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Windows</h3>
    <h8>What the default costs</h8></td>
    <td nowrap><code>FL-22</code></td><td><a href="#fl-22">Window & Round Trip</a></td><td>Why a wide line carries 190 KB a second, measured</td></tr>
    <tr><td nowrap><code>FL-23</code></td><td><a href="#fl-23">Stalled Connections</a></td><td>How one answer that nobody reads can stop all the others</td></tr>
    <!-- The Order of the Pieces -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>The Order of the Pieces</h3>
    <h8>Who goes first</h8></td>
    <td nowrap><code>SO-24</code></td><td><a href="#so-24">Sending Order</a></td><td>Why taking turns makes 40 equal files later on average</td></tr>
    <tr><td nowrap><code>SO-25</code></td><td><a href="#so-25">Send Buffers</a></td><td>Why an urgent file waits behind bytes that the server has already given away</td></tr>
    <!-- Life of a Connection -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Life of a Connection</h3>
    <h8>Leaving and sharing</h8></td>
    <td nowrap><code>LC-26</code></td><td><a href="#lc-26">GOAWAY & Retries</a></td><td>A deploy in which no request gets lost</td></tr>
    <tr><td nowrap><code>LC-27</code></td><td><a href="#lc-27">Idle Connections & PING</a></td><td>How a connection dies without a word, and who notices first</td></tr>
    <tr><td nowrap><code>LC-28</code></td><td><a href="#lc-28">Connection Coalescing</a></td><td>When www and img share a connection, and what status 421 says</td></tr>
    <!-- Attacks -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Attacks</h3>
    <h8>What the limit doesn't count</h8></td>
    <td nowrap><code>AT-29</code></td><td><a href="#at-29">Stream Limits & Running Work</a></td><td>Which counter stops which attack, and what a cure costs honest users</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Three attacks and a farewell</h8></td>
    <td nowrap><code>RC-30</code></td><td><a href="#rc-30">Rapid Reset, 2023</a></td><td>How 13 bytes of "never mind" made the largest attack of its time</td></tr>
    <tr><td nowrap><code>RC-31</code></td><td><a href="#rc-31">CONTINUATION Flood, 2024</a></td><td>How a header without an end filled servers' memory, and no log showed it</td></tr>
    <tr><td nowrap><code>RC-32</code></td><td><a href="#rc-32">MadeYouReset, 2025</a></td><td>How a counter for the client's resets was walked around</td></tr>
    <tr><td nowrap><code>RC-33</code></td><td><a href="#rc-33">Server Push, 2015 to 2022</a></td><td>A good idea that needed knowledge which the server doesn't have</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 17 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Python, step by step</h8></td>
    <td nowrap><code>BY-34</code></td><td><a href="#by-34">Frames & Baskets</a></td><td>Nine bytes in front of a piece, and six answers on one wire</td></tr>
    <tr><td nowrap><code>BY-35</code></td><td><a href="#by-35">HPACK</a></td><td>The codebook with its 61 printed lines, the letter code and the learned lines</td></tr>
    <tr><td nowrap><code>BY-36</code></td><td><a href="#by-36">Windows</a></td><td>Two permissions for each piece, and a customer who goes to lunch</td></tr>
    <tr><td nowrap><code>BY-37</code></td><td><a href="#by-37">HTTP/2 Server</a></td><td>All parts on a real connection, tested with the client of Node.js</td></tr>
    <tr><td nowrap><code>BY-38</code></td><td><a href="#by-38">Break It</a></td><td>Lose a line of the codebook, send Ben to lunch, and let Silas in</td></tr>
    <tr><td nowrap><code>BY-39</code></td><td><a href="#by-39">Exercises</a></td><td>Four tasks, from reading a frame to the attack of 2025</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>For looking up</h8></td>
    <td nowrap><code>RF-40</code></td><td><a href="#rf-40">Common Misconceptions</a></td><td>What people get wrong about HTTP/2</td></tr>
    <tr><td nowrap><code>RF-41</code></td><td><a href="#rf-41">Formulas, Codes & Glossary</a></td><td>Sums to repeat with your own numbers, and what an error code in a log means</td></tr>
    <tr><td nowrap><code>RF-42</code></td><td><a href="#rf-42">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
Two telegraph offices, one wire and a new machine. No computer needed.

<a id="id-01"></a>
## `ID-01` Numbered Pieces
<!-- The Idea | A scene | How six customers share one wire without waiting for each other -->
A picture archive takes orders by telegram. In the small office by the harbor, Bruno sends the orders of all customers over a single wire to the head office, where Edith answers them. For years the answers came back in the order of the questions. That had a price.

One morning Ben orders the whole catalog. It has 300 words. Right behind him Ana asks for the title of picture 42, an answer of three words. The wire carries three words a second. So Ben's catalog fills it for 100 seconds, and Ana's three words come after 101.

Then the office gets a new machine. Bruno now writes a number on each order as he sends it: 1 on Ben's, 3 on Ana's, and 5, 7, 9 and 11 on those of four more customers. Edith cuts every answer into pieces of three words, and in front of each piece she writes the number of its order. The pieces go over the wire in turn. In Bruno's office stand six baskets with the same numbers, and he drops each piece into its basket.

![Edith at the left end of a wire, Bruno at the right end with six numbered baskets. On the wire run pieces with the numbers 1, 3, 5, 7, 9, 11 and again 1, 5, 7](./figures/wire.svg)
*Figure 1: One wire, six answers. Only the number in front says to whom a piece belongs.*

![Two strips with a time axis. In the upper one Ben's catalog fills the first 100 seconds and Ana's answer comes at 101. In the lower one Ana's answer is complete after 2 seconds, the four others after 8 to 11, Ben's catalog after 109](./figures/before-after.svg)
*Figure 2: Ana waits 2 seconds instead of 101. Ben pays for it with 9 seconds. The wire isn't faster, only the order of the pieces is new. Computed by step2.py.*

Letting several people share one wire is older than the telephone. In the 1870s Émile Baudot built a telegraph for which typically four clerks sat at one wire, and a turning disk gave it to each of them for a moment [[4]](#r4).

![A telegraph machine: a large toothed wheel with levers on a brass plate, on a black iron base. A museum label says Station Baudot](./figures/baudot.jpg)
*Figure 3: Part of a Baudot telegraph in a museum in northern France. In its system everybody had a fixed turn. With numbers, any piece may come at any time. Photo: Pierre André Leclercq, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:T%C3%A9l%C3%A9graphie,Station_Baudot_1870.-.jpg). Scaled down.*

<a id="id-02"></a>
## `ID-02` Shared Codebook
<!-- The Idea |  | How a long phrase becomes one number, and what a missed page does -->
Every telegram begins with the same phrases: "to the picture archive, side building", "with kind regards from Ana". So both offices keep a codebook. Its first 61 phrases are printed, the same in all offices of the country. After them comes empty paper. When Bruno uses a new phrase, he sends it in full once and says "write that down". Both write it down as number 62, and each older phrase of their own moves back by one, to 63, 64 and so on. From then on he sends two digits instead of a sentence.

This works only as long as both books are the same. One day Bruno sends an order that contains a new phrase, and a moment later the customer takes it back. Edith throws the telegram away without reading it. It isn't needed any more, she thinks.

![Three pictures. Bruno sends a new phrase and writes it down as 62. Edith throws the canceled telegram away unread, so her 62 is still the side building. Bruno's next telegram says 62 and means the main building, and Edith reads side building](./figures/codebook-comic.svg)
*Figure 4: Nobody hears an alarm. Edith's book has a number 62 too. It's just another building.*

From now on every learned phrase on this wire can say something else than Bruno meant. That's why the rule of the new machine is strict: read each telegram to its end, also one that nobody wants any more. And whoever finds a number that isn't in their book ends the call, and both start with fresh books.

<a id="id-03"></a>
## `ID-03` Canceled Orders
<!-- The Idea |  | How one customer keeps a hundred clerks busy with no open order -->
The new machine lets a customer have many orders open at the same time. So that nobody orders the whole archive, a board hangs in Edith's office: "At most 10 open orders per wire." She has 100 clerks. Each of them needs five minutes to fetch a picture from the cellar.

Silas has a wire of his own to the head office. He sends an order and takes it back at once. A second later he sends the next one and takes that back too. Edith's board is content: Silas never has more than one order open.

![Four pictures. Silas orders and cancels. Edith looks at her board and sees no open order. In the cellar clerks are looking for pictures that nobody wants. Ana asks for picture 42 and no clerk is left](./figures/silas.svg)
*Figure 5: The board counts open orders. The work happens in the cellar, and nobody counts that.*

But with each order a clerk has gone down to the cellar, and nobody calls him back. After 100 seconds all 100 clerks are below, looking for pictures that nobody wants. Ana's order comes a second later and finds nobody.

**The cure** counts something else:

![Three pictures. Edith crosses out open orders on the board and writes clerks at work. Silas's eleventh order is refused because ten clerks are still in the cellar for him. Ana gets a clerk](./figures/silas-cure.svg)
*Figure 6: An order counts until its clerk is back upstairs, taken back or not. Silas can keep ten clerks busy, and 90 are there for everybody else.*

And there's a second rule: whoever is refused again and again loses the wire. Silas could still order ten wires. So the office also limits the wires per customer, and the number of clerks for all strangers together.

<a id="id-04"></a>
## `ID-04` HTTP/2 Connection
<!-- The Idea |  | The same wire between your browser and a website -->
A web page isn't one thing. It's a text with dozens of pictures, fonts and small programs, and the browser has to ask for each of them. These are the customers in Bruno's office. The browser is Bruno. The website's computer is Edith. Her clerks are the jobs that this computer has running, and the cellar is where the slow work happens, such as a search in a large store of data. Silas is a program that somebody wrote only to keep the clerks busy.

![A browser with the parts of a page on the left and a server on the right. Between them one connection that carries numbered pieces in both directions](./figures/computer.svg)
*Figure 7: One page, one connection. Each part of the page has its own number, and the pieces run mixed.*

| Word | In the telegraph office | What it means |
|---|---|---|
| Connection | the wire | a channel between two computers. What goes in at one end comes out at the other, in the same order |
| Frame | a piece with its number | a small packet of up to about 16,000 letters, with a label in front |
| Stream | all pieces with the same number | one question and its answer |
| Multiplexing | the machine that mixes | many streams share one connection |
| HPACK | the codebook | the way in which both sides replace repeated phrases by numbers |
| Window | the room that's left in a basket | how much the other side may still send |
| Reset | "I take it back" | a frame that ends one stream and leaves the others alone |
| Stream limit | the board | how many streams may be open at once |
| Job | a clerk in the cellar | work that the server has begun for one request |
| Rapid Reset | Silas's trick | open, take back, repeat, so that the limit never counts the work |

**Where the picture stops being true.**
- Bruno's customers are strangers. In a browser they're parts of one page for one person. Between two computers of a company they really can be strangers.
- A piece doesn't take a second. A full one is on an ordinary home line for about a thousandth of a second. What takes time is the way: a question to another continent and its answer need a fifth of a second.
- Real boards don't say 10. A usual limit is 100 or more.
- One thing the new machine didn't change: there's still only one wire, and it hands everything over in the order in which it was sent. If a piece of Ben's catalog gets lost and has to be sent again, all pieces behind it wait, also Ana's, although they have already arrived. It's called [head-of-line blocking](../../tcp/head-of-line-blocking/README.md), and only HTTP/3 got rid of it.

**Where you've met it.** Many of the websites that you open every day speak HTTP/2, and you don't notice, because the address looks the same. A company that stands in front of millions of websites counted half of all requests in this version in 2025. The other half was split between the older and the newer one [[5]](#r5). You've probably used a reset too, by leaving such a page before it had finished loading.

**In one breath.** HTTP/2 cuts all questions and answers into pieces with a number in front, so many of them can share one connection and a short answer doesn't wait behind a long one. Both sides also keep a book of phrases, so that repeated words become small numbers. What stays shared, the wire, the book and the people who do the work, is where its troubles come from.

What exactly stands in front of a piece, who decides which piece goes first, and why can one connection be slower than six?

# Level 2: How it works
The archive grows. Now it's a website, www.photos.example, and Ana's page there has 40 pictures. The words for this level:

- **TCP** makes the connection. It cuts what you send into **packets** of up to about 1,500 bytes and delivers all bytes completely and in order. A **byte** is one sign here, such as a letter.
- **TLS** encrypts what runs over the connection.
- **Round trip**: the time for a message to get there and for the answer to come back. Opening a connection costs one for TCP and one for TLS 1.3, the current version.
- **GET** is the request for a page or file. `/photos/42` after it is the **path**, the name of what's wanted.
- **Header fields** are the lines around the content: the website's name, the kind of browser, who is logged in. A **cookie** is such a field: a note that a website gives your browser, which sends it along each time.
- **Status**: the number with which each answer starts. 200 means "here it is", 404 "no such thing".
- **Content-length**: the header field in which HTTP/1.1 states how long the content is. The reader cuts there.
- **Proxy**: a computer in between that takes requests in and passes them on. A **load balancer** is a proxy that deals them out to several servers.
- **Client** and **server**: the side that asks and the side that answers.
- **Hex**: counting with 16 digits, 0 to 9 and a to f. `0x2c` is 2 × 16 + 12 = 44.
- **RFC**: the standards of the internet are numbered documents called RFC. HTTP/2 is number 9113 [[1]](#r1), its codebook HPACK number 7541 [[2]](#r2).
- **KiB, MiB**: 1,024 bytes, and 1,024 times that.

![Three nested boxes: one TCP connection with TLS, in it three streams, in the streams frames of the types HEADERS and DATA. Below, the same frames in the order in which they run over the connection](./figures/parts.svg)
*Figure 8: A stream isn't a thing on the line. It exists only because both sides sort the frames by their number.*

This is the way of one request:

1. The browser has a connection to the server, or opens one. While they agree on TLS, they also agree on HTTP/2.
2. It takes the next free number for a new stream. Its own numbers are odd: 1, 3, 5.
3. It packs the header fields with HPACK and sends them in a `HEADERS` frame. For a GET that's the whole request.
4. The server unpacks them, starts to work, and answers with a `HEADERS` frame of the same number: status and fields.
5. The content follows in `DATA` frames, mixed with those of other streams.
6. The last frame carries the flag `END_STREAM`. The stream is over, the connection stays.

## Reference archive
| Parameter | Value | Origin |
|---|---|---|
| Site | www.photos.example, `GET /photos/42` is Ana's, on stream 3 beside the catalog | set |
| Way | São Paulo to Frankfurt, 200 ms round trip | set |
| Page | 30,000 bytes of HTML (its text), then 40 files of 29,250 bytes, 1.2 MB in all | set |
| Opening a connection | 2 round trips: TCP and TLS 1.3 | calc |
| First packets | 10 in the first round trip, then twice as many each time, 1,448 bytes each | set |
| Largest frame | 16,384 bytes, until the receiver allows more | RFC 9113 [[1]](#r1) |
| Window at the start | 65,535 bytes for each stream, and 65,535 for the whole connection | RFC 9113 [[1]](#r1) |
| Codebook | 61 printed lines, 4,096 bytes of room for new ones per direction | RFC 7541 [[2]](#r2) |
| Streams at once | 100 | set |
| Silas's picture | 1 s of work, the five minutes in the cellar | set |
| Server room | 40 servers, 100,000 requests a second in all | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. Way, page and packets are the same as on the page about [HTTP/1.1](../http-1-1/README.md), so the times can be compared. Lost packets and the server's working time are left out where the page counts round trips.

<a id="co-05"></a>
## `CO-05` ALPN & Connection Preface
<!-- The Connection | From hello to goodbye | How two programs agree on HTTP/2 without an extra trip -->
Before Bruno uses the new machine, he has to know that Edith has one too. The address doesn't say it: `https://` is the same for all versions.

So the browser asks while the two set up encryption. In its first TLS message it lists what it can speak, `h2` and `http/1.1`, and the server picks one in its answer. This is called **ALPN**, "application-layer protocol negotiation". It costs no extra round trip, because the message travels anyway. `h2` means HTTP/2 over TLS [[1]](#r1).

```mermaid
sequenceDiagram
    autonumber
    participant B as Browser
    participant S as Server
    B->>S: TCP: hello
    S->>B: TCP: hello
    B->>S: TLS: hello,<br/>I speak h2, http/1.1
    S->>B: TLS: hello, h2
    B->>S: preface, SETTINGS,<br/>first request
    S->>B: SETTINGS, answer
```
*Figure 9: Two round trips to open, as with HTTP/1.1. The choice of the version rides along in steps 3 and 4.*

Then the client starts with 24 fixed bytes, the **preface**: `PRI * HTTP/2.0`, two line ends, `SM`, two line ends. It looks like a request of the old kind, for a method that doesn't exist. An old server that gets it by mistake is meant to stop there and not to misread what follows. Directly behind it the client sends its settings and its first request, without waiting for the server's.

**Without TLS** it's called `h2c`, and it's used inside data centers. The client has to know in advance that the server speaks it ("prior knowledge"). In the older way the client asked in HTTP/1.1, with a header field called `Upgrade`, whether the server wants to change over. It was never widely used, and the standard of 2022 has given it up [[1]](#r1). According to the working group behind the standard, no browser speaks HTTP/2 without TLS [[32]](#r32).

**Switch it on and look.** In NGINX it's one line since version 1.25.1 (older ones write `listen 443 ssl http2;`), and the stream limit of the [next topics](#co-07) is another [[18]](#r18):

```text
listen 443 ssl;
http2 on;
http2_max_concurrent_streams 128;
```

```bash
curl -s -o /dev/null -w '%{http_version}\n' https://example.com
curl --http2-prior-knowledge http://127.0.0.1:8052/photos/42
```

The first command prints the version that was used, `2` if both sides agreed [[30]](#r30). The second one speaks HTTP/2 at once and without TLS, as the server of [step 5](#by-37) does. Start it first with `python3 step5.py serve`. The NGINX lines and the two commands follow the manuals and weren't run for this page. Node's client did run against the same server. In Chrome, the network view of the developer tools can show a column "Protocol". It says `h2` [[33]](#r33).

<a id="co-06"></a>
## `CO-06` Frames & Streams
<!-- The Connection |  | What stands in front of each piece, and what that number allows -->
A piece needs a label with three facts: how long it is, what it is, and to whom it belongs. In HTTP/2 the label has 9 bytes, always.

- **Length**: 3 bytes. The reader never has to search for an end. In HTTP/1.1 two programs can disagree about where a message stops, and an attacker can hide a second request behind the first. That's called [request smuggling](../http-1-1/README.md#sm-16). Here the question has one answer.
- **Type**: 1 byte. There are ten in the standard. Two carry the messages, `HEADERS` and `DATA`. The others steer: windows, settings, resets, goodbye. Whoever doesn't know a type has to skip the frame, so new ones can be added later [[1]](#r1).
- **Flags**: 1 byte with yes-or-no facts, such as "this was the last frame of the stream".
- **Stream number**: 4 bytes, of which 31 bits are used. Number 0 is the connection itself.

A number is used once and never again. A client counts 1, 3, 5 and so on up to about two billion, then it needs a new connection. At 1,000 requests a second that's after 12 days (**calc**: 2^30 odd numbers / 1,000 / 86,400 s).

**Frames of one stream stay in order, frames of different streams don't care about each other.** That's the whole freedom that the numbers bring. Between two `DATA` frames of the catalog the server may put anything: Ana's answer, a setting, a goodbye. The one exception is a list of header fields that's too long for one frame. Its continuation has to follow directly.

<a id="co-07"></a>
## `CO-07` Settings
<!-- The Connection |  | The six numbers that each side tells the other, and their defaults -->
Before they work together, both offices tell each other what they can take. In HTTP/2 each side sends a `SETTINGS` frame at the start. It doesn't negotiate. It says: these are my limits, keep to them. The other side confirms with an empty frame.

| Setting | What it limits | Without a word | Seen in practice |
|---|---|---|---|
| `HEADER_TABLE_SIZE` | room for new lines in the codebook | 4,096 bytes | Chrome sends a value of its own [[17]](#r17) |
| `ENABLE_PUSH` | may the server send answers that nobody asked for? | yes | Chrome says no [[17]](#r17) |
| `MAX_CONCURRENT_STREAMS` | how many streams the other side may have open | **no limit** | 128 in NGINX [[18]](#r18), 250 in Go's server [[21]](#r21) |
| `INITIAL_WINDOW_SIZE` | bytes that may come on each new stream | 65,535 | 6 MiB in Chrome [[17]](#r17), 4 MiB in Go's client [[20]](#r20) |
| `MAX_FRAME_SIZE` | the largest frame | 16,384 bytes | a larger one helps large bodies, and a small answer then waits longer behind each frame |
| `MAX_HEADER_LIST_SIZE` | all header fields together, unpacked | no limit | advice only: the sender may ignore it |

The defaults come from RFC 9113 [[1]](#r1). Two of them deserve a second look. The stream limit is off until the server says something, and the standard recommends not to go below 100. And there's **no setting for the window of the whole connection**. It starts at 65,535 bytes, and only a `WINDOW_UPDATE` frame opens it further. Many people raise the window of the streams, forget the other one, and wonder why nothing got faster.

A limit holds only once it has arrived. A client may send its first requests before it has seen the server's settings. During an attack in 2023 Cloudflare, a company whose proxies stand in front of millions of websites, lowered its limit to 64. Browsers don't wait for that number and assume 100. On pages with many pictures 36 of the first 100 requests were refused, a counter for suspicious clients took offense and closed the connection, and the whole page failed for honest visitors. Cloudflare went to 100 [[8]](#r8).

**Request 101 waits inside the client**, before a single byte of it is sent. The caller sees a slow request, and the log of the server shows a fast one. So measure the time before sending too. Go's client opens another connection by itself at the limit, unless it's told to be strict (`StrictMaxConcurrentStreams`) [[20]](#r20). Others hold the request back.

<a id="co-08"></a>
## `CO-08` Stream & Connection Windows
<!-- The Connection |  | How a receiver slows down one sender without stopping the others -->
A basket is only so large. If Ben goes to lunch while his catalog arrives, somebody has to tell Edith to stop sending him pieces. The others should still get theirs.

So the receiver gives out permission in bytes, a **window**. Sending uses it up. A `WINDOW_UPDATE` frame gives more. TCP has [the same idea](../../tcp/flow-control/README.md) for everything on the line together. HTTP/2 needs its own, because TCP knows nothing of streams: it could only stop all of them.

There are two windows, and a `DATA` frame has to fit through both:

![A sender with two gates in a row. First a gate for each stream, Ben's closed and Ana's open. Then one gate for the whole connection, through which all pass](./figures/windows.svg)
*Figure 10: Ben's gate is shut, Ana's isn't. But if the wide gate at the end shuts, nobody gets through.*

- **The window of the stream** stops a single answer. That's what it's for.
- **The window of the connection** limits what the receiver has to hold for all streams together.
- **Only `DATA` counts.** Header fields, settings and resets pass at any time. A full window can't keep somebody from canceling.

A receiver opens the first when the program has read the data. For the second there's a choice, and [Stalled Connections](#fl-23) shows what a wrong one does.

<a id="co-09"></a>
## `CO-09` RST_STREAM & GOAWAY
<!-- The Connection |  | How to end one stream, or all of them, without breaking anything -->
You click on a link, and a second later on another one. The first page isn't needed any more. In HTTP/1.1 the browser can only hang up, and the next request pays for a new connection. In HTTP/2 it sends `RST_STREAM`, 13 bytes: this stream is over. Everything else goes on.

For the end of the whole connection there's `GOAWAY`. It names the highest stream number that the sender may still have worked on. So nobody has to guess about the rest.

Both carry a code for the reason, and some codes are promises. They matter when a request must not be done twice. To load a picture again costs nothing. To send an order for money again may pay twice. So the client has to know whether the server had begun:

| What comes back | Has the server begun? | May the client repeat it? |
|---|---|---|
| a reset with `REFUSED_STREAM` | no, that's the promise | yes, even an order for money |
| `GOAWAY`, and my number is higher than the one it names | no | yes, on a new connection |
| `GOAWAY`, my number isn't higher | maybe. The answer can still come | only what may safely happen twice |
| a reset with another code | maybe | only what may safely happen twice |
| the connection dies without a word | maybe | only what may safely happen twice |

The first two rows are an advance over HTTP/1.1, where a client whose connection dies never knows. The standard forbids a server to say "not begun" unless it can guarantee it [[1]](#r1).

<a id="us-10"></a>
## `US-10` HTTP/2 vs HTTP/1.1
<!-- In Use | Choosing and operating | What one connection saves on a page with 40 files, and when it loses -->
With HTTP/1.1 a connection answers one request after the other, so browsers open six. HTTP/2 sends all 40 questions at once over one. This is the page of the reference archive:

![Bars for the time of the page. HTTP/1.1 with one connection 8.8 seconds, with six 2.8, with twelve 2.2. HTTP/2 with the default window 4.4, with an open window 1.8](./figures/page.svg)
*Figure 11: HTTP/2 beats six connections, but only with its window open. With the window of the standard it's slower than what it was meant to replace. Computed by page.py from round trips, not measured on a real line.*

```text
$ python3 page.py
way to fetch the page                    round trips   seconds
HTTP/1.1, 1 connection                            44       8.8
HTTP/1.1, 6 connections                           14       2.8
HTTP/1.1, 12 connections                          11       2.2
HTTP/2, window of the line 65,535                 22       4.4
HTTP/2, window of the line 15 MiB                  9       1.8
...
```

**By hand.** Counted in round trips: opening costs 2. The HTML has 30,000 bytes, that's 21 packets of 1,448. A new connection may send 10 at first and has to wait for the answer "arrived" before it sends more, so they come in two waves, 10 and 11. At 4 the browser knows all 40 files and asks for all of them at once. They have 1,171,520 bytes with their labels, 810 packets. TCP may send 40 packets in the next round, then 80, 160, 320 and 640. After four of these rounds 600 are there, so it takes five. 4 + 5 = 9 round trips, 1.8 s.

**With 65,535 bytes of window** it's another story. The server may send 65,535 bytes, then it has to wait until the browser says "there's room again". That word needs half a round trip, and the next bytes the other half. So no more than 65,535 bytes come per round trip, whatever TCP would allow. The first round brings 57,920 bytes, as before, and the 1,113,600 that are left need 17 more (1,113,600 / 65,535 = 16.99). That makes 18 rounds instead of 5, and 4 + 18 = 22 round trips, 4.4 s in all. And that's the best case. A browser that reports only after half its window, as the library in Node.js does, needs 6.2 s [measured](#fl-22) for the 40 files alone, and about 7 s for the page. The browsers know this and open their windows at the start. Many other programs don't, and [Window & Round Trip](#fl-22) measures one.

**When does it lose?**
- **On a line that loses packets.** One lost packet stops all streams, while six connections still have five that go on. A study of 2014 with SPDY, the forerunner of HTTP/2, found a gain for small objects at low loss and a clear loss for large objects at high loss [[27]](#r27).
- **For a single large file.** There's nothing to mix, and the windows are one more thing that can be too small.
- **When something else is slow.** In the same study, on its slower lines with long round trips, the gain shrank to 7 % once the pages' own dependencies and the browser's computing were counted in [[27]](#r27). A page that waits two seconds for a database doesn't load faster over a better protocol.

**What to undo.** Spreading files over several host names, and gluing small files into large ones, were cures for HTTP/1.1. The first does harm now, because it brings back several connections. The second has lost most of its use.

[HTTP/3](../http-3/README.md) keeps the ideas of streams, windows and a codebook, and replaces TCP by QUIC, which looks after the streams and windows itself. A lost packet then stops only the streams whose pieces it carried.

<a id="us-11"></a>
## `US-11` Extensible Priorities
<!-- In Use |  | How a browser says what it needs first, and what became of the first design -->
Six baskets, one wire: whose piece goes first? "In turn" is fair and often wrong. The browser needs the file with the page's layout before it can draw anything. A picture at the bottom can wait.

HTTP/2 came with a clever answer. Each stream could name another one on which it depends ("picture 42 only after the layout file"), and a weight ("this one gets twice as much of the line as that one"). Together they formed a tree, and the server was to share the line accordingly. In practice browsers built different trees, and many servers ignored them. The standard of 2022 says in plain words that this "was not successful", and drops it [[1]](#r1).

What replaced it fits in one header field [[3]](#r3):

```text
priority: u=1, i
```

- **`u`** is the urgency, from 0 (first) to 7 (last). Without a word it's 3.
- **`i`** stands for incremental: parts of the answer are already useful. A picture that gets sharper while it loads is, a program isn't. Without a word it's off.

The server serves the lowest number first. Among equals without `i` it sends **one after the other**, in the order of the requests, and only those with `i` in turn. That sounds like a step back to the old wire. [Sending Order](#so-24) computes why it's right.

It's still only a wish. The server may ignore it, and whether yours does can be tested: ask for many large pictures and, a moment later, for a small file with `u=0`. If the small one comes last, the wish isn't heard. [Send Buffers](#so-25) names the most common reason.

<a id="us-12"></a>
## `US-12` Load Balancing Long Connections
<!-- In Use |  | How ten clients overload ten servers while thirty have nothing to do -->
Ten offices each have one wire to a room with 40 Ediths. All orders of an office go over its wire. So 30 Ediths sit there with nothing to do, and nobody at the switchboard has made a mistake.

![Forty small squares for servers. Ten are red with 10,000 requests a second each, thirty are empty](./figures/balance.svg)
*Figure 12: The balancer has dealt out ten connections evenly. The requests inside them it doesn't see. Computed by balance.py.*

With HTTP/1.1 this hardly shows, because clients open many connections. HTTP/2 needs one, and keeps it for hours. There are two kinds of balancers. One deals out **connections** and never looks inside. It's called "layer 4", after the layer of the network at which TCP works. The other reads the requests and deals out each one, "layer 7". The first kind has almost nothing to deal out here:

```text
$ python3 balance.py
what is dealt out                         servers at work   busiest server   times the fair share
10 connections, in turn                              10.0         10,000/s            4.0
10 connections, by chance                             9.0         17,778/s            7.1
100 connections (10 each), in turn                   40.0          3,000/s            1.2
100 connections (10 each), by chance                 36.8          6,463/s            2.6
single requests, in turn                             40.0          2,500/s            1.0
by hand, 10 by chance: 40 x (1 - (39/40)^10) = 8.9 servers at work
```

The fair share is 2,500 requests a second. By chance is worse than in turn, because two connections can hit the same server. The third row looks like a cure and is one only as long as all ten connections of a client carry the same load.

This fault takes hours to find, because each instrument looks right: the balancer shows even connections, the average load of all servers is low, and new servers don't help. They get nothing, because no new connections come. Cures, from the one that solves it to the one that eases it:

1. **A balancer that sees requests**, layer 7. It ends the connections of the clients and deals out each request. It has to unpack everything, so it costs more. The choice between the two kinds is a subject of its own, [Layer 4 vs Layer 7 Balancing](../../load-balancing/layer-4-vs-layer-7-balancing/README.md).
2. **Clients that know all servers**, keep a connection to each and take turns. That's common [inside companies](../../../apis-backend/request-response-styles/grpc/README.md#ms-10), and impossible for browsers.
3. **Connections that end.** The server says `GOAWAY` after some minutes, and the client comes back, perhaps at another server. New servers fill up that way. Ten connections on 40 servers stay ten.

<a id="us-13"></a>
## `US-13` HTTP/2 to Backends
<!-- In Use |  | HTTP/2 outside, HTTP/1.1 inside, and what gets lost in the translation -->
Most websites end HTTP/2 at the front door. Behind it, the proxy usually speaks HTTP/1.x to its servers. NGINX can use HTTP/2 there only since version 1.29.4 of December 2025, and only when told to [[19]](#r19).

That's less of a loss than it sounds, if the proxy keeps its connections open. In the same building a round trip takes half a millisecond instead of 200. NGINX speaks HTTP/1.1 and keeps them by default since 1.29.7 of March 2026. Older versions speak HTTP/1.0 to the servers and open a new connection for each request, unless they're told otherwise [[19]](#r19). The large gain of HTTP/2 lies on the long way.

But the translation has a trap. In HTTP/2 the length of a body follows from its frames. In HTTP/1.1 it has to be written down. If an attacker sends a `content-length` of 0 with 40 bytes of content, and the proxy copies the number without checking, the server behind takes the 40 bytes for the beginning of the next request. That's [request smuggling](../http-1-1/README.md#sm-16) again, by a door that HTTP/2 seemed to have closed. James Kettle showed it on large sites in 2021 [[28]](#r28). Two rules follow:

- **The proxy checks before it translates**: the stated length against the frames, no line ends inside fields, none of the fields that belong to HTTP/1.1's connection. The standard calls a message that breaks these rules malformed [[1]](#r1).
- **Or it doesn't translate**, and speaks HTTP/2 to the back end too. Then the fault of the last topic moves inside: the proxy needs several connections, or has to deal out requests.

What does Ana's request look like, byte by byte? What happens in the milliseconds in which six answers share the line? And how did a reset of 13 bytes become an attack?

# Level 3: Under the hood
The same requests, one byte at a time. The programs named here lie next to the page. Three more words for it: a **buffer** is the piece of memory in which bytes wait, the baskets of the scene. The **kernel** is the core of the operating system, which holds TCP's own buffers. An **access log** is the list in which a server writes one line for each request.

<a id="wb-14"></a>
## `WB-14` Request & Response Bytes
<!-- Bytes on the Wire | From the preface to the last DATA frame | Every byte of GET /photos/42 and of its answer -->
Here no catalog is ahead of Ana. On this new connection her `/photos/42` is the first request, so it gets number 1, and her second picture, `/photos/43`, gets 3. This is all that her browser has to send, 16 bytes per row, in hex on the left and as text on the right. A dot is a byte that isn't a sign:

```text
$ python3 bytes.py
1. preface: 24 bytes
  0000  50 52 49 20 2a 20 48 54 54 50 2f 32 2e 30 0d 0a  PRI * HTTP/2.0..
  0010  0d 0a 53 4d 0d 0a 0d 0a                          ..SM....
2. SETTINGS, window of a stream 6 MiB: 15 bytes
  0000  00 00 06 04 00 00 00 00 00 00 04 00 60 00 00     ............`..
3. HEADERS, stream 1: 53 bytes
  0000  00 00 2c 01 05 00 00 00 01 82 87 41 8e f1 e3 c2  ..,........A....
  0010  f5 ce 74 9d 0b 97 c8 e9 ae 82 ff 04 87 62 b9 ce  ..t..........b..
  0020  93 a1 86 85 7a 87 1d 84 9c dd ca c0 bf 60 86 b5  ....z........`..
  0030  05 b2 01 d4 3f                                   ....?
4. HEADERS, stream 3: 23 bytes
  0000  00 00 0e 01 05 00 00 00 03 82 87 c0 04 87 62 b9  ..............b.
  0010  ce 93 a1 86 99 bf be                             .......
5. answer: HEADERS, stream 1: 13 bytes
  0000  00 00 04 01 04 00 00 00 01 88 5c 81 6f           ..........\.o
6. answer: DATA, stream 1: 14 bytes
  0000  00 00 05 00 01 00 00 00 01 61 20 63 61 74        .........a cat
the same request in HTTP/1.1: 94 bytes, here 53 and from the second on 23
```

The nine bytes of the third block, `00 00 2c 01 05 00 00 00 01`:

![The nine bytes of a frame header as five fields: length 00 00 2c is 44, type 01 is HEADERS, flags 05, stream 1](./figures/header.svg)
*Figure 13: Read from left to right, the label says it all: 44 bytes follow, they are header fields, the request is complete, and it belongs to stream 1.*

Then come 44 bytes of packed fields. Cut into pieces:

| Bytes | Meaning | As text |
|---|---|---|
| `82` | line 2 of the book | `:method: GET` |
| `87` | line 7 | `:scheme: https` |
| `41` `8e f1 e3 ... ff` | name from line 1, new value of 14 bytes, write it down | `:authority: www.photos.example` |
| `04` `87 62 b9 ... 85` | name from line 4, value of 7 bytes, don't write it down | `:path: /photos/42` |
| `7a` `87 1d 84 ... bf` | name from line 58, new value, write it down | `user-agent: archive/2` |
| `60` `86 b5 05 ... 3f` | name from line 32, new value, write it down | `cookie: user=ana` |

- **There's no request line any more.** Method, scheme, host and path are ordinary fields whose names begin with a colon, and they stand before all others. The host is called `:authority`. Names are in lower case.
- **The second request needs 14 bytes instead of 44.** `c0`, `bf` and `be` are the lines 64, 63 and 62 of the book: host, browser and cookie, one byte each. Only the path is new.
- **`05` is two flags in one byte**: 4 for "all header fields are here" and 1 for "I won't send anything more on this stream". A GET has no body, so its first frame is its last.
- **In the answer, `88` is a whole status line**: line 8 of the book is `:status: 200`. The rest, `5c 81 6f`, is `content-length: 5`: the name from line 28, and the digit 5 in one byte.

Node.js writes 45 bytes for this request. The one difference stands in front of the cookie's value: two bytes, `1f 11`, instead of the one `60`. [CRIME & Never-Indexed Fields](#hc-21) says why.

<a id="wb-15"></a>
## `WB-15` Frame Types
<!-- Bytes on the Wire |  | What the ten kinds of frames are for, and where each may stand -->
Most of what travels are the first two. The other eight are the clerks' talk among themselves:

| No. | Type | Stream | What it says |
|---:|---|---|---|
| 0 | `DATA` | a request's | content. The only one that uses up a window |
| 1 | `HEADERS` | a request's | opens a stream, or answers on one. At the end it can bring late fields, the **trailers**, which [gRPC](../../../apis-backend/request-response-styles/grpc/README.md#wi-17) uses for its status |
| 2 | `PRIORITY` | a request's | the old tree of priorities. Given up, still allowed |
| 3 | `RST_STREAM` | a request's | this stream is over, with a code |
| 4 | `SETTINGS` | 0 | my limits, or "got yours" |
| 5 | `PUSH_PROMISE` | a request's | here comes an answer that you didn't ask for |
| 6 | `PING` | 0 | send these 8 bytes back. Measures the way and finds dead lines |
| 7 | `GOAWAY` | 0 | I'm leaving. The highest stream that I may have worked on, and a code |
| 8 | `WINDOW_UPDATE` | both | room for so many bytes more, on this stream or (0) on the connection |
| 9 | `CONTINUATION` | a request's | the rest of header fields that didn't fit in one frame |

Two rules hide in this table. An unknown type is skipped, but a known one in the wrong place ends the connection [[1]](#r1). And number 9 is the only one that locks the line: until the last of these frames has come, nothing else may stand between them. An attack was built on that, too ([CONTINUATION Flood](#rc-31)).

<a id="wb-16"></a>
## `WB-16` Stream States
<!-- Bytes on the Wire |  | When a stream counts as open, and the step at which it stops counting -->
Edith's board counts open orders. So it matters exactly when an order is open:

```mermaid
stateDiagram-v2
    direction LR
    [*] --> open: HEADERS
    open --> half_closed: END_STREAM from one side
    half_closed --> closed: END_STREAM from the other
    open --> closed: RST_STREAM
    half_closed --> closed: RST_STREAM
```
*Figure 14: A GET opens a stream and closes the browser's half with the same frame. A reset leads from every state straight to closed.*

- **Open and half closed count** toward the limit of the other side. Closed doesn't [[1]](#r1).
- **Each side has its own view.** For a moment after a reset, the sender holds the stream for closed and the receiver doesn't know it yet. Frames that cross on the way have to be read in part all the same: header fields go through the codebook, and content counts for the window of the connection. Whoever skips that has Edith's problem, or loses window bytes for good.
- **None of these states says anything about work.** "Closed" is a fact about the line. What a program behind it is doing isn't in the picture. Two attacks of the last years live in that gap, [Rapid Reset](#rc-30) and [MadeYouReset](#rc-32).

<a id="wb-17"></a>
## `WB-17` Multiplexing
<!-- Bytes on the Wire | | The six answers of the telegraph office on a line of 100 Mbit/s, frame by frame -->
Here is the morning with the catalog again, with real frames. The catalog has 100 full frames, 1.6 MB. Ana's answer has 5 bytes, "a cat". Carl, Dora, Emil and Fay get 2 full frames each. On a line of 100 Mbit/s a full frame takes 16,393 × 8 / 100,000,000 s = 1.31 ms (**calc**), so a second of the scene is 1.3 ms here. The windows are open wide enough.

![Slow motion: the server's queue on the left, a line in the middle, six baskets on the right. Frames go over the line one by one with their numbers. Ana's basket is complete after 1.3 ms, those of the four others after 9 to 13 ms](./figures/mix.svg)
*Figure 15: The comic of the baskets with real times. The server takes one frame from each waiting answer, then starts again. Computed by mix.py.*

| Time | On the line | What happens |
|---:|---|---|
| 0 ms | nothing yet | six answers wait at the server: 1, 3, 5, 7, 9, 11 |
| 1.31 ms | the first piece of 1, then all of 3 | Ana's 14 bytes with their label pass in a thousandth of a millisecond. She has everything |
| 6.56 ms | 5, 7, 9, 11, one frame each | four baskets are half full |
| 7.87 ms | 1 again | the second round begins |
| 13.12 ms | 5, 7, 9, 11, their last frames | `END_STREAM` four times, the baskets are complete at 9.18, 10.49, 11.80 and 13.12 ms |
| 141.6 ms | only 1 since then | the catalog is complete |

```text
$ python3 mix.py
...
complete after   in turn    one after the other
Ana                1.3 ms           131.1 ms
Carl               9.2 ms           133.8 ms
Dora              10.5 ms           136.4 ms
Emil              11.8 ms           139.0 ms
Fay               13.1 ms           141.6 ms
Ben              141.6 ms           131.1 ms
```

Ana waits 1.3 ms instead of 131.1. Ben waits 141.6 instead of 131.1, because 8 full frames of others and Ana's small one went before the last of his. The line carries the same number of bytes in both cases.

Does a real program show it? Here Node.js asks itself for a catalog of 8 MB and, right behind it, for 40 answers of 5 bytes, first over one connection of HTTP/1.1, then over one of HTTP/2. The numbers are the middle one of 7 runs, with the lowest and highest in brackets, on an Apple M1 Max without a network between:

```text
$ python3 line.py small
HTTP/1.1, one connection: small answer after 8.9 ms (8.4 to 29.6), catalog after 6.1 ms (4.3 to 24.0)
HTTP/2, one connection: small answer after 3.5 ms (2.6 to 7.0), catalog after 9.3 ms (6.3 to 29.7)
```

The small answers come in less than half the time, although the catalog hasn't arrived yet. The catalog itself takes longer. Labels, windows and sorting cost computing time, and without a network there's nothing else to wait for.

<a id="hc-18"></a>
## `HC-18` Static & Dynamic Tables
<!-- The Codebook (HPACK) | How 94 bytes become 14 | Which phrases are printed, which are learned, and how a number changes -->
Codebooks were an ordinary thing in the age of the telegraph, because each word cost money. This one belonged to the American State Department:

![An open book, page 187. Three columns: a code word, a number from 00 to 99, and a phrase such as With authority or You are not authorized](./figures/codebook.jpg)
*Figure 16: Page 187 of a code book of 1899. Number 42 on it means "With authority". Both ends need the same edition, or the message says something else. Photo: ArnoldReinhold, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:State_Department_code_book_1899,_code_page_187.agr.jpg). Scaled down.*

HPACK has two parts in one row of numbers:

![A table with numbers. 1 to 61 are fixed, such as 2 for GET and 8 for status 200. From 62 on come learned lines: 62 the cookie, 63 the browser, 64 the host. An arrow shows that a new line enters at 62 and pushes the others back](./figures/table.svg)
*Figure 17: New lines enter at 62, right behind the printed ones. All learned lines move back by one, and what no longer fits falls out at the end.*

- **The static table** has 61 lines, chosen when the standard was written: 14 with name and value that were common, the others with a name only [[2]](#r2).
- **The dynamic table** belongs to one direction of one connection. It starts empty and has room for 4,096 bytes, where each line counts with its name, its value and 32 bytes on top. Ana's three lines need 60 + 51 + 46 = 157 bytes: `:authority` 10 + 18 + 32, `user-agent` 10 + 9 + 32, `cookie` 6 + 8 + 32.
- **A number means nothing without its moment.** The host is line 62 when it's new, and 64 two lines later. That's why it's a book with a history, and not a dictionary.

For the 40 pictures of the page this makes 40 × 94 = 3,760 bytes in HTTP/1.1 and about 40 × 23 = 920 here (**calc**, frame labels included). Real browsers send hundreds of bytes per request, and [Headers](../../../apis-backend/http-messages/headers/README.md#lc-14) measures those.

**The price is memory and order.** A server with 100,000 connections holds up to 2 × 4,096 bytes of table for each, 819 MB in all, if all tables are full (**calc**). And because each block changes the book, blocks have to be read in exactly the order in which they were written. TCP guarantees that. HTTP/3 can't rely on it, and needed a new codebook called QPACK.

<a id="hc-19"></a>
## `HC-19` Huffman & Integer Coding
<!-- The Codebook (HPACK) |  | How /photos/42 fits in 7 bytes, by hand -->
A new phrase has to be sent in full once. Even that is shortened: frequent letters get short codes, rare ones long codes, as in Morse, where E is a single dot. This is a **Huffman code**. HPACK's is fixed: 5 bits for the ten most common letters and digits, up to 30 for control signs that hardly ever occur [[2]](#r2).

```text
$ python3 bytes.py path
/=011000  p=101011  h=100111  o=00111  t=01001  o=00111  s=01000  /=011000  4=011010  2=00010
55 bits, filled up with 1 one: 62 b9 ce 93 a1 86 85
```

10 letters need 55 bits instead of 80. The rest of the last byte is filled with ones. A reader can't mistake that for a letter, because no code consists of seven ones or fewer.

You don't need the table of 257 codes to write a decoder. The codes are **canonical**: sorted by length and then by letter, each is the one before it plus one, with a 0 appended for every bit by which the length grows. After `01001`, the last code of 5 bits, comes `010100`. So 257 lengths are enough, and [step 3](#by-35) rebuilds the whole code from a string of 257 letters.

**Numbers** share their first byte with a few flag bits. In `82` the first bit says "a line from the book" and the other seven hold the 2. If a number doesn't fit, all its bits are set to one, and the rest follows in bytes of 7 bits, with the highest bit for "more to come". The standard's example is 1,337 with 5 bits: 31 in the first byte, then 1,306 = 26 + 10 × 128, so `1f 9a 0a`. A reader needs a limit there: a number that goes on forever is one of the oldest tricks against a decoder.

<a id="hc-20"></a>
## `HC-20` Compression State Errors
<!-- The Codebook (HPACK) |  | How one skipped block makes every later request say something else -->
Edith threw away a canceled telegram, and her book missed a phrase. In a server it's the same mistake: a stream has been reset, its `HEADERS` frame is still on the way, and the program drops it because nobody needs it any more.

```text
$ python3 step3.py lost
telegram 1: 23 bytes  82 87 41 8d 35 33 2f 5c e7 49 d0 b9 7c 8e 9a e8 2f 04 84 62 83 cc 7f
    :method: GET
    :scheme: https
    :authority: img.photos.example
    :path: /logo
telegram 2: 27 bytes  82 87 41 8e f1 e3 c2 f5 ce 74 9d 0b 97 c8 e9 ae 82 ff 04 87 62 b9 ce 93 a1 86 85
    Ana takes it back. Edith throws it away unread, with the new phrase in it
telegram 3: 12 bytes  82 87 be 04 87 62 b9 ce 93 a1 86 99
    :method: GET
    :scheme: https
    :authority: img.photos.example
    :path: /photos/43
Bruno's book: 62 = www.photos.example  63 = img.photos.example
Edith's book: 62 = img.photos.example
```

Read telegram 3 as Edith does. `be` is line 62. Bruno means the host www.photos.example, the main building. In Edith's book 62 is still img.photos.example, the side building. So a request for www arrives as one for **img**, in perfect form. There's no wrong checksum and no number without a line.

Often it shows. The shift hits all older lines, and then a cookie may stand where the host belongs, or a number is higher than the book. A server refuses that. Behind a proxy, where strangers share a connection, the other case is the dangerous one: a line that fits and belongs to somebody else.

The rules that follow from it [[1]](#r1):

- **Unpack every block, also for streams that are closed, refused or canceled.** The refusal of [step 5](#by-37) comes after unpacking for this reason. It means that even a refused request costs the server work.
- **If a block can't be read, end the whole connection** with `COMPRESSION_ERROR`. Going on isn't possible, because nobody knows any more what the numbers mean.
- **One connection's error is everybody's error.** Behind a proxy the streams may belong to different customers. They all lose their requests.

<a id="hc-21"></a>
## `HC-21` CRIME & Never-Indexed Fields
<!-- The Codebook (HPACK) |  | How the length of a message gave away a secret -->
The forerunner SPDY packed its header fields with an ordinary compressor, the kind that's used for files. In 2012 that turned out to be a hole, and the attack was called CRIME.

An ordinary compressor replaces repeated **parts** of a text. An attacker who can make the victim's browser send requests, say from a prepared web page, puts a guess into the path: `cookie=a`. If the real cookie begins with an a, the repetition is longer and the packed request is a byte shorter. Encryption hides the content, but not the length. So the secret can be guessed letter by letter: about 16 tries for each hex digit, instead of 16 to the power of the length for all at once.

HPACK was built against it. It knows only **whole** values: a line fits completely or not at all. An attacker has to guess the entire cookie at once [[2]](#r2). For a random one of 32 hex digits that's hopeless. For a short one it isn't, and so there's a third way to send a field, "never write this down, and nobody after you either".

Node.js uses it for the cookie of our example:

```text
$ python3 line.py bytes
SETTINGS, flags 0, stream 0, 0 bytes:
HEADERS, flags 5, stream 1, 45 bytes: 82 87 41 8e f1 e3 c2 f5 ce 74 9d 0b 97 c8 e9 ae 82 ff 04 87 62 b9 ce 93 a1 86 85 7a 87 1d 84 9c dd ca c0 bf 1f 11 86 b5 05 b2 01 d4 3f
HEADERS, flags 5, stream 3, 22 bytes: 82 87 bf 04 87 62 b9 ce 93 a1 86 99 be 1f 11 86 b5 05 b2 01 d4 3f
```

In the first request Ana's cookie isn't `60` ("write it down") but `1f 11`: name from line 32, never index. The library behind it, nghttp2, does this for each `authorization` field and for cookies below 20 bytes, "the same criteria used in Firefox codebase" as its source says [[24]](#r24). Its second request is 8 bytes longer for that reason, 22 instead of 14.

<a id="fl-22"></a>
## `FL-22` Window & Round Trip
<!-- Windows | What the default costs | Why a wide line carries 190 KB a second, measured -->
Edith may send six baskets full and then has to wait until Bruno says "there's room again". If his word takes long, the wire stands empty meanwhile. The rule is short:

**A connection can't be faster than its window divided by the round trip.** 65,535 bytes / 0.2 s = 327,675 bytes a second, on any line (**calc**). A line of 1 Gbit/s carries 125,000,000.

![A graph with logarithmic axes. The line shows window divided by round trip. The measured points lie on a parallel below it, at about 0.55 of it, for windows from 64 KiB to 1 MiB](./figures/window.svg)
*Figure 18: Twice the window brings twice the speed. The measured points lie clearly below the line, because the receiver doesn't report every byte at once. Measured by line.mjs with Node.js 26.14 on an Apple M1 Max.*

The program sends the 40 files of the page through a line that holds every byte for 100 ms in each direction, with Node's own HTTP/2 on both sides. The line loses nothing and has no slow start, so only the windows count:

```text
$ python3 line.py window
window of the line    40 files in    bytes a second    by the formula
            65,535         6.16 s           189,861           327,675
   room announced, trip by trip: 36285 35081 46838 35081 35081 46838 35081 35081 ...
           131,072         3.28 s           357,002           655,360
           262,144         1.64 s           713,143         1,310,720
           524,288         0.83 s         1,404,626         2,621,440
         1,048,576         0.42 s         2,806,340         5,242,880
        15,728,640         0.21 s         5,642,717        78,643,200
```

- **Why only about 0.55 of the formula?** The second line shows it: the client doesn't give back 65,535 bytes per round trip, but 35,000 to 47,000. The library reports read bytes only when at least **half the window** is used up [[25]](#r25). What arrives after a report waits for the next one, a round trip later. So the real speed lies between half the window and the whole one per round trip.
- **The last row leaves the pattern**, because the page is too small for it: with 15 MiB everything fits into one round trip, and a larger window has nothing left to speed up.
- **The default of Node's client is this first row**, unless `connectionWindowSize` is set (since 26.11) or `setLocalWindowSize` is called [[22]](#r22). Inside a data center nobody notices: at 0.5 ms the formula gives 131 MB a second. The same program on another continent crawls.

**How large, then?** As much as fits on the way: speed × round trip. For 100 Mbit/s and 200 ms that's 2.5 MB, and twice that for a receiver that reports late. Chrome opens 15 MiB for the connection and 6 MiB for a stream [[17]](#r17). Even that is a limit: a single download at 200 ms gets at most 6 MiB / 0.2 s = 31.5 MB a second, a quarter of a line of 1 Gbit/s.

**Why not simply 2 GB?** The window is a promise to hold that much, for every connection. 10,000 clients that each may send 1 MiB can fill 10.5 GB (**calc**). So servers keep the window for uploads small, or let it grow with the measured line, as [gRPC](../../../apis-backend/request-response-styles/grpc/README.md#se-22) does.

<a id="fl-23"></a>
## `FL-23` Stalled Connections
<!-- Windows |  | How one answer that nobody reads can stop all the others -->
Ben orders the catalog and goes to lunch. Then Ana asks for her three words. Does she get them? It depends on when Bruno says "there's room again" for the wire:

| Room for the whole line is given back | Ben's pieces | Ana |
|---|---|---|
| when a piece has **arrived** | 65,535 bytes, then his own window is shut | gets her answer at once |
| when somebody has **read** it | 65,535 bytes, then both windows are shut | waits until Ben is back from lunch |

[Step 4](#by-36) plays both. In the second case the window of the stream and that of the line start with the same 65,535 bytes. So a single answer that nobody reads can use up both. If the program is waiting for Ana's answer before it goes on to read Ben's, it waits forever. Nothing is broken, no error comes, and `PING` is answered promptly.

- **Give the line back on arrival**, or make its window larger than what all unread streams together may hold. Then the memory is limited by the windows of the streams alone: 100 streams × 65,535 bytes are 6.6 MB per connection (**calc**).
- **A canceled stream has to give back its bytes too.** If a receiver throws away `DATA` for a stream that it has just reset, and forgets to count it, the window of the line shrinks a little each time. After hours the connection stands still. It's the same rule as for the codebook: thrown away isn't the same as never arrived.
- **Look for it** by sending a second, small request on the same connection and one on a new one. If only the new one is answered, it's the window.

<a id="so-24"></a>
## `SO-24` Sending Order
<!-- The Order of the Pieces | Who goes first | Why taking turns makes 40 equal files later on average -->
Taking turns saved Ana, and also the four short answers, from waiting behind Ben. Among answers of the same length it does nothing good: each of them gets its last piece late. That's easy to miss, so here's the page with its 40 equal files, after each round trip:

![A graph with two stepped lines over time. One after the other: 1, 5, 13, 29 and 40 files complete at 1,000 to 1,800 ms. In turn: none until 1,400, 16 at 1,600, 40 at 1,800](./figures/order.svg)
*Figure 19: Both ways end at 1.8 s. But sent one after the other, 13 files are complete before the first one is in the other way. Computed by page.py.*

```text
$ python3 page.py
...

ms      bytes of the files   whole files, one after the other   whole files, in turn
 1000              57,920                    1                          0
 1200             173,760                    5                          0
 1400             405,440                   13                          0
 1600             868,800                   29                         16
 1800           1,171,520                   40                         40
a file is there on average after 1,560 ms, one after the other
a file is there on average after 1,720 ms, in turn
```

By hand for the first row: 57,920 bytes are one whole file of 29,288 bytes with its labels, and most of the second. In turn, the same bytes are the first halves of three and a half files, and nobody can use half a program.

So the rule isn't "mix as much as possible":

- **Short before long.** That's what helped Ana.
- **Equals one after the other**, if a half is useless. The page about [priorities](#us-11) calls it the default.
- **In turn, if halves are useful**, or if the server doesn't know the lengths.

"One after the other" loses if the first answer comes slowly, from a program that is still computing. A good server then sends pieces of others meanwhile. It fills gaps and doesn't wait for them, or the old wire is back.

<a id="so-25"></a>
## `SO-25` Send Buffers
<!-- The Order of the Pieces |  | Why an urgent file waits behind bytes that the server has already given away -->
Edith has sorted the pieces perfectly. But between her desk and the wire stands a chute, and it holds about 250 full pieces. An urgent one goes in at the top, behind all others.

The chute is the send buffer of the kernel. A server writes into it as fast as it can, and on a computer with enough memory Linux lets it grow to 4 MB for each connection, unless told otherwise [[31]](#r31). At 20 Mbit/s, 4 MB are 1.6 s of sending (**calc**: 4,000,000 × 8 / 20,000,000). An answer with `u=0` that comes now can overtake everything that the server still holds, and nothing that it has handed over.

![The server's own queue, in which a piece with u=0 stands at the front. Then the send buffer of the kernel, full of earlier pieces. Then the line](./figures/chute.svg)
*Figure 20: Sorting works only at the desk. In the chute the order is fixed.*


The cure is to hand over late. Linux has a setting for it, `tcp_notsent_lowat`: call the program only when fewer than so many unsent bytes are left. Cloudflare's advice of 2018 was 16,384 bytes, together with a TCP that doesn't fill the queues on the way, BBR [[26]](#r26). At 20 Mbit/s that's 6.6 ms instead of 1.6 s.

**It has a price**: the program has to be there in time with the next piece, or the line has a gap. It's called more often and hands over less each time. For a server that sends one large file per connection it only costs.

<a id="lc-26"></a>
## `LC-26` GOAWAY & Retries
<!-- Life of a Connection | Leaving and sharing | A deploy in which no request gets lost -->
A server has to be replaced, and 5,000 clients have a connection to it, each with requests on the way. If it simply hangs up, nobody knows which of them were done. The office has to close in two steps:

```mermaid
sequenceDiagram
    autonumber
    participant C as Client
    participant S as Server
    C->>S: HEADERS, stream 1001
    S->>C: GOAWAY, last stream<br/>2,147,483,647
    Note over C: sends nothing new here
    C->>S: HEADERS, stream 1003<br/>(was already on the way)
    Note over S: waits at least<br/>one round trip
    S->>C: GOAWAY, last stream 1003
    S->>C: answers for 1001 and 1003
    Note over S: closes when<br/>nothing is open
```
*Figure 21: The first goodbye names the highest possible number, so it refuses nothing. The second one draws the line.*

**With one step only**, stream 1003 would cross the goodbye on its way. The client may repeat it, that's the promise of a higher number. But a client that's a proxy may have passed the request on while it was still reading its body, and can't send it again. The two steps are the standard's advice [[1]](#r1).

- **An attacker doesn't leave politely.** Against abuse the soft goodbye is wrong, because it leaves a round trip and more in which new streams are accepted. Google advises to close at once there [[6]](#r6).
- **Streams that never end** (a chat, a live score) hold the old server forever. It needs a second time limit after which it cuts them.
- **5,000 clients that come back in the same second** are a crowd of their own: 5,000 TLS handshakes. Spread the goodbyes over a minute.

<a id="lc-27"></a>
## `LC-27` Idle Connections & PING
<!-- Life of a Connection |  | How a connection dies without a word, and who notices first -->
Bruno and Edith haven't talked for ten minutes. Meanwhile somebody has cut the wire. Neither of them knows. Bruno sends the next order, then nine more, and waits.

It's the fault that operators of long connections meet most often. A [router that translates addresses](../../ip-addressing/private-addresses-nat/README.md), a firewall or a balancer remembers each connection, and forgets those on which nothing happens for a while. Amazon's address translator does it after 350 s [[36]](#r36). It tells nobody. With HTTP/1.1 one request then hangs. With HTTP/2 all of them hang, because all share the one connection. TCP repeats the bytes and gives up on Linux only [after about 15 minutes](../../tcp/retransmission/README.md).

`PING` finds it out. The other side has to send its 8 bytes back at once, and the standard names this use, to see whether an idle connection still works [[1]](#r1).

- **Ask after a quiet while**, one that's shorter than the shortest memory on the way, and don't wait long for the answer. Go's client asks only if `ReadIdleTimeout` is set, and then waits 15 s [[20]](#r20). If no answer comes, close the connection and open a new one.
- **Then repeat only what may be repeated.** This death came without a word, so it's the last row of the [table above](#co-09).
- **Let the client leave first.** Its limit for quiet connections should be shorter than that of the server and of everything in between. Otherwise a request meets a goodbye on its way.
- **Don't ask too often.** Some servers answer too many pings with `GOAWAY`. [gRPC](../../../apis-backend/request-response-styles/grpc/README.md#se-23) has numbers for that. On a phone a ping can also wake the radio, which then stays awake for a while and costs battery [[38]](#r38).

<a id="lc-28"></a>
## `LC-28` Connection Coalescing
<!-- Life of a Connection |  | When www and img share a connection, and what status 421 says -->
Ana's page takes its pictures from img.photos.example. Does that need a second connection? If both names lead to the same address, and the certificate of the first connection also covers the second name, the browser may use the one that it has [[1]](#r1). That saves 2 round trips, 400 ms, and a codebook that starts empty. It's called **coalescing**.

It goes wrong when the names share an address and a certificate, but not a server: a balancer has looked at the name in the TLS handshake and passed the connection to the machines of www. A request for img now arrives there. They don't know it, and 404 would be a wrong answer, because the file exists. For this there's status **421**, "misdirected request": ask again, on a connection of its own.

If pages fail only sometimes, and only in browsers, compare the certificates: a wildcard such as `*.photos.example` on several groups of servers behind one address is the usual setup of this fault.

<a id="at-29"></a>
## `AT-29` Stream Limits & Running Work
<!-- Attacks | What the limit doesn't count | Which counter stops which attack, and what a cure costs honest users -->
The board says 100 open streams. How many requests a second is that? An honest client has to wait for its answers, so it gets at most 100 through per round trip: 500 a second at 200 ms (**calc**). Someone who cancels doesn't wait for anything. Then only the width of the line counts, and what the server does for each order goes on unseen.

So the question for each server is what exactly it counts:

| Counter | Silas opens and cancels | Silas makes the server cancel | Who suffers without being guilty |
|---|---|---|---|
| open streams | not seen | not seen | nobody |
| resets by the client, per second | ends him after a while | not seen | people who type fast into a search box that cancels the last search |
| resets by both sides | ends him after a while | ends him after a while | the same, and clients with a small error that's repeated |
| **open streams and work that still runs, together** | at most 100 at a time | at most 100 at a time | clients that cancel a slow request and ask again at once |

The last row limits the running work of one connection, whichever side closed the streams. It comes on top of the stream limit, not instead of it: an answer that's ready and waits for a window has no job any more, but it fills memory. Go does it since October 2023: it counts running handlers. Orders beyond that wait in a queue, and if the queue gets too long, the connection ends [[21]](#r21). The other counters are still needed, because a refused order costs too: its header block has to be unpacked, or the books differ. And counting work helps only if canceled work **ends**. A program should pass the cancellation on, to the database and to the servers behind it.

**Every row counts per connection.** An attacker with 1,000 connections may still have 1,000 × 100 = 100,000 jobs at work. So a server also needs a limit of connections per address, and one for all running work, beyond which it refuses at once. And against 20,000 machines the wide lines in front of the server have to help, which is [a subject of its own](../../proxies-cdns/content-delivery-networks/README.md).

**Two things it doesn't count.** One is memory: header fields and finished answers that wait for a window. Attacks of 2026 [aim at exactly that](#rc-32). The other is frames that demand an answer. Floods of `PING` and of `SETTINGS` were reported in many servers in 2019, because the replies piled up in a queue [[37]](#r37). So a server also limits how many replies may wait.

**A limit per second has holes of its own.** Node.js allows 1,000 resets at once and then 33 a second [[22]](#r22). Here is its server under 5,000 orders that are taken back at once, each with 1 s of work that nobody stops:

```text
$ python3 line.py flood
limit of resets switched off: 5000 orders reached the program, 5000 at work at once, end: none
as delivered: 1819 orders reached the program, 1819 at work at once, end: GOAWAY with code 2
```

Not 1,000 but 1,819 reach the program. The server reads up to 65,536 bytes in one go. Preface and settings take 33 of them, an order and its reset 36: (65,536 − 33) / 36 = 1,819 whole orders. The limit is noticed after the first 1,000, but everything that lies in the same buffer is still handled. A limit of this kind says when the attacker is thrown out, not how much gets in before.

<a id="rc-30"></a>
## `RC-30` Rapid Reset, 2023
<!-- Real Cases | Three attacks and a farewell | How 13 bytes of "never mind" made the largest attack of its time -->
**What people saw.** On 25 August 2023 Cloudflare began to notice unusually large floods of requests. At their peak there were 201 million a second, nearly three times its record until then [[8]](#r8). Google counted 398 million a second, more than eight times its record of 46 million from the year before. In two minutes that made more requests than all article views that Wikipedia reports for September 2023 [[7]](#r7). Amazon saw 155 million a second on 28 and 29 August [[9]](#r9). In Cloudflare's most affected data centers visitors got the error 502. About 1 % of requests were hit in the first wave, and around 12 % for a few seconds on 29 August [[8]](#r8). Google reports no outage [[6]](#r6). On 10 October Google and Cloudflare published their reports, and the weakness has the number CVE-2023-44487.

**What happened inside.** Silas, at full speed. A client opens a stream and resets it in the same breath. The stream is closed, so it doesn't count toward the limit, and the next one follows. Cloudflare tried it with a test server that allowed 100 streams: a single packet of its recording holds 525 requests, and the server never complained about too many streams [[8]](#r8).

![Slow motion of one attacking machine: an order opens a stream, a reset closes it, the counter of open streams stays at 0 or 1, and the number of running jobs climbs to 10,050 within a second](./figures/reset.svg)
*Figure 22: The limit looks at the left number, the server suffers from the right one. Computed for one average machine of the attack on Cloudflare, if each order meant 1 s of work.*

| Time | On the line | Open streams | Jobs at work |
|---:|---|---:|---:|
| 0 ms | `HEADERS` for stream 1 | 1 | 1 |
| 0.05 ms | `RST_STREAM` for stream 1 | 0 | 1 |
| 0.1 ms | `HEADERS` for stream 3 | 1 | 2 |
| 0.15 ms | `RST_STREAM` for stream 3 | 0 | 2 |
| 10 ms | the 100th order is taken back | 0 | 100 |
| 1,000 ms | the 10,050th | 0 | 10,050 |

**The arithmetic.** 201 million a second came from about 20,000 machines, so 10,050 a second from each (**calc**). With the 36 bytes of [step 5](#by-37) for order and reset that's 10,050 × 36 × 8 = 2.9 Mbit/s, before encryption and packet headers. An ordinary home connection is enough. And because no answers are sent, the attacker's download stays free, too.

**The cause** was no programming error in the usual sense. The servers did what the standard says: a reset closes a stream at once, and closed streams don't count. What the limit didn't cover is that the work behind it can live longer. At Cloudflare most of the malicious requests were canceled before they reached the customers' servers. What broke was the passage between two of its own programs, the one that ends the encryption and the one behind it [[8]](#r8).

**What was changed.** Google and Cloudflare watch each connection and close it when it looks like abuse. Google's example is more than 100 requests with more than half of them canceled [[6]](#r6). Cloudflare's first try, a lower stream limit, hit [honest browsers](#co-07). In the weeks after, attackers varied the trick: they waited a little before they canceled, or left out the cancellation and simply opened more streams than allowed. So a counter for resets alone wasn't enough. [gRPC](../../../apis-backend/request-response-styles/grpc/README.md#rc-26) tells what happened to servers written in Go.

In the telegraph office: 20,000 people like Silas, each with 10,050 orders a second instead of one, and a board that shows zero.

<a id="rc-31"></a>
## `RC-31` CONTINUATION Flood, 2024
<!-- Real Cases |  | How a header without an end filled servers' memory, and no log showed it -->
**What people saw.** On 3 April 2024 the researcher Bartek Nowotarski published a weakness in many HTTP/2 servers at once, among them Apache, Envoy, Node.js and the one built into Go [[10]](#r10). Depending on the program, a single machine, in some cases a single connection, could make a server slow or bring it down. The requests of such an attack don't appear in the access log.

**What happened inside.** Header fields that don't fit in one frame go on in `CONTINUATION` frames, and only the last of them carries the flag "that's all". An attacker never sends the flag:

![A HEADERS frame without its end flag, followed by a long row of CONTINUATION frames. The server's memory grows with each one, and the log stays empty](./figures/continuation.svg)
*Figure 23: A request that isn't complete isn't a request yet. So it appears in no log and counts toward no limit for requests.*

Some servers kept everything until the memory was full. Others had a size limit, but unpacked all further frames to keep the codebook right, which costs computing time. Some had the limit and no clock, so that thousands of connections could each hold their half-finished header forever. In a few, a handful of frames led to a crash [[11]](#r11).

**The cause** was a missing limit that everybody knew from HTTP/1.1, where the size and the time of a request's head have been limited for long. The author checked dozens of HTTP/2 programs and found these protections missing, or built wrongly, even in well-known ones [[11]](#r11).

**What was changed.** Most projects got a number and a repair of their own. nghttp2, which Node.js uses, now accepts at most 8 of these frames in a row [[23]](#r23). [Step 5](#by-37) limits both the bytes and the number of frames, because empty ones cost no bytes, and hangs up. That's allowed, because after it nobody needs the codebook any more. What it still lacks is a clock for a header that never ends, and a limit for the number of fields.

In the telegraph office: a telegram that never says STOP. Edith writes and writes, and her daybook has no entry, because an order is entered only when it's complete.

<a id="rc-32"></a>
## `RC-32` MadeYouReset, 2025
<!-- Real Cases |  | How a counter for the client's resets was walked around -->
**What people saw.** On 13 August 2025 Gal Bar Nahum, with Anat Bremler-Barr and Yaniv Harel of Tel Aviv University, published a successor to Rapid Reset, CVE-2025-8671 [[12]](#r12). It got past the usual repair of 2023. This time it was found in research.

**What happened inside.** The common repair had been to count the client's `RST_STREAM` frames. So the new trick sends none. It makes the **server** send them. After an ordinary request the client sends a small mistake on the same stream, for example a `WINDOW_UPDATE` that opens the window by 0. The standard says: a mistake like that ends the stream. So the server resets it itself, and nobody counts that:

![Two rows of frames. Above, Rapid Reset: request, then the client's reset, counted. Below, MadeYouReset: request, then a window update of 0, and the reset comes from the server, not counted. In both rows a job goes on](./figures/made.svg)
*Figure 24: The counter stood at the wrong door. In both rows the stream is closed and the job goes on.*

The authors list six such mistakes, three with malformed frames and three with correct frames at the wrong time [[13]](#r13).

**The cause** is the same as in 2023: "closed" was taken for "finished". The coordination center CERT/CC says it in these words, that streams reset by the server are considered closed although the work behind them goes on [[14]](#r14). The first repair had treated one way to close a stream, not the difference between stream and work.

**What was changed.** Many vendors published repairs of their own, CERT/CC keeps the list. What follows for your own server is the last row of [the table of counters](#at-29): count running work. [Exercise 4](#by-39) plays this attack against both counters.

**What came after.** In 2026 the target was memory. In both the client keeps its window shut, so the server can't finish its answers and holds on to everything that belongs to them:

- **HTTP/2 Bomb**, 2 June 2026. One nearly empty line in the codebook, then thousands of references to it. Each is one byte on the line and a whole entry in the server's memory, about 70 bytes in NGINX and up to 4,000 in Apache and Envoy. Limits for the unpacked **size** saw nothing, because there was hardly any content. In the finders' demonstration one client filled 32 GB of Apache's memory in about 18 s [[34]](#r34). The cure is a limit for the **number** of fields, and NGINX has had `max_headers` for it since 1.29.8.
- **Stalled answers**, July 2026. The client asks for many large files and never opens the window. Some servers compute all the answers and keep them in memory [[35]](#r35). The cure: produce an answer only as fast as the window lets it go, and end streams that stand still for too long.

In the telegraph office: Silas no longer takes his orders back. He scribbles something unreadable below them, Edith crosses them out herself, and the clerk is already in the cellar.

<a id="rc-33"></a>
## `RC-33` Server Push, 2015 to 2022
<!-- Real Cases |  | A good idea that needed knowledge which the server doesn't have -->
**What people saw.** HTTP/2 came in 2015 with a promise: the server can send files before the browser asks. Who requests the page will need its layout file too, so why wait a round trip? In August 2022 Chrome announced the end: from version 106 on it's off [[15]](#r15).

**What happened inside.** The server sends a `PUSH_PROMISE` frame, "I'm about to send you the answer to this request that you haven't made", and then the file on a stream with an even number. On the page of our archive that would save 200 ms for the first file. But the server doesn't know what the browser already has. On a second visit the file lies in its cache:

```mermaid
sequenceDiagram
    participant B as Browser
    participant S as Server
    Note over B: layout file is<br/>in the cache
    B->>S: GET page, stream 1
    S->>B: PUSH_PROMISE:<br/>layout file, stream 2
    S->>B: layout file, first bytes
    B->>S: RST_STREAM 2,<br/>I have it
    S->>B: layout file, more bytes<br/>(already on the way)
    S->>B: the page
```
*Figure 25: The "no, thanks" needs half a round trip. Until it arrives, the server sends what nobody needs.*

By the time the browser says "no, thanks", the bytes are on the way, and they took the line from something else.

**The numbers** come from Google's proposal of November 2020 [[16]](#r16). Of all HTTP/2 connections of Chrome, 99.95 % never got a pushed answer. Of the pushed ones less than 40 % were used, down from 63.51 % two years earlier. The rest was invalid, matched no request, or lay in the cache already. Studies found no clear gain, and in many cases a loss [[15]](#r15).

**What was changed.** Chrome says `ENABLE_PUSH = 0` in its first frame [[17]](#r17), and NGINX has declared its switches for push obsolete [[18]](#r18). Firefox removed push with version 132, because it caused trouble with some sites and no other large browser had it any more [[39]](#r39). What took its place asks instead of sending: status **103**, "early hints", names the files that will be needed while the server is still working on the page. The browser decides whether it fetches them.

In the telegraph office: Edith sends every customer the brochure along with the order. Most of them have it at home, and the wire is busy.

# Build your own
Five steps to a server that speaks real HTTP/2, and then exercises. You need Python 3.9 or later. Save all files in one folder, because each step uses the ones before it. The first four steps are the parts, and the fifth puts them together. At the end the client that's built into [Node.js](https://nodejs.org) talks to it. That one check needs Node.js 22 or later, everything else runs without it.

<a id="by-34"></a>
## `BY-34` Frames & Baskets
<!-- Build Your Own | Python, step by step | Nine bytes in front of a piece, and six answers on one wire -->
A frame is a label of 9 bytes and its content. The network doesn't respect frames: it delivers bytes in pieces of any size. So the reader collects until a whole one is there. This is `step1.py`:

```python
# Step 1: nine bytes in front of each piece. Run: python3 step1.py
import struct

DATA, HEADERS, RST_STREAM, SETTINGS, PING, GOAWAY, WINDOW_UPDATE, CONTINUATION = 0, 1, 3, 4, 6, 7, 8, 9
END_STREAM, END_HEADERS, ACK = 1, 4, 1


def frame(kind, flags, stream, payload=b""):
    return struct.pack(">I", len(payload))[1:] + struct.pack(">BBI", kind, flags, stream) + payload


def cut(buffer):
    """Takes all complete frames off the front of a bytearray and leaves the rest."""
    while len(buffer) >= 9:
        size = int.from_bytes(buffer[:3], "big")
        if len(buffer) < 9 + size:
            return
        kind, flags, stream = struct.unpack(">BBI", buffer[3:9])
        payload = bytes(buffer[9:9 + size])
        del buffer[:9 + size]
        yield kind, flags, stream & 0x7FFFFFFF, payload


if __name__ == "__main__":
    ana, ben = frame(DATA, END_STREAM, 3, b"a cat"), frame(DATA, 0, 1, b"page 1 of the catalog")
    print("Ana's piece:", ana.hex(" "))
    line, buffer = ben + ana, bytearray()
    for i in range(0, len(line), 10):                    # the network cuts where it likes
        buffer += line[i:i + 10]
        for kind, flags, stream, payload in cut(buffer):
            print(f"after {min(i + 10, len(line))} bytes: stream {stream}, flags {flags}, {payload}")
```

```text
$ python3 step1.py
Ana's piece: 00 00 05 00 01 00 00 00 03 61 20 63 61 74
after 30 bytes: stream 1, flags 0, b'page 1 of the catalog'
after 44 bytes: stream 3, flags 1, b'a cat'
```

`00 00 05` is the length, `00` is `DATA`, `01` means "last one", `00 00 00 03` is Ana's number. The rest is her cat. The reader got the bytes in tens and reports a frame only when it's complete.

`step2.py` puts Bruno's baskets behind it. Each answer is a row of pieces, and one of two functions decides whose turn it is:

```python
# Step 2: one line, six baskets. Run: python3 step2.py mixed (or: python3 step2.py queue)
import sys
from collections import deque
from step1 import DATA, END_STREAM, cut, frame

ORDERS = {1: ("Ben", 100), 3: ("Ana", 1), 5: ("Carl", 2), 7: ("Dora", 2), 9: ("Emil", 2), 11: ("Fay", 2)}    # pieces of 3 words


def one_after_the_other(waiting):
    while waiting:
        stream, pieces = waiting[0]
        yield stream, pieces.popleft(), not pieces
        if not pieces:
            waiting.popleft()


def in_turn(waiting):
    while waiting:
        stream, pieces = waiting.popleft()
        yield stream, pieces.popleft(), not pieces
        if pieces:
            waiting.append((stream, pieces))              # back to the end of the line


if __name__ == "__main__":
    mode = {"mixed": in_turn, "queue": one_after_the_other}[sys.argv[1] if len(sys.argv) > 1 else "mixed"]
    waiting = deque((n, deque(f"piece {i + 1} for {who}".encode() for i in range(count))) for n, (who, count) in ORDERS.items())
    baskets, buffer, second, order = {n: [] for n in ORDERS}, bytearray(), 0, []
    for stream, text, last in mode(waiting):              # the wire carries one piece a second
        buffer += frame(DATA, END_STREAM if last else 0, stream, text)
        second += 1
        for _, flags, n, payload in cut(buffer):
            baskets[n].append(payload)
            order.append(n)
            if flags & END_STREAM:
                print(f"second {second:3}: {ORDERS[n][0]} has everything, {len(baskets[n])} pieces")
    print("on the wire:", *order[:14], "...")
```

```text
$ python3 step2.py mixed
second   2: Ana has everything, 1 pieces
second   8: Carl has everything, 2 pieces
second   9: Dora has everything, 2 pieces
second  10: Emil has everything, 2 pieces
second  11: Fay has everything, 2 pieces
second 109: Ben has everything, 100 pieces
on the wire: 1 3 5 7 9 11 1 5 7 9 11 1 1 1 ...
```

```text
$ python3 step2.py queue
second 100: Ben has everything, 100 pieces
second 101: Ana has everything, 1 pieces
second 103: Carl has everything, 2 pieces
second 105: Dora has everything, 2 pieces
second 107: Emil has everything, 2 pieces
second 109: Fay has everything, 2 pieces
on the wire: 1 1 1 1 1 1 1 1 1 1 1 1 1 1 ...
```

These are the times of Figure 2. `in_turn` is six lines long, and it's the whole difference between the two mornings.

<a id="by-35"></a>
## `BY-35` HPACK
<!-- Build Your Own |  | The codebook with its 61 printed lines, the letter code and the learned lines -->
Now the header fields. `step3.py` is a complete HPACK. It reads whatever a browser sends. The two long strings at the top are the static table and the lengths of the 257 letter codes, where `A` stands for 5 bits and `Z` for 30:

```python
# Step 3: the codebook of both offices, HPACK. Run: python3 step3.py ana (or: python3 step3.py lost)
import sys

STATIC = [tuple((line + "=").split("=")[:2]) for line in (
    ":authority;:method=GET;:method=POST;:path=/;:path=/index.html;:scheme=http;:scheme=https;:status=200;:status=204"
    ";:status=206;:status=304;:status=400;:status=404;:status=500;accept-charset;accept-encoding=gzip, deflate;accept"
    "-language;accept-ranges;accept;access-control-allow-origin;age;allow;authorization;cache-control;content-disposi"
    "tion;content-encoding;content-language;content-length;content-location;content-range;content-type;cookie;date;et"
    "ag;expect;expires;from;host;if-match;if-modified-since;if-none-match;if-range;if-unmodified-since;last-modified;"
    "link;location;max-forwards;proxy-authenticate;proxy-authorization;range;referer;refresh;retry-after;server;set-c"
    "ookie;strict-transport-security;transfer-encoding;user-agent;vary;via;www-authenticate").split(";")]
LENGTHS = ("ISXXXXXXXTZXXZXXXXXXXXZXXXXXXXXXBFFHIBDGFFDGDBBBAAABBBBBBBCDKBHFIBCCCCCCCCCCCCCCCCCCCCCCDCDIOIJBKABABABBBACCBBBA"
           "BCBAABCCCCCKGJIXPRPPRRRSRSSSSSTSTTRSTSSSSQRSRSSTRQPRRSSQSRRTQRSSQQRQSRSSPRRRSRRSVVPORSRUVVVWWVTUOQVWWVWTQQVVXWWW"
           "PTPQRQQSRRUUTTVSVWVVWWWWWXWWWWWVZ")
CODES, code, before = {}, 0, 5                            # Huffman: A = 5 bits ... Z = 30 bits, for the bytes 0 to 255 and the end
for symbol in sorted(range(257), key=lambda s: (LENGTHS[s], s)):
    bits = ord(LENGTHS[symbol]) - 60
    code, before = code << (bits - before), bits
    CODES[symbol], code = format(code, f"0{bits}b"), code + 1
SYMBOLS = {bits: symbol for symbol, bits in CODES.items()}


def number(value, prefix, first=0):
    """An integer that starts in the last bits of a byte. The bits in front of it are given in first."""
    full = (1 << prefix) - 1
    if value < full:
        return bytes([first | value])
    out, value = [first | full], value - full
    while value >= 128:
        out, value = out + [value % 128 + 128], value // 128
    return bytes(out + [value])


def read_number(data, at, prefix):
    value, shift = data[at] & ((1 << prefix) - 1), 0
    if value == (1 << prefix) - 1:
        while True:
            at += 1
            value, shift = value + ((data[at] & 127) << shift), shift + 7
            if shift > 28:
                raise ValueError("number too long")
            if data[at] < 128:
                break
    return value, at + 1


def text(words):
    bits = "".join(CODES[b] for b in words.encode())
    bits += "1" * (-len(bits) % 8)
    return number(len(bits) // 8, 7, 0x80) + int("1" + bits, 2).to_bytes(len(bits) // 8 + 1, "big")[1:]


def read_text(data, at):
    packed = data[at] & 0x80
    size, at = read_number(data, at, 7)
    raw = data[at:at + size]
    if len(raw) < size:
        raise ValueError("text is cut off")
    if packed:
        out, bits = bytearray(), ""
        for bit in "".join(format(b, "08b") for b in raw):
            bits += bit
            if bits in SYMBOLS:
                if SYMBOLS[bits] == 256:
                    raise ValueError("end sign inside a text")
                out.append(SYMBOLS[bits])
                bits = ""
        if len(bits) > 7 or "0" in bits:
            raise ValueError("bad filling")
        raw = bytes(out)
    return raw.decode("latin-1"), at + size


class Codebook:
    def __init__(self, room=4096):
        self.new, self.used, self.room = [], 0, room      # the newest phrase first: number 62

    def add(self, name, value):
        self.new.insert(0, (name, value))
        self.used += len(name) + len(value) + 32
        while self.used > self.room:                      # the oldest phrase falls out
            old = self.new.pop()
            self.used -= len(old[0]) + len(old[1]) + 32

    def get(self, n):
        if not 0 < n <= 61 + len(self.new):
            raise ValueError(f"no number {n} in the book")
        return (STATIC + self.new)[n - 1]


def encode(fields, book):
    out = b""
    for name, value in fields:
        lines = STATIC + book.new
        if (name, value) in lines:
            out += number(lines.index((name, value)) + 1, 7, 0x80)
            continue
        known = next((i + 1 for i, line in enumerate(lines) if line[0] == name), 0)
        keep = name != ":path"                            # a path hardly ever comes twice
        out += number(known, 6, 0x40) if keep else number(known, 4)
        out += (b"" if known else text(name)) + text(value)
        if keep:
            book.add(name, value)
    return out


def decode(data, book):
    fields, at = [], 0
    try:
        while at < len(data):
            first = data[at]
            if first & 0x80:
                n, at = read_number(data, at, 7)
                fields.append(book.get(n))
            elif first & 0xE0 == 0x20:                    # "the book gets smaller", only allowed at the start
                size, at = read_number(data, at, 5)
                if fields or size > 4096:
                    raise ValueError("bad size of the book")
                book.room = size
                while book.used > size:
                    old = book.new.pop()
                    book.used -= len(old[0]) + len(old[1]) + 32
            else:
                keep = bool(first & 0x40)
                n, at = read_number(data, at, 6 if keep else 4)
                name, at = (book.get(n)[0], at) if n else read_text(data, at)
                value, at = read_text(data, at)
                fields.append((name, value))
                if keep:
                    book.add(name, value)
    except IndexError:
        raise ValueError("block is cut off") from None
    return fields


def request(path, host="www.photos.example"):
    return [(":method", "GET"), (":scheme", "https"), (":authority", host), (":path", path),
            ("user-agent", "archive/2"), ("cookie", "user=ana")]


if __name__ == "__main__":
    bruno, edith, lost = Codebook(), Codebook(), sys.argv[1:] == ["lost"]
    telegrams = [request("/photos/42"), request("/photos/43"), request("/photos/44")]
    if lost:
        telegrams = [request(path, host)[:4] for path, host in (("/logo", "img.photos.example"), ("/photos/42", "www.photos.example"), ("/photos/43", "www.photos.example"))]
    for turn, fields in enumerate(telegrams, 1):
        block = encode(fields, bruno)
        print(f"telegram {turn}: {len(block)} bytes  {block.hex(' ')}")
        if lost and turn == 2:
            print("    Ana takes it back. Edith throws it away unread, with the new phrase in it")
            continue
        for name, value in decode(block, edith):
            print(f"    {name}: {value}")
    for who, book in ("Bruno", bruno), ("Edith", edith):
        print(f"{who}'s book:", "  ".join(f"{62 + i} = {value}" for i, (_, value) in enumerate(book.new)))
```

```text
$ python3 step3.py ana
telegram 1: 44 bytes  82 87 41 8e f1 e3 c2 f5 ce 74 9d 0b 97 c8 e9 ae 82 ff 04 87 62 b9 ce 93 a1 86 85 7a 87 1d 84 9c dd ca c0 bf 60 86 b5 05 b2 01 d4 3f
    :method: GET
    :scheme: https
    :authority: www.photos.example
    :path: /photos/42
    user-agent: archive/2
    cookie: user=ana
telegram 2: 14 bytes  82 87 c0 04 87 62 b9 ce 93 a1 86 99 bf be
    :method: GET
    :scheme: https
    :authority: www.photos.example
    :path: /photos/43
    user-agent: archive/2
    cookie: user=ana
telegram 3: 14 bytes  82 87 c0 04 87 62 b9 ce 93 a1 86 9a bf be
    :method: GET
    :scheme: https
    :authority: www.photos.example
    :path: /photos/44
    user-agent: archive/2
    cookie: user=ana
Bruno's book: 62 = user=ana  63 = archive/2  64 = www.photos.example
Edith's book: 62 = user=ana  63 = archive/2  64 = www.photos.example
```

The second telegram has 14 bytes, and 9 of them are the path. Both books are the same at the end. Compare the first line with the bytes in [WB-14](#wb-14).

`Codebook.add` puts the newest line at the front, and that alone makes all older numbers grow by one. `decode` refuses what a stranger might send: numbers without an end, a line that doesn't exist, texts that are cut off, wrong filling.

<a id="by-36"></a>
## `BY-36` Windows
<!-- Build Your Own |  | Two permissions for each piece, and a customer who goes to lunch -->
`step4.py` is the sender from step 2 with a conscience. It sends a piece only as large as both windows allow, and skips an answer that may not go on:

```python
# Step 4: nobody sends more than the other side has room for. Run: python3 step4.py arrival (or: python3 step4.py reading)
import sys
from collections import deque

FIRST_WINDOW, LARGEST_PIECE = 65_535, 16_384


class Sender:
    def __init__(self, window=FIRST_WINDOW, stream_window=FIRST_WINDOW):
        self.window, self.stream_window = window, stream_window
        self.windows, self.waiting = {}, deque()          # one window per stream, and the answers that wait

    def answer(self, stream, body):
        self.windows.setdefault(stream, self.stream_window)
        self.waiting.append((stream, body))

    def forget(self, stream):
        self.windows.pop(stream, None)
        self.waiting = deque(answer for answer in self.waiting if answer[0] != stream)

    def more_room(self, stream, count):                   # WINDOW_UPDATE. Stream 0 is the whole connection
        if stream:
            self.windows[stream] += count
        else:
            self.window += count

    def pieces(self):
        """In turn, one piece of each answer whose two windows are open."""
        blocked = 0
        while self.waiting and blocked < len(self.waiting):
            stream, body = self.waiting.popleft()
            size = min(len(body), LARGEST_PIECE, self.window, self.windows[stream])
            if body and size <= 0:
                blocked += 1
                self.waiting.append((stream, body))
                continue
            blocked = 0
            self.window, self.windows[stream] = self.window - size, self.windows[stream] - size
            if body[size:]:
                self.waiting.append((stream, body[size:]))
            yield stream, body[:size], not body[size:]


def play(open_again):
    """Ben (1) orders the catalog and goes to lunch without reading it. Then Ana (3) asks for her three words."""
    sender, unread = Sender(), 0
    sender.answer(1, bytes(1_638_400))
    for body in (None, b"a cat"):
        if body:
            sender.answer(3, body)
        for stream, piece, last in sender.pieces():
            if stream == 1:
                unread += len(piece)
            if stream == 3 or open_again == "arrival":    # room for the whole line again as soon as a piece is here
                sender.more_room(0, len(piece))
            print(f"stream {stream}: {len(piece):6,} bytes, line {sender.window:6,} left, stream {sender.windows[stream]:6,} left" + (", complete" if last else ""))
    print(f"unread in Ben's basket: {unread:,} bytes. Still waiting: {[stream for stream, _ in sender.waiting]}")


if __name__ == "__main__":
    play(sys.argv[1] if len(sys.argv) > 1 else "arrival")
```

```text
$ python3 step4.py arrival
stream 1: 16,384 bytes, line 65,535 left, stream 49,151 left
stream 1: 16,384 bytes, line 65,535 left, stream 32,767 left
stream 1: 16,384 bytes, line 65,535 left, stream 16,383 left
stream 1: 16,383 bytes, line 65,535 left, stream      0 left
stream 3:      5 bytes, line 65,535 left, stream 65,530 left, complete
unread in Ben's basket: 65,535 bytes. Still waiting: [1]
```

```text
$ python3 step4.py reading
stream 1: 16,384 bytes, line 49,151 left, stream 49,151 left
stream 1: 16,384 bytes, line 32,767 left, stream 32,767 left
stream 1: 16,384 bytes, line 16,383 left, stream 16,383 left
stream 1: 16,383 bytes, line      0 left, stream      0 left
unread in Ben's basket: 65,535 bytes. Still waiting: [1, 3]
```

In both runs Ben's basket holds 65,535 bytes that nobody reads. In the first one the line has room and stream 3 gets through. In the second one Ana waits, although her own window is wide open. The last word of each output is the difference: `[1]` or `[1, 3]`.

<a id="by-37"></a>
## `BY-37` HTTP/2 Server
<!-- Build Your Own |  | All parts on a real connection, tested with the client of Node.js -->
`step5.py` puts the parts on a socket. `take` is the switchboard for the types of frames, `order` decides whether a request gets in, `finish_jobs` answers. The comment "the whole cure" marks the line that matters for Silas. An order has its place as long as its stream is open **or** its job runs:

```python
# Step 5: a server that speaks real HTTP/2, and a guest who takes everything back.
# Run: python3 step5.py ana (or: flood naive, flood counted, node, serve)
import os
import pathlib
import shutil
import socket
import subprocess
import sys
import threading
import time
from step1 import ACK, CONTINUATION, DATA, END_HEADERS, END_STREAM, GOAWAY, HEADERS, PING, RST_STREAM, SETTINGS, WINDOW_UPDATE, cut, frame
from step3 import Codebook, decode, encode, request
from step4 import Sender

PREFACE = b"PRI * HTTP/2.0\r\n\r\nSM\r\n\r\n"
PAGES = {"/photos/42": b"a cat", "/photos/13": b"a wolf", "/catalog": b"catalog " * 25_000}
AT_ONCE, REFUSALS, WORK = 100, 100, 1.0                   # streams at once, refusals until goodbye, seconds for a picture from the cellar
PROTOCOL, FLOW, COMPRESSION, REFUSED, CALM, SIZE = 1, 3, 9, 7, 11, 6
PUSH_PROMISE = 5


class Problem(Exception):
    """The whole connection has to end, with this code."""


class Connection:
    def __init__(self, sock, counted):
        self.sock, self.counted = sock, counted
        self.book, self.answers, self.sender = Codebook(), Codebook(0), Sender()
        self.open, self.jobs, self.newest, self.block = set(), {}, 0, None
        self.started = self.most_open = self.most_jobs = self.refused = 0

    def serve(self):
        buffer, self.sock_open = bytearray(), True
        self.sock.sendall(frame(SETTINGS, 0, 0, b"\0\x03" + AT_ONCE.to_bytes(4, "big")))
        try:
            greeted = False
            while self.sock_open:
                try:
                    self.sock.settimeout(0.02)            # listen only briefly, there are jobs to finish
                    data = self.sock.recv(65_536)
                    if not data:
                        return
                    buffer += data
                except socket.timeout:
                    pass
                self.sock.settimeout(5)                   # but be patient with a client that reads slowly
                if not greeted and len(buffer) >= 24:
                    if buffer[:24] != PREFACE:
                        return
                    del buffer[:24]
                    greeted = True
                if greeted:
                    for piece in cut(buffer):
                        self.take(*piece)
                    if len(buffer) >= 3 and int.from_bytes(buffer[:3], "big") > 16_384:
                        raise Problem(SIZE)               # don't wait for a piece that nobody may send
                self.finish_jobs()
        except Problem as problem:
            try:
                self.sock.sendall(frame(GOAWAY, 0, 0, self.newest.to_bytes(4, "big") + problem.args[0].to_bytes(4, "big")))
            except OSError:
                pass                                      # nobody is there any more
        except OSError:
            pass
        finally:
            self.sock.close()

    def take(self, kind, flags, stream, payload):
        if len(payload) > 16_384:
            raise Problem(SIZE)
        if self.block and (kind, stream) != (CONTINUATION, self.block[0]):
            raise Problem(PROTOCOL)                       # nothing may come between the parts of a header block
        if kind in (HEADERS, CONTINUATION):
            if kind == HEADERS:
                if stream % 2 == 0 or stream <= self.newest:
                    raise Problem(PROTOCOL)
                if flags & 8:                             # padding: its length in front, the padding at the end
                    if not payload or payload[0] >= len(payload):
                        raise Problem(PROTOCOL)
                    payload = payload[1:len(payload) - payload[0]]
                if flags & 32:
                    payload = payload[5:]                 # the old priority, read over
                self.newest, self.block = stream, [stream, b"", 0]
            elif not self.block:
                raise Problem(PROTOCOL)
            self.block[1] += payload
            self.block[2] += kind == CONTINUATION
            if len(self.block[1]) > 32_768 or self.block[2] > 8:          # a block without an end is refused, also one of empty parts
                raise Problem(CALM)
            if flags & END_HEADERS:
                block, self.block = self.block[1], None
                try:
                    self.order(stream, dict(decode(block, self.book)))    # decoded in every case, or the books differ
                except ValueError:
                    raise Problem(COMPRESSION) from None
        elif kind == RST_STREAM:
            if len(payload) != 4 or not stream or stream > self.newest:
                raise Problem(PROTOCOL)
            self.open.discard(stream)                     # the stream is closed, its job goes on
            self.sender.forget(stream)
        elif kind == WINDOW_UPDATE:
            step = int.from_bytes(payload, "big") & 0x7FFFFFFF
            if len(payload) != 4 or not step or stream > self.newest:
                raise Problem(PROTOCOL)
            if stream == 0 or stream in self.sender.windows:
                self.sender.more_room(stream, step)
            if max(self.sender.window, *self.sender.windows.values(), 0) > 0x7FFFFFFF:
                raise Problem(FLOW)
            self.send()
        elif kind == SETTINGS and not flags & ACK:
            if len(payload) % 6 or stream:
                raise Problem(PROTOCOL)
            for i in range(0, len(payload), 6):
                if payload[i:i + 2] == b"\0\x04":         # the first window of each stream, also of those that are open
                    size = int.from_bytes(payload[i + 2:i + 6], "big")
                    if size > 0x7FFFFFFF:
                        raise Problem(FLOW)
                    for n in self.sender.windows:
                        self.sender.windows[n] += size - self.sender.stream_window
                    self.sender.stream_window = size
            self.sock.sendall(frame(SETTINGS, ACK, 0))
            self.send()
        elif kind == PING:
            if stream or len(payload) != 8:
                raise Problem(PROTOCOL if stream else SIZE)
            if not flags & ACK:
                self.sock.sendall(frame(PING, ACK, 0, payload))
        elif kind == PUSH_PROMISE or kind == DATA and not 0 < stream <= self.newest:
            raise Problem(PROTOCOL)                       # only a server may promise, and content needs a request
        elif kind == DATA and payload:                    # we read no bodies, but the line stays open for the others
            self.sock.sendall(frame(WINDOW_UPDATE, 0, 0, len(payload).to_bytes(4, "big")))
        elif kind == GOAWAY:
            self.sock_open = False                        # kinds that nobody knows are read over, as the standard demands

    def order(self, stream, fields):
        busy = len(self.open | self.jobs.keys()) if self.counted else len(self.open)      # the whole cure: work counts too, not only open streams
        if busy >= AT_ONCE:
            self.refused += 1
            if self.refused > REFUSALS:
                raise Problem(CALM)
            self.sock.sendall(frame(RST_STREAM, 0, stream, REFUSED.to_bytes(4, "big")))
            return
        self.open.add(stream)
        path = fields.get(":path", "")
        self.jobs[stream] = (time.monotonic() + (WORK if path == "/photos/13" else 0), path)
        self.started += 1
        self.most_open, self.most_jobs = max(self.most_open, len(self.open)), max(self.most_jobs, len(self.jobs))

    def finish_jobs(self):
        for stream, (ready, path) in list(self.jobs.items()):
            if ready > time.monotonic():
                continue
            del self.jobs[stream]
            if stream in self.open:
                body = PAGES.get(path)
                fields = [(":status", "200" if body is not None else "404"), ("content-type", "text/plain")]
                self.sock.sendall(frame(HEADERS, END_HEADERS, stream, b"\x20" + encode(fields, self.answers)))
                self.sender.answer(stream, body if body is not None else b"no such picture")
        self.send()

    def send(self):
        for stream, piece, last in self.sender.pieces():
            self.sock.sendall(frame(DATA, END_STREAM if last else 0, stream, piece))
            if last:
                self.open.discard(stream)
                self.sender.forget(stream)


def listen(counted, port=0):
    door, connections = socket.create_server(("127.0.0.1", port)), []

    def welcome():
        while True:
            connections.append(Connection(door.accept()[0], counted))
            threading.Thread(target=connections[-1].serve, daemon=True).start()

    threading.Thread(target=welcome, daemon=True).start()
    return door.getsockname()[1], connections


def knock(port):
    sock = socket.create_connection(("127.0.0.1", port), timeout=5)
    sock.sendall(PREFACE + frame(SETTINGS, 0, 0))
    return sock


def frames_from(sock, until):
    buffer = bytearray()
    while True:
        data = sock.recv(65_536)
        if not data:
            return
        buffer += data
        for piece in cut(buffer):
            yield piece
            if until(*piece):
                return


def ana():
    port, _ = listen(True)
    sock, mine, theirs = knock(port), Codebook(), Codebook()
    sock.sendall(b"".join(frame(HEADERS, END_HEADERS | END_STREAM, stream, encode(request(path), mine))
                          for stream, path in ((1, "/catalog"), (3, "/photos/42"))))
    baskets = {1: b"", 3: b""}
    for kind, flags, stream, payload in frames_from(sock, lambda kind, flags, stream, _: kind == DATA and stream == 1 and flags & END_STREAM):
        if kind == HEADERS:
            print(f"stream {stream}: {dict(decode(payload, theirs))}")
        if kind == DATA:
            baskets[stream] += payload
            if flags & END_STREAM:
                print(f"stream {stream}: complete, {len(baskets[stream]):,} bytes, {baskets[stream][:7]}. The other basket holds {len(baskets[4 - stream]):,}")
            for n in (0, stream):                         # read, so there's room again
                if payload:
                    sock.sendall(frame(WINDOW_UPDATE, 0, n, len(payload).to_bytes(4, "big")))


def flood(counted, take_back=lambda n: frame(RST_STREAM, 0, n, b"\0\0\0\x08")):
    port, connections = listen(counted)
    sock, book, orders = knock(port), Codebook(), 1_000
    wave = b"".join(frame(HEADERS, END_HEADERS | END_STREAM, n, encode(request("/photos/13"), book)) + take_back(n)
                    for n in range(1, 2 * orders, 2))
    goodbye = None
    try:
        sock.sendall(wave + frame(PING, 0, 0, b"finished"))
        for kind, flags, _, payload in frames_from(sock, lambda kind, *_: kind in (PING, GOAWAY)):
            goodbye = int.from_bytes(payload[4:8], "big") if kind == GOAWAY else None
    except OSError:                                       # the server may hang up while we still talk
        pass
    c = connections[0]
    print(f"{orders:,} orders, each taken back at once, in {len(wave):,} bytes")
    print(f"open streams at once:  {c.most_open}")
    print(f"pictures looked for:   {c.started}, at the same time {c.most_jobs}")
    print(f"refused:               {c.refused}, " + ("the line stays open" if not c.refused else "then GOAWAY with code 11 (ENHANCE_YOUR_CALM)"))
    return c


if __name__ == "__main__":
    what = sys.argv[1:] or ["ana"]
    if what[0] == "ana":
        ana()
    elif what[0] == "flood":
        flood(what[1:] == ["counted"])
    elif what[0] == "node":
        node = shutil.which("node", path=os.environ.get("PATH", "") + ":/opt/homebrew/bin:/usr/local/bin") or sys.exit("Node.js isn't installed")
        subprocess.run([node, "partner.mjs", f"http://127.0.0.1:{listen(True)[0]}"], cwd=pathlib.Path(__file__).parent, timeout=20, check=True)
    elif what[0] == "serve":
        print(f"http://127.0.0.1:{listen(True, int(what[1]) if what[1:] else 8052)[0]}/photos/42, stop with Ctrl+C", flush=True)
        try:
            time.sleep(3600)
        except KeyboardInterrupt:
            pass
```

```text
$ python3 step5.py ana
stream 1: {':status': '200', 'content-type': 'text/plain'}
stream 3: {':status': '200', 'content-type': 'text/plain'}
stream 3: complete, 5 bytes, b'a cat'. The other basket holds 16,384
stream 1: complete, 200,000 bytes, b'catalog'. The other basket holds 5
```

Ana's 5 bytes arrive when Ben's basket holds one frame of 16,384. That's Figure 15 on a real connection.

Does anybody else understand it? `partner.mjs` asks it with the HTTP/2 client that's part of Node.js:

```js
// Node's own HTTP/2 client asks our server. Started by: python3 step5.py node
import http2 from 'node:http2';

const session = http2.connect(process.argv[2]);
const get = (path) => new Promise((ok, no) => {
  let status, size = 0;
  session.request({ ':path': path }).on('response', (h) => { status = h[':status']; }).on('data', (d) => { size += d.length; })
    .on('end', () => ok(`${path}: ${status}, ${size.toLocaleString('en')} bytes`)).on('error', no).end();
});
for (const line of await Promise.all(['/catalog', '/photos/42', '/photos/13', '/nothing'].map(get))) console.log(line);
session.close();
```

```text
$ python3 step5.py node
/catalog: 200, 200,000 bytes
/photos/42: 200, 5 bytes
/photos/13: 200, 6 bytes
/nothing: 404, 15 bytes
```

For your own tries start `python3 step5.py serve` and ask from a second window. It speaks HTTP/2 without TLS, so a browser won't do, but every client with "prior knowledge" will. It listens on 127.0.0.1 only, so nobody else on your network can reach it.

**What it lacks** for the real world: TLS, bodies of requests, a clock for connections that say nothing and for headers that never end, a limit for the number of header fields and one for `PING` and `SETTINGS` frames, which it answers without counting, a limit for all connections together, and a second thread of work. A client that stops reading for 5 s loses its connection. Its limits per connection are real. Its answers begin with `20`, "my book has no room for learned lines", and use only the printed ones. That costs a few bytes per answer, and works with every client, also with one that allows no learned lines.

<a id="by-38"></a>
## `BY-38` Break It
<!-- Build Your Own |  | Lose a line of the codebook, send Ben to lunch, and let Silas in -->
**Lose a line.** `python3 step3.py lost` is Edith's mistake from [Compression State Errors](#hc-20). Look at the last two lines of its output: Bruno's book has two learned lines, Edith's has one.

**Send Ben to lunch.** `python3 step4.py reading` is the stalled connection.

**Let Silas in.** The server first counts open streams, as so many did in 2023:

```text
$ python3 step5.py flood naive
1,000 orders, each taken back at once, in 36,030 bytes
open streams at once:  1
pictures looked for:   1000, at the same time 1000
refused:               0, the line stays open
```

One stream open, a thousand jobs at work. Now it counts the work too:

```text
$ python3 step5.py flood counted
1,000 orders, each taken back at once, in 36,030 bytes
open streams at once:  1
pictures looked for:   100, at the same time 100
refused:               101, then GOAWAY with code 11 (ENHANCE_YOUR_CALM)
```

The first 100 orders are looked for all the same. Nobody could know what comes next. The other 900 aren't: 101 are refused, then the server says goodbye, and the rest of the wave is never read. The jobs that run are bounded by the limit and not by the attacker's line.

<a id="by-39"></a>
## `BY-39` Exercises
<!-- Build Your Own |  | Four tasks, from reading a frame to the attack of 2025 -->
**1. Read a frame.** Your tool shows `00 00 04 08 00 00 00 00 00 00 00 40 00`. What does it say, and for whom?

<details><summary>Answer</summary>

Length 4, type 8, no flags, stream 0, and the number 0x4000. By program, as the beginning of a file `answers.py`:

```python
# The answers to the exercises. Run: python3 answers.py 1 (or 2, 3, 4)
import sys
import step5
from step1 import END_HEADERS, END_STREAM, HEADERS, RST_STREAM, WINDOW_UPDATE, cut, frame
from step3 import Codebook, decode, encode, request


def one():
    for kind, flags, stream, payload in cut(bytearray.fromhex("000004 08 00 00000000 00004000")):
        assert (kind, stream) == (WINDOW_UPDATE, 0)
        print(f"type {kind} is WINDOW_UPDATE, stream {stream} is the whole connection: room for {int.from_bytes(payload, 'big'):,} bytes more")


if sys.argv[1:] == ["1"]:
    one()
```

```text
$ python3 answers.py 1
type 8 is WINDOW_UPDATE, stream 0 is the whole connection: room for 16,384 bytes more
```

</details>

**2. Read a block.** After Ana's first request her browser sends the fields `82 87 c0 84 bf be`. What does it ask for?

<details><summary>Answer</summary>

`84` is line 4 of the printed table, name and value: the path `/`. So it's the start page, and the whole request has 6 bytes of fields.

```python
def two():
    book = Codebook()
    decode(encode(request("/photos/42"), book), Codebook())
    for name, value in decode(bytes.fromhex("82 87 c0 84 bf be"), book):
        print(f"{name}: {value}")


if sys.argv[1:] == ["2"]:
    two()
```

```text
$ python3 answers.py 2
:method: GET
:scheme: https
:authority: www.photos.example
:path: /
user-agent: archive/2
cookie: user=ana
```

</details>

**3. Choose a window.** A backup program in São Paulo fetches large files from Frankfurt over HTTP/2, 100 Mbit/s and 200 ms. It uses a library that reports read bytes only after half the window. Which window for the connection does it need, and what does it get with the default?

<details><summary>Answer</summary>

Speed × round trip has to be under way at every moment. With late reports only half of the window is certain, so twice that is safe. The stream needs the same window, if it's one file at a time.

```python
def three():
    need = 100e6 / 8 * 0.2
    print(f"on the way at 100 Mbit/s and 200 ms: {need:,.0f} bytes")
    print(f"a receiver that reports only after half its window: {2 * need:,.0f} bytes to be safe")
    print(f"with 65,535 bytes the line is {65_535 / need:.1%} full at best")


if sys.argv[1:] == ["3"]:
    three()
```

```text
$ python3 answers.py 3
on the way at 100 Mbit/s and 200 ms: 2,500,000 bytes
a receiver that reports only after half its window: 5,000,000 bytes to be safe
with 65,535 bytes the line is 2.6% full at best
```

</details>

**4. Attack your own cure.** Rebuild the server so that it answers a `WINDOW_UPDATE` of 0 with a reset of the stream, as the standard asks for. (Step 5 ends the whole connection, which is allowed too, and safer.) Then let Silas send that instead of his cancellation. Which of the two counters holds?

<details><summary>Answer</summary>

```python
class Polite(step5.Connection):
    """Resets the stream itself when somebody opens a window by 0, as the standard asks for."""
    def take(self, kind, flags, stream, payload):
        if kind == WINDOW_UPDATE and stream in self.jobs and payload == b"\0\0\0\0":
            self.open.discard(stream)
            self.sender.forget(stream)
            self.sock.sendall(frame(RST_STREAM, 0, stream, b"\0\0\0\x01"))
        elif not (kind == WINDOW_UPDATE and stream):
            super().take(kind, flags, stream, payload)


def four():
    step5.Connection = Polite
    for counted in (False, True):
        print("counts the work:" if counted else "counts the open streams:")
        c = step5.flood(counted, lambda n: frame(WINDOW_UPDATE, 0, n, b"\0\0\0\0"))
        assert c.most_jobs == (100 if counted else 1000)


if sys.argv[1:] == ["4"]:
    four()
```

```text
$ python3 answers.py 4
counts the open streams:
1,000 orders, each taken back at once, in 36,030 bytes
open streams at once:  1
pictures looked for:   1000, at the same time 1000
refused:               0, the line stays open
counts the work:
1,000 orders, each taken back at once, in 36,030 bytes
open streams at once:  1
pictures looked for:   100, at the same time 100
refused:               101, then GOAWAY with code 11 (ENHANCE_YOUR_CALM)
```

Counting open streams alone fails exactly as before, and a counter for resets by the client would see nothing at all. Counting work doesn't care who closed the stream.

</details>

The programs of Level 2 and 3 run as well: `python3 page.py`, `python3 balance.py`, `python3 mix.py`, `python3 bytes.py`, and with Node.js `python3 line.py bytes`, `window`, `flood` and `small`.

# Reference
For looking something up: wrong ideas, sums, codes, words and sources.

<a id="rf-40"></a>
## `RF-40` Common Misconceptions
<!-- Reference | For looking up | What people get wrong about HTTP/2 -->
| Often said | What's true |
|---|---|
| "HTTP/2 is always faster" | With the default window the page of this archive needs 4.4 s at best, by calculation, against 2.8 s over six old connections. On lines with much loss, one connection can lose too |
| "Streams are independent" | They share the wire, the codebook, one window and the server's hands. Each of the four has a failure of its own on this page |
| "It got rid of head-of-line blocking" | Of the one between answers. A lost packet still stops all streams, because [TCP delivers in order](../../tcp/head-of-line-blocking/README.md) |
| "More mixing is better" | For equal files it makes the average later: 1,720 ms against 1,560 |
| "A limit of 100 streams means at most 100 requests at work" | It means 100 open streams. The work behind closed ones isn't counted, unless the server does it itself |
| "Rapid Reset is repaired" | The first way is. In 2025 a second one led to the same place |
| "I've raised the window, and nothing changed" | You've raised that of the streams. The one of the connection has no setting, only `WINDOW_UPDATE` |
| "`GOAWAY` is an error" | With code 0 it's an orderly goodbye. The answers that are under way still come |
| "HTTP/2 encrypts" | TLS does. Browsers only speak it over TLS, data centers often without |

<a id="rf-41"></a>
## `RF-41` Formulas, Codes & Glossary
<!-- Reference |  | Sums to repeat with your own numbers, and what an error code in a log means -->
| Formula | With the numbers of this page |
|---|---|
| fastest possible = window / round trip | 65,535 / 0.2 s = 327,675 bytes/s |
| window that's needed = speed × round trip | 12.5 MB/s × 0.2 s = 2.5 MB, twice that with late reports |
| honest requests per connection = stream limit / round trip | 100 / 0.2 s = 500/s |
| jobs of an attacker = orders per second × time of a job | 10,050 × 1 s = 10,050 |
| servers at work with c connections by chance = n × (1 − (1 − 1/n)^c) | 40 servers, 10 connections: 8.9 |
| size of a line in the codebook = name + value + 32 | `cookie: user=ana`: 6 + 8 + 32 = 46 |

| Code | Name | In a log it usually means |
|---:|---|---|
| 0 | `NO_ERROR` | an orderly end |
| 1 | `PROTOCOL_ERROR` | a frame that isn't allowed there |
| 2 | `INTERNAL_ERROR` | the other side has a problem. Node.js also sends it for too many resets |
| 3 | `FLOW_CONTROL_ERROR` | sent more than the window, or opened it too far |
| 4 | `SETTINGS_TIMEOUT` | no confirmation of the settings |
| 5 | `STREAM_CLOSED` | a frame for a stream whose end was already announced |
| 6 | `FRAME_SIZE_ERROR` | a frame with a wrong size |
| 7 | `REFUSED_STREAM` | not begun, may be repeated |
| 8 | `CANCEL` | not needed any more, mostly a user who left |
| 9 | `COMPRESSION_ERROR` | the codebooks differ |
| 10 | `CONNECT_ERROR` | a tunnel through a proxy broke |
| 11 | `ENHANCE_YOUR_CALM` | you ask for too much. The first suspicion is a limit against floods |
| 12 | `INADEQUATE_SECURITY` | TLS is too old or too weak |
| 13 | `HTTP_1_1_REQUIRED` | come back with HTTP/1.1 |

| Word | Meaning |
|---|---|
| ALPN | the list in the TLS handshake from which the server picks the protocol |
| BBR | a way for TCP to choose its speed from measurements instead of losses |
| Coalescing | one connection for several host names |
| Dynamic table | the learned lines of the codebook, from number 62 on |
| Frame | 9 bytes of label and up to 16,384 bytes of content, more if the receiver allows it |
| `h2`, `h2c` | HTTP/2 with TLS, and without |
| Preface | the 24 bytes with which a client starts |
| Pseudo-header | `:method`, `:scheme`, `:authority`, `:path`, `:status` |
| Reset | the frame `RST_STREAM` |
| SPDY | Google's forerunner. In its lab tests pages loaded up to 64 % faster [[29]](#r29) |
| Trailers | header fields after the content |

<a id="rf-42"></a>
## `RF-42` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Thomson, Benfield, "HTTP/2", RFC 9113, June 2022 [link](https://www.rfc-editor.org/rfc/rfc9113.txt) | `read` |
| <a id="r2"></a>2 | Peon, Ruellan, "HPACK: Header Compression for HTTP/2", RFC 7541, May 2015 [link](https://www.rfc-editor.org/rfc/rfc7541.txt) | `read` |
| <a id="r3"></a>3 | Oku, Pardue, "Extensible Prioritization Scheme for HTTP", RFC 9218, June 2022 [link](https://www.rfc-editor.org/rfc/rfc9218.txt) | `read` |
| <a id="r4"></a>4 | Science Museum Group, "24 segment Baudot plate distributor, 1870-1924" [link](https://collection.sciencemuseumgroup.org.uk/objects/co33152/24-segment-baudot-plate-distributor-1870-1924) | `read` |
| <a id="r5"></a>5 | Cloudflare, "Radar 2025 Year in Review", December 2025 [link](https://blog.cloudflare.com/radar-2025-year-in-review/) | `read` |
| <a id="r6"></a>6 | Google Cloud, "How it works: The novel HTTP/2 'Rapid Reset' DDoS attack", 10 October 2023 [link](https://cloud.google.com/blog/products/identity-security/how-it-works-the-novel-http2-rapid-reset-ddos-attack) | `read` |
| <a id="r7"></a>7 | Google Cloud, "Google mitigated the largest DDoS attack to date, peaking above 398 million rps", 10 October 2023 [link](https://cloud.google.com/blog/products/identity-security/google-cloud-mitigated-largest-ddos-attack-peaking-above-398-million-rps) | `read` |
| <a id="r8"></a>8 | Pardue, Desgats, "HTTP/2 Rapid Reset: deconstructing the record-breaking attack", Cloudflare, 10 October 2023 [link](https://blog.cloudflare.com/technical-breakdown-http2-rapid-reset-ddos-attack/) | `read` |
| <a id="r9"></a>9 | AWS, "How AWS protects customers from DDoS events", October 2023 [link](https://aws.amazon.com/blogs/security/how-aws-protects-customers-from-ddos-events/) | `read` |
| <a id="r10"></a>10 | Nowotarski, "HTTP/2 CONTINUATION Flood", 3 April 2024 [link](https://nowotarski.info/http2-continuation-flood/) | `read` |
| <a id="r11"></a>11 | Nowotarski, "HTTP/2 CONTINUATION Flood: Technical Details", 3 April 2024 [link](https://nowotarski.info/http2-continuation-flood-technical-details/) | `read` |
| <a id="r12"></a>12 | Bar Nahum, "The MadeYouReset HTTP/2 Vulnerability: Introduction", 13 August 2025 [link](https://galbarnahum.com/posts/made-you-reset-intro) | `read` |
| <a id="r13"></a>13 | Bar Nahum, "MadeYouReset: Technical Details", August 2025 [link](https://galbarnahum.com/posts/made-you-reset-technical-details) | `read` |
| <a id="r14"></a>14 | CERT/CC, Vulnerability Note VU#767506, 13 August 2025, revised 17 March 2026 [link](https://kb.cert.org/vuls/id/767506) | `read` |
| <a id="r15"></a>15 | Pollard, "Remove HTTP/2 Server Push from Chrome", August 2022 [link](https://developer.chrome.com/blog/removing-push) | `read` |
| <a id="r16"></a>16 | Lassey, "Intent to Remove: HTTP/2 and gQUIC server push", blink-dev, 11 November 2020 [link](https://groups.google.com/a/chromium.org/g/blink-dev/c/K3rYLvmQUBY/m/vOWBKZGoAQAJ) | `read` |
| <a id="r17"></a>17 | Chromium 149, `net/http/http_network_session.cc` [link](https://raw.githubusercontent.com/chromium/chromium/149.0.7827.238/net/http/http_network_session.cc) | `read` |
| <a id="r18"></a>18 | NGINX, module `ngx_http_v2_module` [link](https://nginx.org/en/docs/http/ngx_http_v2_module.html) | `read` |
| <a id="r19"></a>19 | NGINX, changes up to 1.30.9, 9 December 2026 [link](https://nginx.org/en/CHANGES-1.30) | `read` |
| <a id="r20"></a>20 | Go, `x/net/http2/transport.go` at v0.48.0 [link](https://raw.githubusercontent.com/golang/net/v0.48.0/http2/transport.go) | `read` |
| <a id="r21"></a>21 | Go, issue 63417, "rapid stream resets can cause excessive work", October 2023 [link](https://github.com/golang/go/issues/63417) | `read` |
| <a id="r22"></a>22 | Node.js 26, module `http2` [link](https://nodejs.org/docs/latest-v26.x/api/http2.html) | `read` |
| <a id="r23"></a>23 | nghttp2 1.68.0, `lib/nghttp2_session.h` [link](https://raw.githubusercontent.com/nghttp2/nghttp2/v1.68.0/lib/nghttp2_session.h) | `read` |
| <a id="r24"></a>24 | nghttp2 1.68.0, `lib/nghttp2_hd.c` [link](https://raw.githubusercontent.com/nghttp2/nghttp2/v1.68.0/lib/nghttp2_hd.c) | `read` |
| <a id="r25"></a>25 | nghttp2 1.68.0, `lib/nghttp2_helper.c` [link](https://raw.githubusercontent.com/nghttp2/nghttp2/v1.68.0/lib/nghttp2_helper.c) | `read` |
| <a id="r26"></a>26 | Meenan, "Optimizing HTTP/2 prioritization with BBR and tcp_notsent_lowat", Cloudflare, 12 October 2018 [link](https://blog.cloudflare.com/http-2-prioritization-with-nginx/) | `read` |
| <a id="r27"></a>27 | Wang, Balasubramanian, Krishnamurthy, Wetherall, "How Speedy is SPDY?", USENIX NSDI 2014 [link](https://www.usenix.org/system/files/conference/nsdi14/nsdi14-paper-wang_xiao_sophia.pdf) | `read` |
| <a id="r28"></a>28 | Kettle, "HTTP/2: The Sequel is Always Worse", PortSwigger, 5 August 2021 [link](https://portswigger.net/research/http2) | `read` |
| <a id="r29"></a>29 | Google, "SPDY: An experimental protocol for a faster web" [link](https://www.chromium.org/spdy/spdy-whitepaper/) | `read` |
| <a id="r30"></a>30 | curl, the man page [link](https://curl.se/docs/manpage.html) | `read` |
| <a id="r31"></a>31 | Linux kernel, "IP Sysctl", entry `tcp_wmem` [link](https://www.kernel.org/doc/html/latest/networking/ip-sysctl.html) | `read` |
| <a id="r32"></a>32 | IETF HTTP Working Group, "HTTP/2 Frequently Asked Questions" [link](https://http2.github.io/faq/) | `read` |
| <a id="r33"></a>33 | Chrome DevTools, "Network features reference" [link](https://developer.chrome.com/docs/devtools/network/reference) | `read` |
| <a id="r34"></a>34 | Calif, report on the HTTP/2 Bomb, 2 June 2026 [link](https://blog.calif.io/p/codex-discovered-a-hidden-http2-bomb) | `read` |
| <a id="r35"></a>35 | CERT/CC, Vulnerability Note VU#885548, 16 July 2026, revised 14 August 2026 [link](https://kb.cert.org/vuls/id/885548) | `read` |
| <a id="r36"></a>36 | AWS, "Troubleshoot NAT gateways" [link](https://docs.aws.amazon.com/vpc/latest/userguide/nat-gateway-troubleshooting.html) | `read` |
| <a id="r37"></a>37 | CERT/CC, Vulnerability Note VU#605641, August 2019 [link](https://kb.cert.org/vuls/id/605641) | `read` |
| <a id="r38"></a>38 | Android Developers, "Optimize network access" [link](https://developer.android.com/develop/connectivity/network-ops/network-access-optimization) | `read` |
| <a id="r39"></a>39 | Mozilla, release notes of Firefox 132 [link](https://www.firefox.com/en-US/firefox/132.0/releasenotes/) | `read` |
