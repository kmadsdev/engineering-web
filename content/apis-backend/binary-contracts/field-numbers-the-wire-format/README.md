<!-- ENG-14.41 | deep | M -->
# Field Numbers & the Wire Format
`ENG-14.41` [Backend & APIs](../../README.md) › API Contracts › Binary Contracts · about 66 minutes

Programs that talk to each other all day can leave the names out of their messages: both sides hold the same list, and only its line numbers travel. That's how [Protocol Buffers](../../../data-engineering/serialization-formats/protocol-buffers/README.md), a format that Google made, turns an order of 261 bytes into 80, and how a program from last year can still read the messages of today. After this page you can read such a message byte by byte, write one with about 200 lines of your own, and you know why a line number may never get a second meaning.

**Needs**: nothing for Level 1. For the bytes of Level 3, masks and shifts help: [Bit Manipulation](../../../data-structures-algorithms/math-bits/bit-manipulation/README.md). **Leads to**: [gRPC](../../request-response-styles/grpc/README.md), [Breaking-Change Checks](../breaking-change-checks/README.md), [Backward Compatibility](../../contract-design/backward-compatibility/README.md), [Apache Avro](../../../data-engineering/serialization-formats/apache-avro/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Seed Orders by Telegram</a></td><td>How a printed card makes a message three times shorter</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">A New Line on the Card</a></td><td>How a helper with last year's card passes on what he can't read</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Line Five Used Twice</a></td><td>How 48 sacks of fertilizer come to a farm that ordered none</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Cards Inside Your Phone</a></td><td>Where you used this today, and the words that the page needs</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 18 minutes</td></tr>
    <!-- The Schema -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>The Schema</h3>
    <h8>The printed card</h8></td>
    <td nowrap><code>SC-05</code></td><td><a href="#sc-05">.proto Schemas</a></td><td>How to write the card for an order, and how a program uses it</td></tr>
    <!-- The Wire Format -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Wire Format</h3>
    <h8>Bytes without spaces</h8></td>
    <td nowrap><code>WF-06</code></td><td><a href="#wf-06">Tags & Wire Types</a></td><td>How a reader finds the end of a field it has never seen</td></tr>
    <tr><td nowrap><code>WF-07</code></td><td><a href="#wf-07">Varints</a></td><td>How 12990 becomes the two bytes be 65</td></tr>
    <tr><td nowrap><code>WF-08</code></td><td><a href="#wf-08">Field Types</a></td><td>Which of the many types of whole numbers to take</td></tr>
    <tr><td nowrap><code>WF-09</code></td><td><a href="#wf-09">Length-Delimited Fields</a></td><td>How text, lists and cards inside cards travel</td></tr>
    <!-- Changing the Card -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Changing the Card</h3>
    <h8>Old and new side by side</h8></td>
    <td nowrap><code>EV-10</code></td><td><a href="#ev-10">Schema Changes</a></td><td>What you may do to a card that is in use</td></tr>
    <tr><td nowrap><code>EV-11</code></td><td><a href="#ev-11">Reserved Numbers</a></td><td>How to cross out a line so that a tool refuses to use it again</td></tr>
    <!-- Costs & Choices -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Costs & Choices</h3>
    <h8>What it saves, and when to leave it</h8></td>
    <td nowrap><code>CO-12</code></td><td><a href="#co-12">Message Size</a></td><td>How much smaller a message gets, and when gzip gets there too</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 25 minutes</td></tr>
    <!-- Byte by Byte -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Byte by Byte</h3>
    <h8>Joss at work</h8></td>
    <td nowrap><code>BD-13</code></td><td><a href="#bd-13">Unknown Field in Slow Motion</a></td><td>What an old reader does with 20 be 65, and with a field it never heard of</td></tr>
    <tr><td nowrap><code>BD-14</code></td><td><a href="#bd-14">Annotated Message Dump</a></td><td>Every one of the 80 bytes, with its owner</td></tr>
    <tr><td nowrap><code>BD-15</code></td><td><a href="#bd-15">Negative Numbers & ZigZag</a></td><td>Why -1 takes ten bytes, and how sint gets it down to one</td></tr>
    <tr><td nowrap><code>BD-16</code></td><td><a href="#bd-16">Packed Repeated Fields</a></td><td>How a list of 100 small numbers loses 98 bytes</td></tr>
    <!-- What Bytes Mean -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>What Bytes Mean</h3>
    <h8>Same bytes, other meaning</h8></td>
    <td nowrap><code>MS-17</code></td><td><a href="#ms-17">Field Presence</a></td><td>How a price of zero and no price came to look the same</td></tr>
    <tr><td nowrap><code>MS-18</code></td><td><a href="#ms-18">Message Merging</a></td><td>What happens if a field that may be there once comes twice</td></tr>
    <tr><td nowrap><code>MS-19</code></td><td><a href="#ms-19">Non-Canonical Encoding</a></td><td>Why two equal orders can have different fingerprints</td></tr>
    <tr><td nowrap><code>MS-20</code></td><td><a href="#ms-20">Type Changes</a></td><td>Which changes of a type lose data without an error</td></tr>
    <!-- Bytes That Lie -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Bytes That Lie</h3>
    <h8>Input from strangers</h8></td>
    <td nowrap><code>LM-21</code></td><td><a href="#lm-21">Malformed Messages</a></td><td>What a reader has to refuse, and what it can't notice</td></tr>
    <tr><td nowrap><code>LM-22</code></td><td><a href="#lm-22">Decoder Cost</a></td><td>What a varint costs in nanoseconds, and why mixed sizes are the slowest</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What happened to others</h8></td>
    <td nowrap><code>RC-23</code></td><td><a href="#rc-23">proto3 & the Lost Fields, 2015-2017</a></td><td>How Protocol Buffers threw unknown fields away, and took it back</td></tr>
    <tr><td nowrap><code>RC-24</code></td><td><a href="#rc-24">LinkedIn Leaves JSON, 2023</a></td><td>How a company with 50,000 endpoints gave numbers to names that had none</td></tr>
    <tr><td nowrap><code>RC-25</code></td><td><a href="#rc-25">CVE-2024-7254: Groups in Groups</a></td><td>How a message of one repeated byte ends a Java program</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 11 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Four steps</h8></td>
    <td nowrap><code>BY-26</code></td><td><a href="#by-26">Tag & Varint</a></td><td>One line of the card as bytes, and back</td></tr>
    <tr><td nowrap><code>BY-27</code></td><td><a href="#by-27">Writer with a Card</a></td><td>From a table of numbers and names to the 80 bytes of the order</td></tr>
    <tr><td nowrap><code>BY-28</code></td><td><a href="#by-28">Reader That Keeps the Unknown</a></td><td>Joss as a program: skip what's new, and pass it on</td></tr>
    <tr><td nowrap><code>BY-29</code></td><td><a href="#by-29">Reader for Strangers</a></td><td>The checks that a public server needs</td></tr>
    <tr><td nowrap><code>BY-30</code></td><td><a href="#by-30">Break It</a></td><td>48 sacks of fertilizer, made by yourself</td></tr>
    <tr><td nowrap><code>BY-31</code></td><td><a href="#by-31">Exercises</a></td><td>Four tasks from a varint by hand to a check for cards</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-32</code></td><td><a href="#rf-32">Common Mistakes</a></td><td>What people get wrong, and why</td></tr>
    <tr><td nowrap><code>RF-33</code></td><td><a href="#rf-33">Formulas & Sizes</a></td><td>What to compute with, and the program that prints it</td></tr>
    <tr><td nowrap><code>RF-34</code></td><td><a href="#rf-34">Glossary</a></td><td>The words of this page in one line each</td></tr>
    <tr><td nowrap><code>RF-35</code></td><td><a href="#rf-35">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A farmer, a seed merchant and a telegram in which every word costs money. No computer needed.

<a id="id-01"></a>
## `ID-01` Seed Orders by Telegram
<!-- The Idea | A scene | How a printed card makes a message three times shorter -->
Wilma has a farm, and Mr. Tanaka sells seed in a town far away. She orders by telegram: she hands a text to the telegraph office, the office sends it along a wire, and a boy brings it to Mr. Tanaka on paper. The office counts everything between two spaces as one word, and each word costs the same.

![A Western Union telegram on yellowed paper with a printed frame. The message stands in capital letters, above it a line with codes, a place and a time](./figures/telegram.jpg)
*Figure 1: A real telegram, from February 5, 1959: Elvis Presley and Colonel Parker send their sympathy to the family of J. P. Richardson. Photo: Elvis Presley and Colonel Parker / Western Union (original telegram), GravityIsForSuckers (photo), [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Copy_of_Telegram_Sent_to_family_of_JP_Richardson_from_Presley_and_Parker.jpg).*

Wilma's first order has 15 words:

> PLEASE SEND TWENTY SACKS OF WINTER RYE FOR 129.90 TO MILLBROOK STATION MY ORDER 817

Most of them say what the numbers mean. That's always the same, so Mr. Tanaka has a card printed, and every farmer gets one. He keeps the same card on his own desk.

| Line | What it means | Wilma's order |
|---:|---|---|
| 1 | order number | 817 |
| 2 | kind of seed, by the list on the back | 12 (winter rye) |
| 3 | sacks | 20 |
| 4 | price in cents | 12990 |
| 5 | railway station, by the list on the back | 48 (Millbrook) |

From now on the telegram has 5 words, a third of the first one:

> 1:817 2:12 3:20 4:12990 5:48

![Wilma and Mr. Tanaka hold the same printed card with five lines. Between them goes a telegram that holds only five line numbers with their values](./figures/two-cards.svg)
*Figure 2: The meaning stays at home, once on each side. Only line numbers and values travel.*

A stranger who reads this telegram learns nothing from it. Mr. Tanaka lays his card next to it, and has the whole order.

<a id="id-02"></a>
## `ID-02` A New Line on the Card
<!-- The Idea |  | How a helper with last year's card passes on what he can't read -->
In spring the merchant wants to know when the seed is needed. The new card has a line 6: "deliver before this day of the month". Wilma gets one, and writes `6:20`.

The telegram goes to the apprentice Joss first. He copies all orders onto slips for Mr. Tanaka. Joss still has last year's card, and it ends at line 5.

![Three pictures. Joss reads 6:20 and finds no line 6 on his old card. He copies the word onto the slip as it came. Mr. Tanaka lays his new card next to the slip and reads: deliver before the 20th](./figures/line-six.svg)
*Figure 3: Joss doesn't need to know what line 6 means. He has to see where it ends, and he may not throw it away.*

Two simple habits make this work:

1. **He steps over it.** A space ends every word, so Joss sees where `6:20` ends and goes on with the next one.
2. **He keeps it.** At the bottom of the slip he copies `6:20` exactly as it came. If he left it out because it isn't on his card, nobody would ever learn about the 20th.

The other way round is easy too. When a farmer with an old card orders, line 6 is missing. Mr. Tanaka sees that nothing was said about a day. So old and new cards can be in use at the same time, and nobody has to swap 300 cards in one night.

<a id="id-03"></a>
## `ID-03` Line Five Used Twice
<!-- The Idea |  | How 48 sacks of fertilizer come to a farm that ordered none -->
Some years later Mr. Tanaka buys a truck and drives to the farms himself. Nobody needs the railway station anymore. The printer has an idea: line 5 is free now, so the new card says "5: sacks of fertilizer". Wilma's card lies in her kitchen drawer. It's an old one.

![Three pictures. The printer puts sacks of fertilizer on line 5 of the new card. Wilma writes 5:48 with her old card and means Millbrook station. Mr. Tanaka reads 48 sacks of fertilizer on his new card](./figures/line-five.svg)
*Figure 4: Wilma filled in her card correctly, and Mr. Tanaka read his correctly. The telegram arrived without an error, and it means something else at each end.*

![A barn door with 48 sacks piled up in front of it, and Wilma, who stands beside them](./figures/sacks.svg)
*Figure 5: 48 was the number of a station. The mistake was made at the printer's, and it shows up in front of a barn.*

Look at what's missing: the telegram doesn't say with which card it was written. `5:48` is a good word on both cards. So there's nothing that Mr. Tanaka could notice on the paper.

**The cure costs one printed line.** When a line isn't needed anymore, it stays on the card, crossed out: "5: not used, never use again". The fertilizer gets line 7.

![Two pictures. On the new card line 5 is crossed out and fertilizer has line 7. Mr. Tanaka reads Wilma's old telegram, finds line 5 crossed out, and loads no fertilizer](./figures/crossed-out.svg)
*Figure 6: Numbers aren't scarce, and a number that was used once belongs to its old meaning forever.*

<a id="id-04"></a>
## `ID-04` Cards Inside Your Phone
<!-- The Idea |  | Where you used this today, and the words that the page needs -->
Two programs have the same problem as Wilma and Mr. Tanaka. When an app asks a shop for an order, the answer could say in full words: "the price is 12990, the currency is EUR". Many programs do that. If they ask thousands of times a second, they share a card instead and send only the line numbers.

![A phone on the left and a shop's computer on the right, each with the same small list of numbers and names. Above, crossed out, a long message with all names. Below, a short one with numbers only](./figures/phone.svg)
*Figure 7: The app and the shop's computer have the same list. The names stay at home, as on the farm, and the numbers travel.*

| Word on this page | In the seed trade | In a computer |
|---|---|---|
| **Schema** | the printed card | a small file that says what each line number means. Both programs have it |
| **Field** | one line of the card | one piece of data with a name, such as the price |
| **Field number** | the number of the line | the number that travels instead of the name |
| **Message** | the telegram | the data of one order, as it travels |
| **Byte** | what the office would count if it charged by the letter | the unit in which messages are counted. Written letter by letter, 4:12990 would take 7. A computer packs it into 3: one for the line, and two for the number, which it doesn't spell out digit by digit |
| **Wire format** | how to write `4:12990` | the exact rules for turning fields into bytes |
| **Unknown field** | `6:20`, for Joss | a number that isn't in the reader's schema |
| **Reserved number** | line 5, crossed out | a number that must not be used again |

**Where the picture stops being true.** In a telegram a space ends every word. In a computer's message there are no spaces, so each field says at its start how its end is found. And Mr. Tanaka might wonder why a small farm wants 48 sacks of fertilizer. A program wonders about nothing, unless somebody wrote that question into it.

**Where you've met it**

- **The menu of a restaurant.** "A 14 and a 23, please" is quicker than the names. It goes wrong if you order by phone from last year's menu, and 14 is another dish now.
- **LinkedIn.** Since about 2023 its own programs send each other numbers instead of names, with the format of this page. Level 3 tells the story.
- **Forms with numbered questions.** "Leave out 9 if you said no in 8" works only as long as everybody holds the same print.

**In one breath.** Wilma and Mr. Tanaka have the same printed card, so her telegram holds only line numbers and values, and that makes it short. A helper with an older card steps over a line that he doesn't know and copies it unread, so the card can grow while old ones are still in use. But a line number may never get a second meaning, because the telegram doesn't say which card it was written with, and a station becomes 48 sacks of fertilizer.

A computer has no spaces between its words. How does it know where `12990` ends, and how does it step over a line that it has never seen?

# Level 2: How it works
The seed trade grows. Orders come from an online shop now, and programs look up 1,500 of them every second. The card has become a file, and the telegram has become a row of bytes.

The people are programs now. **Wilma** is the program that writes down a customer's order, the checkout of an online shop. **Mr. Tanaka** is the warehouse that reads it. **Joss** is a program between them that passes messages on, and it was built last year. **The printer** is whoever edits the file with the numbers. The card is another one too. Instead of 20 sacks of rye, a customer buys two mugs, a teapot and tea, again for 129.90. Line 4 is still the price, but line 5 holds the things that were bought, and line 6 is the moment when the order was made, not the day to deliver by. Wilma's own card comes back wherever line 5 gets its second meaning.

| Word | What it means here |
|---|---|
| **Bit** and **byte** | a bit is a 0 or a 1. A byte is 8 bits, so it holds a number from 0 to 255 |
| **Hex** | a short way to write a byte with two signs from `0` to `9` and `a` to `f`. The first counts sixteens: `41` is 4 × 16 + 1 = 65, and `ff` is 15 × 16 + 15 = 255 |
| **JSON** | the usual text format for data between programs, with every name written out: `{"total":12990}` |
| **Protocol Buffers** | the format of this page, made by Google. Short: **protobuf** |
| **Server** and **client** | a server is a program that waits for questions and answers them. A client is the program that asks |
| **Encode** and **decode** | turn data into bytes, and bytes back into data |
| **gzip** | a program that makes files smaller by writing repeated parts only once |

```mermaid
flowchart LR
    S["order.proto<br/>(the card)"] -->|"compiler protoc"| A["code in program A"]
    S -->|"compiler protoc"| B["code in program B"]
    A -->|"80 bytes,<br/>no names"| B
```
*Figure 8: The schema is a file that people write. A tool turns it into code for each program, long before the first message. Only the bytes travel.*

The way of one order:

1. **Somebody writes the card**: a file `order.proto` with names, types and numbers.
2. **The tool `protoc`** makes code from it, for Java, Python, Go or another language. Both programs are built with it.
3. **Program A** fills in an order and calls "encode". For each field that has a value, it writes the number and the value.
4. **The bytes travel**, over a network or into a file.
5. **Program B** calls "decode". It reads a number, looks it up on its card, and puts the value into the right place. A number that it doesn't know is stepped over and kept.

## Reference order

| Parameter | Value | Origin |
|---|---|---|
| The order | `ord_7Q2M9KX4`: 3 different things, 129.90 EUR, paid | **set** |
| As JSON, without spaces | 261 bytes, 188 with gzip | **calc**, `sizes.py` |
| As protobuf | 80 bytes, 96 with gzip | **calc**, `sizes.py` |
| How often it's read | 1,500 orders a second | **set** |
| Old card | fields 1 to 5 | **set** |
| New card | the same, and field 6: when the order was made | **set** |
| Wilma's telegram as bytes | 12 bytes, fields 1 to 5 | **calc**, `step2.py` |
| Version of protobuf that is quoted | 37.1 | its release page [[1]](#r1) |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. The order comes from Orchard, a fictional platform for online shops. Two things are as in the seed trade: field 4 is the price, 12990 cents, and field 6 came later than the others.

<a id="sc-05"></a>
## `SC-05` .proto Schemas
<!-- The Schema | The printed card | How to write the card for an order, and how a program uses it -->
The card is a text file. Each field has a type, a name and a number, and only the number ever travels.

```proto
syntax = "proto3";
import "google/protobuf/timestamp.proto";

message Order {
  string id = 1;
  OrderStatus status = 2;
  string currency = 3;
  int64 total = 4;                              // in cents
  repeated Item items = 5;                      // may be there many times
  google.protobuf.Timestamp created_at = 6;     // new this year
}

message Item {
  string sku = 1;                               // the shop's name for a product
  int32 quantity = 2;
  int64 unit_price = 3;                         // in cents
}

enum OrderStatus {
  ORDER_STATUS_UNSPECIFIED = 0;
  ORDER_STATUS_PENDING = 1;
  ORDER_STATUS_PAID = 2;
}
```

- `= 4` isn't a value. It's the line number of the field.
- **A card can lie inside a card**: each `Item` is a message of its own, and so is the time.
- **An enum** is the list on the back of the card: the message carries 2, and the list says that 2 means paid.
- **Numbers go from 1 to 536,870,911.** 19,000 to 19,999 belong to protobuf itself. Give 1 to 15 to the fields that are there most often: they cost one byte less than 16 to 2,047 [[2]](#r2).

`protoc --python_out=. order.proto` makes the Python code [[3]](#r3). Then a program writes `data = order.SerializeToString()`, and another one reads with `order.ParseFromString(data)`. This tool didn't run for this page. The programs here hold the same card as a Python table and make the bytes themselves, and [Build your own](#build-your-own) checks them against the bytes in Google's guide. What the compiler produces has its own page: [Code Generation from Contracts](../code-generation-from-contracts/README.md).

Sources: [[2]](#r2)[[3]](#r3)

<a id="wf-06"></a>
## `WF-06` Tags & Wire Types
<!-- The Wire Format | Bytes without spaces | How a reader finds the end of a field it has never seen -->
Joss knew where a word ends, because there was a space. A message has no spaces. So each field begins with a **tag** that says two things: which line it is, and **how to find its end**. The second part is called the wire type, and there are only six:

| Wire type | Name | How the reader finds the end | Used for |
|---:|---|---|---|
| 0 | VARINT, a number of flexible size | read until a byte below 128 | `int32`, `int64`, `sint32`, `sint64`, `uint32`, `uint64`, `bool`, `enum` |
| 1 | I64 | 8 bytes | `fixed64`, `sfixed64`, `double` |
| 2 | LEN | a length comes first, then that many bytes | text, `bytes`, a message inside, and lists of numbers written as one field ("packed") |
| 3, 4 | SGROUP, EGROUP | everything up to the matching end mark | groups: an old way to put fields inside a field, with a start mark and an end mark around them. New schemas don't use it |
| 5 | I32 | 4 bytes | `fixed32`, `sfixed32`, `float` |

The tag is one number: **field number × 8 + wire type**. For line 4 with a flexible number that's 4 × 8 + 0 = 32, in hex `20`. For line 5 with a length it's 5 × 8 + 2 = 42, in hex `2a`. Reading goes backward: 42 divided by 8 is 5, remainder 2.

Three bits of the tag go to the wire type. One byte has seven usable bits (the next topic shows why), so four are left for the number, and four bits end at 15. That's why fields 1 to 15 have a tag of one byte (**calc**).

**What a wire type doesn't say**: whether `65` is a price, a yes or a choice from a list. A reader without the card can step over every field and understands none of them.

Sources: [[4]](#r4)

<a id="wf-07"></a>
## `WF-07` Varints
<!-- The Wire Format |  | How 12990 becomes the two bytes be 65 -->
A number that takes only as many bytes as it needs is called a **varint**, short for a whole number (integer) of variable size. The idea: use seven bits of each byte for the number, and the eighth as a flag that says "another byte follows".

![12990 as 14 bits, split into two groups of seven. The lower group goes first and gets a 1 in front, which makes be. The upper group gets a 0 and makes 65](./figures/varint-bits.svg)
*Figure 9: The number is cut into groups of seven bits, and the lowest group goes first. The bit in front of each group says whether another byte follows.*

By hand, with a remainder and a division:

1. 12,990 ÷ 128 = 101, remainder 62. The remainder is the lowest group.
2. Something is left (101), so another byte follows: 62 + 128 = 190, in hex `be`.
3. 101 is below 128, so it's the last byte: 101 is `65` in hex.

Back: `be` is 190, which is 128 or more, so another byte follows. 190 − 128 = 62. Then `65` is 101, below 128, so the number ends here. 62 + 101 × 128 = 12,990.

With the tag, line 4 of the order is three bytes: `20 be 65`. In JSON, `"total":12990` takes 13.

**What it costs**: one bit in eight is a flag, so a full 64-bit number needs 10 bytes (64 ÷ 7 = 9.14) instead of 8. And the reader finds out only at each byte whether it goes on. [Decoder Cost](#lm-22) measures that.

Sources: [[4]](#r4)

<a id="wf-08"></a>
## `WF-08` Field Types
<!-- The Wire Format |  | Which of the many types of whole numbers to take -->
Protobuf has ten types for whole numbers, and they differ mostly in what they cost on the wire. The usual ones (`int32`, `int64`) are varints and take **as many bytes as the number needs**: 48 takes one byte, 12,990 takes two. `fixed32` always takes 4, and `fixed64` always 8.

![Steps for the bytes of a number from 1 to 10 billion. The varint climbs from 1 to 5 bytes. fixed32 stays at 4 and is crossed at 268 million, fixed64 stays at 8. The digits of JSON climb to 11](./figures/bytes-by-value.svg)
*Figure 10: Small numbers are cheap, large ones cost more than with a fixed size. From 268,435,456 on, 4 fixed bytes beat 5. The horizontal axis is in steps of ten times. Computed by sizes.py.*

| Your number | Type | Bytes on the wire | Why |
|---|---|---:|---|
| a count, a price, an ID that counts up | `int32`, `int64` | 1 to 5, 1 to 9 | most of them are small |
| often below zero: a change, a temperature | `sint32`, `sint64` | 1 to 5, 1 to 10 | -1 takes 1 byte. As `int32` or `int64` it takes 10 |
| usually above 268 million | `fixed32` | 4 | a flexible number needs 5 here |
| a random ID of 64 bits | `fixed64` | 8 | a flexible number needs 9 or 10 for nearly all of them |
| yes or no, a choice from a list | `bool`, `enum` | 1 for 0 to 127 | written like a small `int32` |

The first row holds for numbers from 0 up. All sizes are without the tag, the byte in front that names the field.

Why -1 is so expensive, and what the `sint` types do about it, stands in [Negative Numbers & ZigZag](#bd-15).

Why random IDs want 8 fixed bytes: 8 flexible bytes hold only the numbers below 2⁵⁶, because each byte gives up one bit. Of 256 random IDs, one is that small (2⁶⁴ ÷ 2⁵⁶ = 256, **calc**). The guide gives the same borders: take `fixed32` if values are often greater than 2²⁸, `fixed64` if they're often greater than 2⁵⁶ [[2]](#r2).

**When it's the wrong choice**: don't switch to `fixed32` for a field that already travels. That's another shape on the wire, and [Type Changes](#ms-20) shows what a reader makes of it.

Sources: [[2]](#r2)[[4]](#r4)

<a id="wf-09"></a>
## `WF-09` Length-Delimited Fields
<!-- The Wire Format |  | How text, lists and cards inside cards travel -->
A text can contain anything, so no end mark would be safe. The writer puts the length in front instead: "9 letters follow". The same form carries a whole message inside another one.

The first thing in the order is a mug, two pieces at 24.95:

| Bytes | Meaning |
|---|---|
| `2a` | field 5 (items), wire type 2: a length follows |
| `0d` | 13 bytes |
| `0a 06 4d 55 47 2d 30 31` | inside: field 1 (sku), 6 bytes, `MUG-01` |
| `10 02` | inside: field 2 (quantity), 2 |
| `18 bf 13` | inside: field 3 (unit_price), 63 + 19 × 128 = 2,495 |

The inside has 8 + 2 + 3 = 13 bytes, as the length says. Its field 1 has nothing to do with field 1 of the order: each card counts its own lines.

- **A list of messages** is simply the same field several times. The order has `2a` three times, once for each thing.
- **The length helps the reader and costs the writer.** Whoever isn't interested in this item reads two bytes, the tag and the length, and jumps over the other 13 at once. The writer has to know the length of the inside before it can write the outside, so it measures first and writes then, or it writes the inside into a second place and copies it.
- **The length itself is a varint**: one byte up to 127, two bytes up to 16,383.

Sources: [[4]](#r4)

<a id="ev-10"></a>
## `EV-10` Schema Changes
<!-- Changing the Card | Old and new side by side | What you may do to a card that is in use -->
Cards change while old ones are still in use: a phone app isn't updated by everybody, and a message in a file is read years later. The rules follow from one fact: **only the number and the wire type travel**.

| Change | Old reader, new message | New reader, old message | Allowed? |
|---|---|---|---|
| add a field with a new number | steps over it and keeps it | sees that it's missing | yes |
| remove a field, reserve its number | sees that it's missing | steps over it | yes, once no program needs it anymore |
| give a field another name | sees no difference | sees no difference | yes for the bytes. JSON made from the message has names, and changes |
| give a field another number | sees the old field missing | the same | no. That's removing one and adding another |
| change the type | depends on the pair | depends on the pair | nearly never, see [Type Changes](#ms-20) |
| use a number again | a wrong value, a missing field or an error, depending on the two types | the same | never |
| add a value to an enum (proto3) | keeps the number, which has no name on its card | sees the values it knows | yes, if every program has an answer for a value that it doesn't know |
| remove a value from an enum, reserve its number | keeps on sending it | keeps the number, without a name | only with `reserved`, as for fields |
| turn one number into a list | a packed list has another wire type: the field is missing | works | no, for numbers |
| move a field into a `oneof` that exists | may drop another field of the group | the same | no |

```mermaid
sequenceDiagram
    participant A as Shop<br/>(new card)
    participant J as Relay<br/>(old card, Joss)
    participant B as Warehouse<br/>(new card)
    A->>J: fields 1 to 5,<br/>and 32 06 08 ... (field 6)
    Note over J: 6 isn't on my card.<br/>Wire type 2:<br/>6 bytes to skip.<br/>Keep all 8 bytes.
    J->>B: fields 1 to 5,<br/>and 32 06 08 ... unchanged
    Note over B: field 6 = created_at
```
*Figure 11: The program in the middle was built before field 6 existed. It passes on 8 bytes that it can't name.*

**A field that has to be there** can't be removed safely. The older proto2 had the word `required`: a reader refused a message without that field, so a single old program in the chain refused every message from a newer one. proto3 has no `required`, and the advice for proto2 is not to add any [[6]](#r6). In the seed trade it's a clerk who throws away each telegram without a line 5.

Two forms look special on the card and aren't on the wire. A **`oneof`** is a group of fields of which only one may be set. Its fields travel like any others, and if two arrive, the last one counts. A **map**, a table of keys and values, travels as a list of small messages with the key in field 1 and the value in field 2 [[2]](#r2).

The promise to pass on what one doesn't know ends where the bytes end. If the program in the middle turns the message into JSON, or copies field by field into a new message, unknown fields are lost. The guide names both cases [[2]](#r2).

"Sees that it's missing" is a decision that your program has to make: what does an order without a time mean? The promises around it, and how long to keep them, belong to [Backward Compatibility](../../contract-design/backward-compatibility/README.md).

Sources: [[2]](#r2)[[6]](#r6)

<a id="ev-11"></a>
## `EV-11` Reserved Numbers
<!-- Changing the Card |  | How to cross out a line so that a tool refuses to use it again -->
A crossed-out line works only if somebody looks at it. In a `.proto` file the compiler looks, and refuses to build a card that uses a reserved number.

```proto
message SeedOrder {
  reserved 5;                 // was: station
  reserved "station";         // the name too, because JSON uses names
  int64 order = 1;
  int64 seed = 2;
  int64 sacks = 3;
  int64 price = 4;
  int64 deliver_before = 6;
  int64 fertilizer = 7;       // a new number, not the free 5
}
```

**What this prevents.** Wilma's case is the worst kind of reuse because it's silent: station and fertilizer are both whole numbers, so 48 fits both. If the new field were a text, its wire type would differ, and the reader would find the field missing instead.

Protobuf follows the rule itself. Its compiler uses a card of its own, `descriptor.proto`, which lists what a `.proto` file can contain. It has this line [[5]](#r5):

```proto
  reserved 42;  // removed php_generic_services
```

**The list on the back of the card needs the same care.** The values of an enum are numbers on the wire too. If 2 stops meaning "paid" and later means "refunded", every old paid order reads as refunded. Inside the enum, `reserved 2;` and `reserved "ORDER_STATUS_PAID";` prevent it [[2]](#r2).

**Order of steps for removing a field**

1. Stop reading it, in all programs.
2. Stop writing it, in all programs.
3. Delete the line and add `reserved` with number and name, in the same change.

The number stays reserved for good. Google's advice is that a number that was ever live isn't used again, because old messages may lie in a log somewhere, and old code may still run on another server [[6]](#r6).

**What `reserved` can't see**: somebody who deletes the line and forgets to reserve it. Then the next person finds a free 5. A check that compares the new card with the last one catches this. [Exercise 4](#by-31) builds one, and [Breaking-Change Checks](../breaking-change-checks/README.md) shows the real ones.

Sources: [[2]](#r2)[[5]](#r5)[[6]](#r6)

<a id="co-12"></a>
## `CO-12` Message Size
<!-- Costs & Choices | What it saves, and when to leave it | How much smaller a message gets, and when gzip gets there too -->
In the JSON of the order the names take 144 of 261 bytes. In protobuf the tags take 18. That's most of the difference.

![Two pairs of bar groups. One order: JSON 261 bytes, JSON with gzip 188, protobuf 80, protobuf with gzip 96. 100 orders in one message: 26,210, 3,007, 8,278 and 2,733 bytes](./figures/sizes.svg)
*Figure 12: For one small message protobuf is far ahead. In a list of 100 orders for the same three products, gzip finds the repetition itself, and the two end up 9 % apart. Computed by sizes.py.*

```text
$ python3 sizes.py order
one order: JSON 261, with gzip 188, protobuf 80, with gzip 96
100 orders: JSON 26210, with gzip 3007, protobuf 8278, with gzip 2733
names in the JSON of one order: 144 bytes, tags in protobuf: 18 bytes
```

- **One order**: 80 bytes against 188 of the zipped JSON. gzip makes the small binary message larger: it finds only 2 bytes to save, and its own frame costs 18.
- **100 orders in one answer, all for the same three products**: 2,733 against 3,007 bytes, once both are zipped. That's a kind case for gzip. The more your texts differ, the less it finds, in both formats.
- **What it saves here**: 1,500 orders a second × (261 − 80) bytes = 271,500 bytes a second, 23.5 GB a day (**calc**, without the headers around the message). Against zipped JSON it's 1,500 × (188 − 80) = 162,000 bytes a second, 14 GB a day.
- **Text doesn't shrink.** A product description of 5,000 letters takes 5,000 bytes in both.

[Apache Avro](../../../data-engineering/serialization-formats/apache-avro/README.md), a format for large data files, goes one step further and leaves out the numbers too:

| | JSON | Protocol Buffers | Apache Avro |
|---|---|---|---|
| Travels with each value | its name | its number and wire type | nothing |
| Reader without the card | can read it | can step through it, without names | can't even find the borders |
| Card needed to read | none | any version, if the rules were kept | the one it was written with |
| Take it for | public APIs, browsers, files that people open | calls between your own programs, messages that live long | large files with millions of equal rows |

**When JSON is the better choice**: when strangers call you, when people read the messages while searching for a mistake, or when a message is mostly text. A shared card is a cost: both sides need it, and a tool that builds it.

Sources: [[4]](#r4)[[7]](#r7)

You know now how one field is written, and what may change. What does a reader do, byte by byte, when it meets a field that didn't exist when it was built, and what if the bytes were written by somebody who wants to break it?

# Level 3: Under the hood
The same order, one byte at a time: first in slow motion, then whole, then with all the ways in which bytes can lie.

| Limit | Value | Where it comes from |
|---|---|---|
| Longest varint | 10 bytes | 64 bits ÷ 7 bits, rounded up (**calc**) |
| Largest field number | 536,870,911 = 2²⁹ − 1 | 32 bits for the tag, 3 of them for the wire type [[2]](#r2) |
| Longest text or inner message | 2 GB | the length is read as an `int32` [[4]](#r4) |
| Messages inside messages, Java 37.1 | 100 by default | `defaultRecursionLimit` [[8]](#r8) |
| Machine of the measurement | Apple M1 Max at 2.44 GHz, 1 cycle = 0.41 ns | low-power mode, measured |

<a id="bd-13"></a>
## `BD-13` Unknown Field in Slow Motion
<!-- Byte by Byte | Joss at work | What an old reader does with 20 be 65, and with a field it never heard of -->
This is Joss with two lines: `4:12990`, which he knows, and a line 6, which he doesn't. In this order, field 6 is the time at which it was made. A program built with last year's card has the order in front of it. It reads field 4 at bytes 21 to 23, and later it meets field 6 at bytes 72 to 79, the last eight of the message.

![Animated. Twelve bytes in a row. A reader goes over 20, be, 65 and writes total 12990, then over 32 and 06, finds no line 6, jumps over six bytes and keeps all eight](./figures/slow-motion.svg)
*Figure 13: For field 4 the old card gives a name. For field 6 it gives nothing, and the wire type is enough to find the end. The times add up measured values of bench.py.*

| Time | Byte | What the reader does | In the seed trade |
|---:|---|---|---|
| 0 ns | 21: `20` | reads the tag: 32 = 4 × 8 + 0. Field 4, a varint | Joss sees "4:" |
| 1.2 ns | | looks at the card: field 4 is `total` | line 4, the price |
| 1.2 ns | 22: `be` | 190 is 128 or more: keep 62, go on | |
| 1.2 ns | 23: `65` | 101 is below 128: the end. 62 + 101 × 128 = 12,990 | "12990", and a space |
| 3.7 ns | | writes `total = 12990` | he fills in the slip |
| | 24 to 71 | the three items, field 5 | |
| 0 ns | 72: `32` | reads the tag: 50 = 6 × 8 + 2. Field 6, a length follows | Joss sees "6:" |
| 1.2 ns | | looks at the card: there's no 6 | his card ends at 5 |
| 1.2 ns | 73: `06` | reads the length: 6 bytes | he looks for the space |
| 2.5 ns | 74 to 79 | adds 6 to its position, without looking at the bytes | he steps over it |
| 2.5 ns | 72 to 79 | keeps all 8 bytes as they came | he copies line 6 onto the slip |

The clock starts again at each of the two fields. A varint of one byte took 1.23 ns and one of two bytes 2.45 ns ([Decoder Cost](#lm-22)). Looking at the card and copying are left out, because they weren't measured alone.

The step that matters is the one at 2.5 ns. The reader has no idea that the six bytes are a time. It needed the 3 bits of the wire type and one length.

Sources: [[4]](#r4)

<a id="bd-14"></a>
## `BD-14` Annotated Message Dump
<!-- Byte by Byte |  | Every one of the 80 bytes, with its owner -->
A message has no beginning and no end, no version and no name of its card. It's fields in a row, and that's all. This is the whole order:

```text
$ python3 step2.py
Wilma's telegram, 12 bytes: 08 b1 06 10 0c 18 14 20 be 65 28 30
the order, 80 bytes:
  0  0a 0c 6f 72 64 5f 37 51 32 4d 39 4b 58 34 10 02
 16  1a 03 45 55 52 20 be 65 2a 0d 0a 06 4d 55 47 2d
 32  30 31 10 02 18 bf 13 2a 10 0a 09 54 45 41 50 4f
 48  54 2d 30 33 10 01 18 e4 32 2a 0d 0a 06 54 45 41
 64  2d 31 32 10 01 18 dc 0b 32 06 08 dd d3 d4 cd 06
```

![The 80 bytes in rows of 16, colored by field: id 14 bytes, status 2, currency 5, total 3, three items with 15, 18 and 15, created_at 8](./figures/dump.svg)
*Figure 14: 62 of the 80 bytes are the order's name and the three items. The price, with everything it needs, takes three.*

| Bytes | Hex | Field | Value |
|---|---|---|---|
| 0 to 13 | `0a 0c` + 12 | 1, length 12 | `ord_7Q2M9KX4` |
| 14, 15 | `10 02` | 2, varint | 2 = paid |
| 16 to 20 | `1a 03 45 55 52` | 3, length 3 | `EUR` |
| 21 to 23 | `20 be 65` | 4, varint | 12,990 |
| 24 to 38 | `2a 0d` + 13 | 5, length 13 | 2 × `MUG-01` at 24.95 |
| 39 to 56 | `2a 10` + 16 | 5, length 16 | 1 × `TEAPOT-03` at 65.00 |
| 57 to 71 | `2a 0d` + 13 | 5, length 13 | 1 × `TEA-12` at 15.00 |
| 72 to 79 | `32 06 08 dd d3 d4 cd 06` | 6, length 6 | inside: field 1, 1,773,480,413 seconds since January 1, 1970 = March 14, 2026, 09:26:53 UTC |

14 + 2 + 5 + 3 + 15 + 18 + 15 + 8 = 80. The prices agree too: 2 × 2,495 + 6,500 + 1,500 = 12,990.

The time can be read by hand with the rule of [Varints](#wf-07): `dd d3 d4 cd 06` are 93, 83, 84, 77 and 6 after the flags are gone, and 93 + 83 × 128 + 84 × 128² + 77 × 128³ + 6 × 128⁴ = 1,773,480,413.

The programs here write status and quantity as `int64`, and the `.proto` file says `enum` and `int32`. For small numbers from 0 up the bytes are the same.

**Line 5, used twice.** Wilma's telegram is the first line of the output, 12 bytes: `08 b1 06` is order 817, `10 0c` seed 12, `18 14` 20 sacks, `20 be 65` the price, and `28 30` field 5 with 48. On her card that's Millbrook station. On the card where line 5 was used again, the same two bytes are 48 sacks of fertilizer. No byte of the 12 says which card is meant.

![The two bytes 28 30 in the middle, and three cards that read them. The old card: station 48, Millbrook. The card with line 5 used again: 48 sacks of fertilizer. The card with line 5 reserved: unknown, kept](./figures/two-bytes.svg)
*Figure 15: The same two bytes on three cards. Only the third one can't be wrong.*

**The other way is to reserve room.** The boxes on this form are numbered too, and each answer has a fixed number of them:

![A printed form with the title Visitor's Permit. Its questions are numbered from 1 to 17, and the small boxes for the coded answers are numbered from 1 to 80](./figures/numbered-form.jpg)
*Figure 16: A form for visitors of the forests in the USA, 1991. The questions have numbers from 1 to 17, and the boxes for the codes run from 1 to 80. Question 10, the number of people, always has the two boxes 26 and 27. Photo: United States Forest Service, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Visitor_permit_%28United_States_Forest_Service_FSM_2323%29_%C2%B7_blank_form_1991_%E2%80%94_scanned_by_Mattes_2025.jpg). Scaled down.*

With fixed places nothing has to be said about which field it is: box 26 is always the people. The price is that an empty answer takes its room all the same, a group of 100 doesn't fit, and a new question in the middle moves every box behind it. Tags pay one byte per field to be free of all three.

Sources: [[4]](#r4)

<a id="bd-15"></a>
## `BD-15` Negative Numbers & ZigZag
<!-- Byte by Byte |  | Why -1 takes ten bytes, and how sint gets it down to one -->
A varint is short when the number is small, and to a computer -1 isn't small. Inside, a negative number is a 64-bit pattern that begins with ones ([Bit Manipulation](../../../data-structures-algorithms/math-bits/bit-manipulation/README.md) shows why). -1 is 64 ones, and 64 bits in groups of seven are ten bytes:

```
-1 as int32 or int64:   ff ff ff ff ff ff ff ff ff 01
-1 as sint32 or sint64: 01
```

An `int32` takes ten bytes as well. The writer widens it to 64 bits first, so that a reader whose card says `int64` gets the same -1.

`sint32` and `sint64` renumber the values before they write them, in a zigzag around zero:

| Value | 0 | -1 | 1 | -2 | 2 | -500 | 12,990 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Written as | 0 | 1 | 2 | 3 | 4 | 999 | 25,980 |

In code it's `(n << 1) ^ (n >> 63)`: shift everything up by one bit, and flip all bits if the number was negative.

- **It costs one bit.** From 0 up, every number takes twice its value. 64 to 127 needs two bytes as `sint32` and one as `int32`.
- **It isn't visible on the wire.** Both are wire type 0. A reader with the wrong one of the two gets a wrong number and no error: [Type Changes](#ms-20).

Sources: [[4]](#r4)

<a id="bd-16"></a>
## `BD-16` Packed Repeated Fields
<!-- Byte by Byte |  | How a list of 100 small numbers loses 98 bytes -->
A list of messages repeats its tag for each one. For a list of small numbers that doubles the size: every sack count of one byte has a tag of one byte in front. So a list of numbers is written as **one** field with one length:

```
one by one:  18 05 18 07 18 09           three tags
packed:      1a 03 05 07 09              one tag (field 3, wire type 2), one length
```

For 100 numbers below 128 that's 200 bytes against 1 + 1 + 100 = 102 (**calc**, and [exercise 2](#by-31) prints it).

- **It's the default** for lists of numbers in proto3 and since edition 2023, the newer way of naming the version of a card. Text and messages can't be packed, because nothing would mark where one ends.
- **A reader has to accept both forms**, whatever its own card says, and even both forms mixed in one message. The guide demands it, so switching is safe in both directions.
- **It isn't sorted and has no index.** To get the 80th number, a reader goes through the 79 before it. A list of `fixed32` is different: number 80 begins at byte 79 × 4.

Sources: [[4]](#r4)[[2]](#r2)

<a id="ms-17"></a>
## `MS-17` Field Presence
<!-- What Bytes Mean | Same bytes, other meaning | How a price of zero and no price came to look the same -->
Mr. Tanaka can tell an empty line from a line with a zero. A plain proto3 field can't:

```text
$ python3 meaning.py absent
plain field, total = 0            (no bytes)
plain field, never set            (no bytes)
optional field, total = 0         20 00
optional field, never set         (no bytes)
```

A field without `optional` isn't written when it holds zero, an empty text or `false`. That saves two bytes, and the reader can't tell "the price is 0" from "nobody set a price". For an update it's worse: "set the discount to 0" arrives as an empty message, and nothing changes.

With the word `optional` in front of the type, the program remembers whether the field was set, and writes the zero: `20 00`. The guide recommends `optional` for all basic types today, and in the editions this is the default [[9]](#r9).

| You need | Take |
|---|---|
| a zero that differs from "not said" | `optional int64 total = 4;` |
| a field in which zero and "not said" mean the same, such as a counter | either, the plain one saves two bytes |
| to change some fields of a record | `optional`, or a list of the field names that are meant (a field mask) |

Fields that hold a message always know whether they're there. So `created_at` was never in doubt.

**The change itself is safe for the bytes.** Old readers already understand `20 00`. What changes is what your program sees.

Sources: [[9]](#r9)

<a id="ms-18"></a>
## `MS-18` Message Merging
<!-- What Bytes Mean |  | What happens if a field that may be there once comes twice -->
Because a message has no beginning and no end, two messages in a row are one valid message. The rules say what comes out:

```text
$ python3 meaning.py merge
total                             9990
tags                              ['gift', 'fragile']
address                           {'street': 'Dock Road 1', 'city': 'Graz'}
```

The first message had `total` 12990, the tag `gift` and an address in Mill Lane 4, Graz. The second had 9990, `fragile`, and only a street.

- **A number or a text**: the last one wins.
- **A list**: both parts, one after the other.
- **A message inside**: merged field by field. The street is new and the city is old. Nobody ever lived at Dock Road 1 in Graz.

This is meant as a feature: a writer can append a correction to a message without reading it. It becomes a fault when two different orders end up in one file without a length between them. A file with many messages needs a frame of its own, for example each length in front as a varint. gRPC puts [a frame around each message](../../request-response-styles/grpc/README.md) too.

Sources: [[4]](#r4)

<a id="ms-19"></a>
## `MS-19` Non-Canonical Encoding
<!-- What Bytes Mean |  | Why two equal orders can have different fingerprints -->
The same order can be written in many ways, and all of them are correct. So the hash of the bytes, a short fingerprint made from them, isn't a fingerprint of the order:

```text
$ python3 meaning.py hash
fields in order                   80 bytes, SHA-256 e8bc800e50c5
field 6 first                     80 bytes, SHA-256 72449bc30c10
status 2 written as 82 00         81 bytes, SHA-256 09fa60bef943
```

All three decode to the same order. In the second one, field 6 comes first: a reader has to accept any order of fields. In the third one, the status 2 is written with a needless second byte, `82 00`: 2 + 0 × 128. The writers of protobuf don't produce that one, and their readers accept it.

You don't need an attacker for this. The documentation says that the bytes for equal data can change with a new version of the library, another build of your program, or a changed schema, and that unknown fields make a stable form impossible: a reader can't know whether an unknown field of wire type 2 holds a text or a message, whose inside would have to be sorted too [[10]](#r10).

| You want | Don't | Do |
|---|---|---|
| to see whether two orders are equal | compare bytes | compare the decoded fields |
| a key for a cache or for [Idempotency](../../correctness-patterns/idempotency/README.md) | hash the message | hash the fields that you name, in an order that you choose ([exercise 3](#by-31)) |
| to sign a message | sign, decode, encode again, check | keep the signed bytes, and pass on those |

Sources: [[10]](#r10)

<a id="ms-20"></a>
## `MS-20` Type Changes
<!-- What Bytes Mean |  | Which changes of a type lose data without an error -->
Only the wire type travels, not the declared type. If two types share it, the reader takes the bytes and gives them its own meaning. The program wrote field 4 with one type and read it with another:

```text
$ python3 meaning.py types
written as  read as          written                        read
int64       int32             12,990                      12,990
int64       int32      3,000,000,000              -1,294,967,296
int64       sint64            12,990                       6,495
int64       sint64             2,495                      -1,248
sint64      int64             12,990                      25,980
int64       sint64                -1  -9,223,372,036,854,775,808
int64       fixed64           12,990                     missing
```

Row by row, with what went wrong:

| Written as, read as | What happened |
|---|---|
| `int64`, `int32` | fine as long as the value fits. 3,000,000,000 needs 32 bits and a sign, so the reader gets a negative price |
| `int64`, `sint64` | the price is taken for a zigzag number. An even one is read as **exactly half**, 12,990 as 6,495, and nothing looks broken. An odd one turns negative: 2,495 becomes -1,248 |
| `sint64`, `int64` | the same mistake backward: twice the price, for numbers from 0 up |
| `int64`, `sint64` with -1 | the smallest number there is |
| `int64`, `fixed64` | another wire type. The reader keeps it as an unknown field, and the price is missing. Go's library does the same: a wire type that doesn't match puts the field among the unknown ones, and is no error [[20]](#r20) |

The guide sorts the pairs [[2]](#r2). `int32`, `int64`, `uint32`, `uint64` and `bool` can replace each other, and values that don't fit are cut. `sint32` and `sint64` go together, but with none of the others. `fixed32` goes with `sfixed32`, and `fixed64` with `sfixed64`. Text and `bytes` go together if the bytes are valid text (UTF-8). The guides for proto3 and for the editions have the same list.

**Compatible isn't harmless.** All readers have to be updated before the first writer sends a value that the old type can't hold. The guide advises against even these changes once a card is published outside of your organization, because you can't know when the last reader has the new one [[2]](#r2).

**The safe way to change a type** is a new field with a new number. Write both for a while, move the readers, then reserve the old one. [Expand & Contract](../../../system-design/system-evolution/expand-contract/README.md) is the name of this pattern.

Sources: [[2]](#r2)[[20]](#r20)

<a id="lm-21"></a>
## `LM-21` Malformed Messages
<!-- Bytes That Lie | Input from strangers | What a reader has to refuse, and what it can't notice -->
The apprentice reads what Wilma wrote. A server reads what anybody sends. Each part of the format is a claim (this many bytes follow, another byte follows, a group ends later), and each claim can be false. Two readers from [Build your own](#build-your-own) get the same 14 broken messages. Step 3 trusts them, step 4 checks:

```text
$ python3 step4.py
cut in a varint               step 3 refuses: index out of range            step 4 refuses: cut in the middle of a varint
a varint of 11 bytes          step 3 reads {'total': 0}                     step 4 refuses: varint longer than 10 bytes
a length that lies            step 3 reads {'id': 'a'}                      step 4 refuses: needs 5 bytes, 1 are left
field number 0                step 3 reads {'?': b'\x00\x01'}               step 4 refuses: field number 0
wire type 6                   step 3 refuses: wire type 6                   step 4 refuses: wire type 6
wire type 7                   step 3 refuses: wire type 7                   step 4 refuses: wire type 7
fixed32 cut short             step 3 reads {'?': b'=\x01\x02'}              step 4 refuses: needs 4 bytes, 2 are left
fixed64 cut short             step 3 reads {'?': b'9\x01\x02\x03\x04'}      step 4 refuses: needs 8 bytes, 4 are left
a group without an end        step 3 refuses: wire type 3                   step 4 refuses: cut in the middle of a varint
a group that ends as another  step 3 refuses: wire type 3                   step 4 refuses: group 7 ends as 8
an end without a group        step 3 refuses: wire type 4                   step 4 refuses: wire type 4
text that isn't UTF-8         step 3 refuses: byte 0xff in position 0       step 4 refuses: byte 0xff in position 0
50,000 groups in groups       step 3 refuses: wire type 3                   step 4 refuses: nested deeper than 100
600,000 unknown fields        step 3 reads {'?': b'8\x018\x018\x018\x018\   step 4 refuses: longer than 1,000,000 bytes
```

- **The length that lies** is the dangerous one. `0a 05 61` promises 5 letters and brings one. In Python the careless reader returns a short text. In C the same mistake reads memory behind the message, which may hold somebody else's data.
- **A length of 2 GB** in a message of 10 bytes must not reserve 2 GB. Compare it with what's left before you reserve anything.
- **50,000 groups in groups** cost the sender 50,000 bytes. [CVE-2024-7254](#rc-25) is this message.
- **600,000 unknown fields** are all valid, and they're still work. Limit the size of a message before you read it, and take care that the work grows only in line with the size. A reader that put the unknown bytes together again after each field would copy all the earlier ones every time, and twice the message would take four times the work. Step 3 adds each piece to the end of one buffer that grows. That has to hold inside too: a sender can repeat field 6 a hundred thousand times with one unknown field in each, and all of them are merged into one message.

Google's Java reader makes these checks too. This is its loop for a varint, at version 37.1 [[8]](#r8):

```java
long readRawVarint64SlowPath() throws IOException {
  long result = 0;
  for (int shift = 0; shift < 64; shift += 7) {
    final byte b = readRawByte();
    result |= (long) (b & 0x7F) << shift;
    if ((b & 0x80) == 0) {
      return result;
    }
  }
  throw InvalidProtocolBufferException.malformedVarint();
}
```

`shift < 64` allows ten rounds (0, 7, ... 63), and the eleventh byte is an error. `readTag` in the same file refuses field number 0, and `skipField` refuses wire types 6 and 7.

**What no reader can notice**: a message that was cut exactly between two fields.

```text
$ python3 break_it.py cut
80 ways to cut 80 bytes, 8 are read without an error: [0, 14, 16, 21, 24, 39, 57, 72]
the first 57 bytes: total 12990, items ['MUG-01', 'TEAPOT-03']
```

Of the 80 ways to lose the end of this message, 8 look perfect, among them the empty message. The one with 57 bytes has the full price and only two of the three things. So whatever carries the message has to say how long it is, as gRPC and HTTP do, and the program should check what belongs together: here the items add up to 11,490 and not to 12,990.

Sources: [[4]](#r4)[[8]](#r8)

<a id="lm-22"></a>
## `LM-22` Decoder Cost
<!-- Bytes That Lie |  | What a varint costs in nanoseconds, and why mixed sizes are the slowest -->
A processor works ahead: it guesses how each "if" will turn out ([Branch Prediction](../../../hardware-silicon/cpu-execution/branch-prediction/README.md)). In a varint every byte ends with such a question: does another one follow? `bench.py` compiles `bench.c` and reads about a million varints with this function. Its first line in the loop is the check that a stranger's message needs:

```c
static inline const uint8_t *varint(const uint8_t *p, const uint8_t *end, uint64_t *out) {
    uint64_t v = 0;
    for (int shift = 0; shift < 70; shift += 7) {
        if (p == end) return NULL;                       // the check that a stranger's message needs
        uint8_t b = *p++;
        v |= (uint64_t)(b & 127) << shift;
        if (b < 128) { *out = v; return p; }
    }
    return NULL;
}
```

```text
$ python3 bench.py
varints, all of 1 byte           1.23 ns
varints, all of 2 bytes          2.45 ns
varints, all of 5 bytes          3.98 ns
varints, all of 10 bytes         7.44 ns
varints, 1 or 2 bytes, mixed     5.39 ns
varints, 1 to 5 bytes, mixed     8.79 ns
fixed32, always 4 bytes          0.50 ns
the whole order, 18 fields      49.4 ns
1 or 2 bytes: mean 1.84 ns, extra 3.55 ns, so one wrong guess costs 7.1 ns = 17 cycles at 2.44 GHz
```

![Bars for the time per number: fixed32 half a nanosecond, varints of 1 byte 1.2, of 2 bytes 2.4, 1 or 2 mixed 5.4, 1 to 5 mixed 8.8](./figures/decoder-cost.svg)
*Figure 17: Numbers of 1 or 2 bytes in random order take longer than numbers of 5 bytes that all look alike. The guess fails, not the arithmetic. Measured by bench.py on an Apple M1 Max.*

- **Mixed sizes are the expensive case.** If 1 and 2 bytes simply took their mean, it would be 1.84 ns. Measured were 5.39. The extra 3.55 ns are the wrong guesses: with two sizes in random order every second one is wrong, so one costs twice that, about 17 cycles (**calc**, last line).
- **`fixed32` has no question to ask**: 0.50 ns.
- **The whole order**, 18 fields with those inside the items, takes 49.4 ns. This only walks over the bytes. A real reader also makes objects, reserves memory for them and copies the text into it [[11]](#r11). That comes on top, and it wasn't measured here.

Real messages lie between the rows: the same card gives similar sizes each time, so the guesses get better. At Google, 9.6 % of all processor cycles in its servers went into protobuf, says a paper of 2021 that counts everything done with messages. 56 % of the messages had 32 bytes or less [[11]](#r11).

Sources: [[11]](#r11)

<a id="rc-23"></a>
## `RC-23` proto3 & the Lost Fields, 2015-2017
<!-- Real Cases | What happened to others | How Protocol Buffers threw unknown fields away, and took it back -->
**What people saw.** With proto3, the new version of the language, a program in the middle lost each field that it didn't know. A user described it in August 2016: A sends data to B, B reads a few fields and passes the message on to C. If a new field is missing at C, C can't tell whether A left it at its default or whether B is out of date and lost it. Another one ran a program that passed calls on to many services, and had to update that program first whenever one of the services got a new field [[12]](#r12).

**What happened inside.** Previews of proto3 already dropped them: the question that opened the thread is from April 2015 and says that they "have been removed from proto3" [[19]](#r19). Version 3.0.0, the first full release, names it in one line of its notes: "Removal of unknown fields" [[13]](#r13). For the order of this page, a relay with the old card gets 80 bytes and passes on 72. The 8 bytes of field 6 are gone, and there's no error.

**Why it was decided.** A developer of protobuf explained that each language should be free to choose. That made the implementations simpler, and allowed messages that work like a plain structure of the language. The ones for C++ and Java chose to drop [[12]](#r12).

![A line of time from April 2015 to November 2017 with five events: previews already drop unknown fields, version 3.0.0 drops them too, the team plans to bring them back, 3.4.0 can keep them, 3.5.0 keeps them by default](./figures/unknown-timeline.svg)
*Figure 18: Two and a half years from the first question to the new default.*

**What was changed.** Version 3.5.0, on November 13, 2017, keeps unknown fields by default in most languages [[14]](#r14), and in December the team wrote that the rest would follow within 3.5.x [[12]](#r12). Whoever relied on the dropping, for example to keep unexpected data out, now has to call it by name: `DiscardUnknownFields()` in C++, a special parser in Java.

**The rule**: "optional to keep" means "sometimes lost". A promise that a chain depends on has to hold in every link. How many users lost data is not public: the thread tells of extra work and of teams that stayed with the older proto2, and has no count.

**How long it lasted.** From the first full release to the repair, July 28, 2016 to November 13, 2017, it's 15 and a half months. Counted from the question of April 7, 2015, when the previews already did it, it's 31 months.

In the seed trade: for more than two and a half years Joss was told to leave out what isn't on his card.

Sources: [[12]](#r12)[[13]](#r13)[[14]](#r14)[[19]](#r19)

<a id="rc-24"></a>
## `RC-24` LinkedIn Leaves JSON, 2023
<!-- Real Cases |  | How a company with 50,000 endpoints gave numbers to names that had none -->
**What people saw.** LinkedIn's programs talked JSON with each other, over more than 50,000 endpoints (addresses that a program can call). The company names two troubles: the messages were long, and turning them into text and back took time. gzip saved bytes and cost processor time instead [[15]](#r15).

**What stood in the way.** Their own schemas had names and types, and **no field numbers**. Somebody would have had to number the fields of 50,000 endpoints. So they let the programs do it, in two ways:

```mermaid
flowchart TB
    S["Schemas with names,<br/>no numbers"] --> T1["Server makes a table<br/>at each start"]
    S --> T2["Build makes a table,<br/>only ever adds at the end"]
    T1 -->|"other servers ask for it<br/>and keep it"| C1["Program to program"]
    T2 -->|"built into the app"| C2["Phone app and website"]
```
*Figure 19: Between servers, each new version of a service may number its table anew, because clients ask for it. An app on a phone keeps the table it was built with, so that one only grows.*

- **Between servers** each service makes its table (name to number) when it starts, always in the same order. A client asks for the table once and keeps it. **Our reading**: such a kept table is good for one version of the service only, or it's line 5 again. How a client notices that its table is out of date isn't in the post.
- **For apps and the website** the table comes from the build, in "append only" mode: new names go to the end, and old ones are not removed. That's the rule of this page, held by a tool and not by people [[15]](#r15).

**What came out**, in the company's words and units:

| Number | What it counts |
|---|---|
| + 6.25 % | throughput, the work that one server gets done, on average over all services, from protobuf in the answers |
| + 1.77 % | the same, from protobuf in the requests |
| up to 60 % | less waiting time, for services with **large** messages |
| none | services that got measurably worse than with JSON |

The first two rows add up to about 8 %, and the post's introduction names "8% improvement in resource utilization". **Our reading**: that's their sum. The 60 % is waiting time, and only for services with large messages. The 6.25 % is work per server, and an average. What a typical service got isn't in the post, and how large "large" is isn't either. The switch was made by configuration, one client after another, so that a mistake could be taken back.

In the seed trade: a new numbering is fine if everybody can see with which card a telegram was written, and can ask for that card. For a card that lies in a kitchen drawer, only new lines at the end are safe.

Sources: [[15]](#r15)

<a id="rc-25"></a>
## `RC-25` CVE-2024-7254: Groups in Groups
<!-- Real Cases |  | How a message of one repeated byte ends a Java program -->
**What people saw.** On September 18, 2024, Google published a warning for its Java library: a message made for the purpose can end the program with a stack overflow. Alexis Challande of the company Trail of Bits had reported it. The severity was 8.7 of 10. Whether anybody used it before isn't said there [[16]](#r16).

**What happened inside.** A program that finds a message inside a message calls itself for the inner one, and each call takes a piece of a memory area of limited size, the stack. The Java reader had a limit for depth. According to the warning, nested **groups** (wire type 3) had no limit in three cases: as unknown fields in the Lite library, as unknown fields in `DiscardUnknownFieldsParser`, which is the special parser of the [last case but one](#rc-23), and against map fields.

![Left, a message of the byte 3b again and again. Right, a stack of calls that grows by one with each byte. At 100 stands a line: a reader with a limit stops here. Without it the stack reaches its end](./figures/groups.svg)
*Figure 20: Each byte `3b` says "a group begins" (7 × 8 + 3 = 59). The sender pays one byte per level, the reader pays a call.*

**The cause**, in the words of the warning: "unbounded recursions that can be abused by an attacker". **Our reading**: a limit was checked on one way into the reader and not on every way. New schemas don't use groups, and every reader still has to know how to skip them.

**What was changed.** Versions 3.25.5, 4.27.5 and 4.28.2 have the repair. In version 37.1 the code counts both kinds together: `messageDepth + groupDepth >= recursionLimit` [[8]](#r8).

**It came back in other languages.** Messages nested without a limit were reported for the pure Python form of the Python library (CVE-2025-4565, June 2025) [[17]](#r17), and deep recursion, among other things, for the PHP library (CVE-2026-6409, March 2026) [[18]](#r18). If you accept protobuf from strangers, look at the project's current list of warnings, not at one number.

**The rule**: a limit belongs in the one place that every way passes through. The reader of step 4 has it in `check_depth`, which is called for messages and for groups.

In the seed trade: "open the envelope, inside is an envelope". Joss needs a rule for when to stop, and it also has to hold for envelopes that aren't for him.

Sources: [[8]](#r8)[[16]](#r16)[[17]](#r17)[[18]](#r18)

# Build your own
A writer and a reader for the format of this page, in Python 3.9 or later, with nothing to install. Four steps, then you break it. Put all files into one folder.

<a id="by-26"></a>
## `BY-26` Tag & Varint
<!-- Build Your Own | Four steps | One line of the card as bytes, and back -->
The smallest thing that works writes line 4 with the value 12990, and reads it again. File `step1.py`:

```python
# Step 1: one line of the card as bytes, and back. Run: python3 step1.py
def put_varint(n):
    out = bytearray()
    while n > 127:
        out.append(n & 127 | 128)       # seven bits, and the top bit says: more follows
        n >>= 7
    out.append(n)                       # the last group, its top bit is 0
    return bytes(out)

def get_varint(data, pos):
    value = shift = 0
    while True:
        byte = data[pos]
        pos += 1
        value |= (byte & 127) << shift  # the first byte holds the lowest seven bits
        shift += 7
        if byte < 128:
            return value, pos

if __name__ == "__main__":
    line = put_varint(4 << 3 | 0) + put_varint(12990)
    print("write line 4, 12990:", line.hex(" "))
    tag, pos = get_varint(line, 0)
    value, pos = get_varint(line, pos)
    print("read:                field", tag >> 3, "wire type", tag & 7, "value", value)
```

```text
$ python3 step1.py
write line 4, 12990: 20 be 65
read:                field 4 wire type 0 value 12990
```

These are the three bytes from the order. `n & 127` keeps the lowest seven bits, `| 128` sets the flag, and `>>= 7` throws away what's written.

<a id="by-27"></a>
## `BY-27` Writer with a Card
<!-- Build Your Own |  | From a table of numbers and names to the 80 bytes of the order -->
Now the card. It's a Python dictionary: line number, name, type. A dictionary inside is a card in a card, and square brackets mean "may be there many times". File `step2.py`:

```python
# Step 2: cards, and a writer that fills them in. Run: python3 step2.py
from step1 import put_varint

SEED = {1: ("order", "int64"), 2: ("seed", "int64"), 3: ("sacks", "int64"),
        4: ("price", "int64"), 5: ("station", "int64")}          # Wilma's card
ITEM = {1: ("sku", "string"), 2: ("quantity", "int64"), 3: ("unit_price", "int64")}
TIME = {1: ("seconds", "int64")}
OLD = {1: ("id", "string"), 2: ("status", "int64"), 3: ("currency", "string"),
       4: ("total", "int64"), 5: ("items", [ITEM])}              # [X] = may stand there many times
NEW = {**OLD, 6: ("created_at", TIME)}                           # the card of this year
WIRE = {"int64": 0, "int32": 0, "sint64": 0, "fixed64": 1, "string": 2, "bytes": 2, "fixed32": 5}

def body(kind, value):
    if isinstance(kind, dict):                                   # a card inside the card
        kind, value = "bytes", encode(kind, value)
    if kind == "string":
        kind, value = "bytes", value.encode()
    if kind == "bytes":
        return put_varint(len(value)) + value
    if kind in ("fixed32", "fixed64"):
        return value.to_bytes(int(kind[5:]) // 8, "little")
    if kind == "sint64":
        value = value * 2 if value >= 0 else -value * 2 - 1
    return put_varint(value & 2**64 - 1)                         # -1 becomes 64 ones

def encode(card, message):
    out = b""
    for number, (name, kind) in sorted(card.items()):
        if name in message:
            many = isinstance(kind, list)
            for value in message[name] if many else [message[name]]:
                one = kind[0] if many else kind
                out += put_varint(number << 3 | (2 if isinstance(one, dict) else WIRE[one]))
                out += body(one, value)
    return out + message.get("?", b"")                           # "?" is for step 3

wilma = {"order": 817, "seed": 12, "sacks": 20, "price": 12990, "station": 48}
order = {"id": "ord_7Q2M9KX4", "status": 2, "currency": "EUR", "total": 12990, "items": [
    {"sku": "MUG-01", "quantity": 2, "unit_price": 2495},
    {"sku": "TEAPOT-03", "quantity": 1, "unit_price": 6500},
    {"sku": "TEA-12", "quantity": 1, "unit_price": 1500}], "created_at": {"seconds": 1773480413}}

if __name__ == "__main__":
    print("Wilma's telegram,", len(encode(SEED, wilma)), "bytes:", encode(SEED, wilma).hex(" "))
    data = encode(NEW, order)
    assert len(data) == 80
    print("the order,", len(data), "bytes:")
    for i in range(0, len(data), 16):
        print(f"{i:3}  {data[i:i + 16].hex(' ')}")
```

`python3 step2.py` prints Wilma's telegram with 12 bytes and the order with 80, exactly as they stand in [Annotated Message Dump](#bd-14). Two lines carry the most:

- `put_varint(number << 3 | wire type)` is the tag.
- `value & 2**64 - 1` turns -1 into 64 ones, because Python's own numbers have no fixed size.

<a id="by-28"></a>
## `BY-28` Reader That Keeps the Unknown
<!-- Build Your Own |  | Joss as a program: skip what's new, and pass it on -->
The reader gets the bytes and a card. If the number isn't on the card, or the wire type doesn't fit, it saves the bytes under `"?"`, and `encode` of step 2 puts them at the end again. File `step3.py`:

```python
# Step 3: a reader that keeps what it doesn't know. Run: python3 step3.py
from step1 import get_varint
from step2 import NEW, OLD, WIRE, encode, order

class Kept(bytearray):                          # grows at its end, so many small pieces stay cheap
    __repr__ = lambda self: repr(bytes(self))

class Reader:
    def __init__(self, data, depth=0):
        self.data, self.pos, self.depth = data, 0, depth

    def varint(self):
        value, self.pos = get_varint(self.data, self.pos)
        return value

    def take(self, n):
        self.pos += n
        return self.data[self.pos - n:self.pos]

    def value(self, number, wire):              # the wire type alone says how long the value is
        if wire == 0:
            return self.varint()
        if wire == 2:
            return self.take(self.varint())
        if wire in (1, 5):
            return int.from_bytes(self.take(8 if wire == 1 else 4), "little")
        raise ValueError(f"wire type {wire}")

    def message(self, card, message=None):
        message = {} if message is None else message
        while self.pos < len(self.data):
            start = self.pos
            tag = self.varint()
            raw = self.value(tag >> 3, tag & 7)
            name, kind = card.get(tag >> 3, (None, None))
            one = kind[0] if isinstance(kind, list) else kind
            wire = 2 if isinstance(one, dict) else WIRE.get(one)
            if isinstance(kind, list) and wire != 2 and tag & 7 == 2:
                numbers = type(self)(raw)       # packed: one tag, one length, then all the numbers
                while numbers.pos < len(raw):
                    message.setdefault(name, []).append(self.read(one, numbers.value(1, wire), None))
            elif wire != tag & 7:               # not on this card: keep its bytes as they came
                message.setdefault("?", Kept()).extend(self.data[start:self.pos])
            elif isinstance(kind, list):
                message.setdefault(name, []).append(self.read(one, raw, {}))
            else:                               # a second one replaces the first, or is merged into it
                message[name] = self.read(one, raw, message.get(name))
        return message

    def read(self, kind, raw, before):
        if isinstance(kind, dict):
            return type(self)(raw, self.depth + 1).message(kind, before)
        if kind == "string":
            return raw.decode()
        if kind == "sint64":
            return raw >> 1 ^ -(raw & 1)
        if kind in ("int64", "int32"):          # cut to its size, the top bit is the sign
            bits = int(kind[3:])
            raw &= 2**bits - 1
            return raw - 2**bits if raw >> bits - 1 else raw
        return raw

if __name__ == "__main__":
    data = encode(NEW, order)
    seen = Reader(data).message(OLD)
    print("old card reads: ", {k: v for k, v in seen.items() if k not in ("items", "?")})
    print("and keeps:      ", seen["?"].hex(" "))
    passed_on = encode(OLD, seen)
    print("passed on:      ", len(passed_on), "bytes, unchanged:", passed_on == data)
    print("new card reads: ", Reader(passed_on).message(NEW)["created_at"])
```

```text
$ python3 step3.py
old card reads:  {'id': 'ord_7Q2M9KX4', 'status': 2, 'currency': 'EUR', 'total': 12990}
and keeps:       32 06 08 dd d3 d4 cd 06
passed on:       80 bytes, unchanged: True
new card reads:  {'seconds': 1773480413}
```

The old card has no line 6. The eight bytes pass through all the same, and the new card finds the time in them. Here the result is even equal byte for byte, because the unknown field was the last one. With an unknown field in the middle, the order of the fields would change, and the meaning wouldn't.

<a id="by-29"></a>
## `BY-29` Reader for Strangers
<!-- Build Your Own |  | The checks that a public server needs -->
Step 3 believes everything. This class inherits from it and checks each claim before it acts on it. File `step4.py`:

```python
# Step 4: a reader for messages from strangers. Run: python3 step4.py
from step2 import NEW, encode, order
from step3 import Reader

class Strict(Reader):
    MAX_DEPTH, MAX_SIZE = 100, 1_000_000

    def varint(self):
        end = self.pos
        while end < len(self.data) and self.data[end] > 127:
            end += 1
        if end >= len(self.data):
            raise ValueError("cut in the middle of a varint")
        if end - self.pos >= 10:
            raise ValueError("varint longer than 10 bytes")
        return super().varint() & 2**64 - 1

    def take(self, n):
        if n > len(self.data) - self.pos:
            raise ValueError(f"needs {n} bytes, {len(self.data) - self.pos} are left")
        return super().take(n)

    def value(self, number, wire):
        if not 1 <= number < 2**29:
            raise ValueError(f"field number {number}")
        if wire != 3:
            return super().value(number, wire)
        self.depth += 1                         # an old group: skip to its end, whatever is inside
        self.check_depth()
        while True:
            tag = self.varint()
            if tag & 7 == 4:
                break
            self.value(tag >> 3, tag & 7)
        if tag >> 3 != number:
            raise ValueError(f"group {number} ends as {tag >> 3}")
        self.depth -= 1

    def message(self, card, message=None):
        self.check_depth()
        if len(self.data) > self.MAX_SIZE:
            raise ValueError(f"longer than {self.MAX_SIZE:,} bytes")
        return super().message(card, message)

    def check_depth(self):
        if self.depth > self.MAX_DEPTH:
            raise ValueError(f"nested deeper than {self.MAX_DEPTH}")

BAD = [("cut in a varint", "20 be"), ("a varint of 11 bytes", "20" + " 80" * 10 + " 01"),
       ("a length that lies", "0a 05 61"), ("field number 0", "00 01"),
       ("wire type 6", "26 01"), ("wire type 7", "27 01"),
       ("fixed32 cut short", "3d 01 02"), ("fixed64 cut short", "39 01 02 03 04"),
       ("a group without an end", "3b 08 01"), ("a group that ends as another", "3b 44"),
       ("an end without a group", "3c"), ("text that isn't UTF-8", "0a 01 ff"),
       ("50,000 groups in groups", "3b" * 50_000), ("600,000 unknown fields", "3801" * 600_000)]

if __name__ == "__main__":
    for title, text in BAD:
        answers = []
        for reader in Reader, Strict:
            try:
                answers.append(f"reads {reader(bytes.fromhex(text)).message(NEW)}"[:36])
            except (ValueError, IndexError) as error:
                answers.append("refuses: " + str(error).split(":")[0].replace("'utf-8' codec can't decode ", ""))
        print(f"{title:30}step 3 {answers[0]:38} step 4 {answers[1]}")
        assert answers[1].startswith("refuses")
    data = encode(NEW, order)
    assert Strict(data).message(NEW) == order
```

`python3 step4.py` prints the table of the 14 broken messages that stands in [Malformed Messages](#lm-21). Then compare your bytes with those printed in Google's encoding guide. File `guide.py`, with a small function for packed lists on top:

```python
# The bytes printed in the official encoding guide, against steps 1 to 4. Run: python3 guide.py
from step2 import body, encode
from step4 import Strict

TEST1, TEST2 = {1: ("a", "int64")}, {2: ("b", "string")}
TEST4 = {4: ("d", "string"), 5: ("e", ["int64"])}
EXAMPLES = [(TEST1, {"a": 150}, "08 96 01"),
            (TEST2, {"b": "testing"}, "12 07 74 65 73 74 69 6e 67"),
            ({3: ("c", TEST1)}, {"c": {"a": 150}}, "1a 03 08 96 01")]
for card, message, text in EXAMPLES:
    assert encode(card, message).hex(" ") == text and Strict(bytes.fromhex(text)).message(card) == message
    print("same bytes, same message:", text)

assert body("int64", -2).hex(" ") == "fe ff ff ff ff ff ff ff ff 01"
print("same bytes: -2 as ten bytes")
for number, code in (0, 0), (-1, 1), (1, 2), (-2, 3), (0x7fffffff, 0xfffffffe), (-0x80000000, 0xffffffff), (-500, 999):
    assert body("sint64", number) == body("int64", code)
print("same numbers: 7 of ZigZag")

want = {"d": "hello", "e": [1, 2, 3]}
text = "22 05 68 65 6c 6c 6f 2a 03 01 02 03"
hello = "22 05 68 65 6c 6c 6f"
for way in text, f"28 01 28 02 {hello} 28 03", f"2a 02 01 02 {hello} 2a 01 03":
    assert Strict(bytes.fromhex(way)).message(TEST4) == want
assert Strict(bytes.fromhex("28 01 2a 01 02 28 03")).message(TEST4) == {"e": [1, 2, 3]}
print("same list from 3 different messages: [1, 2, 3]")
```

```text
$ python3 guide.py
same bytes, same message: 08 96 01
same bytes, same message: 12 07 74 65 73 74 69 6e 67
same bytes, same message: 1a 03 08 96 01
same bytes: -2 as ten bytes
same numbers: 7 of ZigZag
same list from 3 different messages: [1, 2, 3]
```

<a id="by-30"></a>
## `BY-30` Break It
<!-- Build Your Own |  | 48 sacks of fertilizer, made by yourself -->
Now be the printer. Wilma's telegram was written with the old card. File `break_it.py`:

```python
# Break it: a number used twice, and a message that's cut. Run: python3 break_it.py reuse | reserve | cut
import sys
from step2 import NEW, SEED, encode, order, wilma
from step4 import Strict

telegram = encode(SEED, wilma)                                   # written with the old card
if sys.argv[1:] == ["reuse"]:
    REUSED = {**SEED, 5: ("fertilizer", "int64")}
    print("Wilma means:     ", wilma)
    print("Mr. Tanaka reads:", Strict(telegram).message(REUSED))
if sys.argv[1:] == ["reserve"]:
    RESERVED = {**SEED, 7: ("fertilizer", "int64")}
    del RESERVED[5]                                              # crossed out, never used again
    read = Strict(telegram).message(RESERVED)
    print("Mr. Tanaka reads:", read)
    assert "fertilizer" not in read and read["?"].hex(" ") == "28 30"
if sys.argv[1:] == ["cut"]:
    data, good = encode(NEW, order), []
    for size in range(len(data)):
        try:
            Strict(data[:size]).message(NEW)
            good.append(size)
        except ValueError:
            pass
    print(f"{len(data)} ways to cut {len(data)} bytes, {len(good)} are read without an error: {good}")
    assert good == [0, 14, 16, 21, 24, 39, 57, 72]               # the borders of the page's dump
    half = Strict(data[:good[-2]]).message(NEW)
    print(f"the first {good[-2]} bytes: total {half['total']}, items", [i["sku"] for i in half["items"]])
```

```text
$ python3 break_it.py reuse
Wilma means:      {'order': 817, 'seed': 12, 'sacks': 20, 'price': 12990, 'station': 48}
Mr. Tanaka reads: {'order': 817, 'seed': 12, 'sacks': 20, 'price': 12990, 'fertilizer': 48}
```

The strict reader of step 4 has nothing to complain about. All 12 bytes are valid, and `28 30` is field 5 with 48 on both cards. No check of the bytes can find this. Now with a crossed-out line and a new number:

```text
$ python3 break_it.py reserve
Mr. Tanaka reads: {'order': 817, 'seed': 12, 'sacks': 20, 'price': 12990, '?': b'(0'}
```

There's no fertilizer. The two bytes `28 30` are kept as unknown (Python prints them as `(0`, the two letters with these codes). `python3 break_it.py cut` makes the other failure, the cut message: its output stands in [Malformed Messages](#lm-21).

<a id="by-31"></a>
## `BY-31` Exercises
<!-- Build Your Own |  | Four tasks from a varint by hand to a check for cards -->
**1. By hand.** Which bytes are the number 300? And what does `28 ac 02` mean?

<details><summary>Answer</summary>

300 = 2 × 128 + 44. The remainder goes first, with the flag: 44 + 128 = 172 = `ac`. Then `02`. `28` is 40 = 5 × 8 + 0, so it's field 5 with the value 300. File `answer_1.py`:

```python
# Exercise 1: 300 by hand, and the same by program. Run: python3 answer_1.py
from step1 import get_varint, put_varint

n = 300
low, high = n % 128, n // 128
print(f"300 = {high} x 128 + {low}, so the bytes are {low + 128:02x} {high:02x}")
assert put_varint(300) == bytes([low + 128, high])
data = bytes.fromhex("28 ac 02")
tag, pos = get_varint(data, 0)
print("28 ac 02 = field", tag >> 3, "value", get_varint(data, pos)[0])
```

```text
$ python3 answer_1.py
300 = 2 x 128 + 44, so the bytes are ac 02
28 ac 02 = field 5 value 300
```

</details>

**2. Packed.** The reader of step 3 already accepts packed lists. Write the function that makes them, and compare 100 numbers below 128 in both forms.

<details><summary>Answer</summary>

One tag with wire type 2, one length, then the numbers without tags. File `answer_2.py`:

```python
# Exercise 2: a list with one tag for all its numbers. Run: python3 answer_2.py
from step2 import body, encode
from step4 import Strict

def pack(number, values):
    return body("int64", number << 3 | 2) + body("bytes", b"".join(body("int64", v) for v in values))

if __name__ == "__main__":
    assert pack(5, [1, 2, 3]).hex(" ") == "2a 03 01 02 03"          # as printed in the guide
    card, sacks = {3: ("sacks", ["int64"])}, [n % 100 for n in range(100)]
    single, packed = encode(card, {"sacks": sacks}), pack(3, sacks)
    print(len(single), "bytes one by one,", len(packed), "bytes packed")
    assert Strict(single).message(card) == Strict(packed).message(card) == {"sacks": sacks}
```

```text
$ python3 answer_2.py
200 bytes one by one, 102 bytes packed
```

99 tags less, and one length more: 98 bytes saved.

</details>

**3. A fingerprint.** Make one that's the same for two equal orders with different bytes. What should it do with a field that it doesn't know?

<details><summary>Answer</summary>

Decode, name each field, and hash those. It reads with the strict reader of step 4, or an order that was cut in the middle would get a fingerprint as well. With an unknown field it refuses: two orders that differ only in something new would get the same fingerprint otherwise. File `answer_3.py`:

```python
# Exercise 3: a fingerprint that names its fields. Run: python3 answer_3.py
import hashlib
from step2 import ITEM, NEW, encode, order
from step4 import Strict

def unknown(part):                                      # looks inside items and other cards too
    if isinstance(part, dict):
        return part.get("?", b"") + b"".join(unknown(v) for v in part.values())
    return b"".join(map(unknown, part)) if isinstance(part, list) else b""

def fingerprint(message):
    if unknown(message):
        raise ValueError("unknown fields: " + unknown(message).hex(" "))
    facts = [message.get(name) for name in ("id", "status", "currency", "total")]    # None = isn't there
    facts += [[[i.get(name) for name in ("sku", "quantity", "unit_price")] for i in message.get("items", [])],
              message.get("created_at", {}).get("seconds")]
    return hashlib.sha256(repr(facts).encode()).hexdigest()[:12]

a = encode(NEW, order)
b = a[72:] + a[:72]                                     # the last field comes first
one, two = Strict(a).message(NEW), Strict(b).message(NEW)
print("hash of the bytes:  ", hashlib.sha256(a).hexdigest()[:12], hashlib.sha256(b).hexdigest()[:12])
print("hash of the fields: ", fingerprint(one), fingerprint(two))
assert fingerprint(one) == fingerprint(two)
newer = {**NEW, 5: ("items", [{**ITEM, 4: ("discount", "int64")}])}
cheaper = {**order, "items": [{**order["items"][0], "discount": 100}] + order["items"][1:]}
for title, data in ("a new field 7:      ", a + bytes.fromhex("38 01")), ("a new field in item:", encode(newer, cheaper)):
    try:
        print("NOT REFUSED", fingerprint(Strict(data).message(NEW)))
    except ValueError as error:
        print(title, error)
```

```text
$ python3 answer_3.py
hash of the bytes:   e8bc800e50c5 72449bc30c10
hash of the fields:  253e7114b8be 253e7114b8be
a new field 7:       unknown fields: 38 01
a new field in item: unknown fields: 20 64
```

The first line has two different hashes for the same order, the second line has the same one twice. The last two are refused, also the one where the new field hides inside an item. A check of the outer message alone would have missed the discount, and two different orders would have had one fingerprint. A field that isn't there counts as `None`, which isn't 0: with plain proto3 fields, decide first whether the two are the same for you. The price of the refusal: this program has to learn a new field before others may send it.

</details>

**4. The printer's check.** Write a program that compares the card in use with the new one, and complains about a number with a new meaning, a changed type, and a deleted line that isn't crossed out.

<details><summary>Answer</summary>

File `answer_4.py`:

```python
# Exercise 4: compare two cards before the new one is printed. Run: python3 answer_4.py
from step2 import ITEM, OLD, SEED

def shape(kind):
    many, one = isinstance(kind, list), kind[0] if isinstance(kind, list) else kind
    return many, one if isinstance(one, str) else "card"

def check(old, new, reserved=()):
    problems = []
    for number, (name, kind) in new.items():
        if number in reserved:
            problems.append(f"line {number} is crossed out and may not come back as {name}")
        elif number in old and old[number][0] != name:
            problems.append(f"line {number} was {old[number][0]} and is now {name}")
        elif number in old and shape(old[number][1]) != shape(kind):
            problems.append(f"line {number}, {name}, changes its type")
        elif number in old and shape(kind)[1] == "card":        # look inside the inner card too
            inner = [k[0] if isinstance(k, list) else k for k in (old[number][1], kind)]
            problems += [f"in {name}: {p}" for p in check(*inner) if p != "fine"]
    for number, (name, kind) in old.items():
        if number not in new and number not in reserved:
            problems.append(f"line {number}, {name}, is gone and not crossed out")
    return problems or ["fine"]

gone = {n: line for n, line in SEED.items() if n != 5}
print(check(SEED, {**SEED, 6: ("deliver_before", "int64")}))
print(check(SEED, {**SEED, 5: ("fertilizer", "int64")}))
print(check(SEED, gone))
print(check(SEED, {**gone, 7: ("fertilizer", "int64")}, reserved={5}))
print(check(gone, {**gone, 5: ("fertilizer", "int64")}, reserved={5}))
print(check(SEED, {**SEED, 4: ("price", "sint64")}))
print(check(OLD, {**OLD, 5: ("items", [{**ITEM, 3: ("discount", "int64")}])}))
```

```text
$ python3 answer_4.py
['fine']
['line 5 was station and is now fertilizer']
['line 5, station, is gone and not crossed out']
['fine']
['line 5 is crossed out and may not come back as fertilizer']
['line 4, price, changes its type']
['in items: line 3 was unit_price and is now discount']
```

The seven cards: a new line 6, line 5 used again, line 5 deleted, line 5 crossed out with fertilizer on 7, a crossed-out line that comes back a year later, a price with another type, and a number used again inside an item. It also complains about a harmless new name, because it can't know whether the meaning changed. Its blind spots: the values of enums and reserved numbers inside an inner card, which it doesn't read, a `reserved` line that somebody deletes, a card that contains itself (a folder in a folder), which sends it in circles, and somebody who keeps the name `price` and starts to send dollars.

</details>

The other programs print the tables of this page: `python3 sizes.py values`, `python3 sizes.py numbers`, `python3 sizes.py order`, `python3 meaning.py absent` (or `merge`, `hash`, `types`), and `python3 bench.py`, which needs a C compiler.

# Reference
Tables to look something up, and the sources behind the numbers.

<a id="rf-32"></a>
## `RF-32` Common Mistakes
<!-- Reference | To look up | What people get wrong, and why -->
| People say | What's true |
|---|---|
| "Field 5 is free again, we deleted it" | Old programs, files and logs still say 5 and mean the old thing. Reserve it |
| "I'll put the numbers in a nicer order" | Then every field is a removed one and a new one. The numbers are for programs, not for the eye |
| "Protobuf is compression" | It leaves out names and writes small numbers short. Text stays as long as it was, and gzip can still help on long messages |
| "`int32` is smaller than `int64`" | Not on the wire: the value decides, and -1 takes 10 bytes in both |
| "Zero is a value like any other" | A plain proto3 field with zero isn't sent. Use `optional` where zero means something |
| "The message parsed, so it's complete" | A cut between two fields can't be seen. The transport has to know the length |
| "Same data, same bytes" | Neither the order of the fields nor the library's version is fixed. Hash fields, not bytes |
| "Without the `.proto` file it's secret" | Field numbers, texts and sizes can be read by everybody. Use [encryption](../../../security/README.md) |

<a id="rf-33"></a>
## `RF-33` Formulas & Sizes
<!-- Reference |  | What to compute with, and the program that prints it -->
| To compute | Formula | Example |
|---|---|---|
| tag | field number × 8 + wire type | 4 × 8 + 0 = 32 = `20` |
| bytes of a tag | 1 for fields up to 15, 2 up to 2,047, 3 up to 262,143, 4 up to 33,554,431, then 5 | field 16: `80 01` as a varint |
| bytes of a varint | bits of the number ÷ 7, rounded up, at least 1 | 12,990 has 14 bits: 2 bytes |
| ZigZag | 2n from 0 up, 2 × \|n\| − 1 below | -500 becomes 999 |
| text or message inside | tag + length + content | `EUR`: 1 + 1 + 3 = 5 |
| packed list | tag + length + all numbers | 1 + 1 + 100 = 102 |

```text
$ python3 sizes.py values
value                        varint  fixed32  fixed64  JSON digits
0                                 1        4        8            1
48                                1        4        8            2
127                               1        4        8            3
128                               2        4        8            3
12,990                            2        4        8            5
16,383                            2        4        8            5
16,384                            3        4        8            5
2,097,152                         4        4        8            7
268,435,455                       4        4        8            9
268,435,456                       5        4        8            9
4,294,967,295                     5        4        8           10
1,773,480,413                     5        4        8           10
34,359,738,368                    6        -        8           11
72,057,594,037,927,935            8        -        8           17
72,057,594,037,927,936            9        -        8           17
9,223,372,036,854,775,807         9        -        8           19
-1 as int32 or int64             10        4        8            2
-1 as sint32 or sint64            1        4        8            2
```

`-` means that the value doesn't fit into `fixed32`. In the last two rows, `sfixed32` and `sfixed64` are the fixed types for negative numbers, and JSON needs the two signs `-1`. `python3 sizes.py numbers` prints the tag sizes.

<a id="rf-34"></a>
## `RF-34` Glossary
<!-- Reference |  | The words of this page in one line each -->
| Term | Meaning | In the seed trade |
|---|---|---|
| Edition | the newer way to name the version of a `.proto` file, since 2023 | the year on the card |
| Field number | what travels instead of the name | the number of the line |
| Group | an old form of a message inside, with a mark at its start and end | an envelope in the envelope |
| LEN | wire type 2: a length, then the content | "9 letters follow" |
| Packed | a list of numbers with a single tag | "sacks: 5, 7, 9" in one word |
| Presence | whether a field was set at all | an empty line, or a zero |
| Reserved | a number that the compiler refuses | crossed out |
| Schema | the `.proto` file | the card |
| Tag | field number and wire type in one varint | "4:" |
| Unknown field | a number that isn't in the reader's schema | `6:20`, for Joss |
| Varint | a number in groups of seven bits, the lowest first | |
| Wire type | how to find the end of a field | the space |
| ZigZag | a renumbering that keeps small negative numbers short | |

<a id="rf-35"></a>
## `RF-35` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Protocol Buffers, releases, v37.1 [link](https://github.com/protocolbuffers/protobuf/releases/tag/v37.1) | `read` |
| <a id="r2"></a>2 | Protocol Buffers Documentation, "Language Guide (proto 3)" [link](https://protobuf.dev/programming-guides/proto3/) | `read` |
| <a id="r3"></a>3 | Protocol Buffers Documentation, "Protocol Buffer Basics: Python" [link](https://protobuf.dev/getting-started/pythontutorial/) | `read` |
| <a id="r4"></a>4 | Protocol Buffers Documentation, "Encoding" [link](https://protobuf.dev/programming-guides/encoding/) | `read` |
| <a id="r5"></a>5 | protocolbuffers/protobuf at v37.1, `descriptor.proto` [link](https://raw.githubusercontent.com/protocolbuffers/protobuf/v37.1/src/google/protobuf/descriptor.proto) | `read` |
| <a id="r6"></a>6 | Protocol Buffers Documentation, "Proto Best Practices" [link](https://protobuf.dev/best-practices/dos-donts/) | `read` |
| <a id="r7"></a>7 | Apache Avro 1.12.0, "Specification" [link](https://avro.apache.org/docs/1.12.0/specification/) | `read` |
| <a id="r8"></a>8 | protocolbuffers/protobuf at v37.1, `CodedInputStream.java` [link](https://raw.githubusercontent.com/protocolbuffers/protobuf/v37.1/java/core/src/main/java/com/google/protobuf/CodedInputStream.java) | `read` |
| <a id="r9"></a>9 | Protocol Buffers Documentation, "Application Note: Field Presence" [link](https://protobuf.dev/programming-guides/field_presence/) | `read` |
| <a id="r10"></a>10 | Protocol Buffers Documentation, "Proto Serialization Is Not Canonical" [link](https://protobuf.dev/programming-guides/serialization-not-canonical/) | `read` |
| <a id="r11"></a>11 | Karandikar and others, "A Hardware Accelerator for Protocol Buffers", MICRO 2021 [link](https://sagark.org/assets/pubs/protoacc-micro2021-preprint.pdf) | `read` |
| <a id="r12"></a>12 | protocolbuffers/protobuf, issue 272, "proto3 and unknown fields", 2015 to 2019, all comments [link](https://api.github.com/repos/protocolbuffers/protobuf/issues/272/comments?per_page=100) | `read` |
| <a id="r13"></a>13 | Protocol Buffers v3.0.0, release notes, July 28, 2016 [link](https://github.com/protocolbuffers/protobuf/releases/tag/v3.0.0) | `read` |
| <a id="r14"></a>14 | Protocol Buffers v3.5.0, release notes, November 13, 2017 [link](https://github.com/protocolbuffers/protobuf/releases/tag/v3.5.0) | `read` |
| <a id="r15"></a>15 | LinkedIn Engineering, "LinkedIn Integrates Protocol Buffers With Rest.li for Improved Microservices Performance", 2023 [link](https://engineering.linkedin.com/blog/2023/linkedin-integrates-protocol-buffers-with-rest-li-for-improved-m) | `read` |
| <a id="r16"></a>16 | Protocol Buffers, security advisory GHSA-735f-pc8j-v9w8 (CVE-2024-7254), September 18, 2024 [link](https://github.com/protocolbuffers/protobuf/security/advisories/GHSA-735f-pc8j-v9w8) | `read` |
| <a id="r17"></a>17 | Protocol Buffers, security advisory GHSA-8qvm-5x2c-j2w7 (CVE-2025-4565), June 16, 2025 [link](https://github.com/protocolbuffers/protobuf/security/advisories/GHSA-8qvm-5x2c-j2w7) | `read` |
| <a id="r18"></a>18 | Protocol Buffers, security advisory GHSA-p2gh-cfq4-4wjc (CVE-2026-6409), March 23, 2026 [link](https://github.com/protocolbuffers/protobuf/security/advisories/GHSA-p2gh-cfq4-4wjc) | `read` |
| <a id="r19"></a>19 | protocolbuffers/protobuf, issue 272, the opening question, April 7, 2015 [link](https://api.github.com/repos/protocolbuffers/protobuf/issues/272) | `read` |
| <a id="r20"></a>20 | protocolbuffers/protobuf-go at v1.36.10, `internal/impl/decode.go`, the comment at `errUnknown` [link](https://raw.githubusercontent.com/protocolbuffers/protobuf-go/v1.36.10/internal/impl/decode.go) | `read` |
