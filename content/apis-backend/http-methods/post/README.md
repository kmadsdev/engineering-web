<!-- ENG-14.18 | deep | M -->
# POST (Create data, not safe, not idempotent)
`ENG-14.18` [Backend & APIs](../../README.md) › API Contracts › HTTP Methods · about 69 minutes

POST is the request that hands something in: an order, a payment, a photo, a complaint. The computer at the other end decides what to do with it, and doing it twice may mean two orders. So the most important part of a POST is the answer. Whoever doesn't get it doesn't know whether the order exists. After this page you can say what a client knows after silence, choose the right answer for each POST, read its bytes, say who on the way sends it again without asking, and build a small photo shop that takes an order twice and stores it once.

**Needs**: [REST](../../request-response-styles/rest/README.md). **Leads to**: [Idempotency](../../correctness-patterns/idempotency/README.md), [PUT (Replace entire resource, idempotent)](../put/README.md), [2xx Success](../../http-status-codes/2xx-success/README.md), [Long-Running Operations](../../contract-design/long-running-operations/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 8 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Photo Shop Counter</a></td><td>Why you leave a photo shop with a strip of paper in your hand</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Two Bags on Thursday</a></td><td>How a strip of paper in the wrong pocket costs twelve dollars</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Number of Her Own</a></td><td>How the second envelope can say that it's the first one again</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Counter to Website</a></td><td>Where you handed in an envelope today, and the words that the page needs</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 18 minutes</td></tr>
    <!-- Semantics -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Semantics</h3>
    <h8>What POST means</h8></td>
    <td nowrap><code>SE-05</code></td><td><a href="#se-05">Resource-Specific Processing</a></td><td>Create, append, start or calculate, all behind one word</td></tr>
    <tr><td nowrap><code>SE-06</code></td><td><a href="#se-06">Content-Type of a Body</a></td><td>Form, JSON or multipart, and what the server says when it can't read one</td></tr>
    <!-- Answers -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Answers</h3>
    <h8>What comes back</h8></td>
    <td nowrap><code>AN-07</code></td><td><a href="#an-07">201, 202, 200 & Location</a></td><td>Which answer says exists, accepted or done, and where the new thing is</td></tr>
    <tr><td nowrap><code>AN-08</code></td><td><a href="#an-08">Post/Redirect/Get</a></td><td>How a 303 stops the reload button from ordering again</td></tr>
    <tr><td nowrap><code>AN-09</code></td><td><a href="#an-09">Timeout Ambiguity</a></td><td>What a client knows after no answer, and the two simple rules that are both wrong</td></tr>
    <!-- Design -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Design</h3>
    <h8>Choices for an API</h8></td>
    <td nowrap><code>DE-10</code></td><td><a href="#de-10">Server vs Client IDs</a></td><td>Who picks the number of the new thing, and when "nothing there" means no</td></tr>
    <tr><td nowrap><code>DE-11</code></td><td><a href="#de-11">Action Endpoints</a></td><td>Where /cancel fits, and what it answers the second time</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 25 minutes</td></tr>
    <!-- Slow Motion -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Slow Motion</h3>
    <h8>An answer that gets lost</h8></td>
    <td nowrap><code>SM-12</code></td><td><a href="#sm-12">Lost Answer Timeline</a></td><td>Second by second: how one tap becomes two orders</td></tr>
    <!-- Wire -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Wire</h3>
    <h8>What travels</h8></td>
    <td nowrap><code>WI-13</code></td><td><a href="#wi-13">Bytes of Three Bodies</a></td><td>The same order as form, JSON and multipart, and what a photo costs in each</td></tr>
    <tr><td nowrap><code>WI-14</code></td><td><a href="#wi-14">Body Limits & 100 Continue</a></td><td>How large a body may be, who refuses it, and how to ask before sending 3 MB</td></tr>
    <!-- Repeats -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Repeats</h3>
    <h8>Who sends twice</h8></td>
    <td nowrap><code>RT-15</code></td><td><a href="#rt-15">Duplicate Rate</a></td><td>How many double orders a bad line makes, and why lost requests make none</td></tr>
    <tr><td nowrap><code>RT-16</code></td><td><a href="#rt-16">Double Submission</a></td><td>Two taps within a moment, and why looking into the book first isn't enough</td></tr>
    <tr><td nowrap><code>RT-17</code></td><td><a href="#rt-17">Proxy Retry Rules</a></td><td>Which programs between client and server repeat a POST by themselves</td></tr>
    <tr><td nowrap><code>RT-18</code></td><td><a href="#rt-18">Redirects & Lost Methods</a></td><td>Why 301 and 302 turn a POST into a GET, and what 307 and 308 repair</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>A wrong answer, and an envelope read twice</h8></td>
    <td nowrap><code>RC-19</code></td><td><a href="#rc-19">Commonwealth Bank, September 2019</a></td><td>A screen said "not gone through", and people paid again</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">Fastify Content-Type, 2025 & 2026</a></td><td>One header, two readers, and an order that nobody checked</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 15 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Four small files</h8></td>
    <td nowrap><code>BY-21</code></td><td><a href="#by-21">Counter & Checks</a></td><td>Steps 1 and 2: take the envelope, look at the outside first, and three answers</td></tr>
    <tr><td nowrap><code>BY-22</code></td><td><a href="#by-22">Page, Reload & Lost Answers</a></td><td>Steps 3 and 4: a redirect for the browser, and a number of the customer's own</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Break & Measure</a></td><td>Press "Send" twice in the same moment, and see which rule holds</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Exercises</a></td><td>Four extensions with complete answers</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-25</code></td><td><a href="#rf-25">Common Mistakes</a></td><td>Ten sentences about POST that sound right</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Formulas & Glossary</a></td><td>The sums of this page in one place, and terms with an everyday image</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A photo shop in the 1990s. No computer needed.

<a id="id-01"></a>
## `ID-01` Photo Shop Counter
<!-- The Idea | A scene | Why you leave a photo shop with a strip of paper in your hand -->
In 1995 most cameras have no screen. Inside is a roll of film with room for 24 pictures, and nobody has seen them yet, not even the person who took them. To see them, you carry the roll to a photo shop.

![A brick shop front with the words Hourly Photo above a blue awning. Neon signs in the windows say 1 hour photo, open and portrait studio](./figures/photo-lab.jpg)
*Figure 1: A photo shop in 1997. Look at the small neon sign behind the lamp post. Its last letters are "GHT DROP", probably for a night drop, a slot for films when the shop is closed. Whoever used one went home without a strip, and that's the trouble that this page is about. Photo: Skynet1959, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:1hr_photo_lab_and_portrait_studio.jpg). Scaled down.*

There are two things to do in such a shop. You can stand at the window and look at the sample photos, as long as you like, and nothing in the shop changes. Or you go to the counter and **hand something in**.

![A photo shop. On the left a window with sample photos. On the right Joana hands an envelope across the counter, with ticks for glossy and for two prints of each. Mr. Albers gives her a strip with the number 58204](./figures/counter.svg)
*Figure 2: Looking and handing in. Joana leaves without photos, but with a number.*

On Monday Joana puts her film into an envelope. On the outside stands in large letters what it is: FILM. Below she ticks what she wants: glossy paper, two prints of each picture. Mr. Albers takes the envelope. He doesn't say "here are your photos". He tears off a strip of paper with a number, 58204, and says "Thursday".

The strip says two things. **Your order exists**, and **this is how you find it again**. The photos come later.

The counter takes other things too, and each gets its own kind of answer:

- **"What would a poster cost?"** "18 dollars." The answer is complete, and nothing was written down.
- **"These prints are scratched."** "We'll look into it." Somebody has heard it. Nothing is promised.
- **A film.** A strip with a number. Now there's an order in the shop.

One counter for everything that isn't just looking. What happens with your envelope is up to the shop.

<a id="id-02"></a>
## `ID-02` Two Bags on Thursday
<!-- The Idea |  | How a strip of paper in the wrong pocket costs twelve dollars -->
The photos are good, and Joana's grandmother wants a set too. The shop keeps the negatives, the developed film, in a drawer. So this time no film is needed, only an envelope that says: film 58204, one set, glossy. That's 24 prints, at 12 dollars.

Her brother Davi is on his way to a training camp and passes the shop. He takes the envelope along.

![Four pictures. At four Davi hands in the envelope and takes strip 58391 with him on the bus. At six Joana knows nothing. At ten past six she hands in a second envelope and gets strip 58392. On Thursday two bags lie on the shelf, twelve dollars each](./figures/two-bags.svg)
*Figure 3: Everybody did their job. The only thing missing was a strip of paper in Joana's hand.*

At six in the evening Joana has heard nothing. Either Davi forgot the envelope, and grandma gets no photos. Or he handed it in, and the strip is on a bus. **From where she stands, both look the same**: no strip.

So she writes a second envelope. In the evening Ms. Rhee stands at the counter. She sees an order, takes it, and tears off strip 58392. On Thursday there are two bags with the same 24 pictures, and they cost 24 dollars.

Did Ms. Rhee make a mistake? No. Many people order the same pictures twice, one set for each grandmother. Two equal envelopes can mean "I'm asking again", and they can mean "I want two". The envelope doesn't say which.

<a id="id-03"></a>
## `ID-03` Number of Her Own
<!-- The Idea |  | How the second envelope can say that it's the first one again -->
Next time Joana helps the shop. Before anybody leaves the house she writes a number of her own on the envelope: J-7. She writes the same number on a note at home.

![Three pictures. On Sunday Joana writes J-7 on the envelope. On Monday at four Mr. Albers writes J-7 and 58391 in the shop's book. At ten past six Ms. Rhee finds J-7 in the book and copies strip 58391](./figures/own-number.svg)
*Figure 4: The same Monday again. The second envelope carries the same number, so it's a question and not an order.*

If she sends a second envelope, J-7 is on it again. Ms. Rhee looks into the book before she writes, finds J-7, and gives Joana a copy of strip 58391. One order, one bag. And if Joana really wants a second set, she writes J-8.

The number has to come from Joana. The shop's own number doesn't help, because it's printed on the very strip that she never got.

<a id="id-04"></a>
## `ID-04` From Counter to Website
<!-- The Idea |  | Where you handed in an envelope today, and the words that the page needs -->
Today the same shop has a website. Joana picks the pictures on her phone and taps "Send". Her phone packs everything into a message and sends it to the shop's computer. This kind of message is called **POST**. A moment later an answer comes back: thank you, your order is 58391.

![Joana taps Send on her phone. The phone sends a request to the web server, which stores the order in a book and sends an answer back](./figures/web-shop.svg)
*Figure 5: The same shop as a website. Two messages travel, one in each direction, and each of them can get lost.*

| Word | In the photo shop | In plain words |
|---|---|---|
| **Request** | the envelope | a message that asks a computer for something |
| **Body** | the ticks, and the film inside | the content of the message |
| **Content type** | the word FILM in large letters | says what kind of content it is, so that nobody has to guess |
| **POST** | handing in at the counter | "here's something, please act on it" |
| **Server** | the shop, with Mr. Albers and Ms. Rhee | the computers that take requests and answer them |
| **Answer** | the strip, or "we'll look into it" | the message that comes back |
| **Address** of the new thing | the number 58391 | where the order can be found from now on |
| **Not idempotent** | two envelopes, two bags | *idempotent* means: doing it twice has the same effect as doing it once. A POST makes no such promise |
| **Own number**, or key | J-7 | says "this is the same order again" |

**Where the picture stops being true**

- A roll of film exists once. You can't hand it in twice. A message is only a copy: a computer sends the same one again as often as it likes, without any effort.
- Mr. Albers could say: "Your brother was here at four." A server doesn't remember faces. It knows only what's in the message and in its book.
- Joana can ask Davi on Friday. The network, which carries the messages, can't be asked where it lost one.
- Between Davi and Joana lie two hours. Between two taps on "Send" there may be less than a second.

**Where you've met it**

- You ordered or paid something, the screen froze, and you wondered whether to tap again. You were Joana at six o'clock.
- You reloaded a page after an order, and the browser asked whether it should send the data again. It was holding a copy of your envelope.
- A shop wrote "please press the button only once". Now you know what it's afraid of, and that there's a better way.

**In one breath**: POST hands something in, and the other side decides what to do with it. If the answer gets lost, the sender can't know whether it was done, and sending again may do it twice. So the sender puts a number of their own on it, and the other side looks for that number before it starts.

Which answers are there, what's in the envelope exactly, and what does a program do when the strip doesn't come? That's Level 2.

# Level 2: How it works
The shop grows: 1,000 orders a day, most of them from phones. Behind the website stand two servers instead of two people, and the book is a database.

![A browser sends a POST to a gateway, which passes it to one of two servers. Both store orders in one database. A printer takes its work from there later](./figures/parts.svg)
*Figure 6: The parts. Server 1 and server 2 are Mr. Albers and Ms. Rhee: neither sees what the other one did, except in the database.*

The way of one order:

1. The browser puts the fields of the form into a body and sends it with POST to the address `/orders`.
2. The **gateway**, a program at the entrance, picks one of the servers and passes the request on.
3. The server looks at the outside first: how large, which content type? Then it reads the body and checks the fields.
4. It stores the order in the database. From the moment in which the database has saved it for good, called the **commit**, the order exists.
5. The server answers with a number that says how it went, and with the address of the new order.
6. The printer takes its work from the database later. The customer doesn't wait for it.

More words, for readers who haven't worked with servers:

| Word | In plain words |
|---|---|
| **Client** | the program that asks: a browser, an app, or another server |
| **GET** | the request that only looks. The shop window. [GET](../get/README.md) is a page of its own |
| **Method** | the first word of a request, which says what kind it is. POST and GET are methods. **PUT** stores something under an address that the client names, **PATCH** changes a few fields of something that exists |
| **Header** | a line of the form `Name: value` at the top of a message, before the body. The outside of the envelope |
| **Status** | a number of three digits in each answer. 2xx means it worked, 3xx look elsewhere, 4xx the request was wrong, 5xx the server failed |
| **`Location`** | a header in the answer with the address of the new thing. The number on the strip |
| **Redirect** | an answer without a result, which says at which address to go on. Browsers go there by themselves |
| **Cache** | a store of copies on the way. It answers a repeated question without asking the server again |
| **JSON** | a way to write named values as text: `{"copies":1}` |
| **API** | the addresses of a service that programs use, and the rules for calling them |
| **Database** | a program that keeps tables for many others and saves changes safely |
| **The standard** | the public documents that say how web messages work. Most of them are called RFC and have a number |

## Reference photo shop
| Parameter | Value | Origin |
|---|---|---|
| Address | `POST /orders` at `photos.example` | set |
| Orders | 1,000 a day | set |
| The order | film 58204, 10x15 cm, glossy, one copy of each picture | set |
| One bag | 24 prints at 0.50 dollars = 12 dollars | set, calc |
| Between phone and server | 40 ms (thousandths of a second) each way | set |
| The server's work | 300 ms to check and store an order, 5 ms to read one | set |
| Limits | the phone waits 10 s for an answer, the server works 10 s at most on one request | set |
| Messages that get lost | 2 % of the requests and 2 % of the answers. A bad line, chosen so that one day shows the effect | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="se-05"></a>
## `SE-05` Resource-Specific Processing
<!-- Semantics | What POST means | Create, append, start or calculate, all behind one word -->
A GET says what will happen: you'll be shown something. A POST only says "process this by your own rules" [[1]](#r1). So nobody on the way can tell from the word POST what it does, and your documentation has to say it.

| Use | In the photo shop | Leaves something new behind? |
|---|---|---|
| New member of a list, the server picks the number | `POST /orders` | yes, an order |
| Add to something | `POST /orders/58391/notes` | yes, a note |
| Start an action | `POST /orders/58391/cancel` | no, it changes a state |
| Calculate from a long input | `POST /posters/price` | no |

Two promises that other requests make are missing here:

- **POST isn't safe.** Safe means that the sender asks for no change. Search robots and link previews open addresses with GET because they may. They don't press your buttons. So everything that changes something belongs behind a POST or one of its stricter relatives.
- **POST isn't idempotent.** Nothing says that twice is the same as once. A particular POST can be harmless to repeat, like the poster price, but the sender doesn't know it from the word.

**"POST means create" is a common mistake.** Creating is one of four examples in the standard, next to handling a form, posting a message and appending [[1]](#r1). And PUT creates too, when the client knows the address beforehand.

**A cache** may keep the answer to a POST only under two conditions: the answer states how long it may be kept, and its header `Content-Location` names the same address that the POST went to. Even then the copy only serves a later GET (or HEAD, a GET without the body). It never replaces another POST [[1]](#r1).

**A POST that only reads.** A search with 40 conditions is too long for an address, or doesn't belong in a log file. So it goes into the body of a POST, and now nobody on the way knows that it only reads:

| | GET | POST for a read | QUERY |
|---|---|---|---|
| Input in the body | no | yes | yes |
| May be repeated by programs on the way | yes | no | yes |
| Shared copies in a cache | yes | no | possible, the body is part of the key |
| Works everywhere today | yes | yes | no, test each program on your path |

QUERY is a new method made for this case, like GET but with a body. Its standard, RFC 10008, is from June 2026 [[7]](#r7). [QUERY](../query/README.md) owns it. Until your clients have it, a POST for a search is honest. Write "changes nothing" into the documentation, and let your own client library repeat it.

Sources: [[1]](#r1)[[7]](#r7)

<a id="se-06"></a>
## `SE-06` Content-Type of a Body
<!-- Semantics |  | Form, JSON or multipart, and what the server says when it can't read one -->
The word on the envelope decides how it's opened. Without it, `58204` could be a film, a price or a part of a photo. Three kinds cover almost everything:

| `Content-Type` | Looks like | Take it for |
|---|---|---|
| `application/x-www-form-urlencoded` | `film=58204&copies=1` | plain HTML forms. It's what a `<form method="post">` sends by default |
| `application/json` | `{"film":58204,"copies":1}` | APIs. It knows numbers, lists and nested values |
| `multipart/form-data` | several parts with a separating line between them | forms with files |

```html
<form method="post" action="/orders" enctype="multipart/form-data">
  <input name="film"> <input type="file" name="photo"> <button>Send</button>
</form>
```

Without the `enctype` a browser sends only the **name** of the file and not its content. That's a classic hour of searching.

The server checks from the outside to the inside, and says what's wrong:

| What's wrong | Status | In the shop |
|---|---|---|
| larger than allowed | 413 | the envelope doesn't fit through the slot |
| a type that the server can't read | 415 | "we don't develop slides" |
| the right type, but damaged: `{"film":58` | 400 | half of the paper is torn off |
| readable, but makes no sense: size 9x9 | 422 | "there's no such paper" |

[4xx Client Errors](../../http-status-codes/4xx-client-errors/README.md) has the rest of them.

- **Never guess the type from the content.** Read the header once, in one place, and give the result to every other part of the program. Where two parts read it separately, they sooner or later disagree. That's the second [real case](#rc-20).
- **A form can come from anywhere.** Any website may contain a form whose `action` is your address, and the visitor's browser sends it without asking you. With `application/json` it's different: when a script on a foreign page wants to send that, the browser first asks your server whether it's allowed. Only the two form types and plain text go out without this question [[2]](#r2). That's a side effect and no protection to rely on. [Cross-Site Request Forgery](../../../security/web-vulnerabilities/cross-site-request-forgery/README.md) has the real one.

Sources: [[2]](#r2)

<a id="an-07"></a>
## `AN-07` 201, 202, 200 & Location
<!-- Answers | What comes back | Which answer says exists, accepted or done, and where the new thing is -->
Mr. Albers had three kinds of answers: a strip, "we'll look into it", and "18 dollars". HTTP has a number for each. It tells the client's program what it may do next.

```mermaid
flowchart TB
    A["A POST has arrived"] --> B{"Is the work finished?"}
    B -- "no, it runs later" --> C["202 Accepted<br/>+ where to ask"]
    B -- yes --> D{"Is there a new thing<br/>with an address?"}
    D -- no --> F["200 OK + the result<br/>(204 without one)"]
    D -- yes --> P{"Does a person sit<br/>at a browser?"}
    P -- no --> E["201 Created<br/>+ Location"]
    P -- yes --> G["303 See Other<br/>+ Location"]
```
*Figure 7: Three questions lead to the answer. The prints aren't finished when the 201 leaves, but the order is: it's stored and has an address.*

```text
POST /orders            ->  201 Created        Location: /orders/58391      it exists now
POST /complaints        ->  202 Accepted       ask at /complaints/1         somebody has it
POST /posters/price     ->  200 OK             a poster costs 18 dollars    here's the result
```

The standard for publishing blog entries, AtomPub, shows a complete 201. The client posted an entry to `/edit/`, and this came back (shortened, [[3]](#r3)):

```text
HTTP/1.1 201 Created
Date: Fri, 7 Oct 2005 17:17:11 GMT
Content-Type: application/atom+xml;type=entry;charset="utf-8"
Location: http://example.org/edit/first-post.atom
ETag: "c180de84f991g8"

<?xml version="1.0"?>
<entry xmlns="http://www.w3.org/2005/Atom"> ...
```

`Location` is the address, the body is the new entry as the server stored it, and `ETag` is a mark of this version. With all three the client has nothing left to ask:

| The 201 carries | The client's next step | Extra time |
|---|---|---:|
| nothing | search for its own order | a search |
| only `Location` | GET it. A copy of the database that lags behind may still say 404 | 85 ms (**calc**: 40 + 5 + 40) |
| `Location` and the whole order | none | 0 ms |

- **201 is the last step.** Send it after the commit. A 201 that leaves before is a strip for an order that isn't in the book. Mails and other follow-up work come after the commit too, and a job does them, not the request: if the server stops in between, the order would be there and its mail never sent ([Background & Scheduled Jobs](../../request-handling/background-scheduled-jobs/README.md)).
- **`Location` may be a whole address or only a path.** If one POST made several things, it names the main one, and the body lists the rest [[1]](#r1).
- **202 is a debt.** The standard calls it "intentionally noncommittal", and HTTP has no way to send the final result later [[1]](#r1). It asks you to describe how things stand and to say where the client can look. The standard defines `Location` for 201 and for redirects, not for 202. Many send it anyway, so put the address in the body too. [Long-Running Operations](../../contract-design/long-running-operations/README.md) owns that place.
- **Never 200 with `"success": false`.** Every program on the way reads the number and not your sentence.

Sources: [[1]](#r1)[[3]](#r3)

<a id="an-08"></a>
## `AN-08` Post/Redirect/Get
<!-- Answers |  | How a 303 stops the reload button from ordering again -->
A browser remembers which request made the page on the screen. If the "thank you" page is the answer to a POST, then "reload" means: send the POST again. The browser usually asks first, and people press yes: Joana only wants to see her page, and the only way to it is a button that orders.

The cure is to answer the POST without a page. The answer is a **303**: "the result is over there, fetch it with GET".

![Slow motion in two parts. Without a redirect the page is the answer to a POST, and the reload stores a second order. With a redirect the page is the answer to a GET, and the reload stores nothing](./figures/reload.svg)
*Figure 8: Two times the same three movements of Joana's hand: send, wait, reload. Only the second shop has one order afterwards.*

| Time | The page is the answer to the POST | The answer to the POST is a 303 |
|---:|---|---|
| 0 ms | POST /orders | POST /orders |
| 340 ms | order 58391 stored | order 58391 stored |
| 380 ms | the page is shown | 303 arrives, the browser sends GET /orders/58391 |
| 465 ms | | the page is shown |
| 5,000 ms | reload: "send the data again?" | reload: GET /orders/58391 |
| 5,085 ms | | the same page. **One order** |
| 8,000 ms | Joana presses "Continue", POST /orders | |
| 8,340 ms | order 58392 stored | |
| 8,380 ms | the page is shown. **Two orders** | |

After the redirect the page on the screen belongs to a GET. It can be reloaded, bookmarked and opened again tomorrow.

**Why the browser can do this.** In its history it notes for each page how it was fetched, and for a POST also the body and its content type. The HTML standard says it plainly: if the entry is a "POST resource", a reload sets the method to POST and uses the stored body again [[10]](#r10).

**"Back" is two different things.**

- **From the thank-you page back to the form**: nothing is sent. Joana sees the form again, and if she taps "Send" there, that's a new POST. No redirect prevents it.
- **Away from the thank-you page, and back to it**: its entry in the history is the POST. If the browser still has the page in memory, it shows that. If not, it would have to send the POST again. Chromium then shows an honest text instead: by sending the data again "you will repeat any action this page previously performed" [[11]](#r11). After a redirect the entry is a GET, and nothing is asked.

What the redirect costs, and what it doesn't do:

- **It costs one more trip**, here 85 ms (**calc**: 40 + 5 + 40). At the end of an order nobody notices.
- **The page behind the address needs a check** that the order belongs to the person who asks. Order numbers that count upward are easy to guess.
- **It protects the reload and nothing else.** If the 303 itself gets lost, or "Send" is tapped twice, there are two orders as before.
- **Not for APIs.** A program wants the 201 with the order in it. Some programs don't follow a redirect at all.

Sources: [[10]](#r10)[[11]](#r11)

<a id="an-09"></a>
## `AN-09` Timeout Ambiguity
<!-- Answers |  | What a client knows after no answer, and the two simple rules that are both wrong -->
Joana at six o'clock has a name in engineering: the result is **ambiguous**. Three different stories end with the same silence.

![Three stories between phone, server and database. In A the request gets lost: no order. In B the request arrives and the server stops before it stores: no order. In C the order is stored and the 201 gets lost: order 58391](./figures/three-stories.svg)
*Figure 9: In A and B there's no order. In C there is one. The phone sees the same in all three: nothing.*

There are two simple rules for the client, and both are wrong. With 1,000 orders a day and the bad line of our table:

| Rule | A or B: not stored | C: stored | A day of it (**calc**) |
|---|---|---|---|
| "No answer means failed, so send again" | right | a second order | about 20 double orders, 245 dollars |
| "No answer, so do nothing" | no photos for grandma | right, but she doesn't know it | about 40 customers who don't know, and 20 of them have no order |

[RT-15](#rt-15) works these numbers out.

- **A few errors do prove that nothing was done**: the name of the server wasn't found, the connection was refused, the encrypted connection couldn't be set up. In all three the request never left. Then send again without worry, if this was the only attempt. Some browsers and libraries repeat a request by themselves ([RT-17](#rt-17)), and then the error belongs to the last attempt and says nothing about the one before.
- **A broken connection proves nothing**, and neither does your own time limit. A 502 or 504 is the gateway speaking: it got no proper answer from the server behind it, or none in time. That server may have stored the order.
- **A longer time limit makes it rarer and doesn't end it.** The last message can always get lost. That has a proof: [Two Generals Problem](../../../distributed-systems/fundamental-limits/two-generals-problem/README.md).
- **So the screen says what's true**: "We don't know yet whether your order arrived. We're checking." Not "failed". The first [real case](#rc-19) is a bank whose screen said the wrong thing.

There are three ways out: a number of the client's own that makes the repeat harmless ([Idempotency](../../correctness-patterns/idempotency/README.md)), an address that the client chose ([DE-10](#de-10)), or a question about what happened ([DE-10](#de-10) too).

<a id="de-10"></a>
## `DE-10` Server vs Client IDs
<!-- Design | Choices for an API | Who picks the number of the new thing, and when "nothing there" means no -->
If the shop picks the number, a repeated request makes a second order. If Joana picks it, the repeat names the same order, and the question from the topic before is gone.

| | `POST /orders` | `PUT /orders/{number from the client}` |
|---|---|---|
| Who makes the number | the server | the client, for example a UUID, a random number so long that nobody makes the same one twice |
| Sent twice | two orders | 201 the first time, then 200 or 204 for the same order |
| The client must keep | nothing | the number, stored **before** the first attempt |
| Somebody else uses the same number | can't happen | must not matter: numbers count per customer |
| Fits | public APIs with many small clients | apps that work offline, your own services |

Google's rules for its own APIs say that an API should let the client choose the number when it creates something [[4]](#r4). The trap is in the fourth row. If numbers count for the whole shop, a stranger can try which ones exist, or take one before you do. So the unique pair is (customer, number).

The middle way is the most common one: the server picks the address, 58391, and the client sends a reference of its own along, J-7. That's what the photo shop does.

**Asking instead of sending again.** Joana could also go to the counter: "Is there something under J-7?" For a program that's `GET /orders?mine=J-7`. A yes settles it at once. A no is harder.

```text
 0.0 s   POST with J-7
10.0 s   the phone gives up, knows nothing
10.1 s   GET ?mine=J-7   ->  nothing        "no", or "not yet"?
20.0 s   GET ?mine=J-7   ->  nothing        now probably a no
```

A request that reached the server just before 10 s may be worked on for another 10 s, because that's the server's limit. So "nothing" counts from 10 + 10 = 20 s on (**calc**). And even that only holds if nothing on the way keeps a request longer than the phone waited. A queue in a gateway can, and so can the network layer of the phone, which may go on sending after the app has given up.

- **Sending again with the same number is the better question**, if the server looks for the number. If the order exists, its address comes back. If not, it's created now. There's no "not yet", because the late first request then finds the second one in the book.
- **The lookup must read the main database.** A copy that lags behind says no for a moment too long.
- **Looking and then sending are two steps**, and two programs that do it at once can both hear "nothing". [RT-16](#rt-16) shows the gap and what closes it.
- **Where the reference beats everything else: people.** Three weeks later somebody calls and says "order J-7". Keys for repeats are usually long deleted by then.

Sources: [[4]](#r4)

<a id="de-11"></a>
## `DE-11` Action Endpoints
<!-- Design |  | Where /cancel fits, and what it answers the second time -->
"Cancel this order" isn't a new thing, and it's more than an edit. It has its own permission, its own rules and its own errors. It can be written in two ways:

```text
POST  /orders/58391/cancel              PATCH /orders/58391
                                        {"status":"canceled"}
```

| Question | Action with POST | Change of a field with PATCH |
|---|---|---|
| Where does extra input go, such as a reason? | in the body of the action | next to `status`, a field that counts for one value only |
| Who may do it? | one permission per address | one permission per field **and value** |
| When is it allowed? | one rule per action | the server compares old and new and guesses the intent |
| Weak point | the verbs multiply | hides effects behind an edit |

A rule that works: **if setting the field is all that happens, use PATCH. If something else happens because of it, use an action.** A note for the lab is a field. Canceling stops a printer and gives money back. Google calls these custom methods and asks to prefer the standard ones where they fit [[5]](#r5). Stripe, a payment company, has an action that collects money which was only reserved before, at `/v1/payment_intents/:id/capture` [[6]](#r6).

**The second time.** One statement to the database decides. In plain words: set order 58391 to canceled, but only if it's still open. It's written in SQL, the language of databases, and of two callers at the same moment only one gets through:

```sql
UPDATE orders SET status = 'canceled'
WHERE id = 58391 AND status = 'open';       -- 1 row changed: we did it. 0 rows: look why
```

| 0 rows, because the order is | Answer | Reason |
|---|---|---|
| canceled already | 200 with the order | the client wanted this state, and that's how it is |
| printed | 409, with the state in the body | sending again won't help |
| not there | 404 | |

**Cancel is harmless to repeat, "print again" isn't.** The first names a state, the second a change: twice means two more sets. The state doesn't show whether the second request was a repeat. An action like that needs the client's own number.

What happens in the ten seconds in which the phone waits? What do the bytes look like? And who sends a POST again although nobody asked for it? That's Level 3.

Sources: [[5]](#r5)[[6]](#r6)

# Level 3: Under the hood
Joana's order in slow motion, then its bytes, then everybody who may send it twice. The measurements ran on this machine and with these versions:

| Parameter | Value | Origin |
|---|---|---|
| Machine | Apple M1 Max, macOS, client and server on the same computer | set |
| Programs | Python 3.9 and 3.14, Node.js 26.14.0 | set |
| Protocol | HTTP/1.1, because its bytes can be read as text | set |
| Gateway | NGINX 1.30, keeps an idle connection to a server for 60 s | default [[8]](#r8) |
| Service | Node.js 26, closes an idle connection after 6 s (5 s and a buffer of 1 s) | default [[9]](#r9) |
| Upload speed of the phone | 8 Mbit/s = 1 MB in a second | set |

<a id="sm-12"></a>
## `SM-12` Lost Answer Timeline
<!-- Slow Motion | An answer that gets lost | Second by second: how one tap becomes two orders -->
Davi with the strip in his pocket is now an answer that gets lost in the network. Two hours become fourteen seconds.

![Slow motion. The phone sends an order, the server stores 58391, the answer is lost. After ten seconds the phone gives up, Joana sends again, and the server stores 58392](./figures/lost-answer.svg)
*Figure 10: From 340 ms on the order exists, and the phone never learns it. The times come from times.py.*

| Time | Who | What happens | In the photo shop |
|---:|---|---|---|
| 0 ms | phone | sends the order | Davi takes the envelope |
| 40 ms | server | has it whole and begins | he's at the counter |
| 340 ms | server | order 58391 is stored, the 201 leaves | strip 58391 is torn off |
| 360 ms | network | the 201 gets lost | the strip is on the bus |
| 10,000 ms | phone | gives up: no connection | six o'clock, no strip |
| 14,000 ms | Joana | taps "Send again" | she writes a second envelope |
| 14,040 ms | server | has it whole and begins | Ms. Rhee takes it |
| 14,340 ms | server | order 58392 is stored | strip 58392 |
| 14,380 ms | phone | shows order 58392 | Joana goes home content |

Look at the last line. Joana sees **one** number, and it's a correct one. The error of second 10 is forgotten, and no log of the server has a red line. Two orders with status 201 are what a good day looks like. The double order is found on Thursday, by the customer.

That's why the server can't find it out later either. It would have to know that the second request was a repeat, and nothing in the bytes says so.

**When does a failure leave an order behind?** If the request doesn't arrive whole, before 40 ms, there's no order, provided that the server compares the length with what came ([BY-21](#by-21)). After that a broken connection doesn't stop the server. It goes on and may store the order at 340 ms, even if the phone is long gone. From 340 ms the order exists, and until the 201 arrives at 380 ms the phone can't know. That window can be made small, but it never closes, because storing and telling are two things.

<a id="wi-13"></a>
## `WI-13` Bytes of Three Bodies
<!-- Wire | What travels | The same order as form, JSON and multipart, and what a photo costs in each -->
An envelope has an outside and an inside, and a request does too. The outside is a few lines of text. Then comes an empty line, and then the body.

![An envelope of a photo shop from 1928. Printed on the outside are the shop's name and address, and the sentence: films received before 5 p.m. today finished for you at 4 p.m. tomorrow](./figures/envelope-1928.jpg)
*Figure 11: The envelope of a photo shop in Oregon, 1928. The outside can be read without opening it: what kind of thing it is, for whom, and when it will be ready. The film is inside. Photo: puuikibeach, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Photo_Processing_Envelope_-_Oregon_1928.jpg). Scaled down.*

Joana's order as a form. The number in front of each line is its length in bytes, with the two invisible bytes that end a line:

```text
$ python3 wire.py form
   23  POST /orders HTTP/1.1
   22  Host: photos.example
   49  Content-Type: application/x-www-form-urlencoded
   20  Content-Length: 44
    2
   44  film=58204&size=10x15&finish=glossy&copies=1
head 116 B + body 44 B = 160 B
```

- **`Content-Length: 44`** tells the server where the body ends. By hand: `film=58204` has 10 bytes, `size=10x15` 10, `finish=glossy` 13 and `copies=1` 8, and three `&` make 44. If the number is too small, the server takes a cut order for a whole one, and on an open connection it reads the rest as the start of the next request. If it's too large, the server waits for bytes that never come. The other way is `Transfer-Encoding: chunked`: the body comes in pieces, each with its own length, and a piece of length 0 ends it. [HTTP/1.1](../../../networking/http-versions/http-1-1/README.md) has both, and the attacks that live there.
- **`&` and `=` separate the fields.** So a `&` inside a value has to be written as `%26`, and a space as `+`. Whoever builds this string by hand loses half of "Tom & Jerry".
- **Everything is text.** `copies=1` is a one-letter string until the server turns it into a number.

The same order as JSON. Its body is 14 bytes longer, and the whole request is still 3 bytes shorter, because the name of the type is:

```text
$ python3 wire.py json
   23  POST /orders HTTP/1.1
   22  Host: photos.example
   32  Content-Type: application/json
   20  Content-Length: 58
    2
   58  {"film":58204,"size":"10x15","finish":"glossy","copies":1}
head 99 B + body 58 B = 157 B
```

Here `58204` is a number and `"10x15"` a string. That's an advantage with a trap: JavaScript reads numbers above 9,007,199,254,740,991 inexactly, so large ids travel as strings.

And as multipart, now with a photo. Each part has headers of its own. The photo here is only the first 13 bytes of a JPEG file:

```text
$ python3 wire.py multipart
   23  POST /orders HTTP/1.1
   22  Host: photos.example
   84  Content-Type: multipart/form-data; boundary=----WebKitFormBoundaryq8Lk2VxT0ZbR7nYc
   21  Content-Length: 582
    2
   42  ------WebKitFormBoundaryq8Lk2VxT0ZbR7nYc
   45  Content-Disposition: form-data; name="film"
    2
    7  58204
   42  ------WebKitFormBoundaryq8Lk2VxT0ZbR7nYc
   45  Content-Disposition: form-data; name="size"
    2
    7  10x15
   42  ------WebKitFormBoundaryq8Lk2VxT0ZbR7nYc
   47  Content-Disposition: form-data; name="finish"
    2
    8  glossy
   42  ------WebKitFormBoundaryq8Lk2VxT0ZbR7nYc
   47  Content-Disposition: form-data; name="copies"
    2
    3  1
   42  ------WebKitFormBoundaryq8Lk2VxT0ZbR7nYc
   68  Content-Disposition: form-data; name="photo"; filename="beach.jpg"
   26  Content-Type: image/jpeg
    2
   15  ff d8 ff e0 00 10 4a 46 49 46 00 01 01   (13 bytes of the photo)
   44  ------WebKitFormBoundaryq8Lk2VxT0ZbR7nYc--
head 152 B + body 582 B = 734 B
```

The `boundary` is a line that must not occur in any part [[12]](#r12). If it does, the receiver takes that place for the end of the part and cuts the file there. Nobody searches a whole video for it beforehand, so the sender takes a long random one. Chromium uses `----WebKitFormBoundary` and 16 random letters and digits [[13]](#r13). That's 62¹⁶, about 5 × 10²⁸ possible ones (**calc**), and the photo was there before the boundary was drawn. Each part then starts with two dashes and the boundary, and the last line ends with two more. `filename` comes from the sender, and the standard says not to use it blindly and to ignore any path in it [[12]](#r12): `../../etc/passwd` is a file name too. The safest is to store the file under a name of your own. A quotation mark in the name would end it too early. Browsers therefore write `"` as `%22`, and a line end as `%0D%0A` [[43]](#r43). Whoever builds a part by hand has to do the same.

**Which one for what?** For an order the difference is nothing. For a photo it's large:

```text
$ python3 wire.py sizes
the order without a photo: form 44 B, JSON 58 B, multipart 429 B
a photo of 3,000,000 B, at 8 Mbit/s up:
  multipart       3,000,140 B  1.000 times    3.0 s
  base64 in JSON  4,000,000 B  1.333 times    4.0 s
  form            7,429,012 B  2.476 times    7.4 s
  multipart adds 140 B, however large the photo is. In a form 67 of 256 byte values stay one byte, 189 become three.
```

![Bars: a photo of 3 megabytes takes 3.0 megabytes as multipart, 4.0 as base64 in JSON, and 7.43 as a form](./figures/photo-sizes.svg)
*Figure 12: Multipart sends the bytes as they are. The other two have to turn them into text first. Computed by wire.py with random bytes, which a compressed photo resembles.*

By hand: JSON can't hold raw bytes, so three of them become four letters (base64): 3,000,000 × 4 / 3 = 4,000,000. A form writes each unusual byte as `%` and two digits. 67 of the 256 possible bytes stay one byte, 189 become three: (67 + 189 × 3) / 256 = 2.48 times. All of it **calc**.

Large files usually don't go through your server at all: [File Uploads & Streaming](../../request-handling/file-uploads-streaming/README.md).

Sources: [[12]](#r12)[[13]](#r13)

<a id="wi-14"></a>
## `WI-14` Body Limits & 100 Continue
<!-- Wire |  | How large a body may be, who refuses it, and how to ask before sending 3 MB -->
A GET is small. A POST can be as large as the sender likes, and the server pays for it with memory. So each station on the way has a limit, and the smallest one counts.

| Station | Limit of a body, if nobody sets another | What the client gets |
|---|---|---|
| NGINX | 1 MB [[14]](#r14) | 413 |
| Express with `body-parser` 2.2 (Node.js) | 100 kB for JSON [[15]](#r15) | 413 |
| Go 1.27, `ParseForm` | 10 MB for a form, unless the program sets its own limit with `MaxBytesReader`. No limit when the program reads `r.Body` itself [[16]](#r16) | an error in your code |

"It works on my machine, but not with a photo" is nearly always this table: there's no NGINX on your machine.

**Asking first.** The size stands in the header, so the server could refuse before a single byte of the body has traveled. For that the client sends the head alone, with `Expect: 100-continue`, and waits. The server answers `100 Continue` or an error [[1]](#r1). curl does so by itself from 1 MB on, and waits one second at most before it sends anyway [[17]](#r17)[[18]](#r18). A script on a web page can't, because the Fetch standard forbids it this header [[2]](#r2). A body in pieces has no size in the header at all, so there the server has to count while it reads.

```text
$ python3 limits.py
      500 B  asks first   answers 100 then 201   body bytes sent       500
  900,000 B  just sends   answers 413            body bytes sent   900,000
  900,000 B  asks first   answers 413            body bytes sent         0
```

The photo of 3 MB takes 3 seconds on Joana's line. With the question first she waits 80 ms for the same "no".

**The refusal that nobody hears.** A server that answers 413 and closes the connection at once, while the body is still arriving, may destroy its own answer: the client's computer gets "connection reset" and throws the 413 away. NGINX therefore reads on for a while by default, and its manual says that switching this off "breaks the protocol" [[14]](#r14). The program in [BY-21](#by-21) does the same, up to 1 MB.

Sources: [[1]](#r1)[[2]](#r2)[[14]](#r14)[[15]](#r15)[[16]](#r16)[[17]](#r17)[[18]](#r18)

<a id="rt-15"></a>
## `RT-15` Duplicate Rate
<!-- Repeats | Who sends twice | How many double orders a bad line makes, and why lost requests make none -->
How often does Joana's Monday happen? Let 1,000 customers order. Of all requests 2 % get lost, and of all answers 2 %. Whoever hears nothing sends again, until an answer comes.

```text
$ python3 loss.py
per 1,000 orders, 2 % of the requests and 2 % of the answers get lost (200,000 simulated)
rule            double orders  no order  customer does not know
never again               0.0      20.0                    39.8
send again               19.8       0.0                     0.0
own number                0.0       0.0                     0.0
...
```

The first rule leaves 20 customers without an order, and 40 who don't know: those 20, and 20 more whose order exists. The second rule turns their silence into double orders. The third has neither.

![Double orders per 1,000 orders against the share that gets lost. For lost answers the curve climbs to 111 at 10 percent, for lost requests it stays at zero](./figures/double-orders.svg)
*Figure 13: Only lost answers make double orders. Lost requests make customers wait. The dots are simulated with 60,000 orders each, the line is the formula. Computed by loss.py.*

**By hand.** Let b be the share of answers that get lost. An order that's stored for the first time needs another try with the chance b, a third one with b × b, and so on. The extra orders per customer are

b + b² + b³ + ... = b / (1 − b) = 0.02 / 0.98 = 0.0204

That's 20.4 double orders a day among 1,000, or 245 dollars at 12 dollars a bag (**calc**). The share of lost requests doesn't appear in the formula at all. A request that never arrived leaves nothing behind, so repeating it is free:

```text
$ python3 loss.py
...
 requests lost  answers lost  simulated  1000 b/(1-b)
           0%            2%       20.2          20.4
           2%            2%       20.4          20.4
          20%            2%       20.2          20.4
           2%            0%        0.0           0.0
           2%            1%        9.6          10.1
           2%            5%       52.1          52.6
           2%           10%      110.6         111.1

1,000 days with 1,000 orders each: the middle day has 20 double orders, 9 of 10 days between 13 and 28
```

- **A single day jumps.** Between 13 and 28 is normal, so a Tuesday with eight more than usual proves nothing.
- **The third rule costs no more messages** than the second. It sends just as often. Only the shop's book is new.
- **At a large platform the line is better and the number larger.** With 2,000,000 orders a day and 1 in 1,000 without an answer, 2,000 customers a day don't know (**calc**).

<a id="rt-16"></a>
## `RT-16` Double Submission
<!-- Repeats |  | Two taps within a moment, and why looking into the book first isn't enough -->
It doesn't even take a lost answer. The answer takes 380 ms. A second tap after 200 ms is on its way 180 ms before the first answer is back (**calc**: 40 + 300 + 40 − 200).

| Where the second POST comes from | Button switched off after the tap | Number made at the tap | Number made when the page was opened |
|---|---|---|---|
| second tap on the same page | stops it | two numbers, two orders | one order |
| reload, and "send again" confirmed | no | one order: the browser sends the same bytes, number included | one order |
| back to the form, and a new tap | no | two orders | one order, if the page keeps the number |
| the browser repeats by itself ([RT-17](#rt-17)) | no | one order | one order |
| the page is open in two tabs | no | two orders | two numbers, two orders: only a rule about the shopping cart helps |

- **Switch the button off anyway.** It tells people that something is happening. It's courtesy and no protection: the script may not have loaded yet, or the answer may never come.
- **The number belongs to the intent**, not to the tap. That's why Joana wrote J-7 on Sunday evening.
- **Don't merge equal orders by their content or time.** Two sets for two grandmothers look exactly like a repeat.

**Look first, then store?** Ms. Rhee looks into the book, and nobody else writes at that moment. With two servers that's not so:

![Press 1 and press 2 both ask the book whether J-7 is there. Both hear no. Then both store an order](./figures/two-presses.svg)
*Figure 14: Both looked, both were told the truth, and both stored. Between looking and storing lies a gap. The numbers on the left only count the steps.*

In a test by hand the presses come one after the other, and the rule works. The program of [BY-23](#by-23) holds both in the gap and gets two orders. The cure is to make looking and writing one step: a rule in the database that a number may occur once (a unique index), so that the second write fails. [Idempotency](../../correctness-patterns/idempotency/README.md) builds it out, with everything that can crash in between.

**Afterwards it's hard to tell who sent twice.** In 2026 the Financial Ombudsman in Britain had to decide a complaint about card payments that arrived several times within seconds. The customer said that no human is so fast. The payment provider said that its platform had no fault. The ombudsman saw the log with different times and references, held a page that was refreshed for possible, and wrote that one couldn't be "completely certain" either way [[19]](#r19). A number made by the client, in each request and in the log, would have shown which attempts belonged together. That last sentence is our reading.

Sources: [[19]](#r19)

<a id="rt-17"></a>
## `RT-17` Proxy Retry Rules
<!-- Repeats |  | Which programs between client and server repeat a POST by themselves -->
Between Joana and the book are programs that may hand in her envelope again without telling her. The standard is strict with those in the middle: a proxy "MUST NOT automatically retry non-idempotent requests" [[1]](#r1). For the client it's a SHOULD NOT with two exceptions: it knows that this request is harmless to repeat, or it can tell that the first one was never carried out. The standard also describes the "riskier approach" of clients that guess, after a connection broke before any answer [[1]](#r1). The programs differ:

| Program | A POST after the connection broke |
|---|---|
| NGINX 1.30 | **not repeated** once anything was sent, the client gets 502. Repeated if the connection was never made, or with the setting `non_idempotent` [[20]](#r20)[[21]](#r21) |
| HAProxy 3.3 | only failed connections by default. `retry-on` can add more, for every method, and the manual calls it "very dangerous" for applications without protection against repeats. `disable-l7-retry` takes single requests out, for example every POST [[22]](#r22) |
| Envoy 1.37 | what `retry_on` lists. `reset` repeats whenever no answer came, `reset-before-request` only if the headers weren't sent yet. The manual names no exception for POST [[23]](#r23) |
| Go 1.27, `Transport`, HTTP/1.1 | only on a reused connection, and only with a body that can be read again (`GetBody`): repeated if nothing was written yet. **Repeated even after sending, if the request has the header `Idempotency-Key` or `X-Idempotency-Key`** and no answer had begun. On a new connection never [[24]](#r24)[[25]](#r25) |
| Chromium 159 | **repeated on a reused connection** if no part of an answer has arrived. The rule doesn't look at the method [[26]](#r26) |
| Node.js 26, `http.Agent` and `fetch` | not repeated, not even a GET (measured below) |

```text
$ python3 clients.py broken
http.Agent GET on a reused connection: client sees ECONNRESET, reusedSocket=true, server ran it 1 time(s)
http.Agent POST on a reused connection: client sees ECONNRESET, reusedSocket=true, server ran it 1 time(s)
fetch GET on a reused connection: client sees UND_ERR_SOCKET, server ran it 1 time(s)
fetch POST on a reused connection: client sees UND_ERR_SOCKET, server ran it 1 time(s)
```

**Why connections break so often.** Client and server keep a connection open for the next request, and each has its own limit for how long. NGINX keeps it for 60 s, Node.js closes after 6 s. So the service always closes first, and now and then a request is on its way at that moment:

```text
service   answer ─────────── 6 s idle ─────────── closes ──►
NGINX                                      POST ──►  ◄── reset     no order, the client gets 502
```

With a GET nobody notices, because NGINX hands it to the next server. With a POST it's a rare 502 without a line in the service's log. Since version 1.29.7 NGINX reuses connections to its servers by default [[27]](#r27), so an update to 1.30 can bring these 502s. The repair is one rule: **the side that sends requests closes first.** Give Node.js a `keepAliveTimeout` above NGINX's 60 s, for example 65 s. [5xx Server Errors](../../http-status-codes/5xx-server-errors/README.md) looks at 502 more closely.

- **`non_idempotent` isn't the repair.** It turns a rare 502 into a rare second order. Until version 1.9.13 of March 2016 NGINX repeated a POST after errors by default [[27]](#r27). [Idempotency](../../correctness-patterns/idempotency/README.md) tells that case.
- **Don't send `Idempotency-Key` to a server that ignores it.** Go takes the header as permission to repeat.

Sources: [[1]](#r1)[[20]](#r20)[[21]](#r21)[[22]](#r22)[[23]](#r23)[[24]](#r24)[[25]](#r25)[[26]](#r26)[[27]](#r27)

<a id="rt-18"></a>
## `RT-18` Redirects & Lost Methods
<!-- Repeats |  | Why 301 and 302 turn a POST into a GET, and what 307 and 308 repair -->
The shop has moved, and a sign on the door says where to. Joana walks there. Does she still have the envelope in her hand? That depends on the number on the sign. The program sends a POST of 58 bytes to an address that has moved, and prints what arrives at the new one:

```text
$ python3 clients.py redirects
301 -> GET with 0 B, Content-Type gone
302 -> GET with 0 B, Content-Type gone
303 -> GET with 0 B, Content-Type gone
307 -> POST with 58 B, Content-Type application/json
308 -> POST with 58 B, Content-Type application/json
```

301, 302 and 303 make a GET without a body. Joana arrives with empty hands. Only 307 and 308 keep the envelope. It wasn't planned that way:

| Year | Standard | What it says |
|---|---|---|
| 1996 | HTTP/1.0, RFC 1945 | 301 and 302 mustn't change the request. A note admits that some programs "erroneously" make a GET of it [[28]](#r28) |
| 1997 | HTTP/1.1, RFC 2068 | the same, and **303** is new, for those who want a GET [[29]](#r29) |
| 1999 | HTTP/1.1, RFC 2616 | "most" programs treat 302 like 303. **307** is new, for those who want to keep the POST [[30]](#r30) |
| 2015 | RFC 7538 | **308** is the permanent sister of 307 [[31]](#r31) |
| 2022 | RFC 9110 | the change is allowed for 301 and 302, "for historical reasons" [[1]](#r1). For browsers the Fetch standard makes it the rule [[2]](#r2) |

So a mistake that everybody made became the standard, and the original meaning got two new numbers. Say 303 when you want a GET, and 307 or 308 when the POST has to arrive. Go's client follows the same table, with one exception: if it can't read the body a second time, it doesn't follow a 307 or 308 and hands you that answer [[32]](#r32).

**The trap for APIs.** A program posts to `http://photos.example/orders`. The gateway answers 301 to `https://`. The program follows with a GET, gets the **list** of orders with a 200, and reports success. There's no order, and no log shows an error. Two rules prevent it: the client checks for 201 and a number, not for "2xx". And the server refuses a POST over plain `http://` with an error, because the password in it has crossed the network readable already.

[3xx Redirection](../../http-status-codes/3xx-redirection/README.md) owns the five numbers.

Sources: [[1]](#r1)[[2]](#r2)[[28]](#r28)[[29]](#r29)[[30]](#r30)[[31]](#r31)[[32]](#r32)

<a id="rc-19"></a>
## `RC-19` Commonwealth Bank, September 2019
<!-- Real Cases | A wrong answer, and an envelope read twice | A screen said "not gone through", and people paid again -->
The rule that this case breaks stands in [AN-09](#an-09): the screen says what's true.

**What people saw.** On Thursday, 5 September 2019, customers of Australia's largest bank paid something in its app or on its website NetBank. An error screen told them that the payment hadn't gone through. So some of them paid again.

![Three pictures of a customer. The screen says that the payment has not gone through, while the bank has one payment. The customer tries again, and the bank has two. Afterwards other banks have some of the money](./figures/error-screen.svg)
*Figure 15: The money had moved, and the screen said it hadn't. Drawn from the two reports, the words are ours.*

**What happened inside.** The payments had worked. Only the screen was wrong. One report speaks of a "defective error screen" [[33]](#r33). Why it appeared isn't in either report, so we count the technical cause as not public.

| When | What |
|---|---|
| Thursday, "very early" | payments run into the problem, in the bank's own words [[34]](#r34) |
| Thursday, 10 am | the bank says that some customers "may have tried making multiple payments", and that nobody will be left out of pocket [[34]](#r34) |
| Thursday, 5:30 pm | the fault is fixed [[34]](#r34). Some of the second payments are at other banks already |
| Friday | the bank calls it a small set of users, the report has heard of at least a couple of thousand doubled transactions [[33]](#r33). Customers are asked to call, so that the staff can arrange with the receiver to get the money back |

The hour isn't clear. iTnews places the doubled payments on Thursday afternoon. The bank's own sentences, which both reports quote, speak of the morning, and the first of them is from 10 am. We found no report by the bank itself or by a regulator, only these quoted statements.

**What was changed.** The bank says that it fixed the fault and was contacting the customers. How it was fixed isn't described.

**Our reading.** Nobody here made a mistake at the keyboard. The app told people "failed", and paying again was the right reaction to that. An answer that says "failed" about something that worked is worse than silence, because silence at least leaves a doubt. Two things help: a screen that knows a third state, "we don't know yet", and a number that stays the same when a person tries again after an error.

**In the language of the photo shop**: Mr. Albers took the envelope, wrote it into the book, and said "sorry, we're closed".

A press of a key that booked 8,000 pounds four times is told in [Double-Entry Ledgers](../../correctness-patterns/double-entry-ledgers/README.md).

Sources: [[33]](#r33)[[34]](#r34)

<a id="rc-20"></a>
## `RC-20` Fastify Content-Type, 2025 & 2026
<!-- Real Cases |  | One header, two readers, and an order that nobody checked -->
The rule for this case stands in [SE-06](#se-06): read the content type once.

**What people saw.** Nothing, and that was the trouble. Fastify is a framework for servers in Node.js. A program can give it a rule for each content type, such as "a JSON order needs a film". In April 2025 the project published a warning: with a slightly changed header the rules could be bypassed. The body was read all the same [[35]](#r35).

**What happened inside.** Two places in the code read the header, each in its own way. These are the lines of version 5.3.0:

```js
// lib/validation.js: which rule applies?                                   exact comparison
const contentType = request.headers['content-type']?.split(';', 1)[0]
const contentSchema = context[bodySchema][contentType]
if (contentSchema) { validatorFunction = contentSchema }                    // none found: no check

// lib/contentTypeParser.js: who can read the body?                         capitals don't matter
const caseInsensitiveContentType = contentType.toLowerCase()
```

![The header Application/JSON goes to two readers. The parser ignores capitals and reads the body as JSON. The check compares exactly, finds no rule and is skipped. Your code gets an unchecked body](./figures/two-readers.svg)
*Figure 16: Each reader is correct by its own rule. The hole is the difference between them.*

`Application/JSON` is a correct way to write the type, because capitals don't matter there. The parser knew that. The check didn't, found no rule under this name, and let the body pass. The two functions, rewritten in Python from the files of four versions, give this table. Fastify itself didn't run here [[36]](#r36)[[37]](#r37)[[38]](#r38)[[39]](#r39)[[40]](#r40):

```text
$ python3 two_readers.py
Content-Type                                     5.3.0               5.3.2               5.7.1               5.8.4
'application/json'                    read and checked    read and checked    read and checked    read and checked
'application/json; charset=utf-8'     read and checked    read and checked    read and checked    read and checked
'Application/JSON'                   READ, NOT CHECKED    read and checked    read and checked    read and checked
'application/json ;charset=utf-8'    READ, NOT CHECKED    read and checked    read and checked    read and checked
'application/json\ta'                     refused, 415        refused, 415   READ, NOT CHECKED        refused, 415
' application/json'                       refused, 415        refused, 415        refused, 415   READ, NOT CHECKED
'text/plain-json'                         refused, 415        refused, 415        refused, 415        refused, 415
```

**What was changed.** Each repair closed one hole, and the next one was a new difference between the same two readers (days of the versions: [[46]](#r46)):

| When | Hole | Affected, by the warning | Repaired in |
|---|---|---|---|
| 18 April 2025, CVE-2025-32442 | capitals, or a space before the `;` | 5.0.0 to 5.3.1, and 4.29.0 | 5.3.2 the same day, 4.29.1 ten days later. 5.3.1 "did not cover all problems" [[35]](#r35) |
| 2 February 2026, CVE-2026-25223 | a tab character after `application/json`. The parser stops at it, the check doesn't | all before 5.7.2 | 5.7.2 of 26 January, with a new reader for the parser [[41]](#r41)[[42]](#r42) |
| 14 April 2026, CVE-2026-33806 | a space **before** `application/json`. The new reader drops it. The check cuts at the first space and is left with nothing | 5.3.2 to 5.8.4 | 5.8.5: the check drops it too [[44]](#r44)[[45]](#r45) |

A CVE is a public number for a security hole. All three are rated "high". The second warning calls its hole "a regression or missed edge case" of the first repair, and the third names the line of the first repair that caused it. It also lists one more of the family, CVE-2026-3419, as closed before 5.8.4. The rewritten functions are narrower than two of the warnings: by them the tab passes in 5.7.1 but not in 5.3.2, and the leading space only with the parser that came in 5.7.2. For your own server the list of the warnings counts.

The third warning says that an attacker needs only this one space. Its proof hands the header to Fastify directly, without a network. Over HTTP/1.1 Node.js removes such a space before a program sees it (tried with 26.14.0, without Fastify). Other ways in, such as HTTP/2, we haven't tried.

**The condition** is the same for all three: only programs with **separate rules per content type** were affected. A program with one rule for every body was safe.

**Our reading.** Each repair taught one reader a habit of the other. In 5.8.5 the check still reads the header by itself, and a note in the code plans to use one result for both [[45]](#r45). That's the lasting repair: one reader whose result everybody uses, and "no rule found" has to mean refuse and not pass.

**In the language of the photo shop**: the man who opens the envelopes reads "Film" and "FILM" as the same word. The woman who checks them only has a list for "FILM", so she waves the others through.

Sources: [[35]](#r35)[[36]](#r36)[[37]](#r37)[[38]](#r38)[[39]](#r39)[[40]](#r40)[[41]](#r41)[[42]](#r42)[[44]](#r44)[[45]](#r45)

# Build your own
The photo shop as a program, in four small files. You need Python 3.9 or newer and nothing else. Save the files of the folder [`build`](build/) side by side. Each one imports the one before it and holds only what's new. Open a terminal (the window in which you type commands), type `cd` and the path of that folder, and start a step with `python3 step1.py`. Every program looks for a free port and ends by itself.

<a id="by-21"></a>
## `BY-21` Counter & Checks
<!-- Build Your Own | Four small files | Steps 1 and 2: take the envelope, look at the outside first, and three answers -->
A server in Python is a class with a method for each kind of request. `do_POST` is the counter. It reads as many bytes as `Content-Length` says, stores the fields, and answers 201 with the address.

```python
"""Step 1: a counter that stores each order and hands out its number. Run: python3 step1.py"""
import http.client, itertools, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qsl, urlencode

FORM = "application/x-www-form-urlencoded"
REPRINT = urlencode({"film": 58204, "size": "10x15", "finish": "glossy", "copies": 1})


class Counter(BaseHTTPRequestHandler):                       # one request = one visit to the counter
    def do_POST(self):
        body = self.rfile.read(int(self.headers["Content-Length"]))
        number = next(self.server.numbers)
        self.server.orders[number] = dict(parse_qsl(body.decode()))
        self.answer(201, f"order {number}", Location=f"/orders/{number}")

    def answer(self, status, text, **fields):
        self.send_response(status)
        for name, value in {**fields, "Content-Length": len(text.encode())}.items():
            self.send_header(name, str(value))
        self.end_headers()
        self.wfile.write(text.encode())

    def log_message(self, *args):                            # no log lines between our own
        pass


class Shop(ThreadingHTTPServer):                             # each request gets a thread of its own
    daemon_threads = True

    def __init__(self, counter=Counter, port=0):
        super().__init__(("127.0.0.1", port), counter)       # port 0: any free one
        self.orders, self.numbers = {}, itertools.count(58391)
        threading.Thread(target=self.serve_forever, daemon=True).start()


def send(shop, method, path, body=None, kind=FORM):
    line = http.client.HTTPConnection("127.0.0.1", shop.server_port, timeout=10)
    try:
        line.request(method, path, body, {} if body is None else {"Content-Type": kind})
        answer = line.getresponse()
        text = answer.read().decode()
    finally:
        line.close()
    where = answer.headers["Location"]
    print(f"{method} {path} -> {answer.status}" + (f", Location: {where}" if where else "") + "".join(f" | {t}" for t in text.splitlines()[:1]))
    return answer.status, where, text


if __name__ == "__main__":
    shop = Shop()
    send(shop, "POST", "/orders", REPRINT)
    send(shop, "POST", "/orders", REPRINT)
    for number, order in shop.orders.items():
        print(number, order)
    assert len(shop.orders) == 2                             # the same envelope twice: two orders
```

```text
$ python3 step1.py
POST /orders -> 201, Location: /orders/58391 | order 58391
POST /orders -> 201, Location: /orders/58392 | order 58392
58391 {'film': '58204', 'size': '10x15', 'finish': 'glossy', 'copies': '1'}
58392 {'film': '58204', 'size': '10x15', 'finish': 'glossy', 'copies': '1'}
```

The function `send` at the end plays the client. It sends Joana's envelope twice, and the shop has two orders with the same content. That's no bug in the program. It's what POST means.

Step 1 believes everything. An empty request is stored as an empty order. With a photo of a cat the program fails in the middle of the request, and the client gets no answer at all. A gigabyte is read into memory in one piece. And if the line breaks in the middle of `copies=12`, an order with `copies=1` is stored. Step 2 checks from the outside to the inside, and learns to answer the other two kinds of requests.

```python
"""Step 2: look at the envelope before you open it, and three kinds of answers. Run: python3 step2.py"""
import json, re
from step1 import FORM, REPRINT, Counter, Shop, parse_qsl, send

LARGEST = 10_000                                             # bytes. An order has about 50
SIZES = {"10x15": 50, "13x18": 80}                           # cents per print


class Refused(Exception):
    pass                                                     # carries a status and a sentence


class Careful(Counter):
    timeout = 10                                             # seconds of silence, then we close the line

    def do_POST(self):
        try:
            fields = self.read_body()
            work = {"/orders": self.order, "/posters/price": self.price, "/complaints": self.complaint}.get(self.path)
            if work is None:
                raise Refused(404, "nothing here takes a POST")
            work(fields)
        except Refused as no:
            self.answer(*no.args)

    def read_body(self):
        size = self.headers["Content-Length"] or ""
        if not re.fullmatch("[0-9]{1,15}", size):
            raise Refused(411, "say how long the body is")
        if int(size) > LARGEST:
            left = min(int(size), 100 * LARGEST)             # drop what's on its way, or our answer gets lost
            while left > 0 and (piece := self.rfile.read(min(left, LARGEST))):
                left -= len(piece)
            raise Refused(413, f"{LARGEST} bytes at most")
        kind = (self.headers["Content-Type"] or "").split(";")[0].strip().lower()     # read once, for everybody
        body = self.rfile.read(int(size))
        if len(body) < int(size):                            # the line broke: half an order is no order
            raise Refused(400, "the body broke off")
        try:
            fields = {FORM: lambda: dict(parse_qsl(body.decode())), "application/json": lambda: json.loads(body)}[kind]()
        except KeyError:
            raise Refused(415, f"can't read {kind or 'a body without a type'}")
        except (ValueError, RecursionError):                 # not UTF-8, not JSON, or 5,000 brackets deep
            raise Refused(400, "the body is damaged")
        if not isinstance(fields, dict):
            raise Refused(422, "fields with names, please")
        return {name: str(value) for name, value in fields.items()}

    def order(self, fields):
        if fields.get("size") not in SIZES or fields.get("copies", "1") not in list("123456789") or not fields.get("film", "").isdecimal():
            raise Refused(422, "which film, 10x15 or 13x18, and 1 to 9 copies?")
        self.created(self.store(fields))

    def store(self, fields):
        number = next(self.server.numbers)
        self.server.orders[number] = fields
        return number

    def created(self, number):                               # 201: it exists, here is its address
        self.answer(201, f"order {number}", Location=f"/orders/{number}")

    def price(self, fields):                                 # 200: a calculation, nothing is stored
        self.answer(200, "a poster costs 18 dollars")

    def complaint(self, fields):                             # 202: received, and nothing promised
        self.answer(202, "we'll look into it")


if __name__ == "__main__":
    shop = Shop(Careful)
    as_json = json.dumps(dict(parse_qsl(REPRINT)))
    print("--- three answers")
    send(shop, "POST", "/orders", REPRINT)
    send(shop, "POST", "/orders", as_json, "Application/JSON; charset=utf-8")
    send(shop, "POST", "/posters/price", "size=50x70")
    send(shop, "POST", "/complaints", "text=scratched")
    print("--- five refusals")
    send(shop, "POST", "/orders", b"x" * 20_000)
    send(shop, "POST", "/orders", "<film>58204</film>", "text/xml")
    send(shop, "POST", "/orders", as_json[:-9], "application/json")
    send(shop, "POST", "/orders", as_json.replace("10x15", "9x9"), "application/json")
    send(shop, "POST", "/order", REPRINT)
    print(len(shop.orders), "orders stored")
    assert len(shop.orders) == 2
```

```text
$ python3 step2.py
--- three answers
POST /orders -> 201, Location: /orders/58391 | order 58391
POST /orders -> 201, Location: /orders/58392 | order 58392
POST /posters/price -> 200 | a poster costs 18 dollars
POST /complaints -> 202 | we'll look into it
--- five refusals
POST /orders -> 413 | 10000 bytes at most
POST /orders -> 415 | can't read text/xml
POST /orders -> 400 | the body is damaged
POST /orders -> 422 | which film, 10x15 or 13x18, and 1 to 9 copies?
POST /order -> 404 | nothing here takes a POST
2 orders stored
```

What's new:

- **The type is read once**, without parameters and in small letters. The second order says `Application/JSON; charset=utf-8` and is read like any other.
- **The order of the checks**: length, size, type, form, meaning. The cheap ones come first, and of a body that's too large only 10,000 bytes at a time are in memory.
- **No length, no service.** A body in pieces (`chunked`) gets a 411 here. It keeps the program short. A real server counts while it reads.
- **The loop before the 413** looks odd. It throws away what is already on its way, up to 1 MB. Without it the client may never see the answer ([WI-14](#wi-14)).
- **Fewer bytes than announced**: if the line broke, the order is refused as a whole. If the client just falls silent, `timeout` closes the line after 10 seconds.

<a id="by-22"></a>
## `BY-22` Page, Reload & Lost Answers
<!-- Build Your Own |  | Steps 3 and 4: a redirect for the browser, and a number of the customer's own -->
Now a page with a form. Two versions of the shop differ in one method: `created` answers with a page, or with a 303. The class `Browser` does what [AN-08](#an-08) describes. It remembers the request behind the page.

```python
"""Step 3: a page with a form, and what "reload" does. Run: python3 step3.py, or python3 step3.py serve"""
import html, sys, time
from step1 import REPRINT, Shop, send
from step2 import Careful

PAGE = """<!doctype html><title>%s</title>
<h1>Photo shop</h1><form method="post" action="/orders">Film <input name="film" value="58204">
<select name="size"><option>10x15<option>13x18</select> <button>Send the order</button></form>"""


class AnswersWithPage(Careful):                              # the page is the answer to the POST
    def do_GET(self):
        number = self.path.rsplit("/", 1)[-1]
        if self.path == "/":
            return self.page(200, "Order prints")
        order = {str(n): order for n, order in self.server.orders.items()}.get(number)
        if not order:
            return self.page(404, "No such order")
        self.page(200, f"Order {number}, film {order['film']}")

    def page(self, status, title):
        self.answer(status, PAGE % html.escape(title), **{"Content-Type": "text/html; charset=utf-8"})

    def created(self, number):
        self.page(200, f"Thank you! Order {number}")


class AnswersWithRedirect(AnswersWithPage):                  # Post/Redirect/Get
    def created(self, number):
        self.answer(303, "", Location=f"/orders/{number}")


class Browser:                                               # remembers the request behind the page on the screen
    def __init__(self, shop):
        self.shop = shop

    def open(self, method, path, body=None):
        self.last = (method, path, body)
        status, where, text = send(self.shop, method, path, body)
        if status == 303:
            self.open("GET", where)                          # a 303 is always followed with a GET

    def reload(self):
        print("   reload:", end=" ")
        self.open(*self.last)


if __name__ == "__main__":
    if sys.argv[1:] == ["serve"]:
        shops = [Shop(AnswersWithPage), Shop(AnswersWithRedirect)]
        print("open in a browser, send the form, then press reload. Ctrl+C ends it")
        print(f"page as the answer: http://127.0.0.1:{shops[0].server_port}/   redirect: http://127.0.0.1:{shops[1].server_port}/")
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            sys.exit()
    for counter, expected in ((AnswersWithPage, 2), (AnswersWithRedirect, 1)):
        print("---", counter.__name__)
        shop = Shop(counter)
        browser = Browser(shop)
        browser.open("POST", "/orders", REPRINT)
        browser.reload()
        print("  ", len(shop.orders), "order(s) stored")
        assert len(shop.orders) == expected
```

```text
$ python3 step3.py
--- AnswersWithPage
POST /orders -> 200 | <!doctype html><title>Thank you! Order 58391</title>
   reload: POST /orders -> 200 | <!doctype html><title>Thank you! Order 58392</title>
   2 order(s) stored
--- AnswersWithRedirect
POST /orders -> 303, Location: /orders/58391
GET /orders/58391 -> 200 | <!doctype html><title>Order 58391, film 58204</title>
   reload: GET /orders/58391 -> 200 | <!doctype html><title>Order 58391, film 58204</title>
   1 order(s) stored
```

`python3 step3.py serve` starts both shops for your real browser and prints their addresses. Send the form and press reload. By the HTML standard the first shop gets the POST again and the second only a GET. How your browser words its question, and whether it asks, we haven't tried.

Step 4 loses the answer. `LosesAnswers` stores the order and then closes the connection without a word. `KnowsNumbers` adds the book.

```python
"""Step 4: the answer gets lost, and a number of the customer's own. Run: python3 step4.py"""
import http.client, threading
from step1 import REPRINT, Shop, send
from step2 import Careful, Refused


class LosesAnswers(Careful):                                 # stores the order, then the line goes dead
    def created(self, number):
        if self.server.lose > 0:
            self.server.lose -= 1
            self.close_connection = True                     # leave without a word
            return
        super().created(number)


class KnowsNumbers(LosesAnswers):                            # the shop's book: own number -> order number
    def store(self, fields):
        mine = fields.get("mine")
        if not mine:
            return super().store(fields)
        with self.server.lock:                               # look and write in one step
            if mine not in self.server.book:
                self.server.book[mine] = super().store(fields)
        number = self.server.book[mine]
        if self.server.orders[number] != fields:
            raise Refused(422, f"{mine} is another order: /orders/{number}")
        return number


def shop_that_loses(counter, lose):
    shop = Shop(counter)
    shop.lose, shop.lock, shop.book = lose, threading.Lock(), {}
    return shop


def until_answered(shop, body, tries=5):
    for attempt in range(1, tries + 1):
        try:
            return send(shop, "POST", "/orders", body)
        except (http.client.HTTPException, OSError) as lost:
            print(f"POST /orders -> no answer ({type(lost).__name__}), attempt {attempt}")
    raise SystemExit("gave up, and still knows nothing")


if __name__ == "__main__":
    for title, counter, body, expected in (("no number", LosesAnswers, REPRINT, 2), ("own number J-7", KnowsNumbers, REPRINT + "&mine=J-7", 1)):
        print("---", title)
        shop = shop_that_loses(counter, lose=1)
        until_answered(shop, body)
        print("stored:", list(shop.orders))
        assert len(shop.orders) == expected
    print("--- the same number on another envelope")
    status, _, _ = send(shop, "POST", "/orders", REPRINT.replace("copies=1", "copies=3") + "&mine=J-7")
    assert status == 422 and len(shop.orders) == 1
```

```text
$ python3 step4.py
--- no number
POST /orders -> no answer (RemoteDisconnected), attempt 1
POST /orders -> 201, Location: /orders/58392 | order 58392
stored: [58391, 58392]
--- own number J-7
POST /orders -> no answer (RemoteDisconnected), attempt 1
POST /orders -> 201, Location: /orders/58391 | order 58391
stored: [58391]
--- the same number on another envelope
POST /orders -> 422 | J-7 is another order: /orders/58391
```

In the first run the customer got one answer, 58392, and the shop has two orders. In the second run the shop finds J-7 and gives the first number again. The last request uses J-7 for something else, three copies, and is refused with 422. Otherwise the customer would believe that three copies are coming. Real services also mark the repeat, for example with the header `Idempotent-Replayed: true`, and answer 409 while the first request is still running. [Idempotency](../../correctness-patterns/idempotency/README.md) has these messages.

The book here is a dictionary in memory, for one customer. A real one is a table with a unique index on (customer, number), saved together with the order.

<a id="by-23"></a>
## `BY-23` Break & Measure
<!-- Build Your Own |  | Press "Send" twice in the same moment, and see which rule holds -->
This program breaks the shop on purpose. It sends two presses with the same J-7, once one after the other and once together. "Together" isn't left to luck. The gap between looking and storing is the moment in which the shop makes an order number. A barrier holds the first press there until the second one has looked too, or stands at the lock.

```python
"""Break it: "Send" is pressed twice. Run: python3 break_it.py"""
import contextlib, io, itertools, threading
from step1 import REPRINT, send
from step4 import KnowsNumbers, LosesAnswers, shop_that_loses


class LooksFirst(KnowsNumbers):                              # the tempting way: look, and store a moment later
    def store(self, fields):
        found = self.server.book.get(fields["mine"])
        if found:
            return found
        number = super(KnowsNumbers, self).store(fields)
        self.server.book[fields["mine"]] = number
        return number


class SlowNumbers:                                           # making an order number takes a moment: that's the gap
    def __init__(self, gap):
        self.gap, self.numbers = gap, itertools.count(58391)

    def __next__(self):
        self.gap()
        return next(self.numbers)


class Door:                                                  # a lock that counts who had to wait
    def __init__(self, gap):
        self.lock, self.gap, self.waited = threading.Lock(), gap, 0

    def __enter__(self):
        if not self.lock.acquire(blocking=False):
            self.waited += 1
            self.gap()                                       # tells the one inside: somebody stands at the door
            self.lock.acquire()

    def __exit__(self, *error):
        self.lock.release()


def press_twice(counter, together):
    shop, told = shop_that_loses(counter, lose=0), []
    gap = threading.Barrier(2, timeout=5).wait if together else lambda: None      # together: nobody goes on alone
    shop.numbers, shop.lock = SlowNumbers(gap), Door(gap)
    presses = [threading.Thread(target=lambda: told.append(send(shop, "POST", "/orders", REPRINT + "&mine=J-7")[1][-5:])) for _ in range(2)]
    for press in presses:
        press.start()
        if not together:
            press.join()                                     # one after the other
    for press in presses:
        press.join()
    return len(shop.orders), " ".join(sorted(told)), shop.lock.waited


if __name__ == "__main__":
    print(f"{'orders stored after two presses':34}{'one by one':>12}{'together':>10}{'numbers told':>15}{'waited at the lock':>20}")
    for name, counter, expected in (("no rule", LosesAnswers, (2, 2, 0)), ("look first, store a moment later", LooksFirst, (1, 2, 0)),
                                    ("look and store under one lock", KnowsNumbers, (1, 1, 1))):
        with contextlib.redirect_stdout(io.StringIO()):
            alone, both = press_twice(counter, False), press_twice(counter, True)
        print(f"{name:34}{alone[0]:12}{both[0]:10}{both[1]:>15}{both[2]:20}")
        assert (alone[0], both[0], both[2]) == expected
```

```text
$ python3 break_it.py
orders stored after two presses     one by one  together   numbers told  waited at the lock
no rule                                      2         2    58391 58392                   0
look first, store a moment later             1         2    58391 58392                   0
look and store under one lock                1         1    58391 58391                   1
```

The second row is the dangerous one. `LooksFirst` passes every test in which a person taps twice slowly. It fails only when both are in the gap at once, and then it says 201 two times, with two numbers.

The third row proves the lock. The first press was held in the same gap, and the second one had to wait once at the lock. When it got in, J-7 was in the book, and it was told the same number, 58391.

The lock works because there's one process with one memory. With two servers each would have its own lock, and Ms. Rhee's wouldn't stop Mr. Albers. There the database has to be the one that says no.

**Measure it**: `python3 loss.py` in the folder above counts double orders on a bad line. Change `.02, .02` to your own guess.

<a id="by-24"></a>
## `BY-24` Exercises
<!-- Build Your Own |  | Four extensions with complete answers -->
**1. A complaint with an address (easy).** `/complaints` answers 202 and nothing else. Give each complaint a number and an address at which one can ask how it's going.

<details><summary>Answer</summary>

```python
"""Exercise 1: a complaint gets a place where one can ask. Run: python3 ex1.py"""
from step1 import Shop, send
from step2 import Careful


class FollowsUp(Careful):
    def complaint(self, fields):
        number = len(self.server.complaints) + 1
        self.server.complaints[number] = "somebody is looking at it"
        self.answer(202, f"we'll look into it, ask at /complaints/{number}", Location=f"/complaints/{number}")

    def do_GET(self):
        for number, state in self.server.complaints.items():
            if self.path == f"/complaints/{number}":
                return self.answer(200, state)
        self.answer(404, "no such complaint")


shop = Shop(FollowsUp)
shop.complaints = {}
_, where, _ = send(shop, "POST", "/complaints", "text=scratched")
send(shop, "GET", where)
shop.complaints[1] = "new prints lie at the counter"         # Mr. Albers has done his part
assert send(shop, "GET", where)[2].startswith("new prints")
```

```text
$ python3 ex1.py
POST /complaints -> 202, Location: /complaints/1 | we'll look into it, ask at /complaints/1
GET /complaints/1 -> 200 | somebody is looking at it
GET /complaints/1 -> 200 | new prints lie at the counter
```

The 202 stays as noncommittal as before. What's new is that the customer has a place to ask. The address is in the text too, because the standard doesn't define `Location` for 202.

</details>

**2. Cancel twice, print again twice (medium).** Add two actions, `POST /orders/58391/cancel` and `POST /orders/58391/print-again`, and send each one twice. Which one needs a number of the customer's own?

<details><summary>Answer</summary>

```python
"""Exercise 2: cancel twice, and print again twice. Run: python3 ex2.py"""
from step1 import REPRINT, Shop, send
from step2 import Careful, Refused


class Actions(Careful):
    def do_POST(self):
        _, place, number, *action = self.path.split("/") + [""] * 2
        order = self.server.orders.get(int(number)) if place == "orders" and number.isascii() and number.isdigit() else None
        if order is None:
            return super().do_POST()                         # /orders and the others, as before
        try:
            self.read_body()
            if action[0] == "cancel":
                if order.get("state") == "printed":
                    raise Refused(409, "too late, the prints are ready")
                order["state"] = "canceled"                  # a second time it's canceled already
            elif action[0] == "print-again":
                if order.get("state") == "canceled":
                    raise Refused(409, "this order is canceled")
                order["sets"] = order.get("sets", 1) + 1     # a second time there's one set more
            else:
                raise Refused(404, "no such action")
            self.answer(200, f"order {number}: {order.get('state', 'open')}, {order.get('sets', 1)} set(s)")
        except Refused as no:
            self.answer(*no.args)


shop = Shop(Actions)
for action in ("print-again", "print-again", "cancel", "cancel"):
    if not shop.orders:
        send(shop, "POST", "/orders", REPRINT)
    send(shop, "POST", f"/orders/58391/{action}", "")
assert shop.orders[58391]["sets"] == 3 and shop.orders[58391]["state"] == "canceled"
```

```text
$ python3 ex2.py
POST /orders -> 201, Location: /orders/58391 | order 58391
POST /orders/58391/print-again -> 200 | order 58391: open, 2 set(s)
POST /orders/58391/print-again -> 200 | order 58391: open, 3 set(s)
POST /orders/58391/cancel -> 200 | order 58391: canceled, 3 set(s)
POST /orders/58391/cancel -> 200 | order 58391: canceled, 3 set(s)
```

`cancel` names a state, so the second time changes nothing. `print-again` adds one, so twice adds two. After a cancel it answers 409. If its answer gets lost, the customer can't repeat it safely, and it needs a number like J-7. (Two requests at the same moment would need a lock here as well.)

</details>

**3. Ask instead of sending again (medium).** The answer to an order with J-7 gets lost. Let the client ask `GET /orders?mine=J-7`. Build the case in which "nothing there" is the wrong thing to believe.

<details><summary>Answer</summary>

```python
"""Exercise 3: ask before you send again. Run: python3 ex3.py"""
import http.client, threading
from step1 import FORM, REPRINT, send
from step4 import KnowsNumbers, shop_that_loses


class SlowShop(KnowsNumbers):
    def store(self, fields):
        self.server.arrived.set()
        self.server.go_on.wait(10)                           # the server is still busy with this order
        return super().store(fields)

    def created(self, number):
        super().created(number)
        self.server.stored.set()

    def do_GET(self):
        found = self.server.book.get(self.path.partition("/orders?mine=")[2])
        self.answer(200, f"order {found}" if found else "nothing under this number, so far")


shop = shop_that_loses(SlowShop, lose=1)
shop.arrived, shop.go_on, shop.stored = threading.Event(), threading.Event(), threading.Event()
line = http.client.HTTPConnection("127.0.0.1", shop.server_port, timeout=10)
line.request("POST", "/orders", REPRINT + "&mine=J-7", {"Content-Type": FORM})
assert shop.arrived.wait(10)
line.sock.settimeout(0.3)                                    # an impatient client
try:
    line.getresponse()
except OSError:
    print("POST /orders -> no answer in time")
line.close()
first = send(shop, "GET", "/orders?mine=J-7")[2]
shop.go_on.set()                                             # now the server finishes its work
assert shop.stored.wait(10)
second = send(shop, "GET", "/orders?mine=J-7")[2]
assert first.startswith("nothing") and second == "order 58391"
```

```text
$ python3 ex3.py
POST /orders -> no answer in time
GET /orders?mine=J-7 -> 200 | nothing under this number, so far
GET /orders?mine=J-7 -> 200 | order 58391
```

The client gave up while the server was still working. "Nothing so far" was true at that moment, and a moment later there was an order. A client that believes the first answer and orders without a number has two. It would have to wait until both time limits are over ([DE-10](#de-10)). Sending the order again with J-7 has no such doubt.

</details>

**4. The page brings the number (hard).** People don't invent J-7. Let the page with the form carry a hidden random number, made when the page is opened. Then press "Send" twice at once on one page, and once each in two tabs.

<details><summary>Answer</summary>

```python
"""Exercise 4: the page brings its own number. Run: python3 ex4.py"""
import contextlib, html, http.client, io, re, secrets, threading
from step1 import REPRINT, send
from step3 import PAGE, AnswersWithRedirect, Browser
from step4 import KnowsNumbers, shop_that_loses


class NumberedPage(AnswersWithRedirect, KnowsNumbers):    # the redirect of step 3, the book of step 4
    def page(self, status, title):
        hidden = f'<input type="hidden" name="mine" value="{secrets.token_hex(8)}">'
        self.answer(status, (PAGE % html.escape(title)).replace("<button>", hidden + "<button>"), **{"Content-Type": "text/html; charset=utf-8"})


class Tab(Browser):
    def __init__(self, shop):
        super().__init__(shop)
        self.mine = re.search(r'name="mine" value="(\w+)"', fetch(shop)).group(1)     # made when the page was opened

    def press_send(self):
        self.open("POST", "/orders", REPRINT + "&mine=" + self.mine)


def fetch(shop):
    line = http.client.HTTPConnection("127.0.0.1", shop.server_port, timeout=10)
    line.request("GET", "/")
    page = line.getresponse().read().decode()
    line.close()
    return page


def press(tabs):
    presses = [threading.Thread(target=tab.press_send) for tab in tabs]
    [p.start() for p in presses], [p.join() for p in presses]


for name, tabs_open, presses, expected in (("one page, pressed twice", 1, 2, 1), ("two tabs, pressed once each", 2, 1, 2)):
    shop = shop_that_loses(NumberedPage, lose=0)
    tabs = [Tab(shop) for _ in range(tabs_open)]
    with contextlib.redirect_stdout(io.StringIO()):          # two threads would mix their lines
        press(tabs * presses)
    print(f"{name}: {len(shop.orders)} order(s)")
    assert len(shop.orders) == expected
```

```text
$ python3 ex4.py
one page, pressed twice: 1 order(s)
two tabs, pressed once each: 2 order(s)
```

One page has one number, so two presses are one order. Two tabs are two pages with two numbers, and the shop has no way to see that they're the same wish. Whoever wants to catch that needs a rule about the thing itself, for example "a shopping cart can become one order".

</details>

The other programs of this page: `times.py` (the times of both slow motions and the sums), `wire.py` (the bytes), `limits.py` (100 Continue), `loss.py` (double orders), `two_readers.py` (Fastify), `clients.py` and `repeat_lab.mjs` (what Node.js does, needs Node.js).

# Reference
What gets mixed up, the formulas, the words and the sources.

<a id="rf-25"></a>
## `RF-25` Common Mistakes
<!-- Reference | Look it up | Ten sentences about POST that sound right -->
| What people say | What's true |
|---|---|
| "POST means create" | it means "process this by your own rules". PUT creates too |
| "No answer means it failed" | the order may exist. Only an error before sending proves that nothing was done |
| "A longer time limit solves it" | it makes silence rarer. The last message can still get lost |
| "The button is switched off, so nobody sends twice" | reload, a second tab and the browser itself don't use the button |
| "We look first whether the order exists" | two requests can look at the same moment. The database has to refuse the second one |
| "Equal orders within a minute are duplicates" | they may be two sets for two grandmothers |
| "Redirect after a POST: 302" | works in browsers, by an old mistake. 303 says what you mean |
| "301 from http to https is enough for an API" | the POST becomes a GET, and the client reports success |
| "POST is safer than GET because the data isn't in the address" | it stays out of the address and the usual access logs, but without https everybody on the way reads both |
| "JSON for everything, also for photos" | a third more bytes. Multipart sends them as they are |

<a id="rf-26"></a>
## `RF-26` Formulas & Glossary
<!-- Reference |  | The sums of this page in one place, and terms with an everyday image -->
```text
$ python3 times.py sums
double orders a day: 1000 x 0.02 / (1 - 0.02) = 20.4, at 12 dollars = 245 dollars
2,000,000 orders a day, 1 in 1,000 without an answer: 2,000
the redirect costs 85 ms once; Location without a body costs 85 ms for the next question
a real no: 10 s (last start) + 10 s (longest work) = 20 s
2 presses 200 ms apart, answer after 380 ms: the second is sent 180 ms before the first answer
```

| Question | Formula | Here |
|---|---|---|
| Double orders per order, if everybody sends again until an answer comes | b / (1 − b), b = share of lost answers | 0.0204 |
| Customers without an answer after one try | 1 − (1 − a)(1 − b), a = share of lost requests | 3.96 % |
| A "nothing there" that counts | time limit of the client + time limit of the server | 20 s |
| Cost of Post/Redirect/Get | one more trip there and back + reading | 85 ms |
| A photo as base64 in JSON | 4/3 of its size | 4 MB for 3 MB |

| Term | Meaning | Everyday image |
|---|---|---|
| Ambiguous result | no answer, so done or not done | the strip is in somebody's pocket |
| Action endpoint | an address that stands for a verb, such as `/cancel` | a button on a machine |
| Base64 | writes three bytes as four letters | spelling a word on the phone |
| Boundary | the line between two parts of a multipart body | the divider in a folder |
| `Expect: 100-continue` | asks before sending a large body | "I have a sofa, do you take it?" |
| Idempotent | twice has the same effect as once | pressing the elevator button again |
| `Location` | header with the address of the new thing | the number on the strip |
| Post/Redirect/Get | answers a form with a 303 to a page | the shop gives you a strip, and you can look at it as often as you like |
| Preflight | the question a browser asks before some requests to other websites | ringing the bell before you walk in |
| Proxy, gateway | a program between client and server that passes messages on | the porter |
| Reused connection | a second request on an open connection | staying on the phone for the next question |
| Unique index | a list in the database that refuses a second entry with the same value | a book with one line per number |

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | RFC 9110, *HTTP Semantics*, sections 9.2.2, 9.3.3, 10.1.1, 10.2.2, 15.3.2, 15.3.3, 15.4, 2022 [link](https://www.rfc-editor.org/rfc/rfc9110.txt) | `read` |
| <a id="r2"></a>2 | WHATWG, *Fetch Standard*, CORS-safelisted request-header and HTTP-redirect fetch, as of December 2026 [link](https://fetch.spec.whatwg.org/) | `read` |
| <a id="r3"></a>3 | RFC 5023, *The Atom Publishing Protocol*, section 9.2.1, 2007 [link](https://www.rfc-editor.org/rfc/rfc5023.txt) | `read` |
| <a id="r4"></a>4 | Google, AIP-133, "Standard methods: Create", user-specified IDs [link](https://google.aip.dev/133) | `read` |
| <a id="r5"></a>5 | Google, AIP-136, "Custom methods" [link](https://google.aip.dev/136) | `read` |
| <a id="r6"></a>6 | Stripe API Reference, "Capture a PaymentIntent" [link](https://docs.stripe.com/api/payment_intents/capture?locale=en-US) | `read` |
| <a id="r7"></a>7 | RFC 10008, *The HTTP QUERY Method*, 2026 [link](https://www.rfc-editor.org/rfc/rfc10008.txt) | `read` |
| <a id="r8"></a>8 | NGINX 1.30.9, `ngx_http_upstream_keepalive_module.c`, idle timeout 60,000 ms [link](https://raw.githubusercontent.com/nginx/nginx/release-1.30.9/src/http/modules/ngx_http_upstream_keepalive_module.c) | `read` |
| <a id="r9"></a>9 | Node.js 26.14.0, `http.md`, `server.keepAliveTimeout` and `keepAliveTimeoutBuffer` [link](https://raw.githubusercontent.com/nodejs/node/v26.14.0/doc/api/http.md) | `read` |
| <a id="r10"></a>10 | WHATWG, *HTML Standard*, section 7.4 "Navigation and session history", POST resource, as of December 2026 [link](https://html.spec.whatwg.org/multipage/browsing-the-web.html) | `read` |
| <a id="r11"></a>11 | Chromium 159.0.8154.113, `components/error_page_strings.grdp` [link](https://chromium.googlesource.com/chromium/src/+/refs/tags/159.0.8154.113/components/error_page_strings.grdp) | `read` |
| <a id="r12"></a>12 | RFC 7578, *Returning Values from Forms: multipart/form-data*, sections 4.1 and 4.2, 2015 [link](https://www.rfc-editor.org/rfc/rfc7578.txt) | `read` |
| <a id="r13"></a>13 | Chromium 159.0.8154.113, `form_data_encoder.cc`, the boundary [link](https://raw.githubusercontent.com/chromium/chromium/d5259508ce2741a8a95a777bc5322901f84ffbf2/third_party/blink/renderer/platform/network/form_data_encoder.cc) | `read` |
| <a id="r14"></a>14 | NGINX manual, `client_max_body_size` and `lingering_close` [link](https://nginx.org/en/docs/http/ngx_http_core_module.html) | `read` |
| <a id="r15"></a>15 | Express `body-parser` 2.2.0, README, `limit` [link](https://raw.githubusercontent.com/expressjs/body-parser/v2.2.0/README.md) | `read` |
| <a id="r16"></a>16 | Go 1.27.0, `net/http/request.go`, `parsePostForm` [link](https://raw.githubusercontent.com/golang/go/go1.27.0/src/net/http/request.go) | `read` |
| <a id="r17"></a>17 | curl 8.17.0, `lib/http.h`, `EXPECT_100_THRESHOLD` [link](https://raw.githubusercontent.com/curl/curl/curl-8_17_0/lib/http.h) | `read` |
| <a id="r18"></a>18 | curl 8.17.0, manual of `--expect100-timeout` [link](https://raw.githubusercontent.com/curl/curl/curl-8_17_0/docs/cmdline-opts/expect100-timeout.md) | `read` |
| <a id="r19"></a>19 | Financial Ombudsman Service, decision DRN-6269975, 2026 [link](https://www.financial-ombudsman.org.uk/decision/DRN-6269975.pdf) | `read` |
| <a id="r20"></a>20 | NGINX 1.30.9, `ngx_http_upstream.c`, `ngx_http_upstream_next` [link](https://raw.githubusercontent.com/nginx/nginx/release-1.30.9/src/http/ngx_http_upstream.c) | `read` |
| <a id="r21"></a>21 | NGINX manual, `proxy_next_upstream` [link](https://nginx.org/en/docs/http/ngx_http_proxy_module.html) | `read` |
| <a id="r22"></a>22 | HAProxy 3.3.0, configuration manual, `retry-on` [link](https://raw.githubusercontent.com/haproxy/haproxy/v3.3.0/doc/configuration.txt) | `read` |
| <a id="r23"></a>23 | Envoy 1.37.0, manual of the router filter, `x-envoy-retry-on` [link](https://raw.githubusercontent.com/envoyproxy/envoy/v1.37.0/docs/root/configuration/http/http_filters/router_filter.rst) | `read` |
| <a id="r24"></a>24 | Go 1.27.0, `net/http/transport.go`, `shouldRetryRequest` [link](https://raw.githubusercontent.com/golang/go/go1.27.0/src/net/http/transport.go) | `read` |
| <a id="r25"></a>25 | Go 1.27.0, `net/http/request.go`, `isReplayable` [link](https://raw.githubusercontent.com/golang/go/go1.27.0/src/net/http/request.go) | `read` |
| <a id="r26"></a>26 | Chromium 159.0.8154.113, `net/http/http_network_transaction.cc`, `HandleIOError` and `ShouldResendRequest` [link](https://raw.githubusercontent.com/chromium/chromium/d5259508ce2741a8a95a777bc5322901f84ffbf2/net/http/http_network_transaction.cc) | `read` |
| <a id="r27"></a>27 | NGINX changes: 1.9.13 (non-idempotent requests), 1.29.7 (upstream keepalive by default) [link](https://nginx.org/en/CHANGES) | `read` |
| <a id="r28"></a>28 | RFC 1945, *HTTP/1.0*, section 9.3, 1996 [link](https://www.rfc-editor.org/rfc/rfc1945.txt) | `read` |
| <a id="r29"></a>29 | RFC 2068, *HTTP/1.1*, sections 10.3.3 and 10.3.4, 1997 [link](https://www.rfc-editor.org/rfc/rfc2068.txt) | `read` |
| <a id="r30"></a>30 | RFC 2616, *HTTP/1.1*, section 10.3.3, 1999 [link](https://www.rfc-editor.org/rfc/rfc2616.txt) | `read` |
| <a id="r31"></a>31 | RFC 7538, *Status Code 308*, 2015 [link](https://www.rfc-editor.org/rfc/rfc7538.txt) | `read` |
| <a id="r32"></a>32 | Go 1.27.0, `net/http/client.go`, `redirectBehavior` [link](https://raw.githubusercontent.com/golang/go/go1.27.0/src/net/http/client.go) | `read` |
| <a id="r33"></a>33 | iTnews, "CBA Netbank app error causes mistaken multiple payments", 6 September 2019 [link](https://www.itnews.com.au/news/cba-netbank-app-error-causes-mistaken-multiple-payments-530665) | `read` |
| <a id="r34"></a>34 | Yahoo Finance Australia, "Major bank app glitch left customers making multiple payments", 6 September 2019, with the bank's statements [link](https://au.finance.yahoo.com/news/cba-commbank-netbank-app-glitch-customers-multipe-payments-053942455.html) | `read` |
| <a id="r35"></a>35 | Fastify, security advisory GHSA-mg2h-6x62-wpwc, 18 April 2025 [link](https://github.com/fastify/fastify/security/advisories/GHSA-mg2h-6x62-wpwc) | `read` |
| <a id="r36"></a>36 | Fastify 5.3.0, `lib/validation.js` [link](https://raw.githubusercontent.com/fastify/fastify/v5.3.0/lib/validation.js) | `read` |
| <a id="r37"></a>37 | Fastify 5.3.0, `lib/contentTypeParser.js`, `getParser` [link](https://raw.githubusercontent.com/fastify/fastify/v5.3.0/lib/contentTypeParser.js) | `read` |
| <a id="r38"></a>38 | Fastify 5.3.2, `lib/validation.js`, `getEssenceMediaType` [link](https://raw.githubusercontent.com/fastify/fastify/v5.3.2/lib/validation.js) | `read` |
| <a id="r39"></a>39 | Fastify 5.7.1, `lib/validation.js` [link](https://raw.githubusercontent.com/fastify/fastify/v5.7.1/lib/validation.js) | `read` |
| <a id="r40"></a>40 | Fastify 5.7.1, `lib/content-type-parser.js`, `getParser` [link](https://raw.githubusercontent.com/fastify/fastify/v5.7.1/lib/content-type-parser.js) | `read` |
| <a id="r41"></a>41 | Fastify, security advisory GHSA-jx2c-rxcm-jvmq, 2 February 2026 [link](https://github.com/fastify/fastify/security/advisories/GHSA-jx2c-rxcm-jvmq) | `read` |
| <a id="r42"></a>42 | Fastify 5.8.4, `lib/content-type.js`. The file of 5.7.2 was opened too: it's shorter, and drops the leading space in the same way [link](https://raw.githubusercontent.com/fastify/fastify/v5.8.4/lib/content-type.js) | `read` |
| <a id="r43"></a>43 | WHATWG, *HTML Standard*, section "Form control infrastructure", multipart/form-data encoding algorithm, as of December 2026 [link](https://html.spec.whatwg.org/multipage/form-control-infrastructure.html) | `read` |
| <a id="r44"></a>44 | Fastify, security advisory GHSA-247c-9743-5963, 14 April 2026 [link](https://github.com/fastify/fastify/security/advisories/GHSA-247c-9743-5963) | `read` |
| <a id="r45"></a>45 | Fastify 5.8.5, `lib/validation.js` [link](https://raw.githubusercontent.com/fastify/fastify/v5.8.5/lib/validation.js) | `read` |
| <a id="r46"></a>46 | npm registry, package `fastify`, times of its versions, as of December 2026 [link](https://registry.npmjs.org/fastify) | `read` |
