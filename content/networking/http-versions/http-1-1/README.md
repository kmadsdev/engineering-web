<!-- NW-11.51 | deep | M -->
# HTTP/1.1
`NW-11.51` [Networking](../../README.md) › Network Protocols › HTTP Versions · about 59 minutes

HTTP is the language in which browsers and servers talk: one asks for a page or a picture, the other sends it. Version 1.1 writes everything as lines of text, one message directly behind the other on the same connection. So the central question of the protocol isn't what to say, but where one message ends and the next begins. After this page you can read a request byte by byte, say why a page loads over six connections and not one, set the timeouts that prevent a rare and puzzling error, and explain an attack that lives on two programs which count differently.

**Needs**: [Three-Way Handshake](../../tcp/three-way-handshake/README.md), [Sockets & Ports](../../tcp/sockets-ports/README.md). **Leads to**: [HTTP/2](../http-2/README.md), [GET](../../../apis-backend/http-methods/get/README.md), [Range & Chunked Transfers](../../../apis-backend/http-messages/range-chunked-transfers/README.md), [Proxy Servers](../../proxies-cdns/proxy-servers/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 8 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Telegraph Strip</a></td><td>Where one telegram ends when all of them arrive on one strip</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">HTTP Message</a></td><td>The same strip between your browser and a website</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 16 minutes</td></tr>
    <!-- Message Format -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Message Format</h3>
    <h8>What a message looks like</h8></td>
    <td nowrap><code>MF-03</code></td><td><a href="#mf-03">Request & Response Format</a></td><td>What stands in the head, and why the site's name has to be there</td></tr>
    <tr><td nowrap><code>MF-04</code></td><td><a href="#mf-04">Message Body Length</a></td><td>Which of the three rules holds, and what comes first if several apply</td></tr>
    <tr><td nowrap><code>MF-05</code></td><td><a href="#mf-05">Chunked Transfer Encoding</a></td><td>How to send a body whose length nobody knows yet</td></tr>
    <!-- Connections -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Connections</h3>
    <h8>How many, and for how long</h8></td>
    <td nowrap><code>CR-06</code></td><td><a href="#cr-06">Persistent Connections</a></td><td>What the second request on an open connection saves</td></tr>
    <tr><td nowrap><code>CR-07</code></td><td><a href="#cr-07">Parallel Connection Limit</a></td><td>Why a browser opens six connections, and what twelve would bring</td></tr>
    <tr><td nowrap><code>CR-08</code></td><td><a href="#cr-08">Keep-Alive Timeouts</a></td><td>How long an idle connection stays open, and which side has to hang up first</td></tr>
    <tr><td nowrap><code>CR-09</code></td><td><a href="#cr-09">HTTP/1.1 to Backends</a></td><td>When the old version is still right behind the proxy, and when it isn't</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 23 minutes</td></tr>
    <!-- Bytes on the Wire -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Bytes on the Wire</h3>
    <h8>From the head to the last CR LF</h8></td>
    <td nowrap><code>WB-10</code></td><td><a href="#wb-10">HTTP/1.1 Request Bytes</a></td><td>Every byte of GET /photos/42 and of its answer</td></tr>
    <tr><td nowrap><code>WB-11</code></td><td><a href="#wb-11">Header Parsing</a></td><td>How NGINX reads a head and a chunk size, and which limits stop it</td></tr>
    <tr><td nowrap><code>WB-12</code></td><td><a href="#wb-12">Expect: 100-continue</a></td><td>Asking before a large body is sent, and the second that it can cost</td></tr>
    <tr><td nowrap><code>WB-13</code></td><td><a href="#wb-13">Protocol Upgrade (101)</a></td><td>How a connection stops being HTTP, and what a proxy has to do with it</td></tr>
    <tr><td nowrap><code>WB-14</code></td><td><a href="#wb-14">Stale Connection Races</a></td><td>How often a request crosses the server's goodbye, and which requests may be repeated</td></tr>
    <tr><td nowrap><code>WB-15</code></td><td><a href="#wb-15">HTTP Pipelining</a></td><td>Sending the next request before the answer, and why browsers gave it up</td></tr>
    <!-- Request Smuggling -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Request Smuggling</h3>
    <h8>When two parsers disagree</h8></td>
    <td nowrap><code>SM-16</code></td><td><a href="#sm-16">Request Smuggling</a></td><td>How 35 leftover bytes become the start of a stranger's request</td></tr>
    <tr><td nowrap><code>SM-17</code></td><td><a href="#sm-17">CL.TE, TE.CL & CL.0</a></td><td>Which pairs of rules leave something over, and how a parser is led astray</td></tr>
    <tr><td nowrap><code>SM-18</code></td><td><a href="#sm-18">Request Smuggling Defenses</a></td><td>What each cure stops, and what still gets through</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Leftovers in production</h8></td>
    <td nowrap><code>RC-19</code></td><td><a href="#rc-19">PayPal's Login Page (2019)</a></td><td>How one script in a cache could have given away passwords</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">Pingora's Unread Bodies (2025)</a></td><td>How an answer from the cache left a body on the line</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Akamai & Expect (2025)</a></td><td>How two servers of the same company read one request differently</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 10 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From one request to a shared line</h8></td>
    <td nowrap><code>BY-22</code></td><td><a href="#by-22">Server on a Raw Socket</a></td><td>Why one read isn't one message, and how a strip solves it</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Two Parsers in a Row</a></td><td>How Ana gets the wolf, and which check prevents it</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Exercises</a></td><td>Five questions with programs as answers</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-25</code></td><td><a href="#rf-25">Common Misconceptions</a></td><td>What people get wrong, and why</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Formulas & Glossary</a></td><td>The sums and the words of this page in one line each</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
Two telegraph offices, one line and one long strip of paper. No computer needed.

<a id="id-01"></a>
## `ID-01` Telegraph Strip
<!-- The Idea | A scene | Where one telegram ends when all of them arrive on one strip -->
A picture archive takes orders by telegram. In the small office by the harbor, Bruno collects the telegrams of all customers. He taps them, one after the other, over a single line to the head office. There a machine writes them on a strip of paper, and Edith cuts the strip into telegrams and answers each one. Bruno hands the answers out in the order in which the telegrams went in.

![A brass telegraph key and a sounder with two coils, side by side on a polished wooden board](./figures/telegraph.jpg)
*Figure 1: A telegraph key and a sounder. The line carries one sign after the other, and nothing in the wire shows where a message ends. Photo: John Schanlaub, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0), [source](https://commons.wikimedia.org/wiki/File:Wallace_Study-Telegraph.jpg). Scaled down.*

The line stays open all day. Calling the head office anew for each telegram would take longer than the telegram itself. So on Edith's strip one message touches the next, and she has to know where to cut.

![A paper strip with three telegrams that touch each other: a note with three words of text, Ana's order for picture 42 and Ben's order for picture 7. Dashed lines mark the two cuts](./figures/strip.svg)
*Figure 2: Three telegrams on one strip. Edith finds the two cuts only because each telegram says itself where it ends.*

Each telegram begins with a **head**: what is wanted, and by whom. The word STOP ends the head. Ana's order "SEND PICTURE 42 TO ANA STOP" ends there. Others go on: a note for the archive has a text behind its STOP, and that text may hold any words, even another STOP. For the text there are three rules:

![Three strips. The first says 8 words and has eight words of text. The second has pieces of 5, 3 and 0 words. The third ends where the line goes dead](./figures/rules.svg)
*Figure 3: A number in front, pieces with their own numbers, or the end of the line. The second rule is for somebody who starts to send before they know how long it will be.*

The third rule is the weakest. If the line goes dead, was the telegram finished, or did a storm break the wire? That's why it's only good for answers, and only as a last resort.

**Now a crook comes in.** Silas hands Bruno a telegram on which two of the rules stand at once: "8 words", and "in pieces". Nobody has told Bruno and Edith which one counts. Bruno goes by the 8. Edith goes by the pieces.

![Four pictures. Silas hands in a note with two lengths. Bruno counts eight words and is content. Edith sees a first piece of 0 words, ends the note and has seven words left on her strip. Ana's order lands behind these seven words, and she gets a picture of a wolf](./figures/crook.svg)
*Figure 4: Nobody made a mistake by their own rule. But seven of Silas's words are left on the strip, and they become the beginning of Ana's telegram.*

Read the strip in the last picture as Edith does: send picture 13, ignore this remark, to Ana. Ana ordered a cat and gets a wolf. A wrong picture is the friendly version. Silas could just as well have left an order that only Ana may give, such as "throw away all my pictures". Edith would have taken it for Ana's own wish.

**The cure** isn't a better way of guessing. Whoever sees two lengths refuses:

![Three pictures. Bruno refuses the telegram with two lengths. Edith's new rule is to hang up and to throw the strip away when she sees one. Ana's order starts on a clean strip and she gets her cat](./figures/cure.svg)
*Figure 5: Bruno sends it back, and if one ever slips through, Edith ends the call and throws the strip away. No leftover can touch the next customer.*

<a id="id-02"></a>
## `ID-02` HTTP Message
<!-- The Idea |  | The same strip between your browser and a website -->
When you open a web page, your browser sends a short text to a computer far away: give me this. Back comes a short text, and behind it the page. That is HTTP. Between the two there is often a third computer that takes in the messages of thousands of people and passes them on over a few connections. That's Bruno.

In Ana's request below, GET means "give me", and /photos/42 is the name of her cat's picture. HTTP/1.1 is the language and its version. The second line, Host, says which website is meant.

![A browser, a proxy and a server with arrows for request and answer. Below, the bytes between proxy and server: Ana's request, an empty line, and directly behind it the request of the next customer](./figures/computer.svg)
*Figure 6: Ana's order as a computer writes it. The bent arrow is the end of a line. An empty line, two bent arrows in a row, is the STOP.*

| Word | In the telegraph office | What it means |
|---|---|---|
| Request | an order such as "send picture 42" | the message with which a program asks |
| Response | the answer from the head office | the message that comes back |
| Server | Edith | the computer that answers |
| Proxy | Bruno | a computer in between that takes requests in and passes them on |
| Connection | the open line with its strip | a channel between two computers. What goes in at one end comes out at the other, in the same order |
| Header | the head of a telegram, up to STOP | lines at the start that say what is wanted and how long the text is |
| Body | the text behind STOP | the content itself: a page, a picture, a form that somebody filled in |
| Request smuggling | Silas's trick | hiding a second request in the body of a first one |

**Where the picture stops being true.** Telegraph clerks checked each other. A rule of the New Zealand telegraph from 1905 says that an operator who receives 26 words instead of 28 has to signal "26 wds.", and then the two find out which number is right [[1]](#r1). HTTP/1.1 has nothing like it. If two programs disagree about a length, neither tells the other, because neither notices. Edith would also see that a telegram about pictures of wolves, remarks and cats is odd. A program sees only signs, one after the other. And one Bruno sends his telegrams one by one: a real proxy keeps many lines open to the same server, so Silas can't choose whom he hits.

**Where you've met it.** A download that shows no percentage and only "12 MB so far": the server didn't say the length in front, it sends in pieces or until the end. Cloudflare is a company whose computers stand as proxies in front of a large number of websites. Of all requests that it saw in 2025, about three in ten came in version 1 of HTTP, many of them from programs and not from people [[2]](#r2). Behind the front door of websites it's common too, between the companies' own machines.

**In one breath.** HTTP/1.1 sends messages as text, one directly behind the other over an open line, and each message has to say itself where it ends. It can do so with a number in front, with pieces that each carry a number, or by hanging up. If two computers in a row follow different rules for the same message, a stranger can leave something on the line that lands in front of the next person's message.

How exactly does a message state its length, how long should a line stay open, and what does it cost if it doesn't?

# Level 2: How it works
The archive grows. Now it's a website, www.photos.example, that gets 100,000 requests a second instead of one telegram a minute. The words for this level:

- **TCP** is what makes a connection. It cuts what you send into **packets**, small parcels of up to about 1,500 bytes, and delivers the bytes of each direction completely and in order. A **byte** is one sign here, such as a letter.
- **Handshake**: the short exchange with which two computers open a connection.
- **Port**: a number that says which program on a computer is meant. Each new connection of a proxy uses up one of its own ports for a while, and there are only some 28,000 of them toward one server.
- **TLS** encrypts what runs over the connection. HTTP over TLS is HTTPS.
- **Round trip**: the time for a message to get there and for the answer to come back. Opening a connection costs one for TCP's handshake and one more for that of TLS 1.3, the current version.
- **CR LF**: the two bytes that end a line of HTTP, "carriage return" and "line feed". They come from the typewriter: back to the left, one line down.
- **Hex**: counting with 16 digits, 0 to 9 and a to f. Hex 12 is 1 × 16 + 2 = 18.
- **Origin server** or **back end**: the server behind the proxy that has the real data. A **CDN** is a proxy with machines in many cities.
- **Cache**: a store of answers that a proxy can give again without asking the server.
- **Keep-alive**: a connection that stays open for the next request. While nothing runs over it, it's **idle**. When the other side has hung up and this side doesn't know it yet, it's **stale**.
- **Parser**: the part of a program that reads text and finds its structure, here the beginning and the end of each message.
- **RFC**: the standards of the internet are numbered documents called RFC. HTTP/1.1 is in number 9112.

![Ana and Ben each have 6 connections to a proxy. The proxy has connections to two servers, on which the requests of all customers are mixed](./figures/parts.svg)
*Figure 7: Left of the proxy each connection belongs to one person. Right of it, strangers share one. That's why a leftover hurts there.*

This is the way of one request:

1. The browser takes an open connection to the proxy, or opens one.
2. It writes the request: a head, an empty line, and sometimes a body.
3. The proxy reads the head, finds the end of the body, and picks a free connection to a server.
4. The server reads the same bytes, finds the end by its own reading, and answers.
5. The proxy finds the end of the answer and passes it to the browser.
6. Both connections stay open for the next request.

The end of a message is looked for four times: twice for the request, twice for the answer.

## Reference archive
| Parameter | Value | Origin |
|---|---|---|
| Site | www.photos.example, `GET /photos/42` for Ana's cat | set |
| Way of the browser | São Paulo to a proxy in Frankfurt, 200 ms round trip | set |
| Way behind the proxy | 0.5 ms round trip, 5 ms of work per request | set |
| Load | 100,000 requests a second over all proxies | set |
| Page | 30,000 bytes of HTML, then 40 files of 29,250 bytes, 1.2 MB in all | set |
| Opening a connection | 2 round trips: TCP and TLS 1.3 | calc |
| First packets | 10 at once, then twice as many each round trip, 1,448 bytes each | set |
| Browser | 6 connections per host name | Chromium [[3]](#r3) |
| Server closes an idle connection | after 5 s | set |
| Silas's note | head 98 bytes, body 40, of which 35 are the hidden request | calc |

**set** is a value chosen for this page, **calc** is computed here. Loss and the server's working time are left out where the page counts round trips.

<a id="mf-03"></a>
## `MF-03` Request & Response Format
<!-- Message Format | What a message looks like | What stands in the head, and why the site's name has to be there -->
An order says what is wanted, then details, then STOP. HTTP does it in lines. This is Ana's request, whole:

```http
GET /photos/42 HTTP/1.1
Host: www.photos.example
Cookie: user=ana

```

The first line has the **method** (GET means "give me", POST means "take this"), the **path** and the version. The **cookie** is a note that the site gave the browser earlier and gets back with each request. By it the site knows that this is Ana. Each line after it is a **header field**, a name and a value with a colon in between. The empty line ends the head. A GET usually has no body, so here the request is over.

The answer has a status instead of a method, 200 for "here it is", 404 for "there is no such thing". This one is real, from example.com on 23 December 2026. Some of its fields are left out:

```http
HTTP/1.1 200 OK
Date: Wed, 23 Dec 2026 08:04:29 GMT
Content-Type: text/html; charset=utf-8
Transfer-Encoding: chunked
Connection: keep-alive
Server: cloudflare
Last-Modified: Tue, 22 Dec 2026 17:31:19 GMT
Accept-Ranges: bytes
Age: 13432
```

Two of the fields are about the connection and not about the page: `Transfer-Encoding: chunked` says that the body comes in pieces, `Connection: keep-alive` that the line stays open. Such fields are meant for the next computer only. A proxy takes them off and writes its own. All others belong to the page and travel on ([Headers](../../../apis-backend/http-messages/headers/README.md) has the details).

**Host is the one field that must be there.** The connection was made to an address, a number. A thousand sites can live at the same address, and the number doesn't say which one is wanted. So a request of version 1.1 without `Host`, or with two of them, must be answered with 400, "bad request" [[4]](#r4).

<a id="mf-04"></a>
## `MF-04` Message Body Length
<!-- Message Format |  | Which of the three rules holds, and what comes first if several apply -->
Edith's three rules exist in HTTP under the names `Content-Length`, chunked and close. The standard adds what the telegraph office forgot: an order in which they're asked.

```mermaid
flowchart TB
  A["Head is read"] --> B{"Answer that never<br/>has a body?<br/>(HEAD, 1xx, 204, 304)"}
  B -- yes --> Z["Ends at the<br/>empty line"]
  B -- no --> C{"Transfer-Encoding?"}
  C -- "yes, chunked<br/>is last" --> D["Read pieces<br/>until size 0"]
  C -- "yes, but not<br/>chunked last" --> E["Request: refuse, 400<br/>Answer: until close"]
  C -- no --> F{"Content-Length?"}
  F -- "one valid number" --> G["Read that<br/>many bytes"]
  F -- "invalid" --> H["Refuse, close"]
  F -- none --> I["Request: no body<br/>Answer: until close"]
```
*Figure 8: The order of RFC 9112, section 6.3, without one rare case, the method CONNECT, which asks a proxy for a plain line to somewhere else. Transfer-Encoding is asked first, so it wins over Content-Length.*

- **Both at once** is the case of Silas. The standard says that `Transfer-Encoding` wins, that such a message "ought to be handled as an error", and that a server may refuse it. If it answers nevertheless, it must close the connection afterwards. A proxy that passes such a message on must take `Content-Length` out first [[4]](#r4).
- **A request never ends by hanging up.** The server couldn't answer any more. A request with neither field has no body.
- **An answer that ends by hanging up** can't be told from one that broke off. With `Content-Length: 29250` and 20,000 bytes received, the browser knows that something is missing. Without it, it shows half a picture as if that were all.
- **Two different numbers** make a message that can't be read: a server answers 400, a proxy that gets such an answer sends 502, "bad gateway", and both close [[4]](#r4).

**Which one to send?** The number, if you know the length before you start, as with a file on disk. Pieces, if the answer is produced while it's being sent, as with a long report. Libraries and servers choose for you: set one yourself only if you also write the body yourself. A length that you computed in letters and not in bytes is the usual accident: "São" has 3 letters and 4 bytes in UTF-8, the last byte stays on the connection, and the next answer begins with it.

<a id="mf-05"></a>
## `MF-05` Chunked Transfer Encoding
<!-- Message Format |  | How to send a body whose length nobody knows yet -->
Somebody who writes a diary aloud into the telegraph can't say how many words it will have. But for each sentence they can. In HTTP each piece has its size in hex, a line end, the bytes, and another line end:

![The bytes of a chunked body: c, line end, Dear diary, line end, 12, line end, today I saw a cat, line end, 0, line end, line end](./figures/pieces.svg)
*Figure 9: Thirty bytes of text become 46 on the wire. The size 12 isn't twelve: it's hex, so eighteen.*

The size counts only the data, not the line end behind it. After the piece of size 0 there may be more header fields, called **trailers**, for things that are known only at the end, such as a checksum, a number computed from all bytes with which the reader can test whether something was damaged. Then comes an empty line. Both line ends at the end are needed: a server that sends `0` and one CR LF leaves the other side waiting.

Behind a size there may stand **extensions**, as in `5;name=value`. A receiver has to skip those that it doesn't know [[4]](#r4), and still find the exact line end. It's one more place where two programs can cut differently.

The price is small: per piece the size and two line ends, so without extensions 5 to 8 bytes for pieces of up to 65,535 bytes. In return the first piece can leave at once. If a report takes 10 seconds to compute, the reader sees its first lines after the first piece, not after 10 seconds. That holds only if no proxy in between collects the whole answer first. What streams are used for belongs to [Range & Chunked Transfers](../../../apis-backend/http-messages/range-chunked-transfers/README.md).

<a id="cr-06"></a>
## `CR-06` Persistent Connections
<!-- Connections | How many, and for how long | What the second request on an open connection saves -->
Bruno doesn't hang up after each telegram, because calling takes longer than tapping. Between São Paulo and Frankfurt it's the same: a new connection costs 2 round trips, 400 ms, before the request can leave. The request itself costs one more. If n small requests share the connection, each pays 200 + 400 / n milliseconds:

![A falling curve. One request alone costs 600 ms, ten on one connection 240 ms each, and with more it approaches the 200 ms of the round trip](./figures/cost.svg)
*Figure 10: The first ten requests bring nearly the whole gain. Computed by page.py for answers that fit into the first 10 packets, 14,480 bytes.*

By hand for ten: 200 + 400 / 10 = 240 ms instead of 600. That's why connections stay open by default since the first standard of HTTP/1.1, from January 1997 [[5]](#r5). In version 1.0 the server closed after each answer [[27]](#r27), unless both sides had asked for more [[4]](#r4). Whoever wants to end it now sends `Connection: close`.

What an open connection costs is memory on both sides, and a place in the server's table. And it can go stale, which is the subject of [CR-08](#cr-08).

<a id="cr-07"></a>
## `CR-07` Parallel Connection Limit
<!-- Connections |  | Why a browser opens six connections, and what twelve would bring -->
On one line, Edith answers one telegram after the other. A long answer holds up all that wait behind it. So a customer in a hurry uses several lines, and a browser does the same: Chromium opens up to 6 connections per host name, or more exactly per scheme, host and port [[3]](#r3). This is what it brings for the page with 40 files:

![Three waterfalls. On one connection the page takes 8.8 seconds, on two 5.2, on six 2.8. Gray bars at the start of each connection show the time to open it](./figures/waterfall.svg)
*Figure 11: Each blue bar is a file that waits one round trip for its answer. Six lines don't make a file faster, they let six wait at the same time. Computed by page.py.*

```text
$ python3 page.py
30 KB of HTML, then 40 files of 29,250 bytes, round trip 200 ms

connections                round trips   seconds
1, new one for each file           164      32.8
6, new one for each file            32       6.4
1, kept                             44       8.8
2, kept                             26       5.2
6, kept                             14       2.8
12, kept                            11       2.2
...
```

**By hand for six.** Counted in round trips: the first connection opens (2) and gets the HTML in two waves of packets, 10 and 11 (2). At 4 the browser knows the 40 files. Until 8 the first connection brings 4 of them. The five new ones open (2) and bring one file each, again in two waves (2). That's 9 files. The other 31 come six at a time, in 6 round trips. 8 + 6 = 14 round trips, or 2.8 s.

The rows show two savings. Keeping the connections takes the page from 6.4 to 2.8 s with the same six. Using six instead of one takes it from 8.8 to 2.8 s. Real pages lie somewhat above the last number, because files are lost, servers think, and some files are only found when another one has been read.

**Twelve bring less.** The last row shows what happened when sites spread their files over a second name such as img2.photos.example, a trick called **domain sharding**: a browser counts its six per host name, so it opens twelve. In the model that saves 0.6 s. A part of that is lost again, because the browser first has to ask for the address of the second name. The other trick was **bundling**: one large file instead of forty small ones, so there are fewer turns to wait. It has a price too, because one changed line makes the whole bundle travel again. With [HTTP/2](../http-2/README.md), which sends many answers mixed over one connection, sharding does harm: it brings back the extra connections that one was meant to replace.

The first standards asked for restraint: at most 2 connections per user and server [[5]](#r5)[[6]](#r6). The current one names no number.

<a id="cr-08"></a>
## `CR-08` Keep-Alive Timeouts
<!-- Connections |  | How long an idle connection stays open, and which side has to hang up first -->
A line on which nobody taps costs money, so somebody hangs up after a while. It matters who. If the head office hangs up at the very moment Bruno starts to tap, his telegram is lost. If Bruno hangs up himself, nothing of the kind can happen, because he knows it before he taps.

**The rule: the side that sends the requests closes first.** So a server has to wait longer than the proxy in front of it. The defaults don't follow the rule by themselves:

| Program | Role | Closes an idle connection after |
|---|---|---|
| NGINX 1.30, `keepalive_timeout` | server, toward browsers | 75 s [[7]](#r7) |
| NGINX 1.30, `keepalive_timeout` in `upstream` | proxy, toward back ends | 60 s [[8]](#r8) |
| AWS Application Load Balancer, idle timeout | proxy, both sides | 60 s [[9]](#r9) |
| Node.js 26, `keepAliveTimeout` | back end | 5 s, plus a buffer of 1 s (printed by version 26.14.0) |

Read the last three together: a Node.js program behind one of these proxies hangs up long before the proxy does. The result is a rare 502, "bad gateway", that comes without any line in the program's log. AWS recommends an application timeout above its own for exactly this reason [[9]](#r9). Either side can be changed. In NGINX, `upstream` is the name for a group of back ends:

```nginx
upstream photos {
    server 10.20.0.17:8080;
    keepalive 32;              # idle connections kept by each worker process
    keepalive_timeout 4s;      # below the 5 s of the back end
}
```
```js
server.keepAliveTimeout = 65_000;   // ms: or the back end waits longer than the 60 s of the proxy
```

**The usual accident** is an update. Since version 1.29.7, and so in 1.30, NGINX keeps its connections to back ends by default, up to 32 idle ones per worker process, for up to 60 s [[8]](#r8)[[10]](#r10). So it can bring this race into a system where nobody changed a line. Set its timeout below that of the back end.

Older versions have the opposite accident. Before 1.29.7 NGINX spoke HTTP/1.0 to back ends and closed after each request, unless the configuration had `keepalive`, `proxy_http_version 1.1` and an empty `Connection` field [[8]](#r8)[[10]](#r10). If one of the three was missing, everything worked, only with a new connection each time. How often the race really strikes is computed in [WB-14](#wb-14).

<a id="cr-09"></a>
## `CR-09` HTTP/1.1 to Backends
<!-- Connections |  | When the old version is still right behind the proxy, and when it isn't -->
On the long way to the browser, newer versions win clearly. Behind the proxy a round trip takes 0.5 ms instead of 200, and opening a connection hardly hurts. There HTTP/1.1 is often still used, because everything speaks it and a person can read it.

How many connections does that need? One connection carries one request at a time, here for 5 ms of work and 0.5 ms of way. 100,000 requests a second × 0.0055 s = 550 connections busy at the same moment, over all proxies and servers. That's little. With 200 ms of work per request it would be 100,000 × 0.2005 = 20,050.

| Take | When | It loses when |
|---|---|---|
| HTTP/1.1, connections kept | short requests, short way, trusted and strict parsers on both sides | requests are slow, or parsers differ |
| HTTP/1.1, a new connection each time | parsers can't be trusted, few requests | thousands a second: each costs a handshake, and the proxy's [ports](../../tcp/sockets-ports/README.md) run out |
| HTTP/2 | many slow requests at once, answers in both directions, strangers on one connection whose bytes must never run into each other | one lost packet holds up all requests on the connection, or the back end can't do it |

NGINX can speak HTTP/2 to back ends since 1.29.4, but 1.1 is the default [[10]](#r10). The last column of the first row is the reason why some engineers want to be rid of it altogether. What can go wrong when two parsers differ, down to the byte?

# Level 3: Under the hood
The same requests, one byte at a time. The programs named here lie next to the page. One more word: a **buffer** is the piece of memory in which a program keeps bytes that have arrived and aren't used yet. It's Edith's strip. The parser is Edith with her scissors.

<a id="wb-10"></a>
## `WB-10` HTTP/1.1 Request Bytes
<!-- Bytes on the Wire | From the head to the last CR LF | Every byte of GET /photos/42 and of its answer -->
There is no frame around a request and no length in front of it. This is all that Ana's browser writes, 16 bytes per row, in hex on the left and as text on the right. Bytes that aren't signs show as a dot:

```text
$ python3 bytes.py request
0000  47 45 54 20 2f 70 68 6f 74 6f 73 2f 34 32 20 48  GET /photos/42 H
0010  54 54 50 2f 31 2e 31 0d 0a 48 6f 73 74 3a 20 77  TTP/1.1..Host: w
0020  77 77 2e 70 68 6f 74 6f 73 2e 65 78 61 6d 70 6c  ww.photos.exampl
0030  65 0d 0a 43 6f 6f 6b 69 65 3a 20 75 73 65 72 3d  e..Cookie: user=
0040  61 6e 61 0d 0a 0d 0a                             ana....
71 bytes
```

- `47 45 54 20` is "GET" and a space. The spaces around the path divide the line, so a path can't hold one: it's written `%20`.
- `0d 0a` is CR LF, first at position 0x17, which is 23. So the first line has 23 bytes.
- The last four bytes `0d 0a 0d 0a` are the end of the last field and the empty line. A reader has to keep looking for these four, because nothing says in advance how long the head is. The version is written out in each request, 8 bytes that never change.

The answer of the small server from [BY-22](#by-22), whole:

```text
$ python3 bytes.py answer
0000  48 54 54 50 2f 31 2e 31 20 32 30 30 20 4f 4b 0d  HTTP/1.1 200 OK.
0010  0a 43 6f 6e 74 65 6e 74 2d 4c 65 6e 67 74 68 3a  .Content-Length:
0020  20 35 0d 0a 0d 0a 61 20 63 61 74                  5....a cat
43 bytes
```

`35` at position 0x21 is the sign "5", not the number 5. The length is text, and each program turns it into a number by its own code. "+5", "0x5" and "5, 5" are questions that two programs may answer differently. The standard allows digits. For a list of equal numbers such as "5, 5" it lets the receiver choose between refusing it and taking the one number [[4]](#r4).

<a id="wb-11"></a>
## `WB-11` Header Parsing
<!-- Bytes on the Wire |  | How NGINX reads a head and a chunk size, and which limits stop it -->
The machine in the head office knew only the sign under its pen. A parser works the same way: it takes one byte, looks at the state it's in, and goes to the next state. It may stop after any byte and go on when more arrive.

![An old engraving of a telegraph receiver: a reel of paper above, a strip that runs from it past a lever with an electromagnet, beside it a relay, and below a key](./figures/register.jpg)
*Figure 12: Key, relay and the instrument that marks the strip (top left, with the reel). It writes sign after sign and knows nothing of messages. From Popular Science Monthly, volume 9, 1876, unknown author, [public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:PSM_V09_D091_Morse_key_and_register.jpg). Scaled down.*

This is the state of NGINX in which it reads the size of a piece, shortened [[11]](#r11):

```c
case sw_chunk_size:
    if (ctx->size > NGX_MAX_OFF_T_VALUE / 16) goto invalid;
    if (ch >= '0' && ch <= '9') { ctx->size = ctx->size * 16 + (ch - '0'); break; }
    c = (u_char) (ch | 0x20);                    /* C becomes c */
    if (c >= 'a' && c <= 'f') { ctx->size = ctx->size * 16 + (c - 'a' + 10); break; }
```

With the diary's second piece, `31 32 0d 0a`: the byte `31` is "1", so the size is 1. The byte `32` is "2", so the size is 1 × 16 + 2 = 18. The CR ends the number, the LF starts the data, and the next 18 bytes are copied without looking at them.

**The first line is the important one.** Without it a size of 17 hex digits would run over the end of the number and come out small. The parser would cut early, and the rest would be read as a new request. A check against overflow is a check against smuggling.

Because a head has no length in front, a parser needs limits, or a client could send header fields until the memory is full:

| Program | Limit | What the client gets |
|---|---|---|
| NGINX | first buffer 1 KB, then at most 4 of 8 KB. The first line and each field must fit into one | 414 for the first line, 400 for a field [[7]](#r7) |
| Node.js 26 | 16,384 bytes for the whole head (printed by version 26.14.0) | 431 [[25]](#r25) |
| The standard | none. Recommends that everybody handles first lines of 8,000 bytes | [[4]](#r4) |

A cookie that has grown to 9 KB is the usual way to meet such a limit: the site breaks for one user, in one browser, and works after the cookies are deleted.

<a id="wb-12"></a>
## `WB-12` Expect: 100-continue
<!-- Bytes on the Wire |  | Asking before a large body is sent, and the second that it can cost -->
A customer with a telegram of a thousand words asks at the counter first whether it will be taken. HTTP has a field for that:

```http
PUT /films/7 HTTP/1.1
Host: www.photos.example
Content-Length: 2000000000
Expect: 100-continue

```

The client stops after the empty line. The server says `HTTP/1.1 100 Continue`, and the body follows. Or it says 413, "too large", and nothing is sent. Without the question 2 GB would travel for nothing: at 1 Gbit/s that's 2 × 8 = 16 s. The question costs a round trip, 200 ms.

**What goes wrong.** A server may not know the field and stay silent, and the client can't tell silence from distance. So the standard lets it send the body after some time without an answer [[12]](#r12). `curl` asks for bodies above 1 MB and waits 1,000 ms [[13]](#r13). An upload that always takes one second longer than it should has met such a server or proxy.

The field also gives a message a second moment in which its two sides may disagree: is the body coming now, later or never? Two proxies that answered this differently are the case in [RC-21](#rc-21).

<a id="wb-13"></a>
## `WB-13` Protocol Upgrade (101)
<!-- Bytes on the Wire |  | How a connection stops being HTTP, and what a proxy has to do with it -->
Sometimes both sides want to keep the line but not the language. A chat, for example, wants to send in both directions at any time. The client asks, and with status 101 the server agrees. This is the opening of a WebSocket, from its standard [[14]](#r14):

```http
GET /chat HTTP/1.1
Host: server.example.com
Upgrade: websocket
Connection: Upgrade
Sec-WebSocket-Key: dGhlIHNhbXBsZSBub25jZQ==
Sec-WebSocket-Version: 13

HTTP/1.1 101 Switching Protocols
Upgrade: websocket
Connection: Upgrade
Sec-WebSocket-Accept: s3pPLMBiTxaQ9kYGzzhZRbK+xOo=

```

After the empty line of the 101 the connection carries frames of WebSocket and never returns to HTTP. The value of `Accept` proves that the server has understood the question, and didn't just repeat it: it's a hash (SHA-1) of the key and a fixed text. The program computes the same one:

```text
$ python3 bytes.py upgrade
Sec-WebSocket-Accept: s3pPLMBiTxaQ9kYGzzhZRbK+xOo=
```

`Upgrade` is a field for the next computer only, so a proxy takes it off unless it's told otherwise. That's why a chat works in the test without a proxy and fails behind it. And from the 101 on the proxy can only pass bytes along. This connection can't be shared with others any more.

<a id="wb-14"></a>
## `WB-14` Stale Connection Races
<!-- Bytes on the Wire |  | How often a request crosses the server's goodbye, and which requests may be repeated -->
Bruno starts to tap at the moment when Edith hangs up. Each did the right thing, and the telegram is lost. On a network it takes half a round trip until the other side learns of a goodbye:

![Two time lines. The server closes at 0 after five idle seconds. Its FIN needs 250 microseconds to the proxy. At 150 microseconds the proxy sends a request, which arrives at 400, when nobody is there. The server's system answers with RST](./figures/race.svg)
*Figure 13: FIN is TCP's "I'm done", RST its "there is no such connection". The request left 100 µs before the proxy could know.*

A request is lost if it leaves up to half a round trip before the close or up to half a round trip after it. So the dangerous window is as wide as one round trip: 0.5 ms behind the proxy, 200 ms toward the browser. If requests come at random, r per second on one connection, the share that hits the window is r × e^(−r × T) × round trip, with T for the timeout:

```text
$ python3 race.py
proxy to server: closes after 5 s, round trip 0.5 ms
  a request every   0.5 s: 1 in 22,026,466
  a request every     5 s: 1 in 27,183
  a request every    50 s: 1 in 110,517
browser to proxy: closes after 75 s, round trip 200 ms
  a request every   7.5 s: 1 in 825,992
  a request every    75 s: 1 in 1,019
  a request every   750 s: 1 in 4,144
```

By hand for the worst case, one request per timeout: 0.0005 / (5 × 2.718) = 1 in 27,183. Three things follow:

- **The danger is a pause about as long as the timeout.** Much busier connections practically never hit the window. Much quieter ones hit it less often too, because they mostly find the connection already closed. So the error shows when traffic thins out until the pauses come near the timeout, for example at night, and it's hard to repeat.
- **Toward browsers it's 27 times as frequent** in the worst case, because the window is 400 times as wide. The timeout is 15 times as long and takes a part of that back: 400 / 15 = 27. Browsers handle it themselves, by asking again.
- **If the requesting side closes first, the race is gone.** That's the rule of [CR-08](#cr-08).

**May the request simply be sent again?** The sender doesn't know whether the server has read it. Methods that do the same when repeated are safe: GET, HEAD, OPTIONS, PUT, DELETE. A client shouldn't repeat others by itself, and a proxy must not [[12]](#r12). NGINX passes a failed request to the next server, but not a POST, LOCK or PATCH that has already been sent [[15]](#r15). So the lost order of a shop becomes a 502, and the program needs an [idempotency key](../../../apis-backend/correctness-patterns/idempotency/README.md) to try again safely.

**Closing has its own trap.** If a server closes while bytes are still coming in, its system sends an RST, and that can erase an answer which the client hasn't read yet. So servers close only their sending side first, read on for a while, and close then [[4]](#r4). In NGINX this is called `lingering_close` [[7]](#r7).

<a id="wb-15"></a>
## `WB-15` HTTP Pipelining
<!-- Bytes on the Wire |  | Sending the next request before the answer, and why browsers gave it up -->
Bruno could tap ten telegrams without waiting for the first answer. HTTP/1.1 allows that. Three small requests one after the other take 3 × 200 = 600 ms, sent together 200 ms. The server in [BY-22](#by-22) already does it, by accident: it reads what lies on the strip.

But the answers have to come in the order of the requests, because nothing in an answer says to which question it belongs. If the first one takes 2 seconds, two finished answers wait behind it. This is [head-of-line blocking](../../tcp/head-of-line-blocking/README.md). If the connection breaks, the client doesn't know which of the three were done. And broken servers and proxies on the way could mix up the answers. Chrome had a switch for it and removed it, because of crashes, of blocking and of servers that couldn't cope [[16]](#r16).

```mermaid
sequenceDiagram
  participant P as Client
  participant S as Server
  P->>S: GET 1, GET 2, GET 3
  Note over S: 1 takes 2 s,<br/>2 and 3 are ready
  S->>P: answer 1 (after 2 s)
  S->>P: answer 2
  S->>P: answer 3
```
*Figure 14: Two finished answers wait behind a slow one, because only the order says whose they are.*

What's left is the lesson that shaped [HTTP/2](../http-2/README.md): give each request a number, and send the length of every piece in a fixed place in front of it.

<a id="sm-16"></a>
## `SM-16` Request Smuggling
<!-- Request Smuggling | When two parsers disagree | How 35 leftover bytes become the start of a stranger's request -->
Silas's telegram again, now as he sends it. The proxy goes by `Content-Length`, the server by the pieces:

```http
POST /notes HTTP/1.1
Host: www.photos.example
Content-Length: 40
Transfer-Encoding: chunked

0

GET /photos/13 HTTP/1.1
X-Ignore: 
```

The body begins at the `0`. A word of the scene is five bytes here: the 8 words are 40 bytes, the word "0" is `0` with two line ends, and the 7 words left over are 35 bytes. By hand: `GET /photos/13 HTTP/1.1` and its line end are 25, `X-Ignore: ` with its space is 10. There's no line end behind it. That's the trick: the line is still open.

![Slow motion in eleven steps. Silas's 138 bytes reach the server, which reads 98 bytes of head and 5 bytes of body. 35 bytes stay in its buffer. Ana's 71 bytes land behind them, and the server reads both as one request for picture 13](./figures/smuggled.svg)
*Figure 15: The four pictures of the telegraph office with their bytes and times. The leftover waits for 35 ms in a buffer that no log shows.*

| Time | What happens | In the server's buffer |
|---:|---|---:|
| 0 ms | Silas's note is complete at the proxy: head 98, body 40 bytes | |
| 0.25 ms | all of it reaches the server | 138 bytes |
| 0.25 ms | the server reads the head and goes by the pieces | 40 |
| 0.25 ms | the first piece has the size 0, the note is over | 35 |
| 5.25 ms | the server answers the note | 35 |
| 5.5 ms | the proxy gives the answer to Silas. The connection is free | 35 |
| 40 ms | Ana's request is at the proxy, 71 bytes | 35 |
| 40.25 ms | it lands behind the leftover | 106 |
| 40.25 ms | the server reads one head to the empty line: `GET /photos/13` | 0 |
| 45.25 ms | it answers with the wolf | 0 |
| 45.5 ms | the proxy takes the next answer on the line for Ana's | 0 |

What the server believes to have read:

```http
GET /photos/13 HTTP/1.1
X-Ignore: GET /photos/42 HTTP/1.1
Host: www.photos.example
Cookie: user=ana

```

The field swallows Ana's first line. Her other lines still count, **with her cookie**. So Silas can have things done in her name. He can also reach paths that the proxy would have refused, because the proxy never saw a second request. And if there's a cache in the proxy, the wolf is stored under the address of the cat, and everybody gets it until the entry ends.

**It gets worse if the leftover is a whole request.** Then the server sends one answer too many, and from then on each customer gets the answer to the question before. Silas only has to ask something himself to receive somebody else's page, with whatever secret stands on it. This is called response queue poisoning, and [exercise 2](#by-24) shows it. At GitLab, on a page with little traffic, it took Kettle 27,000 requests until he held somebody else's answer [[17]](#r17).

The times are set: 0.25 ms from proxy to server, 5 ms of work, Ana 40 ms after Silas. `slowrun.py` runs the same bytes through the parsers of [BY-22](#by-22) and prints the buffer after each step. With other people's requests in between, somebody else is hit. Silas repeats it until it fits.

<a id="sm-17"></a>
## `SM-17` CL.TE, TE.CL & CL.0
<!-- Request Smuggling |  | Which pairs of rules leave something over, and how a parser is led astray -->
Any two different answers to "how long is it?" will do. The names say first by what the front goes, then the back:

| Name | The front reads | The back reads | What's left over |
|---|---|---|---|
| CL.TE | the number | the pieces | what stands behind the piece of size 0. Silas's case |
| TE.CL | the pieces | the number | what the number doesn't cover ([exercise 2](#by-24)) |
| TE.TE | both know pieces, but one is made to overlook the field | | as in one of the two rows above |
| CL.0 | the number | nothing, it takes the request for one without a body | the whole body ([exercise 4](#by-24)) |
| 0.CL | nothing | the number | the other way round: the back waits for bytes that the front never sends |

**0.CL** was thought to be harmless for years. The server waits for a body, the proxy for an answer, and both hang until a timeout. In 2025 James Kettle showed a way out: find an address that the server answers without waiting for the body. Then the next request is taken for the missing body [[17]](#r17).

**How is a field made invisible?** By writing it so that one parser is generous and the other isn't:

| Written as | A generous parser | A strict one |
|---|---|---|
| `Transfer-Encoding : chunked`, space before the colon | takes it | the standard: a server must answer 400 |
| `Transfer-Encoding:` and `chunked` on the next line, which starts with a space | joins the lines, an old rule called line folding | refuses, or sees an empty value |
| LF without CR as the end of a line | accepts it, which the standard allows for the head | in a chunked body: NGINX refuses since 1.29.4 [[10]](#r10) |
| two `Content-Length` with different numbers | takes the first or the last | refuses |

"Be generous in what you accept" was good advice for one receiver. With two in a row, each piece of generosity that only one of them has is a place to hide something. The parser of Node.js has switches for old, sloppy clients, and its documentation warns at each that they open the door to smuggling [[18]](#r18).

The attack was described in 2005 [[19]](#r19). For most of the years until 2019 hardly anybody cared, then Kettle showed it on large sites [[20]](#r20), and it has produced new kinds nearly every year since.

<a id="sm-18"></a>
## `SM-18` Request Smuggling Defenses
<!-- Request Smuggling |  | What each cure stops, and what still gets through -->
Bruno could refuse, Edith could refuse, or each customer could have a line of their own. Sorted by how much each one stops:

| Cure | What it stops | What still gets through |
|---|---|---|
| **HTTP/2 to the back end** | nearly all: each piece has its length in a fixed place in front, in one way only | whatever turns it back into 1.1 further behind. HTTP/2 only toward the browser makes it worse [[17]](#r17): it has its own way to state a length, and the front must turn that into `Content-Length` or pieces. If it copies a length that the client claimed, the back end gets one that doesn't fit |
| **No shared connection** behind the proxy | that a stranger is hit | requests that bypass the proxy's rules. Costs a new connection per request |
| **Rewrite** at the front: read the request into fields, write a new one with exactly one length | all disagreements about what the client wrote | mistakes of the front itself, as in [RC-20](#rc-20) |
| **Refuse** at both: two lengths, spaces before a colon, folded lines, a body on GET or HEAD | the known ways of writing | the next way, which nobody knows yet |
| **Read the body or close**: no answer leaves the connection open while a body lies unread | CL.0 | all others |

This is how NGINX refuses two lengths [[21]](#r21). The message has the level `info`, below `error`, from which on the log records by default [[26]](#r26):

```c
if (r->headers_in.content_length) {
    ngx_log_error(NGX_LOG_INFO, r->connection->log, 0,
                  "client sent \"Content-Length\" and "
                  "\"Transfer-Encoding\" headers at the same time");
    ngx_http_finalize_request(r, NGX_HTTP_BAD_REQUEST);
```

It has one more guard on the other side: if bytes arrive on an idle connection to a back end, without a question having been asked, it closes the connection [[22]](#r22). An answer too many can't wait there for the next customer. One that comes in the same moment as the question still can.

**Filters that look for suspicious text** help against the known forms only. Kettle's advice for those who have to stay with HTTP/1.1 is to switch on all normalization at the front and all validation at the back, to avoid rare servers, and to scan regularly [[17]](#r17). His article from August 2025 says that NGINX can't speak HTTP/2 to back ends. Since version 1.29.4 of December 2025 it can [[10]](#r10).

<a id="rc-19"></a>
## `RC-19` PayPal's Login Page (2019)
<!-- Real Cases | Leftovers in production | How one script in a cache could have given away passwords -->
**What was seen.** Nothing by the public. James Kettle, a researcher, tested companies that pay for reported holes. He could replace a script that PayPal's login page used, for its visitors too. Two more steps around the browser's protections, and he could have read the password of everybody who logged in with Safari or Internet Explorer [[20]](#r20).

**What happened inside.** This is his request, from the article:

```http
POST /webstatic/r/fb/fb-all-prod.pp2.min.js HTTP/1.1
Host: c.paypal.com
Content-Length: 61
Transfer-Encoding: chunked

0

GET /webstatic HTTP/1.1
Host: skeletonscribe.net?
X: X
```

Count the body: `0` with two line ends 5, the GET line 25, the Host line 27, `X: X` 4. Together 61, the number in the head. So the front, the CDN Akamai, went by the number and passed on everything, and the server behind it went by the pieces. It's CL.TE, the kind of Silas's trick. The article doesn't name the kind, but the other order would leave nothing over: the number covers the whole body. The next request for the script was answered with a redirect to the researcher's host, and a cache stored that answer under the address of the script. Whose cache it was, the article doesn't say. From then on it wasn't one stranger who was hit, but everybody.

**The cause**: two lengths in one message, and two programs that each took another one.

**What was changed.** First, Akamai was configured to refuse requests with `Transfer-Encoding: chunked`. Kettle then wrote the field over two lines. Akamai no longer recognized it, let it pass, and the login page was open again. PayPal then made "a more robust fix", which the article doesn't describe, and paid 20,000 dollars for the second report.

```mermaid
sequenceDiagram
  participant K as Researcher
  participant A as Front: Akamai<br/>(number)
  participant P as Server behind<br/>(pieces)
  participant V as Visitors
  K->>A: POST with 61 bytes<br/>and two lengths
  A->>P: all 61 bytes
  Note over P: 56 bytes left over
  A->>P: GET script
  P->>A: 302, go to<br/>another host
  Note over A,P: a cache on the way stores<br/>the 302 as the script
  V->>A: GET script
  A->>V: 302 from the cache
```
*Figure 16: The leftover has 61 − 5 = 56 bytes. With a cache, one hit is enough for all later visitors. The article doesn't say which machine held it, so the note spans both.*

In the telegraph office: the wrong picture was pinned to the wall, and handed to all who asked for the cat.

<a id="rc-20"></a>
## `RC-20` Pingora's Unread Bodies (2025)
<!-- Real Cases |  | How an answer from the cache left a body on the line -->
**What was seen.** On 11 April 2025 at 09:20 UTC a researcher reported to Cloudflare that visitors of its customers' sites could be made to send requests to the researcher's own server, which then learned the addresses that they had wanted to visit. It concerned the free plan, where a new component was just being rolled out to a part of the traffic. Cloudflare's investigation found no evidence that the hole was being exploited [[23]](#r23).

**What happened inside.** The component was built on Pingora, Cloudflare's own proxy framework. Normally Pingora reads the body of a request to its end, or doesn't use the connection again. With caching switched on this step was skipped if the answer came from the cache. The answer went out, and the body stayed on the line:

![Two rows of bytes. Above: a request with a body, then the victim's request. Below: the proxy cuts before the body, and body and victim's request have become one request](./figures/pingora.svg)
*Figure 17: Nobody read a length wrongly here. The proxy knew it, answered, and forgot to take the body off. The example is Cloudflare's, shortened.*

The leftover named another host in its `Host` field. Some origin servers answer an unknown host with a redirect to it, and so the visitor's browser went there.

**The cause**: a shortcut (answer from the cache) that jumped over a duty (read the body). By the names of [SM-17](#sm-17) it's CL.0, in a single program.

**What was changed.** On 12 April at 06:44 UTC, 21 hours and 24 minutes after the report, Cloudflare took the component out of the traffic. A corrected version was ready by 19 April, 01:56 UTC, before any traffic came back, and what lay in the component's cache was thrown away. Whoever uses Pingora with caching needs version 0.5.0 or later. The number is CVE-2025-4366.

In the telegraph office: Edith recognized the order from the head, handed the picture over, and left the rest of the telegram on the strip.

<a id="rc-21"></a>
## `RC-21` Akamai & Expect (2025)
<!-- Real Cases |  | How two servers of the same company read one request differently -->
**What was seen.** James Kettle and other researchers sent OPTIONS requests, a method that only asks what is possible, to auth.lastpass.com. The next visitor of that address got the page of a British television company, chosen by them. They soon found that many sites behind the CDN of Akamai were affected [[17]](#r17).

```http
OPTIONS /anything HTTP/1.1
Host: auth.lastpass.com
Expect:
 100-continue
Content-Length: 39

GET / HTTP/1.1
Host: www.sky.com
X: X
```

**What happened inside**, as Akamai tells it [[24]](#r24): two of its own servers lie on the way. The value of `Expect` stands on a second line, the old line folding. The first server joined the lines correctly before it passed the request on, but didn't act on the field itself. A second mistake concerned only OPTIONS: a body with this method might not be passed on correctly. Together they made the two servers disagree about where the request ended.

```mermaid
sequenceDiagram
  participant K as Researcher
  participant E as Akamai,<br/>first server
  participant F as Akamai,<br/>second server
  participant V as Next visitor
  K->>E: OPTIONS, folded Expect,<br/>39 bytes of body
  Note over E: joins the lines,<br/>ignores Expect
  E->>F: request, body<br/>handled wrongly
  Note over F: the body looks like<br/>a new request
  V->>E: GET /anything
  E->>F: GET /anything
  F->>E: answer to the<br/>hidden GET
  E->>V: taken for the<br/>answer to /anything
```
*Figure 18: Two mistakes that did harm together. The body has 16 + 19 + 4 = 39 bytes, as the head says. Which server did what with the body in detail isn't public.*

**The cause**: two defects that only a rare method, a rare field and a rare way of writing brought together in one request.

**What was changed.** Akamai fixed it on its whole platform. The report came in March 2025, both sides published on 6 August. Akamai writes that it "quickly resolved" the matter. Kettle writes that some customers got a quick fix and that the full one took 65 days. Akamai paid 9,000 dollars, and the number is CVE-2025-32094.

In the telegraph office: Bruno and Edith work for the same company, were trained from the same book, and still cut differently.

# Build your own
A server, then its strip, then the two clerks who disagree. Everything runs on your own computer, with Python 3.9 or later and nothing else. Save each step as its own file, `step1.py` to `step5.py`, all in one folder: the later ones use the earlier ones.

<a id="by-22"></a>
## `BY-22` Server on a Raw Socket
<!-- Build Your Own | From one request to a shared line | Why one read isn't one message, and how a strip solves it -->
**Step 1: answer one request and hang up.** The smallest server takes what has arrived for a request. A **socket** is the end of a connection inside a program: `recv` reads from it, `sendall` writes to it. A **thread** is a part of a program that runs beside the others, here one per connection.

```python
# Step 1: a server that answers one request and hangs up.
# Run: python3 step1.py
import socket, threading

PICTURES = {"/photos/42": b"a cat", "/photos/13": b"a wolf"}

def answer(status, body):
    return f"HTTP/1.1 {status}\r\nContent-Length: {len(body)}\r\n\r\n".encode() + body

def picture(path):
    if path in PICTURES:
        return answer("200 OK", PICTURES[path])
    return answer("404 Not Found", b"no " + path.encode())

def start(handle):                              # a free port, one thread per connection
    listener = socket.create_server(("127.0.0.1", 0))
    def loop():
        while True:
            conn = listener.accept()[0]
            threading.Thread(target=handle, args=(conn,), daemon=True).start()
    threading.Thread(target=loop, daemon=True).start()
    return listener.getsockname()

def handle(conn):
    data = conn.recv(65536)                     # whatever has arrived so far
    path = data.split()[1].decode()             # GET /photos/42 HTTP/1.1
    conn.sendall(picture(path))
    conn.close()

def ask(address, first, rest=b""):
    conn = socket.create_connection(address)
    conn.sendall(first)
    reply = conn.recv(65536)                    # wait for the answer, then send the rest
    if rest:
        conn.sendall(rest)
    conn.close()
    return reply

if __name__ == "__main__":
    server = start(handle)
    request = b"GET /photos/42 HTTP/1.1\r\nHost: www.photos.example\r\n\r\n"
    print("all at once: ", ask(server, request))
    print("in two parts:", ask(server, request[:12], request[12:]))
```
```text
$ python3 step1.py
all at once:  b'HTTP/1.1 200 OK\r\nContent-Length: 5\r\n\r\na cat'
in two parts: b'HTTP/1.1 404 Not Found\r\nContent-Length: 11\r\n\r\nno /photos/'
```

The first line works. In the second, the same request comes in two parts, as it can on any network, and the server answers after the first one: it looked for `/photos/`. **TCP delivers bytes, not messages.** One `recv` is a cut of the scissors wherever the paper happens to end.

**Step 2: a strip.** Now the server keeps what has arrived and cuts only when a whole piece is there: up to a mark, or a number of bytes. With that it can stay on the line. It's strict from the start. A length is made of digits only, and the same length field twice is refused. So are a space before the colon, a folded line, and a CR or LF that stands alone.

```python
# Step 2: keep what has arrived, cut off one message at a time, stay on the line.
# Run: python3 step2.py
import socket
from step1 import answer, picture, start

class Strip:                                    # bytes that have arrived and aren't used yet
    def __init__(self, conn):
        self.conn, self.left = conn, b""

    def more(self):
        data = self.conn.recv(65536)
        if not data:
            raise EOFError                      # the other side has hung up
        self.left += data

    def until(self, mark):                      # cut after a mark, such as an empty line
        while mark not in self.left:
            self.more()
        part, self.left = self.left.split(mark, 1)
        return part

    def take(self, n):                          # cut off exactly n bytes
        while len(self.left) < n:
            self.more()
        part, self.left = self.left[:n], self.left[n:]
        return part

def lines(data):                                # CR LF ends a line, neither may stand alone
    parts = data.decode("latin-1").split("\r\n")
    if any("\r" in part or "\n" in part for part in parts):
        raise ValueError("400 Bad Request: CR or LF alone")
    return parts

def read_head(strip):
    first, *rest = lines(strip.until(b"\r\n\r\n"))
    fields = {}
    for line in rest:
        name, colon, value = line.partition(":")
        if not colon or not name or " " in name or "\t" in name:    # "Name : x", or a folded line
            raise ValueError(f"400 Bad Request: {line!r} is no field")
        name = name.lower()
        if name in fields and name in ("content-length", "transfer-encoding"):
            raise ValueError(f"400 Bad Request: {name} twice")
        fields[name] = value.strip(" \t")
    return first, fields

def number(text, digits, base):                 # int() alone would also take "+5", "-5" and "1_0"
    if not text or set(text) - set(digits):
        raise ValueError(f"400 Bad Request: {text!r} is no length")
    return int(text, base)

def by_length(strip, fields):                   # rule 1: the number stands in front
    return strip.take(number(fields.get("content-length", "0"), "0123456789", 10))

def server(read_body, log):
    def handle(conn):
        strip = Strip(conn)
        try:
            while True:                         # one connection, many requests
                first, fields = read_head(strip)
                method, path, version = first.split(" ")
                body = read_body(strip, fields)
                log.append((first, fields, body))
                conn.sendall(picture(path) if method == "GET" else answer("200 OK", b"noted"))
        except ValueError as error:             # can't be read for sure: refuse and hang up
            conn.sendall(answer("400 Bad Request", str(error).encode()))
            conn.close()
        except (EOFError, OSError):             # nobody is there any more
            conn.close()
    return start(handle)

if __name__ == "__main__":
    log = []
    conn = socket.create_connection(server(by_length, log))
    requests = (b"POST /notes HTTP/1.1\r\nContent-Length: 5\r\n\r\nhello"
                b"GET /photos/42 HTTP/1.1\r\nHost: www.photos.example\r\n\r\n")
    for i in range(len(requests)):              # one byte at a time, as badly as it can come
        conn.sendall(requests[i:i + 1])
    answers = Strip(conn)
    for _ in range(2):
        first, fields = read_head(answers)      # answers are cut by the same rules
        print(first, by_length(answers, fields))
    print("the server read:", [(entry[0], entry[2]) for entry in log])
```
```text
$ python3 step2.py
HTTP/1.1 200 OK b'noted'
HTTP/1.1 200 OK b'a cat'
the server read: [('POST /notes HTTP/1.1', b'hello'), ('GET /photos/42 HTTP/1.1', b'')]
```

Two requests arrive one byte at a time and without a pause between them, and the server still finds both. The client reads the answers with the same functions. What it does here, sending the second request before the first answer is read, is pipelining ([WB-15](#wb-15)).

**Step 3: bodies in pieces.** The second rule asks for `Transfer-Encoding` first and falls back to the number, in the order of [MF-04](#mf-04). It skips extensions behind a size. It refuses a coding that it doesn't know, and a piece that isn't followed by its line end.

```python
# Step 3: bodies in pieces, for a sender that doesn't know the length yet.
# Run: python3 step3.py
import socket
from step2 import Strip, by_length, lines, number, read_head, server

def by_pieces(strip, fields):                   # rule 2: each piece brings its own number
    if "transfer-encoding" not in fields:
        return by_length(strip, fields)
    if fields["transfer-encoding"].lower() != "chunked":        # don't guess, refuse
        raise ValueError("400 Bad Request: unknown coding")
    body = b""
    while True:
        line = lines(strip.until(b"\r\n"))[0]
        size = number(line.split(";")[0].rstrip(" \t"), "0123456789abcdefABCDEF", 16)  # hex, extensions ignored
        if size == 0:
            while lines(strip.until(b"\r\n"))[0]:         # fields may follow, then an empty line
                pass
            return body
        body += strip.take(size)
        if strip.take(2) != b"\r\n":            # the line end behind each piece
            raise ValueError("400 Bad Request: piece longer than its size")

def in_pieces(parts):
    return b"".join(b"%x\r\n%s\r\n" % (len(p), p) for p in parts) + b"0\r\n\r\n"

if __name__ == "__main__":
    log = []
    conn = socket.create_connection(server(by_pieces, log))
    body = in_pieces([b"Dear diary, ", b"today I saw a cat."])
    print("on the wire:    ", body)
    conn.sendall(b"POST /notes HTTP/1.1\r\nTransfer-Encoding: chunked\r\n\r\n" + body)
    answers = Strip(conn)
    first, fields = read_head(answers)
    print("answer:         ", first, by_length(answers, fields))
    print("the server read:", log[0][2])
```
```text
$ python3 step3.py
on the wire:     b'c\r\nDear diary, \r\n12\r\ntoday I saw a cat.\r\n0\r\n\r\n'
answer:          HTTP/1.1 200 OK b'noted'
the server read: b'Dear diary, today I saw a cat.'
```

Compare the first line of the output with Figure 9.

<a id="by-23"></a>
## `BY-23` Two Parsers in a Row
<!-- Build Your Own |  | How Ana gets the wolf, and which check prevents it -->
**Step 4: break it.** In front of the server comes a proxy with a single line to it. Each program is correct by its own rule. The proxy uses `by_length` from step 2, the server `by_pieces` from step 3.

```python
# Step 4: a proxy that cuts by one rule, in front of a server that cuts by the other.
# Run: python3 step4.py
import socket, threading
from step2 import Strip, by_length, read_head, server
from step3 import by_pieces

HOST = "Host: www.photos.example\r\n"
ANA = ("GET /photos/42 HTTP/1.1\r\n" + HOST + "Cookie: user=ana\r\n\r\n").encode()
LEFTOVER = b"GET /photos/13 HTTP/1.1\r\nX-Ignore: "
SILAS = ("POST /notes HTTP/1.1\r\n" + HOST + "Content-Length: 40\r\n"
         "Transfer-Encoding: chunked\r\n\r\n0\r\n\r\n").encode() + LEFTOVER

def proxy(backend, read_body):                  # everybody shares one line to the server
    line = Strip(socket.create_connection(backend))
    lock = threading.Lock()
    def forward(request):                       # one request in, one answer out
        customer = Strip(None)
        customer.left = request
        first, fields = read_head(customer)
        read_body(customer, fields)             # find the end by the proxy's own rule
        message = request[:len(request) - len(customer.left)]
        with lock:
            line.conn.sendall(message)          # passed on unchanged
            first, fields = read_head(line)
            return first, by_length(line, fields)
    return forward

if __name__ == "__main__":
    log = []
    send = proxy(server(by_pieces, log), by_length)
    print("Silas gets", send(SILAS))
    print("Ana gets  ", send(ANA))
    for first, fields, body in log:
        print("the server read:", first, fields)
```
```text
$ python3 step4.py
Silas gets ('HTTP/1.1 200 OK', b'noted')
Ana gets   ('HTTP/1.1 200 OK', b'a wolf')
the server read: POST /notes HTTP/1.1 {'host': 'www.photos.example', 'content-length': '40', 'transfer-encoding': 'chunked'}
the server read: GET /photos/13 HTTP/1.1 {'x-ignore': 'GET /photos/42 HTTP/1.1', 'host': 'www.photos.example', 'cookie': 'user=ana'}
```

That's Figure 15 in a real run. Look at the last line: the server read a request for the wolf, with Ana's cookie, and her own first line is the value of `x-ignore`.

**Step 5: refuse.** The proxy doesn't decide which length is right. It doesn't take the message at all, before a single byte goes to the server. It now knows both rules (`by_pieces` falls back to the number), so an honest note in pieces gets through whole.

```python
# Step 5: refuse a request that states its length twice.
# Run: python3 step5.py
from step2 import server
from step3 import by_pieces
from step4 import ANA, SILAS, proxy

def strict(read_body):
    def read(strip, fields):
        if "content-length" in fields and "transfer-encoding" in fields:
            raise ValueError("400 Bad Request: two lengths")
        return read_body(strip, fields)
    return read

if __name__ == "__main__":
    log = []
    send = proxy(server(by_pieces, log), strict(by_pieces))
    twice = SILAS.replace(b"Transfer-Encoding: chunked", b"Content-Length: 5")
    for name, request in (("Silas", SILAS), ("Silas", twice), ("Ana", ANA)):
        try:
            print(name, "gets", send(request))
        except ValueError as error:
            print(name, "gets", error)
    print("the server read:", [first for first, fields, body in log])
```
```text
$ python3 step5.py
Silas gets 400 Bad Request: two lengths
Silas gets 400 Bad Request: content-length twice
Ana gets ('HTTP/1.1 200 OK', b'a cat')
the server read: ['GET /photos/42 HTTP/1.1']
```

Silas's second try carries two `Content-Length`, and `read_head` from step 2 refuses it. The server has read one request, Ana's. A real proxy also closes Silas's connection, because it doesn't know where his next request would begin. And it needs what is left out here: limits for the size of a head and a body, a time limit for a sender who stops in the middle, and the check for `Host`.

<a id="by-24"></a>
## `BY-24` Exercises
<!-- Build Your Own |  | Five questions with programs as answers -->
1. How many bytes does the diary of step 3 take on the wire if it's sent in one piece instead of two?
2. Swap the rules: the proxy goes by the pieces, the server by the number. Write a note with which Ana gets the wolf again. What happens to Ben, who comes after her?
3. Let Silas get Ana's cookie. The site has a function that writes down notes, and Silas can read his own.
4. Give the server a rule that forgets the bodies of requests, as Pingora did after a cache hit. Attack it without `Transfer-Encoding`. Then repair it.
5. How long does the page of Figure 11 take for somebody who lives near the proxy, with a round trip of 20 ms?

<details><summary>Answers</summary>

**1.** 41 instead of 46. The 30 bytes need `1e` (hex for 30) and two line ends, 6 bytes, and the end of 5 bytes. The second piece cost 5 more.

```text
$ python3 answers.py 1
30 bytes of text, 46 on the wire in 2 pieces, 41 in 1
```

**2.** The number covers only the size of the first piece, `2e` and its line end, 4 bytes. What follows is a complete request for the wolf, whose own body of 7 bytes takes up the rest of the pieces. The server answers it at once. So there's one answer too many on the line, and from now on everybody gets the answer to the question before: Ana the wolf, Ben Ana's cat.

```text
$ python3 answers.py 2
Silas gets b'noted'
Ana gets b'a wolf'
Ben gets b'a cat'
```

**3.** The leftover is a second note, with a `Content-Length` as long as Ana's request, 71 bytes. The server waits for the text of the note and takes Ana's request for it, cookie and all. She gets "noted".

```text
$ python3 answers.py 3
Ana gets b'noted'
the server noted: b'GET /photos/42 HTTP/1.1\r\nHost: www.photos.example\r\nCookie: user=ana\r\n\r\n'
```

**4.** The body is the hidden request, and `Content-Length: 35` is honest. The forgetful server leaves it lying. The repair is to read the body before the next head, also if the answer doesn't need it.

```text
$ python3 answers.py 4
body forgotten: Ana gets b'a wolf'
body read:      Ana gets b'a cat'
```

The program with these four answers:

```python
# The answers to the exercises. Run: python3 answers.py 1 (or 2, 3, 4)
import sys
from step2 import by_length, server
from step3 import by_pieces, in_pieces
from step4 import ANA, HOST, LEFTOVER, proxy

def note(extra, body):                          # a request to write something down
    return ("POST /notes HTTP/1.1\r\n" + HOST + extra + "\r\n").encode() + body

def one():
    parts = [b"Dear diary, ", b"today I saw a cat."]
    print(sum(map(len, parts)), "bytes of text,", len(in_pieces(parts)), "on the wire in 2 pieces,",
          len(in_pieces([b"".join(parts)])), "in 1")

def two():                                      # the clerks swap their rules
    hidden = b"GET /photos/13 HTTP/1.1\r\nContent-Length: 7\r\n\r\n"
    body = in_pieces([hidden])                  # "2e CR LF", the hidden request, 7 bytes of rest
    silas = note("Content-Length: 4\r\nTransfer-Encoding: chunked\r\n", body)
    send = proxy(server(by_length, []), by_pieces)
    ben = ANA.replace(b"/42", b"/7").replace(b"ana", b"ben")
    for name, request in (("Silas", silas), ("Ana", ANA), ("Ben", ben)):
        print(name, "gets", send(request)[1])

def three():                                    # the leftover is a note that swallows Ana's request
    start = b"POST /notes HTTP/1.1\r\nContent-Length: %d\r\n\r\n" % len(ANA)
    body = b"0\r\n\r\n" + start
    silas = note(f"Content-Length: {len(body)}\r\nTransfer-Encoding: chunked\r\n", body)
    log = []
    send = proxy(server(by_pieces, log), by_length)
    send(silas)
    print("Ana gets", send(ANA)[1])
    print("the server noted:", log[1][2])

def four():                                     # a server that answers before it has read the body
    silas = (f"GET /photos/42 HTTP/1.1\r\n{HOST}Content-Length: {len(LEFTOVER)}\r\n\r\n").encode() + LEFTOVER
    lazy = lambda strip, fields: b""
    for name, rule in (("body forgotten:", lazy), ("body read:     ", by_length)):
        send = proxy(server(rule, []), by_length)
        send(silas)
        print(name, "Ana gets", send(ANA)[1])

if __name__ == "__main__":
    [one, two, three, four][int(sys.argv[1]) - 1]()
```

**5.** A tenth: 0.28 s on six connections, because the model counts only round trips. The program rounds to 0.3. For somebody that near, the time that the servers think and the speed of the line matter more.

```text
$ python3 page.py 20
30 KB of HTML, then 40 files of 29,250 bytes, round trip 20 ms

connections                round trips   seconds
1, new one for each file           164       3.3
6, new one for each file            32       0.6
1, kept                             44       0.9
2, kept                             26       0.5
6, kept                             14       0.3
12, kept                            11       0.2
...
```

</details>

The page's other programs: `python3 page.py` prints the tables of [CR-06](#cr-06) and [CR-07](#cr-07), `race.py` the shares of [WB-14](#wb-14), `slowrun.py` the slow motion, and `bytes.py pieces` the diary in hex.

# Reference
Look it up.

<a id="rf-25"></a>
## `RF-25` Common Misconceptions
<!-- Reference | Look it up | What people get wrong, and why -->
| People say | What's true |
|---|---|
| "One read from the connection gives one request" | it gives what has arrived, half a request or three ([BY-22](#by-22)) |
| "Two lengths in a message are only untidy" | they're the classic start of an attack. Refuse, don't choose ([SM-18](#sm-18)) |
| "HTTPS protects from smuggling" | it encrypts the way. The proxy decrypts, and then the leftover lies in the server's buffer as before ([SM-16](#sm-16)) |
| "HTTP/2 on the website solves it" | only if it goes through to the back end ([SM-18](#sm-18)) |
| "More connections always make a page faster" | six bring 6 s on the example page, six more bring 0.6 s ([CR-07](#cr-07)) |
| "A 502 now and then is the network" | look at the timeouts first: a back end that closes before the proxy does ([CR-08](#cr-08)) |
| "Chunk sizes are decimal" | hex. 12 means 18 ([MF-05](#mf-05)) |
| "HTTP/1.1 is dead" | 29 % of the requests at Cloudflare in 2025 were HTTP/1.x [[2]](#r2), and it's the default of NGINX toward back ends ([CR-09](#cr-09)) |

<a id="rf-26"></a>
## `RF-26` Formulas & Glossary
<!-- Reference |  | The sums and the words of this page in one line each -->
| Formula | Example |
|---|---|
| time per request = round trip + setup / requests per connection | 200 + 400 / 10 = 240 ms |
| busy connections = requests per second × time per request | 100,000 × 0.0055 = 550 |
| cost of a piece = digits of its size in hex + 4 bytes, and 5 at the end | 12 + 18 bytes: 5 + 6 + 5 = 16 |
| share of requests lost in the worst case = round trip / (2.718 × timeout) | 0.0005 / (2.718 × 5) = 1 in 27,183 |

| Term | Meaning |
|---|---|
| Chunked | body in pieces, each with its size in hex, ended by a piece of size 0 |
| Desync | the state in which two programs disagree where a message ends |
| Head | first line and header fields, up to the empty line |
| Hop | the way from one computer to the next, here browser to proxy or proxy to server |
| Idempotent | does the same if it's done twice, like PUT and DELETE |
| Normalize | turn many ways of writing the same into one |
| Pipelining | several requests in a row without waiting for answers |
| Trailer | header fields behind the last piece |

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | New Zealand Gazette 1905, no. 80, page 2110, telegraph regulations, rule 63 [link](https://gazette.howison.co.nz/nzg/1905/issue/80/page/2110) | `read` |
| <a id="r2"></a>2 | Cloudflare, "Radar 2025 Year in Review", December 2025 [link](https://blog.cloudflare.com/radar-2025-year-in-review/) | `read` |
| <a id="r3"></a>3 | Chromium 149, `client_socket_pool_manager.cc` [link](https://raw.githubusercontent.com/chromium/chromium/149.0.7827.238/net/socket/client_socket_pool_manager.cc) | `read` |
| <a id="r4"></a>4 | R. Fielding, M. Nottingham, J. Reschke (eds.), RFC 9112, "HTTP/1.1", 2022 [link](https://www.rfc-editor.org/rfc/rfc9112.txt) | `read` |
| <a id="r5"></a>5 | R. Fielding et al., RFC 2068, "Hypertext Transfer Protocol -- HTTP/1.1", January 1997 [link](https://www.rfc-editor.org/rfc/rfc2068.txt) | `read` |
| <a id="r6"></a>6 | R. Fielding et al., RFC 2616, "Hypertext Transfer Protocol -- HTTP/1.1", June 1999 [link](https://www.rfc-editor.org/rfc/rfc2616.txt) | `read` |
| <a id="r7"></a>7 | NGINX, documentation of `ngx_http_core_module`, opened December 2026 [link](https://nginx.org/en/docs/http/ngx_http_core_module.html) | `read` |
| <a id="r8"></a>8 | NGINX, documentation of `ngx_http_upstream_module`, opened December 2026 [link](https://nginx.org/en/docs/http/ngx_http_upstream_module.html) | `read` |
| <a id="r9"></a>9 | AWS, "Edit attributes for your Application Load Balancer", opened December 2026 [link](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/edit-load-balancer-attributes.html) | `read` |
| <a id="r10"></a>10 | NGINX, changes of the 1.30 branch [link](https://nginx.org/en/CHANGES-1.30) | `read` |
| <a id="r11"></a>11 | NGINX 1.30.9, `src/http/ngx_http_parse.c`, `ngx_http_parse_chunked` [link](https://raw.githubusercontent.com/nginx/nginx/release-1.30.9/src/http/ngx_http_parse.c) | `read` |
| <a id="r12"></a>12 | R. Fielding, M. Nottingham, J. Reschke (eds.), RFC 9110, "HTTP Semantics", 2022, sections 9.2.2 and 10.1.1 [link](https://www.rfc-editor.org/rfc/rfc9110.txt) | `read` |
| <a id="r13"></a>13 | D. Stenberg, "Everything curl", Expect 100-continue [link](https://everything.curl.dev/http/post/expect100.html) | `read` |
| <a id="r14"></a>14 | I. Fette, A. Melnikov, RFC 6455, "The WebSocket Protocol", 2011 [link](https://www.rfc-editor.org/rfc/rfc6455.txt) | `read` |
| <a id="r15"></a>15 | NGINX, documentation of `ngx_http_proxy_module`, `proxy_next_upstream`, opened December 2026 [link](https://nginx.org/en/docs/http/ngx_http_proxy_module.html) | `read` |
| <a id="r16"></a>16 | The Chromium Projects, "HTTP Pipelining" [link](https://www.chromium.org/developers/design-documents/network-stack/http-pipelining/) | `read` |
| <a id="r17"></a>17 | J. Kettle, "HTTP/1.1 must die: the desync endgame", PortSwigger, 6 August 2025 [link](https://portswigger.net/research/http1-must-die) | `read` |
| <a id="r18"></a>18 | Node.js, llhttp 9.3.0, README [link](https://raw.githubusercontent.com/nodejs/llhttp/v9.3.0/README.md) | `read` |
| <a id="r19"></a>19 | C. Linhart, A. Klein, R. Heled, S. Orrin, "HTTP Request Smuggling", Watchfire, 2005 [link](https://www.cgisecurity.com/lib/HTTP-Request-Smuggling.pdf) | `read` |
| <a id="r20"></a>20 | J. Kettle, "HTTP Desync Attacks: Request Smuggling Reborn", PortSwigger, 2019 [link](https://portswigger.net/research/http-desync-attacks-request-smuggling-reborn) | `read` |
| <a id="r21"></a>21 | NGINX 1.30.9, `src/http/ngx_http_request.c`, `ngx_http_process_request_header` [link](https://raw.githubusercontent.com/nginx/nginx/release-1.30.9/src/http/ngx_http_request.c) | `read` |
| <a id="r22"></a>22 | NGINX 1.30.9, `ngx_http_upstream_keepalive_module.c`, `ngx_http_upstream_keepalive_close_handler` [link](https://raw.githubusercontent.com/nginx/nginx/release-1.30.9/src/http/modules/ngx_http_upstream_keepalive_module.c) | `read` |
| <a id="r23"></a>23 | E. Wang, A. Hauck, A. Shugaeva, "Resolving a request smuggling vulnerability in Pingora", Cloudflare, 22 May 2025 [link](https://blog.cloudflare.com/resolving-a-request-smuggling-vulnerability-in-pingora) | `read` |
| <a id="r24"></a>24 | Akamai InfoSec, "CVE-2025-32094: HTTP Request Smuggling Via OPTIONS + Obsolete Line Folding", 6 August 2025 [link](https://www.akamai.com/blog/security/cve-2025-32094-http-request-smuggling) | `read` |
| <a id="r25"></a>25 | Node.js 26, documentation of `http`, event `clientError`, opened December 2026 [link](https://nodejs.org/docs/latest-v26.x/api/http.html) | `read` |
| <a id="r26"></a>26 | NGINX, core functionality, `error_log`, opened December 2026 [link](https://nginx.org/en/docs/ngx_core_module.html) | `read` |
| <a id="r27"></a>27 | T. Berners-Lee, R. Fielding, H. Frystyk, RFC 1945, "Hypertext Transfer Protocol -- HTTP/1.0", May 1996, section 1.3 [link](https://www.rfc-editor.org/rfc/rfc1945.txt) | `read` |
