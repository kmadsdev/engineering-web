<!-- AD-08.05 | deep | S -->
# Two Generals Problem
`AD-08.05` [Distributed Systems](../../README.md) › Theory › Fundamental Limits · about 53 minutes

Two sides want to act together, and every message between them can get lost. No plan makes both of them certain, however many times they confirm. It matters at every card terminal that shows "no answer", and wherever one computer asks another to do something. After this page you can prove it in four steps, say what a silent payment probably means, and build what's used instead: one side decides, and the other asks until it knows.

**Needs**: nothing. **Leads to**: [Partial Failure](../../failure-models/partial-failure/README.md), [Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md), [At-Least-Once Delivery](../../delivery-guarantees/at-least-once-delivery/README.md), [Two-Phase Commit (2PC)](../../transaction-protocols/two-phase-commit/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">One Net, Two Boats</a></td><td>How a net tears although nobody breaks the rule</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">One More Light</a></td><td>Why another confirmation only moves the doubt</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">One Decides, the Net Gives</a></td><td>What the two captains do instead</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From the Fog to the Till</a></td><td>The same lost light when you pay by card</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 11 minutes</td></tr>
    <!-- Silence -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Silence</h3>
    <h8>What no answer means</h8></td>
    <td nowrap><code>SI-05</code></td><td><a href="#si-05">Silence After a Payment</a></td><td>Why the card is charged in 47 % of the silent cases</td></tr>
    <tr><td nowrap><code>SI-06</code></td><td><a href="#si-06">Repeated Messages</a></td><td>What 1, 3 and 9 copies of a message give</td></tr>
    <tr><td nowrap><code>SI-07</code></td><td><a href="#si-07">One Decider, Retries & Reversals</a></td><td>What to give up, and the four rules that every terminal needs</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 18 minutes</td></tr>
    <!-- Impossibility -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Impossibility</h3>
    <h8>Why no plan can work</h8></td>
    <td nowrap><code>PR-08</code></td><td><a href="#pr-08">Last-Message Argument</a></td><td>How a contradiction appears when messages are taken away from the end</td></tr>
    <tr><td nowrap><code>PR-09</code></td><td><a href="#pr-09">Levels of Knowledge</a></td><td>What each side knows after every message, in slow motion</td></tr>
    <tr><td nowrap><code>PR-10</code></td><td><a href="#pr-10">Randomized Coordinated Attack</a></td><td>The best that chance can do: 1,000 rounds for a risk of 1 in 1,000</td></tr>
    <!-- On the Wire -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>On the Wire</h3>
    <h8>Real messages</h8></td>
    <td nowrap><code>WI-11</code></td><td><a href="#wi-11">Reversal Message 0420</a></td><td>The bytes with which a shop takes a silent payment back</td></tr>
    <tr><td nowrap><code>WI-12</code></td><td><a href="#wi-12">Last ACK of TCP</a></td><td>How every computer guesses when a goodbye has arrived</td></tr>
    <tr><td nowrap><code>WI-13</code></td><td><a href="#wi-13">Related Impossibility Results</a></td><td>Four results that people mix up, and the way out of each</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>When the answer was late</h8></td>
    <td nowrap><code>RC-14</code></td><td><a href="#rc-14">Visa Europe's Pending Payments, 2018</a></td><td>Cards that were refused in the shop and still had money put aside</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 12 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Five small steps</h8></td>
    <td nowrap><code>BY-15</code></td><td><a href="#by-15">Fog, Lamps & a Till</a></td><td>From lost lights to a payment that survives the fog</td></tr>
    <tr><td nowrap><code>BY-16</code></td><td><a href="#by-16">Break It</a></td><td>Two deciders, and a reversal that forgets</td></tr>
    <tr><td nowrap><code>BY-17</code></td><td><a href="#by-17">Exercises</a></td><td>From a sum on paper to a cash machine</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-18</code></td><td><a href="#rf-18">What People Get Wrong</a></td><td>Seven beliefs that cost money at the till</td></tr>
    <tr><td nowrap><code>RF-19</code></td><td><a href="#rf-19">Glossary & Formulas</a></td><td>The words and the four sums of this page</td></tr>
    <tr><td nowrap><code>RF-20</code></td><td><a href="#rf-20">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
Two fishing boats, one net, and fog. No computer needed.

<a id="id-01"></a>
## `ID-01` One Net, Two Boats
<!-- The Idea | A scene | How a net tears although nobody breaks the rule -->
The *Inês* and the *Marlin* fish with one net between them. Benedita steers the Inês, Caetano the Marlin. If both start to pull at the same moment, the net comes up full. If only one pulls, it tears. If nobody pulls, they catch nothing, but the net stays whole.

![Two boats from above with one net between them. On the left both pull, and the net is full of fish. On the right only the Marlin pulls, and the net is torn](./figures/net.svg)
*Figure 1: Both or nobody. The one thing that must not happen is one alone.*

This evening there's fog. The boats have no radio, only a signal lamp each, and about one light in ten is swallowed on the way. So in the harbor they have agreed on a rule. Benedita picks the time and signals it. Caetano, if he sees it, answers "seen" and pulls at that time. Benedita pulls if she has seen his answer. And if there's no light at all, nobody pulls.

![A signal lamp in a glass case: a round green lens in a worn metal housing. The sign says that such lamps flashed Morse code to pilots](./figures/signal-lamp.jpg)
*Figure 2: A lamp like this sends words as short and long flashes. This one spoke to aircraft when the radio had to stay silent. Whoever flashes doesn't see whether anybody is looking. Photo: Catlemur, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Aldis_Signal_Lamp_IBCC.jpg). Scaled down.*

At 5:40 Benedita signals "pull at six".

![Four pictures. Benedita signals: pull at six. Caetano sees it and answers: seen. The fog swallows his answer. At six he pulls and she waits. The net is torn](./figures/lost.svg)
*Figure 3: Two lights were sent, and one of them was lost. That was enough.*

Both did what they had agreed on. Caetano had seen the plan. Benedita had seen only fog, and for her that could mean two things: he never saw the plan, or he saw it and his answer got lost. From where she stands, the two look exactly the same.

<a id="id-02"></a>
## `ID-02` One More Light
<!-- The Idea |  | Why another confirmation only moves the doubt -->
"You should have waited until you knew that I had your answer", says Benedita. So for the next evening they add a third light, and a fourth to be safe: "I've seen your answer", and "I've seen that too". Caetano pulls once he has seen the third light. Benedita pulls once she has seen the fourth.

![Four lights go back and forth between the boats. After each one its sender has a question: Has he seen it? Does she know that I've seen it? Does he know that I know? Does she know that I know that she knows?](./figures/doubts.svg)
*Figure 4: Each light answers the question before it, and leaves its own sender with a new one.*

Three lights get through, and the fog swallows the fourth. Caetano pulls, Benedita waits, and the net is torn again.

Would a fifth help? A tenth? No number does, and that can be seen without trying. Suppose somebody had found a good plan. Good means three things: on a clear evening both pull, the net never tears, and without any light nobody pulls. Of all good plans take the one with the fewest lights, and look at its last light on a clear evening.

1. Whoever sends the last light pulls that evening. They can't see whether it arrives, so they pull also on an evening when it's lost.
2. Then the other one has to pull on that evening too, or the net would tear.
3. So both pull with the last light and without it. It isn't needed. Leave it out, and the plan is as good as before, with one light less. (If it was the only light, both would now pull without any, and that wasn't allowed.)
4. But we had taken the plan with the fewest lights. **So there was no good plan to begin with.**

This riddle is known as the **two generals problem**. In the version that gave it its name, two generals want to storm a hill together, and their messengers get lost on the way.

<a id="id-03"></a>
## `ID-03` One Decides, the Net Gives
<!-- The Idea |  | What the two captains do instead -->
Better lamps don't help, because the trouble isn't how often a light is lost. It's that one *can* be lost. So Benedita and Caetano stop trying to be certain at the same moment, and change three things.

1. **One decides.** Benedita alone says when, and she gives each haul a number. Tonight's is haul 17. Caetano doesn't ask anything back. As soon as he sees her light, he pulls, gently.
2. **She asks until she knows.** She signals once a minute until she sees an answer. A second "haul 17, pull now" does no harm: he's pulling haul 17 already, and simply answers again.
3. **A mistake is cheap.** Into the rope they put a weak link. If one boat pulls alone for five minutes, the link opens, and the net sinks down unharmed. If Benedita has seen no answer by then, she also calls it off: "haul 17 is off", again and again until Caetano answers. They've lost some time and no net.

![Four pictures. Benedita signals: haul 17, pull now. Caetano sees it and pulls gently. His answer is lost. A minute later she signals again. He's pulling already and answers once more. She sees it and pulls too. The net is whole](./figures/cure.svg)
*Figure 5: The same light is lost as in Figure 3. This time it costs a minute.*

Is everybody certain now? No. Benedita knows that he's pulling, because she has seen it. Caetano doesn't know whether she has seen his answer. What changed is that he needn't know: if she hasn't, she'll ask again, and if she gives up, she'll say so until he answers.

There's one more way out, and the captains know it too. What they agree on in the harbor, face to face, needs no light at all. "Every evening at six, whatever happens" works in any fog. It only doesn't help with anything that comes up at sea.

<a id="id-04"></a>
## `ID-04` From the Fog to the Till
<!-- The Idea |  | The same lost light when you pay by card -->
You buy shoes for 100 euros and hold your card to the reader. The little machine, the card terminal, sends a message to a computer at the bank: "take 100 euros from this card". That's Benedita's first light. The bank's computer takes the money and sends back "done". That's Caetano's answer, and now and then it gets lost.

![The terminal sends "pay 100" through the network to the bank's computer. The account has 100 euros less. The answer "done" is lost on the way back](./figures/till.svg)
*Figure 6: The money has gone, and the terminal knows nothing about it.*

The display says "no answer". Should you hold your card to it once more? If the question never got there, you haven't paid. If only the answer was lost, you have, and a second payment takes another 100 euros. The terminal can't tell. So it does what Benedita does: it asks again about *the same* payment, by its number. And if no answer comes for too long, it calls the payment off, again and again until that's answered.

| Word | In the fog | In plain words |
|---|---|---|
| **Message** | a light | something one computer sends to another. It arrives, or it doesn't, and the sender can't see which |
| **Network** | the fog | everything that lies between the two computers |
| **Confirmation** | "seen" | a message that says another one has arrived. It can get lost like any other |
| **Time limit** | a minute of looking into the fog | how long somebody waits before they do something else |
| **Try** | one "pull now" | one time of asking. The next try asks for the same thing |
| **Payment number** | "haul 17" | the name of one purchase, the same on each try, so that a repeat does no harm |
| **Reversal** | "haul 17 is off" | taking back what one side has done alone |

**Where the picture stops being true.** The weak link opens by itself. A payment has nothing like it that acts at once: somebody has to send the message that takes it back. And a light is seen at once or never, but a message can get stuck and turn up late, even after it was called off. And Caetano would know even without a number that he's pulling already. A computer that gets a thousand payments a second recognizes a repeat only by its number.

**Where you've met it.** Two friends who write "see you at eight?", "yes", "great", "ok" end with a message that nobody confirms. The marks in a chat that turn blue tell the sender that you've read the message, and you don't know whether they've seen them turn blue. And when a web shop says "please don't press the button twice", it's afraid of exactly this.

**In one breath**: if any message can get lost, two sides can never both be certain that they'll act together, because the last message is never confirmed. Another confirmation only moves the doubt. So one side decides, the other asks until it knows, and a mistake can be taken back.

How often does silence really mean "paid"? And what does the terminal do, step by step?

# Level 2: How it works
The Inês is now a card terminal in a shoe shop, and the Marlin is the payment service of a bank. A minute in the fog is a second here. The shoes cost 100.00.

These words come up from here on:

- A **service** is a program that waits for messages and answers them. The **payment service** charges cards.
- A **request** is a message that asks for something, and a **reply** is the answer to it.
- The **ledger** is the service's own list of payments. What it says is what happened.
- To **charge** a card is to take money from it, to **reverse** a payment is to undo it.
- A **timeout** is the moment when a time limit is over and no reply has come. **Loss** is the share of messages that never arrive.
- To **crash** is to stop in the middle of the work, as when the power fails. What a program has saved is still there after a restart, the rest is gone.
- **ms** is a thousandth of a second.

This is one payment when all goes well:

1. The terminal picks a number for this purchase, 17, and saves it before anything is sent.
2. It sends the request: pay 100.00, number 17.
3. The service looks into its ledger. 17 isn't there, so it charges the card and writes the line.
4. It sends the reply: approved, number 17. The terminal shows it, and the customer takes the shoes.

![The terminal saves "17: open" in its own memory, sends "pay 100.00, number 17" to the payment service, which writes "17: charged 100.00" into its ledger and answers "approved, number 17"](./figures/parts.svg)
*Figure 7: Two programs, two notes, and a line that loses messages in both directions. The ledger alone says what's true.*

## Reference channel
| Parameter | Value | Origin |
|---|---|---|
| Loss | 10 % of the messages, in each direction, each one on its own | set |
| Way of a message | 50 ms from the terminal to the service, 50 ms back | set |
| Time limit of a try | 1 s, then the next try | set |
| Patience | 5 tries, then the terminal reverses the payment | set |
| One try | 0.9 × 0.9 = 81 % are answered, 19 % are silent | calc |
| Outage | once a day the line is dead for 10 s | set |

**set** is a value chosen for this page, **calc** is computed here. A loss of 10 % is far too much for a good network. It's chosen so that the cases can be counted, and it's the fog of Level 1.

<a id="si-05"></a>
## `SI-05` Silence After a Payment
<!-- Silence | What no answer means | Why the card is charged in 47 % of the silent cases -->
"No answer" has two causes that look the same at the counter. Take 100 payments with one try each. Ten requests are lost, so 90 reach the service. Of their 90 replies nine are lost.

![100 payments as squares. 81 were answered. 19 are silent: 10 because the request was lost and nothing was charged, 9 because the answer was lost after the card was charged](./figures/hundred.svg)
*Figure 8: An orange square is a charged card. The terminal sees the dashed box from outside.*

So after silence the card is charged in 9 of 19 cases, 47.4 %. That's nearly a coin toss, and a better network doesn't change it. It makes silence rarer, not clearer. With a loss of p in each direction the share is

```text
     p × (1 − p)             1 − p
--------------------   =   ---------
 p + p × (1 − p)             2 − p
```

At 1 % loss that's 49.75 %, and it goes to 50 % as the loss goes to zero (**calc**). If the service is only slow, the share is higher, because then the request did arrive.

| What the shop can do after silence | What it does to 10,000 payments with 1,900 silent ones (**calc**) |
|---|---|
| let the customer go with the shoes | 1,000 pairs aren't paid |
| keep the shoes | 900 customers have paid for nothing |
| pay again as a *new* payment, until an answer comes | about 1,000 customers pay twice or more |
| ask again about *the same* payment | nobody pays twice, however often it's asked |

The third row looks too high, since only 900 were charged at first. The rest comes from the later tries. A customer pays more than once if a reply is lost before one arrives. In each try a lost reply has 9 %, an answer 81 %, and the other 10 % change nothing, so it's 9 / (9 + 81) = 10 % of all 10,000.

This page counts two causes. Seen from the service there are four different worlds behind one silence, with crashes and late messages, and [Partial Failure](../../failure-models/partial-failure/README.md) goes through each.

<a id="si-06"></a>
## `SI-06` Repeated Messages
<!-- Silence |  | What 1, 3 and 9 copies of a message give -->
Benedita could simply flash "pull at six" several times and then pull, answer or not. Then the net tears only if all lights are lost. With a loss of p and n copies that's p × p × ... = pⁿ.

![Two falling lines on a scale where each line down is a tenth. At 10 % loss 3 copies leave 1 in 1,000, 9 copies one in a billion. At 50 % loss 3 copies leave 1 in 8 and 9 copies 1 in 512](./figures/copies.svg)
*Figure 9: Each copy divides the risk, and no number of copies makes it zero. The scale goes down in tenths, so zero isn't on it at all. Computed by chances.py.*

That's often good enough. But two things come with it.

**What silence means changes with each try.** Now with requests and replies, as at the till:

| Tries | All requests lost | Still no answer | Charged, given silence (**calc**) | The same with the daily outage (**calc**) |
|---:|---:|---:|---:|---:|
| 1 | 10 % | 19 % | 47.4 % | 47.3 % |
| 3 | 0.1 % | 0.69 % | 85.4 % | 84.3 % |
| 5 | 0.001 % | 0.025 % | 96.0 % | 74.6 % |
| 9 | 10⁻⁹ | 3.2 × 10⁻⁷ | 99.7 % | 11.0 % |

The row for 3 by hand: three silent tries have 0.19³ = 0.00686, three lost requests 0.1³ = 0.001. The card is untouched in 0.001 / 0.00686 = 14.6 % of the silent cases and charged in the other 85.4 %. So if messages are lost at random, a longer silence makes it more likely that the customer has paid.

**One in a billion is an illusion.** It holds only if each message is lost on its own. Real losses come together. Nine tries, one per second, span 8 s. The daily outage of 10 s swallows all nine if the first one falls into its first 2 s, and that's 2 / 86,400 = 2.3 × 10⁻⁵, about 23,000 times as likely as 10⁻⁹ (**calc**). And in an outage nothing arrives, so nobody has paid. That turns the table round: in the last column, silence after nine tries means "not charged" in most cases. **From outside you can't tell which of the two it is, so silence never answers the question.** You have to ask the ledger, and against an outage only time helps.

<a id="si-07"></a>
## `SI-07` One Decider, Retries & Reversals
<!-- Silence |  | What to give up, and the four rules that every terminal needs -->
Certainty on both sides at once can't be had, so each real system gives up a part of it. Which part you give up is the design.

| Given up | What's left | Take it when | Where you see it |
|---|---|---|---|
| **Equal sides** | one side decides, the other finds out | one side holds the truth anyway, such as a ledger | card payments, orders, bookings |
| **The same moment** | both get there sometime, if messages get through again | a delay does no harm | a list of open orders that's worked off, copies of the same data on several computers |
| **Certainty** | a small, known risk of acting alone | waiting costs more than a rare mistake | copies without an answer, a permission that ends by the clock ([Leases](../../coordination-services/leases/README.md)) |

The card payment uses the first two. "Do we both agree now?" becomes "what does the ledger say?", and that question has an answer. Four rules are enough:

1. **Name the payment before the first try**, and save the name. A terminal that restarts and picks a new number has started a new payment.
2. **Send the same number on each try**, if the service allows it. The service charges only if the number is new, and otherwise repeats its first answer. Charge and number go into the ledger in one step, or a crash between them makes the next try charge again.
3. **After the last try, reverse.** A reversal is a message, so it's repeated until it's answered, like the payment.
4. **A reversal leaves a mark.** "I don't know 17" isn't "17 will never come". The request may still be stuck on the way. So the service notes "17 is reversed", even if it has never seen 17, and refuses a late one.

Rules 1 and 2 at work, with two lost messages in a row:

```mermaid
sequenceDiagram
    participant T as Terminal
    participant S as Service
    Note over T: saves "17: open"
    T-xS: 0 s: pay 100.00, number 17
    Note over T: silent for 1 s
    T->>S: 1 s: pay 100.00, number 17
    Note over S: 17 is new:<br/>charges, writes 17
    S--xT: approved, 17
    Note over T: silent for 1 s
    T->>S: 2 s: pay 100.00, number 17
    Note over S: 17 is known:<br/>charges nothing
    S-->>T: approved, 17
    Note over T: hands over the shoes
```
*Figure 10: The terminal sends the same message three times and never knows why it was silent. The card is charged once.*

What does it cost? On average 1 / 0.81 = 1.23 tries per payment, so 23 % more requests. With the replies that's 1.235 × 1.9 = 2.35 messages instead of 2, or 17 % more (**calc**). On top come one line per payment that must be kept as long as somebody may ask again, and a wait of a second for each silent try. After five tries 0.025 % are still open, 2.5 of 10,000 payments (3.2 with the outage), and those are reversed.

Rule 4 is the one that's forgotten, so here it is in time:

```mermaid
sequenceDiagram
    participant T as Terminal
    participant S as Service
    T-)S: pay 100.00, number 17 (gets stuck)
    Note over T: 5 tries, no answer
    T->>S: reverse 17
    Note over S: 17 isn't in the ledger.<br/>Writes "17: reversed"
    S-->>T: reversed
    Note over T: no shoes
    Note over S: now the stuck<br/>request turns up
    Note over S: 17 is marked:<br/>refused, no charge
```
*Figure 11: The question can be overtaken by its own cancellation. Without the mark the last step would charge the card, and nobody would have the shoes.*

**The numbers of real systems** are longer than ours, because many machines stand between the terminal and the bank:

| System | It waits | Then |
|---|---|---|
| Adyen, card terminals [[6]](#r6) | 120 s, or 150 s if the request goes through Adyen's cloud | the shop's program asks for the state of the payment |
| Connected Payments, Commonwealth Bank of Australia [[7]](#r7) | up to 90 s for the bank behind it. Callers shall wait 100 s or more | asks and reverses up to 11 times in about 90 minutes |
| Stripe, API v1 [[8]](#r8) | the caller decides how long | the same key gives the stored answer. A key may be removed once it's 24 hours old, and then counts as new |

A **key** in the last row is Stripe's name for the payment number. Three things to look up before you follow the four rules at a new provider:

- **Who takes the payment back?** At Adyen the shop's program asks and then decides. The Australian platform reverses by itself.
- **May you send the same number again?** Stripe expects it. Connected Payments refuses a number that it has seen, with code 716 (only callers that sign with `X-Signature` get the first answer once more). There you don't resend: you ask for the state of the old number, and take a new one only when the old payment is known to be declined or reversed.
- **How long does it remember?** A terminal that was offline for two days can start a second payment at Stripe with its old key. So ask for the state first.

How a service stores such numbers and handles two tries at the same moment is told in [Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md).

Why is there no cleverer plan, one that nobody has thought of yet? And what do these messages look like in a real card network?

# Level 3: Under the hood
The proof, the exact limits, and the bytes with which card networks live with them.

<a id="pr-08"></a>
## `PR-08` Last-Message Argument
<!-- Impossibility | Why no plan can work | How a contradiction appears when messages are taken away from the end -->
What do we ask of the plan? Three things. **Agreement**: in every run both act or neither does. **Use**: in at least one run both act. **Validity**: if no message arrives at all, nobody acts, because nobody wants to be charged for a payment that no one has heard of. All three are needed: without Use, "never act" would be a perfect plan, and without Validity, "always act" would. Suppose there is a plan that has them all, and take a run in which both act after 3 delivered messages.

![Four runs side by side. In A three messages arrive, in B the third is lost, in C the second, in D the first. A and B look the same to the terminal, B and C to the service, C and D to the terminal](./figures/proof.svg)
*Figure 12: Neighboring runs look the same to one of the two, so what's true for A is handed on to D.*

1. **Message 3 is lost.** The terminal sent it and can't see that it vanished. For the terminal, run B is run A, so it acts. By agreement the service acts too, without message 3.
2. **Message 2 is lost, and so is everything after it.** Now the service is the sender that notices nothing. For it C is B, so it acts, and by agreement so does the terminal, without any answer.
3. **Message 1 is lost, and so is everything after it.** For the terminal D is C, so it acts, and then the service has to act as well.
4. **Contradiction.** In D nothing has arrived, and nobody was allowed to act. So the plan doesn't exist.

The key is the **local view**: all that one side has sent and received so far. A program decides by its local view and by nothing else, so two runs with the same view get the same decision. With 300 messages the chain has 300 links and ends the same way. The two needn't take turns either. Always take away the message that arrived last: nothing reaches its sender afterwards, so the sender can't notice. The loss rate isn't in it either: it's enough that a message *can* be lost, once in a billion runs or once in ten.

Level 1 told Jim Gray's shorter version of 1978: take the shortest plan and drop its last message [[2]](#r2). Our version doesn't need a shortest plan and shows which condition breaks at the end. The program of [BY-15](#by-15) checks one kind of plan by trying: messages in turn, up to ten of them, with every rule for when to act. None works. Only the proof covers all other plans too.

Two questions come up here:

- **What if both have perfect clocks?** The clock is part of the local view, but it shows the same in A and in B. Whoever acts at 6:00 in A acts at 6:00 in B. Clocks help only with what was agreed before the fog.
- **What if the plan has no fixed end?** Then something weaker gets possible, and Gray says so on the same page: one side decides, and the messages go on until the other has heard of it. That's the idea behind [Two-Phase Commit (2PC)](../../transaction-protocols/two-phase-commit/README.md), where the one who waits may have to wait without a limit. It has a condition: a message that's sent again and again has to get through sometime. If the line may stay dead forever, nobody can even promise that the other will act *later* [[3]](#r3).

The problem is older than its name. Akkoyunlu, Ekanadham and Huber published it in 1975, with two groups of gangsters who plan a big job across town [[1]](#r1). Gray told it with two generals in 1978. His second example is the one of this page: a computer in Tokyo that debits an account, and a machine in Fuessen, Germany, that pays out the cash [[2]](#r2).

<a id="pr-09"></a>
## `PR-09` Levels of Knowledge
<!-- Impossibility |  | What each side knows after every message, in slow motion -->
Acting together needs more than two sides that know the plan. Each must know that the other knows, and that the other knows that they know, and so on. Each message adds one level. This is the evening with the four lights, at the till: the service charges when it has message 3, and the terminal hands over the shoes when it has message 4.

![Slow motion in six steps. Messages 1, 2 and 3 arrive after 50, 100 and 150 ms and the service charges the card. Message 4 is lost. After 1,100 ms the terminal still knows only what it knew at 100 ms, and the shoes stay on the counter](./figures/levels.svg)
*Figure 13: The fourth light of Level 1 in milliseconds. The terminal's knowledge stops at level 2 and stays there.*

| Time | What happens | Level that's reached | All arrived up to here (**calc**) |
|---:|---|---|---:|
| 0 ms | message 1 leaves the terminal | 0: the terminal has its own plan | |
| 50 ms | message 1 arrives | 1: the service knows the plan | 90.0 % |
| 100 ms | message 2 arrives | 2: the terminal knows that the service knows it | 81.0 % |
| 150 ms | message 3 arrives, the service charges | 3: the service knows that the terminal knows that it knows | 72.9 % |
| 200 ms | message 4 is lost | 4 isn't reached | 65.6 % if it had arrived |
| 1,100 ms | the terminal has waited 1 s since it sent message 3 | still 2. Was 3 lost, or 4? | |

Look at the last column of the table above. **More confirmations make joint action rarer, and of ten evenings on which anybody pulls, one still ends badly.** The net tears when only the last light is lost:

| Lights in the plan | Both act | One acts alone | Nobody acts |
|---:|---:|---:|---:|
| 2 | 0.9² = 81.0 % | 0.9 × 0.1 = 9.0 % | 10.0 % |
| 4 | 0.9⁴ = 65.6 % | 0.9³ × 0.1 = 7.3 % | 27.1 % |
| 30 | 0.9³⁰ = 4.2 % | 0.9²⁹ × 0.1 = 0.5 % | 95.3 % |

(**calc**) The third column gets smaller, but only because the boats hardly ever pull. Of the evenings on which anybody pulls, one in ten tears the net in each row: 9.0 of 90.0, 7.3 of 72.9, 0.5 of 4.7. Copies of one message help, because any one of them is enough. A chain of confirmations needs every single one.

The state in which all levels hold at once is called **common knowledge**. Halpern and Moses proved the strong form of our limit: where delivery isn't guaranteed, messages never create common knowledge, *even in a run in which every message arrives*. It stays impossible if each message does arrive but may take any amount of time. It gets possible if each message surely arrives within a known time *and* both read the same clock: "it's 5:40, we pull at six" is common knowledge as soon as that time is over [[3]](#r3). A network that can lose messages promises no such thing. It exists where both sides see the same thing together, such as two people in one room, or a rule from the harbor.

<a id="pr-10"></a>
## `PR-10` Randomized Coordinated Attack
<!-- Impossibility |  | The best that chance can do: 1,000 rounds for a risk of 1 in 1,000 -->
The proof is about fixed rules. What if one side rolls a die? Then the risk can be made small against *any* fog, even one that picks the worst light to swallow. Varghese and Lynch showed in 1992 how, and what it costs [[9]](#r9).

The boats agree on n lights in turn. Before the first one Benedita secretly draws a number k between 1 and n − 1, and sends it along with each light. At the end each boat looks at its level from the last topic, and pulls if the level is at least k. The two levels always differ by exactly one, unless no light arrived. So the net tears only if k is exactly the higher one of them. The fog doesn't know k, so it hits with 1 in n − 1.

```text
$ python3 threshold.py 11
11 lights, k drawn from 1 to 10
arrived   both pull   torn
      0        0.0%   0.0%
      1        0.0%  10.0%
      2       10.0%  10.0%
      3       20.0%  10.0%
      5       40.0%  10.0%
     10       90.0%  10.0%
     11      100.0%   0.0%
worst fog: torn in 10.00% of the evenings
fog that swallows each light with 10 %: both 52.8%, torn 5.9%
```

The row for 3 by hand: Caetano is at level 3 and Benedita at 2. For k = 1 and 2 both pull, for k = 3 only he does, and for 4 to 10 nobody. That's 2, 1 and 7 of ten.

The last line is the price. A fog that swallows every tenth light, by pure chance, lets both pull in only 52.8 % of the evenings. The plan is built against an enemy, not against bad luck. And the risk falls only as the number of lights grows: the authors prove that no plan does essentially better. If both should pull for sure when all lights arrive, and the net should tear in less than 1 of 1,000 evenings whatever the fog does, it needs at least 1,000 rounds [[9]](#r9). Copies looked much better in [SI-06](#si-06), 10⁻³ with three of them, but only because there the losses were random.

This is a result about limits, and we know of no payment system that works this way. It tells you what a promise such as "both sides will be in step with 99.99 %" silently assumes: that losses are random and not caused by one broken cable.

<a id="wi-11"></a>
## `WI-11` Reversal Message 0420
<!-- On the Wire | Real messages | The bytes with which a shop takes a silent payment back -->
Banks and card processors speak ISO 8583, a message format for card payments. Its messages have a type of four digits: `0200` asks for a payment, `0210` answers, `0420` reverses, `0430` answers that. The 0 in front stands for the edition of 1987, on which the manual is based. Worldpay, one of the large processors, prints its manual with the way of these messages. Two of its flows, one after the other [[4]](#r4):

```mermaid
sequenceDiagram
    participant S as Shop's side
    participant W as Worldpay
    participant B as Processor of<br/>the card's bank
    S->>W: 0200 payment
    W->>B: 0200 payment
    B-->>W: 0210 approved
    W--xS: 0210 is lost
    Note over S: time limit is over
    S->>W: 0420 reverse it
    W->>B: 0420 reverse it
    B-->>W: 0430 done
    W--xS: 0430 is lost
    Note over S: time limit is over
    S->>W: 0420 again
    W-->>S: 0430 done
```
*Figure 14: "Haul 17 is off" in practice. Of the second loss the manual says that the sender "continues to send the 0420 reversal request message". After Worldpay's figures 3-3 and 3-10.*

In this flow the shop's side doesn't try to find out what happened to the `0200`. It says "whatever it was, undo it", and says so until it hears an answer. The manual also draws the other choice, in figure 3-2: a `0200` that never reached Worldpay is sent once more.

The standard has two kinds of reversal, and the difference is this page's subject. `0400` is a *request*, and the answer may be no. `0420` is an *advice*: the sender has decided, and the other side only confirms that it heard. That's the one decider of [SI-07](#si-07), written into a message type. The standard gives a repeated advice a type of its own, `0421`. Worldpay's figure shows `0420` again, and the manual calls it a "request" when it comes from the shop's side. So go by the manual of the network that you talk to.

How does the bank know *which* payment is meant? The manual prints a whole `0420` as an example, in hex, where two characters stand for one byte. [`reversal.py`](reversal.py) takes it apart. The middle with the card and the shop is left out here:

```text
$ python3 reversal.py
538204040420B23844812AE080160000004000000000
000000000000006225122316142500492316123912235912901000
... card and shop ...
F0F2020000492212231612390104200031400000000000

header  53820404
type    0420
bitmap  B23844812AE08016 0000004000000000
fields  3 4 7 11 12 13 18 22 25 32 35 37 39 41 42 43 49 60 62 63 90
    3   000000         what
    4   000000006225   amount, in cents
    7   1223161425     sent: month, day, time
   11   004923         number of this message
   12   161239         time in the shop
   13   1223           date in the shop
   18   5912           kind of shop
   22   9010           how the card was read
   25   00             condition
  ...
   63   02             why
   90   020000492212231612390104200031400000000000
          0200         type of the original
          004922       number of the original
          1223161239   sent of the original
          01042000314  who asked
          00000000000  who passed it on
reversal sent 106 s after the original
```

- **`bitmap`**: 128 bits that say which fields follow. Each hex digit stands for four of them.
- **Field 11** is the running number of this message, 004923. The payment had 004922. The reversal is a message of its own with its own number.
- **Field 63** says why: `02` is "Time Out" in the manual's table. It travels as the two bytes `F0F2`, because this field is text, in the character code of old mainframes (EBCDIC). The numbers around it are packed, two digits to a byte. It's the code for "I have heard nothing". Other codes are `06`, the customer canceled, and `07`, the cash machine gave out the wrong amount.
- **Field 90** is the payment number of this page. 42 digits name the original: its type `0200`, its number 004922, when it was sent, and who asked. Packed, that's 21 bytes. The manual asks for this field in every reversal, "both full and partial".

In this example the payment left at 16:12:39 and the reversal at 16:14:25, 106 s later. It's a sample in a manual, so take it as an illustration and not as a measured wait.

**Not every reversal succeeds.** Connected Payments first asks for the state of the silent payment, sends a request to undo it if it finds it approved, and repeats both. It stops when the payment is declined or undone, when the day of settlement has passed, or after 11 attempts. If the last one fails too, "the original transaction stays approved" [[7]](#r7). Then the two ledgers are compared later, line by line, which is the job of [Reconciliation](../../../apis-backend/correctness-patterns/reconciliation/README.md). And a reversal only takes back a payment that isn't settled yet. Once the banks have moved the money, it goes back as a refund, which is a new payment in the other direction. What the four digits of the type mean and how a bitmap is read is on the page [Authorization, Capture & Settlement](../../../internet-platforms/card-payments/authorization-capture-settlement/README.md).

<a id="wi-12"></a>
## `WI-12` Last ACK of TCP
<!-- On the Wire |  | How every computer guesses when a goodbye has arrived -->
TCP, the set of rules under most connections on the internet, meets the two generals at each goodbye. The side that closes first sends the last confirmation, an ACK, and can't know whether it arrived. If it's lost, the other side repeats its own goodbye, the FIN, and somebody has to be there to answer.

```text
closer                          other side
  |---- FIN ------------------------>|
  |<--- ACK, FIN --------------------|
  |---- ACK, the last message ---X   |     lost, so the other side repeats its FIN
  |  TIME_WAIT: still here           |
  |<--- FIN -------------------------|
  |---- ACK ------------------------>|
```

TCP gives up certainty and takes a time limit. The closer remembers the connection for a while in a state called TIME_WAIT, and after that assumes that all is well. How long? The standard says twice the longest life of a packet, sets that life to 2 minutes, and calls the number an engineering choice [[5]](#r5). That makes 4 minutes. Linux 6.18 has 60 s written into its code [[10]](#r10). The Mac on which our programs run (Apple M1 Max) has a setting of 15 s for one life. The program closes a connection to itself and then asks for the same port, the number of its end of the line, until the system gives it back. Meanwhile `netstat -an` lists the old connection as TIME_WAIT:

```text
$ python3 timewait.py
right after closing: Address already in use
Darwin arm64: port free again after 31 s
```

That's two lives of 15 s, on this Mac. On Linux expect about a minute, by the number in its code. We haven't run it there.

240 s, 60 s and about 30 s are three guesses at the same unknown. For the goodbye a guess that's too short costs little: the repeated FIN is answered with a reset (RST, "I know of no such connection"), the other side drops the connection too, and all data had arrived before. But the state has a second job. It keeps late packets of the old connection away from a new one between the same two ports [[5]](#r5). So it isn't a number to shorten without thinking.

For the payment a clean goodbye proves nothing. TCP confirms that bytes have reached the other computer, not that a program has charged a card. And the well-known opening of TCP with three messages is no way around the proof either. It has a last message too, and the client starts to send without knowing whether it arrived. [Three-Way Handshake](../../../networking/tcp/three-way-handshake/README.md) can live with that, because its two sides only tell each other from which number they count. Neither does any harm if it's the only one that has begun. More on the goodbye is in [Connection States & TIME_WAIT](../../../networking/tcp/connection-states-time-wait/README.md).

<a id="wi-13"></a>
## `WI-13` Related Impossibility Results
<!-- On the Wire |  | Four results that people mix up, and the way out of each -->
Four famous results say "impossible", each under other conditions. Whoever quotes the wrong one also looks for the wrong way out.

| Result | Messages | Computers | What can't be done | Way out |
|---|---|---|---|---|
| **Two generals** | can get lost | both work | both certain that they act together | one side decides, the other asks until it knows |
| [FLP](../flp-impossibility/README.md) [[11]](#r11) | all arrive, at any time | one may crash | an agreement that's sure to be reached | timeouts, or random choices |
| [CAP](../cap-theorem/README.md) | lost between two groups | all work | everybody answers, and always with the newest value | one group stops answering, or both answer and some values are old |
| [Byzantine generals](../../failure-models/byzantine-faults/README.md) [[12]](#r12) | all arrive, within a time limit | up to f of them lie | agreement of 3f computers or fewer, without signatures | 3f + 1 computers, or signatures |

The terminal with its silent line is the first row. A cluster of five servers that can't elect a leader has another problem. [Raft](../../consensus/raft/README.md) works with lost messages because it asks for less: a majority decides, a server that missed the news learns it later, and nobody acts on the belief that all others already know.

<a id="rc-14"></a>
## `RC-14` Visa Europe's Pending Payments, 2018
<!-- Real Cases | When the answer was late | Cards that were refused in the shop and still had money put aside -->
**What people saw.** On June 1, 2018, for about ten hours, many card payments failed all over Europe. For some of these payments, the money was put aside on the cardholder's account all the same. The payment had failed, and the account showed it as pending [[13]](#r13).

**What happened inside.** Visa's systems stand between the shop's bank and the bank that issued the card, called the issuer. Of 51.2 million payments 5.2 million "failed to process". Visa's letter to the British parliament uses that term for two things: Visa's system didn't respond within the time limit, generally 10 to 15 s, or it declined by mistake. And it says that there were cases in which such a payment had failed, "but a 'hold' for a pending transaction was placed on the cardholder's account by the issuer". In our words: the Marlin was pulling, and the Inês saw fog.

```mermaid
sequenceDiagram
    participant S as Shop
    participant V as Visa
    participant I as Issuer
    S->>V: may I have 100.00?
    V->>I: may I have 100.00?
    Note over I: puts 100.00 aside
    I-->>V: yes
    Note over V: no answer to the shop<br/>within 10 to 15 s
    Note over S: failed
```
*Figure 15: One way in which a payment fails and is held all the same. The letter names the two ends, the failure and the hold. The steps between them are our reading.*

**The cause.** A switch, a device that directs the messages in one of Visa's two data centers, failed only partly. That kept its backup from taking over, and the sick center went on sending messages that clogged the healthy one. Why the switch failed wasn't known yet when the letter was written. [Design a Payment System](../../../system-design/hard-system-problems/design-a-payment-system/README.md) tells the outage minute by minute. For this page one thing matters: the failure lay between the two sides of a payment.

**The second swipe.** Many people tried again. The letter counts these repeats: with them taken into account, the share of failed payments falls by about half. As we read it, whoever holds the card up again at a till starts a *new* payment, and it could leave a second hold. That's not yet a second charge: a hold is money put aside, and it's freed again if the payment isn't completed. Asked whether anybody lost money for purchases that weren't completed, Visa answered no: cardholders "should not in any cases be charged" for those.

**What was done.** Visa worked with the issuers and gave them data, so that pending payments were resolved and removed. How many holds there were isn't in the letter. Of the switch it replaced the parts that had failed. Two things were announced: a program that watches the switch and takes it out of service if the same errors show up, and the move of Europe's payments to Visa's global system, VisaNet, by the end of 2018. That move had begun in February, before the outage.

**In the language of the fog**: when a boat has pulled and the other one has seen nothing, somebody has to call the haul off. If neither boat does, somebody has to go through the nets afterwards, one by one.

Sources: [[13]](#r13)

# Build your own
You build the fog, prove that no plan beats it, and then write a till that needs none.

<a id="by-15"></a>
## `BY-15` Fog, Lamps & a Till
<!-- Build Your Own | Five small steps | From lost lights to a payment that survives the fog -->
You need Python 3.9 or later and nothing else. Make a folder, save each program in it under the name that its output begins with (`step1.py`, `step2.py` and so on), open a command line in that folder, and type what stands after the `$`. Keep them together, because later steps use earlier ones. Each adds one idea. The fog is a random number, and `random.seed` makes it the same fog each time, so you get the same numbers as here.

**Step 1: signal more often.** The Inês signals n times and pulls at six, whatever happens. How many nets are torn in 200,000 evenings?

```python
# Step 1: two boats, one net, and lamps in the fog. The Inês signals "pull at six" n times and
# pulls at six. The Marlin pulls if it has seen the plan at least once. Run: python3 step1.py
import random

def light_gets_through(loss):
    return random.random() >= loss

def evening(signals, loss):
    """Is the net torn? It is if exactly one boat pulls."""
    ines_pulls = True
    marlin_pulls = any([light_gets_through(loss) for _ in range(signals)])
    return ines_pulls != marlin_pulls

if __name__ == "__main__":
    random.seed(805)
    evenings = 200_000
    print("lights lost   signals   torn nets in 200,000 evenings   by the formula")
    for loss in (0.10, 0.50):
        for signals in (1, 3, 9):
            torn = sum(evening(signals, loss) for _ in range(evenings))
            expected = evenings * loss ** signals
            print(f"{loss:11.0%} {signals:9} {torn:19,} {expected:27,.4f}")
            assert abs(torn - expected) < 5 * (expected + 1) ** 0.5
```

```text
$ python3 step1.py
lights lost   signals   torn nets in 200,000 evenings   by the formula
        10%         1              19,936                 20,000.0000
        10%         3                 188                    200.0000
        10%         9                   0                      0.0002
        50%         1              99,993                100,000.0000
        50%         3              25,010                 25,000.0000
        50%         9                 373                    390.6250
```

The counts lie close to loss ⁿ. The third row shows a 0, and that isn't "never": the formula says 0.0002, one torn net in 5,000 times as many evenings.

**Step 2: look for a better plan.** Instead of thinking about it, try. The boats signal in turn, as in Level 1. What a boat knows is how many lights it has seen, so a rule is a list of yes and no: pull after 0 lights, after 1, after 2. The program goes through each pair of rules and lets the fog begin at every possible light.

```python
# Step 2: is there a better plan? Try them all. The boats signal in turn, and nobody signals before
# they have seen the light before. A rule says for each boat after how many seen lights it pulls.
# Run: python3 step2.py
from itertools import product

def try_all_rules(lights, silence_means_no=True):
    """How many rules are there, and how many never tear the net and sometimes catch fish?"""
    ines_views = lights // 2 + 1                 # the Inês sees lights 2, 4, 6 ...: 0, 1, 2 ... of them
    marlin_views = (lights + 1) // 2 + 1         # the Marlin sees lights 1, 3, 5 ...
    rules, good = 0, []
    for ines in product([False, True], repeat=ines_views):
        for marlin in product([False, True], repeat=marlin_views):
            if silence_means_no and (ines[0] or marlin[0]):
                continue                         # without any light nobody may pull
            rules += 1
            # the fog can swallow any light, and then the later ones are never sent
            runs = [(ines[got // 2], marlin[(got + 1) // 2]) for got in range(lights + 1)]
            if all(a == b for a, b in runs) and (True, True) in runs:
                good.append((ines, marlin))
    return rules, good

if __name__ == "__main__":
    print("lights in the plan   rules tried   rules that work")
    for lights in range(1, 11):
        rules, good = try_all_rules(lights)
        print(f"{lights:18} {rules:13,} {len(good):17}")
        assert not good
    rules, good = try_all_rules(3, silence_means_no=False)
    print(f"3 lights, and pulling without any light is allowed: {len(good)} of {rules} rules works:")
    for ines, marlin in good:
        print("  the Inês pulls after 0, 1 lights:", *ines, "| the Marlin after 0, 1, 2:", *marlin)
```

```text
$ python3 step2.py
lights in the plan   rules tried   rules that work
                 1             2                 0
                 2             4                 0
                 3             8                 0
                 4            16                 0
                 5            32                 0
                 6            64                 0
                 7           128                 0
                 8           256                 0
                 9           512                 0
                10         1,024                 0
3 lights, and pulling without any light is allowed: 1 of 32 rules works:
  the Inês pulls after 0, 1 lights: True True | the Marlin after 0, 1, 2: True True True
```

That's the proof of [PR-08](#pr-08), checked by counting for plans with lights in turn. The last lines switch off the condition that silence means no. Now exactly one rule works: always pull, whatever you see. That's the agreement from the harbor, and it sends no news.

**Step 3: one decides, the other asks.** From here on it's the till. The service writes each number into its ledger once. The terminal asks until an answer comes, first with a new number on each try, then with the same.

```python
# Step 3: stop looking for certainty. The service decides alone, and the terminal asks until it
# knows. Once with a new number on each try, once with the same number. Run: python3 step3.py
import random
LOSS = 0.10

def arrives():
    return random.random() >= LOSS

class Service:
    def __init__(self):
        self.ledger = {}                         # number of the payment -> amount

    def pay(self, number, amount):
        self.ledger.setdefault(number, amount)   # a number that is known changes nothing
        return "approved"

def purchase(service, customer, same_number):
    """Ask until an answer comes. Returns the number of tries."""
    tries = 0
    while True:
        tries += 1
        number = (customer, 1 if same_number else tries)
        if arrives():                            # the request
            answer = service.pay(number, 100)
            if arrives():                        # the reply
                return tries

if __name__ == "__main__":
    for same_number in (False, True):
        random.seed(805)
        service, customers = Service(), 10_000
        tries = sum(purchase(service, c, same_number) for c in range(customers))
        charges = [0] * customers
        for customer, _ in service.ledger:
            charges[customer] += 1
        print("same number on each try" if same_number else "new number on each try ",
              f"| tries {tries:,} | charged once {charges.count(1):,}",
              f"| more than once {sum(c > 1 for c in charges):,} | never {charges.count(0)}")
        if same_number:
            assert charges.count(1) == customers
```

```text
$ python3 step3.py
new number on each try  | tries 12,411 | charged once 8,936 | more than once 1,064 | never 0
same number on each try | tries 12,411 | charged once 10,000 | more than once 0 | never 0
```

The fog is the same in both rows, and so are the tries. With new numbers 1,064 customers pay twice or more, near the 1,000 that [SI-05](#si-05) computed. With the same number nobody does. `setdefault` is the whole trick: it writes only if the number isn't there.

**Step 4: two real programs.** So far the fog was a function call. Now the service is a process of its own, which means a second program that runs at the same time and shares no variables with the first. The two send each other real messages with UDP, a way of sending without any promise that a message arrives. On one computer hardly any gets lost, so a list says which ones the terminal shall lose: the request of try 1 and the reply of try 2.

```python
# Step 4: the same with two real processes and real messages (UDP). The fog is a list: it says which
# messages of payment 17 get lost. Run: python3 step4.py
import json, socket, subprocess, sys

def service():
    """The second process. It keeps the ledger, and says what it does."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind(("127.0.0.1", 0))
    print(sock.getsockname()[1], flush=True)     # tell the terminal our port
    ledger = {}
    while True:
        data, sender = sock.recvfrom(1000)
        message = json.loads(data)
        if message["type"] == "stop":
            return print(json.dumps(ledger), flush=True)
        known = message["number"] in ledger
        ledger.setdefault(message["number"], message["amount"])
        reply = {"number": message["number"], "try": message["try"], "result": "approved", "known": known}
        sock.sendto(json.dumps(reply).encode(), sender)

def terminal(lost):
    child = subprocess.Popen([sys.executable, __file__, "service"], stdout=subprocess.PIPE, text=True)
    try:
        address = ("127.0.0.1", int(child.stdout.readline()))
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.settimeout(1.0)                     # one second of patience, as on the page
        for attempt in range(1, 6):
            pay = {"type": "pay", "number": "17", "amount": 100, "try": attempt}
            if ("request", attempt) not in lost:
                sock.sendto(json.dumps(pay).encode(), address)
            try:
                reply = json.loads(sock.recv(1000))
                if ("reply", attempt) in lost:   # the fog swallows it: wait on, as if it never came
                    reply = json.loads(sock.recv(1000))
                print(f"try {attempt}: {reply['result']}", "(the service knew 17 already)" * reply["known"])
                break
            except socket.timeout:
                print(f"try {attempt}: no answer")
        sock.sendto(b'{"type": "stop"}', address)
        print("ledger of the service:", child.stdout.readline().strip())
    finally:
        child.kill()
        child.wait()

if __name__ == "__main__":
    if sys.argv[1:] == ["service"]:
        service()
    else:
        terminal(lost=[("request", 1), ("reply", 2)])
```

```text
$ python3 step4.py
try 1: no answer
try 2: no answer
try 3: approved (the service knew 17 already)
ledger of the service: {"17": 100}
```

After try 1 and try 2 the terminal knows equally little. In truth nothing had happened after the first, and the card was charged after the second. The number 17 makes the difference harmless.

**Step 5: call it off.** After five silent tries the terminal takes the payment back, and repeats that until it's answered. The fog is much thicker here, 40 %, so that it happens often. And half of the lost requests aren't lost but stuck: they turn up in the evening.

```python
# Step 5: call it off. After 5 silent tries the terminal gives up and takes the payment back. The
# reversal is a message too, so it is repeated until it is answered. Run: python3 step5.py
import random
from step3 import Service

class Till(Service):
    def __init__(self):
        super().__init__()
        self.reversed = set()

    def pay(self, number, amount):
        if number in self.reversed:              # a late payment meets the mark
            return "reversed"
        return super().pay(number, amount)

    def reverse(self, number):
        self.reversed.add(number)                # leave the mark, even if nothing is there yet
        self.ledger.pop(number, None)
        return "reversed"

def purchase(service, number, loss, late):
    """Returns what the terminal believes. `late` collects requests that are stuck on the way."""
    arrives = lambda: random.random() >= loss
    for _ in range(5):
        if arrives():
            if service.pay(number, 100) == "approved" and arrives():
                return "approved"
        elif random.random() < 0.5:              # half of the lost ones are only late
            late.append(number)
    while True:                                  # give up, and say so until somebody answers
        if arrives() and service.reverse(number) == "reversed" and arrives():
            return "reversed"

def day(service, customers=20_000, loss=0.40):
    random.seed(805)
    late = []
    believes = [purchase(service, n, loss, late) for n in range(customers)]
    for number in late:                          # in the evening the stuck requests turn up
        service.pay(number, 100)
    print("approved", f"{believes.count('approved'):,}", "| reversed", f"{believes.count('reversed'):,}",
          "| late requests", f"{len(late):,}")
    free = sum(b == "approved" and n not in service.ledger for n, b in enumerate(believes))
    paid = sum(b == "reversed" and n in service.ledger for n, b in enumerate(believes))
    print("shoes without a charge:", free, "| charges without shoes:", paid)
    return free, paid

if __name__ == "__main__":
    assert day(Till()) == (0, 0)
```

```text
$ python3 step5.py
approved 17,862 | reversed 2,138 | late requests 9,977
shoes without a charge: 0 | charges without shoes: 0
```

By hand: a try is silent with 1 − 0.6 × 0.6 = 0.64, five with 0.64⁵ = 0.107, and that's about 2,150 of 20,000 customers. All of them end the same way on both sides, and so do the others. Thousands of late requests find either their own line in the ledger or the mark of a reversal.

One thing this toy leaves out is the crash. Its terminal keeps the open number only in memory, and a real one saves it before the first try. [Partial Failure](../../failure-models/partial-failure/README.md) builds that.

<a id="by-16"></a>
## `BY-16` Break It
<!-- Build Your Own |  | Two deciders, and a reversal that forgets -->
**Let both decide.** Suppose the service wants to be certain too. It waits for a "thanks" from the terminal, and if none comes, it takes the charge back by itself. It sounds careful. The second one is quieter: a reversal for a payment that isn't in the ledger answers "nothing here" and leaves no mark.

```python
# Break it, twice. "both": the service also decides. If it hears no thanks, it takes the charge back.
# "forget": a reversal of an unknown payment leaves no mark. Run: python3 break1.py both
import random, sys
from step3 import Service
from step5 import Till, day

def both_decide(customers=10_000, loss=0.10):
    random.seed(805)
    arrives = lambda: random.random() >= loss
    service, shoes = Service(), set()
    for number in range(customers):
        while True:                              # the terminal asks until it knows, as in step 3
            if arrives():
                service.pay(number, 100)
                if arrives():
                    break
        shoes.add(number)                        # it was approved, so the customer gets the shoes
        if not arrives():                        # the thanks are lost ...
            del service.ledger[number]           # ... and the service decides too
    print(f"{customers:,} purchases | shoes without a charge: {len(shoes - set(service.ledger)):,}")

class Forgetful(Till):
    def reverse(self, number):
        if number in self.ledger:
            return super().reverse(number)
        return "reversed"                        # "nothing here", and no mark

if __name__ == "__main__":
    if sys.argv[1:] == ["both"]:
        both_decide()
    elif sys.argv[1:] == ["forget"]:
        day(Forgetful())
    else:
        sys.exit("say both or forget")
```

```text
$ python3 break1.py both
10,000 purchases | shoes without a charge: 1,033
```

```text
$ python3 break1.py forget
approved 17,862 | reversed 2,138 | late requests 9,977
shoes without a charge: 0 | charges without shoes: 187
```

With two deciders the shop loses about every tenth pair of shoes, exactly the share of lost thanks. No message was wrong and no program crashed. The service just treated silence as a no.

In the second run 187 customers pay for shoes that they never got. None of their five requests had arrived in time, at least one of them turned up after the reversal, and the ledger had no memory of it. This one passes every test in which messages arrive in order.

<a id="by-17"></a>
## `BY-17` Exercises
<!-- Build Your Own |  | From a sum on paper to a cash machine -->
**1. A thicker fog.** The loss is 20 % and the terminal tries five times. In how many of all payments is it still silent? In how many of those is the card charged?

<details><summary>Answer</summary>

A try is silent with 1 − 0.8 × 0.8 = 0.36, five are silent with 0.36⁵ = 0.00605. All five requests are lost with 0.2⁵ = 0.00032. So the card is untouched in 0.00032 / 0.00605 = 5.3 % of the silent cases and charged in 94.7 %.

```python
# Exercise 1: 20 % loss and 5 tries. How often is it still silent, and how often was the card charged
# then? Formula and 2,000,000 simulated purchases. Run: python3 ex1.py
import random
loss, tries, runs = 0.20, 5, 2_000_000
silent = (1 - (1 - loss) ** 2) ** tries
untouched = loss ** tries
print(f"formula:   silent {silent:.3%}, of these charged {1 - untouched / silent:.1%}")

random.seed(805)
n_silent = n_charged = 0
for _ in range(runs):
    charged = False
    for _ in range(tries):
        if random.random() >= loss:
            charged = True
            if random.random() >= loss:
                break
    else:
        n_silent += 1
        n_charged += charged
print(f"simulated: silent {n_silent / runs:.3%}, of these charged {n_charged / n_silent:.1%}")
```

```text
$ python3 ex1.py
formula:   silent 0.605%, of these charged 94.7%
simulated: silent 0.594%, of these charged 94.6%
```

</details>

**2. Two good clocks.** Both boats buy clocks that never differ by more than a second. The rule is now: Benedita signals once at 5:40, and Caetano answers "seen" once. Whoever knows at 5:59 that the other one knows the plan pulls at six. Does the net still tear?

<details><summary>Answer</summary>

The rule sounds safe, but look at who knows what. After the first light Caetano knows that Benedita knows the plan, since it's hers. So he pulls. Benedita needs his answer for the same knowledge. If it's lost, she doesn't pull, and that's Figure 3 again. The clocks make sure that both would pull at the same second. They don't tell Benedita whether Caetano is coming.

A clock does help if the missing message can do no harm: "we pull every evening at six" needs clocks and no light. It also helps to end something on both sides at the same time, which is how [Leases](../../coordination-services/leases/README.md) work.

</details>

**3. The cash machine.** Jim Gray's example from [PR-08](#pr-08): a computer in Tokyo debits the account, a machine in Fuessen pays out the cash. Cash can't be taken back. Who should act first, and what happens after each lost message?

<details><summary>Answer</summary>

Debit first, then pay out, because a debit can be undone and cash can't. Tokyo's ledger decides.

| What goes wrong | What the machine does | How it ends |
|---|---|---|
| the request is lost | asks again with the same number | debited once, then cash |
| the reply is lost | asks again with the same number | the ledger knows the number, debited once, then cash |
| no answer after the last try | gives no cash and reverses until it's answered | no debit, no cash |
| the reply is there, but the cash is stuck | reverses, reason "misdispense" | no debit, no cash |
| the machine loses power while the cash comes out | after the restart it can't be sure whether the cash was taken | the machine's own count decides later |

The last row can't be removed. Between the cash and the machine's note about it lies the same gap, only without a network. The other order, cash first and debit until it's answered, is possible too. Then the bank carries the risk that the account is empty.

</details>

**4. One in a hundred.** How many lights does the plan with the secret number need if the worst fog may tear the net in at most 1 of 100 evenings? What's the chance that both pull if just one light at the very end is swallowed?

<details><summary>Answer</summary>

The risk is 1 / (n − 1), so n = 101. If the last light is lost, 100 have arrived. The levels are 100 and 99, and only k = 100 tears the net. Both pull with 99 %.

```text
$ python3 threshold.py 101
101 lights, k drawn from 1 to 100
arrived   both pull   torn
      0        0.0%   0.0%
      1        0.0%   1.0%
      2        1.0%   1.0%
      3        2.0%   1.0%
     50       49.0%   1.0%
    100       99.0%   1.0%
    101      100.0%   0.0%
worst fog: torn in 1.00% of the evenings
fog that swallows each light with 10 %: both 8.1%, torn 0.9%
```

The last line shows the price again. With every tenth light lost by chance, a chain that long hardly ever gets far, and both pull in only 8.1 % of the evenings.

</details>

The page's other programs print its tables: `python3 chances.py` for Level 2, `python3 threshold.py 11`, `python3 reversal.py` and `python3 timewait.py` for Level 3.

# Reference
What to remember, and where it comes from.

<a id="rf-18"></a>
## `RF-18` What People Get Wrong
<!-- Reference | Look it up | Seven beliefs that cost money at the till -->
| Belief | What's true |
|---|---|
| "No answer means it didn't work." | At one try and small loss it's nearly a coin toss. After several tries it depends on whether messages were lost one by one or the line was dead, and you can't see which. Ask about the same number ([SI-05](#si-05), [SI-06](#si-06)) |
| "One more confirmation makes it safe." | It moves the doubt to the other side. The whole chain arrives less often, and when anybody acts, one side is alone as often as before ([PR-09](#pr-09)) |
| "A better network solves it." | A better network makes silence rarer. What silence means stays as unclear as before |
| "TCP's handshake solves it." | It has a last message too. It gets by because neither side does harm by starting alone ([WI-12](#wi-12)) |
| "Then two computers can never agree on anything." | They can't both be *certain at the same time*. They can end up with the same ledger, as soon as messages get through |
| "Consensus is impossible because of the two generals." | That's another result with other conditions ([WI-13](#wi-13)). Raft and its relatives live with lost messages |
| "After a timeout we send a reversal, and that's that." | The reversal can be lost, be late, or overtake the payment. It's repeated until it's answered, and it leaves a mark ([BY-16](#by-16)) |

<a id="rf-19"></a>
## `RF-19` Glossary & Formulas
<!-- Reference |  | The words and the four sums of this page -->
| Term | Meaning | In the scene |
|---|---|---|
| Acknowledgment (ACK) | a message that says another one has arrived | "seen" |
| Local view | all that one side has sent and received. Its decisions can depend on nothing else | what Benedita has seen from her boat |
| Common knowledge | everybody knows it, and knows that everybody knows it, without end | what was agreed in the harbor |
| Unknown outcome | silence after a request: done or not done | "No answer. Did he see it?" |
| Idempotency key | the number of one purchase, the same on each try. Idempotent is what can be done twice without doing more | "haul 17" |
| Reversal | a message that undoes a payment, whether it had worked or not | "haul 17 is off" |
| Hold | money that the bank has put aside for a payment that isn't finished | the Marlin pulls gently |

| Formula | Gives | At p = 0.1 |
|---|---|---|
| pⁿ | all n copies are lost | n = 3: 0.001 |
| (1 − (1 − p)²)ⁿ | n tries, and no answer to any | n = 3: 0.00686 |
| (1 − p) / (2 − p) | charged, given silence after one try | 0.474 |
| 1 / (1 − p)² | tries until an answer, on average | 1.235 |

<a id="rf-20"></a>
## `RF-20` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Akkoyunlu, Ekanadham, Huber, "Some Constraints and Tradeoffs in the Design of Network Communications", *SOSP* 1975 [link](https://dsg.tuwien.ac.at/linksites/teaching/courses/AdvancedDistributedSystems/download/1975_Akkoyunlu,%20Ekanadham,%20Huber_Some%20constraints%20and%20tradeoffs%20in%20the%20design%20of%20network%20communications.pdf) | `read` |
| <a id="r2"></a>2 | Gray, "Notes on Data Base Operating Systems", section 5.8.3.3, 1978 [link](https://jimgray.azurewebsites.net/papers/dbos.pdf) | `read` |
| <a id="r3"></a>3 | Halpern, Moses, "Knowledge and Common Knowledge in a Distributed Environment", *Journal of the ACM* 37(3), 1990 [link](https://arxiv.org/abs/cs/0006009) | `read` |
| <a id="r4"></a>4 | Worldpay (FIS), *ISO 8583 Reference Guide*, V2.46, 2023: figures 3-3 and 3-10, tables 2-52 and 5-92, field 90 [link](https://developerengine.fisglobal.com/assets/pdf/Worldpay_ISO_8583_Reference_Guide_V2.46.pdf) | `read` |
| <a id="r5"></a>5 | RFC 9293, "Transmission Control Protocol (TCP)", 2022 [link](https://www.rfc-editor.org/rfc/rfc9293.txt) | `read` |
| <a id="r6"></a>6 | Adyen, "Verify transaction status", documentation, read in December 2026 [link](https://docs.adyen.com/point-of-sale/basic-tapi-integration/verify-transaction-status) | `read` |
| <a id="r7"></a>7 | Commonwealth Bank of Australia, Connected Payments, "Timeout Processes", read in December 2026 [link](https://docs.connectedpayments.cba.com.au/docs/faq-support/Operational-Reference/timeout-processes) | `read` |
| <a id="r8"></a>8 | Stripe, API reference, "Idempotent requests", read in December 2026 [link](https://docs.stripe.com/api/idempotent_requests) | `read` |
| <a id="r9"></a>9 | Varghese, Lynch, "A Tradeoff Between Safety and Liveness for Randomized Coordinated Attack Protocols", *PODC* 1992 [link](https://groups.csail.mit.edu/tds/papers/Lynch/podc92.pdf) | `read` `exp` |
| <a id="r10"></a>10 | Linux 6.18, `include/net/tcp.h`, `TCP_TIMEWAIT_LEN` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/include/net/tcp.h) | `read` |
| <a id="r11"></a>11 | Fischer, Lynch, Paterson, "Impossibility of Distributed Consensus with One Faulty Process", *Journal of the ACM* 32(2), 1985 [link](https://groups.csail.mit.edu/tds/papers/Lynch/jacm85.pdf) | `read` |
| <a id="r12"></a>12 | Lamport, Shostak, Pease, "The Byzantine Generals Problem", *ACM TOPLAS* 4(3), 1982 [link](https://www.microsoft.com/en-us/research/uploads/prod/2016/12/The-Byzantine-Generals-Problem.pdf) | `read` |
| <a id="r13"></a>13 | Visa Europe, letter of Charlotte Hogg to the Treasury Committee of the House of Commons, June 15, 2018 [link](https://www.parliament.uk/globalassets/documents/commons-committees/treasury/correspondence/2017-19/visa-response-150618.pdf) | `read` |
