<!-- ENG-14.37 | deep | L -->
# Backward Compatibility
`ENG-14.37` [Backend & APIs](../../README.md) › API Contracts › Contract Design · about 74 minutes

A program that many others read can't be improved like a letter to one friend. Whoever changes a line changes it for readers they have never met, and some of those readers rely on things that nobody ever promised. After this page you can say of a change which reader it breaks and how loudly, in which order to release it, and what to do about the habits of strangers.

**Needs**: nothing for Level 1. For Level 2, [REST](../../request-response-styles/rest/README.md) helps. **Leads to**: [Breaking-Change Checks](../../binary-contracts/breaking-change-checks/README.md), [API Versioning (v1, v2, ...)](../api-versioning/README.md), [Expand & Contract](../../../system-design/system-evolution/expand-contract/README.md), [Schema Registry & Evolution](../../../data-engineering/serialization-formats/schema-registry-evolution/README.md), [Semantic Versioning](../../../engineering-craft/builds-dependencies/semantic-versioning/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Six Readers of One Blackboard</a></td><td>How six people read the same three lines in six ways</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Three Small Improvements</a></td><td>How five of six guests get something wrong although every line is true</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Finn and the Yellow Dot</a></td><td>Why a rule with two cases goes wrong on the day of the third</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Promises, Habits & Odd Dots</a></td><td>What Ivo can do so that he may change his board again</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">From the Blackboard to the Program</a></td><td>Which part of the lunch is the answer, the field, the reader and the promise</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 22 minutes</td></tr>
    <!-- Compatibility Model -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Compatibility Model</h3>
    <h8>Who reads what</h8></td>
    <td nowrap><code>CM-06</code></td><td><a href="#cm-06">Six Programs, Six Habits</a></td><td>What each client holds on to, and why a crash is often the better end</td></tr>
    <tr><td nowrap><code>CM-07</code></td><td><a href="#cm-07">Backward & Forward Compatibility</a></td><td>Which of the two sides must cope with something it doesn't know</td></tr>
    <tr><td nowrap><code>CM-08</code></td><td><a href="#cm-08">Source, Wire & Meaning</a></td><td>Three layers in which a change can break, and who notices which</td></tr>
    <tr><td nowrap><code>CM-09</code></td><td><a href="#cm-09">Tolerant Reader</a></td><td>What a client should skip, and what it must never skip</td></tr>
    <tr><td nowrap><code>CM-10</code></td><td><a href="#cm-10">Requests & Answers</a></td><td>Why the same change is safe in one direction and breaks the other</td></tr>
    <!-- Change Types -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Change Types</h3>
    <h8>What changes</h8></td>
    <td nowrap><code>CT-11</code></td><td><a href="#ct-11">New Fields</a></td><td>Why the change that every contract allows still breaks somebody</td></tr>
    <tr><td nowrap><code>CT-12</code></td><td><a href="#ct-12">New Enum Values</a></td><td>How partially_paid falls into a branch that ships an unpaid order</td></tr>
    <tr><td nowrap><code>CT-13</code></td><td><a href="#ct-13">Missing, Null & Empty</a></td><td>Three ways to say nothing, and what programs make of each</td></tr>
    <tr><td nowrap><code>CT-14</code></td><td><a href="#ct-14">Types, Precision & Length</a></td><td>What happens when a number becomes a text or an id gets longer</td></tr>
    <tr><td nowrap><code>CT-15</code></td><td><a href="#ct-15">Tighter Validation & New Duties</a></td><td>How a repaired check refuses what was accepted for years</td></tr>
    <tr><td nowrap><code>CT-16</code></td><td><a href="#ct-16">Status Codes</a></td><td>Why another number at the top of the answer is a change too</td></tr>
    <!-- Promises -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Promises</h3>
    <h8>What companies write down</h8></td>
    <td nowrap><code>PM-17</code></td><td><a href="#pm-17">Published Policies</a></td><td>What four platforms count as a breaking change</td></tr>
    <tr><td nowrap><code>PM-18</code></td><td><a href="#pm-18">Rename & Deploy Order</a></td><td>Who goes first, the one who writes or the one who reads</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 28 minutes</td></tr>
    <!-- Map & Parsers -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Map & Parsers</h3>
    <h8>Who fails, computed</h8></td>
    <td nowrap><code>MP-19</code></td><td><a href="#mp-19">Map of 25 Changes</a></td><td>Which of 25 changes hurts which of six programs, and how loudly</td></tr>
    <tr><td nowrap><code>MP-20</code></td><td><a href="#mp-20">Real Parsers, Eight Orders</a></td><td>What Swift, JavaScript, Python and SQLite do with the same surprise</td></tr>
    <!-- Rollout -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Rollout</h3>
    <h8>Minutes with two versions</h8></td>
    <td nowrap><code>RD-21</code></td><td><a href="#rd-21">New Status in Slow Motion</a></td><td>How one order meets a new server and then an old one</td></tr>
    <tr><td nowrap><code>RD-22</code></td><td><a href="#rd-22">What the Rollout Costs</a></td><td>How many parcels leave unpaid, by simulation and by hand</td></tr>
    <tr><td nowrap><code>RD-23</code></td><td><a href="#rd-23">Rollback & Stored Data</a></td><td>Why the old version must be able to read what the new one wrote</td></tr>
    <!-- Habits of a Crowd -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Habits of a Crowd</h3>
    <h8>What nobody promised</h8></td>
    <td nowrap><code>HC-24</code></td><td><a href="#hc-24">Hyrum's Law</a></td><td>How a crowd turns everything visible into a contract</td></tr>
    <tr><td nowrap><code>HC-25</code></td><td><a href="#hc-25">Odd on Purpose</a></td><td>How shuffled order and invented values keep habits from forming</td></tr>
    <tr><td nowrap><code>HC-26</code></td><td><a href="#hc-26">Speed as a Promise</a></td><td>What a slower answer breaks long before any time limit</td></tr>
    <tr><td nowrap><code>HC-27</code></td><td><a href="#hc-27">Bug Compatibility</a></td><td>When a wrong result has to stay, and how it gets out in the end</td></tr>
    <tr><td nowrap><code>HC-28</code></td><td><a href="#hc-28">Who Still Reads This?</a></td><td>Why your logs show who asks, and never which line they read</td></tr>
    <tr><td nowrap><code>HC-29</code></td><td><a href="#hc-29">Price of Never Breaking</a></td><td>What an old promise costs its keeper, and what breaking it costs the others</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>It happened</h8></td>
    <td nowrap><code>RC-30</code></td><td><a href="#rc-30">Facebook's SDK, May 6, 2020</a></td><td>How an answer without a dictionary closed apps that hadn't changed</td></tr>
    <tr><td nowrap><code>RC-31</code></td><td><a href="#rc-31">GitHub's Archives, January 30, 2023</a></td><td>How a promise that nobody made was written down after it broke</td></tr>
    <tr><td nowrap><code>RC-32</code></td><td><a href="#rc-32">TLS 1.3 Dressed Up as 1.2</a></td><td>Why the newest lock of the web says a false version number</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 11 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Five small programs</h8></td>
    <td nowrap><code>BY-33</code></td><td><a href="#by-33">Six Readers</a></td><td>How six kinds of client look as code</td></tr>
    <tr><td nowrap><code>BY-34</code></td><td><a href="#by-34">Ten Changes & a Check</a></td><td>Who fails, and what a comparison of two contracts can see</td></tr>
    <tr><td nowrap><code>BY-35</code></td><td><a href="#by-35">Odd Test Shop</a></td><td>How to catch a habit before the change comes</td></tr>
    <tr><td nowrap><code>BY-36</code></td><td><a href="#by-36">Break It: Rename in One Step</a></td><td>What happens to 600 orders while six servers are replaced</td></tr>
    <tr><td nowrap><code>BY-37</code></td><td><a href="#by-37">Exercises</a></td><td>Five questions with answers that ran</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-38</code></td><td><a href="#rf-38">What People Get Wrong</a></td><td>Sentences that sound right and aren't</td></tr>
    <tr><td nowrap><code>RF-39</code></td><td><a href="#rf-39">Formulas & Glossary</a></td><td>The sums and the words of this page on one screen</td></tr>
    <tr><td nowrap><code>RF-40</code></td><td><a href="#rf-40">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A blackboard with a lunch menu, and six people who read it. No computer needed.

<a id="id-01"></a>
## `ID-01` Six Readers of One Blackboard
<!-- The Idea | A scene | How six people read the same three lines in six ways -->
Ivo cooks lunch in a small eating place. Every morning he writes three lines on a blackboard in front of the door: a soup, a main dish, a dessert. A green dot means "no meat and no fish".

![A black board on a wooden stand in front of a restaurant, with green Chinese characters and two prices, 188 and 388](./figures/menu-board.jpg)
*Figure 1: If you can't read these characters, you see what a program sees: places, colors, two numbers. You could still order by pointing at a line. This board belongs to a Hong Kong style restaurant. Photo: Peachyeung316, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:A_black_menu_board_from_Kau_Yee_Hong_Kong_style_restaurant.jpg). Scaled down.*

Ivo thinks that everybody reads his board. In truth, each of his guests has found a shortcut:

- **Mrs. Abel** doesn't read at all. She says "the second line, please", because the main dish has always been there.
- **Finn** eats no meat and no fish. He looks for a dot. No dot: not for him. Otherwise: for him.
- **The helper** from the school counts the lines and lays a plate for each.
- **Dilnoza** copies the board into a delivery app. The app has three boxes and knows one color.
- **Lorenz** wants dessert, so he orders the last line.
- **A tourist** looks for the words and the green dot that she knows, and skips the rest.

![A blackboard with lentil soup, goulash and plum cake, a green dot at the soup and at the cake. In front of it six people, each with a bubble that says how they read it](./figures/six-readers.svg)
*Figure 2: One board, six ways to read it. On Monday all six get the right lunch, so nobody knows about the shortcuts, Ivo least of all.*

<a id="id-02"></a>
## `ID-02` Three Small Improvements
<!-- The Idea |  | How five of six guests get something wrong although every line is true -->
On Thursday Ivo makes his board better. He adds a line, "We close at two". He serves trout for the first time and gives it a yellow dot, for fish. And he sorts the lines from A to Z, because that looks tidy.

![Two blackboards. Thursday's has a fourth line, a yellow dot at the baked trout, and its lines sorted. Below, a table of the six readers with what they get on Monday and on Thursday. Five of them get something wrong on Thursday](./figures/new-board.svg)
*Figure 3: Everything on the new board is true and easy to read, and five of six guests get something wrong. Checked by menu.py.*

Look at who suffers from which improvement:

- **The new line** confuses the helper, who lays a plate for "We close at two", Dilnoza, whose app has no fourth box, and Lorenz, who orders it.
- **The yellow dot** confuses Finn and Dilnoza.
- **The new order** confuses Mrs. Abel. Her second line is a soup now.

No improvement is harmless to everybody. And you can't tell from the board alone whether a change is harmless: **you have to know how it's read.**

There's a second difference. Dilnoza's app says at once that something is wrong, and she phones Ivo. That's annoying, and it's the good case. Finn gets a plate that looks fine. Nobody tells him anything.

<a id="id-03"></a>
## `ID-03` Finn and the Yellow Dot
<!-- The Idea |  | Why a rule with two cases goes wrong on the day of the third -->
Finn's rule has worked for years. It has two cases, and it doesn't say what to do with a third.

![Four pictures. On Monday Finn sees a green dot and takes the soup. On Thursday Ivo gives the trout a yellow dot. At noon Finn's rule says: no dot, not for me, else, for me. So he orders the trout, and there's a fish on his plate](./figures/yellow-dot.svg)
*Figure 4: Yellow isn't "no dot". So it falls into "else", and "else" means yes.*

Who made the mistake? Ivo told no lie, and green still means what it always meant. Finn read carelessly, but on a board with one color his rule and the right rule gave the same answer every day. Nothing could have shown him the difference before Thursday.

<a id="id-04"></a>
## `ID-04` Promises, Habits & Odd Dots
<!-- The Idea |  | What Ivo can do so that he may change his board again -->
Ivo could never change anything again. He'd be safe, and his board would be stuck with three lines forever. He finds something better, in four parts.

![Four pictures. Ivo shows a card with what stays. He shows a second card with what may change. Finn has a new rule: green is for me, unknown means I ask. Ivo draws a blue dot next to the words sunshine today](./figures/two-lists.svg)
*Figure 5: Say what stays, say what may change, and now and then show something odd, so that everybody stays used to it.*

1. **He says what he promises.** Green means no meat and no fish, and a dish keeps its name. That stays.
2. **He says what he doesn't promise**: how many lines there are, in which order, and which colors may come. A guest who sees an unknown color asks.
3. **He keeps his guests awake.** Now and then there's an odd line with a blue dot, "Sunshine today". Whoever stumbles over it does so on a quiet day, and learns to skip what they don't know.
4. **He tells first and draws later.** That's the most important part, and it has a picture of its own.

![Three pictures. On Monday Ivo tells Finn that yellow will mean fish. On Thursday the yellow dot is on the board, and Finn knows it. On Friday Ivo gives yellow up, but order slips with yellow dots are still in the kitchen, so Finn keeps his rule](./figures/tell-first.svg)
*Figure 6: First everybody learns the new sign, then it's used. And whoever stops using it goes on understanding it, as long as old slips lie around.*

The cards don't help Mrs. Abel, who never reads them. For her there's another way: before a big change Ivo asks around, and for a while he keeps the main dish in the second line, although he doesn't have to.

<a id="id-05"></a>
## `ID-05` From the Blackboard to the Program
<!-- The Idea |  | Which part of the lunch is the answer, the field, the reader and the promise -->
A web shop also writes a board: whenever another program asks "what about this order?", it answers with a few lines, such as the state of the order and the sum. The programs that read these lines were written by strangers, some of them ten years ago. Our example is Orchard, an invented company that runs the computers behind many small web shops. 12,000 programs of other people read its answers.

![Orchard writes an answer. Six programs of strangers read it: label printer, warehouse, books, partner, wall screen and phone app, each with the name of the guest who reads in the same way](./figures/from-board.svg)
*Figure 7: Each guest is a kind of program. The page follows these six from here on.*

| Word | At the blackboard | In plain words |
|---|---|---|
| **Answer** | the board | the lines that one program sends to another |
| **Field** | one line | one piece of an answer, with a name and a value |
| **Reader** (client) | a guest | a program that uses the answer, mostly written by strangers |
| **Contract** | the card "This stays" | what the writer promises |
| **Habit** | "the second line, please" | what a reader relies on without any promise |
| **Tolerant reader** | the tourist | takes what it knows and skips the rest |
| **Strict reader** | Dilnoza's app | stops at anything it doesn't know |
| **Breaking change** | the new board, for five of six | a change after which some reader fails |
| **Backward compatible**, as people usually say it | a new board that every old guest still reads correctly | old programs go on working. Level 2 splits this into two directions |

**Where the picture stops being true.** Ivo sees his guests, and he can ask them. A company sees a name and a number of calls, and what the program does with the answer stays hidden. Finn notices the fish when it lies on his plate. A program doesn't look at the plate, it goes on. And there's one board, while a big service has many computers that answer at the same time. For a few minutes of every change, some of them write the new form and some the old one.

**Where you've met it.** An app on your phone that you haven't updated for a year still works, because somebody at the other end keeps the old lines on the board. A new charger with the old plug still fits the wall of a house built decades ago. And when an app that worked yesterday closes by itself today, although you changed nothing, somebody may have changed a line that it reads. [Level 3](#rc-30) tells of an evening on which that happened to many apps at once.

**In one breath**: whether a change is harmless isn't decided by the one who makes it, but by everybody who reads the result. And readers rely on things you never promised, such as the order of the lines. So say what stays, say what may change, let readers learn new things before you write them, and look for the readers who would go wrong without a sound.

What are these shortcuts in a real program, and which changes hurt which of them?

# Level 2: How it works
Orchard's board now, as a program sees it: 4,000 answers a second, and 12,000 programs that read them.

| Word | In plain words |
|---|---|
| **Client, server** | the program that asks, and the program that answers. Orchard runs six copies of its server for orders, and any of them can answer |
| **Request** | the question that a client sends. An old client goes on sending the old questions |
| **API** | the set of questions that a server answers, and how. A menu for programs |
| **JSON** | a way to write an answer as text: `{"status":"paid","total":12990}`. `status` is a **key**, `"paid"` its **value**, `null` means "no value" |
| **Parser** | the part of a program that turns this text into values |
| **Enum** | a field with a list of allowed values, such as `open` and `paid` |
| **Status code** | a number at the top of each answer: 200 fine, 400 your request is wrong, 500 my fault |
| **Compiler** | the tool that turns the text of a program into something that runs, and refuses a text that doesn't fit together |
| **Library** | finished code of others that a program uses |
| **Bit, byte** | the smallest piece of memory, 0 or 1, and eight of them. One letter of JSON takes one byte. 32 bits hold a number up to about 2 billion |
| **Release, deploy** | a new version of a program, and putting it on the servers |
| **Rollback** | putting the version of before back on them |
| **Branch, `else`** | the place where a program chooses between two ways, and the way for "everything else" |

![The six fields of an order in a row. Below them one line per program shows which fields it uses and what it takes for granted: the fourth piece, open or not, lengths, types, the last order of a list, or only two names](./figures/holds.svg)
*Figure 8: The parts. Everything in color is something that a program holds on to. Change it, and that program notices, or doesn't notice.*

One answer goes this way:

1. A client sends a request: `GET /v1/orders/ord_7Q2M9KX4`, "show me this order".
2. A server takes the order from its store and writes it down as JSON. Here the *form* is decided: names, order, types.
3. The client checks the status code, and its parser reads the text. A strict one stops here if something is new.
4. The program picks its values and **does something**: prints a label, ships a parcel, adds a number to the books. Here the quiet mistakes happen.

## Reference shop
| Parameter | Value | Origin |
|---|---|---|
| Orchard | 12,000 client programs, 4,000 requests/s, answers since March 2016 | set |
| New orders | 2,000,000 a day = 23.1 a second | set, calc |
| The order | `ord_7Q2M9KX4`, paid, 3 items, 129.90 euros, written as 12990 cents. 261 bytes of JSON | set, calc |
| A second order | `ord_4C8R1TZ6`, still open, the older one | set |
| Servers for orders | 6, replaced one a minute during a deploy | set |
| The new value | `partially_paid`: 50.00 of 129.90 euros have come. 1 % of the orders | set |
| Answer time | 0.08 s. Five of the six clients give up after 10 s | set |
| Clients on an old form | 2,400 of 12,000: 1,500 looked after (4 weeks on average until they move), 700 some day (20 weeks), 200 without anybody | set |
| What a rename costs a client | two working days, for the 2 % that it hits | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="cm-06"></a>
## `CM-06` Six Programs, Six Habits
<!-- Compatibility Model | Who reads what | What each client holds on to, and why a crash is often the better end -->
Every client is one of the guests, or a mixture. The question is always the same: which part of the answer does it hold on to? This is the answer that all of them get:

```json
{"id":"ord_7Q2M9KX4","status":"paid","currency":"EUR","total":12990,"items":[{"sku":"MUG-01","quantity":2,"unit_price":2495},{"sku":"TEAPOT-03","quantity":1,"unit_price":6500},{"sku":"TEA-12","quantity":1,"unit_price":1500}],"created_at":"2026-03-14T09:26:53Z"}
```

| Program | Its guest | What it does | It relies on |
|---|---|---|---|
| **Label printer** | Mrs. Abel | cuts the text at each comma and takes the 4th piece, the total | the place |
| **Warehouse** | Finn | `open`: wait. Else: ship the parcel | two values and no third |
| **Books** | the helper | writes id, status, currency and total on a card with fixed widths, and cuts what's too long | the size |
| **Partner** | Dilnoza | fills a form from 2016 and refuses unknown or missing keys, other types, other values | everything that it has written down |
| **Wall screen** | Lorenz | asks for the list of orders and shows the last one as "newest" | the order of the list |
| **Phone app** | the tourist | takes `id`, `status` and `total` by name, and shows "see the shop" for an unknown status | three names and what they mean |

You can't see from outside who is who. All six send the same kind of request, and for years all six got the right result. They run on their owners' computers, where Orchard can't look. Here, the six are small programs of 3 to 12 lines, printed whole in [Build your own](#by-33).

**Loud, quiet and fine.** Dilnoza's app said "no" at once. Finn got a fish without a word. A change can end in three ways, and the third is the expensive one:

| | What happens | Who learns of it | What it costs |
|---|---|---|---|
| **fine** | the client does its job | nobody has to | nothing |
| **stops** | an error, a crash, an empty screen | the client's people, within minutes | an outage, and a phone call |
| **wrong** | it goes on with a wrong value | somebody, some day | parcels without money, books that don't add up |

That's why "it didn't crash in our test" proves little. A test has to know the right answer and compare it, as the program of [the big map](#mp-19) does.

<a id="cm-07"></a>
## `CM-07` Backward & Forward Compatibility
<!-- Compatibility Model |  | Which of the two sides must cope with something it doesn't know -->
The two words sound alike and name opposite duties. Ask who's older, the reader or the thing it reads.

![Four fields: old and new reader against old and new data. New reader with old data is backward compatibility, old reader with new data is forward compatibility](./figures/directions.svg)
*Figure 9: Backward looks back in time: the new one understands the old. Forward is harder, because an old program has to live with something that didn't exist when it was written.*

- **Backward compatible**: the *new* program understands *old* data. You write it today, and you know the old form, so you can test it.
- **Forward compatible**: the *old* program copes with *new* data. It was finished years ago. All it can have is a rule for the unknown, such as "skip it" or "ask".

A single change of an API needs both. The new server reads requests of old clients: backward. Old clients read the answers of the new server: forward. In everyday speech people call the whole thing "a backward compatible change" and mean that old clients go on working.

Which one you need follows from who can be replaced. Your own six servers are new within minutes. The programs of strangers stay old for years, and so do rows in a database and messages in a queue.

<a id="cm-08"></a>
## `CM-08` Source, Wire & Meaning
<!-- Compatibility Model |  | Three layers in which a change can break, and who notices which -->
A change can break in three layers. Each has another alarm, and the last one has none. Google's rules for its own APIs name the same three: source, wire and semantic compatibility. [[1]](#r1)

| Layer | Broken means | Example | Who notices |
|---|---|---|---|
| **Source** | the client's program can't be built any more with the new library | a function in the kit for programmers gets another name | the compiler, before anything runs |
| **Wire** | finished programs can't read each other's bytes | `"total":"12990"` instead of `12990` | the parser, at the first call |
| **Meaning** | everything is read well and understood wrongly | `total` is now without tax: 10916 instead of 12990 | nobody |

The layers are independent. A renamed function in a library breaks the source and not one byte on the wire. In [Protocol Buffers](../../../data-engineering/serialization-formats/protocol-buffers/README.md), a format in which each field has a number and only this number is sent, a renamed *field* does the same, because only its number travels: [Field Numbers & the Wire Format](../../binary-contracts/field-numbers-the-wire-format/README.md). In JSON the name itself travels, so a rename breaks the wire.

No tool finds a changed meaning, because the form is the same. The cure is a rule for people: **a name never gets a new meaning. A new meaning gets a new name.** If you need the sum without tax, add `total_without_tax`.

<a id="cm-09"></a>
## `CM-09` Tolerant Reader
<!-- Compatibility Model |  | What a client should skip, and what it must never skip -->
The tourist skips what she doesn't know. For most things that's right, and for a few it's dangerous.

```python
def tourist(text):
    o = json.loads(text)
    return int(o["total"]), {"open": "open", "paid": "paid"}.get(o["status"], "see the shop")
```

A tolerant reader takes fields by name, only the ones it needs, ignores unknown keys, and has a plan for an unknown *value*. The plan is the part that's usually missing.

![A small gray plug adapter with holes for three pins in front, two flat blades behind, and a dark metal loop at its lower edge](./figures/cheater-plug.jpg)
*Figure 10: A very tolerant reader. In North America this adapter lets a plug with three pins fit a socket with two holes. The third pin is the one that protects people. It's connected only if somebody fixes the dark loop at the bottom under the screw of the socket's cover plate, and if that screw is grounded. [[26]](#r26) Photo: PleaseStand, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0), [source](https://commons.wikimedia.org/wiki/File:Cheater_plug_edited.jpg). Scaled down.*

- **Skip**: keys you don't know, new headers, more items than yesterday, another order of the keys.
- **Don't skip**: an unknown value in a field that decides something (money, access, shipping), a missing field that you need, a number that doesn't fit.

How can a reader know that an unknown thing is important? The writer has to mark it. Certificates, the identity papers of websites, do that. They can have additional entries, called extensions, and each one says whether it's *critical*, and a program that meets a critical one it doesn't know must refuse the certificate. A non-critical one may be ignored. [[2]](#r2) In JSON there's no such mark. If old clients must not skip your new thing, don't hide it in a new key next to a `status` that still says `paid`. Give it a new address or a new version.

**Where tolerance loses.** If every reader silently repairs what a writer does wrong, the mistake stays, others build on it, and in the end each new reader has to copy the repair. The Internet Architecture Board described that decay in 2023, and advises clear errors where a specification doesn't foresee something. [[3]](#r3) So: tolerate what the contract calls open, and refuse what it forbids.

<a id="cm-10"></a>
## `CM-10` Requests & Answers
<!-- Compatibility Model |  | Why the same change is safe in one direction and breaks the other -->
Ivo may accept more kinds of money without asking anybody. He may not suddenly give more kinds of change. The same rule holds for a server.

![Two pairs of nested boxes. In a request what old clients send must lie inside what the new server accepts. In an answer what the new server sends must lie inside what old clients understand](./figures/inside.svg)
*Figure 11: The sender's box has to fit into the reader's box. In a request the old client is the sender, in an answer it's the reader.*

| Change | In a request | In an answer |
|---|---|---|
| a field becomes optional | safe: old clients still send it | **breaks** who needs it |
| a field becomes required | **breaks** who doesn't send it | safe |
| one more allowed value | safe | **breaks** who has no plan for it |
| one value less | **breaks** who sends it | safe |
| 200 characters become 100 | **breaks** who sends 150 | safe |
| 100 characters become 200 | safe | **breaks** who has room for 100 |

Every row is the same sentence: **accept more, send less**. If one field is in both, because clients read an order, edit it and send it back, neither direction is free. For that reason, Kubernetes wants the checks on such fields neither tighter nor looser: what one client may newly write, another has to read. [[5]](#r5) Then widen the reading first, everywhere, and the writing later.

<a id="ct-11"></a>
## `CT-11` New Fields
<!-- Change Types | What changes | Why the change that every contract allows still breaks somebody -->
Adding a key is the change that nearly every contract allows, and on [the map](#mp-19) a new key at the end hurts only one program of six. It still can hit:

- **the strict client.** Jackson, a library that turns JSON into objects for Java programs, gave an error for an unknown key by default in all versions 2. Somebody had to switch that off (`FAIL_ON_UNKNOWN_PROPERTIES`). Version 3.0 turned the default around. [[4]](#r4) Protocol Buffers skips unknown fields in its own binary form, and its JSON form doesn't support them. [[27]](#r27) So a strict client is often one whose authors chose nothing.
- **the client that counts places**, if the key comes before the one it wants. At the end of the object the same key does no harm:

```text
"status":"paid","currency":"EUR","total":12990               4th piece: 129.90 euros
"status":"paid","currency":"EUR","tax":2074,"total":12990    4th piece:  20.74 euros on the label
```

- **the client with little room**, such as a phone on a slow line.
- **the client that sends back what it read.** It reads the order, drops the key that it doesn't know, and writes the order without it. If the server replaces the whole order, the key is gone. A change request that names only what changes ([PATCH](../../http-methods/patch/README.md)) avoids it.

So "adding a field is safe" is true for tolerant readers, and for nobody else. Put new keys at the end, and say in the contract that new keys may come. Neither step helps a phone on a slow line, or a client that sends back what it read and drops your key.

<a id="ct-12"></a>
## `CT-12` New Enum Values
<!-- Change Types |  | How partially_paid falls into a branch that ships an unpaid order -->
This is Finn's yellow dot. The warehouse has a rule with two ways:

```python
def finn(text):
    return "wait" if json.loads(text)["status"] == "open" else "SHIP"
```

```mermaid
flowchart LR
    A["status?"] -->|"open"| B["wait"]
    A -->|"everything else"| C["ship the parcel"]
    D["paid"] -.-> A
    E["partially_paid (new)"] -.-> A
```
*Figure 12: `else` was written for one value and now takes two. 79.90 euros are missing, and the parcel is on its way.*

Turn the rule around, and the unknown lands on the safe side: ship if the status is `paid`, wait if it's `open`, and **ask a person** for anything else. [Exercise 1](#by-37) runs both rules.

The writer can do three things:

1. **Say from the first day that the list can grow**, and what to do with an unknown value. Kubernetes asks its own developers for exactly that. If the first release didn't say it, its rules call new values that can break existing clients not safe. [[5]](#r5)
2. **Keep the old answer for old clients.** An old client gets `open`, a value that it knows and that makes the warehouse do the safe thing. Whoever asked for the new version gets `partially_paid`.
3. **Give new values only to those who asked**, by [version](../api-versioning/README.md).

The second way is the most useful, and it has two traps. Here an order paid in part is told to five programs in three ways (the sixth, the wall screen, looks at no status):

```text
$ python3 map25.py cure
the new status       abel     12990
the new status       finn     SHIP
the new status       helper   ('ord_4C8R1TZ6', 'partiall', 12990)
the new status       dilnoza  stops: value partially_paid
the new status       tourist  (12990, 'see the shop')
open                 abel     12990
open                 finn     wait
open                 helper   ('ord_4C8R1TZ6', 'open', 12990)
open                 dilnoza  ('ord_4C8R1TZ6', 'open', 12990)
open                 tourist  (12990, 'open')
open, and a new key  abel     12990
open, and a new key  finn     wait
open, and a new key  helper   ('ord_4C8R1TZ6', 'open', 12990)
open, and a new key  dilnoza  stops: key payment
open, and a new key  tourist  (12990, 'open')
```

- **A new key next to `open` stops the partner.** So give `payment: "partial"` only to those who asked for it.
- **"Safe" depends on the action.** For the warehouse `open` is safe. A program that sends reminders for open orders would ask for the full 129.90 again, although 50.00 have come. Before you choose the old value, list what clients do with it.

<a id="ct-13"></a>
## `CT-13` Missing, Null & Empty
<!-- Change Types |  | Three ways to say nothing, and what programs make of each -->
There are three ways to say "nothing" in JSON, and programs treat them differently:

```json
{"currency":""}     {"currency":null}     {}
```

If the contract said "always a text", all three are news to a client. Which one hurts depends on the language, and [an experiment](#mp-20) shows a case that costs money: in JavaScript, `null + 500` is 500, without any error. An order without a total becomes an order for 5 euros.

- **A field that was always there must stay there**, even if it's empty more often now.
- **"Optional" has to be said on the first day.** Clients look at the answers they get, not at the documentation. If `currency` came with each of the first million answers, it's required in the heads of all readers.
- **From optional to always there** is safe in an answer. The way back isn't.

<a id="ct-14"></a>
## `CT-14` Types, Precision & Length
<!-- Change Types |  | What happens when a number becomes a text or an id gets longer -->
The value is right, and it doesn't fit through the door any more.

| Change | What breaks | Better |
|---|---|---|
| 12990 becomes `"12990"` | typed languages stop. JavaScript adds as text: `"12990" + 500` is `12990500` | a new field next to the old one |
| 12990 becomes 12990.0 | same number for JSON, another type for Python | decide once, integers for cents |
| a total above 2,147,483,647 cents | a field of 32 bits, as in the books | say the range in the contract |
| an integer above 9,007,199,254,740,992 | JavaScript rounds it: 53 bits [[6]](#r6) | send large ids as text from the start |
| an id grows from 12 to 20 characters | columns and cards with 12 places | say "text, up to 64 characters, don't look inside" |

The last one is a classic. Amazon lengthened the ids of its rented computers in 2016 to 17 characters after the prefix. It didn't switch at once: customers could opt in per region, user and type of resource for months. [[7]](#r7) Google's rules treat a longer maximum as an incompatible change, and point to that example. [[1]](#r1)

What makes the id worse than the text: a card with 12 places doesn't stop. It cuts. `ord_7Q2M9KX4W3N8P5HD` becomes `ord_7Q2M9KX4`, and two different orders can now have the same name in the books. Databases differ here. MySQL cuts too, with a warning, if its strict mode is off. In strict mode it refuses the row, and PostgreSQL always refuses it when a program stores such an id. [[28]](#r28)[[29]](#r29)

<a id="ct-15"></a>
## `CT-15` Tighter Validation & New Duties
<!-- Change Types |  | How a repaired check refuses what was accepted for years -->
For years Ivo took torn banknotes. The day he stops, he's within his rights, and a guest stands there without lunch.

A server that starts to check what it used to let pass breaks the clients that never knew they were wrong. Three forms of the same thing:

- **A new required parameter.** All old clients fail at once, and it's the only row on [the map](#mp-19) that hits all six. Make it optional, with a default that means "as before".
- **A default isn't always a way out.** If tax rules differ by country and `region` was never asked, no default is right. "Unknown" is an honest one, and then the server has to live with it.
- **A repaired check.** The wall screen asks for 500 orders, and for years the server quietly gave it 100. Now it answers 400. Correct, and the screen stays dark:

```text
GET /v1/orders?limit=500
until yesterday:  200  [ ... 100 orders ... ]
since today:      400  {"error":"at most 100"}
```


What helps: **measure first**. Let the new check run next to the old one for some weeks, refuse nothing, and write down whom it would refuse. Then talk to those. Or check strictly only for new things: Kubernetes, a system that runs programs on many computers, calls it *ratcheting*, after the wheel that turns in one direction only. An object that was already stored with a value that's now forbidden may be updated as long as that value stays the same. That protects what is stored, not the client that goes on creating new objects in the old way. Its rules therefore see a tighter check as the exception and not as the plan. [[5]](#r5)

**The silent relative: a changed default.** A client that never sent `limit` gets 100 orders from today on, and until yesterday it got all. Its request hasn't changed by a byte, no error appears, and it believes that it has the whole list. Google's rules call a changed default breaking. [[1]](#r1) The map below doesn't contain it. It would be red.

<a id="ct-16"></a>
## `CT-16` Status Codes
<!-- Change Types |  | Why another number at the top of the answer is a change too -->
Before a client reads the board, it looks whether the shop is open. For HTTP that's the status code, and many clients ask only `if code == 200`.

| Change | Who breaks | Why |
|---|---|---|
| 200 to 202 for a payment | who takes 2xx as "done" | 202 means "accepted, not finished": [Long-Running Operations](../long-running-operations/README.md) |
| 200 to 203 or 204 | who compares with 200 | the number is another one, and with 204 there's no text to read |
| 400 to 409 for a conflict | who reacts to exactly 400 | the new number falls into their "unknown error" |
| 200 with an error text to a real 4xx | who searches the text for "error" | their library throws before they get to read it |
| the address moves, 301 ("look over there") | who doesn't follow | the command `curl` goes there only with the option `-L` [[30]](#r30) |

HTTP has a rule for the unknown here, the third case that Finn didn't have: a client must understand the *class* of a code by its first digit, and treat an unknown 471 like 400. [[8]](#r8) A client that follows this rule survives most new codes. Of our six programs, only the phone app does.

<a id="pm-17"></a>
## `PM-17` Published Policies
<!-- Promises | What companies write down | What four platforms count as a breaking change -->
Ivo's two cards exist in real life: big companies publish what they may change without asking. Each row below is a kind of change, each column a company, and each cell says what its rules call that change. You don't have to remember the cells. The point is that careful people disagree. *Deprecated*, a word from such rules, means: it still works, but don't build anything new on it, because it will go away.

The rules were read in December 2026:

| Question | GitHub [[9]](#r9) | Google [[1]](#r1) | Kubernetes [[5]](#r5) | Stripe [[10]](#r10) |
|---|---|---|---|---|
| New field in an answer | compatible | allowed | allowed if nothing needs it | |
| New enum value in an answer | **compatible** | allowed, with caution. The field should say that values may come | **not safe** if the first release didn't announce it | compatible for enums marked **open**, never for **closed** ones |
| New required parameter | breaking | forbidden | breaking | |
| New check on an old parameter | breaking | | not permitted for what clients write. Ratcheting spares stored objects | |
| Changed default | | breaking | breaking | |
| Longer text | | treat as incompatible | | |
| How long the old one lives | at least 24 months after the next version | | the program on each machine may be three releases older than the server | |

An empty cell means that the cited page doesn't say it.

*Open* means that the list may grow, and clients have been told so. *Closed* means that it never will.

The second row is the interesting one: four careful teams, four answers to the yellow dot. And even one company answers it case by case. Stripe, which moves money for web shops, publishes a list of all its changes, a *changelog*. Each entry says whether old programs can break. These are two entries from the same version of Stripe's API, `2026-09-30.endive`:

```text
Adds rejected status for Accounts v2 capabilities                               Breaking
  | rejected | Added | V2.Core.Account.configuration.merchant.capabilities...status |
  "API versions before 2026-09-30.endive return: restricted instead of rejected"

Adds pending and expired statuses to Financial Connections account numbers      Non-breaking
  | expired  | Added | FinancialConnections.Account.account_numbers[].status |
  | pending  | Added | FinancialConnections.Account.account_numbers[].status |
```
*Shortened from the two changelog pages.* [[11]](#r11)

Both add a value to a field called `status`. Stripe gives the reason for the first one: until then a rejected account had the status `restricted`, so programs that look for `restricted` to find rejected accounts would stop finding them. **The new value takes cases away from an old one.** Old versions therefore still get `restricted`. In the second entry, the page says what the new values mean and asks readers to handle them.

**Our reading**: the question isn't "is a value added?" but "does an old value now mean less?". Orchard's `partially_paid` takes cases away from `open`. By that measure it's the first kind.

<a id="pm-18"></a>
## `PM-18` Rename & Deploy Order
<!-- Promises |  | Who goes first, the one who writes or the one who reads -->
If Ivo tells his guests about the yellow dot on Monday and uses it on Thursday, nobody is surprised. For programs that's an order of releases, and one rule covers all of it:

- **Something new will be sent**: the *reader* goes first and learns it. Then the writer sends it.
- **Something will be demanded**: the *writer* goes first and delivers it. Then the reader insists.

| Change | First | Then |
|---|---|---|
| A new value in an answer | all clients that decide by it | the server sends it |
| A field disappears from an answer | the clients stop needing it | the server leaves it out |
| A new optional parameter | the server understands it | clients send it |
| A parameter becomes required | the clients send it | the server insists |

With your own programs you can keep this order. With strangers you can't: the clients never all go first. That's why, for them, the old form stays, or they choose the new one themselves.

**A rename** is both rules at once. The server first sends `total` and `amount`, then all readers move to `amount`, then `total` goes away. This way in steps is called *expand and contract*. Its steps, its waiting times and what to do with the rows of last year have a page of their own: [Expand & Contract](../../../system-design/system-evolution/expand-contract/README.md).

So far each habit was a fault of a reader. But with 12,000 readers, is there anything left that you may still change? And what happens in those minutes in which old and new servers run side by side?

# Level 3: Under the hood
From here on, programs decide. The map, the rollout and the experiments below are printed by programs in this page's folder, and you can run each of them.

| Used here | Version | For |
|---|---|---|
| Computer | Apple M1 Max, macOS | all runs. None of them measures time |
| Swift, Node, Python, SQLite | 6.3.3, 26.14, 3 and its built-in SQLite | [real parsers](#mp-20) |
| Git, OpenSSL | 2.50.1, 3.6 | [GitHub's archives](#rc-31), [TLS](#rc-32) |
| Rollout | 6 servers, one a minute from minute 1 to 6, rollback after 10 minutes, a second look at each order after 10 s | [slow motion](#rd-21), all **set** |

<a id="mp-19"></a>
## `MP-19` Map of 25 Changes
<!-- Map & Parsers | Who fails, computed | Which of 25 changes hurts which of six programs, and how loudly -->
Three improvements hurt five guests. What about 25? [map25.py](./map25.py) makes each change to two orders, one open and one paid, lets all six programs do their job, and compares each result with the right one, which is computed without the programs.

![A map with 25 changes as rows and six programs as columns. The partner's program stops at most of them. Red fields, wrong and silent, stand mostly at new values and new meanings. No row is empty](./figures/map25.svg)
*Figure 13: No row is empty: each of the 25 changes hurts somebody. Red means that the program went on with a wrong result. Computed by map25.py.*

```text
$ python3 map25.py
...
25 clients must name themselves     stops    fine    fine    fine    fine    fine
stops                                   8       4      10      15       5       4
WRONG                                   2       3       4       2       1       2
fine                                   15      18      11       8      19      19
changes that hurt nobody: 0 of 25
of 150 cells: 46 stop, 14 are wrong and silent
```

Rows 18 and 21 to 25 aren't about the text of the answer, so they need to know what each program does around it:

| Program | Success is | Follows a 301 | Gives up after | Says its name | Asks for |
|---|---|---|---|---|---|
| Label printer | whatever comes | no | never | no | one order |
| Warehouse, books, partner | 200 | yes | 10 s | yes | one order |
| Wall screen | 200 | yes | 10 s | yes | a list of up to 500 |
| Phone app | any code from 200 to 299 | yes | 10 s | yes | one order |

Three more assumptions decide single cells:

- **The books cut what's too long** (rows 4 and 11). With a PostgreSQL column of the same width both would be loud: "value too long". [[29]](#r29)
- **The partner compares types as Python does**, so 12990.0 isn't an integer (row 9). A check with JSON Schema, the common language for describing JSON, accepts it, because the part after the point is zero. [[31]](#r31) Swift accepts it as well.
- **The partner wants a Z at the end of a date** (row 13). A reader that parses the date takes both forms.

Now read the map by columns first:

- **The partner** (strict) fails most often: 17 of 25. But 15 times it stops and says so. Only the two new meanings get past it.
- **The wall screen and the phone app** both survive 19 of 25, and for different reasons. The phone app is careful. The wall screen looks at very little, so there's little that can break it. What does break it is the one thing it lives from.
- **The warehouse** has the worst mixture: it survives 18 changes, and of the 7 others 3 are silent. Those three ship parcels.

Now by rows:

- **Rows 19 and 20, the new meanings, have four red fields each and no yellow one.** Not one program stops. The careful one is as wrong as the careless ones, because the bytes are perfect.
- **Row 7, the rename, spares the label printer.** It counts commas and never knew the name. A careless reader can survive a change that breaks careful ones.
- **Rows 15 to 18 aren't in any contract.** Every JSON library treats sorted keys and line breaks as the same object, and the label printer still stops.

**What the map isn't.** Six invented programs aren't a sample of the real 12,000, so "17 of 25" is no statistic about strict clients. The map shows *which kind* of reader meets which kind of change. And a program with 32 bits for the total would in Java fail at row 10, where our partner, written in Python, has no limit.

<a id="mp-20"></a>
## `MP-20` Real Parsers, Eight Orders
<!-- Map & Parsers |  | What Swift, JavaScript, Python and SQLite do with the same surprise -->
Our six programs are toys. So here are four real parsers with the same small job: read an order, add 500 cents for the parcel. [real.py](./real.py) gives each of them the same eight lines and prints the sum, the status and the length of the id.

```text
$ python3 real.py
                         Swift 6.3                Node 26                        Python 3                     SQLite
an unknown key           13490 paid 12            13490 paid 12                  13490 paid 12                13490 paid 12
status partially_paid    error: data corrupted    13490 partially_paid 12        error: ValueError            13490 partially_paid 12
total is missing         error: key not found     NaN paid 12                    error: KeyError              None paid 12
total is null            error: value not found   500 paid 12                    error: TypeError             None paid 12
total "12990"            error: type mismatch     12990500 paid 12               error: TypeError             13490 paid 12
total 12990.0            13490 paid 12            13490 paid 12                  13490.0 paid 12              13490 paid 12
total 9007199254740993   9007199254741493 paid 12 9007199254741492 paid 12       9007199254741493 paid 12     9007199254741493 paid 12
id of 20 characters      13490 paid 20            13490 paid 20                  13490 paid 20                13490 paid 20
```

- **Swift** refuses whatever its type doesn't allow. The new status is an error of the *whole order*, not of one field: `error: data corrupted`, and the id and the total are lost with it. In a list, one such order takes the whole list with it. An app that should survive needs an `unknown` case, written by hand.
- **JavaScript** never refuses. Look at the middle: a missing total becomes `NaN`, which at least looks odd. `null` becomes 500, a parcel that costs 5 euros in all. And the text `"12990"` becomes `12990500`, which is 129,905 euros.
- **Python** reads everything, and stops where it calculates or where a list of allowed values is asked. For the text that's an error. 12990.0 goes through and stays a number with a point.
- **SQLite** has a column `VARCHAR(12)`, takes an id of 20 characters and keeps all 20. It doesn't enforce the length. PostgreSQL does, with an error, and MySQL cuts or refuses, depending on its mode. [[28]](#r28)[[29]](#r29) And SQLite turned the text into a number without a word.
- **The large number**: only JavaScript is wrong, by one: ...492 instead of ...493. The JSON standard warns of it: beyond 2⁵³ programs don't agree on integers. [[6]](#r6)

Only the first and the last line give four equal results. The same change is a crash, a wrong price or nothing at all, depending on the language and on what the programmer declared: Swift and Python refuse the new status because our two programs list the allowed values. With a plain text field both would pass it on, as the other two do.

<a id="rd-21"></a>
## `RD-21` New Status in Slow Motion
<!-- Rollout | Minutes with two versions | How one order meets a new server and then an old one -->
Finn's Thursday, with programs and seconds. This time Finn isn't a stranger: Orchard's own servers decide when a parcel goes out, and last year's release does it with the same rule of two cases. The developers have written a release that knows `partially_paid`, and it goes to six servers, one a minute. Between the first and the last there are five minutes in which both versions work side by side on the same orders.

![An animation in nine steps with server 1, the stored order, server 5 and the parcel. The new server stores partially paid, the old one reads it and ships. After the rollback more old servers read such orders](./figures/rollout.svg)
*Figure 14: Server 1 plays Ivo with his yellow dot, server 5 plays Finn. Neither has a bug that a test of one version would find.*

| Step | Time | What happens | On Thursday |
|---:|---|---|---|
| 1 | 2:00 | Servers 1 and 2 have the new release, servers 3 to 6 the old one | |
| 2 | 2:20 | A customer pays 50.00 of 129.90 euros at server 1 | |
| 3 | 2:20 | Server 1 stores `partially_paid` | Ivo draws a yellow dot |
| 4 | 2:30 | Server 5 looks after the order | Finn comes at noon |
| 5 | 2:30 | It isn't `open`, so the old program takes `else` | "A dot: for me" |
| 6 | 2:30 | The parcel leaves. 79.90 euros are missing | there's a fish on the plate |
| 7 | 10:00 | Somebody notices, and the new release is taken back | |
| 8 | 10:00 | The stored orders stay, about 77 more like this one | the yellow dots are still on the board |
| 9 | 10:01 | Now six old servers read them, and ship them | six Finns |

The rules, side by side. `reads` and `writes` are the two releases of [the cure](#rd-23): they ship only what is `paid`, and leave a value they don't know to a person.

```text
$ python3 rollout.py row
open           base: wait   reads: wait   writes: wait
paid           base: SHIP   reads: SHIP   writes: SHIP
partially_paid base: SHIP   reads: wait   writes: wait
refunded       base: SHIP   reads: ask   writes: ask
```

<a id="rd-22"></a>
## `RD-22` What the Rollout Costs
<!-- Rollout |  | How many parcels leave unpaid, by simulation and by hand -->
One order is a story. A day at Orchard has 2,000,000. [rollout.py](./rollout.py) plays the deploy 300 times:

```text
$ python3 rollout.py wrong
base -> writes, back to base after 10 minutes (mean of 300 runs)
  orders stored as partially_paid       91.0
  shipped unpaid during the rollout     12.7
  shipped unpaid after the rollback     78.3
by hand: 90.3 stored, 13.5 during, 76.8 after
```

By hand it's three lines. 1 % of the orders are paid in part:

```
2,000,000 a day / 1,440 minutes x 1 %            = 13.9 a minute
during minute k: k of 6 servers write, 6 - k of 6 read the old way
(1x5 + 2x4 + 3x3 + 4x2 + 5x1) / 36 = 35/36 of a minute x 13.9  = 13.5 parcels
stored until minute 10: (1+2+3+4+5)/6 + 4 = 6.5 minutes x 13.9 = 90.3 orders
```

The simulation gives a little less during the rollout, because it reads each order 10 seconds after it was written, and in that time the next server may already be new.

- **The most dangerous moment is the middle**: three new and three old servers, 9 of 36. That's also the moment at which people like to stop a deploy and "watch it for an hour". An hour in the middle costs 60 × 13.89 × 9/36 = 208 parcels.
- **A slower deploy costs more**, in proportion. A canary, one new server of six for a day, does it for 1,440 minutes: 1,440 × 13.889 × 5/36 = 2,778. A canary finds crashes. This mistake it makes longer, unless somebody watches the number of unpaid parcels.
- **The rollback costs most**: 77 against 13.

<a id="rd-23"></a>
## `RD-23` Rollback & Stored Data
<!-- Rollout |  | Why the old version must be able to read what the new one wrote -->
Ivo can wipe the board. He can't take back what's already on the plates. A rollback puts the old *program* back, and what the new one wrote stays: rows, messages in queues, files, caches.

So a deploy that writes something new needs two releases:

```text
$ python3 rollout.py right
base -> reads, back to base after 10 minutes (mean of 300 runs)
  orders stored as partially_paid        0.0
  shipped unpaid during the rollout      0.0
  shipped unpaid after the rollback      0.0
reads -> writes, back to reads after 10 minutes (mean of 300 runs)
  orders stored as partially_paid       91.0
  shipped unpaid during the rollout      0.0
  shipped unpaid after the rollback      0.0
```

The 0.0 counts Orchard's own servers. The warehouses of strangers still ship each such order that they read. For them there's [the second way](#ct-12): old clients go on getting `open`.

1. **Release "reads"** knows `partially_paid` and never writes it. It goes to all servers. Nothing visible happens, and that's its whole purpose.
2. **Release "writes"** begins to write it. Today that's often a switch and not a deploy: [Feature Flags](../../../devops-platform/release-strategies/feature-flags/README.md).

If release 2 is bad, you go back to release 1, and it can read everything. The price: **you may go back one step and not two.** Whoever goes back to last year's release after a month finds a store full of yellow dots. Note the oldest version you can still go back to, and refuse to start an older one.

- **Data lives longer than programs.** A row from 2016 will be read by a program of 2030. So the reading side keeps every old form, or somebody rewrites all rows. For messages that can't be rewritten, a registry can check each new form against the old ones: [Schema Registry & Evolution](../../../data-engineering/serialization-formats/schema-registry-evolution/README.md).
- **Kubernetes makes it a condition** for its interface: it must be possible to roll back to a server without the change, and objects that don't use the change mustn't notice. [[5]](#r5)

<a id="hc-24"></a>
## `HC-24` Hyrum's Law
<!-- Habits of a Crowd | What nobody promised | How a crowd turns everything visible into a contract -->
One guest who counts lines is a curiosity. With 12,000 guests, there's one for everything.

Hyrum Wright, an engineer at Google who changed code that thousands of others used, wrote it down: "With a sufficient number of users of an API, it does not matter what you promise in the contract: all observable behaviors of your system will be depended on by somebody." [[12]](#r12)

"Sufficient" can be computed. If one client in 10,000 has a certain habit, and clients pick up habits independently of each other, the chance that at least one of *n* has it is 1 − (1 − 1/10,000)ⁿ:

![Three curves that rise from 0 to 100 percent as the number of clients grows. For a habit of one client in 10,000 the chance is 70 percent at Orchard's 12,000 clients](./figures/habits.svg)
*Figure 15: With ten clients you may hope that nobody relies on it. With 12,000, even a habit of one in 10,000 has probably found its client. The axis below grows tenfold per step. Computed by crowd.py.*

```text
$ python3 crowd.py habits
clients   one client in 100   in 1,000   in 10,000 has the habit
      1               1.0 %      0.1 %       0.0 %
     10               9.6 %      1.0 %       0.1 %
    100              63.4 %      9.5 %       1.0 %
  1,000             100.0 %     63.2 %       9.5 %
 12,000             100.0 %    100.0 %      69.9 %
expected among 12,000: 120, 12, 1.2
```

By hand for the last cell: 0.9999 to the power of 12,000 is e^(−1.2) = 0.301, so 69.9 % remain. And this is for *one* habit. An answer has dozens of things to get used to: order, length, speed, spelling, the wording of an error.

What you can take from it:

- **It isn't a law of nature, and it isn't a reason to change nothing.** It says how to plan: a change of something visible has a victim until the opposite is shown.
- **Show less.** What an answer doesn't contain, nobody can get used to. An internal number, a debug field, the name of the server: each is a promise in waiting.
- **Clients copy from each other.** Then habits aren't independent, and one popular library carries one habit into thousands of programs. The chance that *somebody* has a rare habit is smaller than computed, and the damage when it happens is much larger. [The evening of May 6, 2020](#rc-30) was of that kind.

Operating systems have lived with this for longer: [Stable User-Space Interfaces](../../../operating-systems-virtualization/kernel-development/stable-user-space-interfaces/README.md).

<a id="hc-25"></a>
## `HC-25` Odd on Purpose
<!-- Habits of a Crowd |  | How shuffled order and invented values keep habits from forming -->
Ivo's blue dot. If something isn't promised, let it vary, so that whoever relies on it fails early, in a test, and not in three years.

| Where | What varies | How |
|---|---|---|
| **Go**, loops over a map | the order | each loop starts at a random place. The language says the order isn't specified, and the code makes sure that nobody forgets it [[13]](#r13) |
| **Go's Protocol Buffers**, written as JSON | an extra space after a comma | decided by a hash of the program file: always the same within one program, different after the next build [[14]](#r14) |
| **TLS**, the lock of the web | invented versions and extensions such as `0x0A0A`, `0x1A1A` | the client offers them at random, and a correct server ignores them. The method is called GREASE [[15]](#r15) |

The second row shows the hard part: *how often* should it vary? The more often, the harder it is to find the cause of a failure that comes and goes. And a client that simply tries again hides it. If half of the answers are odd, a client with three tries fails in 0.5³ = 12.5 % of its calls. If 5 % are odd, in 0.0125 %, and nobody looks into that. RFC 8701 says it openly: an oddness that stays the same for a while, such as one release, is more likely to be noticed than one that changes with each connection. [[15]](#r15)

**Where it loses:**

- **Caches and fingerprints.** If the bytes of an answer change each time, a cache can't say "nothing new", and a signature over the text doesn't fit. So shuffle in the test shop, or once per client and day.
- **After the fact.** If 12,000 clients already rely on the sorted list, shuffling it is the breaking change that you wanted to avoid.
- **Real money.** An invented status belongs on an order in the test shop, never on a real one.

[Step 4](#by-35) builds it.

<a id="hc-26"></a>
## `HC-26` Speed as a Promise
<!-- Habits of a Crowd |  | What a slower answer breaks long before any time limit -->
Nobody promised Ivo's guests that lunch comes in five minutes. But the helper's class has a bus at one.

Row 18 of the map is a change without any changed byte: 12 seconds instead of 0.08. It hits all five clients that give up after 10 seconds. The more interesting number is far below that limit. A partner fetches 100,000 orders each night, one after the other:

```
100,000 x 0.08 s =  8,000 s =  2 h 13 min
100,000 x 0.30 s = 30,000 s =  8 h 20 min
```

At 0.3 seconds no request fails, no alarm rings, and the job that starts at midnight isn't done at 8 in the morning. The load on the server's side moves as well: 4,000 requests a second × 0.08 s = 320 at work at the same time, and with 0.3 s it's 1,200.

- **Much faster can hurt too.** A client that sent its next request when the answer came was slowed down by you. Halve your time, and it sends twice as many.
- **What helps**: publish what you aim for ("99 of 100 answers under 0.3 s"), and compare before each release with the numbers of the last one, per address and not as an average over all.

<a id="hc-27"></a>
## `HC-27` Bug Compatibility
<!-- Habits of a Crowd |  | When a wrong result has to stay, and how it gets out in the end -->
Orchard computes the tax inside 129.90 euros, at 19 %. In 2016 somebody rounded per piece:

```
per piece:  2 x 3.98  +  10.38  +  2.39 = 20.73
on the sum: 129.90 x 19/119             = 20.74
```

One of them is wrong by a cent, and thousands of books have been closed with it. If Orchard repairs it for all orders, old ones included, the partner's books and Orchard's answer differ by a cent in each such order. The repair is a breaking change.

What works:

1. **The old result stays for old orders.** What was once said about an order is history.
2. **The new rule gets a day**, for orders after it, or a new name such as `tax_total`, next to `tax`.
3. **The bug gets a place in the documentation**, with its reason. Otherwise somebody "cleans it up" in three years.

Protocol people call this "bug-for-bug compatible", and warn that it grows: each new program has to repeat the old mistakes. [[3]](#r3) How long does it stay? As long as somebody lives from it. TLS 1.3 will carry [a false version number](#rc-32) for as long as it exists.

A mistake that gives away money or secrets is the exception. It's repaired at once, and the ones who suffer get a phone call instead of a waiting time. Languages have found another way, where each source file names the year of its rules: [Backward Compatibility & Editions](../../../languages-compilers/language-evolution/backward-compatibility-editions/README.md).

<a id="hc-28"></a>
## `HC-28` Who Still Reads This?
<!-- Habits of a Crowd |  | Why your logs show who asks, and never which line they read -->
Ivo sees who stands in front of his board. He doesn't see which line they look at.

That's the difference between the two directions again. A *parameter* that a client sends stands in your log. A *field* that you send leaves no trace: you know that the label printer asked for the order, and never whether it used `currency`. There are four ways to find out more:

| Way | What it shows | What it misses |
|---|---|---|
| **Ask for a list of fields**: `?fields=id,total` | exactly what each client wants | clients from before you had it |
| **Count per version** | who is still on the version with the old field | whether they use the field |
| **Ask the owners** | the truth, now and then | those who don't answer |
| **Leave it out for an hour**, announced | who complains | who is wrong without a sound, and who comes once a month |

The last one is a *brownout*, and what it finds and doesn't find is computed in [Expand & Contract](../../../system-design/system-evolution/expand-contract/README.md).

And then you count, week after week. The curve always has the same shape. In this simulation 2,400 clients use an old form: 1,500 are looked after and need 4 weeks on average, 700 get to it some day, in 20 weeks on average, and behind 200 there's nobody any more. All of these are **set**.

![A curve that falls fast in the first weeks and then gets flat above 200 clients](./figures/weeks.svg)
*Figure 16: After four weeks nearly half have moved, after half a year 381 are left. The end of the curve isn't zero. Simulated by crowd.py.*

```text
$ python3 crowd.py weeks
week   simulated   by formula
   0       2,400        2,400
   4       1,319        1,325
   8         861          872
  13         606          624
  26         381          393
```

At week 26 by hand: 1,500 × e^(−6.5) = 2, 700 × e^(−1.3) = 191, and the 200: 393. Another half year brings it to 252. **Waiting doesn't reach the last ones.** Before the announcement, decide what happens then: keep the old form for good, or switch it off and name the people who'll be hurt.

<a id="hc-29"></a>
## `HC-29` Price of Never Breaking
<!-- Habits of a Crowd |  | What an old promise costs its keeper, and what breaking it costs the others -->
Keeping the old line costs Ivo a bit of chalk every morning. Taking it away costs each guest something, once.

Suppose a rename hits 2 % of Orchard's 12,000 clients, and each needs two days to change, test and release its program (both **set**):

```
12,000 x 2 % x 2 days = 480 working days, more than two years of one person
```

They're paid by others, and that's why the sum so rarely appears in the plan. On the other side stands one line of code that writes `total` a second time, and it stands there forever.

The forever is the real price. Stripe is the best-known example of a company that pays it. In August 2017 it wrote that it had kept every version of its API working since 2011, with almost a hundred incompatible changes in the six years before. [[10]](#r10) Its way keeps the cost of each change small:

- The server's core knows only the newest form.
- Each incompatible change is a small module that turns a new answer into the one before it.
- An account is tied to the version of its first request. For an old account, the answer walks back through all modules, newest first, until its own version is reached.

Since `2024-09-30.acacia` Stripe has published a version every month without breaking changes, and twice a year a major one that may contain them. `endive` is the name of such a major one. [[10]](#r10)

One of their published examples turns `request`, an object since 2017-05-25, back into the plain text that older programs expect. How to build this is the subject of [API Versioning (v1, v2, ...)](../api-versioning/README.md).

**When breaking is right**: a hole in the security, a form that makes people lose money, or an old form that nobody pays for and that stops everything else. Then with a date, a name for each client that's hurt, and somebody who picks up the phone.

<a id="rc-30"></a>
## `RC-30` Facebook's SDK, May 6, 2020
<!-- Real Cases | It happened | How an answer without a dictionary closed apps that hadn't changed -->
**What people saw.** On a Wednesday afternoon in California, iPhone apps began to close right after they were opened. The Register names Spotify, TikTok, Pinterest, Tinder and others. [[16]](#r16) Their users had changed nothing, and the first report already suspected Facebook's server. What the apps had in common was a library: Facebook's SDK, which many apps contain for its login or its statistics.

A developer opened issue 1373 in the library's public repository at 22:22 UTC, which was 15:22 in California. Its title begins with "Suddenly". [[17]](#r17)

| Time (UTC) | What was written there |
|---|---|
| 22:22 | crashes since 14:44 local time. The Register writes "around 1330", so the beginning isn't certain |
| 22:43 | one app: 40 % of new starts crash |
| 22:55 | the same app: 47 % |
| about 22:58, our estimate | second-hand: another participant quotes a reply "From Facebook": "We have turned off this feature. This should be resolved within a short period of time." |
| 23:00 | an outside developer posts what "appears" to be the cause |
| 23:42 to 23:47 | several apps work again |
| May 7, 16:17 | the issue is closed with a statement |

**What happened inside, according to other developers.** This explanation comes from app developers in issue 1373 and fits the code of the library. Facebook itself never named a cause in the statements cited here. When an app starts, the SDK asks Facebook's server for its settings. One of them is a text that contains JSON. That evening one developer saw this in it: [[17]](#r17)

```text
"restrictive_data_filter_params" = "{\"is_health_app\":false}";
```

```mermaid
sequenceDiagram
    autonumber
    participant P as Person
    participant A as App with SDK
    participant F as Facebook's server
    P->>A: opens the app
    A->>F: settings, please
    F-->>A: is_health_app: false
    Note over A: expects a dictionary<br/>and gets yes or no
    A--xP: the app closes
    P->>A: opens it again
```
*Figure 17: The app asks at every start, so opening it again leads to the same place. Drawn from what developers wrote in issue 1373.*

The code of the library at version 5.11.0 goes through all names and looks into each value as if it were a dictionary: [[18]](#r18)

```objc
for (NSString *eventName in restrictiveParams.allKeys) {
  if (restrictiveParams[eventName][@"is_deprecated_event"]) {
```

For the name `is_health_app` the value is `false`. Asking `false` for an entry is a question that this object doesn't know, and in Objective-C that ends the program: `-[__NSCFBoolean objectForKeyedSubscript:]: unrecognized selector`. The Register reports that taking the library's setup out of an app didn't help, because it started by itself when the app was loaded. [[16]](#r16)

**What its authors wrote.** The statement on May 7: "A new release of Facebook included a change that triggered crashes for some users in some apps using the Facebook iOS SDK." [[17]](#r17) Why the setting got this form and how it was tested isn't public. The Register asked and got no answer to that. [[16]](#r16)

**What was changed.** First something on the server, if the quoted reply is right: no app had to be updated. Then the library: version 7.0.1 of June 8 "fixes the ability to parse bad server configuration data" and brought a test that feeds it random answers. (That note was completed later, because it already names the crash of July.) [[19]](#r19) On July 10 apps crashed again in the same part of the library. [[20]](#r20) Facebook called it a server-side code change and "the second similar incident this year". [[21]](#r21) Version 8.0.0 in September lists tests of *all versions in the market*, run when the server changes. [[19]](#r19)

**Our reading.** The repair of June couldn't reach the apps that already lay on people's phones with the old library inside. The only thing that protects a reader you can't change is a test on the writer's side, with the old readers in it. That's what 8.0.0 describes.

In the scene: Ivo wrote "We close at two" on the board, and the helper tried to serve it. In every school at once.

<a id="rc-31"></a>
## `RC-31` GitHub's Archives, January 30, 2023
<!-- Real Cases |  | How a promise that nobody made was written down after it broke -->
**What people saw.** Builds of software stopped because a downloaded archive "wasn't the right one". The files inside were identical.

**What happened inside.** GitHub offers each version of a project as an archive, made when somebody asks for it. Many systems that build software download it once, compute a fingerprint of the file (a *hash*), and write it down. Later each download has to have the same fingerprint, or the client refuses, because it could have been tampered with. [[22]](#r22)

On January 30 GitHub put Git 2.38 on the servers that make these archives. This version no longer compressed with the separate program `gzip` but with its own copy of it. The same files, a few other bytes.

![The same files and the same tar go two ways. The external gzip gives hash A, which is written down in many repositories. Git's own gzip gives hash B, which nobody knows. The build compares both](./figures/archives.svg)
*Figure 18: Compressing has many right results. The hash accepts one of them.*

You can see the effect at home. [archive.py](./archive.py) packs one small repository twice, here with two levels of `gzip`:

```text
$ python3 archive.py
gzip, level 6 (its default)    82,375 bytes   file ae9685eaa02eaf6f   unpacked 5cb241be1886d314
gzip, level 9                  81,230 bytes   file f9da4946fc247728   unpacked 5cb241be1886d314
```

The last column is equal, the one before it isn't.

**Promised or not?** GitHub wrote that it had long believed it shouldn't guarantee these bytes, and that it hadn't always been clear about this. It had known about the new default and hadn't expected how many it would hit. [[22]](#r22) That's Hyrum's law with a company's signature.

**What was changed.** GitHub took it back. Its notice, dated January 30, begins with "We are reverting this change for now." [[23]](#r23) After how many hours, neither text says. On February 21, three weeks later, the habit became a contract: the bytes stay the same for at least a year, and before a later change there will be six months' notice, unless a critical security hole forces a shorter one. For those who want certainty, GitHub points to files that a project uploads itself, or to the id of a commit instead of a hash of the archive. [[22]](#r22)

In the scene: somebody had measured the chalk line. Ivo bought new chalk, went back to the old one, and three weeks later he wrote on his card: "This chalk, for a year."

<a id="rc-32"></a>
## `RC-32` TLS 1.3 Dressed Up as 1.2
<!-- Real Cases |  | Why the newest lock of the web says a false version number -->
**What people saw.** In 2017 the new version of TLS, the lock behind every `https`, was nearly ready. Cloudflare had switched it on in its servers, and more than a year later no big browser had it on by default. [[24]](#r24) In tests, too many connections failed.

**What happened inside, first part.** A TLS client begins with the highest version it speaks. A server that doesn't know it should answer with a lower one. The rule stood in the standard, and for years nobody had needed it. When clients began to say 1.3 (written as 3.4), over 3 % of the servers in many measurements simply hung up. [[24]](#r24) Finn's rule again: a value that had never come.

The way out: the old field says 1.2 forever, and the truth stands in a new extension, which old servers skip.

**Second part.** It still failed. This time it was devices *between* client and server, in companies and mobile networks, that look into the traffic. They knew what a TLS conversation had always looked like, and stumbled when some old, meaningless parts were missing. [[24]](#r24)

![Failure rates as bars. With draft 18 of TLS 1.3 7.7 percent failed in Chrome and 3.9 in Firefox, against 1.7 and 2.2 with TLS 1.2. Dressed up as TLS 1.2 the rates are 1.2 and 1.63, about as high as with TLS 1.2](./figures/tls.svg)
*Figure 19: Dressed up as TLS 1.2, the new version fails about as often as the old one. Source: 100 minus the success rates in Cloudflare's post of December 2017 [[24]](#r24). The two experiments had different users and servers, so compare only neighbors.*

**What was changed.** The new version now puts on the old one's clothes: an old session id that nobody needs, an empty message from earlier days, and a wrong version number. The idea of these clothes came from Kyle Nekritz of Facebook. [[24]](#r24) All of it stands in the standard, RFC 8446 of August 2018. [[25]](#r25) Here is the beginning of a real TLS 1.3 connection, made by OpenSSL on this computer without any network:

```text
$ python3 hello.py
byte    0  16                      record: handshake
byte    1  03 01                   version of the record: 3.1, TLS 1.0
byte    3  05 ef                   length of the record: 1519
byte    5  01                      message: client hello
byte    9  03 03                   legacy_version: 3.3, TLS 1.2
byte   43  20                      length of the old session id: 32
byte  247  00 2b                   extension 43: supported_versions
byte  249  00 05                   its length: 5
byte  251  04                      4 bytes of versions
byte  252  03 04                   3.4, TLS 1.3
byte  254  03 03                   3.3, TLS 1.2
```

Bytes 9 and 10 say 1.2. That's a lie that the standard demands. The truth stands at byte 252, in a place where old programs don't look. The 32 bytes of session id are the costume. A client that uses GREASE, the method below, may put an invented version such as `0a 0a` into the same list. [[15]](#r15) This one shows none: it offers 1.3 and 1.2.

**Against the next time** there's GREASE, by David Benjamin of Google, who had also proposed to move the version into an extension: clients keep offering invented values, so that servers stay used to the unknown. It became RFC 8701 in January 2020. [[15]](#r15) Cloudflare's post adds its limit: it's meant for the servers, not for the devices in between. [[24]](#r24)

In the scene: the new cook wears the old cook's hat, because the guests only order from the hat. And from now on he wears a different feather on it every day.

# Build your own
Six readers, ten changes, a check, an odd test shop, and a rename that goes wrong. Python 3.9 or later, nothing to install. Save each program under the name that stands in its first line (`step1.py`, `step2.py` and so on), all in one folder, because each step imports the ones before it. Then open a terminal in that folder.

<a id="by-33"></a>
## `BY-33` Six Readers
<!-- Build Your Own | Five small programs | How six kinds of client look as code -->
Each guest is one function. `text` is what came over the line, and the result is what the program does with it.

```python
# Step 1: six programs of strangers read the same order. Each has one job. Run: python3 step1.py
import json, struct
ITEMS = [{"sku": "MUG-01", "quantity": 2, "unit_price": 2495}, {"sku": "TEAPOT-03", "quantity": 1, "unit_price": 6500},
         {"sku": "TEA-12", "quantity": 1, "unit_price": 1500}]
SHOP = [dict(id=i, status=s, currency="EUR", total=12990, items=ITEMS, created_at=t) for i, s, t in
        [("ord_4C8R1TZ6", "open", "2026-03-14T09:20:11Z"), ("ord_7Q2M9KX4", "paid", "2026-03-14T09:26:53Z")]]

class Stop(Exception): "a reader that gives up and says so"

def abel(text):                                  # the 4th piece between commas, as `cut -d, -f4` does it
    return int(text.splitlines()[0].split(",")[3].split(":")[1])

def finn(text):                                  # the warehouse: two ways and no third
    return "wait" if json.loads(text)["status"] == "open" else "SHIP"

def helper(text):                                # the books: a card with 12, 8 and 3 characters and a number of 32 bits
    o = json.loads(text)
    card = struct.pack("<12s8s3si", o["id"].encode(), o["status"].encode(), o["currency"].encode(), o["total"])
    a, b, c, total = struct.unpack("<12s8s3si", card)
    return a.decode().rstrip("\0"), b.decode().rstrip("\0"), total

def dilnoza(text):                               # a class from 2016: these keys, these types, these values
    o = json.loads(text)
    form = dict(id=str, status=str, currency=str, total=int, items=list, created_at=str)
    for key in o.keys() ^ form.keys(): raise Stop(f"key {key}")
    for key in form:
        if type(o[key]) is not form[key]: raise Stop(f"type of {key}")
    if o["status"] not in ("open", "paid"): raise Stop(f"value {o['status']}")
    if o["created_at"][-1] != "Z": raise Stop("form of the date")
    return o["id"], o["status"], o["total"]

def lorenz(text):                                # the screen on the wall: the last one is the newest
    return json.loads(text)[-1]["id"]

def tourist(text):                               # the app: by name, only what it needs, and a plan for the unknown
    o = json.loads(text)
    return int(o["total"]), {"open": "open", "paid": "paid"}.get(o["status"], "see the shop")

READERS = [abel, finn, helper, dilnoza, lorenz, tourist]

if __name__ == "__main__":
    body = json.dumps(SHOP[1], separators=(",", ":"))
    print(len(body), "bytes:", body[:72], "...")
    for reader in READERS:
        text = json.dumps(SHOP) if reader is lorenz else body      # Lorenz asks for the list, the others for one order
        print(f"{reader.__name__:8}", reader(text))
```

```text
$ python3 step1.py
261 bytes: {"id":"ord_7Q2M9KX4","status":"paid","currency":"EUR","total":12990,"ite ...
abel     12990
finn     SHIP
helper   ('ord_7Q2M9KX4', 'paid', 12990)
dilnoza  ('ord_7Q2M9KX4', 'paid', 12990)
lorenz   ord_7Q2M9KX4
tourist  (12990, 'paid')
```

All six are right. Nothing in this output shows that five of them stand on thin ice.

<a id="by-34"></a>
## `BY-34` Ten Changes & a Check
<!-- Build Your Own |  | Who fails, and what a comparison of two contracts can see -->
Now the changes. The important function is `right`: it knows what each reader *should* answer, typed by hand. Without it, a wrong result would pass as a success.

```python
# Step 2: ten changes, six readers, and who fails how. Run: python3 step2.py
import copy, json
from step1 import READERS, SHOP, lorenz

def put(o, before, key, value):                  # a new key in front of another one
    old = dict(o); o.clear()
    for k, v in old.items():
        if k == before: o[key] = value
        o[k] = v

def sort_keys(o):
    for k in sorted(o): o[k] = o.pop(k)          # taken out and put back at the end, one after the other

def rename(o, a, b):
    old = dict(o); o.clear()
    for k, v in old.items(): o[b if k == a else k] = v

CHANGES = {                                      # each one edits one order, or returns another text
    "a new key at the end":     lambda o: o.update(channel="app"),
    "a new key in the middle":  lambda o: put(o, "total", "tax", 2074),
    "a new status":             lambda o: o.update(status="partially_paid") if o["status"] == "paid" else None,
    "total is called amount":   lambda o: rename(o, "total", "amount"),
    "total and amount":         lambda o: o.update(amount=o["total"]),
    "currency can be null":     lambda o: o.update(currency=None),
    "total as text":            lambda o: o.update(total=str(o["total"])),
    "an id of 20 characters":   lambda o: o.update(id=o["id"] + "W3N8P5HD"),
    "keys sorted by name":      sort_keys,
    "the newest order first":   None,            # only the list changes
}

def right(name, o, paid, newest):                # what each reader should answer, typed by hand and not taken from it
    status = o["status"]
    return {"abel": 12990, "finn": "SHIP" if paid else "wait", "helper": (o["id"], status, 12990),
            "dilnoza": (o["id"], status, 12990), "lorenz": newest,
            "tourist": (12990, status if status in ("open", "paid") else "see the shop")}[name]

def try_out(change, reader):
    orders = copy.deepcopy(SHOP)
    if change: [change(o) for o in orders]
    newest, worst = orders[-1]["id"], "fine"
    if not change: orders.reverse()
    for o in orders:
        paid = o["status"] == "paid"
        text = json.dumps(orders if reader is lorenz else o, separators=(",", ":"))
        try: answer = reader(text)
        except Exception: worst = "stops" if worst == "fine" else worst; continue
        if answer != right(reader.__name__, o, paid, newest): worst = "WRONG"      # and nobody is told
    return worst

if __name__ == "__main__":
    print(f"{'':25}" + "".join(f"{r.__name__:>9}" for r in READERS))
    for name, change in CHANGES.items():
        print(f"{name:25}" + "".join(f"{try_out(change, r):>9}" for r in READERS))
```

```text
$ python3 step2.py
                              abel     finn   helper  dilnoza   lorenz  tourist
a new key at the end          fine     fine     fine    stops     fine     fine
a new key in the middle      WRONG     fine     fine    stops     fine     fine
a new status                  fine    WRONG    WRONG    stops     fine     fine
total is called amount        fine     fine    stops    stops     fine    stops
total and amount              fine     fine     fine    stops     fine     fine
currency can be null          fine     fine    stops    stops     fine     fine
total as text                stops     fine    stops    stops     fine     fine
an id of 20 characters        fine     fine    WRONG     fine     fine     fine
keys sorted by name          stops     fine     fine     fine     fine     fine
the newest order first        fine     fine     fine     fine    WRONG     fine
```

Compare the rows with [the map](#mp-19): the same ten changes, the same results.

Can one find that out *before* the release, without knowing the readers? Step 3 compares the old contract with the new one. The idea is that of [the nested boxes](#cm-10): whatever the sender can send has to fit into what the reader expects. Then a request and an answer are the same function with the sides swapped.

```python
# Step 3: compare two contracts before anybody is hurt. Run: python3 step3.py
import copy
from step1 import SHOP
from step2 import CHANGES

def surprises(sent, known):                      # what can the sender send that the reader doesn't expect?
    for f in list(sent) + [f for f in known if f not in sent]:
        s, k = sent.get(f), known.get(f)
        if k is None: yield "note", f"{f} is new to the reader"
        elif s is None or (k["always"] and not s["always"]):
            if k["always"]: yield "BREAKS", f"{f} can be missing"
        elif s["type"] - k["type"]: yield "BREAKS", f"{f} can be {', '.join(sorted(s['type'] - k['type']))}"
        elif set(s.get("values", [])) - set(k.get("values", [])):
            yield "BREAKS", f"{f} can be {', '.join(sorted(set(s['values']) - set(k['values'])))}"
        elif s.get("max", 0) > k.get("max", 0): yield "BREAKS", f"{f} can have {s['max']} characters, not {k['max']}"

def answer_changed(old, new): return list(surprises(sent=new, known=old))      # the new server writes, old clients read
def request_changed(old, new): return list(surprises(sent=old, known=new))     # old clients write, the new server reads

def contract(orders):                            # the contract, as somebody would write it down from these orders
    fields = {}
    for key in {k: 0 for o in orders for k in o}:
        seen = [o[key] for o in orders if key in o]
        fields[key] = dict(always=len(seen) == len(orders), type={'null' if v is None else type(v).__name__ for v in seen})
        if key == "status": fields[key]["values"] = sorted(set(seen))
        if key == "id": fields[key]["max"] = max(map(len, seen))
    return fields

if __name__ == "__main__":
    blind = 0
    for name, change in CHANGES.items():
        orders = copy.deepcopy(SHOP)
        if change: [change(o) for o in orders]
        found = answer_changed(contract(SHOP), contract(orders))
        blind += not found
        print(f"{name:25}", "; ".join(f"{kind}: {what}" for kind, what in found) or "nothing to report")
    print("changes that the check can't see:", blind)
    text = lambda n, always: dict(type={"str"}, max=n, always=always)
    old, new = dict(note=text(200, False)), dict(note=text(100, False), region=text(2, True))
    print("\nthe same change, asked in both directions")
    print("in a request:", request_changed(old, new))
    print("in an answer:", answer_changed(old, new))
```

```text
$ python3 step3.py
a new key at the end      note: channel is new to the reader
a new key in the middle   note: tax is new to the reader
a new status              BREAKS: status can be partially_paid
total is called amount    note: amount is new to the reader; BREAKS: total can be missing
total and amount          note: amount is new to the reader
currency can be null      BREAKS: currency can be null
total as text             BREAKS: total can be str
an id of 20 characters    BREAKS: id can have 20 characters, not 12
keys sorted by name       nothing to report
the newest order first    nothing to report
changes that the check can't see: 2

the same change, asked in both directions
in a request: [('BREAKS', 'note can have 200 characters, not 100'), ('BREAKS', 'region can be missing')]
in an answer: [('note', 'region is new to the reader')]
```

- **Five times BREAKS**, and at each of them step 2 has readers that fail.
- **Three notes** about new keys. Whether that's a break depends on the reader, so the check can only mention it. In the rename the note and the break belong together, and the program doesn't know that.
- **Two changes that it can't see**: order isn't written down in any contract. A change of meaning would be the third.
- **The last two lines**: the same change breaks twice in a request, and in an answer it's a note.

Real tools do this for whole descriptions of an API, in every build: [Breaking-Change Checks](../../binary-contracts/breaking-change-checks/README.md).

<a id="by-35"></a>
## `BY-35` Odd Test Shop
<!-- Build Your Own |  | How to catch a habit before the change comes -->
The check sees what's written down. For the rest there's Ivo's blue dot: a test shop that's odd on purpose. It shuffles the keys and the list, adds an invented key, and gives half of the paid orders an invented status.

```python
# Step 4: a test shop that is odd on purpose, so that habits fail early. Run: python3 step4.py [tries]
import copy, json, random, sys
from step1 import READERS, SHOP, lorenz
from step2 import right

def shake(orders, rng):                          # everything that was never promised, a little different each time
    rng.shuffle(orders)
    for o in orders:
        if o["status"] == "paid" and rng.random() < .5: o["status"] = f"test_{rng.randrange(16**4):04x}"
        keys = list(o) + [f"x_{rng.randrange(16**4):04x}"]
        o[keys[-1]] = None
        rng.shuffle(keys)
        for k in keys: o[k] = o.pop(k)

def first_failure(reader, tries, seed):
    rng = random.Random(seed)
    for n in range(1, tries + 1):
        orders = copy.deepcopy(SHOP)
        newest = orders[-1]["id"]
        shake(orders, rng)
        for o in orders:
            text = json.dumps(orders if reader is lorenz else o, separators=(",", ":"))
            try: ok = reader(text) == right(reader.__name__, o, o["status"] == "paid", newest)
            except Exception: ok = False
            if not ok: return n
    return None

if __name__ == "__main__":
    tries, shops = int(sys.argv[1]) if len(sys.argv) > 1 else 20, 1000
    print(f"{shops} test runs per reader, {tries} calls in each")
    for reader in READERS:
        found = [first_failure(reader, tries, seed) for seed in range(shops)]
        hits = [n for n in found if n]
        print(f"{reader.__name__:8} caught in {len(hits):4} runs" + (f", on call {sum(hits) / len(hits):.1f} on average" if hits else ""))
```

```text
$ python3 step4.py
1000 test runs per reader, 20 calls in each
abel     caught in 1000 runs, on call 1.0 on average
finn     caught in 1000 runs, on call 1.9 on average
helper   caught in 1000 runs, on call 1.9 on average
dilnoza  caught in 1000 runs, on call 1.0 on average
lorenz   caught in 1000 runs, on call 2.0 on average
tourist  caught in    0 runs
```

Five of six are caught, all of them within the first few calls, and years before the first real change. The wall screen, invisible to the check, needs two calls on average: in a shuffled list of two, the newest is last half of the time. Only the tourist passes.

```text
$ python3 step4.py 1
1000 test runs per reader, 1 calls in each
abel     caught in  994 runs, on call 1.0 on average
finn     caught in  512 runs, on call 1.0 on average
helper   caught in  512 runs, on call 1.0 on average
dilnoza  caught in 1000 runs, on call 1.0 on average
lorenz   caught in  503 runs, on call 1.0 on average
tourist  caught in    0 runs
```

With one single call, Finn, the helper and Lorenz slip through in about half of the runs. A test against odd answers has to run more than once.

<a id="by-36"></a>
## `BY-36` Break It: Rename in One Step
<!-- Build Your Own |  | What happens to 600 orders while six servers are replaced -->
Now cause it yourself. `total` is called `amount` from today on. Program and tests are changed together, all tests are green, and six servers are replaced one by one.

```python
# Step 5: break it. total is called amount from now on, while 6 servers are replaced one by one.
# Run: python3 step5.py one | steps | skip
import json, random, sys
VERSION = {                                      # which names it writes, which one it reads
    "A": (["total"], "total"), "B": (["total", "amount"], "total"),
    "C": (["total", "amount"], "amount"), "D": (["amount"], "amount")}

def deploy(old, new, rng, servers=6, orders=100):       # after each replaced server come 100 orders
    fleet, lost = [old] * servers, 0
    for i in range(servers):
        fleet[i] = new
        for _ in range(orders):
            names, _ = VERSION[rng.choice(fleet)]       # one server writes the row
            row = json.dumps({n: 12990 for n in names})
            _, name = VERSION[rng.choice(fleet)]        # another one reads it a moment later
            lost += name not in json.loads(row)
    return lost

if __name__ == "__main__":
    plan = {"one": "AD", "steps": "ABCD", "skip": "ACD"}[sys.argv[1]]
    rng = random.Random(7)
    for old, new in zip(plan, plan[1:]):
        print(f"{old} -> {new}: {deploy(old, new, rng):3} of 600 orders couldn't be read")
```

```text
$ python3 step5.py one
A -> D: 175 of 600 orders couldn't be read
```

Each of the two versions is right on its own. The failures come from the pairs: new writes and old reads, or the other way round. By hand it's twice the sum from [the rollout](#rd-22), 2 × 35/36 × 100 = 194 orders on average. This run had a little luck.

And in steps, through two versions in between:

```text
$ python3 step5.py steps
A -> B:   0 of 600 orders couldn't be read
B -> C:   0 of 600 orders couldn't be read
C -> D:   0 of 600 orders couldn't be read
```

Version B writes both names, C reads the new one, D stops writing the old one. No neighbors in this chain misunderstand each other. Leave one out, and it breaks again:

```text
$ python3 step5.py skip
A -> C:  88 of 600 orders couldn't be read
C -> D:   0 of 600 orders couldn't be read
```

C already reads `amount`, and A never wrote it. This program knows only orders that are a moment old. The rows of last year have no `amount` either, and somebody has to add it before C comes: [Expand & Contract](../../../system-design/system-evolution/expand-contract/README.md).

<a id="by-37"></a>
## `BY-37` Exercises
<!-- Build Your Own |  | Five questions with answers that ran -->
The answers are in one file, [answers.py](./build/answers.py). Save it next to the five steps. It begins with these lines:

```python
# Answers of the exercises: python3 answers.py 1 | 2 | 3 | 4 | 5
import copy, json, math, random, sys
from step1 import READERS, SHOP, finn
from step2 import CHANGES, try_out
from step3 import answer_changed, contract
from step5 import VERSION, deploy
```

**1. Finn's third case.** Rewrite `finn` so that no unknown status ever ships a parcel. Try it with `refunded` and with `PAID`.

<details><summary>Answer</summary>

Name both known values and give everything else to a person:

```python
def careful(text):
    return {"open": "wait", "paid": "SHIP"}.get(json.loads(text)["status"], "ask a person")
```

```text
$ python3 answers.py 1
open            old rule: wait  new rule: wait
paid            old rule: SHIP  new rule: SHIP
partially_paid  old rule: SHIP  new rule: ask a person
refunded        old rule: SHIP  new rule: ask a person
PAID            old rule: SHIP  new rule: ask a person
```

The old rule ships even a refunded order. The new one costs something as well: a person for every `PAID`, although nothing is wrong with it. That's the price of the safe side.
</details>

**2. Readers as a check.** Step 3 misses two changes that hurt somebody. Which check finds all ten, and what does it need?

<details><summary>Answer</summary>

Let the readers themselves be the test: run each one against the new answer, and compare with the right result.

```python
def two():                                       # let the readers you know be the check
    for name, change in CHANGES.items():
        orders = copy.deepcopy(SHOP)
        if change: [change(o) for o in orders]
        paper = any(kind == "BREAKS" for kind, _ in answer_changed(contract(SHOP), contract(orders)))
        real = [r.__name__ for r in READERS if try_out(change, r) != "fine"]
        print(f"{name:25} paper: {'breaks' if paper else '-':7} readers: {', '.join(real)}")
```

```text
$ python3 answers.py 2
a new key at the end      paper: -       readers: dilnoza
a new key in the middle   paper: -       readers: abel, dilnoza
a new status              paper: breaks  readers: finn, helper, dilnoza
total is called amount    paper: breaks  readers: helper, dilnoza, tourist
total and amount          paper: -       readers: dilnoza
currency can be null      paper: breaks  readers: helper, dilnoza
total as text             paper: breaks  readers: abel, helper, dilnoza
an id of 20 characters    paper: breaks  readers: helper
keys sorted by name       paper: -       readers: abel
the newest order first    paper: -       readers: lorenz
```

It finds all ten, and it names the victims. It needs the readers' code, or at least a list of examples from each of them. For your own services that works, and it's called *consumer-driven contracts*. For 12,000 strangers it doesn't. The paper check needs nobody. So use both, and the odd test shop for those whom you'll never meet.
</details>

**3. The way back.** The rename has arrived at version D. Somebody wants to go back. How far, in which steps, and what about old rows?

<details><summary>Answer</summary>

```python
def three():                                     # the way back, and rows that lie in the store
    rng = random.Random(7)
    for old, new in ("DC", "CB", "BA", "DB"): print(f"{old} -> {new}: {deploy(old, new, rng):3} of 600 orders couldn't be read")
    for writer in "AD":                          # and now a row that has been in the store for a while
        ok = [v for v in "ABCD" if VERSION[v][1] in VERSION[writer][0]]
        print(f"a stored row of version {writer} can be read by:", ", ".join(ok))
```

```text
$ python3 answers.py 3
D -> C:   0 of 600 orders couldn't be read
C -> B:   0 of 600 orders couldn't be read
B -> A:   0 of 600 orders couldn't be read
D -> B: 109 of 600 orders couldn't be read
a stored row of version A can be read by: A, B
a stored row of version D can be read by: C, D
```

For orders that are a moment old, single steps are safe in both directions, and the jump from D to B isn't. But the rows stay. A row that D has stored has no `total`, so **only one step back is really safe: to C.** Before B may come, somebody has to write `total` into all rows of D. It's the same on the way forward: a row that A stored last year needs `amount` before C comes.
</details>

**4. How large is a crowd?** From how many clients on is it more likely than not that somebody has a habit of one client in 100, in 1,000, in 10,000?

<details><summary>Answer</summary>

Solve (1 − p)ⁿ = 0.5, so n = ln 0.5 / ln(1 − p), which is about 0.69 / p:

```python
def four():                                      # how many clients until one of them has a habit
    for one_in in (100, 1000, 10000):
        n = math.log(0.5) / math.log(1 - 1 / one_in)
        print(f"habit of 1 client in {one_in:6,}: an even chance at {n:7,.0f} clients")
```

```text
$ python3 answers.py 4
habit of 1 client in    100: an even chance at      69 clients
habit of 1 client in  1,000: an even chance at     693 clients
habit of 1 client in 10,000: an even chance at   6,931 clients
```

An API with 700 clients should already expect the habits of one in a thousand.
</details>

**5. Hidden by a second try.** Your test shop is odd in 5 % of its answers. A client tries each call up to three times. Will its owner notice?

<details><summary>Answer</summary>

It fails only if all three tries hit an odd answer:

```python
def five():                                      # oddness that a second try hides
    for share in (0.05, 0.5, 1.0):
        print(f"odd in {share:4.0%} of the answers: a client that tries 3 times fails in {share ** 3:8.4%} of its calls")
```

```text
$ python3 answers.py 5
odd in   5% of the answers: a client that tries 3 times fails in  0.0125% of its calls
odd in  50% of the answers: a client that tries 3 times fails in 12.5000% of its calls
odd in 100% of the answers: a client that tries 3 times fails in 100.0000% of its calls
```

One call in 8,000 fails. That looks like a bad connection, and nobody searches for the reason. Make the test shop odd in *every* answer, or odd for the same client for a whole day.
</details>

The other programs of this page print its tables: [menu.py](./menu.py) (the blackboard), [map25.py](./map25.py), [real.py](./real.py) (needs `swift` and `node`, and says so if one is missing), [rollout.py](./rollout.py), [crowd.py](./crowd.py), [archive.py](./archive.py) (needs `git` and `gzip`) and [hello.py](./hello.py) (needs a Python with OpenSSL 1.1.1 or later. The one that Apple ships at `/usr/bin/python3` has another library without TLS 1.3, and the program says so. The byte positions after 43 can differ with another version of OpenSSL).

# Reference
For looking up: the mistakes, the sums, the words and the sources.

<a id="rf-38"></a>
## `RF-38` What People Get Wrong
<!-- Reference | To look up | Sentences that sound right and aren't -->
| People say | In truth |
|---|---|
| "The request is the same, so nothing has changed for old clients" | With a changed default, the same request does something else |
| "Adding something is always safe" | A new key stops strict readers. A new *value* is the most dangerous small change of all: on [the map](#mp-19) it ships an unpaid parcel |
| "We never documented it, so we may change it" | You may. It breaks people all the same, and they'll call you |
| "Nobody has complained, so nobody was hurt" | 14 of the 60 failures on the map are silent |
| "A tolerant reader survives everything" | It fails at 6 of 25, and at the two new meanings without a sound |
| "Strict readers are bad readers" | They stop, and say so. At a changed value, that's better than going on |
| "It worked in the test" | A test of one version doesn't see the minutes in which two versions run |
| "If it goes wrong, we roll back" | The program goes back, the data stays. Here the rollback shipped more parcels than the rollout |
| "The logs show that nobody uses the field" | Logs show requests. Nobody can see which line of an answer is read |
| "We give them six months, then everybody has moved" | The curve gets flat. What's left are programs without people |
| "Backward compatible means old clients work" | In everyday speech, yes. Exactly, it's new readers with old data. Old clients with new answers is *forward* |

<a id="rf-39"></a>
## `RF-39` Formulas & Glossary
<!-- Reference |  | The sums and the words of this page on one screen -->
| Question | Formula | Here |
|---|---|---|
| Does somebody have the habit? | 1 − (1 − p)ⁿ | 69.9 % at p = 1/10,000 and 12,000 clients |
| From how many clients is it likely? | 0.69 / p | 6,931 at 1/10,000 |
| Wrong reads during a rollout over s servers, one per time step T | rate × T × Σ k(s − k) / s² | 13.5 at s = 6, T = 1 minute, 13.9 a minute |
| Oddness that survives r tries | qʳ | 12.5 % at q = 0.5, r = 3 |
| Clients left after t weeks, mean m | n × e^(−t/m), plus those who never move | 393 at t = 26 |

| Word | In one sentence |
|---|---|
| **Additive change** | something is added and nothing is taken away. Compatible for tolerant readers |
| **Backward compatible** | new readers understand old data |
| **Brownout** | switching something off for a short, announced time to see who needs it |
| **Contract** | what the writer promises, best in a form that a program can check |
| **Deprecated** | still works, but nothing new should use it, because it will go away |
| **Expand and contract** | first offer both forms, then take the old one away |
| **Forward compatible** | old readers cope with new data |
| **GREASE** | invented values that are sent on purpose, so that readers go on ignoring the unknown |
| **Hyrum's law** | with enough users, everything visible is relied on by somebody |
| **Open enum** | a list of values that is announced to grow |
| **Ratcheting** | checking more strictly only what's new or changed |
| **Tolerant reader** | takes what it needs by name and has a plan for the unknown |

<a id="rf-40"></a>
## `RF-40` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Google, AIP-180: Backwards compatibility [link](https://google.aip.dev/180) | `read` |
| <a id="r2"></a>2 | RFC 5280, Internet X.509 Public Key Infrastructure Certificate and CRL Profile, section 4.2, May 2008 [link](https://www.rfc-editor.org/rfc/rfc5280.txt) | `read` |
| <a id="r3"></a>3 | RFC 9413, Maintaining Robust Protocols, Internet Architecture Board, June 2023 [link](https://www.rfc-editor.org/rfc/rfc9413.txt) | `read` |
| <a id="r4"></a>4 | Jackson 2.19.0 and 3.0.0, DeserializationFeature.java [link](https://raw.githubusercontent.com/FasterXML/jackson-databind/jackson-databind-3.0.0/src/main/java/tools/jackson/databind/DeserializationFeature.java) [link](https://raw.githubusercontent.com/FasterXML/jackson-databind/jackson-databind-2.19.0/src/main/java/com/fasterxml/jackson/databind/DeserializationFeature.java) | `read` |
| <a id="r5"></a>5 | Kubernetes, "Changing the API", with the Version Skew Policy [link](https://raw.githubusercontent.com/kubernetes/community/2c489b9a84f6a6bfd21c37b2caefa6d9598cbe5c/contributors/devel/sig-architecture/api_changes.md) [link](https://kubernetes.io/releases/version-skew-policy/) | `read` |
| <a id="r6"></a>6 | RFC 8259, The JavaScript Object Notation (JSON) Data Interchange Format, sections 4 and 6, December 2017 [link](https://www.rfc-editor.org/rfc/rfc8259.txt) | `read` |
| <a id="r7"></a>7 | AWS News Blog, "They're Here: Longer EC2 Resource IDs Now Available", 2016 [link](https://aws.amazon.com/blogs/aws/theyre-here-longer-ec2-resource-ids-now-available/) | `read` |
| <a id="r8"></a>8 | RFC 9110, HTTP Semantics, section 15, June 2022 [link](https://www.rfc-editor.org/rfc/rfc9110.txt) | `read` |
| <a id="r9"></a>9 | GitHub Docs, "Breaking changes" of the REST API, version 2026-03-10 [link](https://docs.github.com/en/rest/about-the-rest-api/breaking-changes) | `read` |
| <a id="r10"></a>10 | Stripe, "APIs as infrastructure: future-proofing Stripe with versioning", 5 August 2017, and API reference, "Versioning", on open and closed enums [link](https://stripe.com/blog/api-versioning) [link](https://docs.stripe.com/api/versioning?locale=en-US) | `read` |
| <a id="r11"></a>11 | Stripe changelog, 2026-09-30.endive, two entries [link](https://docs.stripe.com/changelog/endive/2026-09-30/rejected-accounts-v2-capabilities.md?locale=en-US) [link](https://docs.stripe.com/changelog/endive/2026-09-30/pending-and-expired-status-added-to-financial-connections-account-numbers.md?locale=en-US) | `read` |
| <a id="r12"></a>12 | Hyrum Wright, "Hyrum's Law" [link](https://www.hyrumslaw.com/) | `read` |
| <a id="r13"></a>13 | Go 1.25.0, language specification and the map iterator in table.go [link](https://raw.githubusercontent.com/golang/go/go1.25.0/doc/go_spec.html) [link](https://raw.githubusercontent.com/golang/go/go1.25.0/src/internal/runtime/maps/table.go) | `read` |
| <a id="r14"></a>14 | protobuf-go 1.36.10, internal/detrand and the JSON encoder [link](https://raw.githubusercontent.com/protocolbuffers/protobuf-go/v1.36.10/internal/detrand/rand.go) [link](https://raw.githubusercontent.com/protocolbuffers/protobuf-go/v1.36.10/internal/encoding/json/encode.go) | `read` |
| <a id="r15"></a>15 | RFC 8701, Applying GREASE to TLS Extensibility, D. Benjamin, January 2020 [link](https://www.rfc-editor.org/rfc/rfc8701.txt) | `read` |
| <a id="r16"></a>16 | The Register, "Facebook SDK snafu breaks top iOS apps", 8 May 2020 [link](https://www.theregister.com/2020/05/08/facebook_sdk_snafu_ios) | `read` |
| <a id="r17"></a>17 | facebook-ios-sdk, issue 1373 with its comments, 6 and 7 May 2020 [link](https://api.github.com/repos/facebook/facebook-ios-sdk/issues/1373) [link](https://api.github.com/repos/meta/facebook-ios-sdk/issues/1373/comments?per_page=100) | `read` |
| <a id="r18"></a>18 | facebook-ios-sdk 5.11.0, FBSDKRestrictiveDataFilterManager.m [link](https://raw.githubusercontent.com/facebook/facebook-ios-sdk/v5.11.0/FBSDKCoreKit/FBSDKCoreKit/AppEvents/Internal/RestrictiveDataFilter/FBSDKRestrictiveDataFilterManager.m) | `read` |
| <a id="r19"></a>19 | facebook-ios-sdk, changelog, entries 7.0.1 and 8.0.0 [link](https://raw.githubusercontent.com/facebook/facebook-ios-sdk/204602c3512e1e96876f955868010e598af542eb/CHANGELOG.md) | `read` |
| <a id="r20"></a>20 | facebook-ios-sdk, issue 1427, 10 July 2020 [link](https://api.github.com/repos/meta/facebook-ios-sdk/issues/1427) | `read` |
| <a id="r21"></a>21 | Facebook for Developers, "[Bug] Now Resolved: FB iOS SDK Outage", 13 July 2020 [link](https://developers.facebook.com/blog/post/2020/07/13/bug-now-resolved-fb-ios-sdk-outage-causing-disruption-third-party-ios-apps/) | `read` |
| <a id="r22"></a>22 | GitHub Blog, "Update on the future stability of source code archives and hashes", 21 February 2023 [link](https://github.blog/open-source/git/update-on-the-future-stability-of-source-code-archives-and-hashes/) | `read` |
| <a id="r23"></a>23 | GitHub Changelog, "Git archive checksums may change", 30 January 2023 [link](https://github.blog/changelog/2023-01-30-git-archive-checksums-may-change/) | `read` |
| <a id="r24"></a>24 | Cloudflare, "Why TLS 1.3 isn't in browsers yet", 26 December 2017 [link](https://blog.cloudflare.com/why-tls-1-3-isnt-in-browsers-yet/) | `read` |
| <a id="r25"></a>25 | RFC 8446, The Transport Layer Security (TLS) Protocol Version 1.3, sections 4.1.2 and D.4, August 2018 [link](https://www.rfc-editor.org/rfc/rfc8446.txt) | `read` |
| <a id="r26"></a>26 | Wikipedia, "Three-prong adaptor", for the ground tab [link](https://en.wikipedia.org/wiki/Cheater_plug) | `read` |
| <a id="r27"></a>27 | Protocol Buffers Documentation, "ProtoJSON Format" [link](https://protobuf.dev/programming-guides/json/) | `read` |
| <a id="r28"></a>28 | MySQL 8.4 Reference Manual, 13.3.2 The CHAR and VARCHAR Types [link](https://dev.mysql.com/doc/refman/8.4/en/char.html) | `read` |
| <a id="r29"></a>29 | PostgreSQL 17 Documentation, 8.3 Character Types [link](https://www.postgresql.org/docs/17/datatype-character.html) | `read` |
| <a id="r30"></a>30 | curl manual page, option `--location` [link](https://curl.se/docs/manpage.html) | `read` |
| <a id="r31"></a>31 | JSON Schema Validation, draft 2020-12, section 6.1.1 [link](https://json-schema.org/draft/2020-12/json-schema-validation) | `read` |
