<!-- ENG-14.02 | deep | L -->
# gRPC
`ENG-14.02` [Backend & APIs](../../README.md) › API Contracts › Request-Response Styles · about 78 minutes

When you open one page of a big web site, dozens of programs ask each other for prices, photos and names. gRPC, which Google made and published, is a common way to do that: a program fills in a printed form as if it asked a colleague at the next desk, and gRPC carries the form to another computer, watches the clock, and brings back an answer with a last word about how it went. After this page you can read such a call byte by byte, you have built a small one yourself, and you know why a new server can stand idle all evening.

**Needs**: nothing for Level 1. From Level 2 on: [Field Numbers & the Wire Format](../../binary-contracts/field-numbers-the-wire-format/README.md) and [HTTP/2](../../../networking/http-versions/http-2/README.md). **Leads to**: [Streaming RPCs](../../binary-contracts/streaming-rpcs/README.md), [Code Generation from Contracts](../../binary-contracts/code-generation-from-contracts/README.md), [Timeouts & Deadlines](../../../reliability-performance/resilience-patterns/timeouts-deadlines/README.md), [Breaking-Change Checks](../../binary-contracts/breaking-change-checks/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 11 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Newspaper With Tubes</a></td><td>How a question reaches another floor and feels like a question to the next desk</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Until 17:58</a></td><td>What a question needs that nobody would tell the colleague at the next desk</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">The Last Small Capsule</a></td><td>Why the word "that was all" is worth a capsule of its own</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">The New Archivist Without Work</a></td><td>How two people share the work of one, and one of them gets nothing</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">Forms Between Computers</a></td><td>Where you used this today, and the words that the page needs</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 21 minutes</td></tr>
    <!-- The Call -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Call</h3>
    <h8>The contract</h8></td>
    <td nowrap><code>CA-06</code></td><td><a href="#ca-06">Services, Stubs & Four Kinds of Calls</a></td><td>What you write, what a tool writes, and which calls can answer more than once</td></tr>
    <tr><td nowrap><code>CA-07</code></td><td><a href="#ca-07">Status Codes</a></td><td>What the last capsule can say, who writes it, and after which number you may ask again</td></tr>
    <tr><td nowrap><code>CA-08</code></td><td><a href="#ca-08">Deadlines & Cancellation</a></td><td>What to set so that nobody works for a page that's printed already</td></tr>
    <tr><td nowrap><code>CA-09</code></td><td><a href="#ca-09">Metadata & Interceptors</a></td><td>Where the caller's name travels, and who checks it for every form</td></tr>
    <!-- Many Servers -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Many Servers</h3>
    <h8>One name, many rooms</h8></td>
    <td nowrap><code>MS-10</code></td><td><a href="#ms-10">Channels & Load Balancing</a></td><td>How a client shares its calls, and why the default doesn't</td></tr>
    <tr><td nowrap><code>MS-11</code></td><td><a href="#ms-11">Retries & Service Config</a></td><td>How the owner of a service tells all clients how to behave</td></tr>
    <!-- Out of the House -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Out of the House</h3>
    <h8>The hatch</h8></td>
    <td nowrap><code>OU-12</code></td><td><a href="#ou-12">gRPC-Web & JSON Transcoding</a></td><td>How a browser gets an answer that it can't read</td></tr>
    <tr><td nowrap><code>OU-13</code></td><td><a href="#ou-13">gRPC vs REST</a></td><td>When the form is worth it, and what it really saves</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 29 minutes</td></tr>
    <!-- On the Wire -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>On the Wire</h3>
    <h8>Frame by frame</h8></td>
    <td nowrap><code>WI-14</code></td><td><a href="#wi-14">One Call in Slow Motion</a></td><td>What travels when Ines asks for the goals</td></tr>
    <tr><td nowrap><code>WI-15</code></td><td><a href="#wi-15">Request Headers</a></td><td>What the 80 bytes say, one by one</td></tr>
    <tr><td nowrap><code>WI-16</code></td><td><a href="#wi-16">Length Prefix & Message Limits</a></td><td>How the reader finds the end of a message, and why 4 MB is a famous number</td></tr>
    <tr><td nowrap><code>WI-17</code></td><td><a href="#wi-17">Trailers & Error Details</a></td><td>Where the last word stands, and how it can say which line of the form is wrong</td></tr>
    <tr><td nowrap><code>WI-18</code></td><td><a href="#wi-18">Broken Endings</a></td><td>What a client must report when the last capsule is missing, late or nonsense</td></tr>
    <!-- The Clock -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>The Clock</h3>
    <h8>Who gives up first</h8></td>
    <td nowrap><code>TI-19</code></td><td><a href="#ti-19">Deadline Across Four Stations</a></td><td>Why the last one stops last, and what it takes to turn that around</td></tr>
    <!-- Servers -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Servers</h3>
    <h8>The new room</h8></td>
    <td nowrap><code>SE-20</code></td><td><a href="#se-20">Connection Age</a></td><td>How a fourth server gets its first call, measured with four settings</td></tr>
    <tr><td nowrap><code>SE-21</code></td><td><a href="#se-21">Stream Limits & Handler Threads</a></td><td>Where calls wait before anybody works on them</td></tr>
    <tr><td nowrap><code>SE-22</code></td><td><a href="#se-22">Flow Control</a></td><td>Why a server stops sending when nobody reads, and what a long way does to a large photo</td></tr>
    <tr><td nowrap><code>SE-23</code></td><td><a href="#se-23">Health Checks, Keepalive & Reflection</a></td><td>How one side finds out that the other one is alive, ready, and what it can do</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Told by the people who ran it</h8></td>
    <td nowrap><code>RC-24</code></td><td><a href="#rc-24">Datadog: Two Idle Pods, 2024</a></td><td>What happened when a company with tens of thousands of servers added two</td></tr>
    <tr><td nowrap><code>RC-25</code></td><td><a href="#rc-25">Dropbox: Courier, 2019</a></td><td>How a company changes the forms of hundreds of desks without closing for a day</td></tr>
    <tr><td nowrap><code>RC-26</code></td><td><a href="#rc-26">Rapid Reset, 2023</a></td><td>How a stream of red capsules became the largest attack of its time</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 15 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="7" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>In five steps</h8></td>
    <td nowrap><code>BY-27</code></td><td><a href="#by-27">Step 1: Five Bytes</a></td><td>A message that knows its length, and a reader that accepts any pieces</td></tr>
    <tr><td nowrap><code>BY-28</code></td><td><a href="#by-28">Step 2: One Call</a></td><td>A server and a client that agree on where the last word stands</td></tr>
    <tr><td nowrap><code>BY-29</code></td><td><a href="#by-29">Step 3: An End That Travels</a></td><td>Two wrappers that carry the deadline and the red capsule to the next desk</td></tr>
    <tr><td nowrap><code>BY-30</code></td><td><a href="#by-30">Step 4: Goals, One by One</a></td><td>An answer that comes in parts, and what you may print when it breaks off</td></tr>
    <tr><td nowrap><code>BY-31</code></td><td><a href="#by-31">Step 5: Three Rooms</a></td><td>A channel that takes turns and reads the list again</td></tr>
    <tr><td nowrap><code>BY-32</code></td><td><a href="#by-32">Break It</a></td><td>What strangers send, and what your server says to it</td></tr>
    <tr><td nowrap><code>BY-33</code></td><td><a href="#by-33">Exercises</a></td><td>Four tasks from a pencil to a jam of 250 calls</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>At a glance</h8></td>
    <td nowrap><code>RF-34</code></td><td><a href="#rf-34">Common Mistakes</a></td><td>What many people believe, and what this page found</td></tr>
    <tr><td nowrap><code>RF-35</code></td><td><a href="#rf-35">Glossary</a></td><td>The words of this page in one line each</td></tr>
    <tr><td nowrap><code>RF-36</code></td><td><a href="#rf-36">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A newspaper building half an hour before the evening edition closes. No computer needed.

<a id="id-01"></a>
## `ID-01` Newspaper With Tubes
<!-- The Idea | A scene | How a question reaches another floor and feels like a question to the next desk -->
It's 17:33. Ines makes the first page of the evening edition, and at 17:58 it goes to the printers. She still needs two things: the goals of the harbor match, from Jonas in sports on the third floor, and a photo of the old stadium, from Hedda in the archive in the cellar.

In the past a boy ran with notes. Everybody wrote them differently, half of them came back with a question, and while the boy stood in the cellar, nobody could send him to the third floor. Now the building has two inventions.

**The form.** Every desk has the same printed forms with numbered lines. To ask for a photo, Ines writes the subject on line 1 and the year on line 2. She doesn't think about stairs. She fills in a form, and a photo comes back, as if she had asked a colleague at the next desk.

**The tube.** A pipe runs through all floors, and air blows small capsules through it. A capsule needs about a minute.

![A transparent yellow capsule with a felt ring at each end. Beside one end sit turning rings with letters and digits](./figures/tube-station.jpg)
*Figure 1: A real capsule, from the pneumatic tubes in the CIA's Original Headquarters Building. They ran from 1962 until 1989, with about 150 stations. Look at the rings with letters and digits at the lower end. Photo: The Central Intelligence Agency, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Pneumatic_Tube_-_Flickr_-_The_Central_Intelligence_Agency.jpg). Scaled down.*

Ines doesn't wait for the goals before she asks for the photo. Both forms travel at once, and the answers come back in any order. So each question gets a number, and every capsule that belongs to it carries that number: 1 for the goals, 3 for the photo. (Her numbers are odd. The even ones are kept for questions that go the other way.)

![A house from the side. Jonas on the third floor, Ines on the first, Hedda in the cellar. One tube runs past all three with five capsules in it, three with the number 1 and two with the number 3](./figures/house.svg)
*Figure 2: One tube, two questions at the same time. The numbers keep them apart.*

<a id="id-02"></a>
## `ID-02` Until 17:58
<!-- The Idea |  | What a question needs that nobody would tell the colleague at the next desk -->
A colleague at the next desk sees that you've left. Hedda in the cellar doesn't. She could look for a photo until midnight, for a page that was printed at six. So Ines writes a time on the capsule: "until 17:58".

Hedda finds the negative, but the print has to be made by Moritz in the darkroom. She sends him a form of her own. The time she writes on it isn't "you have 25 minutes", because three of those are gone. She copies the end: 17:58.

![Three pictures. At 17:33 Ines writes until 17:58 on her form. At 17:36 Hedda writes the same 17:58 on her form for the darkroom. At 17:58 the first page has no photo, and Moritz stops](./figures/until.svg)
*Figure 3: The end of the first question is the end of every question that it causes. When it's over, it's over for everybody.*

On this evening the print takes too long. At 17:58 the page closes without a photo. That's a pity, but nobody is still at work on something that nobody waits for.

Sometimes Ines knows earlier that she doesn't need the photo anymore. Then she sends a red capsule with the same number: "never mind". Hedda gets it, and sends a red one on to Moritz.

<a id="id-03"></a>
## `ID-03` The Last Small Capsule
<!-- The Idea |  | Why the word "that was all" is worth a capsule of its own -->
Jonas doesn't answer with one capsule. He sends each goal when it falls: minute 76, 1:0. Minute 81, 1:1. Then nothing comes.

![Three pictures. Ines has two capsules with 1:0 and 1:1. At 17:56 nothing more has come, and she wonders whether that was the end. The evening edition prints 1:1, and Jonas says that it was 2:1](./figures/silence.svg)
*Figure 4: Silence means two different things, and Ines can't tell which.*

The capsule with the third goal got stuck. From Ines's desk that looks exactly like a match without a third goal.

Since then there's a rule. After the last answer comes one more small capsule. It holds no goal. It says **"that was all, everything fine"**, or **"broken off, because ..."**. As long as it's missing, Ines doesn't have the final score. She has the score so far, and that's what she prints: "1:1 when we last heard".

![Three pictures. Ines has 2:1 and a capsule that says that was all, and calls it the final score. On another evening the last word is missing, and she knows that she doesn't have everything. That edition prints so far 1:1](./figures/lastword.svg)
*Figure 5: The same desk with the rule. Now a match that's over and an answer that broke off look different.*

Why doesn't Jonas write "everything fine" on the first capsule? Because he can't know it yet. Only the end knows how it ended.

One person has to live without this capsule. Casper, the porter at the front door, has no tube, only a hatch to the street. When a visitor asks for a photo there, he copies the question onto a form, and later copies the answer onto a sheet of paper. The last small capsule doesn't fit through the hatch. So he writes its words at the bottom of the sheet.

<a id="id-04"></a>
## `ID-04` The New Archivist Without Work
<!-- The Idea |  | How two people share the work of one, and one of them gets nothing -->
The archive has too much to do. It gets a second room with a tube of its own, and Teo moves in.

![Three pictures. At six o'clock Teo sits down in the new archive room. At seven Hedda has 14 forms waiting. At midnight Teo has had none](./figures/teo.svg)
*Figure 6: The help is there, and it doesn't help.*

Why? A desk doesn't throw a capsule into the tube and hope. On its first day it had itself connected: a fixed way through the pipes, from this desk to one room. Call it a **line**. All desks have a line to Hedda's room. It works, so nobody touches it, and every new form takes the old line. Two things are missing, and each alone would be useless:

- **Taking turns.** Every desk needs a line to each room, and gives one form to Hedda, the next one to Teo.
- **Finding out that Teo exists.** A list of today's rooms hangs in the hall, but nobody with a working line reads it. So the house makes a rule: every line is taken down after an hour. Whoever wants a new one has to read the list again.

![Three desks, each with a line to Hedda and a line to Teo. Above them hangs a list with both rooms, which is read again every hour. Hedda and Teo have seven forms each](./figures/both-rooms.svg)
*Figure 7: The 14 forms are now 7 and 7. The list is what tells the desks, and the end of the old lines is what makes them read it.*

<a id="id-05"></a>
## `ID-05` Forms Between Computers
<!-- The Idea |  | Where you used this today, and the words that the page needs -->
Tap on a product in a shop's app. One computer of the shop gets your tap, and it knows nearly nothing itself. It asks others: one for the price, one for the photos, one for the reviews. Each of these questions is a form in a tube.

![A phone sends one tap to a shop's server, and that server sends a form each to three other servers for prices, photos and reviews](./figures/phone.svg)
*Figure 8: One tap outside, three forms inside. In a large company it can be dozens.*

A programmer writes only something like `archive.getPhoto("stadium", 1962)`. The form, the capsule and the time are filled in for them. That's what gRPC is for.

| Word on this page | In the newspaper | In a computer |
|---|---|---|
| **Call** | a form and everything that comes back for it | one program asks another one to do something, and gets an answer |
| **Contract** | the printed form, the same at every desk | a file that says what can be asked and what comes back |
| **Connection** | the tube | a line between two computers that stays open |
| **Stream** | all capsules with the number 3 | everything on a connection that belongs to one call |
| **Message** | the paper in a capsule | the data of a question or an answer |
| **Deadline** | "until 17:58" | the moment at which nobody waits for the answer anymore |
| **Cancellation** | the red capsule | "never mind, stop working" |
| **Status** | the last small capsule | a number at the very end that says how it went. 0 is "fine" |
| **Server** | Hedda, Teo, Jonas, Moritz | a program that waits for questions and answers them |

**Where the picture stops being true.** The house has one time for all, and Ines can write "17:58". The clocks of two computers never agree exactly, so a program sends how much time is **left**. Hedda would call Ines if something looked odd, and a program does only what somebody has written into it. And a capsule holds a whole answer, while a large photo travels through a computer's tube in many small pieces, mixed with those of other calls.

**Where you've met it**

- **Dropbox.** In 2019 its hundreds of services asked each other in this way, millions of times a second. Level 3 tells how it changed over.
- **A waiter's order slip** with a table number: the number brings the plate to the right people, in whatever order the kitchen finishes.
- **"Over and out"** on the radio. It has the job of the last small capsule: without it you'd go on listening.

**In one breath.** Ines asks other floors by filling in a printed form, and it feels like asking the next desk, but it isn't: the form travels, so it carries a number, and a time until which the answer is worth something. The answer ends with a small extra capsule that says whether it's complete, because silence could mean anything. And when a second archivist moves in, the desks must learn about him and take turns, or he sits there all evening with nothing to do.

A program can't see that a line is broken, that a room is new, or that the other clock is five minutes fast. How does it get through the evening?

# Level 2: How it works
The newspaper is a web site now, and its desks have become programs. **Ines** is the program `page`: whenever a reader opens the evening edition, it puts together the first page. **Hedda** and later **Teo** are copies of the program `archive`, **Moritz** is `darkroom`, **Jonas** is `sports`, and **Casper** is a program at the border to the readers' browsers. One minute in the building is 10 milliseconds here: the 25 minutes until 17:58 are 250 ms, and a capsule needs 10 ms.

| Word | What it means here |
|---|---|
| **Client** | the program that asks. `archive` is a server for `page` and a client of `darkroom` |
| **RPC** | remote procedure call: a call of a function that runs in another program. The RPC in gRPC |
| **Millisecond** (ms) | a thousandth of a second. A blink takes about 100 to 400 |
| [**Protocol Buffers**](../../../data-engineering/serialization-formats/protocol-buffers/README.md) (protobuf) | the form with numbered lines, as bytes. [Field Numbers & the Wire Format](../../binary-contracts/field-numbers-the-wire-format/README.md) shows how it's built |
| **HTTP/2** | the tube: the protocol (the agreed rules) by which browsers and servers talk, in its second version. It lets many calls share one connection |
| **Header** | a line with a name and a value that stands outside the message, such as `content-type: application/grpc`. [Headers](../../http-messages/headers/README.md) has them all |
| **Proxy** | a program in the middle that takes a call and passes it on |
| **DNS** | the list in the hall: it turns a name such as `archive` into the addresses of its servers |

```mermaid
flowchart LR
    R["reader's browser"] --> C["edge proxy<br/>(Casper)"]
    C --> P["page, 10 servers<br/>(Ines)"]
    P -->|"GetPhoto"| A["archive, 3 servers<br/>(Hedda)"]
    P -->|"WatchGoals"| S["sports<br/>(Jonas)"]
    A -->|"MakePrint"| D["darkroom<br/>(Moritz)"]
```
*Figure 9: The house as programs. Each arrow is a call, and `archive` stands on both sides of one.*

The way of one call for a photo:

1. **Your code** in `page` calls a function `getPhoto`, with the filled form and a deadline of 250 ms.
2. **The stub**, a piece of code that a tool wrote, turns the form into 12 bytes.
3. **The channel**, gRPC's name for the client's whole side of the line, picks one of its open connections to `archive`.
4. **The call opens a stream** on that connection. Headers go first: which function, and how many milliseconds are left. Then the message.
5. **In `archive`** gRPC finds the function by its name, turns the bytes back into a form, and starts the function, the **handler**.
6. **The answer** comes back on the same stream: headers, message, and at last the status.
7. **The stub** hands your code a photo or an error with a number.

## Reference newspaper

| Parameter | Value | Origin |
|---|---|---|
| Servers | 10 `page`, 3 `archive`, then a fourth | **set** |
| Calls `GetPhoto` | 1,200 a second: 120 from each `page`, 400 for each of 3 `archive` | **set**, **calc** |
| Way between two programs | 10 ms in each direction, because `archive` stands in another city | **set** |
| One `GetPhoto` | 150 ms on a good evening, 130 of them inside `archive` | **calc**, `step3.mjs` |
| Deadline of `page` | 250 ms | **set** |
| Print in the darkroom | 80 ms on a good evening, 400 on a bad one | **set** |
| Goals | sent 30, 80 and 160 ms after the call began, the end at 180 | **set** |
| Versions quoted | gRPC 1.86.1 (core), 1.86.0 (Go and Java) | their release pages |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. The programs of this page use Node's own HTTP/2 and no gRPC library. Their bytes were compared with the specification [[1]](#r1), not with an official client.

<a id="ca-06"></a>
## `CA-06` Services, Stubs & Four Kinds of Calls
<!-- The Call | The contract | What you write, what a tool writes, and which calls can answer more than once -->
The printed form is a file. It lists the messages, as on [the neighbor page](../../binary-contracts/field-numbers-the-wire-format/README.md), and now also the questions that a desk accepts.

```proto
syntax = "proto3";
package newspaper.v1;

service Archive {
  rpc GetPhoto(PhotoRequest) returns (Photo);              // one question, one answer
}
service Sports {
  rpc WatchGoals(MatchRequest) returns (stream Goal);      // one question, many answers
}

message PhotoRequest { string subject = 1; int32 year = 2; }
message Photo        { string caption = 1; bytes image = 2; }
message MatchRequest { string match = 1; }
message Goal         { int32 minute = 1; string score = 2; }
```

A program called `protoc`, the compiler for such files, reads this one and writes two pieces of code in your language. The **stub** is a class for the client with one function per `rpc`. The **skeleton** is an empty class for the server, and you fill in its functions. Both sides can use different languages. The two sides find each other by name: each call carries the text `/newspaper.v1.Archive/GetPhoto`. So renaming a package, service or `rpc` breaks every client that was built before. What the tools produce is told in [Code Generation from Contracts](../../binary-contracts/code-generation-from-contracts/README.md), how a file may change in [Backward Compatibility](../../contract-design/backward-compatibility/README.md).

The word `stream` decides which of four kinds a call is [[2]](#r2):

| Kind | Client sends | Server sends | For example |
|---|---|---|---|
| Unary | 1 message | 1 message | `GetPhoto`, and most calls |
| Server streaming | 1 | many | `WatchGoals`, a large list in parts |
| Client streaming | many | 1 | uploading a photo in pieces |
| Bidirectional | many | many, whenever it likes | a chat, live translation |

- **Take unary until something forces you.** gRPC's own guide says that a stream can't be moved to another server once it has started, and that its failures are harder to find [[3]](#r3).
- **Order holds inside one call only**: goals arrive in the order in which they were sent. Two calls have no order between them, also on the same connection.
- [Streaming RPCs](../../binary-contracts/streaming-rpcs/README.md) has the three kinds with `stream` in depth.

Sources: [[2]](#r2)[[3]](#r3)

<a id="ca-07"></a>
## `CA-07` Status Codes
<!-- The Call |  | What the last capsule can say, who writes it, and after which number you may ask again -->
The last capsule carries a number from 0 to 16, and often a sentence for people. Programs decide by the number, never by the sentence. The third column matters most when something breaks at night: seven of the 17 are never made by gRPC's libraries, so somebody's own code wrote them [[4]](#r4).

| Number and name | In the archive | Written by | Ask again? |
|---|---|---|---|
| 0 `OK` | here is your photo | your code | |
| 1 `CANCELLED` | you sent a red capsule | library or code | no |
| 2 `UNKNOWN` | the handler crashed, or an answer without a status came | library or code | only if a repeat does no harm |
| 3 `INVALID_ARGUMENT` | year 19622 can't exist | your code | no, fix the form |
| 4 `DEADLINE_EXCEEDED` | it's 17:58 | library or code | not inside the same deadline. The work may be done all the same |
| 5 `NOT_FOUND` | no such photo | your code | no |
| 6 `ALREADY_EXISTS` | this photo is in the archive | your code | no |
| 7 `PERMISSION_DENIED` | I know you, and you may not | library or code | no |
| 8 `RESOURCE_EXHAUSTED` | your share is used up, or the message is too large | library or code | later. Never if it was the size |
| 9 `FAILED_PRECONDITION` | the album isn't empty, so I can't delete it | your code | only after something was changed |
| 10 `ABORTED` | somebody else changed it at the same moment | your code | yes, from the start: read again first |
| 11 `OUT_OF_RANGE` | page 9 of 8 | your code | no |
| 12 `UNIMPLEMENTED` | nobody here knows this form | library or code | no |
| 13 `INTERNAL` | what arrived makes no sense | library or code | no, somebody has to look |
| 14 `UNAVAILABLE` | the line is dead, or the room closes | library or code | **yes**, after a short wait, if a repeat does no harm |
| 15 `DATA_LOSS` | the negative is burnt | your code | no |
| 16 `UNAUTHENTICATED` | who are you? | library or code | after logging in |

The last column is a **typical** choice, and the owners of gRPC warn that there's no list that fits every program: the same number can come from the library or from a server's own code [[4]](#r4).

- **3, 9 and 11 are easy to mix up.** 3: the form is wrong on any day. 9: the form is right, but the archive isn't in the right state. 11: past the end, and one day there may be more.
- **14 doesn't say that nothing happened.** The line can break after the work and before the answer. For a payment, the caller has to send a number of its own with it, the same one at each attempt, so that the server recognizes the repeat: [Idempotency](../../correctness-patterns/idempotency/README.md).
- **They aren't HTTP codes.** The HTTP number of a gRPC answer is 200 even when the photo wasn't found. [4xx Client Errors](../../http-status-codes/4xx-client-errors/README.md) has the others, and [Broken Endings](#wi-18) what happens when a proxy mixes them up.

Sources: [[4]](#r4)

<a id="ca-08"></a>
## `CA-08` Deadlines & Cancellation
<!-- The Call |  | What to set so that nobody works for a page that's printed already -->
"Until 17:58" isn't there by itself. If you say nothing, a gRPC call has no deadline, and a client can wait more or less forever [[5]](#r5). So the first rule is to set one for every call.

```text
$ python3 run.py step3 slow
   0 ms  page      asks for the photo, 250 ms left
  10 ms  archive   gets the form, 250 ms left
  40 ms  darkroom  gets the form, 230 ms left
 250 ms  page      goes on without the photo: status 4, the time is over
 260 ms  archive   stops: the time is over
 270 ms  darkroom  stops: the time is over
```

The page gives up at 250 ms with status 4, and the two others stop within 20 ms.

![Time runs down. The page asks the archive with 250 ms left, the archive asks the darkroom with 230 left. At 250 the page says never mind, and that reaches the archive at 260 and the darkroom at 270](./figures/left.svg)
*Figure 10: The bad evening of Figure 3 in milliseconds. The archive passes on what's left, 230, and not a new 250. Drawn from the output of [step3.mjs](build/step3.mjs).*

- **On the wire goes a duration**, `grpc-timeout: 250m` with `m` for milliseconds. (The wire is whatever really travels between the two computers.) The server adds the 250 to its own clock when the call arrives, so nobody has to compare two clocks, which never agree exactly. The price is small: the way there isn't counted, so the server's end lies 10 ms behind the page's. Before gRPC asks the next one, it takes off what has already passed [[5]](#r5).
- **Does it travel by itself?** A handler gets an object with the deadline and the signal to stop, called the **context** in Go and Java. If it uses this object for its own calls, yes. In C++ nothing is passed on until you switch that on [[5]](#r5). A background thread without the context has no deadline.
- **Your handler has to stop itself.** gRPC tells it that the call is over. It can't take the pen out of its hand: a loop has to look, a database query needs its own limit [[6]](#r6).
- **How long?** Longer than nearly all good answers, shorter than anybody's patience. [Timeouts & Deadlines](../../../reliability-performance/resilience-patterns/timeouts-deadlines/README.md) works it out from measured times.

The red capsule is the same thing without the clock. After 80 ms the reader closes the page:

```text
$ python3 run.py step3 nevermind
   0 ms  page      asks for the photo, 250 ms left
  10 ms  archive   gets the form, 250 ms left
  40 ms  darkroom  gets the form, 230 ms left
  80 ms  page      never mind
  80 ms  page      goes on without the photo: status 1, canceled
  90 ms  archive   stops: canceled
 100 ms  darkroom  stops: canceled
```

**A cancellation takes nothing back.** If Moritz had already stored the print, it's still stored. And the two sides may honestly disagree: the archive can finish with 0 at the moment at which the page notes a 4 [[2]](#r2).

Sources: [[2]](#r2)[[5]](#r5)[[6]](#r6)

<a id="ca-09"></a>
## `CA-09` Metadata & Interceptors
<!-- The Call |  | Where the caller's name travels, and who checks it for every form -->
Who asks, and for which reader, doesn't belong on the form for a photo. It would have to stand on every form. It's written on the outside of the capsule, and gRPC calls that **metadata**: headers of your own.

| Metadata | What for |
|---|---|
| `authorization: Bearer ...` | who is asking |
| `traceparent: 00-4bf9...-01` | the number under which all calls for one reader are found later |
| `room-map-bin: AAECAw` | bytes. Every name that ends in `-bin` holds base64, a way to write bytes with letters and digits, because a header can't hold any byte [[1]](#r1) |

Names that begin with `grpc-` belong to gRPC. Metadata goes in both directions: with the question, ahead of the answer, and at the end beside the status.

An **interceptor** is a function that stands around every call, on the client's or the server's side, like a clerk who looks at each capsule before Hedda does. Logging, checking the token, counting, adding a deadline: written once, valid for all methods. [Step 3](#by-29) of the program below is one, on each side.

```mermaid
flowchart LR
    I["call arrives"] --> L["count and<br/>measure"] --> T["check<br/>the token"] --> H["handler<br/>GetPhoto"]
```
*Figure 11: The order decides what you see. If the counter stood behind the check, refused callers would never show up in a graph.*

- **Metadata isn't passed on by itself** in most programs. A token that `page` sent to `archive` reaches `darkroom` only if `archive` puts it there, and that's good: not everybody may ask in Ines's name.
- **Its size counts.** The specification suggests 8 KiB, 8,192 bytes, as the limit for headers [[1]](#r1). A list of 500 names goes in a message.

Sources: [[1]](#r1)

<a id="ms-10"></a>
## `MS-10` Channels & Load Balancing
<!-- Many Servers | One name, many rooms | How a client shares its calls, and why the default doesn't -->
A channel is what your program holds: "the line to the archive". Behind it there can be one connection or fifty, and gRPC opens and mends them. Make one channel when the program starts and keep it. A new one for each call would pay for the opening each time [[3]](#r3).

![Your code calls one channel. It holds three connections, to archive A, B and C, and each carries numbered calls: 1, 3 and 5 on the first, 1 and 3 on the others](./figures/channel.svg)
*Figure 12: One name, three connections. The numbers of the streams start at 1 on each of them.*

Who decides which call goes where? There are three places:

| Where | How | Good | The price |
|---|---|---|---|
| **In the client** (`round_robin`) | the client knows all addresses and takes turns | nothing in the middle, no extra way | each client needs the list, in each language |
| **A proxy that knows HTTP/2** ("layer 7": it reads what's inside) | the proxy opens the tube and deals out single calls | simple clients, one place for rules | one more program on the way, and its load |
| **A balancer for connections** ("layer 4": it sees only lines) | deals out connections and never looks inside | works for everything | with gRPC, calls stay where the connection went |

**The default is none of the three.** It's called `pick_first`: take the list of addresses, connect to the first one that answers, and send everything there [[7]](#r7). [Step 5](#by-31) shows it: 120 calls, all to A.

Behind a balancer for connections it looks better and isn't. Our 10 `page` servers have 10 connections, and 3 `archive` servers get 4, 3 and 3 of them: 480, 360 and 360 calls a second (**calc**). The fourth server, started because of the load, gets 0, for as long as the connections live. That's Teo's evening, and [Connection Age](#se-20) measures it. The two kinds of balancers are compared in [Layer 4 vs Layer 7 Balancing](../../../networking/load-balancing/layer-4-vs-layer-7-balancing/README.md).

Sources: [[3]](#r3)[[7]](#r7)

<a id="ms-11"></a>
## `MS-11` Retries & Service Config
<!-- Many Servers |  | How the owner of a service tells all clients how to behave -->
Hedda knows best how often one may ask again, and how long a photo takes. So gRPC has a small file with which the owner of a service sets the behavior of its clients: the **service config**. A client gets it together with the addresses, or has a copy in its code [[8]](#r8).

```json
{
  "loadBalancingConfig": [{ "round_robin": {} }],
  "methodConfig": [{
    "name": [{ "service": "newspaper.v1.Archive", "method": "GetPhoto" }],
    "timeout": "0.250s",
    "retryPolicy": {
      "maxAttempts": 3,
      "initialBackoff": "0.010s",
      "maxBackoff": "0.050s",
      "backoffMultiplier": 2,
      "retryableStatusCodes": ["UNAVAILABLE"]
    }
  }],
  "retryThrottling": { "maxTokens": 10, "tokenRatio": 0.1 }
}
```

- **Read it for what it doesn't say.** Only `GetPhoto` is named. Any other method of the archive has no deadline and no policy for repeats. An entry with only `"service"` covers all of its methods.
- **`timeout` is an upper limit.** The shorter of this value and the caller's own deadline counts [[9]](#r9).
- **The deadline spans all attempts together**, not each one. Three attempts of 150 ms don't fit into 250.
- **Without a policy gRPC repeats only what surely never reached the handler**: without end what never left the client, once what reached the server's library but not its code [[10]](#r10).
- **The waits grow**: about 10 ms before the second attempt and about 20 before the third (`initialBackoff`, times `backoffMultiplier`). Chance moves each wait by up to 20 % in both directions, so it's 8 to 12 ms and 16 to 24 (**calc**), and not everybody comes back at the same moment [[11]](#r11).
- **`maxAttempts` counts the first try**, and more than 5 is treated as 5 [[11]](#r11).
- **Its most common accident**: a method that charges a card gets the same entry. Repeat only what can run twice.

**The last line of the file is a brake for bad evenings.** Suppose that the archive breaks down. If every desk now sends each form three times, three times as many capsules arrive at the moment at which the archive can do least. So each desk keeps a jar with 10 coins beside its tube:

- A form that comes back with "the line is dead" costs one coin, at each attempt.
- A form that's answered earns a tenth of a coin.
- A desk asks a second time only while **more than 5 coins** are in the jar. Otherwise it sends each form once and reports the failure at once.

After five failures in a row 5 coins are left, and the repeats stop. From then on every repeat that fails has to be earned with ten good answers (**calc**: 1 / 0.1). In the file the coins are called tokens: `maxTokens` is the full jar, `tokenRatio` the tenth. Only a status from the list costs a coin, here `UNAVAILABLE`. "It's 17:58" isn't on it, so an evening that's only slow never pulls this brake [[11]](#r11). [Retries with Backoff & Jitter](../../../reliability-performance/resilience-patterns/retries-with-backoff-jitter/README.md) shows how repeats turn a small failure into a large one.

While a channel is still connecting, its calls wait. Once that has failed, calls fail at once with 14, until a connection stands again. With the option **wait-for-ready** they wait through that too, up to their deadline [[12]](#r12). Never use that without a deadline.

This configuration was held against the definition of its fields [[9]](#r9) and the rules for their values [[11]](#r11). It didn't run here.

Sources: [[8]](#r8)[[9]](#r9)[[10]](#r10)[[11]](#r11)[[12]](#r12)

<a id="ou-12"></a>
## `OU-12` gRPC-Web & JSON Transcoding
<!-- Out of the House | The hatch | How a browser gets an answer that it can't read -->
A web page can't use the tube. A program in a browser may ask over HTTP, but the browser doesn't let it handle the single pieces in which HTTP/2 travels [[13]](#r13), and the usual function for requests, `fetch`, offers no way to read what comes after the body. There stand the **trailers**, HTTP's name for headers at the end, and the last capsule is one of them. It would be lost. There are two ways to help it, and both need a program like Casper in between:

![The browser talks gRPC-Web with a proxy, the proxy talks gRPC with the archive. The trailers of the archive reach the browser inside the body](./figures/hatch.svg)
*Figure 13: The proxy writes the last capsule at the bottom of the sheet.*

| | gRPC-Web | JSON transcoding |
|---|---|---|
| The caller sends | the same form, over ordinary HTTP | `GET /v1/photos/stadium?year=1962` |
| The caller gets | the messages, and the status as a last piece in the body | JSON and an HTTP status |
| Contract | the same `.proto`, a stub for the browser | the same `.proto` with one more line per method |
| For | your own web pages | partners, scripts, everybody without gRPC |

**A browser can do two of the four kinds of calls**: unary and server streaming. In gRPC's own library for browsers the second works only in the form `grpc-web-text`, in which the bytes are written as base64 [[42]](#r42). So `WatchGoals` reaches a web page, and uploading a photo in pieces, or a chat on one call, doesn't. For that the browser would have to send a body bit by bit while the call runs. The library's owners don't plan to build on that: browsers tried it out, but not over the older HTTP/1.1, so each such method would need a second one without a stream [[43]](#r43).

The extra line for transcoding stands in the contract, and a widely used proxy such as Envoy reads it [[14]](#r14):

```proto
rpc GetPhoto(PhotoRequest) returns (Photo) {
  option (google.api.http) = { get: "/v1/photos/{subject}" };
}
```

`subject` comes from the path. Lines of the form that the path doesn't name, here `year`, become `?year=1962` [[15]](#r15).

Sources: [[13]](#r13)[[14]](#r14)[[15]](#r15)[[42]](#r42)[[43]](#r43)

<a id="ou-13"></a>
## `OU-13` gRPC vs REST
<!-- Out of the House |  | When the form is worth it, and what it really saves -->
Most people choose gRPC because "it's small and fast". The size is the weakest reason. The page [REST](../rest/README.md) has an order of a shop with 261 bytes in JSON. Here it is again, both ways, each byte counted on the line, with the same login token. The program is [sizes.mjs](build/sizes.mjs):

```text
$ python3 run.py sizes
        data up  data down | call 1: up  down | call 10: up  down  sum | around the data in call 10
JSON          0        261 |        296   337 |         262   289  551 |   290
gRPC         19         85 |        350   162 |         294   116  410 |   306
```

The message shrinks from 261 to 80 bytes, 85 with gRPC's five. The whole tenth call shrinks from 551 to 410, by a quarter (**calc**: 1 − 410 / 551 = 26 %), because everything around the message costs as much as before: 306 bytes against 290. The first call of each is bigger than its tenth: 512 bytes for gRPC and 633 for JSON (**calc**: 350 + 162 and 296 + 337), since HTTP/2 lets both sides remember headers only after they were sent once. For 100 orders in one answer the message rules, and the saving comes close to that of the bare message, 69 %.

So what do you get? A contract that the compiler checks, a deadline that travels, one status for all languages, and streams. What do you pay?

```mermaid
flowchart TB
    A{"Who calls?"} -->|"strangers, scripts,<br/>partners"| R["REST with JSON"]
    A -->|"our own web pages"| W{"Do they share<br/>.proto files already?"}
    W -->|"no"| R
    W -->|"yes"| G2["gRPC-Web<br/>through a proxy"]
    A -->|"our own services"| B{"Several languages, streams,<br/>or many calls per request?"}
    B -->|"no"| E["either. Take what<br/>the team knows"]
    B -->|"yes"| G["gRPC"]
```
*Figure 14: The caller decides more than the speed.*

| You lose | What it means |
|---|---|
| a look with the browser | you need a tool such as `grpcurl`, which makes calls from a terminal, and it needs the `.proto` or a server that shows it ([Health Checks & Reflection](#se-23)) |
| caches in the middle | every call is sent as a `POST`, the kind of request that may change something. So no cache on the way keeps the answer for the next reader, as it could with a [GET](../../http-methods/get/README.md) |
| simple balancers | [Channels & Load Balancing](#ms-10) |
| freedom | everybody who calls needs your `.proto` and a build step |

A call that looks like a local function is also a temptation. A loop with 40 calls of `getPhoto` is 40 × 20 ms = 800 ms of way alone (**calc**). A local function would take none. Ask for 40 photos in one form.

**The question for Level 3**: gRPC promises a last capsule, a clock and a fair share. What exactly travels on the line, and what does each side do when one of them is missing?

# Level 3: Under the hood
Ines's evening again, now with every byte. All output on this level comes from the programs in `build/`, which run on Node 26 on an Apple M1 Max. Their clock is six times slower than the page's, and they round to 10 ms, so that other work on the computer rarely blurs the times. On a very busy one a line may come out 10 ms later.

These defaults hold until somebody sets something else:

| What | Default | Where |
|---|---|---|
| Deadline | none | all languages [[5]](#r5) |
| Largest message received | 4 MiB = 4,194,304 bytes | core, Go, Java [[16]](#r16)[[17]](#r17)[[18]](#r18) |
| Largest message sent | no limit in core, 2³¹ − 1 bytes in Go | [[16]](#r16)[[17]](#r17) |
| Choice of the server | `pick_first` | [[7]](#r7) |
| Life of a connection | without end | [[19]](#r19) |
| Pings of the client on a quiet line | off | core [[20]](#r20) |
| Calls at once on one connection | no limit in HTTP/2 itself, at least 100 advised [[21]](#r21). A Go server sets practically none | [[17]](#r17) |

<a id="wi-14"></a>
## `WI-14` One Call in Slow Motion
<!-- On the Wire | Frame by frame | What travels when Ines asks for the goals -->
Ines asks sports for the goals of the harbor match, and gets three goals and a last word. On the line that's seven pieces. HTTP/2 calls them **frames**: 9 bytes of label with length, type, flags and number of the stream, then the content.

![Animated: the page opens stream 1 and sends headers and the form. Sports answers at 30 ms with headers and the goal 1:0, at 80 ms with 1:1, at 160 ms with 2:1, and at 180 ms with status 0](./figures/wire.svg)
*Figure 15: One stream from the first header to the last capsule. Times from [wire.mjs](build/wire.mjs).*

| Time | In the newspaper | On the wire |
|---:|---|---|
| 0 ms | 17:33. Ines writes the form and "until 17:58" | `HEADERS`, stream 1: the method, `grpc-timeout: 250m` |
| 0 ms | she puts it into the tube | `DATA` with `END_STREAM`: 5 + 8 bytes, and the client is done |
| 10 ms | 17:34. Jonas has it | the server starts its own clock with 250 ms |
| 30 ms | 17:36. Goal, minute 76 | `HEADERS` with 200, `DATA` with 5 + 7 bytes |
| 40 ms | 17:37. Ines reads 1:0 | the client can use it at once |
| 80 ms | 17:41. Goal, minute 81 | `DATA`, 5 + 7 bytes |
| 160 ms | 17:49. Goal, minute 89 | `DATA`, 5 + 7 bytes |
| 180 ms | 17:51. The final whistle | `HEADERS` with `END_STREAM`: `grpc-status: 0` |
| 190 ms | 17:52. Ines has the final score | the stream is closed, 60 ms are left |

The program stands between the two and writes down every byte:

```text
$ python3 run.py wire
hello, 24 bytes: "PRI * HTTP/2.0\r\n\r\nSM\r\n\r\n"

before the call
        page ->   SETTINGS                       stream 0  9 + 0
        <- sports SETTINGS                       stream 0  9 + 0
        <- sports SETTINGS ACK                   stream 0  9 + 0
        page ->   SETTINGS ACK                   stream 0  9 + 0

the call
  0 ms  page ->   HEADERS END_HEADERS            stream 1  9 + 80
           83 04 97 62 a2 f8 45 63 ac b6 2f dc 2b ee ac f6 25 0c 72 1a 49 3e 23 8e
           84 7f 41 8c 45 67 b1 28 5c be 47 4d 74 16 e3 c0 86 40 89 9a ca c8 b2 4d
           49 4f 6a 7f 83 13 60 a7 40 02 74 65 86 4d 83 35 05 b1 1f 5f 8b 1d 75 d0
           62 0d 26 3d 4c 4d 65 64
  0 ms  page ->   DATA END_STREAM                stream 1  9 + 13
           00 00 00 00 08 0a 06 68 61 72 62 6f 72
 30 ms  <- sports HEADERS END_HEADERS            stream 1  9 + 14
           88 5f 8b 1d 75 d0 62 0d 26 3d 4c 4d 65 64
 30 ms  <- sports DATA                           stream 1  9 + 12
           00 00 00 00 07 08 4c 12 03 31 3a 30
 80 ms  <- sports DATA                           stream 1  9 + 12
           00 00 00 00 07 08 51 12 03 31 3a 31
160 ms  <- sports DATA                           stream 1  9 + 12
           00 00 00 00 07 08 59 12 03 32 3a 31
180 ms  <- sports HEADERS END_STREAM END_HEADERS stream 1  9 + 12
           40 88 9a ca c8 b2 12 34 da 8f 01 30

headers that sports got
  :method: POST
  :path: /newspaper.v1.Sports/WatchGoals
  :authority: sports.example:80
  :scheme: http
  grpc-timeout: 250m
  te: trailers
  content-type: application/grpc

the call in all: 111 bytes up, 107 down
```

- **Before the call** both sides say hello once per connection: the client with 24 fixed bytes, then each with a `SETTINGS` frame, here empty, and an `ACK` for the other's.
- **The headers of the answer say 200 at 30 ms.** At that moment nobody knows whether the match will be broken off. It means only "I'm speaking gRPC". The result comes 150 ms later.
- **Up go 9 + 80 + 9 + 13 = 111 bytes, down 9 + 14 + 3 × 21 + 21 = 107** (**calc**). The content in them is 29 bytes. A small call is mostly wrapping.

Sources: [[1]](#r1)[[21]](#r21)

<a id="wi-15"></a>
## `WI-15` Request Headers
<!-- On the Wire |  | What the 80 bytes say, one by one -->
The outside of the capsule names the function and the time that's left. HTTP/2 packs headers with **HPACK**: both sides hold a table of frequent lines, and a line that's in it needs one byte. Letters are packed with a code in which frequent ones are shorter. Here is the block of the dump, cut up:

| Bytes | Count | Header | How it's packed |
|---|---:|---|---|
| `83` | 1 | `:method: POST` | line 3 of a table that every HTTP/2 program has |
| `04 97 62 a2 ... 7f` | 25 | `:path: /newspaper.v1.Sports/WatchGoals` | name from the table, 31 characters in 23 bytes, not kept for later |
| `41 8c 45 67 ... c0` | 14 | `:authority: sports.example:80` | name from the table, the value is kept: 1 byte in the next call |
| `86` | 1 | `:scheme: http` | line 6 |
| `40 89 9a ca ... 7f 83 13 60 a7` | 15 | `grpc-timeout: 250m` | a new line, kept |
| `40 02 74 65 86 4d ... 1f` | 11 | `te: trailers` | a new line, kept |
| `5f 8b 1d 75 ... 64` | 13 | `content-type: application/grpc` | name from the table, the value is kept |

1 + 25 + 14 + 1 + 15 + 11 + 13 = 80 (**calc**).

- **`te: trailers`** says "I can read what comes after the body". It's there to find proxies that can't [[1]](#r1).
- **`content-type`** has to begin with `application/grpc`. A server should refuse everything else with HTTP 415, so that a stranger doesn't take a gRPC error with its 200 for a success [[1]](#r1).
- **`grpc-timeout`** is a whole number of at most 8 digits and one letter: `H M S m u n`. Go writes the finest unit that fits: up to 0.1 s in `n`, up to 100 s in `u` [[22]](#r22). A Go client with 250 ms sends something like `249987u`, another number in every call. So this line always costs its bytes again.
- **A real client sends two or three more**: `user-agent`, and `grpc-accept-encoding` with the ways of compression that it can read.

A toy that takes the longest time literally has a trap. `99999999H` is about 11,408 years (**calc**), and Node's timer turns a wait from 2³¹ ms on, 24.8 days, into 1 ms, and refuses one from 2³² ms on with an error. Without the check in `within` of [step 3](#by-29) every call without a deadline would fail, and so would a caller with endless patience.

Sources: [[1]](#r1)[[22]](#r22)

<a id="wi-16"></a>
## `WI-16` Length Prefix & Message Limits
<!-- On the Wire |  | How the reader finds the end of a message, and why 4 MB is a famous number -->
A message has no mark at its end. Protocol Buffers don't need one, but they don't say either where they stop. So gRPC writes five bytes in front: one says whether the message is compressed, four say how long it is.

![Seventeen bytes in a row: flag 00, length 00 00 00 0c, then nine bytes with the word stadium and three with the year 1962](./figures/prefix.svg)
*Figure 16: Ines's form for the photo. 17 bytes on the line for 12 bytes of message.*

**Messages don't care about frames.** One `DATA` frame may hold three messages, or a thousandth of one. By default a frame has at most 16 KiB, so a photo of 5 MB comes in 306 of them, mixed with those of other calls. A reader collects pieces until the promised length is there. [Step 1](#by-27) reads two messages out of pieces of 9 bytes.

Four bytes can promise 4,294,967,295. A reader who believes that and sets the memory aside is dead after a handful of calls. Therefore every library has a limit, 4 MiB by default, and checks it against the promise, before the message is there:

```text
$ python3 run.py break_it
...
flag 1, nothing announced   13  flag 1, but no compression was announced
a photo of 5 MB             8   message of 5000021 bytes, limit 4194304
photo, then a reset (2)     13  the stream was reset with code 2
reset before any work (7)   14  the stream was reset with code 7
photo, then a dead line     14  the connection broke
HTTP 503 from a proxy       14  HTTP 503 without a status
HTTP 200 with a login page  2   HTTP 200 without a status
5 MB, and a limit of 8 MiB  0   "The whole team"
```

- **The receiver refuses**, not the sender. The archive sent the 5 MB happily, and it's the page that says 8. So the limit is raised in the client for large answers, and in the server for large questions. Raising it at the wrong end is the most common failed repair.
- **The number in the error is the whole message**: 5,000,000 bytes of picture, 5 around it, 16 for the caption = 5,000,021 (**calc**).
- **Don't make 4 MiB into 400.** The whole message sits in memory on both sides before your code sees its first byte. Send large things as a stream of pieces, or send an address from which they can be fetched.
- **The limit counts the message after unpacking** in Java [[18]](#r18), and it has to: 4 MB of zeros fit into a few kilobytes.

Sources: [[1]](#r1)[[16]](#r16)[[17]](#r17)[[18]](#r18)

<a id="wi-17"></a>
## `WI-17` Trailers & Error Details
<!-- On the Wire |  | Where the last word stands, and how it can say which line of the form is wrong -->
The last small capsule is a block of headers behind the body, the **trailers**. HTTP had them long before, and hardly anybody used them. gRPC needs them, because a status in front would have to be sent before the work is done.

If there's no answer at all, the whole reply is one single block: 200, content type and status together, called **trailers-only**. It's meant for errors that are known at once [[1]](#r1). So a client looks for `grpc-status` in two places.

`grpc-status: 3` says "your form is wrong". Which line? For that a server can add a typed message. It uses a form of its own, `google.rpc.Status` [[23]](#r23), written as bytes and then as base64, because it has to fit into a header. [payloads.mjs](build/payloads.mjs) builds one:

```text
$ python3 run.py payloads
grpc-status: 3
grpc-message: bad year
grpc-status-details-bin: CAMSCGJhZCB5ZWFyGlEKKXR5cGUuZ29vZ2xlYXBpcy5jb20vZ29vZ2xlLnJwYy5CYWRSZXF1ZXN0EiQKIgoEeWVhchIaVGhlIGFyY2hpdmUgYmVnaW5zIGluIDE5MjE
95 bytes of message, 127 characters in the header
read back: type.googleapis.com/google.rpc.BadRequest, field "year": The archive begins in 1921

...
```

- **A program reads the field and marks the box in red.** It never has to search in a sentence.
- **Inside is an `Any`**: the address of a type and its bytes, so that details of a new kind can travel. Ready-made ones exist for wrong fields, for a time to wait, and for a share that's used up [[24]](#r24).
- **It isn't in the core of gRPC.** C++, Go, Java, Python and Ruby have helpers for it. For Node and gRPC-Web the documentation speaks of open requests [[25]](#r25).
- **127 characters are much for a header.** The suggested limit for all trailers together is 8 KiB [[1]](#r1).

And the sheet through the hatch? gRPC-Web keeps the five bytes and gives the flag a second meaning: if the highest bit is set, the piece holds trailers [[13]](#r13).

```text
$ python3 run.py payloads
...

the same answer for a browser, all of it in the body
message  00 00 00 00 17 0a 15 54 68 65 20 6f 6c 64 20 73 74 61 64 69 75 6d 2c 20
message  31 39 36 32
trailers 80 00 00 00 0f 67 72 70 63 2d 73 74 61 74 75 73 3a 30 0d 0a
as text (grpc-web-text): AAAAABcKFVRoZSBvbGQgc3RhZGl1bSwgMTk2MoAAAAAPZ3JwYy1zdGF0dXM6MA0K
```

The first message is the caption for the old stadium with 5 + 23 bytes. The last piece begins with `80`, has a length of 15, and `67 72 70 63 ...` is the text `grpc-status:0`.

Sources: [[1]](#r1)[[13]](#r13)[[23]](#r23)[[24]](#r24)[[25]](#r25)

<a id="wi-18"></a>
## `WI-18` Broken Endings
<!-- On the Wire |  | What a client must report when the last capsule is missing, late or nonsense -->
Every way in which an answer can break ends in one number for the caller, also when the server never sent one. The specification asks for that: a client has to make up a status if none came [[1]](#r1). Here a bad server tries 16 endings on the client of this page:

```text
$ python3 run.py break_it
the server sends            the caller gets
photo, then status 0        0   "The old stadium, 1962"
photo, no trailers          13  the stream ended without a status
only headers, status 5      5   no such photo
half a photo, status 0      13  status 0, but the last message was cut
half a photo, status 8      8   shelf full
no photo, status 0          13  0 answers in place of one
two photos, status 0        13  2 answers in place of one
photo, status "fine"        2   status "fine" isn't a number
length 4,294,967,295        8   message of 4294967295 bytes, limit 4194304
flag 1, nothing announced   13  flag 1, but no compression was announced
a photo of 5 MB             8   message of 5000021 bytes, limit 4194304
photo, then a reset (2)     13  the stream was reset with code 2
reset before any work (7)   14  the stream was reset with code 7
photo, then a dead line     14  the connection broke
HTTP 503 from a proxy       14  HTTP 503 without a status
HTTP 200 with a login page  2   HTTP 200 without a status
...
```

- **"Photo, no trailers" is an error, although the photo is there.** The client can't know whether something was missing. That's Ines at 17:56.
- **"Half a photo, status 8" reports 8.** The server's word wins over what the client could guess.
- **"Half a photo, status 0" has to be caught by the client**: the server says that all is well, and the promised length isn't there.
- **A dead line, a reset with code 7 and a proxy's 503 become 14.** These may be repeated if it does no harm when the method runs twice. Only code 7 promises that nobody has begun.
- **A login page with HTTP 200** becomes 2, not a success. The content type gives it away.
- **When a proxy answers in place of the server**, there's only an HTTP number, and gRPC has a fixed table for that: 400 becomes 13, 401 becomes 16, 403 becomes 7, 404 becomes 12, and 429, 502, 503 and 504 become 14. Everything else is 2 [[26]](#r26). The table counts only if no `grpc-status` came. So a 12 can also mean that a proxy didn't know the address.

**The documents and a real client disagree in two of these.** Both rows were read in the source, not run:

| What came | gRPC's documents | gRPC for Go, 1.86.0 | This page's client |
|---|---|---|---|
| 200, a body, and no status | 2 `UNKNOWN` [[26]](#r26) | 13 `INTERNAL`, "server closed the stream without sending trailers" [[27]](#r27) | 13 |
| no message or two where one was due | 12 `UNIMPLEMENTED` [[4]](#r4) | 13 `INTERNAL`, "cardinality violation" [[28]](#r28) | 13 |

So a program that decides "2 may be repeated, 13 not" behaves differently in two languages. Decide by groups instead: 14 may be repeated for methods that can run twice, the rest not without a look.

**A proxy that knows HTTP/2 and forgets the trailers** is the meanest case, because it treats good and bad answers differently:

```text
$ python3 run.py break_it proxy
direct             GetPhoto  0   "The old stadium, 1962"
direct             GetFilm   12  no method /newspaper.v1.Archive/GetFilm
through the proxy  GetPhoto  13  the stream ended without a status
through the proxy  GetFilm   12  no method /newspaper.v1.Archive/GetFilm
```

Every success fails now, and the error for a missing method comes through perfectly, because it's trailers-only: the status sat in the first block. Whoever tests such a proxy with a wrong call sees gRPC working. Test with a call that succeeds.

Sources: [[1]](#r1)[[4]](#r4)[[26]](#r26)[[27]](#r27)[[28]](#r28)

<a id="ti-19"></a>
## `TI-19` Deadline Across Four Stations
<!-- The Clock | Who gives up first | Why the last one stops last, and what it takes to turn that around -->
Moritz keeps old negatives in a store outside of the city, and tonight the store needs 400 ms. So the question passes four stations: `page`, `archive`, `darkroom`, `negatives`. Each works 20 ms before it asks the next one, and each way takes 10 ms. Who gives up when?

```text
$ python3 run.py deadline
a new 250 ms at every station, and no word to the others
  page       starts at   0, gives the next one 250 from  0 on, stops at 250
  archive    starts at  10, gives the next one 250 from 30 on, stops at 280
  darkroom   starts at  40, gives the next one 250 from 60 on, stops at 310
  negatives  starts at  70, has no limit, stops at 470
  work after 250 ms, all stations together: 310 ms. The page heard: nothing
the time that is left travels along
  page       starts at   0, may use 250, stops at 250
  archive    starts at  10, may use 250, stops at 260
  darkroom   starts at  40, may use 230, stops at 270
  negatives  starts at  70, may use 210, stops at 280
  work after 250 ms, all stations together: 60 ms. The page heard: 4 the time is over
the same, and every station keeps 30 ms for its answer
  page       starts at   0, may use 250, stops at 220
  archive    starts at  10, may use 220, stops at 210
  darkroom   starts at  40, may use 170, stops at 200
  negatives  starts at  70, may use 120, stops at 190
  work after 250 ms, all stations together: 0 ms. The page heard: 4 negatives had no more time
```

![Dots for four stations and three ways. With a new 250 ms at each station they stop at 250, 280, 310 and 470. With the time left they stop at 250 to 280. With 30 ms kept back they stop at 220, 210, 200 and 190](./figures/stations.svg)
*Figure 17: At the first station two dots lie on each other, both stop at 250. Only the green dots go down to the right: the last station gives up first and can still say so. Drawn from the output of [deadline.mjs](build/deadline.mjs).*

**A new 250 at every station** is what fixed time limits do. Each 250 begins when a station asks the next one: `archive` asks at 30 and gives up at 280, `darkroom` asks at 60 and gives up at 310. The store asks nobody, so it has no limit at all. The page has closed at 250, and the store works on until 470. Together that's 310 ms of work for nobody, for each photo.

**The time that's left** comes much closer, but look at the order: 250, 260, 270, 280. The deadline is sent as a duration, and each server counts from the arrival. So every station's end lies one way of 10 ms behind the one before (**calc**: 250 + 3 × 10 = 280). The red capsule leaves the page at 250 and needs the same 10 ms. It arrives at the very moment at which the archive's own clock runs out. So why send the time at all? Because it also works when the line is broken and no red capsule comes through.

**30 ms kept back** at each station, for two ways and a sentence, turn the order around. The store gives up at 190, and at 220 the page hears "negatives had no more time". It knows who was slow, and it has 30 ms left for an old photo from its own shelf. The price: the store got 120 ms in place of 210. With four stations that's fine, with ten the reserve eats the deadline. Then keep back only at the first two.

gRPC does the second way by itself in Go and Java. The third is up to you: give the inner call a shorter deadline than your own.

Sources: [[5]](#r5)

<a id="se-20"></a>
## `SE-20` Connection Age
<!-- Servers | The new room | How a fourth server gets its first call, measured with four settings -->
Two things kept Teo idle: nobody took turns, and nobody knew of him. This experiment separates them. Ten clients call three servers, 120 calls per round. After ten minutes a fourth server starts. The calls and connections are real. Only the minutes are counted, one round for 30 seconds.

```text
$ python3 run.py balance
balancer for connections
  calls of the fourth server per round: 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
  last round: 48, 36, 36, 0 of 120
balancer for connections, and connections end after 5 minutes
  calls of the fourth server per round: 0 0 0 0 12 12 12 12 24 24 24 24 24 36 24 24 36 36 36 24 24 36 36 24 24 36 36 24 24 36 36 24 24 36 36 36 24 24 36 24
  last round: 36, 36, 24, 24 of 120
client shares its calls
  calls of the fourth server per round: 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0
  last round: 40, 40, 40, 0 of 120
client shares its calls, and connections end after 5 minutes
  calls of the fourth server per round: 6 9 12 15 15 18 24 24 30 30 30 30 30 30 30 30 30 30 30 30 30 30 30 30 30 30 30 30 30 30 30 30 30 30 30 30 30 30 30 30
  last round: 30, 30, 30, 30 of 120
```

![Steps over 20 minutes. Without an end of the connections the new server stays at zero. With an end after five minutes a client that takes turns reaches the fair share of 30 after four minutes and stays there. Behind a balancer for connections the server jumps between 24 and 36](./figures/newcomer.svg)
*Figure 18: What brings calls to the new server is the end of old connections. What makes them even is taking turns. Drawn from the output of [balance.mjs](build/balance.mjs).*

- **Taking turns alone gives 0.** The client shares perfectly among the three it knows. It looks at the list again only when a connection ends. That's how gRPC's DNS lookup works, too [[29]](#r29), and Go asks at most once in 30 s [[30]](#r30).
- **With an end after 5 minutes** (`MAX_CONNECTION_AGE`) all have found Teo after 4. Each client has three connections of different age, and the first one that ends makes it read the list.
- **Behind a balancer for connections** it's never even: 10 connections for 4 servers are 3, 3, 2 and 2, so 36, 36, 24 and 24 calls (**calc**: 12 per connection).
- **A gentle end loses no short call.** The server sends `GOAWAY`: "no new calls here, the running ones may finish". It names the last stream it accepted, and everything after it can go elsewhere [[1]](#r1). For calls that never finish there's a second limit, `MAX_CONNECTION_AGE_GRACE`.
- **Not all at once**: gRPC adds up to 10 % more or less to each age by itself [[19]](#r19).

**The bill.** A thousand clients with a connection to each of 50 servers open 50,000 connections in 300 s, 167 a second (**calc**), each with a handshake for encryption. Half a minute instead of five would be 1,667.

**When it loses**: a stream that lives for hours is cut by the grace limit, and a client that isn't prepared shows an error every five minutes. And a server that needs the new help within 20 seconds can't wait for an age. Then a proxy or a control program that pushes the list is the better way: [Dynamic Proxy Configuration](../../../networking/service-proxies/dynamic-proxy-configuration/README.md).

![Five brass boxes side by side, each with rows of small colored lamps and numbered switches, on top of thick pipes](./figures/prague-heads.jpg)
*Figure 19: Before there were proxies: the heads of the five main lines of the pneumatic post in Prague. Where several lines end in one room, somebody can send each capsule on by itself. Photo: Serych at Czech Wikipedia, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Hlavy-tras.jpg).*

Sources: [[1]](#r1)[[19]](#r19)[[29]](#r29)[[30]](#r30)

<a id="se-21"></a>
## `SE-21` Stream Limits & Handler Threads
<!-- Servers |  | Where calls wait before anybody works on them -->
A tube has room for many capsules, and a room has only so many hands. Between them calls wait, and hardly any graph shows it.

**In the client.** A server may allow only so many open streams per connection, and 100 is a common value [[37]](#r37). On a good evening one `page` has 120 calls a second × 0.150 s = 18 on their way (**calc**). If the archive becomes slow, 4 s for each photo, and there's no deadline, it would be 480. With one connection, as `pick_first` has it, 100 travel and 380 wait inside the client. All ten `page` servers together have 1,000 calls at the archive and 3,800 at home (**calc**). The archive's graphs show the 1,000, each taking 4 s, and nothing of the 3,800. With `round_robin` a page has three connections: 300 travel, 180 wait. With the deadline of 250 ms at most 30 are on their way. [Exercise 4](#by-33) builds the jam.

**In the server.** 400 calls a second × 0.130 s = 52 handlers are at work at any moment (**calc**). What that means depends on the language:

| | A handler that waits | At 52 at once |
|---|---|---|
| Go | has a goroutine of its own, a very light thread [[31]](#r31) | no problem, and no limit either |
| Java, C++ (sync) | holds a thread | a pool of 52 threads or more |
| Python (sync) | holds one of the pool's threads, 10 in the tutorial [[32]](#r32) | 10 / 0.130 s = 77 calls a second, 400 arrive |
| Node, Python with `asyncio` | gives the thread back while it waits | no problem, as long as nobody computes. One handler that resizes a picture for 100 ms stops all of them |

On the bad evening a handler waits until its deadline, 250 ms, and 100 are at work. Without a deadline there's no such number. A deadline limits not only the wait of one reader, but the crowd in every room behind.

Streams make both places tighter. `WatchGoals` holds a stream, and in Python a thread, for the whole match. Ten people who watch a match block a server with ten threads.

Sources: [[3]](#r3)[[31]](#r31)[[32]](#r32)[[37]](#r37)

<a id="se-22"></a>
## `SE-22` Flow Control
<!-- Servers |  | Why a server stops sending when nobody reads, and what a long way does to a large photo -->
Hedda sends an album, 40 capsules. Ines opens the first one, then the telephone rings. If Hedda goes on, capsules pile up on Ines's floor. So HTTP/2 lets the receiver say how much may come: a **window**, counted in bytes. Sending uses it up, and the receiver opens it again with a frame called `WINDOW_UPDATE`. At the start it's 65,535 bytes for each stream, and the same for the whole connection [[21]](#r21). (TCP below has [a window of its own](../../../networking/tcp/flow-control/README.md) for everything together.)

[flow.mjs](build/flow.mjs) has a reader who stops:

```text
$ python3 run.py flow
an album of 40 pieces, 10002 bytes each with its prefix
the reader stops after piece 1: 108 KB came down the line, the handler waits with piece 14 in its hand
a small photo on the same line: status 0
a small photo on another line:  status 0
the same line with 16 stopped albums: status 0
the reader goes on: 40 pieces read
```

- **The handler waits at `yield`**, with piece 14 in its hand. That's what the wait for `drain` in [step 2](#by-28) is for. Without it the server would put the whole album into its own memory, for each slow reader again.
- **More than 65,535 bytes came down**, because Node takes some pieces off the line before the program asks for them, and opens the window for those.
- **The other calls on the line weren't held up**, not even with 16 stopped albums. The window of the whole connection is opened here as soon as bytes arrive, not when somebody reads them. gRPC for Go does the same, and says why in its source: a slow reader shouldn't starve the others [[27]](#r27). A receiver that ties the two together lets one stopped stream block all.
- **On a long way the window is a brake for everybody.** Whoever may have only 65,535 bytes under way and waits 20 ms for the next permission gets 3.3 MB a second through, on any line (**calc**: 65,535 / 0.020 s). A photo of 5 MB takes 1.5 s. Between continents, at 150 ms, it's 11 s. So Go measures the line and lets the window grow, up to 16 MiB [[41]](#r41).

A handler that waits here still holds its thread, in the languages of the table above that need one.

Sources: [[21]](#r21)[[27]](#r27)[[41]](#r41)

<a id="se-23"></a>
## `SE-23` Health Checks, Keepalive & Reflection
<!-- Servers |  | How one side finds out that the other one is alive, ready, and what it can do -->
Is anybody there? In a house you'd call out. A connection that nobody uses says nothing, also when the other end lost its power an hour ago.

**Keepalive** asks the line. HTTP/2 has a small frame, `PING`, that the other side has to send back at once. No answer within 20 s, and the connection counts as dead. By default a client in gRPC's core never pings [[20]](#r20). Then a dead line is found only when the system's kernel gives up, up to 15 minutes in the case below.

The common accident: a client is set to ping every 10 s, and the server allows one ping in 5 minutes on a quiet line. After a few too many the server ends the connection with `GOAWAY` and the words `too_many_pings` [[20]](#r20). The cure for dead lines cuts healthy ones. Change the server first, then the client.

**Health** asks the room, not the line. A server that has just started accepts calls long before its database connection stands. gRPC has a ready contract for that, `grpc.health.v1.Health`, with `Check` for one question and `Watch` for a stream of news [[33]](#r33). It answers `SERVING` or `NOT_SERVING`, for each service by name. For a quiet end a server says `NOT_SERVING`, sends `GOAWAY`, finishes its calls, and closes.

**Reflection** asks for the contract. Bytes without names are unreadable for a person with a terminal, so a server can offer its `.proto` as a service [[34]](#r34). Then a tool such as `grpcurl` needs no file:

```bash
grpcurl -d '{"subject": "stadium", "year": 1962}' archive.example:443 newspaper.v1.Archive/GetPhoto
```

(Not run here, only held against its manual [[44]](#r44).) Without encryption it needs `-plaintext` in front of the address, and for a server without reflection `-proto newspaper.proto`. Reflection shows every method to everybody who can reach the port. Leave it on inside the house, and off at the border.

Sources: [[20]](#r20)[[33]](#r33)[[34]](#r34)[[44]](#r44)

<a id="rc-24"></a>
## `RC-24` Datadog: Two Idle Pods, 2024
<!-- Real Cases | Told by the people who ran it | What happened when a company with tens of thousands of servers added two -->
Datadog's programs send each other tens of millions of gRPC calls a second. In April 2024 two of its people wrote down what they had learned [[29]](#r29). (The post doesn't say when it happened.)

**What people saw.** A service got too much load, and the number of its pods (copies of a server) went from 10 to 12. The calls per pod stayed at 10,000 a second. The two new ones got nothing.

```mermaid
sequenceDiagram
    participant C as clients
    participant D as DNS
    participant P as pods
    C->>D: who is there?
    D-->>C: 10 addresses
    C->>P: calls
    Note over D,P: two pods are added
    Note over D: knows 12 addresses
    Note over C: still has 10,<br/>nobody asks again
    C->>P: 10,000 calls a second to each old pod
    Note over P: the two new pods: 0
```
*Figure 20: The list in the hall was right. Nobody had a reason to read it.*

**What happened inside.** The clients took turns correctly, with `round_robin`. But gRPC's DNS lookup doesn't watch the list, not even when an entry has run out. It asks again when a connection is closed, and here none was.

**The change.** The servers now end every connection after five minutes, `MaxConnectionAge`. By their account the load then spread to new pods "within the first few seconds" after a start. (Five minutes is the longest life of a connection, and among many clients some connection always ends soon. How long it took until all pods had the same isn't in the post.) With all 12 pods it would be 10 × 10,000 / 12 = 8,333 calls a second for each (**calc**).

**The second lesson in the same post**: lines that die in silence. The kernel of their Linux systems repeated its packets 15 times and gave up after 15 minutes. All that time the client put new calls into a dead line. With gRPC's keepalive turned on, the socket itself gets a limit of 20 seconds for data that nobody confirms.

Six years earlier the blog of Kubernetes had described the first half of the problem: several pods, one of them at work, because all calls of a client stay in one connection [[35]](#r35). There the advice was a proxy.

In the newspaper: Teo was on the list, and the desks had no reason to read it until their lines ended.

Sources: [[29]](#r29)[[35]](#r35)

<a id="rc-25"></a>
## `RC-25` Dropbox: Courier, 2019
<!-- Real Cases |  | How a company changes the forms of hundreds of desks without closing for a day -->
Dropbox had hundreds of services in several languages, with millions of calls a second between them. They used a protocol of their own, protobuf messages over HTTP/1.1. In January 2019 two engineers told how the company moved to **Courier**, gRPC with Dropbox's own additions around it [[36]](#r36).

**Why gRPC.** Mainly because the existing `.proto` files could stay. HTTP/2 with many calls on a line and streams in both directions were welcome.

**How they moved**, step by step:

```mermaid
flowchart TB
    A["0. Freeze the old protocol.<br/>New features only in the new one"] --> B["1. One interface for both.<br/>The generator writes both stubs"]
    B --> C["2. Every service moves to the interface,<br/>still with the old protocol below"]
    C --> D["3. Servers speak both, on two ports.<br/>A client changes over with one line"]
    D --> E["4. Prove that nobody uses the old one,<br/>then remove it"]
```
*Figure 21: One thing changes per step. The riskiest step, the second, doesn't touch the network at all.*

**What they added** is the list of what gRPC leaves to you:

- **A deadline is part of the contract.** Their `.proto` files have an option with a default deadline for each service or method, in the example 1,000 and 5,000 ms. They write that this "fixed whole classes of reliability problems". The deadline goes even into the text of a database query, as a comment, and a proxy in front of MySQL kills queries that are too late.
- **Last come, first served under overload.** Waiting calls sit in a queue with a limit of time and size, and the newest is served first. The oldest has probably been given up already.
- **Cheaper handshakes.** When a service with many connections restarts, all of them are opened again. A change of the key type (RSA 2048 to ECDSA P-256) raised the signatures in their test from 1,528 to 40,411 a second, 26 times (**calc**). Checking a signature became slower.

**What they'd tell others**: the move takes far longer than building the thing, and it's finished only after the cleanup. How long theirs took isn't in the post.

In the newspaper: for a while every desk had two tubes, the old one and the new one, and the same form fitted into both.

Sources: [[36]](#r36)

<a id="rc-26"></a>
## `RC-26` Rapid Reset, 2023
<!-- Real Cases |  | How a stream of red capsules became the largest attack of its time -->
A red capsule is cheap: 13 bytes that say "never mind". In August 2023 attackers sent one right behind each question. The weakness has the number CVE-2023-44487.

**What people saw.** Three companies published their largest peak, in requests a second: Google 398 million, more than in any such attack reported before [[37]](#r37), Cloudflare 201 million [[38]](#r38), and AWS 155 million, on 28 and 29 August [[45]](#r45). Cloudflare's came from about 20,000 machines, so about 10,050 for each (**calc**). In Cloudflare's hardest-hit data centers visitors got the error 502. By its own count about 1 % of requests were hit in the first wave, and for some seconds on 29 August about 12 %. Google reports no outage, and AWS that its network stopped the attack by itself.

![An attacker opens stream 1 and cancels it, then stream 3, then stream 5. After six messages the server has three handlers at work and no open stream](./figures/reset.svg)
*Figure 22: The limit counts open streams. A canceled one is closed at once, and the work that it started isn't.*

**What happened inside.** HTTP/2 limits the calls on one connection by counting open streams, usually to 100. With 80 ms for a round trip an honest client gets 100 / 0.080 s = 1,250 calls a second through (**calc**), because it has to wait for answers. A stream that's canceled doesn't count any longer. So the attacker never reaches the limit and never waits: only the width of its line sets the pace. The server meanwhile has unpacked the headers and perhaps already asked a server behind it.

**In gRPC for Go** it was the same mistake in small: the limit `MaxConcurrentStreams` counted streams, not running handlers. A client that canceled could start more handlers than allowed. Versions 1.56.3, 1.57.1 and 1.58.3 count handlers. The last one came out on 10 October 2023, the day on which Google published [[39]](#r39)[[40]](#r40). The advisory adds: set the limit yourself. The default of a Go server is still practically none [[17]](#r17).

**What the change doesn't cover**: work that a handler has started and left behind when it returned. The release notes say so [[40]](#r40).

In the newspaper: a prankster sends a form and a red capsule, a form and a red capsule. The tube is never full, and Hedda runs to the shelf each time.

Sources: [[17]](#r17)[[37]](#r37)[[38]](#r38)[[39]](#r39)[[40]](#r40)[[45]](#r45)

# Build your own
You need Node.js 22 or later, and nothing else: its module `http2` brings the frames, and the rest is yours. A small Python program starts them and makes sure that no server stays behind. (`node step1.mjs` works as well.)

Save each block under the name that stands before it, all in one folder, and open a terminal there. This one is `run.py`:

```python
# Starts one of the programs of this folder with Node, and ends it again. Run: python3 run.py step1
import atexit, os, shutil, signal, subprocess, sys

node = shutil.which("node", path=os.environ.get("PATH", "") + ":/opt/homebrew/bin:/usr/local/bin")
if not node:
    sys.exit("These programs need Node.js 22 or later: https://nodejs.org")
if len(sys.argv) < 2:
    sys.exit("Which one? For example: python3 run.py step1")
here = os.path.dirname(os.path.abspath(__file__))
if not os.path.exists(os.path.join(here, sys.argv[1] + ".mjs")):
    sys.exit(f"There is no {sys.argv[1]}.mjs here")
child = subprocess.Popen([node, os.path.join(here, sys.argv[1] + ".mjs"), *sys.argv[2:]])
atexit.register(child.kill)                                  # nothing stays behind, whatever happens here
signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))
try:
    sys.exit(child.wait(timeout=40))
except subprocess.TimeoutExpired:
    sys.exit("stopped after 40 s")
```

The bytes inside a message are the subject of [the neighbor page](../../binary-contracts/field-numbers-the-wire-format/README.md). Here is a short version, `message.mjs`, which every step uses:

```js
// The bytes inside a message: lines with numbers, as on the page Field Numbers & the Wire Format.
const varint = n => n < 128 ? [n] : [n % 128 + 128, ...varint(Math.floor(n / 128))];
export const number = (line, n) => Buffer.from([line * 8, ...varint(n)]);
export const bytes = (line, b) => Buffer.concat([Buffer.from([line * 8 + 2, ...varint(b.length)]), b]);
export const text = (line, s) => bytes(line, Buffer.from(s));
export class Malformed extends Error {}
export const form = (...lines) => Buffer.concat(lines);

export function read(message) {                    // {1: ..., 2: ...}: numbers as numbers, the rest as bytes
  const lines = {}; let at = 0;
  const int = () => {
    let n = 0, step = 1, byte;
    do {
      if (at >= message.length) throw new Malformed('the message ends inside a number');
      byte = message[at++]; n += (byte & 127) * step; step *= 128;
    } while (byte > 127);
    return n;
  };
  while (at < message.length) {
    const tag = int(), line = Math.floor(tag / 8), kind = tag % 8;
    if (line === 0) throw new Malformed('no form has a line 0');
    if (kind === 0) lines[line] = int();
    else if (kind === 2) { const n = int(); lines[line] = message.subarray(at, at += n); }
    else throw new Malformed(`this small reader doesn't know kind ${kind}`);
    if (at > message.length) throw new Malformed('the message ends inside a line');
  }
  return lines;
}
```

<a id="by-27"></a>
## `BY-27` Step 1: Five Bytes
<!-- Build Your Own | In five steps | A message that knows its length, and a reader that accepts any pieces -->
The capsule first, in `step1.mjs`. `frame` puts the five bytes in front, and `Reader` finds the messages again, however the network cuts them.

```js
// Step 1: five bytes in front of a message, and a reader that finds the ends again. Run: python3 run.py step1
import { form, number, text } from './message.mjs';

export class Status extends Error {
  constructor(code, message = '') { super(message); this.code = code; }
}

export function frame(message) {
  const five = Buffer.alloc(5);                    // byte 0: compressed or not
  five.writeUInt32BE(message.length, 1);           // bytes 1 to 4: the length, big end first
  return Buffer.concat([five, message]);
}

export class Reader {                              // takes pieces of any size, gives back whole messages
  parts = []; have = 0; length = null;
  constructor(limit = 4 * 1024 * 1024) { this.limit = limit; }
  take(n) {
    if (this.parts.length > 1) this.parts = [Buffer.concat(this.parts)];
    const all = this.parts[0] ?? Buffer.alloc(0);
    this.parts = [all.subarray(n)]; this.have -= n;
    return all.subarray(0, n);
  }
  push(piece) {
    const messages = [];
    this.parts.push(piece); this.have += piece.length;
    for (;;) {
      if (this.length === null) {
        if (this.have < 5) return messages;        // not even the five bytes are here
        const five = this.take(5);
        if (five[0] !== 0) throw new Status(13, `flag ${five[0]}, but no compression was announced`);
        this.length = five.readUInt32BE(1);
        if (this.length > this.limit) throw new Status(8, `message of ${this.length} bytes, limit ${this.limit}`);
      }
      if (this.have < this.length) return messages;
      messages.push(this.take(this.length)); this.length = null;
    }
  }
  get inside() { return this.have > 0 || this.length !== null; }   // true: a message has begun and isn't complete
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const photo = form(text(1, 'stadium'), number(2, 1962)), goal = form(number(1, 76), text(2, '1:0'));
  console.log('form   ', photo.toString('hex', 0).replace(/../g, '$& '));
  console.log('framed ', frame(photo).toString('hex').replace(/../g, '$& '));
  const stream = Buffer.concat([frame(photo), frame(goal)]), reader = new Reader();
  for (let at = 0; at < stream.length; at += 9) {
    const got = reader.push(stream.subarray(at, at + 9));
    console.log(`piece of ${Math.min(9, stream.length - at)} bytes: ${got.length} whole message(s)`, got.map(m => m.length + ' bytes').join(', '));
  }
}
```

```text
$ python3 run.py step1
form    0a 07 73 74 61 64 69 75 6d 10 aa 0f
framed  00 00 00 00 0c 0a 07 73 74 61 64 69 75 6d 10 aa 0f
piece of 9 bytes: 0 whole message(s)
piece of 9 bytes: 1 whole message(s) 12 bytes
piece of 9 bytes: 0 whole message(s)
piece of 2 bytes: 1 whole message(s) 7 bytes
```

29 bytes come in pieces of 9. The first message is complete in the middle of the second piece, and what's left of that piece is kept for the next one. The limit is checked in the moment in which the length is known.

<a id="by-28"></a>
## `BY-28` Step 2: One Call
<!-- Build Your Own |  | A server and a client that agree on where the last word stands -->
Now the tube, in `step2.mjs`. The server finds a method by its path and sends its answers, then the status in the trailers. The client collects messages and believes nothing until it has the status.

```js
// Step 2: one call. The status comes last, behind the answer. Run: python3 run.py step2
import http2 from 'node:http2';
import net from 'node:net';
import { once } from 'node:events';
import { form, Malformed, number, read, text } from './message.mjs';
import { frame, Reader, Status } from './step1.mjs';

const escape = s => [...Buffer.from(s)].map(b => b < 32 || b > 126 || b === 37 ? '%' + b.toString(16).toUpperCase().padStart(2, '0')
  : String.fromCharCode(b)).join('');
const unescape = s => { try { return decodeURIComponent(s); } catch { return s; } };

// ---- the server: methods = {'/newspaper.v1.Archive/GetPhoto': async function* (message, context) { yield answer; }}
export async function serve(methods, options = {}) {
  const server = http2.createServer(options);
  server.on('sessionError', () => {});
  server.on('stream', async (stream, headers) => {
    const gone = new AbortController();
    stream.on('error', () => {}).on('close', () => gone.abort());    // the caller has hung up, or everything is sent
    let code = 0, words = '';
    const start = extra => stream.respond({ ':status': 200, 'content-type': 'application/grpc', ...extra }, extra ? { endStream: true, sendDate: false } : { waitForTrailers: true, sendDate: false });
    try {
      if (headers[':method'] !== 'POST') return stream.respond({ ':status': 405 }, { endStream: true });
      if (!headers['content-type']?.startsWith('application/grpc')) return stream.respond({ ':status': 415 }, { endStream: true });
      const method = Object.hasOwn(methods, headers[':path']) && methods[headers[':path']], reader = new Reader(), asked = [];
      if (!method) throw new Status(12, `no method ${headers[':path']}`);
      if ((headers['grpc-encoding'] ?? 'identity') !== 'identity') throw new Status(12, 'this server reads no compressed messages');
      for await (const piece of stream.iterator({ destroyOnReturn: false })) {     // after an error we still want to answer
        asked.push(...reader.push(piece));
        if (asked.length > 1) break;                                 // nobody may fill the memory with messages
      }
      if (asked.length !== 1 || reader.inside) throw new Status(reader.inside ? 13 : 12, 'expected exactly one whole message');
      for await (const answer of method(asked[0], { headers, signal: gone.signal })) {
        if (stream.destroyed) return;
        if (!stream.headersSent) start();
        if (!stream.write(frame(answer))) await once(stream, 'drain', { signal: gone.signal });
      }
    } catch (error) {
      [code, words] = error instanceof Status ? [error.code, error.message]
        : error instanceof Malformed ? [13, error.message] : [2, 'the method failed'];   // no details for strangers
    }
    if (stream.destroyed) return;
    const last = { 'grpc-status': String(code), ...words && { 'grpc-message': escape(words) } };
    if (!stream.headersSent) {                                       // "trailers-only": headers and status in one
      start(last); stream.resume();
      return setTimeout(() => stream.close(), 1000).unref();          // whoever still sends gets a second, then we hang up
    }
    stream.on('wantTrailers', () => stream.sendTrailers(last));
    stream.end();
  });
  server.listen(0, '127.0.0.1'); await once(server, 'listening');
  return server;
}

// ---- the client
const FROM_HTTP = { 400: 13, 401: 16, 403: 7, 404: 12, 429: 14, 502: 14, 503: 14, 504: 14 };
const FROM_RESET = { 7: 14, 8: 1, 11: 8, 12: 7 };                    // all others: 13

export const connect = (port, name = 'archive.example') =>
  http2.connect(`http://${name}`, { createConnection: () => net.connect(port, '127.0.0.1') }).on('error', () => {});

const torn = (session, stream) => session.destroyed ? new Status(14, 'the connection broke')
  : new Status(FROM_RESET[stream.rstCode] ?? 13, `the stream was reset with code ${stream.rstCode}`);

export async function* call(session, path, message, { headers = {}, signal, limit } = {}) {
  let first, last, stream;
  try {
    stream = session.request({ ':method': 'POST', ':path': path, ...headers, te: 'trailers', 'content-type': 'application/grpc' }, { signal });
  } catch { throw new Status(14, 'no connection'); }
  stream.on('response', h => first = h).on('trailers', h => last = h).on('error', () => {});
  const reader = new Reader(limit); let read = false;
  try {
    stream.end(frame(message));
    for await (const piece of stream) {
      if (first?.['content-type']?.startsWith('application/grpc')) yield* reader.push(piece);
    }
    read = true;
  } catch (error) {
    if (error instanceof Status) throw error;                        // too large, or a flag that nobody announced
    throw signal?.aborted ? new Status(1, 'canceled here') : torn(session, stream);
  } finally { if (!read && !stream.closed) stream.close(http2.constants.NGHTTP2_CANCEL); }   // hang up: nobody reads on
  const end = last ?? first ?? {}, code = end['grpc-status'];        // trailers-only: the status is in the first block
  if (code === undefined) {
    if (!stream.closed) await once(stream, 'close');
    if (stream.rstCode || session.destroyed) throw torn(session, stream);
    if (first?.[':status'] === 200 && first['content-type']?.startsWith('application/grpc')) throw new Status(13, 'the stream ended without a status');
    throw new Status(FROM_HTTP[first?.[':status']] ?? 2, `HTTP ${first?.[':status']} without a status`);
  }
  if (!/^\d+$/.test(code)) throw new Status(2, `status "${code}" isn't a number`);
  if (code !== '0') throw new Status(Number(code), unescape(end['grpc-message'] ?? ''));
  if (reader.inside) throw new Status(13, 'status 0, but the last message was cut');
}

export async function one(answers) {                                 // for methods with exactly one answer
  const all = [];
  for await (const answer of answers) all.push(answer);
  if (all.length !== 1) throw new Status(13, `${all.length} answers in place of one`);
  return all[0];
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const photos = new Map([['stadium', 'The old stadium, 1962']]);
  const archive = await serve({
    '/newspaper.v1.Archive/GetPhoto': async function* (message) {
      const subject = String(read(message)[1] ?? '');
      if (!subject) throw new Status(3, 'line 1, the subject, is empty');
      if (!photos.has(subject)) throw new Status(5, `no photo of "${subject}"`);
      yield form(text(1, photos.get(subject)));
    },
  });
  const session = connect(archive.address().port);
  for (const [method, subject] of [['GetPhoto', 'stadium'], ['GetPhoto', 'café'], ['GetFilm', 'stadium']]) {
    try {
      const answer = await one(call(session, `/newspaper.v1.Archive/${method}`, form(text(1, subject), number(2, 1962))));
      console.log(`${method} ${subject}: status 0, "${read(answer)[1]}"`);
    } catch (error) { console.log(`${method} ${subject}: status ${error.code}, ${error.message}`); }
  }
  process.exit();
}
```

```text
$ python3 run.py step2
GetPhoto stadium: status 0, "The old stadium, 1962"
GetPhoto café: status 5, no photo of "café"
GetFilm stadium: status 12, no method /newspaper.v1.Archive/GetFilm
```

- **`é` in the second line** has made it through a header that can hold only simple characters: `escape` sends it as `%C3%A9`.
- **`torn` and the lines after the loop** are the part that nobody sees in a demo. They translate every broken ending into a number.
- **A crash tells a stranger nothing**: "the method failed". What failed belongs in the server's log.

What's missing for real use: encryption, compression, client streams, a limit for the time that a caller takes to send its form, and a log.

<a id="by-29"></a>
## `BY-29` Step 3: An End That Travels
<!-- Build Your Own |  | Two wrappers that carry the deadline and the red capsule to the next desk -->
Until now a slow answer holds everybody. `within` makes a context with an end, never later than the one it came from. `callWithin` writes the time that's left on the capsule. `timed` reads it on the other side, and gives the handler a signal that rings at the end or at a red capsule. The last two are interceptors: they stand around a call and a method and change neither.

First `clock.mjs`, with the slow clock and a tube that needs 10 ms:

```js
// The clock of these programs runs 6 times slower than a real one, so that a busy computer doesn't blur the times.
// All numbers are milliseconds of the page: 250 here are 1,500 on your wall. Below it, a wire that takes 10 ms.
import net from 'node:net';
import { once } from 'node:events';
export const SLOW = 6;
const zero = performance.now();
export const now = () => (performance.now() - zero) / SLOW;
export const sleep = (ms, signal) => new Promise((done, stop) => {
  if (signal?.aborted) return stop(signal.reason);
  const timer = setTimeout(done, ms * SLOW);
  signal?.addEventListener('abort', () => { clearTimeout(timer); stop(signal.reason); }, { once: true });
});
export const near = t => Math.floor(t / 10 + 0.15) * 10;      // timers fire late, never early: 153 is printed as 150
export const left = end => -near(now() - end);                // the same for the time that is left
export const say = (who, words, since = 0) => console.log(`${String(near(now() - since)).padStart(4)} ms  ${who.padEnd(9)} ${words}`);

// A tube between two programs. pick() names the port behind it, for each new connection. see() gets every byte that enters.
export async function tube(pick, { delay = 10, see } = {}) {
  const ends = new Set(), later = delay ? what => setTimeout(what, delay * SLOW) : what => what();
  const server = net.createServer(near => {
    const far = net.connect(pick(), '127.0.0.1');
    for (const [from, to, way] of [[near, far, 'up'], [far, near, 'down']]) {
      ends.add(from); from.setNoDelay();
      from.on('data', piece => { see?.(way, piece); later(() => to.write(piece)); });
      from.on('error', () => {}).on('close', () => { ends.delete(from); later(() => to.destroy()); });
    }
  });
  server.listen(0, '127.0.0.1'); await once(server, 'listening');
  return { port: server.address().port, cut: () => ends.forEach(end => end.destroy()) };
}
```

And `step3.mjs` with the wrappers:

```js
// Step 3: an end that travels along, and "never mind". Run: python3 run.py step3 | step3 slow | step3 nevermind
import { form, number, read, text } from './message.mjs';
import { Status } from './step1.mjs';
import { call, connect, one, serve } from './step2.mjs';
import { left, now, say, sleep, SLOW, tube } from './clock.mjs';

const UNITS = { H: 3600e3, M: 60e3, S: 1e3, m: 1, u: 1e-3, n: 1e-6 };
export function timeLeft(header) {                 // 'grpc-timeout: 250m' -> 250
  if (header === undefined) return Infinity;       // nobody named an end: the call may take forever
  const parts = /^(\d{1,8})([HMSmun])$/.exec(header);
  if (!parts) throw new Status(13, `grpc-timeout "${header}"`);
  return parts[1] * UNITS[parts[2]];
}
export function within(ms, parent = {}) {          // a context that ends after ms, and never later than its parent
  const end = Math.min(now() + ms, parent.end ?? Infinity), signals = parent.signal ? [parent.signal] : [];
  const wait = Math.max(0, Math.round((end - now()) * SLOW));
  if (wait < 2 ** 31) signals.push(AbortSignal.timeout(wait));     // a longer timer would ring at once: nobody waits 24 days
  return { ...parent, end, signal: signals.length ? AbortSignal.any(signals) : undefined };
}
const why = (error, context) => error instanceof Status || !context.signal?.aborted ? error
  : now() > context.end - 5 ? new Status(4, 'the time is over') : new Status(1, 'canceled');

export async function* callWithin(session, path, message, context) {       // around the client's call
  const rest = context.end - now();
  if (rest <= 0) throw new Status(4, 'no time left before the call');
  const headers = rest === Infinity ? {} : { 'grpc-timeout': `${Math.ceil(rest)}m` };
  try { yield* call(session, path, message, { headers, signal: context.signal }); }
  catch (error) { throw error.code === 1 ? why(new Error(), context) : error; }
}
export const timed = method => async function* (message, context) {        // around the server's method
  const inner = within(timeLeft(context.headers['grpc-timeout']), context);
  try { yield* method(message, inner); } catch (error) { throw why(error, inner); }
};

if (import.meta.url === `file://${process.argv[1]}`) {
  const mode = process.argv[2] ?? 'good', work = mode === 'slow' ? 400 : 80;
  let start = 0;
  const log = (who, words) => say(who, words, start);
  const told = (who, method) => timed(async function* (message, context) {
    log(who, `gets the form, ${left(context.end)} ms left`);
    try { yield* method(message, context); log(who, 'answers'); }
    catch (error) { log(who, `stops: ${why(error, context).message}`); throw error; }
  });
  const darkroom = await serve({ '/newspaper.v1.Darkroom/MakePrint': told('darkroom', async function* (message, context) {
    await sleep(work, context.signal);
    yield form(text(1, 'The old stadium, 1962'));
  }) });
  const toDarkroom = connect((await tube(() => darkroom.address().port)).port);
  const archive = await serve({ '/newspaper.v1.Archive/GetPhoto': told('archive', async function* (message, context) {
    await sleep(20, context.signal);                                       // finds the negative
    const print = await one(callWithin(toDarkroom, '/newspaper.v1.Darkroom/MakePrint', message, context));
    await sleep(10, context.signal);                                       // writes the caption
    yield print;
  }) });
  const toArchive = connect((await tube(() => archive.address().port)).port);
  await sleep(40);                                                         // both connections stand
  start = now();
  const stop = new AbortController(), context = within(250, { signal: stop.signal });
  if (mode === 'nevermind') setTimeout(() => { log('page', 'never mind'); stop.abort(); }, 80 * SLOW);
  log('page', 'asks for the photo, 250 ms left');
  try {
    const photo = await one(callWithin(toArchive, '/newspaper.v1.Archive/GetPhoto', form(text(1, 'stadium'), number(2, 1962)), context));
    log('page', `prints "${read(photo)[1]}"`);
  } catch (error) { log('page', `goes on without the photo: status ${error.code}, ${error.message}`); }
  await sleep(60);                                                         // the others hear it later
  process.exit();
}
```

```text
$ python3 run.py step3
   0 ms  page      asks for the photo, 250 ms left
  10 ms  archive   gets the form, 250 ms left
  40 ms  darkroom  gets the form, 230 ms left
 120 ms  darkroom  answers
 140 ms  archive   answers
 150 ms  page      prints "The old stadium, 1962"
```

The good evening: 10 + 20 + 10 + 80 + 10 + 10 + 10 = 150 ms (**calc**). `step3 slow` and `step3 nevermind` are the two outputs in [Deadlines & Cancellation](#ca-08).

<a id="by-30"></a>
## `BY-30` Step 4: Goals, One by One
<!-- Build Your Own |  | An answer that comes in parts, and what you may print when it breaks off -->
Nothing new is needed below. A method that yields three times is a stream. What's new in `step4.mjs` is the reader's side: `final` becomes true only behind the loop.

```js
// Step 4: many answers, and the last word. Run: python3 run.py step4 | step4 broken
import { form, number, read, text } from './message.mjs';
import { connect, serve } from './step2.mjs';
import { callWithin, timed, within } from './step3.mjs';
import { now, say, sleep, SLOW, tube } from './clock.mjs';

export const GOALS = [[20, 76, '1:0'], [70, 81, '1:1'], [150, 89, '2:1']];  // when it falls, minute of the match, score
export const sports = () => serve({ '/newspaper.v1.Sports/WatchGoals': timed(async function* (message, context) {
  const start = now();
  for (const [at, minute, score] of GOALS) {
    await sleep(start + at - now(), context.signal);
    yield form(number(1, minute), text(2, score));
  }
  await sleep(start + 170 - now(), context.signal);                        // the final whistle
}) });

if (import.meta.url === `file://${process.argv[1]}`) {
  const server = await sports(), wire = await tube(() => server.address().port), session = connect(wire.port, 'sports.example');
  await sleep(40);
  const start = now(), log = words => say('page', words, start);
  if (process.argv[2] === 'broken') setTimeout(wire.cut, 120 * SLOW);
  let score = '0:0', final = false;
  try {
    for await (const goal of callWithin(session, '/newspaper.v1.Sports/WatchGoals', form(text(1, 'harbor')), within(250))) {
      score = String(read(goal)[2]);
      log(`minute ${read(goal)[1]}, ${score}`);
    }
    final = true;
    log('status 0: that was all');
  } catch (error) { log(`status ${error.code}: ${error.message}`); }
  console.log(final ? `the paper prints: final score ${score}` : `the paper prints: ${score} when we last heard`);
  process.exit();
}
```

```text
$ python3 run.py step4
  40 ms  page      minute 76, 1:0
  90 ms  page      minute 81, 1:1
 170 ms  page      minute 89, 2:1
 190 ms  page      status 0: that was all
the paper prints: final score 2:1
```

Now the line is cut at 120 ms, between the second and the third goal:

```text
$ python3 run.py step4 broken
  40 ms  page      minute 76, 1:0
  90 ms  page      minute 81, 1:1
 120 ms  page      status 14: the connection broke
the paper prints: 1:1 when we last heard
```

Many programs catch the error, do nothing with it and go on. Try it: write `catch {}`, and let the last line print `final score` in every case. Then the paper prints "final score 1:1", and there's no error message anywhere. That's Figure 4.

<a id="by-31"></a>
## `BY-31` Step 5: Three Rooms
<!-- Build Your Own |  | A channel that takes turns and reads the list again -->
The channel in [step5.mjs](build/step5.mjs) holds one connection per address. `turn` counts up, and each call takes the next one. When a server says goodbye, `drop` forgets the connection and reads the list again.

```js
// Step 5: a client that shares its calls among several servers. Run: python3 run.py step5
import { form, read, text } from './message.mjs';
import { Status } from './step1.mjs';
import { call, connect, one, serve } from './step2.mjs';
import { tube } from './clock.mjs';

export class Channel {                             // one name, several connections behind it
  lines = new Map(); turn = 0;
  constructor(find, share = true) { this.find = find; this.share = share; this.look(); }
  look() {                                         // ask for the addresses, connect to the new ones
    const ports = this.find();
    for (const port of this.share ? ports : ports.slice(0, 1)) {
      if (this.lines.has(port)) continue;
      const session = connect(port), drop = () => { if (this.lines.get(port) === session) { this.lines.delete(port); if (!this.shut) this.look(); } };
      session.on('goaway', drop).on('close', drop);                // the server says goodbye, or the line is dead
      this.lines.set(port, session);
    }
  }
  call(path, message, options) {                   // the next line for every single call
    const lines = [...this.lines.values()];
    if (!lines.length) throw new Status(14, 'no server');
    return call(lines[this.turn++ % lines.length], path, message, options);
  }
  close() { this.shut = true; for (const session of this.lines.values()) session.close(); }
}

export const PHOTO = '/newspaper.v1.Archive/GetPhoto';
export const archive = async name => {             // a server that counts its calls
  const server = await serve({ [PHOTO]: async function* () { server.calls++; yield form(text(1, name)); } });
  server.calls = 0;
  return server;
};

if (import.meta.url === `file://${process.argv[1]}`) {
  for (const mode of ['one line through a balancer', 'the client shares its calls']) {
    const rooms = await Promise.all(['A', 'B', 'C'].map(archive)), ports = () => rooms.map(room => room.address().port);
    let next = 0;
    const balancer = await tube(() => ports()[next++ % rooms.length], { delay: 0 });      // deals out connections
    const channel = mode.startsWith('one') ? new Channel(() => [balancer.port], false) : new Channel(ports);
    const run = async calls => {
      rooms.forEach(room => room.calls = 0);
      for (let i = 0; i < calls; i++) await one(channel.call(PHOTO, form(text(1, 'stadium'))));
      return rooms.map((room, i) => `${'ABCD'[i]} ${room.calls}`).join(', ');
    };
    console.log(mode);
    console.log('  three rooms:                ', await run(120));
    rooms.push(await archive('D'));
    console.log('  a fourth opens:             ', await run(120));
    channel.look();
    console.log('  the client asks who is there:', await run(120));
    channel.close();
  }
  process.exit();
}
```

```text
$ python3 run.py step5
one line through a balancer
  three rooms:                 A 120, B 0, C 0
  a fourth opens:              A 120, B 0, C 0, D 0
  the client asks who is there: A 120, B 0, C 0, D 0
the client shares its calls
  three rooms:                 A 40, B 40, C 40
  a fourth opens:              A 40, B 40, C 40, D 0
  the client asks who is there: A 30, B 30, C 30, D 30
```

Look at the line "a fourth opens" in the second half: the client that shares its calls still gives D nothing. Only after `look` it's 30 for each. In [Connection Age](#se-20) it's the end of old connections that calls `look`.

<a id="by-32"></a>
## `BY-32` Break It
<!-- Build Your Own |  | What strangers send, and what your server says to it -->
[break_it.mjs](build/break_it.mjs) has the bad servers from [Broken Endings](#wi-18). A server meets bad callers just as often. [strangers.mjs](build/strangers.mjs) sends 18 calls, and the expected numbers were typed by hand, before the first run:

```text
$ python3 run.py strangers
a good call                grpc 0
GET in place of POST       http 405
JSON                       http 415
a method of nobody         grpc 12   no method /constructor
no message                 grpc 12   expected exactly one whole message
two messages               grpc 12   expected exactly one whole message
half a message             grpc 13   expected exactly one whole message
a length of 4 GB           grpc 8    message of 4294967295 bytes, limit 4194304
flag 1, nothing announced  grpc 13   flag 1, but no compression was announced
gzip, announced            grpc 12   this server reads no compressed messages
bytes that are no form     grpc 13   the message ends inside a number
an empty form              grpc 3    line 1, the subject, is empty
subject "constructor"      grpc 5    no such photo
an unknown line 9          grpc 0
grpc-timeout: soon         grpc 13   grpc-timeout "soon"
grpc-timeout: -5m          grpc 13   grpc-timeout "-5m"
grpc-timeout: 0m           grpc 4    the time is over
grpc-timeout: 99999999H    grpc 0
18 cases, 0 surprises
```

Three of them failed on that first run, and all for one reason. In Node a loop over a stream **destroys the stream** when it ends early. So the server had refused two messages, 4 GB and a strange flag correctly, and then had no line left on which to say so. `destroyOnReturn: false` in step 2 is the repair. Take it out and run the program again.

Three more things to break:

- Remove the check `wait < 2 ** 31` in step 3. Six cases now get status 2, `a good call` first: no deadline means an endless wait, and Node refuses such a timer.
- In `strangers.mjs`, make `photos` a plain object with `photos[subject]`, and look at the case `constructor`. Every object in JavaScript has a thing of that name.
- Set the limit in `Reader` to `Infinity`: the length of 4 GB gets a 13 in place of the 8, because this stranger hangs up. One who stays on the line keeps the stream open for as long as they like. `timed` starts its clock only when the form is complete.

<a id="by-33"></a>
## `BY-33` Exercises
<!-- Build Your Own |  | Four tasks from a pencil to a jam of 250 calls -->
**1. By hand.** Ines wants the goals of the match "river". Write down all bytes that go into the `DATA` frame. What does an empty message look like?

<details><summary>Answer</summary>

The text has 5 bytes, `72 69 76 65 72`. Line 1 with a text has the tag `0a`, then the length `05`: 7 bytes of message. In front the flag `00` and the length `00 00 00 07`. An empty message is five zeros, and it's a complete message.

```js
// Exercise 1: the call for the match "river", by hand and by program. Run: python3 run.py answer_1
import { text } from './message.mjs';
import { frame, Reader } from './step1.mjs';
const byHand = Buffer.from('00 00 00 00 07 0a 05 72 69 76 65 72'.replaceAll(' ', ''), 'hex');
console.log('by program', frame(text(1, 'river')).toString('hex').replace(/../g, '$& '));
console.log('the same:', byHand.equals(frame(text(1, 'river'))), '| an empty message:', frame(Buffer.alloc(0)).toString('hex').replace(/../g, '$& '),
  '| whole messages in it:', new Reader().push(Buffer.alloc(5)).length);
```

`answer_1.mjs` prints:

```text
$ python3 run.py answer_1
by program 00 00 00 00 07 0a 05 72 69 76 65 72
the same: true | an empty message: 00 00 00 00 00  | whole messages in it: 1
```

</details>

**2. Go on after a break.** In step 4 the page prints "1:1 when we last heard". Change form and program so that it gets the third goal after the line was cut, and no goal twice.

<details><summary>Answer</summary>

The form gets a line 2: "goals after this minute". An old server would step over the line and send all goals again, so the server has to be changed first. All attempts share one deadline. Two goals in the same minute would break this: then the goals need numbers of their own.

```js
// Exercise 2: after a broken line, go on where the last goal was. Run: python3 run.py answer_2
import { form, number, read, text } from './message.mjs';
import { connect, serve } from './step2.mjs';
import { callWithin, timed, within } from './step3.mjs';
import { GOALS } from './step4.mjs';
import { now, say, sleep, SLOW, tube } from './clock.mjs';

const zero = now() + 40;                                                  // 0 ms: one clock for the match and for all calls
const server = await serve({ '/newspaper.v1.Sports/WatchGoals': timed(async function* (message, context) {
  const after = read(message)[2] ?? 0;                                    // new line 2 of the form: goals after this minute
  for (const [at, minute, score] of GOALS) {
    if (minute <= after) continue;
    await sleep(Math.max(0, zero + at - now()), context.signal);
    yield form(number(1, minute), text(2, score));
  }
  await sleep(Math.max(0, zero + 170 - now()), context.signal);
}) });
const wire = await tube(() => server.address().port), evening = within(290);   // one end for all attempts together
await sleep(zero - now()); setTimeout(wire.cut, 120 * SLOW);
let after = 0, score = '0:0', attempt = 0;
for (let done = false; !done;) {
  const session = connect(wire.port); attempt++;
  try {
    for await (const goal of callWithin(session, '/newspaper.v1.Sports/WatchGoals', form(text(1, 'harbor'), number(2, after)), evening)) {
      const lines = read(goal); after = lines[1]; score = String(lines[2]);
      say('page', `attempt ${attempt}: minute ${after}, ${score}`, zero);
    }
    done = true;
  } catch (error) {
    say('page', `attempt ${attempt}: status ${error.code}, ${error.message}`, zero);
    if (error.code !== 14 || attempt === 4) { console.log(`the paper prints: ${score} when we last heard`); process.exit(); }
    await sleep(10 * (0.5 + Math.random() / 2));                         // not all pages at the same moment
  }
}
console.log(`the paper prints: final score ${score}`);
process.exit();
```

`answer_2.mjs` prints:

```text
$ python3 run.py answer_2
  30 ms  page      attempt 1: minute 76, 1:0
  80 ms  page      attempt 1: minute 81, 1:1
 120 ms  page      attempt 1: status 14, the connection broke
 160 ms  page      attempt 2: minute 89, 2:1
the paper prints: final score 2:1
```

</details>

**3. Ask again, but not always.** Write a `retry` that repeats status 14 at most three times, with growing waits, inside the deadline. What does it do with 5 and with 4?

<details><summary>Answer</summary>

It passes both on at the first attempt. 5 won't change, and after 4 there's no time left. This `retry` is only for methods that may run twice.

```js
// Exercise 3: repeat what may be repeated, inside one end. Run: python3 run.py answer_3
import { form, text } from './message.mjs';
import { Status } from './step1.mjs';
import { connect, one, serve } from './step2.mjs';
import { callWithin, timed, within } from './step3.mjs';
import { near, now, sleep } from './clock.mjs';

export async function retry(attempt, context, { most = 3, first = 10, codes = [14] } = {}) {
  for (let n = 1; ; n++) {
    try { return [await attempt(), n]; }
    catch (error) {
      const wait = first * 2 ** (n - 1) * (0.8 + 0.4 * Math.random());    // the same spread as gRPC's own retry
      if (!codes.includes(error.code) || n === most || now() + wait >= context.end) throw Object.assign(error, { n });
      await sleep(wait, context.signal);
    }
  }
}
let calls = 0;
const server = await serve({
  '/a/BusyTwice': timed(async function* () { if (++calls <= 2) throw new Status(14, 'starting up'); yield form(text(1, 'photo')); }),
  '/a/NotThere': timed(async function* () { throw new Status(5, 'no such photo'); }),
  '/a/Slow': timed(async function* (message, context) { await sleep(400, context.signal); yield message; }),
});
const session = connect(server.address().port);
for (const path of ['/a/BusyTwice', '/a/NotThere', '/a/Slow']) {
  const context = within(250), start = now(), about = () => `${now() - start < 100 ? 'under 100' : near(now() - start)} ms`;
  try {
    const [, n] = await retry(() => one(callWithin(session, path, form(text(1, 'stadium')), context)), context);
    console.log(`${path.padEnd(13)} status 0 at attempt ${n}, ${about()}`);
  } catch (error) { console.log(`${path.padEnd(13)} status ${error.code} at attempt ${error.n}, ${about()}`); }
}
process.exit();
```

`answer_3.mjs` prints:

```text
$ python3 run.py answer_3
/a/BusyTwice  status 0 at attempt 3, under 100 ms
/a/NotThere   status 5 at attempt 1, under 100 ms
/a/Slow       status 4 at attempt 1, 250 ms
```

</details>

**4. The jam that no server sees.** A server allows 100 streams per connection. Send 250 calls of 60 ms at once. How long does the last one take? What changes with a deadline of 100 ms, and what with three connections?

<details><summary>Answer</summary>

They go in waves: 100, 100 and 50, done after about 60, 120 and 180 ms. The server never sees more than 100. With the deadline 150 calls end with status 4 although each needs only 60 ms, because their clock runs while they wait in the client. Three connections allow 300 at once, and now the server has to bear 250.

```js
// Exercise 4: 250 calls at once over a connection that allows 100. Run: python3 run.py answer_4
import { form, text } from './message.mjs';
import { connect, one, serve } from './step2.mjs';
import { callWithin, timed, within } from './step3.mjs';
import { near, now, sleep } from './clock.mjs';

let inside = 0, most = 0;
const server = await serve({ '/a/Slow': timed(async function* (message, context) {
  most = Math.max(most, ++inside);
  try { await sleep(60, context.signal); yield message; } finally { inside--; }
}) }, { settings: { maxConcurrentStreams: 100 } });
for (const [name, end, connections] of [['one connection, no end', Infinity, 1], ['one connection, 100 ms', 100, 1], ['three connections, 100 ms', 100, 3]]) {
  const lines = Array.from({ length: connections }, () => connect(server.address().port));
  await sleep(30); most = 0;
  const start = now(), context = within(end), result = {};
  await Promise.all(Array.from({ length: 250 }, async (_, i) => {
    let key;
    try { await one(callWithin(lines[i % connections], '/a/Slow', form(text(1, 'stadium')), context)); key = `answered after about ${Math.round((now() - start) / 60) * 60} ms`; }
    catch (error) { key = `status ${error.code}`; }
    result[key] = (result[key] ?? 0) + 1;
  }));
  console.log(`${name.padEnd(26)} at most ${most} inside the server`);
  for (const [key, n] of Object.entries(result)) console.log(`  ${String(n).padStart(3)} calls: ${key}`);
}
process.exit();
```

`answer_4.mjs` prints:

```text
$ python3 run.py answer_4
one connection, no end     at most 100 inside the server
  100 calls: answered after about 60 ms
  100 calls: answered after about 120 ms
   50 calls: answered after about 180 ms
one connection, 100 ms     at most 100 inside the server
  100 calls: answered after about 60 ms
  150 calls: status 4
three connections, 100 ms  at most 250 inside the server
  250 calls: answered after about 60 ms
```

</details>

The other programs print the tables of Level 2 and 3: `python3 run.py sizes`, `wire`, `deadline`, `balance`, `payloads`, and [sums.py](sums.py) has every sum that's worked out by hand.

# Reference
For looking things up.

<a id="rf-34"></a>
## `RF-34` Common Mistakes
<!-- Reference | At a glance | What many people believe, and what this page found -->
| People say | It's more like this | Where |
|---|---|---|
| gRPC is fast because it's binary | one small call was 26 % smaller than with JSON. The connection that stays open and many calls at once do more | [gRPC vs REST](#ou-13) |
| gRPC has a sensible time limit | it has none until you set one | [Deadlines](#ca-08) |
| HTTP 200 means that it worked | 200 comes before the work. Only `grpc-status: 0` at the end means it | [Slow Motion](#wi-14) |
| I got data without an error, so I have all of it | without a status you have the part so far | [Broken Endings](#wi-18) |
| A cancellation undoes the call | it stops work that looks at the signal, and undoes nothing | [Deadlines](#ca-08) |
| `round_robin` finds new servers | it shares among those it knows. Something has to make it look again | [Connection Age](#se-20) |
| `UNAVAILABLE` means that nothing happened | the line may have died after the work | [Status Codes](#ca-07) |
| For a large answer I raise the server's limit | the receiver refuses: raise the client's, or better, send pieces | [Message Limits](#wi-16) |
| More pings make lines safer | too many pings end the connection | [Keepalive](#se-23) |
| Browsers can call gRPC servers | they need gRPC-Web and a proxy, or JSON | [gRPC-Web](#ou-12) |

<a id="rf-35"></a>
## `RF-35` Glossary
<!-- Reference |  | The words of this page in one line each -->
| Word | Meaning |
|---|---|
| Channel | the client's side of a service: all its connections, and the choice between them |
| Flow control | the receiver says how many bytes may come. The number is the window |
| `GOAWAY` | HTTP/2 frame: no new streams on this connection |
| Handler | the function in the server that answers a call |
| HPACK | the way HTTP/2 packs headers |
| Interceptor | code around every call |
| Layer 4, layer 7 | a balancer that sees only connections, and one that sees single calls |
| Length prefix | five bytes in front of each message: one flag, four for the length |
| Metadata | headers of your own on a call |
| Pod | in Kubernetes, one running copy of a server |
| `RST_STREAM` | HTTP/2 frame that ends one stream at once: the red capsule |
| Service config | settings that a service's owner gives to its clients |
| Stub | generated code that makes a call look like a function |
| Subchannel | one connection inside a channel, with its state |
| Trailers | headers behind the body. Here stands the status |
| Trailers-only | an answer of one single header block with the status in it |
| Unary | one message there, one back |

<a id="rf-36"></a>
## `RF-36` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | gRPC, "gRPC over HTTP2", at v1.86.1 [link](https://raw.githubusercontent.com/grpc/grpc/v1.86.1/doc/PROTOCOL-HTTP2.md) | `read` |
| <a id="r2"></a>2 | gRPC documentation, "Core concepts, architecture and lifecycle" [link](https://grpc.io/docs/what-is-grpc/core-concepts/) | `read` |
| <a id="r3"></a>3 | gRPC documentation, "Performance Best Practices" [link](https://grpc.io/docs/guides/performance/) | `read` |
| <a id="r4"></a>4 | gRPC, "Status codes and their use in gRPC", at v1.86.1 [link](https://raw.githubusercontent.com/grpc/grpc/v1.86.1/doc/statuscodes.md) | `read` |
| <a id="r5"></a>5 | gRPC documentation, "Deadlines" [link](https://grpc.io/docs/guides/deadlines/) | `read` |
| <a id="r6"></a>6 | gRPC documentation, "Cancellation" [link](https://grpc.io/docs/guides/cancellation/) | `read` |
| <a id="r7"></a>7 | gRPC, "Load Balancing in gRPC", at v1.86.1 [link](https://raw.githubusercontent.com/grpc/grpc/v1.86.1/doc/load-balancing.md) | `read` |
| <a id="r8"></a>8 | gRPC documentation, "Service Config" [link](https://grpc.io/docs/guides/service-config/) | `read` |
| <a id="r9"></a>9 | grpc-proto, `service_config.proto` [link](https://raw.githubusercontent.com/grpc/grpc-proto/a0515b76877ff1298b0f430198043705a216541d/grpc/service_config/service_config.proto) | `read` |
| <a id="r10"></a>10 | gRPC documentation, "Retry" [link](https://grpc.io/docs/guides/retry/) | `read` |
| <a id="r11"></a>11 | gRPC proposal A6, "gRPC Retry Design" [link](https://raw.githubusercontent.com/grpc/proposal/c4878b17998926131ab7693007e6739708f99575/A6-client-retries.md) | `read` |
| <a id="r12"></a>12 | gRPC, "gRPC Wait for Ready Semantics", at v1.86.1 [link](https://raw.githubusercontent.com/grpc/grpc/v1.86.1/doc/wait-for-ready.md) | `read` |
| <a id="r13"></a>13 | gRPC, "gRPC Web", the protocol, at v1.86.1 [link](https://raw.githubusercontent.com/grpc/grpc/v1.86.1/doc/PROTOCOL-WEB.md) | `read` |
| <a id="r14"></a>14 | Envoy 1.40.2 documentation, "gRPC-JSON transcoder" [link](https://www.envoyproxy.io/docs/envoy/v1.40.2/configuration/http/http_filters/grpc_json_transcoder_filter) | `read` |
| <a id="r15"></a>15 | googleapis, `google/api/http.proto` [link](https://raw.githubusercontent.com/googleapis/googleapis/d4a9d154833094f4e365c3a8f194a2bf165d7480/google/api/http.proto) | `read` |
| <a id="r16"></a>16 | gRPC core, `grpc_types.h`, at v1.86.1 [link](https://raw.githubusercontent.com/grpc/grpc/v1.86.1/include/grpc/impl/grpc_types.h) | `read` |
| <a id="r17"></a>17 | gRPC for Go, `server.go`, at v1.86.0 [link](https://raw.githubusercontent.com/grpc/grpc-go/v1.86.0/server.go) | `read` |
| <a id="r18"></a>18 | gRPC for Java, `GrpcUtil.java`, at v1.86.0 [link](https://raw.githubusercontent.com/grpc/grpc-java/v1.86.0/core/src/main/java/io/grpc/internal/GrpcUtil.java) | `read` |
| <a id="r19"></a>19 | gRPC proposal A9, "Server-side Connection Management" [link](https://raw.githubusercontent.com/grpc/proposal/c4878b17998926131ab7693007e6739708f99575/A9-server-side-conn-mgt.md) | `read` |
| <a id="r20"></a>20 | gRPC, "Keepalive User Guide for gRPC Core", at v1.86.1 [link](https://raw.githubusercontent.com/grpc/grpc/v1.86.1/doc/keepalive.md) | `read` |
| <a id="r21"></a>21 | RFC 9113, HTTP/2, June 2022 [link](https://www.rfc-editor.org/rfc/rfc9113.txt) | `read` |
| <a id="r22"></a>22 | gRPC for Go, `encode_duration.go`, at v1.86.0 [link](https://raw.githubusercontent.com/grpc/grpc-go/v1.86.0/internal/grpcutil/encode_duration.go) | `read` |
| <a id="r23"></a>23 | googleapis, `google/rpc/status.proto` [link](https://raw.githubusercontent.com/googleapis/googleapis/d4a9d154833094f4e365c3a8f194a2bf165d7480/google/rpc/status.proto) | `read` |
| <a id="r24"></a>24 | googleapis, `google/rpc/error_details.proto` [link](https://raw.githubusercontent.com/googleapis/googleapis/d4a9d154833094f4e365c3a8f194a2bf165d7480/google/rpc/error_details.proto) | `read` |
| <a id="r25"></a>25 | gRPC documentation, "Error handling" [link](https://grpc.io/docs/guides/error/) | `read` |
| <a id="r26"></a>26 | gRPC, "HTTP to gRPC Status Code Mapping", at v1.86.1 [link](https://raw.githubusercontent.com/grpc/grpc/v1.86.1/doc/http-grpc-status-mapping.md) | `read` |
| <a id="r27"></a>27 | gRPC for Go, `http2_client.go`, at v1.86.0 [link](https://raw.githubusercontent.com/grpc/grpc-go/v1.86.0/internal/transport/http2_client.go) | `read` |
| <a id="r28"></a>28 | gRPC for Go, `stream.go`, at v1.86.0 [link](https://raw.githubusercontent.com/grpc/grpc-go/v1.86.0/stream.go) | `read` |
| <a id="r29"></a>29 | Thomson, Tollenaere, "Lessons learned from running a large gRPC mesh at Datadog", 22 April 2024 [link](https://www.datadoghq.com/blog/grpc-at-datadog/) | `read` |
| <a id="r30"></a>30 | gRPC for Go, `dns_resolver.go`, at v1.86.0 [link](https://raw.githubusercontent.com/grpc/grpc-go/v1.86.0/internal/resolver/dns/dns_resolver.go) | `read` |
| <a id="r31"></a>31 | gRPC for Go, "Concurrency", at v1.86.0 [link](https://github.com/grpc/grpc-go/blob/v1.86.0/Documentation/concurrency.md) | `read` |
| <a id="r32"></a>32 | gRPC documentation, "Basics tutorial", Python [link](https://grpc.io/docs/languages/python/basics/) | `read` |
| <a id="r33"></a>33 | grpc-proto, `health.proto` [link](https://raw.githubusercontent.com/grpc/grpc-proto/a0515b76877ff1298b0f430198043705a216541d/grpc/health/v1/health.proto) | `read` |
| <a id="r34"></a>34 | gRPC documentation, "Reflection" [link](https://grpc.io/docs/guides/reflection/) | `read` |
| <a id="r35"></a>35 | Morgan (Buoyant), "gRPC Load Balancing on Kubernetes without Tears", 7 November 2018 [link](https://kubernetes.io/blog/2018/11/07/grpc-load-balancing-on-kubernetes-without-tears/) | `read` |
| <a id="r36"></a>36 | Nigmatullin, Ivanov, "Courier: Dropbox migration to gRPC", 8 January 2019 [link](https://dropbox.tech/infrastructure/courier-dropbox-migration-to-grpc) | `read` |
| <a id="r37"></a>37 | Snellman, Iamartino (Google), "How it works: The novel HTTP/2 'Rapid Reset' DDoS attack", 10 October 2023 [link](https://cloud.google.com/blog/products/identity-security/how-it-works-the-novel-http2-rapid-reset-ddos-attack) | `read` |
| <a id="r38"></a>38 | Cloudflare, "HTTP/2 Rapid Reset: deconstructing the record-breaking attack", October 2023 [link](https://blog.cloudflare.com/technical-breakdown-http2-rapid-reset-ddos-attack/) | `read` |
| <a id="r39"></a>39 | GitHub advisory GHSA-m425-mq94-257g, "gRPC-Go HTTP/2 Rapid Reset vulnerability" [link](https://api.github.com/advisories/GHSA-m425-mq94-257g) | `read` |
| <a id="r40"></a>40 | gRPC for Go, release notes of 1.58.3, 10 October 2023 [link](https://api.github.com/repos/grpc/grpc-go/releases/tags/v1.58.3) | `read` |
| <a id="r41"></a>41 | gRPC for Go, `bdp_estimator.go`, at v1.86.0 [link](https://raw.githubusercontent.com/grpc/grpc-go/v1.86.0/internal/transport/bdp_estimator.go) | `read` |
| <a id="r42"></a>42 | gRPC-Web, `README.md`, at 2.1.1 [link](https://raw.githubusercontent.com/grpc/grpc-web/2.1.1/README.md) | `read` |
| <a id="r43"></a>43 | gRPC-Web, "Streaming Roadmap", at 2.1.1 [link](https://raw.githubusercontent.com/grpc/grpc-web/2.1.1/doc/streaming-roadmap.md) | `read` |
| <a id="r44"></a>44 | grpcurl, `README.md`, at v1.9.4 [link](https://raw.githubusercontent.com/fullstorydev/grpcurl/v1.9.4/README.md) | `read` |
| <a id="r45"></a>45 | AWS Security Blog, "How AWS protects customers from DDoS events", on events of August and September 2023 [link](https://aws.amazon.com/blogs/security/how-aws-protects-customers-from-ddos-events/) | `read` |
