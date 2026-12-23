<!-- AD-07.01 | deep | M -->
# Functional Requirements
`AD-07.01` [System Design](../../README.md) › Design Process › Requirements · about 69 minutes

Before anybody builds a program, somebody has to say what it should do. A functional requirement is such a sentence: one thing that the program does, said so clearly that you can try it out and see whether it's true. It sounds easy. Then you write "customers can cancel an order", and nine questions fall out of five words. After this page you can find those questions before a customer does, write sentences that can be tested, say no in writing, and build a small order machine that is tested against its own list.

**Leads to**: [Non-Functional Requirements](../non-functional-requirements/README.md), [Core Entities & Interfaces](../core-entities-interfaces/README.md), [State Machine Diagrams](../../../low-level-design/uml-diagrams/state-machine-diagrams/README.md), [Acceptance Tests](../../../engineering-craft/test-levels/acceptance-tests/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Piet's Two Buttons</a></td><td>How a beautiful jacket can be the wrong one</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Nine Questions for Jonah</a></td><td>What a good tailor asks before he picks up the scissors</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">The Fitting</a></td><td>Why the sentences are tried on before the wedding, and who still reads them in spring</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Slip to Program</a></td><td>Which part of the slip each word of this page stands for</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 20 minutes</td></tr>
    <!-- Testable Sentences -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Testable Sentences</h3>
    <h8>What a good one looks like</h8></td>
    <td nowrap><code>TR-05</code></td><td><a href="#tr-05">Actor, Event & Result</a></td><td>The smallest requirement that a test can fail</td></tr>
    <tr><td nowrap><code>TR-06</code></td><td><a href="#tr-06">User Stories & Use Cases</a></td><td>How the cards on a team's wall relate to the numbered sentences</td></tr>
    <tr><td nowrap><code>TR-07</code></td><td><a href="#tr-07">Vague Words</a></td><td>Which words hide a disagreement, and what to ask when you hear one</td></tr>
    <tr><td nowrap><code>TR-08</code></td><td><a href="#tr-08">Requirement vs Solution</a></td><td>When "send it to a queue" was never a requirement</td></tr>
    <!-- Discovery -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Discovery</h3>
    <h8>How to find what nobody said</h8></td>
    <td nowrap><code>DI-09</code></td><td><a href="#di-09">Hidden Decisions</a></td><td>What the sentence "customers can cancel an order" leaves open</td></tr>
    <tr><td nowrap><code>DI-10</code></td><td><a href="#di-10">State Table</a></td><td>How a table finds the rules that nobody thought of</td></tr>
    <tr><td nowrap><code>DI-11</code></td><td><a href="#di-11">Where a Requirement Comes From</a></td><td>How to tell a law from a habit, and what that changes</td></tr>
    <tr><td nowrap><code>DI-12</code></td><td><a href="#di-12">Conflicts & Out-of-Scope List</a></td><td>Who decides when two people want opposite things, and why a no has to be written down</td></tr>
    <tr><td nowrap><code>DI-13</code></td><td><a href="#di-13">First Version</a></td><td>What to build first, and what a person can do by hand until then</td></tr>
    <tr><td nowrap><code>DI-14</code></td><td><a href="#di-14">Requirements as Design Drivers</a></td><td>Which sentences create a queue, an index or a second table, and what to ask before drawing</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 27 minutes</td></tr>
    <!-- Mechanism -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Mechanism</h3>
    <h8>One second in slow motion</h8></td>
    <td nowrap><code>MC-15</code></td><td><a href="#mc-15">Cancel Meets Label</a></td><td>Which rule wins when two events hit the same order</td></tr>
    <tr><td nowrap><code>MC-16</code></td><td><a href="#mc-16">One Rule in Four Forms</a></td><td>How the same sentence looks on paper, as a test, as a row and as bytes on the wire</td></tr>
    <tr><td nowrap><code>MC-17</code></td><td><a href="#mc-17">Cell Coverage</a></td><td>How many sentences it takes to fill 80 cells, and what the last one hides</td></tr>
    <tr><td nowrap><code>MC-18</code></td><td><a href="#mc-18">Unwritten Assumptions</a></td><td>How a sentence that nobody wrote down breaks a design a year later</td></tr>
    <!-- Traceability -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Traceability</h3>
    <h8>How a sentence survives its author</h8></td>
    <td nowrap><code>TA-19</code></td><td><a href="#ta-19">Acceptance Tests & Trace</a></td><td>What shows that every sentence is still true, and still there</td></tr>
    <tr><td nowrap><code>TA-20</code></td><td><a href="#ta-20">Requirement Changes</a></td><td>How a list may change, and what "100 times more expensive" is worth</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What it looks like when a sentence is missing</h8></td>
    <td nowrap><code>RC-21</code></td><td><a href="#rc-21">Ariane 501, 1996</a></td><td>A limit that was true for the old rocket, and that nobody wrote down for the new one</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">Mars Climate Orbiter, 1999</a></td><td>A sentence that was written, correct, and never tried on</td></tr>
    <tr><td nowrap><code>RC-23</code></td><td><a href="#rc-23">Virtual Case File, 2005</a></td><td>A project without a version that counts, and with a scope that kept growing</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 11 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From one sentence to a tested machine</h8></td>
    <td nowrap><code>BY-24</code></td><td><a href="#by-24">Order Machine in Five Steps</a></td><td>A program that knows which questions are still open</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Break It</a></td><td>Two failures that make no noise</td></tr>
    <tr><td nowrap><code>BY-26</code></td><td><a href="#by-26">Exercises</a></td><td>From rewriting one sentence to a law that adds a row</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-27</code></td><td><a href="#rf-27">What People Get Wrong</a></td><td>Seven sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-28</code></td><td><a href="#rf-28">Glossary</a></td><td>The words of this page in one line each</td></tr>
    <tr><td nowrap><code>RF-29</code></td><td><a href="#rf-29">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A tailor's shop, two customers and one word. No computer needed.

<a id="id-01"></a>
## `ID-01` Piet's Two Buttons
<!-- The Idea | A scene | How a beautiful jacket can be the wrong one -->
Mr. Amadeu is a tailor. He makes suits by hand, and Lin is learning the trade from him.

![Close-up of a sewing machine in the dark: the needle and the small metal foot over the plate](./figures/needle.jpg)
*Figure 1: The machine sews whatever is put under its needle. Whether it's the right jacket, somebody has to know before. Photo: Théotime theotix, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Sewing_machine_%28Unsplash%29.jpg). Scaled down.*

Last month Mr. Amadeu was away for a week, and Lin was alone in the shop. On Monday Piet came in. He was getting married on Saturday, and he wanted "a comfortable suit".

![Four pictures. On Monday Piet asks Lin for a comfortable suit for Saturday. Five minutes later Lin is cutting the cloth. On Friday Piet stands still in front of the mirror and finds it beautiful. On Saturday he lifts his arms to dance, and two buttons fly off](./figures/lin-cuts.svg)
*Figure 2: Lin worked well, and Piet said what he wanted. What was missing is a question.*

Lin sewed without a mistake. When he heard "comfortable", he thought of soft cloth. When Piet said it, he thought of dancing. Neither of them noticed that they meant two different things, because both used the same word.

Later they had this talk:

- "You didn't say that you would dance."
- "You didn't ask."

Both are right, and it doesn't help. The buttons are gone, and so is the evening.

<a id="id-02"></a>
## `ID-02` Nine Questions for Jonah
<!-- The Idea |  | What a good tailor asks before he picks up the scissors -->
This Monday Jonah comes in. He is the best man at another wedding, and he too wants "a comfortable suit for Saturday". This time Mr. Amadeu is there. He puts the scissors down and asks:

1. What will you do in it? *Dance, and hug a hundred people.*
2. How long will you sit, and on what? *Three hours, on low garden chairs.*
3. What do you carry? *The rings, in a small box.*
4. In which pocket? *I'm right-handed, so inside on the left.*
5. Will you be outside? *Half an hour, for the photos. It will be cold, and it may rain.*
6. What do you wear under it? *A shirt, and a thin pullover for the garden.*
7. What has to be ready by Saturday, and what can wait? *Jacket and trousers. The waistcoat can wait.*
8. What may it cost? *Not more than the last one.*
9. How will we both see on Thursday that it's right? *Hm. I'll try it on?*

Then Jonah remembers something: "And take horsehair for the lining, my uncle says." (The lining is the inside of the jacket, and horsehair makes it stiff.) "What for?" asks Mr. Amadeu. "So that it keeps its shape. My uncle's jacket hung like a sack after a month." So Amadeu writes down the *shape*, and not the horsehair. How he gets there is his job.

None of this was in Jonah's first sentence, and he wasn't hiding anything. He just didn't know that these were questions. A good tailor does.

The answers go on a slip of paper:

![Jonah and Mr. Amadeu stand at a table with uncut cloth and closed scissors. Amadeu asks in which pocket the rings go. Beside them is the slip with seven sentences that can be tried out, and two things that he won't do](./figures/slip.svg)
*Figure 3: The word "comfortable" isn't on the slip any more. In its place stand sentences that can be tried out.*

Look at how these sentences are made. "Comfortable" is an opinion: Jonah may say yes and Amadeu no. "Both arms up: no button pulls" isn't an opinion. Jonah lifts his arms, and everybody in the room sees the answer.

The lower part of the slip is just as important. A pocket that keeps the rain out would take two more days, so Amadeu writes down that he *won't* make one. Jonah can still object today. On Saturday he can't.

<a id="id-03"></a>
## `ID-03` The Fitting
<!-- The Idea |  | Why the sentences are tried on before the wedding, and who still reads them in spring -->
On Thursday the jacket is held together by a few long stitches. Jonah puts it on, and they go through the slip from top to bottom. Two have to wait: number 5, because Friday hasn't come, and number 6, because there haven't been ten evenings yet.

![Three pictures. At the fitting on Thursday Jonah lifts both arms, and a button pulls. Mr. Amadeu opens the seam and gives two centimeters more. On Saturday Jonah dances with his arms up](./figures/fitting.svg)
*Figure 4: The same mistake as with Piet. It shows on Thursday in the shop, and not on Saturday on the dance floor.*

So Amadeu makes mistakes too. The slip doesn't prevent them. It makes them show up early, while the seam is easy to open.

The slip does one more thing, and people notice it late. In spring Lin leaves to open his own shop, and somebody new takes over his table at Mr. Amadeu's. Jonah comes back there and wants the same suit in gray. The new one finds the odd pocket on the left and thinks: *I'll leave that out, nobody needs it.* Then he looks at the slip. Sentence 3 says what the pocket is for. Jonah isn't getting rings out of it any more, so now they can *decide* to leave it out. Without the slip it would just have vanished.

<a id="id-04"></a>
## `ID-04` From Slip to Program
<!-- The Idea |  | Which part of the slip each word of this page stands for -->
Jonah buys a present for the couple in a web shop: a kettle and two cups, for 73 euros. A day later he hears that they already have a kettle. He looks for a button that says "Cancel".

Somebody had to decide that there is such a button. They wrote: "Customers can cancel an order." That's a sentence like "a comfortable suit". Until when can he cancel? What if the parcel is on its way already? When does he get his money back? If nobody asks, the programmer decides it alone, like Lin with the scissors in his hand. Or nobody notices the question at all, until Jonah calls.

Here is one of those questions. In the second in which Jonah presses the button, somebody in the warehouse is sticking the address label on his parcel:

![Two pictures. In the first, Jonah presses Cancel on his phone and is told that 73 euros are coming, while somebody in the warehouse sticks the label on his parcel and sends it off. In the second, both have to write into one list of orders. The warehouse is first, and Jonah hears that it is too late and that he can send it back](./figures/same-second.svg)
*Figure 5: Above, the program does what it was told, and the shop loses a kettle. Below, a team has asked "and if both happen at once?", and wrote down the answer.*

So whoever asks before anybody programs has Mr. Amadeu's job, and their numbered list is the slip.

| Word | In the tailor's shop | In plain words |
|---|---|---|
| **Functional requirement** | "Both arms up: no button pulls" | a sentence that says what the program does, and that you can try out |
| **Vague word** | "comfortable" | a word that two people understand in two ways, and nobody notices |
| **Hidden decision** | "In which pocket?" | a question that the wish leaves open, and that somebody will answer in any case |
| **Solution in disguise** | "Take horsehair for the lining" | a wish that names the *how* and forgets the *what for* |
| **Acceptance test** | the fitting on Thursday | trying out each sentence before it counts |
| **Out of scope** | "No waterproof pocket" | what we don't build, in writing |
| **First version** | jacket and trousers, waistcoat later | the smallest part that's already useful |
| **Trace** | why there is a pocket on the left | the way back from a piece of the program to the sentence that asked for it |

There's a second kind of sentence: *how well* the program does something. "The jacket weighs less than a kilo" is one, "the page opens within a second" is another. Those are called [non-functional requirements](../non-functional-requirements/README.md), and they have their own page. This page is about *what* it does.

**Where the picture stops being true.** Cloth can be cut once. A program can be changed next week, so you don't have to ask everything on the first day: ask first about what's expensive to change. Mr. Amadeu has one customer, who stands in front of him. A program can have a million customers, and they want different things. Others never order anything, and their wishes count as well: the people in the warehouse, the bank, the law. And Jonah lifts one arm, then sits, then dances. In a web shop, two things can happen to the same order in the same second.

**Where you've met it.** A form that doesn't accept your name because it has a hyphen. An alarm that rings on a public holiday. An app in which you can order but can't correct the street. Most likely nobody wanted that. A question wasn't asked, and the program does *something* all the same.

**In one breath**: a wish like "customers can cancel an order" hides many small decisions. You find them by asking, and write each one down as a sentence that anybody can try out, together with what you won't do. Then you try out every sentence before the customers do, and you keep the list, so that people who come later know why things are as they are.

How do you find the questions without Mr. Amadeu's thirty years of experience, and how many are there?

# Level 2: How it works
The web shop where Jonah bought the kettle is called Maré. It's invented, and it's big: a million orders a day. A question that comes up once in a thousand orders comes up a thousand times a day there.

These words are used from here on:

- A **program** on a **server** does the work of the shop. A server is a computer that answers others over a network, such as the internet. `orders` is the program that this page is about.
- A **request** is one question to a program, such as "cancel order 7214". Its **answer** starts with a number: 200 means "done", 409 means "not possible in the state that things are in now".
- A **database** is a program that keeps data safe, also when the computer is switched off. The data lies in **tables**, as in a spreadsheet. Each order is one **row**. A **statement** is one instruction to the database.
- An **errand** is a note from one program to another: "please do this". It stays in the database until it's done.
- The **state** of an order says how far it is: *placed* (the bank hasn't answered yet, which mostly takes less than a second), *paid, picking* (somebody is taking the things from the shelves), *packed* (the address label is on the parcel), *in the van, delivered, canceled, returned*.
- An **event** is something that happens to an order: the customer cancels, the bank says yes, the shelf is empty.
- A **cell** is one state together with one event: "it's packed, and the customer cancels".
- **R1, R2, ...** are the numbers of Maré's sentences. **EUR** means euros, **ms** is a millisecond, a thousandth of a second.

![Jonah's phone and the support team ask the program orders to cancel. Orders keeps the state in its table, asks payments for a refund, and hears from the warehouse when a parcel is packed](./figures/parts.svg)
*Figure 6: Jonah's one wish touches five others. Each arrow is a place where somebody can say "that's not possible right now".*

Jonah's press on "Cancel" goes through these parts:

1. His **phone** asks `orders` to cancel order 7214.
2. **`orders`** changes the row to *canceled*, but only if it's placed, paid or being picked.
3. Together with that it writes down an errand: pay back what was paid, 73 EUR.
4. **`payments`** takes the errand and sends the money back to his card.
5. Jonah reads "canceled, 73 EUR are on their way". If step 2 found a packed parcel, he reads why it's too late, and how to send it back.

Each of these steps is there because somebody asked a question. And this is the way from a wish to such a program:

1. **Wish.** Somebody says "customers can cancel an order".
2. **Questions.** You ask who, until when, what about the money, and what if.
3. **Sentences.** Each answer becomes a numbered sentence with one result that can be seen.
4. **Table.** You lay the sentences on a table of all states and events. Empty cells are questions that are still open.
5. **No.** What you don't build goes on the list too, with the reason.
6. **Tests.** Each sentence becomes a test that runs before every release.
7. **Trace.** Test, program and answer carry the number of the sentence.

## Reference order
| Parameter | Value | Origin |
|---|---|---|
| Jonah's order | 7214: a kettle for 49 EUR and 2 cups for 12 EUR each = 73 EUR | set |
| Orders | 1,000,000 a day | set |
| States and events | 8 and 10, so 80 cells | set, calc |
| Time in *picking* | 40 minutes | set |
| Presses on "cancel" while an order is in *picking* | 6,000 a day | set |
| Way from the phone to the server | 60 ms | set |
| Way from the packing station to the server | 20 ms | set |
| One statement in the database, reading one row | 2 ms, 1 ms | set |
| Printing a label | 2 s | set |
| Orders with an event that no rule covers | 1 in 1,000, takes a person 5 minutes | set |
| Working time of a person | 7 hours a day | set |

**set** is a value chosen for this page, **calc** is computed here.

<a id="tr-05"></a>
## `TR-05` Actor, Event & Result
<!-- Testable Sentences | What a good one looks like | The smallest requirement that a test can fail -->
A sentence can be tried on if it says who does what, in which situation, and what everybody can see afterwards. There's a pattern for it, published in 2009 under the name EARS (Easy Approach to Requirements Syntax): *While* a situation holds, *when* something happens, the system *shall* do something. [[1]](#r1)

This is Maré's sentence R6:

> **While** an order is placed, paid or being picked, **when** its buyer cancels it, **the shop shall** set it to canceled, give back what was paid, and show the buyer the amount.

| Part | In R6 | If it's missing |
|---|---|---|
| Number | R6 | nobody can say which rule they mean |
| Situation | placed, paid or picking | the programmer picks the states |
| Actor | its buyer | anybody who knows the order number can cancel |
| Event | cancels it | the shop doesn't know when to act |
| Result | canceled, money back, amount shown | "it works" is a matter of taste |

Three checks take a minute per sentence:

- **Can it fail?** Think of a program that breaks the sentence. If you can't, it says nothing. "Orders are handled correctly" can't fail.
- **Is it one thing?** If half of it can be true and the other half false, it's two sentences. R6 has three results, and that's the limit: they belong to one moment, and the test looks at all three.
- **Does it say *must* or *may*?** In the RFCs, the documents in which the rules of the internet are written down, *must* and *shall* mean "without it, it's wrong", and *should* means "there can be good reasons not to". [[2]](#r2) Pick your words once, and keep to them.

Sources: [[1]](#r1)[[2]](#r2)

<a id="tr-06"></a>
## `TR-06` User Stories & Use Cases
<!-- Testable Sentences |  | How the cards on a team's wall relate to the numbered sentences -->
In most teams you won't meet numbered sentences first. You'll meet two other forms. They aren't rivals, each one records something else:

| Form | Example | What it's good for | What it leaves open |
|---|---|---|---|
| **User story** | "As a buyer, I want to cancel my order, so that I don't pay for a second kettle." | it says who, and *what for*. It starts a talk | every one of the nine questions |
| **Acceptance criteria** | R6, R7 and R15, on the back of the same card | they say when the story is done | which cells nobody thought of |
| **Use case** | actor: buyer. Normal way: five steps. Exceptions: "2a. The parcel is packed: ..." | it shows the whole way with its branches | exceptions that nobody wrote down |

A story without criteria is "a comfortable suit". Criteria without a story are a slip without the word "wedding": exact, and nobody knows what for. For a small change, a story with three criteria is enough. For something with states and several actors, add the table of the topic about [state tables](#di-11). The drawn form of use cases has [its own page](../../../low-level-design/uml-diagrams/use-case-diagrams/README.md).

<a id="tr-07"></a>
## `TR-07` Vague Words
<!-- Testable Sentences |  | Which words hide a disagreement, and what to ask when you hear one -->
"Comfortable" was the word that cost Piet his buttons. In software it's other words. You don't have to know the answer when you hear one. You have to stop and ask.

| Word | What two people hear | Ask | A sentence that can fail |
|---|---|---|---|
| "**support** gift cards" | accept them / sell them too | what does a person do with it? | the buyer can pay a part of an order with one gift card |
| "**manage** addresses" | change them / delete them too | which buttons are there? | the buyer can change the street until the label is printed |
| "**all** orders" | of this year / since 2009 | how old is the oldest? | the list shows the orders of the last 10 years, newest first |
| "**immediately**" | in the same second / the same day | who notices if it takes an hour? | a refund of up to 200 EUR leaves the shop within an hour of the cancellation |
| "**etc.**" | "you know what I mean" / nothing | what's the next item? | a complete list |
| "**the user**" | the buyer / the person who gets the gift | can those be two people? | only the buyer sees the price |
| "**normally**" | always / mostly | and when not? | two sentences, one for each case |

The most dangerous ones aren't adjectives. *The user*, *the order* and *delivered* sound exact, and everybody nods. In the warehouse "delivered" may mean that the van has left, and for Jonah it means that the parcel is in his hands. The cure is a list with one meaning for each word ("delivered: the parcel was scanned at the door"), which everybody uses in talks, on pages and in the program. It has a name, [ubiquitous language](../../domain-driven-design/ubiquitous-language/README.md).

<a id="tr-08"></a>
## `TR-08` Requirement vs Solution
<!-- Testable Sentences |  | When "send it to a queue" was never a requirement -->
"Take horsehair for the lining" isn't a wish about the suit. The wish behind it is on the slip as sentence 6: *after ten evenings it still has its shape*. So the tailor can choose the lining, and perhaps he knows something better than horsehair.

Ask "what for?" until the answer is something that a person outside the team can see:

| What was asked for | What for? | The requirement |
|---|---|---|
| "We need an **export button**." | I send the numbers to my accountant every Monday. | the accountant has last week's sales on Monday at 8 |
| "Put the cancellations into a **queue**." | Last month `payments` was down, and 40 refunds got lost. | a refund arrives even if `payments` is down when the buyer cancels |
| "Add a **column** `reason`." | We want to know why people cancel. | the team sees each week how often each reason was chosen |

(The three stories are invented.) In the first row the button isn't built at all: the shop sends the numbers by itself. In the second row a queue may well be the right answer. But now it can be compared with others, and a test can say whether it does its job.

**The check**: can you think of two different programs that fulfill the sentence? If only one can, it's probably a solution.

**When the solution is the requirement.** "The bank takes files in this format and in no other" leaves no choice. The law, a contract and a system that you can't change are real limits. Write them down as such, with the place where they come from. They're [constraints](../constraints-assumptions/README.md).

<a id="di-09"></a>
## `DI-09` Hidden Decisions
<!-- Discovery | How to find what nobody said | What the sentence "customers can cancel an order" leaves open -->
Mr. Amadeu had nine questions for "a comfortable suit". Here are nine for "customers can cancel an order". Who asks them in the first week needs an afternoon. Who doesn't, gets them one at a time, from people who are angry.

| # | Question | Maré's answer | Who decided |
|---:|---|---|---|
| 1 | Who may cancel? | the buyer, and support when the buyer asks. Not the person who gets the gift | product |
| 2 | Until when? | until the label is printed | warehouse |
| 3 | The whole order or a single cup? | the whole order, in the first version | product |
| 4 | How much money comes back, and to where? | everything that was paid, to the card that paid | finance |
| 5 | When? | the refund leaves within an hour, above 200 EUR after a person has looked. When the bank shows it isn't up to the shop | finance |
| 6 | What about the things that are off the shelf already? | the picker's screen says "put it back" | warehouse |
| 7 | What does the buyer read? | "Canceled. 73.00 EUR are on their way back", with the order number | product |
| 8 | And if it's too late? | the reason, and how to send the parcel back free of charge | product, legal |
| 9 | And if the buyer presses twice, or the bank says yes only *after* the cancellation? | the second press changes nothing. The late money goes back | engineering |

Four kinds of questions find most of them, for any wish:

- **Who** else? (support, a child, a thief)
- **When not?** (too early, too late, twice)
- **And then?** (the money, the shelf, the message)
- **What if the other side fails?** (the bank, the van, the phone in a tunnel)

Look at the last column. An engineer can answer question 9 alone. Question 2 belongs to the warehouse, because only they know that after the label nobody finds the parcel again. An answer from the wrong person is worse than an open question: it looks finished.

<a id="di-10"></a>
## `DI-10` State Table
<!-- Discovery |  | How a table finds the rules that nobody thought of -->
Questions depend on who asks them. A table doesn't. Write the states in the top row, everything that can happen in the left column, and ask every cell the same question: *and now?*

First the normal way of an order, which everybody has in mind:

```mermaid
stateDiagram-v2
    direction LR
    [*] --> placed
    placed --> paid: R1 bank says yes
    paid --> picking: R2 picker starts
    picking --> packed: R3 label
    packed --> van: R4 van leaves
    van --> delivered: R5 at the door
    van: in the van
```
*Figure 7: Five sentences, five arrows. It looks complete, because the picture has no room for what's missing.*

Maré's team wrote ten sentences and thought that they were done. R1 to R5 are the arrows above. The other five:

- **R6**: canceled while placed, paid or picking: the order is canceled, what was paid goes back.
- **R7**: canceled while packed or in the van: refused, with the way to send it back.
- **R8**: the bank says no to a placed order: canceled, the buyer is told.
- **R9**: the shelf is empty while paid or picking: canceled, what was paid goes back.
- **R10**: the parcel comes back from the van or after the delivery: returned, what was paid goes back.

Then they laid them on the table:

![A table of ten events and eight states. 15 cells carry the number of a sentence, 65 carry a question mark. The row address changes is empty](./figures/ten-sentences.svg)
*Figure 8: Ten good sentences decide 15 of 80 cells. The row "address changes" is empty from left to right. Counted by step2.py.*

Count a row by hand: "customer cancels" has 3 cells with R6 and 2 with R7, so 5 of 8 are decided. All ten rows together make 15 of 8 × 10 = 80, which is 19 %.

The other 65 aren't all equally interesting. Three kinds are in there:

- **Forgotten wishes.** Nobody thought of the address. That's a whole feature.
- **Old news.** The bank reports the same payment twice. Programs on a network [repeat themselves](../../../apis-backend/correctness-patterns/idempotency/README.md) when they don't hear an answer, so this happens every day.
- **"That can't happen."** A van leaves with an order that's still being picked. It can: somebody put the label on the wrong parcel. Then you'd rather have a person look at it than a program that crashes, or one that says nothing.

**When you need the table**: whenever a thing has more than three states and other people or programs act on it, such as orders, payments, bookings, accounts. A page that only shows opening hours doesn't need one.

<a id="di-11"></a>
## `DI-11` Where a Requirement Comes From
<!-- Discovery |  | How to tell a law from a habit, and what that changes -->
"It has to be like this" can mean five different things. Before you build it, or drop it, ask who says so:

| Origin | Example at Maré | How to find out | Can it be dropped? |
|---|---|---|---|
| **A law** | a button to withdraw from the purchase | ask for the paragraph, read it | no |
| **A contract** | the parcel service takes parcels until 18:00 | ask for the page | only by talking to the other side |
| **A complaint** | 300 calls a month: "where's my refund?" | read ten of them | yes, but the calls stay |
| **A habit** | "a manager has to approve each refund" | ask when it last said no | often |
| **A guess** | "people want to cancel single cups" | ask for the number behind it | test it first, for a few people |

The dangerous mix-up is a guess that's told like a law. Write the origin next to each sentence. In two years it decides whether somebody may delete it.

**A law as a requirement.** Consumers in the EU who buy something online can withdraw from the purchase within 14 days after they receive it, without giving a reason. There are exceptions, and a suit made to measure is one of them. [[4]](#r4) Since 19 June 2026 the countries of the EU have to apply a rule that says *how*: with a button. It stands in Directive (EU) 2023/2673, and it reads almost like a slip of Mr. Amadeu's: [[16]](#r16)

- The function is easy to read and labeled "withdraw from contract here", or with other words that clearly say the same.
- It's there *all the time* while the right to withdraw runs, in a prominent place and easy to reach.
- The buyer can give, or confirm, a name, the contract, and an address for the answer. Then comes a second button, "confirm withdrawal".
- The shop sends a confirmation *without undue delay*, in a form that the buyer can keep, such as a mail, with the content, the date and the time.

A directive is an order to the countries, and each one writes it into its own law. Germany's version is § 356a of its civil code. There the buyer can name the contract *or a part of it*, so Jonah may name only the cups. [[3]](#r3)

For a shop like Maré this means a second button. "Cancel" stops the parcel, with R6 and R7. "Withdraw" is a declaration that counts even if the parcel can't be stopped. A shop that hides its only button as soon as the label is printed would break the second sentence. And look at the words: "easy to read" and "prominent" are vague, also in a law. Maré needs sentences of its own for them, such as "the button is on the page of the order, and nobody has to scroll to see it". The table on this page shows only "cancel". Exercise 2 adds the second button, and shows what happens if a team forgets its rules. Whether your shop is affected is a question for a lawyer. That there *is* a question is what you have to notice.

Sources: [[3]](#r3)[[4]](#r4)[[16]](#r16)

<a id="di-12"></a>
## `DI-12` Conflicts & Out-of-Scope List
<!-- Discovery |  | Who decides when two people want opposite things, and why a no has to be written down -->
Two good wishes can exclude each other. Support wants every refund to leave at once, because then nobody calls. The people who fight fraud want to look at it first, because of a trick: somebody pays with a stolen card, cancels, and asks for the money on their own card. An engineer can't settle this by thinking harder. It needs one person with a name who decides, and a sentence that says what was decided:

> **R6a.** Refunds go only to the card that paid. **R6b.** Up to 200 EUR they leave without a check. Above that a person looks first, within one working day. *Decided by the head of payments.*

Often the conflict disappears when you split the cases, as here: nearly all orders are small, and the risk is in the large ones. If it can't be split, one side loses, and the list says which one and why.

The same list has a second half, what Maré does *not* build:

| Not in the first version | Reason | Look again |
|---|---|---|
| Canceling single items | needs a state for each item instead of each order. (Withdrawing by law is another button, and in Germany a part is allowed there) | when support counts more than 500 such calls a month |
| Undoing a cancellation | the things may be sold already. Order again takes a minute | never |
| Cancellation by phone without an account | we can't tell who's calling | when the law asks for it |

A no shapes a design more than most yeses. "No single items" means that *canceling* needs one state per order and one table of 80 cells. A yes would mean a state for each cup. But only a wish can be refused, and not a law: when a buyer in Germany withdraws from a part of the purchase, Maré has to note which cups, when, and how much goes back, next to the state of the order.

Whoever says no silently gets the question again in the last week before the release, and then it's an "oversight".

<a id="di-13"></a>
## `DI-13` First Version
<!-- Discovery |  | What to build first, and what a person can do by hand until then -->
Jonah got jacket and trousers for Saturday. The waistcoat came later. He didn't get two sleeves on Saturday and the rest of the jacket the week after.

The first version is a thin line through *all* parts, from the first click to the parcel at the door. For Maré that's R1 to R5. After that money moves and customers get their things. R6 and R7 come next, because a shop that takes orders and can't stop them makes people angry.

And the rest? A person can do it, for a while. That's a rule too, and Maré wrote it down as R16: *whatever no other sentence covers changes nothing, and goes on the list of the operations team.* What does that cost, if 1 order in 1,000 needs it, and a person takes 5 minutes for each?

| Orders a day | Cases a day | Work a day | People, at 7 hours each |
|---:|---:|---:|---:|
| 1,000 | 1 | 5 minutes | one, on the side |
| 100,000 | 100 | 8.3 hours | 2 |
| 1,000,000 | 1,000 | 83 hours | 12 |

By hand: 1,000 × 5 min = 5,000 min = 83.3 h, and 83.3 / 7 = 11.9. So "somebody looks at it" is an excellent rule for a young shop and a poor one for Maré, unless the most frequent cases get sentences of their own. The list of the team shows which ones those are.

<a id="di-14"></a>
## `DI-14` Requirements as Design Drivers
<!-- Discovery |  | Which sentences create a queue, an index or a second table, and what to ask before drawing -->
Most sentences don't change the drawing of a system. "The buyer sees the amount" is a line on a page. A few decide what has to be built, and those are the ones to find first:

| Sentence | What it forces |
|---|---|
| R3 and R6: the label and the cancellation exclude each other | one place that knows the state, and one statement that looks and changes together (Level 3 shows it) |
| A refund arrives even if `payments` is down | the errand "pay back 73 EUR" is written down in the same database, together with the cancellation. A second program reads these errands and tries each one until it works. Each errand has a number, so that `payments` can tell a second try from a second refund. Such a list is called an [outbox](../../../distributed-systems/transaction-protocols/transactional-outbox/README.md) |
| R14: money that comes for a canceled order goes back | news from the bank must carry the order number, and be recognized when it comes twice |
| Support can see who canceled, and when | a table with the history, not only the current state |
| The buyer finds orders of the last 10 years by the name of a thing | a second list, sorted by words, that says for "kettle" in which orders it is: a [search index](../../../data-storage/index-types/inverted-indexes/README.md) |

**Before you draw anything**, in a real project or in an interview, five questions sort this out:

1. Who are the users, and what does each of them want to get done?
2. What are the three things that it must do on the first day?
3. What does it explicitly not do?
4. Which things have states, and who can change them at the same time?
5. What happens if a step is lost, comes twice, or comes too late?

Then say your list out loud, and let the other person correct it. Two minutes are enough. After that come the numbers. How fast and how reliable it has to be is the topic of [non-functional requirements](../non-functional-requirements/README.md). Who reads and writes what, and how often, is called [access patterns](../access-patterns-read-write-ratio/README.md).

One question is still open. The label may only be printed if nobody has canceled, and an order may only be canceled if no label is printed. What if both happen in the same second?

# Level 3: Under the hood
Tuesday, 14:03. Jonah presses "Cancel", and in the warehouse somebody scans his parcel.

<a id="mc-15"></a>
## `MC-15` Cancel Meets Label
<!-- Mechanism | One second in slow motion | Which rule wins when two events hit the same order -->
Two wishes run toward the same row. If the shop says yes to both, Jonah gets his 73 EUR back *and* a kettle. R6 and R3 exclude each other, so one of them has to come first, and the other one has to hear about it.

![Seven steps. Jonah presses cancel at 0 ms. Station 4 asks for a label at 15 ms, reaches the row first and changes it to packed at 37 ms. At 57 ms the printer starts. At 62 ms Jonah's press finds packed and changes nothing. At 123 ms he reads why. At 2,057 ms the label is out](./figures/fourteen-o-three.svg)
*Figure 9: Jonah was first with his thumb, the station was first at the row. The row decides. Times computed by clock.py.*

The same second as a table:

```text
$ python3 clock.py
     0 ms  Jonah presses 'cancel'
    15 ms  station 4 scans the parcel and asks for a label
    35 ms  the station's question reaches the row, state 'picking'
    37 ms  1 row changed: 'packed', R3
    57 ms  the station hears yes, the printer starts
    60 ms  Jonah's press reaches the row, state 'packed'
    62 ms  0 rows changed: too late, R7
    63 ms  the answer 409 leaves
   123 ms  Jonah reads why, and what he can do
 2,057 ms  the label is out
```

By hand: the station's question needs 15 + 20 = 35 ms, Jonah's 0 + 60 = 60 ms. So the station wins by 25 ms, although it started 15 ms later.

Two details make this safe:

- **Look and change are one statement.** Programs talk to a database in a language called SQL. The station sends this:

  ```sql
  UPDATE orders SET state = 'packed' WHERE id = 7214 AND state = 'picking'
  ```

  In words: *take the order 7214, but only if it's being picked, and make it packed.* It changes one row or none, and the database reports how many. 1 is "yes", 0 is "too late". Two such statements can't change the same row at the same time: the second one waits until the first is done, and then checks its condition again, on the new row. PostgreSQL, the database of Maré, describes this for its default setting, *Read Committed*. In its stricter settings (*Repeatable Read* and *Serializable*) the second statement gets an error instead of 0 rows, and the program has to start its transaction again. [[14]](#r14)
- **The printer waits for the yes.** A row can be changed back, a printed label is a thing in the world. So the state comes first and the paper second. If the station's computer dies in between, the order says "packed" and has no label. That's the better mistake: the parcel lies on the table, and a second scan prints the label without changing the state.

A refund is a thing in the world as well. So the cancellation and the errand "pay back 73 EUR" are written in one go, and the money is sent afterwards:

```sql
BEGIN;
UPDATE orders SET state = 'canceled'
  WHERE id = 7214 AND state IN ('placed', 'paid', 'picking');
-- only if this changed 1 row:
INSERT INTO errands (refund_key, order_id, cents) VALUES ('7214-refund-P1', 7214, 7300);
COMMIT;
```

Between `BEGIN` and `COMMIT` everything counts together or not at all. That's a transaction. The `refund_key` is for the case in which `payments` has paid but its answer gets lost: the errand is sent again, `payments` finds the key in its own table, and answers with the first result without paying twice. Such a key makes the call [idempotent](../../../apis-backend/correctness-patterns/idempotency/README.md). The little program of this page leaves the errand out and only prints the sum.

The careless version looks first, decides in the program, and writes later. Both programs look at 'picking', and both write:

```text
$ python3 step5.py careless
station: prints the label
phone:   200 OK, 73.00 EUR go back
in the database: canceled
```

The database says "canceled", the parcel leaves, and no error stands anywhere. The result depends on which of two programs is a little faster, and that's called a [race condition](../../../low-level-design/concurrency-basics/race-conditions-critical-sections/README.md). How often does it happen?

```text
$ python3 race.py
only the page looked, 60 s ago   window 60.000 s    150.00 a day   54,750.0 a year
server looks, writes 8 ms later  window  0.016 s      0.04 a day       14.6 a year
look and write in one statement  window  0.000 s      0.00 a day        0.0 a year
by dice, for the 8 ms: 14.6 a year
```

By hand for the second row: with 8 ms between look and write, a cancellation collides if it comes less than 8 ms before or after the station, so the window is 16 ms wide. Picking lasts 2,400 s, and 6,000 people a day press in that time: 6,000 × 0.016 / 2,400 = 0.04 a day, 14.6 a year. (That assumes that the presses are spread evenly over the 40 minutes.)

One every 25 days is the worst kind of number. No test finds it, nobody can repeat it, and each case costs a kettle. The first row is worse and easier to find: there only the page looked, a minute ago, showed the button, and the server believed it. That makes 150 a day.

Sources: [[14]](#r14)

<a id="mc-16"></a>
## `MC-16` One Rule in Four Forms
<!-- Mechanism |  | How the same sentence looks on paper, as a test, as a row and as bytes on the wire -->
R7 is what Jonah meets that day. It exists in four forms, for four readers. If they say different things, the last one is what customers get.

**1. The sentence**, for everybody:

> **R7. While** an order is packed or in the van, **when** its buyer cancels it, **the shop shall** leave the order as it is, say that it's too late, and show how to send the parcel back free of charge.

**2. The scenario**, for the test. This form is called Gherkin. Its words *Given*, *When* and *Then* stand for the situation, the event and the result, and a program called Cucumber runs each line as a piece of code: [[5]](#r5)

```gherkin
Feature: Cancel an order

  @R7
  Scenario Outline: The label is printed already
    Given order 7214 is in the state "<state>"
    When its buyer cancels it
    Then the answer is 409
    And order 7214 is still in the state "<state>"
    And the answer shows the page "/orders/7214/return"
    And no money leaves

    Examples:
      | state      |
      | packed     |
      | in the van |
```

The last line of the *Then* part is the one that's usually missing. A test that only looks at the answer passes, too, if the shop says "too late" and pays all the same.

**3. The row in the table**, for the program:

| State | Event | New state | Action | Rule |
|---|---|---|---|---|
| packed | customer cancels | packed | refuse, show the way back | R7 |
| in the van | customer cancels | in the van | refuse, show the way back | R7 |

**4. The answer**, for Jonah's phone. The first line is the result, the next two say what follows, and between the braces are pairs of a name and a value. That form is called JSON, and nearly every program can read it. This is what step 5 of the program below answers when the label was first:

```text
$ python3 step5.py label-first
station: prints the label
HTTP/1.1 409 Conflict
Content-Type: application/problem+json
Content-Length: 285

{
  "type": "https://mare.example/problems/too-late-to-cancel",
  "title": "This order can't be canceled any more",
  "status": 409,
  "detail": "Your parcel is packed. You can send it back free of charge.",
  "rule": "R7",
  "state": "packed",
  "return_page": "/orders/7214/return"
}
in the database: packed
```

- **409 Conflict** means that the request can't be completed "due to a conflict with the current state of the target resource". The standard also says that the answer should tell the user enough to recognize the source of the conflict. [[6]](#r6) A 400 would say "your request is wrong", and it isn't. A 500 would say "we're broken", and the phone would try again.
- **`application/problem+json`** is a standard form for errors, with `type`, `title`, `status` and `detail`. Fields of your own are allowed: here `rule`, `state` and `return_page`. [[7]](#r7) The page shows `detail`, programs look at `type`.
- **`rule`** is the trace. When Jonah calls, support reads "R7" and finds the sentence, the reason and the person who decided it.
- **`return_page`** is the second half of R7. A refusal without a way out is only half a rule.

The text depends on the state that was found. For a parcel that has arrived, the same function answers with R15 and other words. If it said "your parcel is packed" to everybody, a person with the kettle in their hands would call.

Had Jonah been first at the row, the same program would have said:

```text
$ python3 step5.py cancel-first
HTTP/1.1 200 OK
Content-Type: application/json
Content-Length: 67

{
  "order": 7214,
  "state": "canceled",
  "refund": "73.00 EUR"
}
station: prints nothing, its screen says: put it back, canceled
in the database: canceled
```

Now the station is the one that's too late, and it needs an answer of its own. "Put it back" is part of the requirement, although no customer ever sees it.

Sources: [[5]](#r5)[[6]](#r6)[[7]](#r7)

<a id="mc-17"></a>
## `MC-17` Cell Coverage
<!-- Mechanism |  | How many sentences it takes to fill 80 cells, and what the last one hides -->
How far do sentences carry? Count the cells after each one.

![Bars for R1 to R16. After R5 5 cells are decided, after R10 15, after R12 23, after R13 37, after R15 40, and with R16 all 80](./figures/growth.svg)
*Figure 10: The normal way fills 5 cells and ten sentences fill 15. The jump at the end isn't knowledge, it's the catch-all. Computed by step3.py growth.*

After the ten sentences, Maré's team asked about the empty cells, row by row, and wrote six more:

- **R11, R12**: the address can be changed until the label is printed, and after that the shop says why not. (8 cells)
- **R13**: news that we've had before changes nothing. (14 cells)
- **R14**: money that no order is waiting for goes back. The bank says yes to a canceled order, or somebody has paid twice. (1 cell of its own)
- **R15**: canceled after the delivery or the return: refused, with the return page. (2 cells)
- **R16**: everything else changes nothing, and a person looks at it. (40 cells)

![The same table with 80 filled cells. 40 of them carry R16, 14 carry R13, and a single one carries R14: the bank says yes to an order that is canceled](./figures/all-cells.svg)
*Figure 11: The gray cells are decided too: a person looks. The orange one is the most expensive cell of the table. Computed by step3.py.*

R13 by hand: a repeated "yes" from the bank is old news in 6 states (paid, picking, packed, in the van, delivered, returned), and that's 6 cells. In picking, packed, in the van, delivered and returned, the event that led there can come twice: 5 cells. An order can get to *canceled* in three ways (the buyer, the bank's no, the empty shelf), and each can be reported again: 3 cells. 6 + 5 + 3 = 14.

**The orange cell.** Jonah cancels while the bank is still thinking, so the order goes from *placed* to *canceled*, and no money has come yet. A second later the bank says yes. For the program this looks like old news, but it's the first time: the shop now has 73 EUR for an order that doesn't exist any more. That's why R14 says "what was paid goes back", and not "73 EUR". The shop computes the sum as *paid, minus refunds that are already ordered, minus the price if the order is still alive*. "Ordered" matters: a refund may wait for an hour, or for a person who looks at it. If the shop only subtracted what has *left*, and the bank repeated its yes during that hour, the money would go back twice. And each payment has a number, so that the same one counts once. Step 4 below plays three stories:

```text
$ python3 step4.py
16 examples passed, 0 failed
One order:
  customer cancels  -> canceled  R6   give back what was paid: 0 EUR
  bank says yes P1  -> canceled  R14  give back what was paid: 73 EUR
One order:
  bank says yes P1  -> paid      R1   thank the customer
  customer cancels  -> canceled  R6   give back what was paid: 73 EUR
  bank says yes P1  -> canceled  R14  give back what was paid: 0 EUR
One order:
  bank says yes P1  -> paid      R1   thank the customer
  bank says yes P2  -> paid      R14  give back what was paid: 73 EUR
```

In the first one the money comes after the cancellation, and 73 EUR go back once. In the second one Jonah had paid, the refund is ordered at once, and the repeated yes for payment P1 adds 0.

The third story shows a limit of the table. The cell "paid, and the bank says yes" says R13, old news. That's right if the bank repeats itself. But here the yes has a *new* number, P2: Jonah pressed "Pay" twice, and the shop has 146 EUR. One name, "bank says yes", stands for two different events, and the state alone can't tell them apart. The program has to look at the number, and then R14 gives 73 EUR back. So ask of each row: *is this really one event?*

**Covered isn't right.** The program can prove that each cell has an answer. Whether it's the answer that people want, only people can say. And 40 of 80 cells have a sentence that somebody thought about. For the other 40 the honest statement is: "we don't know, and we've organized who finds out".

**What the table costs when it grows.** A new event adds 8 cells, a new state 10. Those are easy to look through. What makes it explode is a second thing with states *inside* the order, and that's the next topic.

<a id="mc-18"></a>
## `MC-18` Unwritten Assumptions
<!-- Mechanism |  | How a sentence that nobody wrote down breaks a design a year later -->
Every list of requirements rests on sentences that nobody wrote, because they were too obvious. Maré's was: *an order is one parcel*. It was true for years. Then Maré opened a second warehouse, and the cups came from there. (Maré and this story are invented.)

![Order 7214 has two parcels. The kettle is delivered, the cups are still being picked. For the first the rule says refuse, for the second it says money back, so the order as a whole has no single state](./figures/two-parcels.svg)
*Figure 12: Two correct rules, one order, two answers. Not a line of the old program is wrong. The sentence under it isn't true any more.*

Two parcels with 8 states each make 8 × 8 = 64 pairs, and for 46 of them the two parcels stand under different rules for "customer cancels" (exercise 3 counts them). So this isn't a special case that needs an `if`. The state belongs to the *parcel*, and the order only collects them. That changes the table in the database, the answers to the phone and every report, for a sentence that would have taken one line in the first week: "We assume that an order is one parcel. If this changes, the state has to move."

**How a real platform writes it down.** Shopify is a platform on which other people run their shops. In the documentation of its function `orderCancel` (version 2026-10) the limits stand in plain words. An order can only be canceled if it hasn't been canceled already, has no pending payment authorizations, has no active returns in progress, and has no outstanding fulfillments that can't be canceled. A "fulfillment" is a shipment of one or more things from the order, and an order can have several of them, for example when the things come from different places. [[15]](#r15) A cancellation can't be reversed. For giving back the money for single items it names another function. [[8]](#r8) You can read Maré's questions 2, 3 and 9 in it, and "never" in the list of things not built.

**Assumptions about numbers** are the most dangerous ones, because a number looks like a fact. "An order has at most 50 items." "A name fits into 40 characters." "This value never gets larger than 32,767." For each limit in the program, there are three things to write down:

1. the limit itself, and where it comes from ("measured in the old shop", "the size of the field"),
2. what happens beyond it: refuse, cut off, crash,
3. who has to look at it again *when the program moves to a new place*.

The third one is what the first real case below was missing. The neighbor page about [constraints and assumptions](../constraints-assumptions/README.md) has more on such lists.

Sources: [[8]](#r8)[[15]](#r15)

<a id="ta-19"></a>
## `TA-19` Acceptance Tests & Trace
<!-- Traceability | How a sentence survives its author | What shows that every sentence is still true, and still there -->
Jonah tried on every sentence of his slip on Thursday. A program has a fitting before *every* release, because each change can break a sentence that was true yesterday. That's an [acceptance test](../../../engineering-craft/test-levels/acceptance-tests/README.md): it checks a sentence from the outside, the way a customer would.

The number ties everything together. It stands in the list, in the name or tag of the test, in the table of rules, and in the log:

```mermaid
flowchart LR
    W["Wish<br/>'can cancel'"] --> S["Sentence R14<br/>+ who decided"]
    S --> T["Test<br/>tagged R14"]
    S --> C["Code<br/>row R14"]
    C --> A["Answer and log<br/>rule: R14"]
    T -. "checks" .-> C
    A -. "a customer calls" .-> S
```
*Figure 13: Follow the arrows forward to see whether a sentence was built. Follow them back to see why something is there.*

A list of tests that are all green can still hide something. Suppose that somebody tidies up and thinks: "R14, one single cell, that's surely covered by R13." They delete the sentence, and the example that belonged to it, because it doesn't fit any more:

```text
$ python3 step4.py without R14
15 examples passed, 0 failed
SIGNED, BUT NO EXAMPLE: R14
One order:
  customer cancels  -> canceled  R6   give back what was paid: 0 EUR
  bank says yes P1  -> canceled  R13  nothing, it's old news
One order:
  bank says yes P1  -> paid      R1   thank the customer
  customer cancels  -> canceled  R6   give back what was paid: 73 EUR
  bank says yes P1  -> canceled  R13  nothing, it's old news
One order:
  bank says yes P1  -> paid      R1   thank the customer
  bank says yes P2  -> paid      R13  nothing, it's old news
```

0 failed. But look at the first and the third story: the late money and the double payment now count as "old news", and the shop keeps 73 EUR each time. No test can notice that something is gone, because no test knows that the sentence ever existed. What finds it is the second line, a comparison with the list that was *signed*. That list lies in another place, and nobody changes it on the side. This is what "trace" means in practice: a few lines that run before each release and ask two questions.

- Which signed sentence has no test? Then it was forgotten or deleted.
- Which rule has no signed sentence? Then somebody decided alone, as here, where picking starts before the money is there:

```text
$ python3 step4.py unsigned
16 examples passed, 0 failed
IN THE TABLE, BUT NOT SIGNED: R17
```

**Who writes the expected result?** A person, from the sentence. It's tempting to let the program make its tests from its own table. Then both sides of the comparison come from the same place, and the test is green whatever the table says. It's like asking Lin whether Lin cut well. So the 16 examples in step 4 are typed by hand. Here somebody has changed R7 in the table by mistake:

```text
$ python3 step4.py wrong
R7 FAILED: packed / customer cancels: wanted packed, got canceled, give back what was paid
15 examples passed, 1 failed
```

One example per sentence is the least. The best ones stand at a border: R6 in the *last* state in which canceling is possible, and R7 in the first in which it isn't.

**Sentences between two teams** need this most. If R3 says "the warehouse sends the weight in grams", then a test on the side of `orders` with a value that `orders` made up proves nothing. The test has to take a file that the *other* program really wrote. The second real case below is about a sentence that was written, correct, known, and never checked in this way.

**What it costs.** A number per sentence and a tag per test are nearly free. Large tables that link each line of code to a paragraph are not: they're out of date after a month, except where a law or a license pays for them, as in aircraft and medical devices. For a web shop, number the sentences that can cost money or break a promise, and leave the color of the button alone.

<a id="ta-20"></a>
## `TA-20` Requirement Changes
<!-- Traceability |  | How a list may change, and what "100 times more expensive" is worth -->
Requirements change, because the world does, and because people see the first version and only then know what they want. The slip isn't there to prevent that. It's there so that a change is *seen*: it has a date, a price, and somebody who said yes.

What works is small:

1. **A state that counts.** Version 1 of the list is signed. From then on there are changes to version 1, not "the current idea".
2. **A price before the yes.** "Single items can be canceled" means: a state per item, 3 programs to change, 5 weeks. Then the person who wants it decides again.
3. **Something goes out when something comes in**, or the date moves. Otherwise the list grows and the date is a lie.
4. **Short distances.** The less time lies between a sentence and a program that people can touch, the fewer sentences are guesses.

**"Fixing it later costs 100 times more."** You'll hear this sentence with great certainty. A study from 2016 went back to where it comes from: [[9]](#r9)

| When | What was said | What can be checked today |
|---|---|---|
| 1976 | the effect is reported for the first time, in a time of punch cards | |
| late 1970s | a famous curve with data from large systems at IBM, TRW, GTE and Bell Labs | the points behind it aren't published |
| 1995 to 2007 | several other studies report it too, among them one of five NASA projects | mostly not, their raw data can't be had any more |
| later workshops | people from Toshiba and IBM name 137 and 117 times for large projects | the raw data wasn't given |
| 2006 to 2014 | the study's own data: 171 projects | no evidence that issues which stayed longer took consistently or substantially more work |

This doesn't mean that late is as good as early. The data of the 171 projects ends *before* the program is delivered, so it says nothing direct about mistakes that customers find. All of them used one careful method, the Team Software Process, which the employer of two of the authors teaches. Most were small and short: the median is 61 days in the paper's table, and 46 days in another place of its text. And it measured the work of fixing, not a lost rocket or a broken law. A useful rule is narrower: *a mistake gets expensive when something has been built on it that can't be changed any more*. The label is printed, the data is stored for ten years, other companies call your program. Ask about those things first. The rest can be tried out.

**When a list is the wrong tool.** If nobody knows yet whether people want the thing at all, forty perfect sentences are forty guesses. Then build the smallest thing that gives an answer, show it to a few people, and write the sentences afterwards, for what's kept.

Sources: [[9]](#r9)

<a id="rc-21"></a>
## `RC-21` Ariane 501, 1996
<!-- Real Cases | What it looks like when a sentence is missing | A limit that was true for the old rocket, and that nobody wrote down for the new one -->
**What people saw.** On 4 June 1996 the first Ariane 5 took off. About 40 seconds after the start of the flight sequence, at a height of about 3,700 m, it veered off its path, broke up and exploded. [[10]](#r10)

**What happened inside.** H0 is the start of the sequence. The rocket leaves the ground about 7 seconds later: the report gives the same moment once as 36.7 s after H0 and once as "approx. 30 seconds after lift-off".

| Time | Event |
|---|---|
| H0 - 3 s | The two navigation computers switch to flight mode. A part of their program that aligns them while the rocket stands on the ground keeps running for 50 s, so for about 40 s into the flight. That was a requirement of Ariane 4. Ariane 5 didn't need it |
| H0 + 36.7 s | A value named BH, which has to do with the horizontal speed, is too large. It's converted from a number with 64 bits to a whole number with 16 bits, where it doesn't fit |
| in the same moment | The backup computer shuts itself down, as its specification asks after such an error. About 0.05 s later the active one fails for the same reason: it has the same hardware and the same program |
| right after | The active one now sends a message about its error, and the main computer reads it as flight data. The nozzles swing to their extreme position, and the rocket turns sharply |
| about H0 + 39 s | It begins to break up, and that sets off its self-destruction |

A whole number with 16 bits and a sign ends at 32,767. The program came from Ariane 4, and there BH couldn't get that large. Ariane 5 gains horizontal speed five times faster.

**The missing sentence.** The board names "specification and design errors" in the software of the navigation system. These points are about requirements:

- Seven values were at risk of such an overflow. Four were protected. Three weren't, and BH was one of them. The computer was to stay below 80 % load, so not everything was protected, and the partners believed that these three were limited by physics or had a large margin. For BH that was wrong. They had decided it together, but no reason stood in the code.
- It was "jointly agreed not to include the Ariane 5 trajectory data" in the requirements and the specification of the navigation system. So the document that should have said how fast the new rocket flies didn't say it.
- The specification also didn't mention the limits that came from the way the program was written.
- A test with the real path of Ariane 5 would have shown it. In the large tests on the ground, other programs played the part of the navigation computers.

**What the board recommended.** Switch the function off after the start, test with real equipment and realistic data, and find *all implicit assumptions* that the code makes about its values, and check them against how the equipment is used.

**In the tailor's shop**: Lin takes Jonah's pattern for a new customer, because it was tried on and was right. Nobody writes on the slip that the new one is a head taller.

Sources: [[10]](#r10)

<a id="rc-22"></a>
## `RC-22` Mars Climate Orbiter, 1999
<!-- Real Cases |  | A sentence that was written, correct, and never tried on -->
**What people saw.** On 23 September 1999, after nine months of flight, the probe went behind Mars as planned, to slow down there. The last signal came at about 09:04:52 UTC. It never came back. [[11]](#r11)

![Three people in protective suits and masks work on the Mars Climate Orbiter. It is taller than they are, with a large silver dish in front](./figures/mars-climate-orbiter.jpg)
*Figure 14: The Mars Climate Orbiter during the acoustic tests that simulate a launch. The mistake wasn't in this machine. The program on board used the right unit, the one on the ground didn't. Photo: NASA, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Mars_Climate_Orbiter_during_tests.jpg). Scaled down.*

**What happened inside.** During the flight, small thrusters fired again and again to keep the probe's flywheels in their range. Each time the probe got a tiny push. A program on the ground computed the size of the push and wrote it to a file. The navigators read the file to work out where the probe was.

**The cause.** The document that describes the file, the Software Interface Specification, asked for newton-seconds. The program wrote pound-seconds. One pound of force is 4.45 newtons, so each push was taken for 4.45 times smaller than it was. The pushes also came 10 to 14 times more often than the navigators had expected. The plan was a path whose lowest point is 226 km above Mars. An hour before the arrival, new measurements gave a height "as low as 110km". The probe could survive 80 km. Afterwards, with the right unit, 57 km came out.

![Four heights over Mars. The plan was 226 km. An hour before the arrival 110 km were computed. 80 km was the lowest that the probe could survive. With the right unit, 57 km came out](./figures/mars-heights.svg)
*Figure 15: Even the last estimate before the arrival still looked survivable. Heights to scale, from the board's report.*

**The sentence existed.** "The SIS, which was not followed," writes the board. Among the contributing causes it names a verification process that "did not adequately address ground software". The navigators assumed that the file was as the document said. For the first four months the files weren't used at all, because of other errors in their format.

**What the board recommended.** For the sister probe, the Mars Polar Lander: verify the units everywhere, and audit the software against that very document.

**In the tailor's shop**: "5 cm" stands on the slip, and the one who cuts has a ruler in inches. Everybody can read the slip. Nobody held the sleeve next to it.

Sources: [[11]](#r11)

<a id="rc-23"></a>
## `RC-23` Virtual Case File, 2005
<!-- Real Cases |  | A project without a version that counts, and with a scope that kept growing -->
**What people saw.** The FBI wanted to replace its paper case files with a program, the Virtual Case File, as a part of a larger project named Trilogy. In March 2005 it ended the effort, after three years and 170 million dollars. A successor was announced under a new name. [[12]](#r12)[[13]](#r13)

**What happened inside**, as the Inspector General of the Justice Department tells it:

| Time | Event |
|---|---|
| 2001 | Trilogy begins. The old programs are to get a new surface |
| after 11 September 2001 | The FBI sees that this won't be enough, and plans a new system, the Virtual Case File |
| December 2003 | The first delivery is due |
| January 2004 | Outside engineers look at the design and name 37 basic flaws. In one, spilling a can of soda on one server would also have hit its backup, which stood right below it |
| January to March 2005 | A small part is tried out in New Orleans and Baton Rouge |
| March 2005 | The end |

**The cause**, as far as it's about this page: the requirements of Trilogy, the whole project with its networks and computers, were "ill-defined and evolving as the project progressed". In the first years there was no firm baseline, which means no version that counts. A project manager said that the scope of Trilogy had grown by about 80 percent since the start. The audit also says that fully established requirements and firm dates in the contracts could have softened the effect of the changes. A year later, the report on the successor names "poorly defined design requirements" as one reason why the Virtual Case File itself failed. Both reports name other causes next to this one: changing leadership, weak oversight, too little engineering knowledge.

**What was changed.** For the successor, the FBI announced a delivery in four phases over 39 to 48 months, built from products that could be bought.

**The lesson isn't "never change".** After September 2001 the FBI *had* to change its plan. What was missing is what rule 1 and 2 of the topic about changes describe: a version that everybody knows, and a price before each yes.

**In the tailor's shop**: the customer comes in every day, and today it's a coat. Nobody writes a new slip, and the cloth is cut already.

Sources: [[12]](#r12)[[13]](#r13)

# Build your own
You build the table, let it find the holes, make tests from it, and then let two events collide. Python 3.9 or later, nothing to install. Put all files into one folder, open a terminal in it, and type what stands after the `$`.

<a id="by-24"></a>
## `BY-24` Order Machine in Five Steps
<!-- Build Your Own | From one sentence to a tested machine | A program that knows which questions are still open -->
**Step 1: one sentence, 80 cells.** Save this as `step1.py`:

```python
# Step 1: one sentence, laid on a table of everything that can happen
STATES = ["placed", "paid", "picking", "packed", "in the van", "delivered", "canceled", "returned"]
EVENTS = ["bank says yes", "picker starts", "label printed", "van leaves", "parcel at the door",
          "customer cancels", "bank says no", "shelf is empty", "address changes", "parcel comes back"]

# "Customers can cancel an order." In which states? The sentence doesn't say, so we write what we guess.
RULES = {("placed", "customer cancels"): "canceled"}

if __name__ == "__main__":
    cells = [(s, e) for e in EVENTS for s in STATES]
    print(len(STATES), "states x", len(EVENTS), "events =", len(cells), "cells")
    print("decided:", len(RULES), "  open:", len(cells) - len(RULES))
    print("open for 'customer cancels':", ", ".join(s for s in STATES if (s, "customer cancels") not in RULES))
```

```text
$ python3 step1.py
8 states x 10 events = 80 cells
decided: 1   open: 79
open for 'customer cancels': paid, picking, packed, in the van, delivered, canceled, returned
```

One wish decides one cell. Even in its own row, seven of eight cells are open.

**Step 2: ten numbered sentences.** This is `step2.py`, and the next ones are `step3.py`, `step4.py` and `step5.py`. Each one is a line of data: the states, the event, the new state, the action. `table` lays them out, and stops if two sentences want the same cell.

```python
# Step 2: ten numbered sentences. Which cells do they decide, and which does nobody decide?
from step1 import STATES, EVENTS

SAME = "same"                                     # the order stays in its state
SENTENCES = {                                     # number: (states, event, new state, what the shop does)
    "R1": (["placed"], "bank says yes", "paid", "thank the customer"),
    "R2": (["paid"], "picker starts", "picking", "show the shelf"),
    "R3": (["picking"], "label printed", "packed", "print the label"),
    "R4": (["packed"], "van leaves", "in the van", "mail the parcel number"),
    "R5": (["in the van"], "parcel at the door", "delivered", "note the date"),
    "R6": (["placed", "paid", "picking"], "customer cancels", "canceled", "give back what was paid"),
    "R7": (["packed", "in the van"], "customer cancels", SAME, "refuse, show the way back"),
    "R8": (["placed"], "bank says no", "canceled", "tell the customer"),
    "R9": (["paid", "picking"], "shelf is empty", "canceled", "give back what was paid"),
    "R10": (["in the van", "delivered"], "parcel comes back", "returned", "give back what was paid"),
}

def table(sentences):
    cells = {}
    for number, (states, event, new, action) in sentences.items():
        for state in states:
            if (state, event) in cells:           # two sentences for one cell: a person has to decide
                raise ValueError(f"{number} and {cells[state, event][0]} both decide {state} / {event}")
            cells[state, event] = (number, state if new == SAME else new, action)
    return cells

def show(cells):
    print(f"{'':19}" + "".join(f"{s:>11}" for s in STATES))
    for event in EVENTS:
        print(f"{event:19}" + "".join(f"{cells.get((s, event), ['.'])[0]:>11}" for s in STATES))
    print("decided:", len(cells), "of", len(STATES) * len(EVENTS))

if __name__ == "__main__":
    show(table(SENTENCES))
```

```text
$ python3 step2.py
                        placed       paid    picking     packed in the van  delivered   canceled   returned
bank says yes               R1          .          .          .          .          .          .          .
picker starts                .         R2          .          .          .          .          .          .
label printed                .          .         R3          .          .          .          .          .
van leaves                   .          .          .         R4          .          .          .          .
parcel at the door           .          .          .          .         R5          .          .          .
customer cancels            R6         R6         R6         R7         R7          .          .          .
bank says no                R8          .          .          .          .          .          .          .
shelf is empty               .         R9         R9          .          .          .          .          .
address changes              .          .          .          .          .          .          .          .
parcel comes back            .          .          .          .        R10        R10          .          .
decided: 15 of 80
```

Each dot is a question. Look at the row "address changes", and at the column "canceled".

**Step 3: ask, and write down the answers.** R13 and R16 aren't single cells but rules for many, so they're loops that fill only what's still empty.

```python
# Step 3: ask about the open cells, and write down the answers. Run: python3 step3.py   or   step3.py growth
import sys
from step1 import STATES, EVENTS
from step2 import SENTENCES, SAME, table, show

ALL = dict(SENTENCES)
ALL["R11"] = (["placed", "paid", "picking"], "address changes", SAME, "store the new address")
ALL["R12"] = (["packed", "in the van", "delivered", "canceled", "returned"], "address changes", SAME, "refuse, say why")
ALL["R14"] = (["canceled"], "bank says yes", SAME, "give back what was paid")
ALL["R15"] = (["delivered", "returned"], "customer cancels", SAME, "refuse, show the return page")
CAME_BY = [("paid", "bank says yes"), ("picking", "picker starts"), ("packed", "label printed"), ("in the van", "van leaves"),
           ("delivered", "parcel at the door"), ("returned", "parcel comes back"),
           ("canceled", "customer cancels"), ("canceled", "bank says no"), ("canceled", "shelf is empty")]

def full(without=None):                           # without="R14" leaves this sentence out
    cells = table({number: rule for number, rule in ALL.items() if number != without})
    for state, event in CAME_BY if without != "R13" else []:    # R13: old news changes nothing
        for old in (event, "bank says yes"):
            cells.setdefault((state, old), ("R13", state, "nothing, it's old news"))
    for event in EVENTS if without != "R16" else []:                    # R16: whatever is left goes to a person
        for state in STATES:
            cells.setdefault((state, event), ("R16", state, "put it on the list of the operations team"))
    return cells

def growth():                                     # cells decided after the first n sentences
    owner = [number for number, _, _ in full().values()]
    rows, total = [], 0
    for n in range(1, 17):
        total += owner.count(f"R{n}")
        rows.append((f"R{n}", owner.count(f"R{n}"), total))
    return rows

if __name__ == "__main__":
    if sys.argv[1:] == ["growth"]:
        for number, own, total in growth():
            print(f"{number:4} decides {own:2}   together {total:2} of 80 = {total / 80:4.0%}")
    else:
        show(full())
```

```text
$ python3 step3.py
                        placed       paid    picking     packed in the van  delivered   canceled   returned
bank says yes               R1        R13        R13        R13        R13        R13        R14        R13
picker starts              R16         R2        R13        R16        R16        R16        R16        R16
label printed              R16        R16         R3        R13        R16        R16        R16        R16
van leaves                 R16        R16        R16         R4        R13        R16        R16        R16
parcel at the door         R16        R16        R16        R16         R5        R13        R16        R16
customer cancels            R6         R6         R6         R7         R7        R15        R13        R15
bank says no                R8        R16        R16        R16        R16        R16        R13        R16
shelf is empty             R16         R9         R9        R16        R16        R16        R13        R16
address changes            R11        R11        R11        R12        R12        R12        R12        R12
parcel comes back          R16        R16        R16        R16        R10        R10        R16        R13
decided: 80 of 80
```

R16 comes last on purpose. If it came first, it would take all cells, and nobody would ever see another hole.

**Step 4: a machine and its fitting.** `Order` looks up its cell, and counts the money. `EXAMPLES` is Jonah's slip for programs: one line per sentence, typed by a person. The loop puts an order into the state, lets the event happen, and compares.

```python
# Step 4: the order machine, and a fitting with examples that people wrote by hand.
# Run: python3 step4.py   or   step4.py without R14   or   step4.py wrong   or   step4.py unsigned
import sys
import step3

SIGNED = [f"R{n}" for n in range(1, 17)]           # the list that the product manager signed
EXAMPLES = [                                       # written from the sentences, not from the table
    ("R1", "placed", "bank says yes", "paid", "thank the customer"),
    ("R2", "paid", "picker starts", "picking", "show the shelf"),
    ("R3", "picking", "label printed", "packed", "print the label"),
    ("R4", "packed", "van leaves", "in the van", "mail the parcel number"),
    ("R5", "in the van", "parcel at the door", "delivered", "note the date"),
    ("R6", "picking", "customer cancels", "canceled", "give back what was paid"),
    ("R7", "packed", "customer cancels", "packed", "refuse, show the way back"),
    ("R8", "placed", "bank says no", "canceled", "tell the customer"),
    ("R9", "picking", "shelf is empty", "canceled", "give back what was paid"),
    ("R10", "in the van", "parcel comes back", "returned", "give back what was paid"),
    ("R11", "picking", "address changes", "picking", "store the new address"),
    ("R12", "packed", "address changes", "packed", "refuse, say why"),
    ("R13", "canceled", "customer cancels", "canceled", "nothing, it's old news"),
    ("R14", "canceled", "bank says yes", "canceled", "give back what was paid"),
    ("R15", "delivered", "customer cancels", "delivered", "refuse, show the return page"),
    ("R16", "packed", "bank says no", "packed", "put it on the list of the operations team")]

class Order:
    def __init__(self, cells, state="placed"):
        self.cells, self.state = cells, state
        self.paid, self.ordered = {}, 0            # payment number: euros. Refunds ordered so far, sent or not
    def happens(self, event, payment=None):
        new_money = payment is not None and payment not in self.paid
        if new_money:
            self.paid[payment] = 73
        number, self.state, action = self.cells[self.state, event]
        if number == "R13" and new_money:          # a new payment number isn't old news: money that no order waits for
            number, _, action = self.cells["canceled", "bank says yes"]
        keep = 0 if self.state in ("canceled", "returned") else 73
        back = sum(self.paid.values()) - self.ordered - keep if action == "give back what was paid" else 0
        self.ordered += back
        return number, action, back

if __name__ == "__main__":
    mode, left_out = (sys.argv + [""])[1], (sys.argv + ["", ""])[2]
    if mode == "wrong":                            # a slip of the finger: R7 cancels parcels that are packed
        step3.ALL["R7"] = (["packed", "in the van"], "customer cancels", "canceled", "give back what was paid")
    if mode == "unsigned":                         # somebody decided alone that picking needn't wait for the money
        step3.ALL["R17"] = (["placed"], "picker starts", "picking", "show the shelf")
    cells = step3.full(left_out)
    examples = [e for e in EXAMPLES if e[0] != left_out]    # whoever deletes a sentence deletes its example too
    failed = 0
    for number, state, event, new, action in examples:
        order = Order(cells, state)
        got = order.happens(event)[1] if (state, event) in cells else "no rule"
        if (order.state, got) != (new, action):
            failed += 1
            print(f"{number} FAILED: {state} / {event}: wanted {new}, got {order.state}, {got}")
    print(len(examples) - failed, "examples passed,", failed, "failed")
    for number in SIGNED:
        if number not in [e[0] for e in examples]:
            print("SIGNED, BUT NO EXAMPLE:", number)
    for number in sorted({rule[0] for rule in cells.values()} - set(SIGNED)):
        print("IN THE TABLE, BUT NOT SIGNED:", number)
    if mode in ("", "without"):
        for story in (["customer cancels", "bank says yes P1"], ["bank says yes P1", "customer cancels", "bank says yes P1"],
                      ["bank says yes P1", "bank says yes P2"]):
            order = Order(cells)
            print("One order:")
            for line in story:
                event, _, payment = line.partition(" P")
                number, action, back = order.happens(event, payment or None)
                print(f"  {line:17} -> {order.state:9} {number:4} {action}" + (f": {back} EUR" if "give" in action else ""))
```

You've seen its output in Level 3, once as it should be (`python3 step4.py`), and once with each of the three accidents: `without R14`, `unsigned` and `wrong`.

**Step 5: 14:03.** Until now the state was a variable in one program. Now it lies in a database, and two sides want to change it. SQLite is a small database that comes with Python and keeps everything in one file. A *connection* is one side's open line to it: `phone` is Jonah's, `pack` is the station's. `isolation_level=None` means that each statement counts at once. `rowcount` is the number of rows that the last statement changed.

```python
# Step 5: 14:03. The customer cancels while the packing station prints the label.
# Run: python3 step5.py label-first   or   cancel-first   or   twice   or   same-moment   or   careless
import json, os, sqlite3, sys, tempfile

CANCEL_FROM = ("placed", "paid", "picking")        # R6

def read(db):
    return db.execute("SELECT state FROM orders WHERE id = 7214").fetchone()[0]

def paid(db):
    return db.execute("SELECT paid FROM orders WHERE id = 7214").fetchone()[0]

def move(db, new, allowed):                        # look and change in ONE statement. 1 = done, 0 = too late
    marks = ",".join("?" * len(allowed))
    return db.execute(f"UPDATE orders SET state = ? WHERE id = 7214 AND state IN ({marks})", (new, *allowed)).rowcount

def station(db):
    if move(db, "packed", ("picking",)) or read(db) == "packed":    # packed already: the last try died before the printer
        return "prints the label"
    return "prints nothing, its screen says: put it back, " + read(db)

def answer(status, kind, body):
    text = json.dumps(body, indent=2)
    return f"HTTP/1.1 {status}\nContent-Type: {kind}\nContent-Length: {len(text)}\n\n{text}"

LATE = {"packed": ("R7", "Your parcel is packed. You can send it back free of charge."),
        "in the van": ("R7", "Your parcel is on its way. You can send it back free of charge."),
        "delivered": ("R15", "Your parcel has arrived. You can send it back free of charge."),
        "returned": ("R15", "Your parcel is back with us already.")}

def cancel(db):
    done = move(db, "canceled", CANCEL_FROM)       # R6
    state = read(db)
    if done or state == "canceled":                # R13: a second press gets the same answer, and nothing happens
        return answer("200 OK", "application/json", {"order": 7214, "state": "canceled", "refund": f"{paid(db)}.00 EUR"})
    return answer("409 Conflict", "application/problem+json", {
        "type": "https://mare.example/problems/too-late-to-cancel",
        "title": "This order can't be canceled any more", "status": 409,
        "detail": LATE[state][1], "rule": LATE[state][0], "state": state, "return_page": "/orders/7214/return"})

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "orders.db")
        phone, pack = (sqlite3.connect(path, isolation_level=None) for _ in range(2))
        phone.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, state TEXT, paid INTEGER)")
        phone.execute("INSERT INTO orders VALUES (7214, 'picking', 73)")
        mode = sys.argv[1]
        if mode == "careless":                     # both look first and write later
            seen_by_phone, seen_by_station = read(phone), read(pack)
            if seen_by_station == "picking":
                pack.execute("UPDATE orders SET state = 'packed' WHERE id = 7214")
                print("station: prints the label")
            if seen_by_phone in CANCEL_FROM:
                phone.execute("UPDATE orders SET state = 'canceled' WHERE id = 7214")
                print("phone:   200 OK, 73.00 EUR go back")
        elif mode == "same-moment":                # both look first here too, but the one statement looks again
            print("the phone saw:", read(phone), "  the station saw:", read(pack))
            print("station:", station(pack))
            print("phone:  ", cancel(phone).splitlines()[0])
        elif mode == "twice":
            first, second = cancel(phone), cancel(phone)
            print(second)
            print("the same answer twice:", first == second)
        elif mode == "label-first":
            print("station:", station(pack))
            print(cancel(phone))
        else:
            print(cancel(phone))
            print("station:", station(pack))
        print("in the database:", read(phone))
        phone.close(); pack.close()
```

You've seen three of its runs in Level 3. `move` is the whole trick: one statement, and the number of changed rows is the answer. The fourth run is Jonah, who isn't sure whether the first press counted:

```text
$ python3 step5.py twice
HTTP/1.1 200 OK
Content-Type: application/json
Content-Length: 67

{
  "order": 7214,
  "state": "canceled",
  "refund": "73.00 EUR"
}
the same answer twice: True
in the database: canceled
```

That's question 9 of the nine: the second press changes nothing, and it gets the same friendly answer. An error at this place would make him call.

And here both sides have looked and seen "picking", as in the careless version. But then each uses `move`, which looks again:

```text
$ python3 step5.py same-moment
the phone saw: picking   the station saw: picking
station: prints the label
phone:   HTTP/1.1 409 Conflict
in the database: packed
```

The folder has two more programs: `clock.py` prints the times of the slow motion, `race.py` counts the collisions in a year. The answers to exercises 2 to 4 are in `answers.py`.

<a id="by-25"></a>
## `BY-25` Break It
<!-- Build Your Own |  | Two failures that make no noise -->
**Delete a sentence.** Run `python3 step4.py without R14`. You saw the output in the topic about the trace: 0 failed, and twice 73 EUR too many in the shop. Then try R16:

```text
$ python3 step4.py without R16
15 examples passed, 0 failed
SIGNED, BUT NO EXAMPLE: R16
One order:
  customer cancels  -> canceled  R6   give back what was paid: 0 EUR
  bank says yes P1  -> canceled  R14  give back what was paid: 73 EUR
One order:
  bank says yes P1  -> paid      R1   thank the customer
  customer cancels  -> canceled  R6   give back what was paid: 73 EUR
  bank says yes P1  -> canceled  R14  give back what was paid: 0 EUR
One order:
  bank says yes P1  -> paid      R1   thank the customer
  bank says yes P2  -> paid      R14  give back what was paid: 73 EUR
```

Again 0 failed. But without the catch-all, 40 cells have no rule at all, and the first van that leaves with the wrong parcel crashes the program. A team that only looks for red would see nothing. The comparison with the signed list names R16. So watch two things: whether a test is red, and whether one is gone.

**Look first, write later.** Run `python3 step5.py careless`. Both sides say yes. In real life you'd see it 14.6 times a year, so force the order of events in a test, as this program does, and don't wait for chance.

<a id="by-26"></a>
## `BY-26` Exercises
<!-- Build Your Own |  | From rewriting one sentence to a law that adds a row -->
Three of the answers are programs. They're in one file, `answers.py`, next to the steps:

<details><summary>answers.py</summary>

```python
# The exercises. Run: python3 answers.py 2   or   3   or   4
import sys
import step1, step2, step3

def two():                                         # the law adds an event
    step1.EVENTS.append("customer withdraws")      # the same list is used by all steps
    cells = step3.full()
    row = [cells[state, "customer withdraws"][0] for state in step1.STATES]
    print(len(cells), "cells, the new row:", " ".join(row))

def three():                                       # two parcels in one order: do they give the same answer to "cancel"?
    cells = step3.full()
    rule = {state: cells[state, "customer cancels"][0] for state in step1.STATES}
    pairs = [(a, b) for a in step1.STATES for b in step1.STATES]
    print(len(pairs), "pairs,", sum(rule[a] != rule[b] for a, b in pairs), "with two different rules")

def four():                                        # a second sentence for a cell that has one
    sentences = dict(step2.SENTENCES)
    sentences["R17"] = (["in the van"], "customer cancels", "canceled", "call the driver")
    try:
        step2.table(sentences)
    except ValueError as problem:
        print("stopped:", problem)

if __name__ == "__main__":
    {"2": two, "3": three, "4": four}[sys.argv[1]]()
```

</details>

**1.** "The shop should handle returns quickly and support all payment methods." Find the vague words, and write one sentence that can fail.

<details><summary>Answer</summary>

Vague are *handle* (accept? pay back? put on the shelf?), *quickly*, *support*, *all*, and *should*. Also, it's two wishes in one sentence. One that can fail: "While an order is delivered, when its parcel is scanned in the warehouse, the shop shall set the order to returned and send what was paid to the card that paid, within one hour." The payment methods become a list: card, bank transfer, gift card. What isn't on the list isn't promised.

</details>

**2.** The law brings a new event, "customer withdraws". Add it to `EVENTS`. How many cells are new, which rule takes them, and is that good?

<details><summary>Answer</summary>

```text
$ python3 answers.py 2
88 cells, the new row: R16 R16 R16 R16 R16 R16 R16 R16
```

Eight new cells, 88 in all. R16 takes all of them: every withdrawal lands on the list of the operations team. No test fails and nothing crashes. It isn't good, because a confirmation has to go out without delay, and a list that's read tomorrow doesn't do that. The catch-all hides new holes. So let the program print how many cells R16 has, and look at it when the number changes: here it went from 40 to 48.

</details>

**3.** An order has two parcels, each with its own state. For how many pairs of states do the two parcels stand under different rules when the customer cancels?

<details><summary>Answer</summary>

```text
$ python3 answers.py 3
64 pairs, 46 with two different rules
```

By hand: in the row "customer cancels", R6 stands in 3 states, R7 in 2, R15 in 2 and R13 in 1. Both parcels have the same rule in 3 × 3 + 2 × 2 + 2 × 2 + 1 × 1 = 18 pairs, so 64 - 18 = 46 have two. Now decide: give back the money for one parcel only? Or refuse the whole thing? That's a decision for product and finance, and the program can't make it.

</details>

**4.** Support wants to stop parcels in the van by calling the driver. Add it as R17 for the state "in the van". What does the program say, and who has to act?

<details><summary>Answer</summary>

```text
$ python3 answers.py 4
stopped: R17 and R7 both decide in the van / customer cancels
```

The program can't know which one is right. The person who decided R7 has to say whether R17 replaces a part of it. Then "in the van" is taken out of R7, with a date and a name, and R17 goes in. If both sentences just stood in a document, the one that the programmer read last would win.

</details>

**5.** Two minutes, out loud: somebody asks you to design a program for a library that lends books. Which five questions do you ask, and which three things do you say you won't build?

<details><summary>Answer</summary>

One good way: (1) Who uses it: readers, people at the desk, or both? (2) First day: find a book, lend it, give it back? (3) Not in the first version: fees, e-books, other libraries. Is that all right? (4) What has states: each *copy* of a book, not the title. Who can change a copy at the same time: two readers who both want the last one? (5) What if a book is never returned, or is returned but was never lent? Question 4 is the one that shapes the design. "Is it the book or the copy?" is the same trap as "is it the order or the parcel?"

</details>

# Reference
To look things up: common mistakes, the words, and the sources.

<a id="rf-27"></a>
## `RF-27` What People Get Wrong
<!-- Reference | To look up | Seven sentences that sound right -->
| What people say | What's true |
|---|---|
| "The customer knows what they want." | They know their problem. Jonah knew that he'd dance, and not that it matters for a jacket |
| "A requirement says how it's built." | It says what can be seen from outside. The how is free, unless a law, a contract or an old system fixes it |
| "We have ten good sentences, so we're done." | They decided 15 of 80 cells. The normal way is the smallest part |
| "All tests are green, so all requirements are met." | Only those that have a test. Without R14 all tests were green as well |
| "That can't happen." | It can, through a wrong scan, a repeated message or a late bank. Say what happens then, even if it's only "a person looks at it" |
| "Whoever pressed first wins." | Whoever reaches the row first wins. Jonah was 15 ms earlier and too late |
| "A late change costs 100 times more." | The best-known numbers can't be checked, and a study of 171 projects found no such effect before delivery. Other studies report one. It's expensive where something that can't be changed was built on the mistake |

<a id="rf-28"></a>
## `RF-28` Glossary
<!-- Reference |  | The words of this page in one line each -->
| Word | Meaning |
|---|---|
| **Acceptance test** | tries out one requirement from the outside, before a release |
| **Baseline** | the version of the list that counts, until a change is agreed |
| **Catch-all** | a rule for everything that no other rule covers. Here R16 |
| **Cell** | one state together with one event |
| **Constraint** | a limit from outside that leaves no choice |
| **EARS** | a pattern for sentences: while, when, the system shall |
| **Gherkin** | a form for tests that people can read: Given, When, Then |
| **Out of scope** | what isn't built, written down with the reason |
| **Race condition** | the result depends on which of two events is a little faster |
| **State** | how far a thing is. An order is in exactly one, as long as it's one parcel |
| **Trace** | the way from a sentence to its test and code, and back |

<a id="rf-29"></a>
## `RF-29` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Alistair Mavin, "EARS: Easy Approach to Requirements Syntax", official guide [link](https://alistairmavin.com/ears/) | `read` |
| <a id="r2"></a>2 | RFC 2119, "Key words for use in RFCs to Indicate Requirement Levels", 1997 [link](https://www.rfc-editor.org/rfc/rfc2119.txt) | `read` |
| <a id="r3"></a>3 | German Civil Code (BGB), § 356a, in German, opened 23 December 2026. The English words here are this page's translation [link](https://www.gesetze-im-internet.de/bgb/__356a.html) | `read` |
| <a id="r4"></a>4 | Shopify Help Center, "EU right of withdrawal compliance for merchants selling to EU customers", opened 23 December 2026: the 14 days and the exceptions [link](https://help.shopify.com/en/manual/compliance/legal/eu-right-of-withdrawal) | `read` |
| <a id="r5"></a>5 | Cucumber, "Gherkin Reference" [link](https://cucumber.io/docs/gherkin/reference/) | `read` |
| <a id="r6"></a>6 | RFC 9110, "HTTP Semantics", section 15.5.10, 2022 [link](https://www.rfc-editor.org/rfc/rfc9110.txt) | `read` |
| <a id="r7"></a>7 | RFC 9457, "Problem Details for HTTP APIs", 2023 [link](https://www.rfc-editor.org/rfc/rfc9457.txt) | `read` |
| <a id="r8"></a>8 | Shopify, GraphQL Admin API, `orderCancel`, version 2026-10, opened 23 December 2026 [link](https://shopify.dev/docs/api/admin-graphql/latest/mutations/orderCancel) | `read` |
| <a id="r9"></a>9 | Menzies, Nichols, Shull, Layman, "Are Delayed Issues Harder to Resolve?", 2016 [link](https://arxiv.org/pdf/1609.04886) | `read` |
| <a id="r10"></a>10 | "Ariane 5, Flight 501 Failure", report by the Inquiry Board, chairman J. L. Lions, 1996, copy at the University of Minnesota [link](https://www-users.cse.umn.edu/~arnold/disasters/ariane5rep.html) | `read` |
| <a id="r11"></a>11 | "Mars Climate Orbiter Mishap Investigation Board, Phase I Report", November 1999 [link](https://llis.nasa.gov/llis_lib/pdf/1009464main1_0641-mr.pdf) | `read` |
| <a id="r12"></a>12 | U.S. Department of Justice, Office of the Inspector General, Audit Report 05-07 on the FBI's Trilogy project, February 2005, Findings [link](https://oig.justice.gov/archives/reports/FBI/a0507/findings.htm) | `read` |
| <a id="r14"></a>14 | PostgreSQL 17 documentation, section 13.2 "Transaction Isolation", Read Committed [link](https://www.postgresql.org/docs/17/transaction-iso.html) | `read` |
| <a id="r13"></a>13 | The same office, Audit Report 06-14 on the Sentinel project, March 2006, Executive Summary [link](https://oig.justice.gov/archives/reports/FBI/a0614/exec.htm) | `read` |
| <a id="r15"></a>15 | Shopify, GraphQL Admin API, `Fulfillment`, opened 23 December 2026 [link](https://shopify.dev/docs/api/admin-graphql/latest/objects/Fulfillment) | `read` |
| <a id="r16"></a>16 | Directive (EU) 2023/2673 of 22 November 2023, the new Article 11a of Directive 2011/83/EU, and Article 2 with the date. Read in the copy of the Wayback Machine [link](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=OJ:L_202302673) | `read` |
