<!-- NW-13.15 | deep | L -->
# Functions (Lambda, Cloud Run Functions)
`NW-13.15` [Cloud](../../README.md) › Cloud Services › Compute · about 78 minutes

A function is a piece of your program that a cloud provider starts when something happens, and only then. You rent no computer, you pay for the moments in which it works, and a thousand calls at once are the provider's problem. It's how many shops send receipts, shrink photos and draw tickets. After this page you can say how many copies of your code run at any moment, why the first call is slow, why one order can become two tickets, and from which size on a rented machine is cheaper.

**Needs**: [Virtual Machines](../virtual-machines/README.md), [Little's Law](../../../reliability-performance/performance-laws/littles-law/README.md). **Leads to**: [Cold Starts](../cold-starts/README.md), [Edge Functions (Cloudflare Workers, Lambda@Edge)](../edge-functions/README.md), [Design a Function Platform](../../../system-design/infrastructure-platform-problems/design-a-function-platform/README.md), [Durable Execution](../../../apis-backend/correctness-patterns/durable-execution/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 11 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Noor and the Child Seat</a></td><td>Why the first passenger waits six minutes and the next one doesn't</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">One Party per Taxi</a></td><td>How many taxis are on the road, and why a closed barrier empties the stand</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">The Hotel by the Lake</a></td><td>Why one guest gets two taxis, and when a hotel should buy its own bus</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From the Taxi Stand to a Function</a></td><td>Which part of a cloud is the taxi, the seat and Petra</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 23 minutes</td></tr>
    <!-- Function & Event -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Function & Event</h3>
    <h8>What you write</h8></td>
    <td nowrap><code>EV-05</code></td><td><a href="#ev-05">Event Handler</a></td><td>What a function looks like, and how to publish and call it</td></tr>
    <tr><td nowrap><code>EV-06</code></td><td><a href="#ev-06">Cold & Warm Starts</a></td><td>Which work happens once per sandbox and which once per call</td></tr>
    <!-- Concurrency -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Concurrency</h3>
    <h8>Taxis on the road</h8></td>
    <td nowrap><code>SC-07</code></td><td><a href="#sc-07">Concurrency Formula</a></td><td>How many sandboxes 1,200 orders a second need, and what a slow service does to that</td></tr>
    <tr><td nowrap><code>SC-08</code></td><td><a href="#sc-08">Reserved & Provisioned Concurrency</a></td><td>Which setting protects a database, and which one takes away the wait</td></tr>
    <!-- Calling a Function -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Calling a Function</h3>
    <h8>Who waits, who repeats</h8></td>
    <td nowrap><code>IV-09</code></td><td><a href="#iv-09">Synchronous, Asynchronous & Queue Invocation</a></td><td>Who tries again when a call fails, how often, and for how long</td></tr>
    <tr><td nowrap><code>IV-10</code></td><td><a href="#iv-10">Idempotent Handlers</a></td><td>What a function must be able to stand, because every way can deliver twice</td></tr>
    <!-- Cost -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Cost</h3>
    <h8>What the meter counts</h8></td>
    <td nowrap><code>CO-11</code></td><td><a href="#co-11">GB-Seconds & Memory Size</a></td><td>What one ticket costs, and whether more memory makes it cheaper</td></tr>
    <tr><td nowrap><code>CO-12</code></td><td><a href="#co-12">Function vs Machine Break-Even</a></td><td>From how many calls a month a machine that runs all day is cheaper</td></tr>
    <tr><td nowrap><code>CO-13</code></td><td><a href="#co-13">Billed Waiting Time</a></td><td>What a slow service costs when time is the product</td></tr>
    <!-- Platforms -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Platforms</h3>
    <h8>Taxis and buses</h8></td>
    <td nowrap><code>PL-14</code></td><td><a href="#pl-14">Many Requests per Sandbox</a></td><td>When strangers may share a sandbox, and what that changes</td></tr>
    <tr><td nowrap><code>PL-15</code></td><td><a href="#pl-15">Provider Limits</a></td><td>Which limit you meet first, and the usual way around it</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 30 minutes</td></tr>
    <!-- Inside a Call -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Inside a Call</h3>
    <h8>Noor and Leila in milliseconds</h8></td>
    <td nowrap><code>IP-16</code></td><td><a href="#ip-16">Invoke Path in Slow Motion</a></td><td>What happens between the call and the PDF, step by step, cold and warm</td></tr>
    <tr><td nowrap><code>IP-17</code></td><td><a href="#ip-17">Lambda Runtime API</a></td><td>The three HTTP requests that turn a loop into a serverless function</td></tr>
    <tr><td nowrap><code>IP-18</code></td><td><a href="#ip-18">Freeze & Thaw</a></td><td>What happens to timers, connections and clocks in the pause</td></tr>
    <tr><td nowrap><code>IP-19</code></td><td><a href="#ip-19">Worker Oversubscription</a></td><td>Why a provider can let you pay nothing for a frozen sandbox</td></tr>
    <!-- Sudden Load -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Sudden Load</h3>
    <h8>The first second of a sale</h8></td>
    <td nowrap><code>BU-20</code></td><td><a href="#bu-20">Cold Burst</a></td><td>Why the first moment needs three times as many sandboxes as the next</td></tr>
    <tr><td nowrap><code>BU-21</code></td><td><a href="#bu-21">Concurrency Scaling Rate</a></td><td>How fast new sandboxes may appear, and what the others get</td></tr>
    <!-- Queues & Loops -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Queues & Loops</h3>
    <h8>Event by event</h8></td>
    <td nowrap><code>QE-22</code></td><td><a href="#qe-22">Queue Batches & Partial Failures</a></td><td>How five orders travel together, and how one bad one doesn't drag the others along</td></tr>
    <tr><td nowrap><code>QE-23</code></td><td><a href="#qe-23">Poison Records in Streams</a></td><td>How one bad record stops everything behind it</td></tr>
    <tr><td nowrap><code>QE-24</code></td><td><a href="#qe-24">Recursive Invocation</a></td><td>How a function that calls itself fills an account within seconds</td></tr>
    <!-- Neighbors -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Neighbors</h3>
    <h8>What stands behind the function</h8></td>
    <td nowrap><code>NB-25</code></td><td><a href="#nb-25">Database Connection Storms</a></td><td>Why 216 sandboxes need 216 connections and use 24</td></tr>
    <tr><td nowrap><code>NB-26</code></td><td><a href="#nb-26">VPC-Attached Functions</a></td><td>How one shared network door replaced one per sandbox</td></tr>
    <tr><td nowrap><code>NB-27</code></td><td><a href="#nb-27">Durable Functions & Workflow Engines</a></td><td>Who remembers where a job of five steps was, when no sandbox does</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>When it didn't hold</h8></td>
    <td nowrap><code>RC-28</code></td><td><a href="#rc-28">AWS Lambda, June 13, 2023</a></td><td>How a number that had never been reached before stopped new sandboxes</td></tr>
    <tr><td nowrap><code>RC-29</code></td><td><a href="#rc-29">AWS Lambda, October 20, 2025</a></td><td>Who was served first when there weren't enough sandboxes</td></tr>
    <tr><td nowrap><code>RC-30</code></td><td><a href="#rc-30">Milkie Way, March 2020</a></td><td>How a test with a budget of $7 cost $72,000 in a day</td></tr>
    <tr><td nowrap><code>RC-31</code></td><td><a href="#rc-31">Prime Video Monitoring, March 2023</a></td><td>Why one team left functions and saved 90 %, and what that doesn't prove</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 11 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Python, no packages</h8></td>
    <td nowrap><code>BY-32</code></td><td><a href="#by-32">Function Service in Five Steps</a></td><td>A pool, a freeze, a limit, a second PDF, and the key against it</td></tr>
    <tr><td nowrap><code>BY-33</code></td><td><a href="#by-33">Break It</a></td><td>A function that calls itself, and the number that stops it</td></tr>
    <tr><td nowrap><code>BY-34</code></td><td><a href="#by-34">Exercises</a></td><td>Four questions, from a taxi stand to a bill</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Corrections, terms, sources</h8></td>
    <td nowrap><code>RF-35</code></td><td><a href="#rf-35">What People Get Wrong</a></td><td>Nine sentences that sound right, and what's true instead</td></tr>
    <tr><td nowrap><code>RF-36</code></td><td><a href="#rf-36">Formulas & Glossary</a></td><td>The sums of the page, and its terms with their place at the stand</td></tr>
    <tr><td nowrap><code>RF-37</code></td><td><a href="#rf-37">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A taxi stand on the evening of a concert. No computer needed.

<a id="id-01"></a>
## `ID-01` Noor and the Child Seat
<!-- The Idea | A scene | Why the first passenger waits six minutes and the next one doesn't -->
Noor comes out of the station of a small town with her baby Sami. In front of the station is a taxi stand. She doesn't own a car here, and she doesn't need one: she needs one ride.

![A long line of yellow taxis at the edge of a street beside a station, seen from above. Each one is empty and waits](./figures/taxi-stand.jpg)
*Figure 1: Taxis wait at Banqiao Station in Taiwan. Nobody knows yet who will get into which one, and none of them belongs to a passenger. Photo: lienyuan lee, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0), [source](https://commons.wikimedia.org/wiki/File:Taxi_stand_at_Banqiao_Station_20130329.jpg). Scaled down.*

Petra works at the stand and decides who gets which taxi. She sends Noor to Viktor. His taxi has no child seat, so he fetches one from the garage and screws it in. That takes six minutes. Then he drives her home, 12 minutes there and back.

A little later Noor's sister Leila arrives, with a baby of her own. Viktor is back, and the seat is still in his taxi. She gets in and leaves at once.

![Four pictures. At 20:00 Viktor has to fetch a child seat for Noor. At 20:06 it's in. At 20:20 Leila gets the same taxi and leaves at once. At 21:32, after an hour without a call, the seat goes back to the garage](./figures/seat.svg)
*Figure 2: The seat is fetched once and serves everybody who comes soon after. After a quiet hour the work was for nothing, and the next baby waits again.*

Why does the seat go back? Because other drivers need seats too, and there are more kinds of passengers than taxis: one has a wheelchair, one a cello, one a dog. **A taxi is prepared when somebody needs it, stays prepared for a while, and is cleared when nobody comes.**

<a id="id-02"></a>
## `ID-02` One Party per Taxi
<!-- The Idea |  | How many taxis are on the road, and why a closed barrier empties the stand -->
A taxi takes one party at a time. A stranger never gets in with Noor and Sami, even if two seats are empty. That's safe and simple: Viktor thinks of one trip, and nobody hears what others talk about. It also has a price, which shows when the concert ends.

![Five parties of two, one, three, one and four people come out at the same moment. Each gets a taxi of its own, and nine seats stay empty](./figures/parties.svg)
*Figure 3: Five parties at the same moment need five taxis. How many people sit in each doesn't matter.*

How many taxis does Petra need for the evening? A party comes every 2 minutes, and a ride takes 12. While one taxi is away, six parties come. So six taxis are always on the road. The stand has ten, and that's enough.

At 22:30 the barrier at the railway crossing goes down and stays down. Every ride now takes 30 minutes instead of 12.

![Three pictures. Six of ten taxis are on the road. The barrier closes, and Viktor waits while the meter runs from 12 to 30 euros. Eight minutes later Petra has no taxi left for Ms. Lund](./figures/crossing.svg)
*Figure 4: Not one guest more than before, and still the stand is empty after eight minutes. The rides got longer, that's all.*

Now 15 parties come while one taxi is away. Petra would need 15 taxis and has ten. If the barrier stays down, a taxi comes back every 3 minutes and a party comes every 2. **One party in three is sent away.** And the ones who sit in a taxi pay more: the meter counts minutes, one euro each. It doesn't ask whether the taxi drives or stands.

What would help? A rule: after five minutes at the barrier, turn around.

![Two pictures. At 22:35 Viktor has waited five minutes at the barrier and turns around. At 22:38 Petra has a taxi for Ms. Lund, and nine of ten taxis are on the road](./figures/turn.svg)
*Figure 5: The guest from beyond the tracks gets home later. But the stand never runs empty.*

A ride now takes at most 12 + 5 = 17 minutes. In that time eight or nine parties come, and ten taxis are enough. Whoever was brought back stands in Petra's notebook and is driven when the barrier is open. Buying more taxis helps only until those stand at the barrier too.

<a id="id-03"></a>
## `ID-03` The Hotel by the Lake
<!-- The Idea |  | Why one guest gets two taxis, and when a hotel should buy its own bus -->
The hotel by the lake orders taxis by phone. One evening the line is bad.

![Three pictures. The hotel's clerk orders a taxi for Mr. Berg, and the line crackles. He hears nothing and calls again. Ten minutes later two taxis stand in front of the hotel](./figures/twice.svg)
*Figure 6: The clerk did the right thing twice. Whoever hears no answer can't know whether the order arrived or only the answer got lost.*

Not calling again would be worse, because then Mr. Berg may get no taxi at all. So the second call must be harmless.

![Two pictures. The clerk names room 12 at nine. When he calls again, Petra finds the line in her notebook and says that it's already sent](./figures/room.svg)
*Figure 7: The cure is a name for the order. The same name twice is one ride.*

The hotel has a second question: is a taxi the right thing at all? A ride costs 12 euros. Its own minibus with a driver costs 240 euros a day, on a busy day as on a quiet one.

| Guests a day | By taxi, 12 euros each | Own minibus | Cheaper |
|---:|---:|---:|---|
| 3 | 36 | 240 | taxi |
| 20 | 240 | 240 | the same |
| 100 | 1,200 | 240 | minibus |

And if 100 guests all want to leave at nine o'clock? Then one minibus isn't enough, and taxis are good again. **What counts isn't only how many come, but how evenly.**

<a id="id-04"></a>
## `ID-04` From the Taxi Stand to a Function
<!-- The Idea |  | Which part of a cloud is the taxi, the seat and Petra -->
**Marola**, a ticket shop on the internet, has the same evening. Somebody pays for a concert, and now a ticket has to be drawn as a document to print. That takes a fifth of a second. In most minutes of the night nobody buys anything. When a famous band starts its sale, 1,200 people pay in one second.

The shop could keep computers ready for that second, all year. Or it gives the piece of program that draws tickets to a cloud provider and says: start this whenever somebody has paid. Such a piece of program is a **function**. For each order the provider takes a small, closed-off computer, called a **sandbox**, loads the function into it, and hands it the order. If the next order comes soon, the same sandbox takes it.

![Noor's order and Leila's order go to the function service, which is Petra. It hands an order to a sandbox that's ready, which is Viktor's taxi with the seat in it. A new sandbox gets its code from the machine it runs on, which is the garage](./figures/cloud.svg)
*Figure 8: The same evening in a computer. Orders come in on the left, and the service finds a sandbox that's ready, or has a new one prepared.*

| Word | At the taxi stand | In plain words |
|---|---|---|
| **Function** | "drive somebody home" | a piece of program that runs when something happens |
| **Event** | Noor and where she wants to go | the message that says what has happened |
| **Sandbox** | a taxi | a small closed-off computer that works on one event at a time |
| **Cold start** | fetching the child seat | preparing a sandbox before it can take its first event |
| **Warm** | the seat is still in it | a sandbox that's prepared and waits |
| **Concurrency** | taxis on the road | how many sandboxes work at the same moment |
| **Throttling** | "no taxi left, try later" | the service refuses an event because the limit is reached |
| **Retry** | the clerk's second call | the same event once more, because no answer came |

**Where the picture stops being true.** A child seat takes half as long as the ride. In a computer the preparation often takes longer than the work itself. A stand has ten taxis, and a provider lets each customer use a thousand sandboxes before it says no. Viktor sees the time pass while he waits for the next guest. A waiting sandbox is frozen, like a film on pause. Everything in it stays where it is, nothing moves, and for the program inside no time passes at all. And there are also buses for strangers: some services do let many events share one sandbox. Level 2 shows [when that's better](#pl-14).

**Where you've met it.** You buy a ticket, and the PDF arrives a moment later. You upload a photo, and a small copy of it appears. You ask a voice assistant for the weather. Behind such short jobs there's often a function. And on June 13, 2023 many services had errors for two hours, because the function service of the largest provider couldn't hand out sandboxes in a part of its data centers in Virginia. Level 3 tells [that day](#rc-28).

**In one breath**: a function is a taxi for a piece of work. It's prepared when somebody comes, stays ready for a while, and you pay by the minute, also while it stands at a barrier. The number of taxis you need is how often somebody comes times how long a ride takes, so slow rides empty the stand, and orders that may come twice need a name.

How do you write such a function, what does it cost, and what happens at the limit?

# Level 2: How it works
Back to Marola, the ticket shop. The taxi stand is now its function service, and one party every 2 minutes becomes 1,200 orders a second at the peak.

These words are needed from here on:

- **Request** or **call**: one use of the function. Whoever makes it is the **caller**.
- **Millisecond (ms)**: a thousandth of a second. A blink takes 100 to 400 of them.
- **Handler**: the function in your code that gets the event and returns a result.
- **Init code**: the lines outside the handler. They run once, when the sandbox starts.
- **vCPU**: a virtual processor, the share of a real processor that the sandbox gets.
- **GB-second**: one gigabyte of memory for one second. It's what the meter counts.
- **Queue**: a waiting list for messages. They stay in it until somebody has worked them off.
- **Bucket**: a folder in the provider's file storage. At AWS this storage is called S3.
- **Database**: a program that keeps tables of data and lets many others read and change them at the same time.
- **Region**: a group of data centers in one part of the world, such as Northern Virginia.
- **Poller**: a program of the service that asks a queue for new messages again and again.
- **Status 429**: the answer "too many requests". It's how a service throttles.

![The checkout calls the frontend directly, a queue is emptied by a poller which calls the frontend too. The frontend asks the assignment service for an idle sandbox. If there's none, placement has one built on a worker, a machine with sandboxes of several customers](./figures/parts.svg)
*Figure 9: The parts of a function service. You see only the left edge. Everything from the frontend on belongs to the provider.*

The way of one order through these parts:

1. A buyer pays for order 7731. The **checkout**, a program of the shop, calls the function `ticket-pdf`.
2. The **frontend** checks whether the checkout may do that.
3. The **assignment service** (Petra) looks for an idle sandbox with this function.
4. If there's none, the **placement service** picks a **worker**, a large machine, and has a sandbox built there.
5. The sandbox gets the event, draws the PDF, stores it and answers.
6. It stays, frozen, and waits for the next order.

## Reference function
| Parameter | Value | Origin |
|---|---|---|
| Function | `ticket-pdf`, one order in, one PDF out | set |
| Memory | 1,024 MB, which brings 1,024 / 1,769 = 0.58 vCPU [[6]](#r6) | set |
| Warm call | 180 ms: read the order 20, draw 110, store 50 | set |
| Cold start | 360 ms: sandbox 10, load code 60, start Python 90, init code 200 | set |
| Calls | 50 million a month, 19 a second on average, 1,200 at the peak | set |
| Account limit | 1,000 sandboxes at the same time, for all functions of an account in a region [[3]](#r3) | default of AWS |
| Price | $0.0000166667 per GB-second and $0.20 per million calls [[16]](#r16) | list, December 23, 2026 |
| The other choice | one machine with 4 vCPU and 16 GiB, $0.192 an hour, $140.16 a month | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. Prices are for Northern Virginia, on x86 processors and without the free monthly allowance. A GiB is a gigabyte counted in steps of 1,024 instead of 1,000. Most details are those of AWS Lambda, because its inside is the best documented. [Provider Limits](#pl-15) compares it with [Google](../../providers/google-cloud/README.md) and Azure.

<a id="ev-05"></a>
## `EV-05` Event Handler
<!-- Function & Event | What you write | What a function looks like, and how to publish and call it -->
Viktor doesn't look for guests. He gets one, drives, and says "done". Your code does the same: it has no loop, no port and no server, only a handler that takes an event and returns a result.

```python
import boto3                                # the library for AWS services
from botocore.config import Config
from drawing import load_fonts, draw        # your own code

FONTS = load_fonts()                        # init code: once per sandbox, the child seat
S3 = boto3.client("s3", config=Config(      # the connection is kept between calls as well
    connect_timeout=0.1, read_timeout=0.2,  # wait about 300 ms for the storage, then give up
    retries={"total_max_attempts": 1}))     # and don't try again in here

def handler(event, context):                # once per event
    pdf = draw(event["order"], event["seat"], FONTS)
    name = f"ticket-{event['order']}.pdf"
    S3.put_object(Bucket="marola-tickets", Key=name, Body=pdf)
    return {"pdf": name}
```

Two commands publish it and call it:

```bash
aws lambda create-function --function-name ticket-pdf --runtime python3.13 \
    --handler app.handler --memory-size 1024 --timeout 30 \
    --role arn:aws:iam::111122223333:role/ticket-pdf --zip-file fileb://app.zip
aws lambda invoke --function-name ticket-pdf --cli-binary-format raw-in-base64-out \
    --payload '{"order": 7731, "seat": "B12"}' answer.json
```

- **What stands outside the handler is shared by all later calls of this sandbox.** Fonts, connections and settings belong there. An order doesn't: a list that grows with each call is still there for the next buyer.
- **The rule for the barrier is the time limit in the init code**, one for each thing that the function waits for. Without it, the library waits for up to a minute, for the connection and again for the answer, before it tries once more [[41]](#r41).
- **`--timeout` is only the last net.** After 30 seconds the service ends the call, which is far too late for a storage that needs 2. Without the flag it's 3 seconds, and at most it can be 30 minutes. Until November 19, 2026 the maximum was 15, and most texts still say so [[5]](#r5)[[42]](#r42).
- **`--role` says what the function may touch**, here only its bucket. A [role](../../accounts-access/cloud-iam-roles-policies/README.md) belongs to the function, not to the person who calls it.

Sources: [[2]](#r2)[[5]](#r5)

<a id="ev-06"></a>
## `EV-06` Cold & Warm Starts
<!-- Function & Event |  | Which work happens once per sandbox and which once per call -->
Noor waited for the seat, Leila didn't. Order 7731 finds no sandbox and takes 546 ms. Order 7732 comes a moment later and takes 186 ms, in the same sandbox.

![Two columns. The cold order 7731 takes 546 ms, of which 360 are the preparation: sandbox, code, Python and init code. The warm order 7732 takes 186 ms, nearly all of it for drawing and storing](./figures/cold.svg)
*Figure 10: Two thirds of the cold call are preparation, and the largest part of that is your own init code. Computed by timeline.py from the set values.*

- **How often is a call cold?** AWS looked at real functions and found that it's typically under 1 % [[17]](#r17). For a function that's called once an hour it's nearly every call.
- **How long does a cold start take?** AWS writes "from under 100 ms to over 1 second" [[2]](#r2), and doesn't say when it measured that or with which functions. Our 360 ms are a set value between the two. Measure your own.
- **How long does a warm sandbox wait?** AWS doesn't publish it, and it isn't promised. Every few hours a sandbox is replaced even if it's always busy [[2]](#r2).
- **What shortens it?** Less init code first, because it's the largest part. Then a smaller package. Then sandboxes that are paid for being ready (**provisioned concurrency**), or a stored picture of a prepared sandbox (**SnapStart**). The page [Cold Starts](../cold-starts/README.md) takes each phase apart.
- **Preparation is on the bill.** Since August 1, 2025 AWS charges the init phase for all kinds of functions [[17]](#r17). Order 7731 is billed for 290 + 180 = 470 ms, not for the first 70. Those 70, taking a sandbox and loading the code, are the provider's own work. The 290 are Python's start (90) and your init code (200).

<a id="sc-07"></a>
## `SC-07` Concurrency Formula
<!-- Concurrency | Taxis on the road | How many sandboxes 1,200 orders a second need, and what a slow service does to that -->
A party every 2 minutes and 12 minutes per ride made six taxis. The same sum works for every function:

**sandboxes in use = calls per second x seconds per call**

At the peak: 1,200 x 0.180 = **216**. That's [Little's Law](../../../reliability-performance/performance-laws/littles-law/README.md), and it doesn't ask how the calls are spread or what they do.

Now the storage that takes the PDFs gets slow, and a call takes 2 seconds instead of 180 ms. That's the closed barrier. 1,200 x 2 = 2,400 sandboxes would be needed. The limit is 1,000, so 1,000 / 2 = 500 calls a second are served and 700 are refused.

![A straight line from zero. At 180 ms a call 216 sandboxes are in use, at 833 ms 1,000, which is the limit, and at 2 seconds 2,400 would be needed](./figures/duration.svg)
*Figure 11: The number of buyers is the same all along the line. From 833 ms on, calls are refused, only because each one takes longer. Computed by concurrency.py.*

```text
$ python3 concurrency.py duration
duration  sandboxes  served/s  refused
   90 ms        108     1,200      0%
  180 ms        216     1,200      0%
  430 ms        516     1,200      0%
  833 ms      1,000     1,200      0%
 1000 ms      1,200     1,000     17%
 2000 ms      2,400       500     58%
```

- **The cure is a time limit for each thing the function waits for.** With at most 300 ms for storing, a call takes 20 + 110 + 300 = 430 ms at worst, and 516 sandboxes are enough (third row). That's the 17 minutes of the taxi stand. The PDFs that didn't get stored need a second try later, from a queue.
- **The slow service hurts strangers.** The limit counts for all functions of the account in this region. When `ticket-pdf` holds all 1,000, the function that takes payments is refused as well.
- **216 is an average.** Buyers don't come in step. If they come independently of each other, one moment in a thousand needs more than 263 (**calc**, concurrency.py, with the Poisson distribution, a formula that says how often chance brings many together).

Sources: [[3]](#r3)

<a id="sc-08"></a>
## `SC-08` Reserved & Provisioned Concurrency
<!-- Concurrency |  | Which setting protects a database, and which one takes away the wait -->
Petra can do two things for the hotel. She can say "at most three taxis for you, and those three always". Or she can have three taxis wait there with the engine running. The two settings have similar names and do different things.

| Setting | What it does | What it costs | Take it when |
|---|---|---|---|
| none | takes from the common 1,000 | nothing | the function is unimportant or small |
| **reserved** = 300 | at most 300, and nobody else gets them | nothing, but the others share 700 | a database behind it can't take more, or it must never go short |
| **reserved** = 0 | refuses everything | nothing | something goes wrong and has to stop now |
| **provisioned** = 216 | 216 sandboxes are prepared and wait | $0.0000041667 per GB-second, idle or not [[16]](#r16) | the first buyers of a sale mustn't wait |

By hand, for a sale that starts at ten: 216 sandboxes x 1 GB x 7,200 s x $0.0000041667 = **$6.48** for two hours. The same all month costs **$2,365** (costs.py). So it's a tool for a known hour, and expensive as a habit.

- **Reserved is a limit and a guarantee in one.** With 300 for `ticket-pdf`, the 2-second storage makes it refuse calls much earlier. But payments keep their share. At least 100 have to stay unreserved [[39]](#r39).
- **Provisioned sandboxes aren't there at once.** AWS needs a minute or two before it begins, and builds up to 6,000 a minute. None of them can be used before all are ready [[3]](#r3). Start them before the sale, not with it.
- **There's a second limit for very short calls**: requests per second may be at most 10 times the concurrency [[3]](#r3). With 1,000 sandboxes that's 10,000 a second. A call of 100 ms reaches both limits at once, because each sandbox then does ten a second. Only shorter calls meet this one first.

<a id="iv-09"></a>
## `IV-09` Synchronous, Asynchronous & Queue Invocation
<!-- Calling a Function | Who waits, who repeats | Who tries again when a call fails, how often, and for how long -->
The clerk at the hotel can stay on the phone until the taxi is there. He can leave a message. Or he can hang an order slip on a hook, and Petra takes slips down when she has a taxi. A function can be called in the same three ways.

```mermaid
flowchart LR
    A["Checkout"] -->|"1 waits for<br/>the answer"| F["ticket-pdf"]
    B["Photo upload"] -->|"2 leaves an event"| Q1["Queue inside<br/>the service"]
    Q1 --> F
    C["Paid orders"] -->|"3 message"| Q2["Your own queue"]
    P["Poller"] -->|"fetches"| Q2
    P -->|"batch"| F
```
*Figure 12: Three ways to the same function. They differ in who keeps the event while something is broken.*

| | 1 Synchronous | 2 Asynchronous | 3 From a queue (SQS) |
|---|---|---|---|
| The caller gets | the result | "accepted", at once | nothing, it wrote to the queue |
| Who keeps the event | the caller | the service | your queue |
| The function fails | the caller has to repeat | 2 more tries, after 1 and 2 minutes [[7]](#r7) | the message comes back when its hiding time is over [[9]](#r9) |
| Throttled (429) | the caller has to repeat | up to 6 hours, with growing pauses up to 5 minutes [[7]](#r7) | it's tried again, with fewer calls at once. After the hiding time it comes back, and that counts as a try [[9]](#r9) |
| In the end | the caller gives up | dropped, or sent to a place that you name | your [dead-letter queue](../../../distributed-systems/delivery-guarantees/dead-letter-queues/README.md), a second queue for messages that failed too often, after the number of tries that you set |
| Can it run twice? | yes, if the caller repeats | yes, also without any error [[7]](#r7) | yes, also without any error [[10]](#r10) |

- **For order 7731 the queue is right.** The buyer waits for "paid", not for the PDF. When the storage is slow, the queue gets longer and no order is lost.
- **But tell the queue how many calls it may make at once** (`MaximumConcurrency`, 300 for example), and never more than the function has reserved [[11]](#r11). Then what's too much stays in the queue. Without this setting the poller fetches it all the same, is refused, and after the number of tries that you set, for example five, a healthy order lies in the dead-letter queue.
- **Somebody has to look into the dead-letter queue.** Set an alarm on its length, repair the cause, and send the messages back to the first queue.
- **"Dropped" is the default of the second way.** Whoever names no destination for failed events never learns which ones are gone.
- **Hiding time (visibility timeout)**: a message that was fetched is hidden from others, not deleted. It's deleted when the function has finished. If the function dies, nobody deletes it, and it appears again. Set it to at least 6 times the function's time limit [[12]](#r12): 6 x 30 s = 3 minutes here. The extra time is for repeats after a 429. With 5 tries, a message that always fails reaches the dead-letter queue after about 15 minutes.

Sources: [[7]](#r7)[[8]](#r8)[[9]](#r9)[[12]](#r12). How queues work inside is on [Message Queues](../../../distributed-systems/messaging-models/message-queues/README.md).

<a id="iv-10"></a>
## `IV-10` Idempotent Handlers
<!-- Calling a Function |  | What a function must be able to stand, because every way can deliver twice -->
Two taxis for Mr. Berg. In the table above every column says that it can run twice, so the function has to make the second run harmless. The word for that is **idempotent**.

There are two ways, and the first one is free:

- **Choose a name that comes from the order.** `ticket-7731.pdf` written twice is one file. A name with the current time in it would be two.
- **For what can't be overwritten, write down a key first.** An email, a charge and a call to another company need it. For the email of order 7731 that's a row with the key `email-7731`:

1. **Claim.** Write the row with the state "working" and an end time. The database accepts it only if there's no such row yet, or if there's one that's still "working" although its time is up. If it refuses, somebody else has done it or is doing it.
2. **Work.** Send the email.
3. **Close.** Change the state to "done".

The three steps in code, for those who want to use them. DynamoDB is a database of AWS, `ConditionExpression` is the "only if" of step 1, and names with `#` and `:` are placeholders for columns and values:

```python
now = int(time.time())
try:                                                                    # 1 claim
    table.put_item(Item={"key": f"email-{order}", "state": "working", "until": now + 60},
                   ConditionExpression="attribute_not_exists(#k) OR (#s = :w AND #u < :now)",
                   ExpressionAttributeNames={"#k": "key", "#s": "state", "#u": "until"},
                   ExpressionAttributeValues={":w": "working", ":now": now})
except table.meta.client.exceptions.ConditionalCheckFailedException:
    return already_there(order)             # done: return the old result. working: raise, so it's tried again
send_email(order)                                                       # 2 work
table.update_item(Key={"key": f"email-{order}"},                        # 3 close
                  UpdateExpression="SET #s = :d",
                  ExpressionAttributeNames={"#s": "state"}, ExpressionAttributeValues={":d": "done"})
```

- **Look and write are one step.** If you read first and write afterwards, two sandboxes can both find nothing.
- **"Working" needs an end.** If the sandbox dies in step 2, `until` lets a later try take over. The 60 seconds are longer than the function's own limit of 30, so two never work at once, and shorter than the 3 minutes after which the message comes back.
- **A gap remains.** If the sandbox dies between 2 and 3, the email is out and the row still says "working". The next try sends it again. Only the receiver can close this gap, if it accepts a key too. Stripe, PayPal and Adyen, three large payment services, [do](../../../apis-backend/correctness-patterns/idempotency/README.md#rf-40).
- **Use the order's number, not the request's.** The service gives a repeat by the caller a new request number.

What to store, for how long, and what remains uncertain is the subject of [Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md).

<a id="co-11"></a>
## `CO-11` GB-Seconds & Memory Size
<!-- Cost | What the meter counts | What one ticket costs, and whether more memory makes it cheaper -->
The meter in the taxi counts minutes. The one in the cloud counts seconds times memory, plus a tiny fee per call.

One PDF: 0.180 s x 1 GB x $0.0000166667 + $0.0000002 = $0.0000032. For 50 million a month: 9 million GB-seconds = $150, plus $10 for the calls = **$160**. A sandbox that only waits, frozen, costs you nothing.

There's one knob: memory. More of it also brings more processor, in proportion, and at 1,769 MB it's one whole vCPU [[6]](#r6). So a bigger sandbox is dearer per second and needs fewer seconds. What wins?

```text
$ python3 costs.py memory
memory     vCPU  drawing   whole call  $ per million   pure drawing, $ per million
  512 MB   0.29   220 ms      290 ms           2.62           2.03
1,024 MB   0.58   110 ms      180 ms           3.20           2.03
1,769 MB   1.00    64 ms      134 ms           4.05           2.03
3,538 MB   2.00    64 ms      134 ms           7.90           3.87
```

- **For pure drawing the size doesn't change the price** as long as the sandbox has less than one vCPU. Half the time at twice the rate is the same $2.03. So take the faster one.
- **For the whole call it does.** 70 of the 180 ms are waiting, for the order and for the storage. Waiting doesn't get shorter with more processor, and it's paid at the higher rate.
- **Above 1,769 MB a program with one thread gets nothing.** The last row costs nearly twice the row above it and isn't a millisecond faster.
- **"More memory is cheaper" is true in one case**: when the program had too little and spent its time cleaning up memory. Measure your own function at three sizes before you believe either rule.
- **There's a cheaper processor.** On Arm, another kind than x86, a GB-second costs $0.0000133334, a fifth less [[16]](#r16). If the drawing takes as long there, the month costs 9 million x $0.0000133334 + $10 = $130 instead of $160 (**calc**). All parts of your code have to exist for Arm.
- **The disk of a sandbox is the folder `/tmp`.** 512 MB are included. It can have up to 10,240 MB [[5]](#r5), and what's above 512 costs $0.0000000309 per GB-second [[16]](#r16).

<a id="co-12"></a>
## `CO-12` Function vs Machine Break-Even
<!-- Cost |  | From how many calls a month a machine that runs all day is cheaper -->
Taxi or minibus? The machine from the reference table costs $140.16 a month, whether it draws or not. One PDF needs 110 ms x 0.58 = 63.7 ms of a vCPU, so 4 vCPU can draw 62.8 a second.

![The price of the function rises in a straight line with the calls. It crosses the price of one machine at 43.8 million calls a month and that of two machines at 87.6 million](./figures/breakeven.svg)
*Figure 13: The hotel's table with other numbers. The open circle is Marola with 50 million calls. Computed by costs.py from list prices of December 23, 2026.*

```text
$ python3 costs.py month
calls a month   function   one machine   two machines
      1.0 M        3.20        140.16         280.32
     10.0 M       32.00        140.16         280.32
     43.8 M      140.16        140.16         280.32
     50.0 M      160.00        140.16         280.32
     87.6 M      280.32        140.16         280.32
    150.0 M      480.00        140.16         280.32
equal at 43.8 M = 16.7 calls/s, the machine is then 27% busy
```

By hand: $140.16 / $0.0000032 = 43.8 million calls. That's 16.7 a second, and the machine is then only 27 % busy. So **`ticket-pdf` costs as much as a machine that's idle three quarters of the time.** Whoever keeps machines busier than that pays less with machines.

This share belongs to this function, which waits 70 of its 180 ms. If it only drew, at $2.03 per million, the prices would be equal at 69 million calls, with the machine 42 % busy (costs.py). The more a function waits, the earlier a machine wins.

Marola's 50 million are beyond the first crossing. Why does it use a function all the same?

- **One machine is no machine.** If it fails, nobody gets a ticket. Two cost $280, more than the function's $160.
- **The calls don't come evenly.** 50 million a month are 19 a second. When a sale starts, it's 1,200 a second, and that takes 20 machines, **$2,803** a month if they always run. Machines that are started when needed take [about a minute](../virtual-machines/README.md), and the first minute is the sale.
- **Somebody has to look after machines**: updates, disks, replacing broken ones. Two hours of an engineer cost more than the whole bill.

For a steady load it's the other way round. If the 1,200 a second came all day, the function would cost $10,092 a month against $2,803. That's when large users move away.

<a id="co-13"></a>
## `CO-13` Billed Waiting Time
<!-- Cost |  | What a slow service costs when time is the product -->
The barrier was down, and Viktor's meter ran from 12 to 30. A function that waits for another service pays the same way, although its processor does nothing.

```text
$ python3 costs.py waiting
  180 ms a call:   9.0 M GB-seconds, $  160.00 a month
  430 ms a call:  21.5 M GB-seconds, $  368.33 a month
 2000 ms a call: 100.0 M GB-seconds, $1,676.67 a month
```

The last row is the slow storage, if it stayed slow for a month: ten times the bill for the same 50 million tickets. (It leaves out that calls are refused at the peak.) The second row is the time limit of 300 ms at its worst.

- **A function that calls a function and waits pays twice**, once for the one that works and once for the one that waits. Put a queue between them, or let a [workflow](#nb-27) wait.
- **The worst waiters are functions that ask a chatbot's model** and hold the line until the answer is written. 20 seconds of waiting at 1 GB cost $0.00033, a hundred times the price of one of our tickets. For those, the next topic has a better meter.

<a id="pl-14"></a>
## `PL-14` Many Requests per Sandbox
<!-- Platforms | Taxis and buses | When strangers may share a sandbox, and what that changes -->
Some guests don't mind sharing. A bus takes twenty, and it's no slower for it, as long as they mostly sit. Programs that mostly wait are such guests.

![On the left three sandboxes with one order each, with three times the init, three connections and three times the memory. On the right one sandbox with three orders at once, one init and one pool of connections](./figures/shared.svg)
*Figure 14: One event per sandbox is the rule of the classic function. Newer kinds put many into one, like an ordinary web server.*

| Service | Requests per sandbox | What the meter counts |
|---|---|---|
| Lambda event functions, the default | 1 | time x memory, waiting too |
| Lambda Managed Instances (on machines in your account) | several, you set the maximum | the machines plus 15 %, and the calls [[16]](#r16) |
| Lambda Web Functions, since October 12, 2026: a small web server of yours instead of a handler | 1 to 128, by default at most 64 [[19]](#r19) | processor time that's really used, memory all the time [[16]](#r16) |
| Cloud Run and its functions | up to 1,000, by default 80, or 80 per vCPU if created by command line [[21]](#r21) | time in which at least one request runs |
| Azure Flex Consumption | several, you can set it [[25]](#r25) | time x memory |

What would `ticket-pdf` cost as a Web Function? This is only a comparison of prices. Web Functions take web requests and no messages from a queue, and at the start they run only programs in JavaScript (Node.js), on Arm processors (another kind than x86), with 2 vCPU and 2 GB for each sandbox [[40]](#r40). If the drawing took the same processor time there: processor $88 + calls $15 + memory of one sandbox, $2 if it uses 212 MB and $19 if it uses all 2 GB. That's **$105 to $122 a month** instead of $160 (costs.py). The peak needs more sandboxes, and each costs memory while it exists.

- **What you gain**: fewer cold starts, fewer database connections, and waiting is nearly free.
- **What you lose**: your code must be safe when two requests touch the same variable. One request that eats all memory takes its neighbors with it. And 1,200 drawings a second need the same processor time as before, because drawing isn't waiting.
- **So the rule is**: work that computes, or comes from a queue: one per sandbox. A website or a program that waits for others: many.

Sources: [[16]](#r16)[[18]](#r18)[[19]](#r19)[[20]](#r20)[[21]](#r21)[[25]](#r25)[[38]](#r38)[[40]](#r40)

<a id="pl-15"></a>
## `PL-15` Provider Limits
<!-- Platforms |  | Which limit you meet first, and the usual way around it -->
A taxi doesn't move a piano. Each service has a largest event, a longest ride and a largest trunk.

| | AWS Lambda, event function | Google Cloud Run | Azure Flex Consumption |
|---|---|---|---|
| Longest call | 30 minutes, default 3 seconds [[5]](#r5) | 60 minutes, default 5 [[22]](#r22). For functions that an event starts, 9 minutes if they were made with the older Cloud Functions interface (v2) [[44]](#r44) | no fixed end, default 30 minutes, but 230 seconds for a web request [[24]](#r24) |
| At the same time | 1,000 sandboxes per account and region, can be raised [[3]](#r3) | 100 sandboxes for each version of a service, can be changed [[43]](#r43) | 1,000 per app [[25]](#r25) |
| Memory | 128 MB to 10,240 MB [[5]](#r5) | up to 32 GiB [[23]](#r23) | 512, 2,048 or 4,096 MB [[24]](#r24) |
| Largest event | 6 MB if the caller waits, 1 MB if not [[5]](#r5) | 32 MiB for a request over HTTP/1, no limit over HTTP/2 [[23]](#r23) | 210 MB for a web request [[24]](#r24) |
| Largest package | 250 MB unpacked, or a container image (one file with your program and the system it needs) of 10 GB [[5]](#r5) | a container image | code, container images in preview |

- **The event is what you meet first.** Order 7731 is small, but a photo isn't. Put the photo into the storage and only its name into the event.
- **Then time.** A video that takes 2 hours doesn't fit into 30 minutes. Cut it into pieces, or use a machine.
- **A web visitor's patience ends long before the function's.** Something between them, such as the web server at the entrance, has a shorter limit of its own.

That's how it's used. But what does a sandbox do between two orders, who finds it in a few milliseconds, and how can one order still become two tickets?

# Level 3: Under the hood
Two orders on a clock, the real conversation inside a sandbox, and four days on which it went wrong.

<a id="ip-16"></a>
## `IP-16` Invoke Path in Slow Motion
<!-- Inside a Call | Noor and Leila in milliseconds | What happens between the call and the PDF, step by step, cold and warm -->
Noor waited while the seat was fetched, Leila got in at once. Here are both again, as orders 7731 and 7732, 900 ms apart.

![Slow motion in twelve steps. Order 7731 arrives at 0 ms, finds no idle sandbox, waits for microVM, code, Python and init code until 364 ms, and has its answer at 546 ms. Order 7732 arrives at 900 ms, finds sandbox 4 on the idle list, and has its answer at 1,086 ms](./figures/two-orders.svg)
*Figure 15: The bill runs from the start of Python to the end of the drawing. The buyer waits longer than that, and only the first one. Times computed by timeline.py.*

```text
$ python3 timeline.py
    0 to    2 ms  7731  checks the call
    2 to    3 ms  7731  no idle sandbox, asks for a new one
    3 to   13 ms  7731  takes a booted microVM from the shelf
   13 to   73 ms  7731  loads the code
   73 to  163 ms  7731  starts Python                            meter runs
  163 to  363 ms  7731  runs your init code                      meter runs
  363 to  364 ms  7731  hands over the event
  364 to  544 ms  7731  draws and stores the PDF                 meter runs
  544 to  546 ms  7731  carries the answer back
order 7731: 546 ms for the buyer, 470 ms on the bill
  900 to  902 ms  7732  checks the call
  902 to  903 ms  7732  finds an idle sandbox
  903 to  904 ms  7732  thaws it, hands over the event
  904 to 1084 ms  7732  draws and stores the PDF                 meter runs
 1084 to 1086 ms  7732  carries the answer back
order 7732: 186 ms for the buyer, 180 ms on the bill
```

The steps are **set** values. What AWS has published about the parts [[26]](#r26):

- **The assignment service answers in under 10 ms for 99.9 % of requests**, at millions of requests a second. In the paper it's called Worker Manager. It holds the list of which sandbox is idle and sends the next call to one that already has the function.
- **A microVM is a tiny virtual machine for one sandbox.** Firecracker, the program that runs them, starts one in under 125 ms and needs less than 5 MB of memory of its own for each. A machine can create 150 a second.
- **Even 125 ms are too long to wait for.** So each worker keeps some that are already booted, the shelf in the animation. At 125 ms per start, one on the shelf is enough for every 8 that are needed per second: 8 x 0.125 = 1.
- **The code comes in pieces.** A container image may have 10 GB, and yet starts can take as little as 50 ms, because only the blocks that are read are loaded, most of them from caches [[27]](#r27).

If the call comes from a queue, a poller stands in front of the first step and plays the part of the checkout. The rest is the same.

Sources: [[26]](#r26)[[27]](#r27)

<a id="ip-17"></a>
## `IP-17` Lambda Runtime API
<!-- Inside a Call |  | The three HTTP requests that turn a loop into a serverless function -->
Nobody calls your handler from outside. Viktor asks Petra "who's next?", and the sandbox does the same: a small program next to your code, the **runtime**, asks an HTTP server on its own machine for work. The names below are from the documentation [[1]](#r1), the values are those of our example.

```http
GET /2018-06-01/runtime/invocation/next HTTP/1.1
Host: 127.0.0.1:9001

HTTP/1.1 200 OK
Lambda-Runtime-Aws-Request-Id: 8476a536-e9f4-11e8-9739-2dfe598c3fcd
Lambda-Runtime-Invocation-Id: 5f0c2b7e-77d1-4a59-9d0e-2f6f3f1f7731
Lambda-Runtime-Deadline-Ms: 1798016430364
Lambda-Runtime-Invoked-Function-Arn: arn:aws:lambda:us-east-1:111122223333:function:ticket-pdf
Content-Type: application/json

{"order": 7731, "seat": "B12"}
```

```http
POST /2018-06-01/runtime/invocation/8476a536-e9f4-11e8-9739-2dfe598c3fcd/response HTTP/1.1
Host: 127.0.0.1:9001
Lambda-Runtime-Invocation-Id: 5f0c2b7e-77d1-4a59-9d0e-2f6f3f1f7731

{"pdf": "ticket-7731.pdf"}
```

| Part | What it means |
|---|---|
| `GET .../next` | "who's next?" The answer comes when there's an event, and the sandbox may be frozen until then. The documentation says not to set a time limit on it |
| `Aws-Request-Id` | the number of the request. A repeat by the service has the same one |
| `Invocation-Id` | the number of this one attempt. An answer with an old number is refused with status 400 |
| `Deadline-Ms` | the moment at which the call is ended, in milliseconds since January 1, 1970. Here it's 30 seconds after the start |
| `POST .../response` | "done". `.../error` is its counterpart for a failure |

So a runtime is a loop: get, call the handler, post, and again. You can write one in any language, and [Build Your Own](#by-32) does it in 26 lines.

- **The open question is the pause.** Between two orders the sandbox hangs in `GET .../next`. That's where it gets frozen.
- **`Deadline-Ms` is useful in your own code.** Before a slow step, compare it with the clock. If only 200 ms are left, don't begin a store that takes 300. In Python it's `context.get_remaining_time_in_millis()`.
- **The meter's receipt** is one line in the log. For order 7731:

```text
REPORT RequestId: 8476a536-e9f4-11e8-9739-2dfe598c3fcd Duration: 180.00 ms Billed Duration: 470 ms Memory Size: 1024 MB Max Memory Used: 212 MB Init Duration: 290.00 ms
```

`Init Duration` is only there after a cold start, so counting these lines tells you how many of your calls were cold. The form of the line is from [[17]](#r17), and 212 MB is a set value.

<a id="ip-18"></a>
## `IP-18` Freeze & Thaw
<!-- Inside a Call |  | What happens to timers, connections and clocks in the pause -->
Between two guests Viktor doesn't wait, he's switched off. When the runtime asks for the next event and nothing else is running, the service freezes the whole sandbox [[2]](#r2). Its memory stays as it is. No instruction runs.

![A time line of 720 ms. The sandbox works on order 7731, is frozen for 358 ms, and works on order 7732. A timer in it that should tick every 10 ms ticks 18 times in each order and not once in between](./figures/freeze.svg)
*Figure 16: For the program, the pause didn't happen. For everybody it's connected to, it did.*

- **A task in the background stops in the middle.** You start sending a statistic, return the result, and the sandbox freezes before it's sent. It goes on with the next event, maybe an hour later, or never. So wait for everything before you return.
- **Connections die without a sound.** The database closes one that was silent for too long. The sandbox was frozen and didn't notice, so the first query after the pause fails. Catch that error and connect again.
- **Timers and "every 60 seconds" don't work.** Statistics that are sent once a minute need another way, such as a line in the log.
- **Secrets grow old.** A password that was read in the init code may be hours old. Keep the time with it, and compare it with the clock at each call.
- **After a crash or a time limit the sandbox is reset**, and init runs again. But files in `/tmp` stay [[2]](#r2). A half-written file from the last order can be found by the next.

<a id="ip-19"></a>
## `IP-19` Worker Oversubscription
<!-- Inside a Call |  | Why a provider can let you pay nothing for a frozen sandbox -->
The stand can promise a taxi to many hotels, as long as they don't all call at once. A worker lives from the same bet.

![A flat metal tray without its lid. Four processors sit under black heat sinks, two on the left and two on the right, and long rows of memory modules stand beside them](./figures/server.jpg)
*Figure 17: Two computers side by side on one tray, each with two processors under black heat sinks and rows of memory beside them. AWS doesn't show its workers. The test machine in its paper had two processors too, with 48 cores and 384 GB of memory. Photo: Dmitry Nosachev, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Supermicro_SBI-7228R-T2X_blade_server.jpg). Scaled down.*

Look at the long rows of memory. A frozen sandbox uses no processor, but its memory stays occupied. Memory is about 40 % of the price of such a server, so to the provider an idle sandbox costs about 40 % of a busy one [[26]](#r26). It earns nothing in that time. That's why it's cleared after a while.

The processor can be sold several times. Say that each sandbox is busy 5 % of the time. With 20 sandboxes one is busy on average. But by chance it's sometimes six, and then six places are needed. With 2,000 it's 100 on average and hardly ever more than 138:

```text
$ python3 concurrency.py strangers
sandboxes  busy on average  room for 99.99 % of moments  factor  sold per place
       20                1                            6    6.00             3.3
      100                5                           15    3.00             6.7
      500               25                           45    1.80            11.1
    2,000              100                          138    1.38            14.5
    8,000              400                          474    1.19            16.9
```

![The number of sandboxes that can be sold per place rises from 3 with 20 sandboxes to 6.7 with 100, 14.5 with 2,000 and 17 with 8,000. The limit is 20](./figures/strangers.svg)
*Figure 18: The more strangers share a machine, the smaller the reserve. Computed by concurrency.py, for sandboxes that are busy 5 % of the time independently of each other.*

- **"Independently" carries the whole sum.** 2,000 sandboxes of one customer wake up together when a sale starts. So the placement service spreads each function over many workers and mixes customers.
- **AWS has tested memory and processor sold more than 20 times, and runs up to 10 times in production** (as of 2020) [[26]](#r26). The graph shows why something between those numbers is reasonable.
- **It's also why strangers' code must be locked in so well.** Your neighbor on the same machine is another company. A container shares the kernel with its neighbors, a microVM has its own. [MicroVMs](../../../operating-systems-virtualization/machine-virtualization/microvms/README.md) explains the wall.

<a id="bu-20"></a>
## `BU-20` Cold Burst
<!-- Sudden Load | The first second of a sale | Why the first moment needs three times as many sandboxes as the next -->
The concert ends, and no taxi has a child seat. Each of the first parties takes a taxi away for the ride **and** for fetching the seat. So in the first minutes more taxis are gone than later.

For a sale that starts with 1,200 orders a second and no warm sandbox: a cold call holds a sandbox for 360 + 180 = 540 ms. Until the first one is free again, 1,200 x 0.540 = **648** sandboxes are built. After that they're all warm, and 216 are enough. The other 432 were needed once.

A real measurement in small. The function service of [Build Your Own](#by-32) gets 40 calls a second and has no warm sandbox. Expected: 40 x 0.55 = 22 built, then 40 x 0.185 = 7.4 busy. On an Apple M1 Max:

```text
$ python3 cold_burst.py
second  built  busy
  0.07      4     4
  0.17      8     8
  0.28     12    12
  0.38     16    16
  0.47     20    20
  0.57     23    23
  0.68     24    24
  0.78     24    22
  0.88     24    19
  0.97     24    15
  1.07     24    12
  1.18     24     8
  1.27     24     8
  1.38     24     8
  1.48     24     8
  1.57     24     8
  1.68     24     8
  1.77     24     8
  1.88     24     8
  1.98     24     8
cold 24, median 572 ms   warm 56, median 189 ms
by formula: 40 x 0.572 = 22.9 built, 40 x 0.189 = 7.6 busy later
```

![A staircase. The number of sandboxes that were built rises to 24 within 0.7 seconds and stays there. The number of busy ones rises with it, and falls to 8 between 0.7 and 1.2 seconds](./figures/burst.svg)
*Figure 19: The first 0.6 seconds decide how many sandboxes are built. Measured with cold_burst.py on an Apple M1 Max.*

- **24, where the formula says 22.9.** Calls come one by one, every 25 ms. The 24th comes after 575 ms, and no sandbox was free yet.
- **Compare the limit with 648, not with 216.** An account in which 500 sandboxes are free is large enough for the sale and still refuses calls in its first second.
- **648 is the upper end.** AWS can give a waiting call to a sandbox that becomes free while the new one is still being built. The toy doesn't do that.
- **Each cold sandbox also opens its connections in this moment.** [Database Connection Storms](#nb-25) shows what that does.

<a id="bu-21"></a>
## `BU-21` Concurrency Scaling Rate
<!-- Sudden Load |  | How fast new sandboxes may appear, and what the others get -->
Even with enough taxis in town, only so many can drive up at once. Each function gets at most 1,000 new sandboxes in 10 seconds. AWS tops this allowance up continuously, about 100 a second, and doesn't save up what wasn't used [[4]](#r4).

Take the slow storage once more: 2 seconds a call, so 2,400 sandboxes. Marola had its account limit raised to 5,000 and thinks it's safe.

```text
$ python3 concurrency.py ramp
second  allowed  needed  (duration 2 s, account limit raised to 5,000)
     0    1,000   2,400
     5    1,500   2,400
    10    2,000   2,400
    14    2,400   2,400
```

By hand: 1,000 at once, and the missing 1,400 at 100 a second take 14 seconds. Until then a part of the calls gets the status 429, although the account is less than half full.

- **Each function has its own allowance.** One function's rush doesn't slow down another's, as long as the account limit isn't reached.
- **A queue grows more slowly.** AWS starts with 5 calls at once and adds up to 300 a minute, up to 1,250 [[11]](#r11). Our 216 are reached after (216 - 5) / 300 = 0.7 minutes, or 42 seconds. For a queue that's fine: the messages wait, and nobody is refused.
- **A caller that gets 429 must slow down**, with growing and random pauses. If all of them repeat at once, the repeats are the next rush. That's the subject of [Retry Storms](../../../reliability-performance/failure-modes/retry-storms/README.md).

<a id="qe-22"></a>
## `QE-22` Queue Batches & Partial Failures
<!-- Queues & Loops | Event by event | How five orders travel together, and how one bad one doesn't drag the others along -->
Petra can hand a driver five order slips at once. If the third address doesn't exist, the four other guests should still get home, and only the third slip goes back on the hook.

A queue's messages arrive in batches. This is the event with two of the five, shortened by some fields [[10]](#r10):

```json
{"Records": [
  {"messageId": "059f36b4-87a3-44ab-83d2-661975830a7d",
   "receiptHandle": "AQEBwJnKyrHigUMZj6rYigCgxlaS3SLy0a...",
   "body": "{\"order\": 7731, \"seat\": \"B12\"}",
   "attributes": {"ApproximateReceiveCount": "1", "SentTimestamp": "1798016400000"},
   "eventSource": "aws:sqs",
   "eventSourceARN": "arn:aws:sqs:us-east-1:111122223333:paid-orders"},
  {"messageId": "2e1424d4-f796-459a-8184-9c92662be6da",
   "receiptHandle": "AQEBzWwaftRI0KuVm4tP+/7q1rGgNqicHq...",
   "body": "{\"order\": 7733, \"seat\": null}",
   "attributes": {"ApproximateReceiveCount": "3", "SentTimestamp": "1798016040000"},
   "eventSource": "aws:sqs",
   "eventSourceARN": "arn:aws:sqs:us-east-1:111122223333:paid-orders"}
]}
```

Order 7733 has no seat, and `ApproximateReceiveCount` says that it's here for the third time. The function draws the others and answers with the number of the failed message:

```json
{"batchItemFailures": [{"itemIdentifier": "2e1424d4-f796-459a-8184-9c92662be6da"}]}
```

![Five orders go to the function as a batch. 7733 fails. The other four are deleted from the queue, and only 7733 becomes visible again](./figures/batch.svg)
*Figure 20: With this answer one message is repeated. Without it, all five are.*

- **It has to be switched on**, with `ReportBatchItemFailures` in the settings of the connection between queue and function. If it's off, the service ignores the list. The call looks like a success, and the failed message is deleted with the others.
- **An exception fails the whole batch** [[9]](#r9). Four good tickets are drawn again, up to five times in all. So catch the error for each record.
- **An empty list means that everything went well.** A function that forgets to fill it loses messages, quietly.
- **Pauses only come with exceptions.** For messages in the list the service doesn't slow down [[9]](#r9). If a whole service behind you is down, throw. If one order is bad, use the list.

Sources: [[9]](#r9)[[10]](#r10)

<a id="qe-23"></a>
## `QE-23` Poison Records in Streams
<!-- Queues & Loops |  | How one bad record stops everything behind it -->
On a hook, a bad slip can be put aside. In a tunnel with one lane, a broken car stops everybody behind it. A **stream** (Kinesis, for example) is such a tunnel: its records keep their order, in lanes called **shards**.

![Six records stand in a shard in strict order. Record 102 makes the function fail again and again. 103, 104 and 105 wait behind it](./figures/poison.svg)
*Figure 21: 103 to 105 are fine and wait all the same, because the order has to be kept.*

If the function fails, the service repeats the batch from the bad record on. By default it does so until the record is too old for the stream. AWS writes that this can block a shard for up to a week [[13]](#r13). If 100 records a second arrive in it (**set**), 100 x 86,400 = 8.6 million wait after one day.

- **Set a number of tries and a largest age.** Both have no useful limit by default.
- **Let the service split the batch** (`BisectBatchOnFunctionError`). It halves a failed batch again and again, so the bad record is found: 100 records take about log2(100) = 7 halvings.
- **Name a place for what's given up.** It gets the position of the record in the stream, not the record. You have to fetch it before it expires.
- **Watch the age of the oldest record** (`IteratorAge`). It's the only number that shows this failure early, because the error count stays small: one call after another, always the same.

Sources: [[13]](#r13)[[14]](#r14)

<a id="qe-24"></a>
## `QE-24` Recursive Invocation
<!-- Queues & Loops |  | How a function that calls itself fills an account within seconds -->
The hotel's machine orders a taxi whenever a taxi arrives. Nobody planned that. A function shrinks each photo that lands in a folder, and stores the small one in the same folder. The small photo has landed in the folder, so the function starts.

This loop is so common that AWS watches for it, and stops a chain after about 16 calls. It sees loops through SQS, SNS, S3, EventBridge and direct calls. It **doesn't** see one that runs through DynamoDB or another database [[15]](#r15): a function that's started by each new row of a table, and writes new rows into the same table.

If one call writes one row, that's a slow leak. If it writes two, it's an explosion:

![Two lines. Without a limit the calls double with each generation and reach 4,096 in twelve generations. With the limit they stay at 1,000 from the tenth on](./figures/loop.svg)
*Figure 22: A loop through a database table. The account limit is the only thing that stops it, and it stops all other functions as well. Computed with the values of concurrency.py.*

```text
$ python3 concurrency.py recursion
generation 9: 512 calls, the next one passes the limit of 1,000
  that's after 1.62 s if every sandbox is warm, after 4.86 s if every one is cold
at the limit: 5,556 calls/s, $64.00 an hour, $1,536 a day
```

The real time lies between the two, because half of each generation finds the sandboxes of the one before it. $64 an hour isn't what ruins anybody. **What the calls do is.** Each one reads and writes somewhere, and that has its own price. [Milkie Way](#rc-30) shows it.

- **Write to another place than the one that starts you.** That rule alone ends most loops.
- **Let a number travel along.** Each call gets the depth of its parent plus one, and stops at a limit. That's the cure in [Break It](#by-33).
- **The emergency brake is reserved concurrency 0.** Know where it is before you need it.

<a id="nb-25"></a>
## `NB-25` Database Connection Storms
<!-- Neighbors | What stands behind the function | Why 216 sandboxes need 216 connections and use 24 -->
Each driver keeps his own phone line to the garage open, all evening, and uses it for a minute per ride. The garage has 100 lines.

Each sandbox opens its own connection to the database, because it can't share anything with others. 216 sandboxes hold 216. PostgreSQL accepts 100 unless somebody has changed it [[30]](#r30). In the cold burst it's 648, all opened within half a second, and with slow storage up to the account limit of 1,000.

How many really work? An order is read in 20 ms, so by the same formula 1,200 x 0.020 = **24**. The other 192 wait for the PDF to be drawn.

![Without a proxy 216 sandboxes hold 216 connections to the database, and 24 of them work. With a proxy the 216 end at the proxy, which keeps 30 to the database](./figures/connections.svg)
*Figure 23: The proxy lends one of its connections for 20 ms and takes it back. 30 leaves some room above the average of 24.*

- **A proxy in the middle is the usual answer**, such as RDS Proxy or PgBouncer. If all its connections are lent out, a sandbox waits instead of breaking the database [[29]](#r29). [Connection Pooling](../../../data-storage/query-performance/connection-pooling/README.md) computes the size.
- **A session's own settings spoil it.** If your code changes a setting of the session, the proxy can't lend the connection to somebody else for the moment.
- **A larger pool inside the sandbox doesn't help.** It handles one order at a time, so it needs exactly one connection. Pools of 10, the default of many libraries, can turn 216 into 2,160.
- **Reserved concurrency is the other answer.** If the database can take 300, reserve 300, set the queue's `MaximumConcurrency` to 300 as well, and the rest waits in the queue.

<a id="nb-26"></a>
## `NB-26` VPC-Attached Functions
<!-- Neighbors |  | How one shared network door replaced one per sandbox -->
If the database stands in a [private network](../../cloud-networking/virtual-private-cloud/README.md), the function needs a door into it. Until 2019 each sandbox had its own network card there. Creating one took time in the cold start, and each took an address: at 1,000 sandboxes, a network with 251 free ones was full.

Since September 2019 there's one door for many. It's created when the function is created or changed, and the sandboxes send their traffic through it. Functions with the same subnet and the same security groups share it, and a handful is usually enough [[28]](#r28).

![Before 2019 each of three sandboxes has a door and an address of its own. Since then the three share one door with one address](./figures/door.svg)
*Figure 24: The number of doors no longer grows with the number of sandboxes.*

- **A function in your network has no way to the internet by itself.** It has only a private address. Calls to another company need a NAT gateway, which has [its own price](../../finops/data-transfer-costs/README.md).
- **Don't attach it if it doesn't need the network.** A function that only uses storage and queues reaches them without it.
- **The door can fill up.** A connection that nobody closes stays in its table for a while, so opening a new one per call costs more here than elsewhere.

<a id="nb-27"></a>
## `NB-27` Durable Functions & Workflow Engines
<!-- Neighbors |  | Who remembers where a job of five steps was, when no sandbox does -->
A wedding needs six rides in the right order, and one of them waits two hours for the bride. No driver should stand there with the meter running. Somebody with a plan sends each taxi when it's time.

An order at Marola has steps too: charge, draw, send, and after the concert ask for a review. If one function calls the next and waits, it pays twice, and if it dies, nobody knows which step was done. Two kinds of tools keep that knowledge:

| | Workflow engine (AWS Step Functions) | Durable functions (Lambda) |
|---|---|---|
| Where the plan stands | in a document with states | in your ordinary code |
| How it remembers | the engine writes down each state | a checkpoint after each step; on a restart the code runs again from the top and skips what's done |
| Waiting | free | free, up to a year in all [[31]](#r31) |
| Price | $0.000025 per change of state [[37]](#r37) | per operation, plus the data that's kept [[16]](#r16) |
| Take it when | several services and teams have to see the plan | one program has a long job |

- **Code that runs again from the top must do the same again.** A random number or the time of day between two steps comes out differently the second time. Put it into a step, so that its result is written down.
- **Count the steps before you choose.** At $0.000025, 50 million orders with 4 changes cost 50,000,000 x 4 x $0.000025 = $5,000 a month, thirty times the price of drawing. [Prime Video](#rc-31) met that bill.

[Durable Execution](../../../apis-backend/correctness-patterns/durable-execution/README.md) owns the mechanism.

<a id="rc-28"></a>
## `RC-28` AWS Lambda, June 13, 2023
<!-- Real Cases | When it didn't hold | How a number that had never been reached before stopped new sandboxes -->
**What people saw.** At 11:49 in the morning (Pacific time), functions in Northern Virginia began to fail or answer late. So did services that are built on them: signing in to AWS, the management console, the telephone service Amazon Connect. From 13:30 on new calls recovered, at 13:45 direct calls worked normally again, everything at 15:37 [[32]](#r32).

![A time line. From 10:01 frontends are added. At 11:49 a threshold is passed and calls fail. Until 12:26 the engineers search for the cause, then the frontends are scaled down. At 13:30 the first calls work again, at 13:45 all direct calls, and the backlog is done at 15:37](./figures/june.svg)
*Figure 25: The morning was normal. What wasn't normal was the size that one part had grown to. Times from AWS's report.*

**What happened inside.** Lambda in a region is divided into **cells**, complete copies of the service that shouldn't affect each other. In each, a fleet of frontends takes the calls, and another part manages the sandboxes. At 10:01 the frontend fleet began to grow with the day's traffic. At 11:49 it passed a size that no cell had ever had. That woke an old mistake in the software: sandboxes were given out for calls, and the frontends never fully used them. To the rest of the system they looked taken. So no new ones could be had, and calls in this cell failed.

**The cause** was the old mistake, and a size that no cell had reached before woke it. The traffic was, in the words of the report, "within the normal daily traffic patterns".

**What was changed.** That day the engineers saw that the traffic had gone down, made the fleet smaller, below the threshold, and stopped its automatic growth. The mistake was then repaired in all regions. And AWS announced a larger piece of work for later that year: no cell should grow beyond a size that has been tested well.

- **The cells worked and failed at once.** Other cells weren't affected. But the size of a cell had no upper end, so one of them could walk into unknown land. [Cell-Based Architecture](../../../system-design/distributed-styles/cell-based-architecture/README.md) needs both, a wall and a largest size.
- **Background events were late.** For 1 hour and 52 minutes after the direct calls had recovered, the service worked off what had piled up. It kept to the rules for repeats that each customer had set, so a customer with a short largest age could lose events (that's our reading, the report gives no number). A function that got them late had to stand old events.

At the taxi stand: Petra's stand had grown to more drivers than ever before, and from then on she wrote taxis down as "on the road" that nobody had got into.

<a id="rc-29"></a>
## `RC-29` AWS Lambda, October 20, 2025
<!-- Real Cases |  | Who was served first when there weren't enough sandboxes -->
**What people saw.** From 23:51 on October 19 to 14:15 on October 20 (Pacific time), Lambda in Northern Virginia had errors and delays [[33]](#r33). It was a part of the large outage that began with an empty address record of the database DynamoDB. [That story](../../../reliability-performance/outage-case-studies/aws-dynamodb-outage/README.md) has its own page. Here is what it did to the three ways of calling.

| Pacific time | What happened to functions |
|---|---|
| 23:51 | functions can't be created or changed, queues and streams are delayed, some calls fail |
| 02:24 | nearly everything works again, except queues: the part that polls SQS has failed and doesn't come back by itself |
| 04:40 | AWS has restored the pollers |
| 06:00 | the messages that had piled up are worked off |
| 07:04 | failed health checks of load balancers end machines, and parts of Lambda are too small. New machines can't be started |
| from then on | AWS holds back queues, streams and asynchronous calls **on purpose**, so that synchronous ones get through |
| 11:27 | there's enough capacity again, and errors subside |
| 14:15 | the backlog is worked off |

**The cause** for functions was twofold: a poller that couldn't recover alone, and a service that couldn't get new machines while its old ones were being ended.

**What it teaches** is the order of rank. When sandboxes are scarce, the caller who waits comes first, and the queue comes last. That's sensible, because a queue can wait. But it means that the second and third way of calling can stand still for hours while the first one works. For tickets that's fine. For a fraud check that hangs on a queue it isn't.

At the taxi stand: Petra serves the people who stand in front of her and leaves the slips on the hook until enough taxis are back.

<a id="rc-30"></a>
## `RC-30` Milkie Way, March 2020
<!-- Real Cases |  | How a test with a budget of $7 cost $72,000 in a day -->
**What people saw.** Milkie Way, a very small company, tried out a program that reads web pages. It set a budget of $7 and watched for some minutes. Everything looked right. The next day a bill came that had risen to $5,000, then $15,000, then $25,000. After two hours it stood just below $72,000 [[34]](#r34).

**What happened inside.** On Google's older function service a call was ended after 9 minutes, too soon for reading many pages in a row. So the programmers moved to Cloud Run and had each call read one page and then call the service again for every link on it. Nothing in it said when to stop. If page A links to page B and B links back to A, it never ends, and each round has more calls than the one before [[35]](#r35).

| What | Value in the report | What it means |
|---|---|---|
| sandboxes at the same time | up to 1,000 | the default of Cloud Run then. Today it's 100 [[43]](#r43) |
| requests per sandbox | 80 | the default, too |
| reads from the database | 116 billion, at the peak about 1 billion a minute | at the peak rate all the time that's 116 minutes |
| price of the reads | $0.06 per 100,000 | 116,000,000,000 / 100,000 x $0.06 = **$69,600** |
| computing time | about 16,000 hours | 1,000 sandboxes for 16 hours |

So 97 % of the bill were reads. Everything else, the sandboxes too, was the other 3 %.

One statement of the report doesn't fit the others: it says that the reads happened "in less than an hour". At 1 billion a minute an hour makes 60 billion, so 116 billion need nearly two.

**The cause** was a missing end, together with defaults that were meant for a success. The author computed that a maximum of 2 sandboxes instead of 1,000 would have cost 500 times less: $144.

**What didn't help.** The budget of $7 sends a message, it stops nothing. And the author found that bills and budgets run at least a day late [[34]](#r34), so the message came when most of the money was gone. Google let go of the bill, once, after the company had sent a detailed report [[35]](#r35).

At the taxi stand: every taxi that arrived ordered two more, and the money wasn't lost on taxis, but at the shop where each of them bought something.

**What prevents it**: a depth that travels along, a list of pages already read, and a small maximum on the first day. See [Recursive Invocation](#qe-24).

<a id="rc-31"></a>
## `RC-31` Prime Video Monitoring, March 2023
<!-- Real Cases |  | Why one team left functions and saved 90 %, and what that doesn't prove -->
**What people saw.** In March 2023 a team at Amazon's own Prime Video wrote that it had moved a service from functions into one program on rented machines, and that its cost had fallen by more than 90 % [[36]](#r36). Six weeks later it was in the news as [Amazon dumping microservices](../../../system-design/distributed-styles/microservices/README.md#rc-32). It was one tool of one team.

**What happened inside.** The service watches live streams for errors: frozen pictures, blocks, sound that's out of step. The first version was built of Lambda and Step Functions. One part cut each stream into pictures and put them into storage. Other parts fetched them and looked for errors. An engine moved every stream from step to step. The team writes that it had never meant this version for a high load.

**The cause** that the report names is two counters, and neither of them is Lambda's:

- **Changes of state.** The engine made several for every second of every stream. At $0.000025 [[37]](#r37), one per second is $0.09 an hour for one stream, nearly half the price of our machine with 4 vCPU (**calc**). The limit of the account was reached at about 5 % of the planned load.
- **Pictures that travel.** Each was written to storage and read again, and each of those is paid.

![Before, a workflow engine sends each stream to a cutter and to detectors, and pictures are written to a storage and read from it. After, cutter and detectors are one program and pictures stay in memory](./figures/prime.svg)
*Figure 26: Every arrow on the left has a price of its own. On the right only the machine is paid.*

**What was changed.** All parts run in one program now, and a picture goes from one to the next in memory. When one machine became too small, the team started copies, each with some of the detectors.

**What the 90 % contains** is the whole move: no engine, no detour through the storage, and rented machines instead of functions. The report doesn't split it, and it gives no dollars. It counts the infrastructure of this one tool and not the work of rebuilding it. A discount for machines that are booked for a long time comes on top, the team expects.

**What it teaches**, in our reading, is a rule that you know from the hotel: a steady load that never sleeps belongs on a bus. A live stream sends pictures every second, for hours. It isn't an event, and a function is made for events. It proves nothing about Marola's tickets.

At the taxi stand: the hotel had each suitcase driven by its own taxi, with a dispatcher who was paid per trip.

# Build your own
You build the service, not a function: something that starts sandboxes, hands them events, freezes them and says no. A sandbox is an ordinary process here, so nothing is locked in. Everything else is real: the question "who's next?", the cold start, the freeze and the second PDF. You need Python 3.9 or later on macOS or Linux (Windows has no signal for freezing). Put all files into one folder, because each step imports the one before it.

Three words for the code. A **process** is a running program with a memory of its own. A **thread** is one of several things that a program does at the same time. A **signal** is a short message from the operating system to a process, such as "stop here".

<a id="by-32"></a>
## `BY-32` Function Service in Five Steps
<!-- Build Your Own | Python, no packages | A pool, a freeze, a limit, a second PDF, and the key against it -->
**The sandbox** comes first. It's one file, `sandbox.py`, that the service starts as often as it needs. It gets an address, prepares itself, and then asks for work forever.

```python
"""One taxi. Started by the service with an address, for example http://127.0.0.1:5000/3"""
import json, sys, threading, time, urllib.request

URL = sys.argv[1]
ticks = 0

def timer():                                        # a thread of ours that should tick every 10 ms
    global ticks
    while True:
        time.sleep(0.010)
        ticks += 1

time.sleep(0.300)                                   # init, once per sandbox: fetch the child seat
threading.Thread(target=timer, daemon=True).start()
rides = 0

def handler(event):                                 # your function, once per request
    time.sleep(event.get("ms", 180) / 1000)         # draw the PDF
    return {"pdf": f"ticket-{event['order']}.pdf"}

while True:                                         # the loop that makes it a function
    with urllib.request.urlopen(URL + "/next") as answer:       # waits here until there's work
        request_id, event = answer.headers["Request-Id"], json.load(answer)
    rides += 1
    result = dict(handler(event), rides=rides, ticks=ticks)
    urllib.request.urlopen(f"{URL}/{request_id}/response", json.dumps(result).encode()).close()
```

**Step 1: hand out work.** `step1.py` is a small web server with the two addresses that a sandbox knows, `/next` and `/response`. `take` is Petra: an idle sandbox if there's one, otherwise a new process.

```python
import http.server, itertools, json, pathlib, queue, subprocess, sys, threading, time

class Sandbox:
    def __init__(self):
        self.todo, self.done = queue.Queue(), queue.Queue()
    def start(self, port, number):
        url = f"http://127.0.0.1:{port}/{number}"
        self.process = subprocess.Popen([sys.executable, pathlib.Path(__file__).with_name("sandbox.py"), url])

class Service:
    def __init__(self):
        self.all, self.idle, self.lock, self.ids = [], [], threading.Lock(), itertools.count(1)
        service = self
        class Door(http.server.BaseHTTPRequestHandler):         # the two addresses a sandbox knows
            def do_GET(self):                                   # /3/next
                box = service.all[int(self.path.split("/")[1])]
                request_id, event = box.todo.get()              # blocks until a call arrives
                self.send_response(200)
                self.send_header("Request-Id", request_id)
                self.end_headers()
                self.wfile.write(json.dumps(event).encode())
            def do_POST(self):                                  # /3/req-1/response
                box = service.all[int(self.path.split("/")[1])]
                box.done.put(json.loads(self.rfile.read(int(self.headers["Content-Length"]))))
                self.send_response(202)
                self.end_headers()
            def log_message(self, *args): pass
        class Server(http.server.ThreadingHTTPServer):
            daemon_threads, request_queue_size = True, 128
            def handle_error(self, *args): pass                 # a sandbox that was ended hangs up
        self.server = Server(("127.0.0.1", 0), Door)
        self.port = self.server.server_port
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
    def take(self):                                             # Petra: a warm taxi, or a new one
        with self.lock:
            if self.idle:
                return self.idle.pop(), "warm"
            box, number = Sandbox(), len(self.all)
            self.all.append(box)
        box.start(self.port, number)                            # outside the lock: nobody waits for a build
        return box, "cold"
    def give_back(self, box):
        with self.lock:
            self.idle.append(box)
    def call(self, event):
        start = time.perf_counter()
        box, how = self.take()
        box.todo.put((f"req-{next(self.ids)}", event))
        result = box.done.get()
        self.give_back(box)
        return dict(result, how=how, ms=round((time.perf_counter() - start) * 1000))
    def stop(self):
        for box in self.all:
            box.process.kill()
            box.process.wait()

if __name__ == "__main__":
    service = Service()
    for order in (7731, 7732, 7733):
        r = service.call({"order": order})
        print(f"{r['pdf']}  {r['how']}  {r['ms']:4} ms  ride {r['rides']} of this sandbox")
    print("sandboxes built:", len(service.all))
    service.stop()
```

```text
$ python3 step1.py
ticket-7731.pdf  cold   712 ms  ride 1 of this sandbox
ticket-7732.pdf  warm   192 ms  ride 2 of this sandbox
ticket-7733.pdf  warm   189 ms  ride 3 of this sandbox
sandboxes built: 1
```

The first order waits for a new Python and 300 ms of init. The others find `sandbox 0` idle. `ride 3` proves that it's the same process: the variable `rides` has survived.

**Step 2: freeze and clear.** The signal `SIGSTOP` halts a process between two instructions, and `SIGCONT` lets it go on. That's freeze and thaw. After one second without work the sandbox is ended, like the seat that goes back to the garage. This is `step2.py`:

```python
import os, signal, time
import step1

class Service(step1.Service):
    KEEP = 1.0                                                  # seconds that an idle sandbox is kept
    def give_back(self, box):                                   # freeze it, and note the time
        os.kill(box.process.pid, signal.SIGSTOP)
        box.since = time.perf_counter()
        super().give_back(box)
    def take(self):
        with self.lock:                                         # the seat goes back to the garage
            old = [b for b in self.idle if time.perf_counter() - b.since > self.KEEP]
            self.idle = [b for b in self.idle if b not in old]
        for box in old:
            box.process.kill()
        box, how = super().take()
        if how == "warm":
            os.kill(box.process.pid, signal.SIGCONT)            # thaw
        return box, how

if __name__ == "__main__":
    service = Service()
    for order, pause in ((7731, 0), (7732, 0.5), (7733, 1.5)):
        time.sleep(pause)
        r = service.call({"order": order})
        print(f"after {pause} s  {r['how']}  {r['ms']:4} ms  own timer ticked {r['ticks']} times")
    service.stop()
```

```text
$ python3 step2.py
after 0 s  cold   701 ms  own timer ticked 14 times
after 0.5 s  warm   192 ms  own timer ticked 28 times
after 1.5 s  cold   698 ms  own timer ticked 14 times
```

- **Second line**: half a second has passed, which would be about 50 ticks. The timer has only about 15 more than before, those of the ride itself.
- **Third line**: 1.5 s was too long. The sandbox is gone, the order is cold again, and the timer begins at zero.

**Step 3: say no.** At most 20 sandboxes may be busy. Who comes then gets a 429. This is `step3.py`:

```python
import collections, threading, time
import step2

class Service(step2.Service):
    KEEP = 3.0                                                  # longer than two bursts take
    def __init__(self, limit):
        super().__init__()
        self.limit, self.busy, self.gate = limit, 0, threading.Lock()
    def call(self, event):
        with self.gate:
            if self.busy >= self.limit:
                return {"how": "429"}                           # every taxi is on the road
            self.busy += 1
        try:
            return super().call(event)
        finally:
            with self.gate:
                self.busy -= 1

def burst(service, n, ms=1000):                                 # n callers in the same moment, long rides
    answers = []
    def one(order):
        answers.append(service.call({"order": order, "ms": ms}))
    threads = [threading.Thread(target=one, args=(7731 + i,)) for i in range(n)]
    for t in threads: t.start()
    for t in threads: t.join()
    count = collections.Counter(a["how"] for a in answers)
    return f"cold {count['cold']:2}  warm {count['warm']:2}  refused {count['429']:2}  sandboxes {len(service.all)}"

if __name__ == "__main__":
    service = Service(limit=20)
    print("one call      ", burst(service, 1))
    print("burst of 50   ", burst(service, 50))
    print("50 once more  ", burst(service, 50))
    print("10 only       ", burst(service, 10))
    service.stop()
```

```text
$ python3 step3.py
one call       cold  1  warm  0  refused  0  sandboxes 1
burst of 50    cold 19  warm  1  refused 30  sandboxes 20
50 once more   cold  0  warm 20  refused 30  sandboxes 20
10 only        cold  0  warm 10  refused  0  sandboxes 20
```

- **The burst** gives 20 of 50 a sandbox. One is the warm one from the first call, 19 are built. A ride takes a whole second here, so that nobody is back before the last of the 50 has asked.
- **Once more**: all 20 are warm now, and 30 are refused all the same. Warm sandboxes make calls faster, they don't raise the limit.
- **The last line** uses 10 of 20. The service keeps the others for a while, in case more come.

**Step 4: an impatient caller.** The hotel's clerk hangs up after 0.15 s and calls again. Even a warm call takes longer than that, 0.18 s. This is `step4.py`:

```python
import threading, time
import step3

STORED = []                                                     # the bucket for the PDFs

def store(service, event):                                      # what the function does with its result
    r = service.call(event)
    STORED.append(r["pdf"])
    return r

def impatient(send, event, patience, tries=3):                  # a caller with a time limit
    for attempt in range(1, tries + 1):
        got = []
        t = threading.Thread(target=lambda: got.append(send(event)))
        t.start()
        t.join(patience)
        if got:
            return f"attempt {attempt} heard: {got[0].get('note', 'here is the PDF')}"
        print(f"  attempt {attempt}: nothing heard after {patience} s, calls again")
    return "gave up"

if __name__ == "__main__":
    service = step3.Service(limit=20)
    heard = impatient(lambda e: store(service, e), {"order": 7731}, patience=0.15)
    time.sleep(2)                                               # let the late one finish too
    print(heard)
    print("PDFs in the bucket:", STORED)
    service.stop()
```

```text
$ python3 step4.py
  attempt 1: nothing heard after 0.15 s, calls again
  attempt 2: nothing heard after 0.15 s, calls again
  attempt 3: nothing heard after 0.15 s, calls again
gave up
PDFs in the bucket: ['ticket-7731.pdf', 'ticket-7731.pdf', 'ticket-7731.pdf']
```

The caller heard nothing, and the function has run three times. A time limit that's shorter than the work makes every try fail for the caller and succeed for the function. `STORED` stands for whatever can't be overwritten: an email, a charge, a printed ticket. Both sides did what they were told.

**Step 5: a name for the order.** Before the work the function writes down a key that comes from the order. This is `step5.py`:

```python
import threading, time
import step3, step4

SEEN, LOCK = {}, threading.Lock()                               # a table with a unique key

def store_once(service, event):
    key = f"order-{event['order']}"                             # the same for every repeat
    with LOCK:
        first = key not in SEEN
        if first:
            SEEN[key] = "working"                               # one step: look and write
    if not first:
        return {"pdf": None, "note": "already " + SEEN[key]}
    try:
        r = step4.store(service, event)
    except Exception:
        del SEEN[key]                                           # failed: the next one may try
        raise
    SEEN[key] = "done"
    return r

if __name__ == "__main__":
    service = step3.Service(limit=20)
    heard = step4.impatient(lambda e: store_once(service, e), {"order": 7731}, patience=0.15)
    time.sleep(2)
    print(heard)
    print("asked once more:", store_once(service, {"order": 7731})["note"])
    print("PDFs in the bucket:", step4.STORED)
    service.stop()
```

```text
$ python3 step5.py
  attempt 1: nothing heard after 0.15 s, calls again
attempt 2 heard: already working
asked once more: already done
PDFs in the bucket: ['ticket-7731.pdf']
```

- **One PDF**, although the caller asked three times in all.
- **"Already working" isn't "done".** If the first run fails now, the caller has to ask again. That's why an honest service answers with "in progress, try later" and not with success.
- **The lock makes look and write one step.** In a real service the table is a database, and the unique key does this, because the sandboxes share no memory.

<a id="by-33"></a>
## `BY-33` Break It
<!-- Build Your Own |  | A function that calls itself, and the number that stops it -->
Now the mistake of Milkie Way. `loop.py` reads a "page" in 60 ms and calls itself for two links on it. The service has 20 sandboxes. After three seconds we pull the plug.

```python
import collections, sys, threading, time
import step3

DEEP = int(sys.argv[1]) if len(sys.argv) > 1 else None          # the cure: a number that travels along

service, started = step3.Service(limit=20), time.perf_counter()
born, refused, children = collections.Counter(), collections.Counter(), []

def page(generation):                                           # reads a page, calls itself for 2 links
    if service.call({"order": generation, "ms": 60})["how"] == "429":
        refused[generation] += 1
        return
    born[generation] += 1
    if DEEP is not None and generation >= DEEP:
        return
    if time.perf_counter() - started < 3:                       # we pull the plug after 3 s
        for link in range(2):
            t = threading.Thread(target=page, args=(generation + 1,))
            children.append(t)
            t.start()

page(0)
for t in children: t.join()                                     # the list grows while we wait
print("calls per generation:", [born[g] for g in range(6)])
print("first refusal in generation:", min(refused, default="none"))
print("ended by itself:", time.perf_counter() - started < 3)
service.stop()
```

```text
$ python3 loop.py
calls per generation: [1, 2, 4, 8, 12, 13]
first refusal in generation: 4
ended by itself: False
```

The calls double at first. After a few generations that breaks off, because calls are refused. From the fourth number on yours will differ from run to run: calls that got a warm sandbox run ahead and take the places of slower ones. That didn't stop the loop. It went on at the limit until we ended it.

With an argument, each call knows how deep it is and stops at that depth:

```text
$ python3 loop.py 3
calls per generation: [1, 2, 4, 8, 0, 0]
first refusal in generation: none
ended by itself: True
```

1 + 2 + 4 + 8 = 15 calls, no refusal, and an end without help.

**Measure it**: `cold_burst.py`, next to this page, is the measurement from [Cold Burst](#bu-20). Change `RATE` to 80 and compare the last line with the formula. You should see about 45 sandboxes built.

<a id="by-34"></a>
## `BY-34` Exercises
<!-- Build Your Own |  | Four questions, from a taxi stand to a bill -->
**1.** A party comes every 3 minutes and a ride takes 24 minutes. How many taxis are on the road? The stand has six. What share of the parties is sent away?

<details><summary>Answer</summary>

24 / 3 = 8 taxis are needed. With six, one comes back every 24 / 6 = 4 minutes, while a party comes every 3. So 3 of 4 parties get a taxi, and a quarter is sent away: 1 - (1/4) / (1/3) = 25 %.
</details>

**2.** A function makes small copies of photos: 512 MB, 400 ms, 3 million calls a month. What does it cost? What if each call also waits 600 ms for a slow service?

<details><summary>Answer</summary>

```python
GBS, CALL = 0.0000166667, 0.20 / 1e6
for seconds in (0.4, 1.0):
    gbs = 3e6 * seconds * 512 / 1024
    print(f"{seconds} s: {gbs:,.0f} GB-seconds, ${gbs * GBS + 3e6 * CALL:.2f}")
```

```text
0.4 s: 600,000 GB-seconds, $10.60
1.0 s: 1,500,000 GB-seconds, $25.60
```

The wait costs $15 a month, more than the work.
</details>

**3.** The key in step 5 stays on "working" forever if the process dies in the middle. Give it an end, so that a later try can take over.

<details><summary>Answer</summary>

Store the time with the state, and treat an old "working" as if there were nothing. This is `answer3.py`:

```python
import threading, time

SEEN, LOCK, PATIENCE = {}, threading.Lock(), 0.5                # seconds until "working" is given up

def claim(key):                                                 # may I do the work?
    with LOCK:                                                  # look and write are one step
        state, since = SEEN.get(key, (None, 0))
        if state == "done" or (state == "working" and time.monotonic() - since < PATIENCE):
            return False
        SEEN[key] = ("working", time.monotonic())
        return True

if __name__ == "__main__":
    print("first try: ", claim("order-7731"), "(and now it dies)")
    print("at once:   ", claim("order-7731"))
    time.sleep(0.6)
    print("later:     ", claim("order-7731"))
    SEEN["order-7731"] = ("done", 0)
    print("after done:", claim("order-7731"))
```

```text
$ python3 answer3.py
first try:  True (and now it dies)
at once:    False
later:      True
after done: False
```

The lock is there for the same reason as in step 5: look and write are one step. The first try takes the key and dies. The second comes too early and is sent away. The third comes after the time is up and may work. Once the state is "done", nobody may. The time must be longer than the function's own limit, otherwise two of them work at once.
</details>

**4.** A sale brings 3,000 orders a second. A warm call takes 180 ms, a cold one 540 ms, and the account has 1,500 sandboxes. Is that enough? What would you do before the sale?

<details><summary>Answer</summary>

Warm: 3,000 x 0.180 = 540, plenty. All cold: 3,000 x 0.540 = 1,620, more than the account has, and more than the 1,000 that one function can get at once. So the first second refuses orders. Two ways help. Prepare 540 sandboxes some minutes before the sale. For an hour that's 540 x 3,600 x $0.0000041667 = $8.10. Or put the orders into a queue: then nothing is refused, and the PDFs come a little later.
</details>

The tables of Levels 2 and 3 come from `concurrency.py`, `costs.py` and `timeline.py` next to this page. Change the values at the top to those of your own function.

# Reference
Corrections, sums, words and sources.

<a id="rf-35"></a>
## `RF-35` What People Get Wrong
<!-- Reference | Corrections, terms, sources | Nine sentences that sound right, and what's true instead -->
| What people say | What's true |
|---|---|
| "Serverless has no servers." | It has large ones, with many customers on each. You don't see them, and you don't repair them |
| "It scales without a limit." | An account has 1,000 sandboxes until you ask for more, and each function gets at most 1,000 new ones in 10 seconds |
| "More calls are what fills the limit." | Calls times duration. The same 1,200 a second need 216 or 2,400 sandboxes |
| "A cold start happens once, then it's over." | It happens for every new sandbox. A burst has hundreds at once |
| "The service calls my function exactly once." | Asynchronous events and queue messages can run twice even without an error, and a direct call runs twice if the caller repeats it. It can also run not at all: refused, or dropped after the last try |
| "What I start in the background finishes after I return." | The sandbox is frozen. It goes on with the next event, or never |
| "You only pay when your code computes." | The classic meter also counts waiting, and since August 2025 the init phase of every kind of function |
| "More memory is always cheaper", or "less is" | For pure computing the price stays the same up to one vCPU. For waiting it rises with the memory |
| "Prime Video proved that functions are expensive." | It showed that one per-step fee and one storage detour are expensive for a load that never pauses |

<a id="rf-36"></a>
## `RF-36` Formulas & Glossary
<!-- Reference |  | The sums of the page, and its terms with their place at the stand -->
| Formula | Example |
|---|---|
| sandboxes = calls per second x seconds per call | 1,200 x 0.180 = 216 |
| in a cold burst = calls per second x (cold start + call) | 1,200 x 0.540 = 648 |
| served at the limit = sandboxes / seconds per call | 1,000 / 2 = 500 a second |
| share refused = 1 - served / arriving | 1 - 500 / 1,200 = 58 % |
| price per call = seconds x GB x $0.0000166667 + $0.0000002 | $0.0000032 |
| break-even = price of the machine / price per call | $140.16 / $0.0000032 = 43.8 million |
| connections that work = calls per second x seconds in the database | 1,200 x 0.020 = 24 |

| Term | In plain words | At the stand |
|---|---|---|
| Assignment service, Worker Manager | knows which sandbox is idle | Petra |
| Batch | several events in one call | five order slips |
| Cell | a complete copy of the service for a part of the customers | another stand with its own Petra |
| Dead-letter queue | the place for messages that failed too often | the box for slips with a wrong address |
| Execution environment | AWS's word for a sandbox | a taxi |
| Idempotent | doing it twice has the effect of doing it once | the room number |
| MicroVM | a tiny virtual machine with its own kernel | the closed doors of the taxi |
| Provisioned concurrency | sandboxes that are prepared and paid for while they wait | taxis with the engine running |
| Reserved concurrency | a share that only this function gets, and its upper limit | "at most three for the hotel, and those always" |
| Runtime | the loop that fetches events and calls your handler | Viktor, who asks "who's next?" |
| Visibility timeout | how long a fetched message stays hidden | the slip in the driver's pocket |
| Worker | the machine on which sandboxes run | the town's garage |

<a id="rf-37"></a>
## `RF-37` Sources
<!-- Reference |  | Where every number comes from -->
The documentation of AWS, Google and Microsoft was read on December 23, 2026.

| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | AWS Lambda Developer Guide, "Using the Lambda runtime API" [link](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-api.html) | `read` |
| <a id="r2"></a>2 | AWS Lambda Developer Guide, "Understanding the Lambda execution environment lifecycle" [link](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtime-environment.html) | `read` |
| <a id="r3"></a>3 | AWS Lambda Developer Guide, "Understanding Lambda function scaling" [link](https://docs.aws.amazon.com/lambda/latest/dg/lambda-concurrency.html) | `read` |
| <a id="r4"></a>4 | AWS Lambda Developer Guide, "Lambda scaling behavior" [link](https://docs.aws.amazon.com/lambda/latest/dg/scaling-behavior.html) | `read` |
| <a id="r5"></a>5 | AWS Lambda Developer Guide, "Lambda quotas" [link](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html), and "Configure function timeout" [link](https://docs.aws.amazon.com/lambda/latest/dg/configuration-timeout.html) | `read` |
| <a id="r6"></a>6 | AWS Lambda Developer Guide, "Configure Lambda function memory" [link](https://docs.aws.amazon.com/lambda/latest/dg/configuration-memory.html) | `read` |
| <a id="r7"></a>7 | AWS Lambda Developer Guide, "How Lambda handles errors and retries with asynchronous invocation" [link](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-error-handling.html) | `read` |
| <a id="r8"></a>8 | AWS Lambda Developer Guide, "Understanding retry behavior in Lambda" [link](https://docs.aws.amazon.com/lambda/latest/dg/invocation-retries.html) | `read` |
| <a id="r9"></a>9 | AWS Lambda Developer Guide, "Handling errors for an SQS event source in Lambda" [link](https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-errorhandling.html) | `read` |
| <a id="r10"></a>10 | AWS Lambda Developer Guide, "Using Lambda with Amazon SQS" [link](https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html) | `read` |
| <a id="r11"></a>11 | AWS Lambda Developer Guide, "Configuring scaling behavior for SQS event source mappings" [link](https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-scaling.html) | `read` |
| <a id="r12"></a>12 | AWS Lambda Developer Guide, "Creating and configuring an Amazon SQS event source mapping" [link](https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-configure.html) | `read` |
| <a id="r13"></a>13 | AWS Lambda Developer Guide, "Retain discarded batch records for a Kinesis Data Streams event source" [link](https://docs.aws.amazon.com/lambda/latest/dg/kinesis-on-failure-destination.html) | `read` |
| <a id="r14"></a>14 | AWS Lambda Developer Guide, "Configuring partial batch response with Kinesis Data Streams and Lambda" [link](https://docs.aws.amazon.com/lambda/latest/dg/services-kinesis-batchfailurereporting.html) | `read` |
| <a id="r15"></a>15 | AWS Lambda Developer Guide, "Use Lambda recursive loop detection to prevent infinite loops" [link](https://docs.aws.amazon.com/lambda/latest/dg/invocation-recursion.html) | `read` |
| <a id="r16"></a>16 | AWS Lambda pricing, read on December 23, 2026 [link](https://aws.amazon.com/lambda/pricing/) | `read` |
| <a id="r17"></a>17 | AWS Compute Blog, "AWS Lambda standardizes billing for INIT Phase", 2025 [link](https://aws.amazon.com/blogs/compute/aws-lambda-standardizes-billing-for-init-phase/) | `read` |
| <a id="r18"></a>18 | AWS Lambda Developer Guide, "Scaling behavior for Lambda Web Functions" [link](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-scaling.html) | `read` |
| <a id="r19"></a>19 | AWS Lambda Developer Guide, Web Functions, "Core concepts" [link](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-how-it-works.html) | `read` |
| <a id="r20"></a>20 | AWS Lambda Developer Guide, "Lambda Managed Instances" [link](https://docs.aws.amazon.com/lambda/latest/dg/lambda-managed-instances.html) | `read` |
| <a id="r21"></a>21 | Google Cloud, "Maximum concurrent requests for services", Cloud Run [link](https://docs.cloud.google.com/run/docs/about-concurrency) | `read` |
| <a id="r22"></a>22 | Google Cloud, "Configure request timeout for services", Cloud Run [link](https://docs.cloud.google.com/run/docs/configuring/request-timeout) | `read` |
| <a id="r23"></a>23 | Google Cloud, "Cloud Run quotas and limits" [link](https://docs.cloud.google.com/run/quotas) | `read` |
| <a id="r24"></a>24 | Microsoft Learn, "Azure Functions scale and hosting" [link](https://learn.microsoft.com/en-us/azure/azure-functions/functions-scale) | `read` |
| <a id="r25"></a>25 | Microsoft Learn, "Azure Functions Flex Consumption plan hosting" [link](https://learn.microsoft.com/en-us/azure/azure-functions/flex-consumption-plan) | `read` |
| <a id="r26"></a>26 | Agache and others, "Firecracker: Lightweight Virtualization for Serverless Applications", NSDI 2020 [link](https://www.usenix.org/system/files/nsdi20-paper-agache.pdf) | `read` |
| <a id="r27"></a>27 | Brooker and others, "On-demand Container Loading in AWS Lambda", USENIX ATC 2023 [link](https://www.usenix.org/system/files/atc23-brooker.pdf) | `read` |
| <a id="r28"></a>28 | AWS Compute Blog, "Announcing improved VPC networking for AWS Lambda functions", September 2019 [link](https://aws.amazon.com/blogs/compute/announcing-improved-vpc-networking-for-aws-lambda-functions/) | `read` |
| <a id="r29"></a>29 | Amazon RDS User Guide, "Amazon RDS Proxy" [link](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/rds-proxy.html) | `read` |
| <a id="r30"></a>30 | PostgreSQL 17 documentation, "Connections and Authentication" [link](https://www.postgresql.org/docs/17/runtime-config-connection.html) | `read` |
| <a id="r31"></a>31 | AWS Lambda Developer Guide, "Lambda durable functions" [link](https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html) | `read` |
| <a id="r32"></a>32 | AWS, "Summary of the AWS Lambda Service Event in Northern Virginia (US-EAST-1) Region", June 13, 2023 [link](https://aws.amazon.com/message/061323/) | `read` |
| <a id="r33"></a>33 | AWS, "Summary of the Amazon DynamoDB Service Disruption in the Northern Virginia (US-EAST-1) Region", October 2025 [link](https://aws.amazon.com/message/101925/) | `read` |
| <a id="r34"></a>34 | Sudeep Chauhan, "We Burnt $72K testing Firebase + Cloud Run and almost went Bankrupt", part 1, December 2020 [link](https://blog.tomilkieway.com/72k-1/) | `read` |
| <a id="r35"></a>35 | The same, part 2 [link](https://blog.tomilkieway.com/72k-2/) | `read` |
| <a id="r36"></a>36 | Marcin Kolny, "Scaling up the Prime Video audio/video monitoring service and reducing costs by 90%", Prime Video Tech, March 22, 2023, archived [link](https://web.archive.org/web/20230601id_/https://www.primevideotech.com/video-streaming/scaling-up-the-prime-video-audio-video-monitoring-service-and-reducing-costs-by-90) | `read` |
| <a id="r37"></a>37 | AWS Step Functions pricing, read on December 23, 2026 [link](https://aws.amazon.com/step-functions/pricing/) | `read` |
| <a id="r38"></a>38 | AWS Lambda Developer Guide, "Document history" [link](https://docs.aws.amazon.com/lambda/latest/dg/lambda-releases.html) | `read` |
| <a id="r40"></a>40 | AWS Compute Blog, "Exploring AWS Lambda Web Functions for building web applications", 2026 [link](https://aws.amazon.com/blogs/compute/exploring-aws-lambda-web-functions-for-building-web-applications/) | `read` |
| <a id="r39"></a>39 | AWS Lambda Developer Guide, "Configuring reserved concurrency" [link](https://docs.aws.amazon.com/lambda/latest/dg/configuration-concurrency.html) | `read` |
| <a id="r41"></a>41 | botocore 1.45.7 documentation, "Config Reference" [link](https://docs.aws.amazon.com/botocore/latest/reference/config.html) | `read` |
| <a id="r42"></a>42 | AWS Compute Blog, "Announcing 30-minute timeout for on-demand AWS Lambda Event Functions", November 19, 2026 [link](https://aws.amazon.com/blogs/compute/announcing-30-minute-timeout-for-on-demand-aws-lambda-event-functions/) | `read` |
| <a id="r43"></a>43 | Google Cloud, "Set maximum instances for services", Cloud Run [link](https://docs.cloud.google.com/run/docs/configuring/max-instances) | `read` |
| <a id="r44"></a>44 | Google Cloud, "Compare Cloud Run functions" [link](https://docs.cloud.google.com/run/docs/functions/comparison) | `read` |
