<!-- HP-05.37 | deep | M -->
# Deep vs Shallow Modules
`HP-05.37` [Low-Level Design](../../README.md) › Design Principles › Coupling & Cohesion · about 65 minutes

Every part of a program does some work for whoever uses it, and in return asks them to know something: names, values, an order of steps. A part is good when it does a lot and asks for little. After this page you can write down that bill for any part that you meet, say where it's too long, and shorten it. You'll have done it with a small store that keeps the wishes of hotel guests.

**Needs**: [Classes & Objects](../../building-blocks/classes-objects/README.md), [Encapsulation](../../four-pillars/encapsulation/README.md). **Leads to**: [Facade](../../structural-patterns/facade/README.md), [High Cohesion & Low Coupling](../high-cohesion-low-coupling/README.md), [Interfaces](../../building-blocks/interfaces/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 8 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">One Sentence, One Cake</a></td><td>What a good helper keeps from you</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Four Stamps, One Question</a></td><td>How a friendly service can hand all the work back to you</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">From Hotels to Modules</a></td><td>The same two hotels inside a program, and the eight words of this page</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 17 minutes</td></tr>
    <!-- Module Depth -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Module Depth</h3>
    <h8>The bill</h8></td>
    <td nowrap><code>MD-04</code></td><td><a href="#md-04">The Cost of an Interface</a></td><td>What you have to know to use something, written down as a list</td></tr>
    <tr><td nowrap><code>MD-05</code></td><td><a href="#md-05">Depth</a></td><td>Why size says nothing, and the relation of work to knowledge says a lot</td></tr>
    <tr><td nowrap><code>MD-06</code></td><td><a href="#md-06">The Unix File Interface</a></td><td>Five calls that have hidden the storage of files for more than fifty years</td></tr>
    <!-- Causes of Shallowness -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Causes of Shallowness</h3>
    <h8>The stamps</h8></td>
    <td nowrap><code>CS-07</code></td><td><a href="#cs-07">Pass-Through Methods</a></td><td>How to recognize a layer that only costs</td></tr>
    <tr><td nowrap><code>CS-08</code></td><td><a href="#cs-08">Settings</a></td><td>When a setting is a service, and when it hands the work back</td></tr>
    <!-- Design Techniques -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Design Techniques</h3>
    <h8>The folder moves</h8></td>
    <td nowrap><code>DT-09</code></td><td><a href="#dt-09">Pulling Complexity Down</a></td><td>Which cure takes most off the user, counted</td></tr>
    <tr><td nowrap><code>DT-10</code></td><td><a href="#dt-10">General-Purpose Interfaces</a></td><td>Why the more general method is often the shorter one to learn</td></tr>
    <tr><td nowrap><code>DT-11</code></td><td><a href="#dt-11">When Shallow Is Right</a></td><td>Five cases in which a small thin piece earns its place</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 26 minutes</td></tr>
    <!-- Reading One File -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reading One File</h3>
    <h8>Slow motion</h8></td>
    <td nowrap><code>RO-12</code></td><td><a href="#ro-12">Three Ways to Read a File</a></td><td>What you have to know at each moment, with real times</td></tr>
    <tr><td nowrap><code>RO-13</code></td><td><a href="#ro-13">Behind read()</a></td><td>The checks and branches that one short call saves you, in the kernel's own code</td></tr>
    <tr><td nowrap><code>RO-14</code></td><td><a href="#ro-14">Buffered Reads</a></td><td>What it costs to forget one word, measured, and what is still slow afterwards</td></tr>
    <!-- Counting -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Counting</h3>
    <h8>Ten bills</h8></td>
    <td nowrap><code>CT-15</code></td><td><a href="#ct-15">Ten Interfaces, One Job</a></td><td>What ten common ways to read lines ask of you, and what they do</td></tr>
    <!-- Hidden or Not -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Hidden or Not</h3>
    <h8>The same secret twice</h8></td>
    <td nowrap><code>HL-16</code></td><td><a href="#hl-16">Information Leakage</a></td><td>How two tidy parts come to share a secret</td></tr>
    <tr><td nowrap><code>HL-17</code></td><td><a href="#hl-17">Defining Errors Out of Existence</a></td><td>How a mistake disappears when the promise is worded differently, and when it shouldn't</td></tr>
    <tr><td nowrap><code>HL-18</code></td><td><a href="#hl-18">What Depth Can't Hide</a></td><td>Four things that come through every lid, and how to say them</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Two that were discussed in public</h8></td>
    <td nowrap><code>RC-19</code></td><td><a href="#rc-19">PostgreSQL's Self-Setting Buffer</a></td><td>A setting that every busy server had to correct, until it set itself</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">Ousterhout & Martin</a></td><td>Two well-known authors argue about the length of a method, and what they agree on</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 12 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>About 290 lines</h8></td>
    <td nowrap><code>BY-21</code></td><td><a href="#by-21">A Wish Book in Four Steps</a></td><td>From seven small classes to three methods, with the count at each step</td></tr>
    <tr><td nowrap><code>BY-22</code></td><td><a href="#by-22">Break It</a></td><td>Three accidents that one version allows and the other one doesn't know</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Exercises</a></td><td>Four tasks from counting to a lock, with complete answers</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look something up</h8></td>
    <td nowrap><code>RF-24</code></td><td><a href="#rf-24">What People Get Wrong</a></td><td>Eight beliefs, and what this page found instead</td></tr>
    <tr><td nowrap><code>RF-25</code></td><td><a href="#rf-25">Glossary</a></td><td>The words of this page, each in one sentence</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
Two hotels, two birthdays and one cake. No computer needed.

<a id="id-01"></a>
## `ID-01` One Sentence, One Cake
<!-- The Idea | A scene | What a good helper keeps from you -->
In May Clemency takes her mother to the Harbor Hotel, because her mother turns eighty. At eleven in the morning she stops at the desk of Alarik, the concierge. A concierge is the person in a hotel who gets things done for the guests. "I need a birthday cake by six," she says. "Room 418."

![A hotel's concierge desk with a mosaic front and a marble top, two lamps, and nobody behind it](./figures/concierge.jpg)
*Figure 1: The desk of a concierge. A guest sees one counter. What happens behind it isn't the guest's business, and that's the service. Photo: Fred Cherrygarden, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Hotel_Central_-_Concierge.jpg). Scaled down.*

She goes out with her mother, and Alarik picks up the telephone. The baker that the hotel always takes is closed today. The one on Station Road has time, but argues with him about marzipan. That cake will be ready at five, and Station Road doesn't deliver, so he orders a taxi. Then he asks the kitchen for a knife, eight plates and a cool place.

![Three pictures. Clemency asks for a cake by six. Alarik makes four calls. At six there's a cake in room 418](./figures/one-sentence.svg)
*Figure 2: One sentence goes in and a cake comes out. The four calls stay behind the desk.*

At six there's a cake. Clemency had to know three things: what she wants, by when, and her room number. She doesn't know that a baker was closed, and **she doesn't know that there was anything to know**. That's what she's paying for.

<a id="id-02"></a>
## `ID-02` Four Stamps, One Question
<!-- The Idea |  | How a friendly service can hand all the work back to you -->
In June her son turns nine, and this time they stay at the Park Hotel, two streets further. This hotel is proud of its service too. In room 27 lies a thick folder. It says which baker is open when, which one delivers how far, how to order a taxi, and which form the kitchen wants for a knife. Everything is in there and everything is correct. With an hour of reading and four calls, Clemency could get a cake.

She'd rather ask. At eleven the person at the desk writes "cake, six" on a slip, puts a stamp on it and passes it on. The assistant copies the slip, stamps it and passes it on. So does the assistant's office. At three o'clock a man from the service department stands in front of her. He holds a slip with four stamps, and he has one question.

![Four pictures. The slip collects one, three and four stamps. At three the man asks Clemency which baker she'd like. At six there are nine candles and no cake](./figures/four-stamps.svg)
*Figure 3: Four people worked on the wish, and it still says what it said at eleven. The one thing that had to be decided comes back to the guest.*

She doesn't know any baker here. And Station Road, which still had time in the morning, takes orders until two. At six there are nine candles and no cake.

Nobody was lazy. But look at what the four people added: a copy and a stamp each. None of them took anything off her hands, and each of them cost time. The folder has the same fault in another shape. **To use it, she has to learn everything that the hotel should have known for her.**

What would help? Not a thinner folder, because the bakers still have opening hours. And not a faster slip.

![Three pictures. The folder and a telephone lie behind the desk. The person at the desk rings Station Road at five past eleven. At six there's a cake](./figures/folder-moves.svg)
*Figure 4: The folder is as thick as before. It has moved to the other side of the desk.*

The person who hears the wish gets the folder, a telephone and the right to decide. The work hasn't become less. But now one person learns it once, and a thousand guests don't have to.

And if a guest wants a certain baker, or a cake without nuts? Then they say so, and the desk listens. They **may** say more. They don't **have to**.

<a id="id-03"></a>
## `ID-03` From Hotels to Modules
<!-- The Idea |  | The same two hotels inside a program, and the eight words of this page -->
A large program is built from parts, and each part does something for the others. One keeps files, one sends mail, one draws letters on the screen. Such a part is called a module. The programmer who uses it stands where Clemency stood. They say something to the module, and they have to know what to say, in which order, and what can come back.

So there are two kinds of modules, just as there are two kinds of hotels. The first kind takes one short sentence and does a lot behind it. The second kind gives you a folder, or passes your sentence through four offices.

```mermaid
flowchart LR
    U1["A programmer"] -- "keep this wish" --> D["One module<br/>decides and does it"]
    D --> F1[("File")]
    U2["A programmer"] -- "keep this wish" --> A["Part 1<br/>passes on"]
    A --> B["Part 2<br/>passes on"] --> C["Part 3<br/>passes on"] --> E["Part 4<br/>does it"]
    E --> F2[("File")]
    E -. "which baker, please?<br/>(how shall I write<br/>the letters down?)" .-> U2
```
*Figure 5: The Harbor Hotel above, the Park Hotel below. In both a wish ends up in a file. In the second the question about the baker comes back, in other words.*

| In the hotel | In the program | In one sentence |
|---|---|---|
| The service at the desk | **Module** | A part of a program that does something for other parts: a function, a class, or a whole library. |
| What Clemency has to know and say | **Interface** | Everything that a user of the module must know to use it correctly. |
| The four calls | **Implementation** | The work inside, which the user doesn't see. |
| One sentence, one cake | **Deep** | Little to know, much work done. |
| The folder | **Shallow** | As much to know as if you did the work yourself, or nearly. |
| Copy, stamp, pass on | **Pass-through** | A part that hands the wish on unchanged and adds nothing. |
| "Which baker would you like?" | **Setting** | A decision that the module leaves to its user. |
| "Without nuts", if you like | **Default** | What the module does when you say nothing. |

- **Where the picture stops being true.** Alarik can come back and ask: "With or without marzipan?" A module mostly can't. It has to have an answer ready before anybody asks, so somebody has to have thought about it once, properly. And guests forgive a small surprise. A program does exactly what the module does, good or bad.
- **Where you've met it.** A light switch hides the wiring of a house and a power station. The brake pedal of a car hides a good deal of engineering behind one movement of a foot. And the form that asks you for a "customer number (see page 3 of your letter of March)" is the folder in room 27.

**In one breath**: Every part of a program asks you to know something and does something for you. A good one asks for little and does a lot, like a concierge. A bad one gives you a folder, or passes your wish along until somebody asks you which baker you'd like.

How do you count what a module asks of you?

# Level 2: How it works
Alarik also writes every wish into a notebook, one line per room, so that the night shift finds it. The Harbor Hotel has 400 rooms, and this notebook now becomes a program. It doesn't phone bakers. It only has to keep each wish and give it back, and even that can be done like the Harbor Hotel or like the Park Hotel. Other programs use it: the one at the desk, the one in the kitchen, the one that writes the bill. The question of the two hotels returns: what do the authors of those programs have to know?

**The words of this level.** A **function** is a named piece of program that can be called. A **class** is a form for objects, and its functions are called **methods**. A **signature** is the first line of a function: its name and the values that it wants. A **file** is a row of bytes on a drive, and a **byte** is a number from 0 to 255. An **encoding** is the rule that turns letters into bytes, and nearly everybody uses the one called UTF-8. An **exception** is the way in which a function says "I couldn't", and whoever called it has to deal with it or stop. A program **crashes** when it ends in the middle of its work. A **buffer** is a piece of memory where data waits until there's enough of it.

This page builds the wish store twice. `WishBook` is one class with three methods, `put`, `get` and `delete`. The other version consists of seven small classes, each tidy, each with one job.

![Above, a user calls WishBook.put, which writes to a file. Below, the user's call goes through WishDesk, WishService and WishRepository to three further classes](./figures/way-of-a-wish.svg)
*Figure 6: One wish on its way, in both versions. The two orange boxes pass it on without adding anything.*

The way of "418, birthday cake by six" through the seven classes:

1. The user has put the seven objects together, in the right order, and has loaded the old wishes.
2. `WishDesk.put` hands the wish to `WishService.save_wish`. That hands it to `WishRepository.save`.
3. The repository calls `WishLog.append`, which asks `WishCodec` for the bytes and writes them into the buffer of `WishFile`.
4. The repository also calls `WishIndex.set`, so that the next `get` finds the wish without reading the file.
5. The user calls `flush`. Only now do the bytes leave the program.

With `WishBook` the user opens the book once and then calls `put`. All the rest happens inside.

## Reference store
| Parameter | Value | Origin |
|---|---|---|
| The job | keep one wish per room, find it again, also after a restart | set |
| Three wishes of the examples | `418 birthday cake by six`, `212 Crème brûlée, no nuts`, `305 taxi at nine` | set |
| The shallow version | 7 classes, `build/step1.py` | set |
| The deep version | 1 class with 3 methods, `build/step3.py` | set |
| To know, shallow | 34 things | calc |
| To know, deep | 11 things | calc |
| The file for the measurements | 1,048,576 bytes (1 MiB) of such lines | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="md-04"></a>
## `MD-04` The Cost of an Interface
<!-- Module Depth | The bill | What you have to know to use something, written down as a list -->
Clemency needed three facts at the Harbor Hotel. A programmer who uses a module needs a list of facts too, and most of that list doesn't stand in the signature.

John Ousterhout, who teaches software design at Stanford, divides an interface into two kinds of information. The formal kind stands in the code: names, values, their types. The informal kind has to be written down in words: what the call does, what it changes elsewhere, and what must happen before it. [[1]](#r1) His notes give no way to count, so here's the rule of this page. It's this page's own, not a standard, and you may argue with it. A value that two calls want counts twice, because you have to hand it over twice.

| Counts as one thing | Example from the seven classes | Who can count it |
|---|---|---|
| each **name** that you have to write | `WishLog` | a program |
| each **value** that you have to hand over | `encoding` | a program |
| each call whose values could be **swapped** by mistake | `put(room, wish)` | a program |
| each rule about **order** | load the index before the first `get` | a person |
| each **outcome** that you have to deal with | a room without a wish is a `KeyError` | a person |
| each **limit**, and each **default that's wrong for your job** | no line end inside a wish | a person |

A value with a sensible default counts nothing. You may know it, you don't have to, and that's the difference between "without nuts, please" and "which baker?".

The program `build/step2.py` counts the first three rows from the signatures, and reads the rest from a list of sentences. For the seven classes:

```text
$ python3 step2.py
shallow    names 12  values 12  order  3  told  7  must know 34  may know  0
+0  one more value with a default
+1  one more value without a default
-1  a setting moves inside
-1  an exception no longer comes
```

By hand: 12 names (7 classes and 5 methods), 12 values, 3 calls with two values that can be swapped (`WishLog`, `WishRepository`, `put`), and 7 rules that no signature shows. 12 + 12 + 3 + 7 = 34. The four lines below test the rule itself: a change to a signature must move the sum by exactly what the table says.

**What the count can't tell you.** It treats all facts alike, and they aren't. "Flush after each put" costs a wish when somebody forgets it, a wrong name costs a second, because the program refuses to start. So read the last seven lines of the list first. They're the ones that nobody checks for you.

Sources: [[1]](#r1)

<a id="md-05"></a>
## `MD-05` Depth
<!-- Module Depth |  | Why size says nothing, and the relation of work to knowledge says a lot -->
Alarik is worth his place because four calls stand against one sentence. So put the two side by side: what a module does for you, and what you have to know for it. Ousterhout calls a class **deep** if it has a small interface and does a lot, and **shallow** if its interface is complicated for what it does. [[1]](#r1)

![Two shapes. WishBook has a short bar of 11 over six kinds of work and is deep. The seven classes have a long bar of 34 over three kinds of work and are flat](./figures/depth.svg)
*Figure 7: Both keep wishes and give the same answers. The bars are computed by step4.py. The areas follow a list of six kinds of work that you can read in the boxes.*

Three things follow from the picture:

- **Size isn't depth.** The seven classes are short, and each is easy to read. Together they ask for 34 facts, `WishBook` for 11. His notes call classes of 200 to 2,000 lines fine, and give the habit of making them as small as possible a name: classitis. [[1]](#r1)
- **The extreme case is a method that says less than its body.** `def is_empty(wish): return wish == ""` has a name to learn and saves nothing: you have to know that `""` is what it tests, and then you could have written it. His test for such a method: calling it isn't much easier than typing its code. [[1]](#r1)
- **Depth belongs to a job.** A module can be deep for one user and shallow for the next. [`RO-12`](#ro-12) has an example that surprises most people.

And the price? Somebody has to do the work inside. `WishBook` handles a crash in the middle of a line, a full drive and a file that grows forever. The seven classes handle none of these, and don't mention it. **Depth is paid by the author, once. Shallowness is paid by the users, each time.**

Sources: [[1]](#r1)

<a id="md-06"></a>
## `MD-06` The Unix File Interface
<!-- Module Depth |  | Five calls that have hidden the storage of files for more than fifty years -->
The best-known concierge in computing has five sentences. A program that wants something from a file says one of them to the **operating system**, the program that runs the machine, and the operating system does the rest. Ousterhout's own example of a deep module is this one. [[1]](#r1)

The calls come from **Unix**, an operating system of the 1970s whose descendants run every Mac and, in spirit, every Linux server. This is how they stand in the manual of macOS 27.3, in the language C. The word before each name is the type of the answer, and all of these types are numbers of some kind. `const char *path` is a text, and `void *buf` is a place in memory. You can skip the types: the table below says the same in words.

```c
int     open(const char *path, int oflag, ...);
ssize_t read(int fildes, void *buf, size_t nbyte);
ssize_t write(int fildes, const void *buf, size_t nbyte);
off_t   lseek(int fildes, off_t offset, int whence);
int     close(int fildes);
```

| Call | You say | You get |
|---|---|---|
| `open` | a path, and what you want to do | a small number that stands for the open file (a **file descriptor**) |
| `read` | that number, a place in memory, how many bytes at most | the bytes, and how many came. 0 means the end |
| `write` | the number, the bytes, how many | how many were taken |
| `lseek` | the number and a position | the new position. The next `read` starts there |
| `close` | the number | nothing, or an error that came late |

What you don't have to say: on which drive the file lies, where on it, in how many pieces, whether a copy is in memory already, who else is reading, or how this kind of drive wants to be asked. `open`, `read`, `write` and `close` are in Unix's first manual, on pages dated November 3, 1971. The fifth was called `seek` there. [[2]](#r2) Drives have changed several times since then, and a program still says `read`.

The bill is short, but it isn't zero. A `read` can bring fewer bytes than you asked for. Each call can fail, and the page for `open` alone names 26 error codes. And if you say `read` a million times for one byte each, it does as it's told. [`RO-14`](#ro-14) measures what that costs.

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)

<a id="cs-07"></a>
## `CS-07` Pass-Through Methods
<!-- Causes of Shallowness | The stamps | How to recognize a layer that only costs -->
Copy, stamp, pass on. In a program it looks like this, and these lines are from the seven classes:

```python
class WishDesk:
    def put(self, room, wish):
        self.service.save_wish(room, wish)

class WishService:
    def save_wish(self, room, wish):
        self.repository.save(room, wish)
```

A **pass-through method** has nearly the same signature as the method that it calls, and does nothing else. Each one is easy to read, and that's why nobody complains about it. The costs show up elsewhere:

- **Every new value travels.** The hotel wants to know by when a wish is due. In the seven classes the wish itself stands in 6 signatures, and `by` has to be added to each of them. In `WishBook` it's 3, and only one of these, `put`, is seen from outside.
- **Every question travels too.** What happens if you ask for a room without a wish? To find out, you open `WishDesk`, `WishService`, `WishRepository` and `WishIndex`. The answer, a `KeyError`, is in the fourth.

A rule that finds them: **neighboring layers should speak about different things**. [[1]](#r1) `WishBook.put` speaks about wishes, `write` speaks about bytes. When the layer above and the layer below use the same words, ask what the upper one knows that the lower one doesn't.

**When it isn't a fault.** Some methods look the same above and below, and still do something: one that asks for permission first, writes a log, or answers from a cache. Such a wrapper is called a [Decorator](../../structural-patterns/decorator/README.md): the same calls outside, one more ability inside. And a method that picks one of several workers has the same signature as each of them on purpose.

Sources: [[1]](#r1)

<a id="cs-08"></a>
## `CS-08` Settings
<!-- Causes of Shallowness | Which baker? | When a setting is a service, and when it hands the work back -->
"Which baker would you like?" sounds polite. In a program it's a value that somebody has to fill in: the size of a buffer, the number of attempts, a time limit. Each one was a question that the author couldn't answer, or didn't want to.

Ask three things about each setting:

```mermaid
flowchart TB
    S["A new setting?"] --> A{"Can the module work<br/>out the value itself?"}
    A -- yes --> M["Work it out inside.<br/>No setting"]
    A -- no --> B{"Do users really<br/>need different values?"}
    B -- no --> C["Decide once.<br/>No setting"]
    B -- yes --> D{"Is there a value that<br/>suits most of them?"}
    D -- yes --> E["A setting with<br/>that default"]
    D -- no --> G["A value that<br/>must be given"]
```
*Figure 8: Four ends, and only the last one asks every user. Most settings end further up than where they started.*

- **Work it out.** How many wishes should pile up before the file is tidied? `WishBook` counts its lines and tidies when there are more than 100 and over half are out of date. No user is asked.
- **Decide.** Which encoding? The seven classes ask: `WishCodec(encoding)`. If two programs answer differently, `Crème` becomes `CrÃ¨me`, and nobody gets an error. There's no good reason for a second answer, so `WishBook` has none.
- **A default.** How long should a mail program wait for an answer? That depends on the network, but 30 seconds suit most.
- **No default.** Where does the file lie? Nobody can guess that.

**The worst case is a default that's wrong for nearly everybody**, with the right value on page 40 of the manual. It looks like a decision, so nobody searches there. Both Python and Java once read text files in an encoding that depended on the computer. A file from a colleague was then right on one machine and garbled on the next. The advice "always name the encoding" was correct, and it was one thing more to know for everybody. Java 18 and Python 3.15 changed the default to UTF-8, and the thing to know was gone. [[4]](#r4)[[5]](#r5)

**When a setting is right.** If a user knows something that the module can't know (this server has slow drives, this customer pays for speed), a setting is how they say it. It belongs next to a default that works without it. A module without such a way out is a trap: a guest who needs a cake without nuts has to leave the hotel.

Sources: [[4]](#r4)[[5]](#r5)

<a id="dt-09"></a>
## `DT-09` Pulling Complexity Down
<!-- Design Techniques | The folder moves | Which cure takes most off the user, counted -->
The folder didn't get thinner, it moved behind the desk. The same can be done with the seven classes, and there are several ways. They don't save the same:

| Change | To know before | after | Saved |
|---|---:|---:|---:|
| One front with three methods that decides everything: `WishBook` | 34 | 11 | 23 |
| One function that puts the seven together: `open_desk(path)` | 34 | 15 | 19 |
| Drop the two layers that only pass on | 34 | 30 | 4 |

Three things are worth seeing here.

**Deep doesn't mean one big class.** Alarik relies on a baker, a taxi and a kitchen himself. `WishBook` could be built from a codec, a log and an index inside, and the sum would stay the same, as long as its user never meets them. And a class that collects tasks which have nothing to do with each other gets a longer interface, not a deeper one.

**A front door helps a lot, and not with everything.** `open_desk` hides the seven names, the encoding and the loading. But the user still has to flush after each `put`, still has to close, and still gets a `KeyError`. A door in front of shallow parts is called a [Facade](../../structural-patterns/facade/README.md), and it's the first thing to do when you can't change the parts.

**The rules in between go away only if the inside changes.** `WishBook` writes each wish without a buffer, so there's nothing to flush, and opens the file only for the moment of writing, so there's nothing to close. That isn't free. Measured on an Apple M1 Max, with 20,000 wishes:

```text
$ python3 put_cost.py
seven classes, one flush at the end     0.4 us a wish
seven classes, flush after each put     4.0 us a wish
WishBook                               44.7 us a wish
WishBook, the file stays open           4.6 us a wish
```

Without flushing, a crash loses wishes, so the second row is the fair comparison. `WishBook` needs 44.7 µs for a wish instead of 4.0, and the last row shows why: with the file kept open it's 4.6 µs. Nearly all of the price is opening and closing the file for each wish. For a hotel with 400 rooms nobody notices. For a million wishes at once it's the difference between seconds and most of a minute, and then the inside has to change: keep the file open (and open it again after each tidying, or the next wishes go into the old file), or offer a call for many wishes. **What the user has to know could stay the same.** That's what the depth has bought.

So the rule is: **if a decision has to be made, the module should make it, as long as it knows enough.** It loses where the module doesn't know enough. A store that also decides how long a wish is kept for the law would be deep and wrong.

<a id="dt-10"></a>
## `DT-10` General-Purpose Interfaces
<!-- Design Techniques |  | Why the more general method is often the shorter one to learn -->
Alarik gets cakes, taxis, tickets and umbrellas, and guests say the same kind of sentence for all of them. He'd be harder to use if he had one bell for cakes and another for umbrellas.

A first draft of the wish store might have had these methods, each made for one screen:

```python
def add_cake(room, by): ...
def add_taxi(room, time): ...
def cancel_cake(room): ...
def cancel_taxi(room): ...
```

Four names, and the florist who opens next month needs two more. `put(room, wish)` and `delete(room)` do the same work with two names. The general form knows less about cakes, and that's why it stays when the screens change.

The limit is on the other side. "Something general" can also grow into `handle(kind, action, data, options)`, one name behind which everything has to be known all the same. Ousterhout's advice sits between the two: **somewhat general**. The module does what's needed today, and its interface is general enough to serve other uses as well. Two of the questions that he asks are good ones to pin to the wall: What's the simplest interface that covers all my needs of today? In how many places will this method be used? [[1]](#r1) If the answer to the second is "one", it's a method for a screen.

Sources: [[1]](#r1)

<a id="dt-11"></a>
## `DT-11` When Shallow Is Right
<!-- Design Techniques |  | Five cases in which a small thin piece earns its place -->
A sign that says "Taxis: the red telephone" is shallow. It's also exactly what a guest at three in the morning needs. Depth is a good aim for the large parts of a program, and not a law for every line.

| A thin piece | Why it earns its place | When it stops |
|---|---|---|
| A **name** for something obscure: `is_leap_year(y)` | the reader doesn't have to work out the rule each time | when the name says no more than the code |
| A **meeting point**: `now()`, which only asks the clock | tests can put another clock there | when nobody ever does |
| An **[adapter](../../structural-patterns/adapter/README.md)** between two shapes: a foreign library says `store(key, text)`, your program says `put(room, wish)` | it keeps the foreign shape in one place | when both sides are yours |
| A **promise** to others: a stable name in front of something that will change | the change stays behind it | when it changes together with what's behind it |
| A **bundle of data** without behavior: a point with x and y | there's nothing to hide | when the first rule appears |

The test is the same in each row: does somebody have to know less because it exists? For `is_leap_year` the answer is yes, for `WishService.save_wish` it's no.

One more reason is honest and often forgotten. **Deep is hard to see on the first day.** Whoever writes the first version doesn't know yet which decisions users will want to make. A thin layer that you can remove next week costs less than a deep one that hides the wrong thing. Ousterhout's own remedy is to sketch a second design before building the first. [[6]](#r6)

Sources: [[6]](#r6)

You can now write the bill of a module. What happens below the line, when one of these calls really runs, and what does a thin interface cost in time?

# Level 3: Under the hood
Down to the bytes: one file read in three ways, what stands behind a single `read`, what a thin interface costs in nanoseconds, and where a deep one hides too much.

## Reference machine
| Parameter | Value | Origin |
|---|---|---|
| Computer | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns | measured |
| Versions | macOS 27.3, Java 26.0.1, Python 3.9 and 3.15, Node 26, PostgreSQL 17 | installed |
| Small file | the three wishes, 71 bytes, read in pieces of 16 | set |
| Large file | 1,048,576 bytes, lies in memory already (it was written a moment before) | set |
| Default buffer of Java's `BufferedInputStream` | 8,192 bytes [[7]](#r7) | source |
| Linux, where its source is quoted | version 6.18. It wasn't run here | source |

<a id="ro-12"></a>
## `RO-12` Three Ways to Read a File
<!-- Reading One File | Slow motion | What you have to know at each moment, with real times -->
Clemency could have phoned the bakers herself, put together a team of helpers, or said one sentence to Alarik. A program that wants the lines of a text file has the same three choices.

- **The Unix calls**: `os.open`, `os.read`, `os.close`. Python hands them on nearly as they are.
- **Three nested objects**: one gets bytes, one keeps a buffer, one makes letters. Java has built it like this since version 1.1, `new BufferedReader(new InputStreamReader(new FileInputStream(path)))`, and Python has the same three under the names `FileIO`, `BufferedReader` and `TextIOWrapper`.
- **One call**: `Path(path).read_text(encoding="utf-8").splitlines()`.

![Slow motion in ten steps. The Unix calls bring pieces that cut a word and a letter in two, and end at 13 things to know. The three objects end at 9, the one call at 6](./figures/three-ways.svg)
*Figure 9: The file is the same, and so are the three lines at the end. The counters show what the user had to know up to that moment. Counted by ways.py, the pieces come from read_trace.py.*

The same steps as a table. The times are the smallest of 3,000 rounds:

| Step | What comes back | New things to know | Sum | Time |
|---|---|---|---:|---:|
| `os.open` | a small number | the call, the word for "only reading", that it's handed over as a value, which of the two values comes first | 4 | 17.0 µs |
| `os.read(fd, 16)` | `418 birthday cak` | the call, the number, the size, which of the two comes first, a piece can be shorter than asked | 9 | 1.1 µs |
| `os.read` | `e by six`, line end, `212 Cr` and **half of the letter è** | | 9 | under 1.5 µs |
| `os.read`, three times | the rest | | 9 | under 1.5 µs each |
| `os.read` | nothing | an empty piece is the end | 10 | under 1.5 µs |
| `os.close` | | the call, the number once more, and that it's needed after an error too | 13 | 0.7 µs |
| three objects | | 3 names, 2 values, which goes into which, the encoding | 7 | 17.5 + 1.2 + 1.2 µs |
| the next line, three times | whole lines. The first question brings all 71 bytes into the buffer, the other lines come from there | each keeps its line end | 8 | 2.3 µs for the first |
| `close` | | that it's needed after an error too | 9 | 2.4 µs |
| one call | three lines | 3 names, the encoding, cuts at other characters too, the whole file in memory | 6 | 29.1 µs |

Look at the second piece. In UTF-8 the letter è is two bytes, `c3 a8`, and the border falls between them. The Unix calls don't know what a letter is, so a user who turns each piece into text alone gets two broken signs. And a line that crosses a border has to be glued.

**That's the surprise of this page.** The Unix calls are the textbook example of a deep module, and for this job they do none of the work that's left. Both are true. Their depth lies in what all three ways get for free: the drive, the file's place on it, the rights, the copies in memory. For **lines of text** they are a floor to build on, and somebody has to build. Depth is a relation between a module and a job.

**And the time?** All three take about as long: 22.3 µs, 24.8 and 29.1. This page calls gaps under a third a tie, because they can move from run to run. Most of each time is the opening. For a file this small, the deep interface costs no time that matters.

<a id="ro-13"></a>
## `RO-13` Behind read()
<!-- Reading One File |  | The checks and branches that one short call saves you, in the kernel's own code -->
A pull on a cord upstairs, and a bell rings below. Whoever pulls needn't know where the staff sits, who's on duty, or how many doors lie between.

![A dark wooden board under a ceiling with a row of bells on springs. Each has the name of a room painted under it: Yellow Room, Oak Dressing Room, Blue Room, Green Room](./figures/servants-bells.jpg)
*Figure 10: Bells for the servants at Speke Hall in England, on the wall outside the servants' hall. Every room has the same interface, one pull. The wires behind it are, as the sign says, delicate. Photo: Rodhullandemu, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Servants%27_bells,_Speke_Hall.jpg). Scaled down.*

`read(3, buf, 16)` crosses into the **kernel**, the innermost part of the operating system. How it gets there is told in [System Calls](../../../operating-systems-virtualization/processes-scheduling/system-calls/README.md). In Linux 6.18 it soon arrives at this function, printed here as it stands in the source, without its last lines: [[8]](#r8)

```c
ssize_t vfs_read(struct file *file, char __user *buf, size_t count, loff_t *pos)
{
	ssize_t ret;

	if (!(file->f_mode & FMODE_READ))
		return -EBADF;
	if (!(file->f_mode & FMODE_CAN_READ))
		return -EINVAL;
	if (unlikely(!access_ok(buf, count)))
		return -EFAULT;

	ret = rw_verify_area(READ, file, pos, count);
	if (ret)
		return ret;
	if (count > MAX_RW_COUNT)
		count =  MAX_RW_COUNT;

	if (file->f_op->read)
		ret = file->f_op->read(file, buf, count, pos);
	else if (file->f_op->read_iter)
		ret = new_sync_read(file, buf, count, pos);
	else
		ret = -EINVAL;
	/* ... */
}
```

| Lines | What it does for you |
|---|---|
| `f_mode` | Was this file opened for reading at all, and can it be read? |
| `access_ok` | Does the place in memory belong to the program, and not to the kernel? |
| `rw_verify_area` | Are the position and the length sensible, and does the security policy allow it? |
| `MAX_RW_COUNT` | An enormous wish is cut, so you may get less than you asked for |
| `f_op->read` or `read_iter` | **Here the ways part.** `f_op` is a table of functions that belongs to the kind of file |

The last row is where the depth comes from. A file on a drive brings one table, a pipe between two programs another, and a network connection a third: for sockets `read_iter` is `sock_read_iter`. [[9]](#r9) The caller says `read` to all of them and doesn't learn which one answered.

```mermaid
flowchart TB
    P["Your program<br/>read(3, buf, 16)"] --> V["vfs_read<br/>checks"]
    V --> T{"f_op:<br/>what kind is it?"}
    T --> D["File on a drive"]
    T --> I["Pipe"]
    T --> S["Socket"]
    D --> C{"Copy in<br/>memory?"}
    C -- yes --> R["Copy 16 bytes<br/>to the program"]
    C -- no --> F["The file system finds<br/>the place, the drive reads"]
    F --> R
    I --> W["Wait until somebody<br/>has written"]
    S --> N["Wait for bytes<br/>from the network"]
```
*Figure 11: One call, three quite different ways. The copy in memory is the [page cache](../../../operating-systems-virtualization/input-output/page-cache/README.md), which the kernel asks before it asks the drive.*

You can try it. This program has one function that counts lines, and gives it three kinds of source:

```text
$ python3 kinds.py
file    3 lines, 6 calls, back to the start: yes
pipe    3 lines, 6 calls, back to the start: Illegal seek
socket  3 lines, 6 calls, back to the start: Illegal seek
16 bytes asked, only 3 there: read gives 3
```

`count_lines` was written once and works for all three. The last column and the last line show where the interface is honest instead of smooth. You can't go back in a pipe, so `lseek` refuses. And a `read` returns what's there now, which may be less than you asked for. **Differences that can't be hidden are part of the interface, and a good one names them.**

Sources: [[8]](#r8)[[9]](#r9)

<a id="ro-14"></a>
## `RO-14` Buffered Reads
<!-- Reading One File |  | What it costs to forget one word, measured, and what is still slow afterwards -->
The Park Hotel sends somebody to the baker for each candle. Java's `FileInputStream` does that if you ask it to: its method `read()` returns one byte, and each call goes down to the operating system. The cure is a second object around the first, `BufferedInputStream`. It fetches 8,192 bytes at a time and hands them out one by one. [[7]](#r7)

Nothing in the first interface warns you. The page of the manual for `FileInputStream` speaks of "streams of raw bytes such as image data", and doesn't mention a buffer. [[10]](#r10) So this is a fact that you have to know, and that nobody tells you.

How often does each design ask the file? The program counts with an object of its own below the buffer, and also asks macOS how many system calls it has made (`task_info`, which every program may ask about itself):

```text
$ python3 bytes_run.py count
Java 26.0.1
no buffer, byte by byte       1,048,577 questions to the file, macOS counts as many and under 1,000 more
buffer of 16                     65,537 questions to the file, macOS counts as many and under 1,000 more
buffer of 128                     8,193 questions to the file, macOS counts as many and under 1,000 more
buffer of 1,024                   1,025 questions to the file, macOS counts as many and under 1,000 more
buffer of 8,192 (default)           129 questions to the file, macOS counts as many and under 1,000 more
buffer of 65,536                     17 questions to the file, macOS counts as many and under 1,000 more
pieces of 8,192, no buffer          129 questions to the file, macOS counts as many and under 1,000 more
bytes from memory, no file            0 questions to the file, macOS counts as many and under 1,000 more
```

By hand: 1,048,576 / 8,192 = 128 pieces, and one more question that finds the end: 129. Without a buffer it's 1,048,576 + 1. The two counts agree. macOS counts a little more because opening, closing and Java's own background work are in its number.

And the time:

```text
$ python3 bytes_run.py time
Java 26.0.1
no buffer, byte by byte        671.02 ms   639.94 ns a byte
buffer of 16                    62.61 ms    59.71 ns a byte
buffer of 128                   18.40 ms    17.54 ns a byte
buffer of 1,024                 12.75 ms    12.16 ns a byte
buffer of 8,192 (default)       12.04 ms    11.48 ns a byte
buffer of 65,536                12.00 ms    11.44 ns a byte
pieces of 8,192, no buffer       1.10 ms     1.05 ns a byte
bytes from memory, no file      11.65 ms    11.11 ns a byte
own class in memory, a lock     11.66 ms    11.12 ns a byte
own class in memory, no lock     3.06 ms     2.92 ns a byte
```

![The time falls steeply from a buffer of 16 bytes to one of 128, and is nearly flat from 1,024 on, just above a line at the time for the same bytes without a file](./figures/buffer.svg)
*Figure 12: The dots are measured, the line is computed from two of the rows. From 1,024 bytes on, a larger buffer saves next to nothing. Measured by bytes_run.py.*

What the numbers say:

1. **The missing buffer costs a factor of 671 / 12.04, more than fifty.** One question to the file takes 0.6 to 0.8 µs, and there are a million.
2. **The default is well chosen.** With 1,024 bytes most of the gain is there, with 65,536 there's hardly more. Nobody has to turn this knob, and that's what a good default is.
3. **After the cure it's still slow, for another reason.** The same loop over bytes that already lie in memory takes 11.65 ms, nearly as long. The file isn't the cost any more. The last two rows show what is: a class of our own takes 11.66 ms if each call takes a **lock**, a sign that keeps other threads out, and 3.06 ms if it doesn't. Java's `read()` takes one for every single byte. [[7]](#r7)
4. **Pieces of 8,192 bytes without any buffer object take 1.10 ms**, a tenth. Here the program asks 129 times and then walks through its own memory.

So a method that does very little per call can be shallow in time as well, namely when each call pays a fixed toll: a system call, a lock, a trip through a network. When you design an interface, **let one call carry as much as the user has**: a list and not an item, a piece and not a byte. It loses when the user really has only one item, or has to answer before the next one comes.

The case in which the buffer does harm: a program that reads one line from a connection and then hands the connection to somebody else. The bytes that the buffer has fetched too early are missing there.

Sources: [[7]](#r7)[[10]](#r10)

<a id="ct-15"></a>
## `CT-15` Ten Interfaces, One Job
<!-- Counting | Ten bills | What ten common ways to read lines ask of you, and what they do -->
Ten concierges get the same order: "the lines of this text file, please." All ten are in daily use. How much does each want to know, and how much work does it take off your hands?

For the right side of the bill the work is divided into eight pieces. The list is this page's own and made for this one job: another job, or another list, gives other numbers. Five of them were tried on nasty files (`ways.py test`), three follow from the documentation:

| # | Work | How it was found |
|---:|---|---|
| 1 | runs the loop that fetches all pieces | documentation |
| 2 | glues a line that crosses two pieces | tried |
| 3 | glues a letter that crosses two pieces | tried |
| 4 | turns bytes into letters | tried |
| 5 | cuts at both kinds of line end, `\n` and `\r\n` | tried |
| 6 | is right at the last line, with and without a line end | tried |
| 7 | closes the file itself, also after an error | documentation |
| 8 | needs little memory for a large file | documentation |

For the left side the rule of [`MD-04`](#md-04) counts. The path, and what happens if the file is missing, are the same for all ten and left out. For Java it's version 26, for Python 3.9 to 3.14. Before Java 18 two of the bars were longer by one, the default encoding.

![Ten bars from 4 to 13, made of colored squares for names, values, swaps, order, outcomes and defaults. On the right the work done, 7 of 8 in eight cases, 5 for Node and 0 for the Unix calls](./figures/ten-bills.svg)
*Figure 13: Eight of the ten do seven of the eight pieces of work on this page's list. What these eight ask for it goes from 4 to 10. Counted by ways.py.*

`python3 ways.py` prints the numbers, and the list with every single fact stands at the top of the program. How a bar comes about, for Java's nested streams: `FileInputStream`, `InputStreamReader`, `BufferedReader` and `readLine` are 4 names. Two values say what goes into what. Two rules of order: which one is inside which, and closing. Two outcomes: `null` at the end, and an `IOException` that must be dealt with. 4 + 2 + 2 + 2 = 10. And for the Unix calls: 4 names (`os.open`, `os.O_RDONLY`, `os.read`, `os.close`), 4 values (what to open for, the number, the size, the number again), 2 calls whose values can be swapped, 1 rule of order, 2 outcomes. 4 + 4 + 2 + 1 + 2 = 13. The longest bill, and none of the work on this list.

- **The three objects aren't foolish.** Each of them can be used alone: a buffer around a network connection, letters from bytes in memory. The mistake was that the most common wish, "the lines of a file", had no short form. Ousterhout's notes name Java's library as a bad example of too many small classes. [[1]](#r1) Java's answer came as an addition: `Files.readAllLines`, in this short form since version 8, needs 4 facts, and the old parts are still there for those who need them.
- **None of the ten does everything.** Those that close the file themselves read it whole, and those that need little memory leave the closing to you. That's not an accident: whoever hands out lines one by one can't know when you've had enough.
- **The quiet ones are the dangerous ones.** `splitlines` and `Scanner` also cut at characters that aren't line ends for the others:

```text
$ python3 ways.py test
                                              A   B   C   D   E
os.open, os.read, os.close                    -   -   -   -   -
FileIO, BufferedReader, TextIOWrapper       yes yes yes yes yes
open                                        yes yes yes yes yes
Path.read_text, splitlines                  yes yes yes yes   -
FileInputStream, ...Reader, BufferedReader  yes yes yes yes yes
Files.newBufferedReader                     yes yes yes yes yes
Files.lines                                 yes yes yes yes yes
Files.readAllLines                          yes yes yes yes yes
Scanner                                     yes yes yes yes   -
fs.readFileSync, split                        -   -   - yes   -
A: a line across two pieces
B: a letter across two pieces
C: line ends of Windows
D: no line end at the end
E: U+2028 inside a line
```

The row for the Unix calls stands for a loop that turns each piece of 16 bytes into text and cuts it, without gluing. Node's row fails in A, B and E only because `split` leaves an empty line at the end. It doesn't cut at U+2028. In C the `\r` stays on each line as well. Read column E with care if your lines come from the web: U+2028 is a rare line separator that can stand inside a text.

**What to do with such a count.** It's good for comparing designs of the same job, like here. It's no grade: 4 isn't twice as good as 8, and between 5 and 6 there's nothing to decide. Its real use is the list itself. Whoever has written down "an exception for a missing file only: ask `ioException()`" has found a trap, whatever the sum is.

Sources: [[1]](#r1)[[11]](#r11)[[12]](#r12)

<a id="hl-16"></a>
## `HL-16` Information Leakage
<!-- Hidden or Not | The same secret twice | How two tidy parts come to share a secret -->
If the reception and the kitchen both keep a list of bakers, a new telephone number has to be written down twice, and one day somebody forgets the second list. A **leak** in a program is the same: one decision is known in two places. Change it, and both have to change.

The commonest way to get there is to cut a program by time: first it reads, then it changes something, then it writes. So there's a part that reads the wish file and a part that writes it. Both know that a line is a room, a space and a wish.

![On the left three boxes one below the other: reads, changes, writes. The first and the last are colored. On the right two boxes, only one of them colored](./figures/leak.svg)
*Figure 14: On the left the knowledge about the line lies in two boxes that never mention each other. On the right it has one home.*

Ousterhout's notes call this **temporal decomposition**, and name it as one of the most common causes of leaks. [[1]](#r1) The question that finds it isn't "what happens first?" but "**who has to know this?**". Everything that has to know the form of a line belongs together, reading and writing.

There's an open leak and a hidden one. The open one stands in the interface: `WishCodec(encoding)` tells every user that there is an encoding. The hidden one stands nowhere: two parts simply agree, until one of them changes. Which files keep changing together can be read from a program's history. [High Cohesion & Low Coupling](../high-cohesion-low-coupling/README.md) has the program for it.

One more kind is made by the users. Whatever a module does, somebody starts to rely on it, even if it was never promised. That's Hyrum's law, told in [Backward Compatibility](../../../apis-backend/contract-design/backward-compatibility/README.md).

Sources: [[1]](#r1)

<a id="hl-17"></a>
## `HL-17` Defining Errors Out of Existence
<!-- Hidden or Not |  | How a mistake disappears when the promise is worded differently, and when it shouldn't -->
"Please cancel the cake for 418." If there's no cake, is that an error? For the guest it isn't: she wanted no cake, and there is none. It's only an error if the desk promised to **cancel** something, and not if it promised that **afterwards there's none**.

Three ways to delete a file, with the same accident in the middle of the second:

```text
$ python3 remove.py
                 is there  is gone            gone between look and act
raises           fine      FileNotFoundError  there's no between
looks_first      fine      fine               FileNotFoundError
gone_afterwards  fine      fine               there's no between
after gone_afterwards('481'), 418 is still there, and nobody was told
```

- `raises` promises "I delete this file". If it's gone, the promise can't be kept, and every user needs a branch for that.
- `looks_first` asks first whether the file is there. Between the look and the act another program can be faster, so the exception still comes, only rarely. That's a [race](../../concurrency-basics/race-conditions-critical-sections/README.md), and a rare error is the worst kind to have.
- `gone_afterwards` promises "afterwards it's gone". A missing file can't break this promise, not even in the race. Other things still can, such as a folder that you may not write to, and then it raises, as it should. In Python it's `unlink(missing_ok=True)`, since version 3.8. [[13]](#r13)

Ousterhout gives this the name "define errors out of existence", with deleting variables in his language Tcl as the first example. [[14]](#r14) It takes one outcome off every user's bill.

**The last line of the output is the other half of the story.** The user typed 481 and meant 418. The gentle version answered "fine", and the cake will be baked. The error would have told them. So the technique has a condition: **the user's goal has to be the state afterwards, and a wrong name must be harmless or show up elsewhere.** `WishBook.delete` takes a middle way. It never raises, and it returns whether there was a wish, so the desk can say "there was none for 481", and a cleaning program can ignore it.

Where it's wrong altogether: a payment to an unknown account, a backup that found nothing to save, a file that can't be written. There the silence costs more than the exception.

Sources: [[13]](#r13)[[14]](#r14)

<a id="hl-18"></a>
## `HL-18` What Depth Can't Hide
<!-- Hidden or Not |  | Four things that come through every lid, and how to say them -->
Alarik can keep the four calls to himself, but not that a cake takes until five. Some facts come through even the best desk. A module that hides them hasn't become deeper, it has become a trap.

| What comes through | The example here | What a good interface does |
|---|---|---|
| **How long it takes** | one `read` takes about 1 µs from memory, and far longer when a drive has to work | say it, and offer a call for many items at once |
| **What survives an accident** | `WishBook.put` survives a crash of the program. After a power cut wishes may be missing | say it in one sentence at the class |
| **Who else is there** | two programs with one `WishBook` can delete each other's wishes, because tidying writes only what that program knows | say it, or refuse the second one ([`BY-23`](#by-23), exercise 4) |
| **Limits** | the whole book lies in memory | give the size up to which it's meant to work |

The second row deserves a closer look, because the deepest interface of this page has the same gap. When `write` returns, the bytes are with the operating system, and not necessarily on the drive. There's a call for that, `fsync`. And its page in the manual of macOS says that even then the drive itself may not have written them "for quite some time", and that a program that needs more should use `F_FULLFSYNC`. [[3]](#r3) On Linux the manual says that `fsync` also flushes the drive's own memory, and that the folder needs an `fsync` of its own before a new file is sure to be found in it. [[23]](#r23) So a program that stores money needs a sixth call, and which one depends on the system.

It's a decision of the interface, and it can be defended: most programs don't need it, and it would make each of them slow. But a user who doesn't know it loses data, once, on the worst day. **Hide how it's done. Never hide what isn't done.**

Sources: [[3]](#r3)[[23]](#r23)

<a id="rc-19"></a>
## `RC-19` PostgreSQL's Self-Setting Buffer
<!-- Real Cases | Two that were discussed in public | A setting that every busy server had to correct, until it set itself -->
**What people saw.** PostgreSQL is a database. Before it changes its data, it writes down what it's about to do in a log, the WAL, and the log first goes through a buffer in memory. The size of that buffer is a setting, `wal_buffers`. Up to version 9.0 its default was 64 kB, and the manual said that it only had to hold what one typical transaction writes. [[15]](#r15) The project's wiki has a guide to tuning, and it told another story: for systems with many writes it helps to raise the "tiny default", 1 MB is enough for some large systems, and 16 MB is reasonable. A change needs a restart of the database. [[16]](#r16)

**What happened inside.** No failure is reported. By the guide's account the default worked, only slower than it had to on a busy server, and the better value stood where you had to know about it.

**The cause** was a question to the user that the program could answer. PostgreSQL knows the size of its main memory area, `shared_buffers`, whoever chose it.

**What was changed.** On January 22, 2011 a commit gave `wal_buffers` the default -1, which means "choose it yourself": 1/32 of `shared_buffers`, at least the old 64 kB, at most one segment of the log, normally 16 MB. [[17]](#r17) It came out with version 9.1. [[18]](#r18) In version 18 the whole decision is still these lines: [[19]](#r19)

```c
	xbuffers = NBuffers / 32;
	if (xbuffers > (wal_segment_size / XLOG_BLCKSZ))
		xbuffers = (wal_segment_size / XLOG_BLCKSZ);
	if (xbuffers < 8)
		xbuffers = 8;
	return xbuffers;
```

The unit is a page of 8 kB. By hand, for the 128 MB with which this server starts: 128 MB / 8 kB = 16,384 pages, / 32 = 512 pages, × 8 kB = 4 MB. A server of our own, asked four times:

```text
$ python3 pgwal.py
shared_buffers  wal_buffers  1/32 would be
           1MB         64kB           32 kB
         128MB          4MB         4096 kB
         512MB         16MB        16384 kB
           1GB         16MB        32768 kB
```

![The chosen size rises with shared_buffers and stays at 16 MB from 512 MB on. The old default is a flat line at the bottom](./figures/wal-buffers.svg)
*Figure 15: The old default is the line at the bottom. The new one follows a value that the database knows anyway. The dots are answers of PostgreSQL 17, by pgwal.py.*

**The setting is still there.** Whoever knows better can give a number. The guide now says that this is needed much less often than before. [[16]](#r16)

**A second one, and it only went halfway.** `checkpoint_segments` said after how many pieces of log, 16 MB each, the database should tidy up. The default was 3, so 48 MB, and the same guide advised at least 10 for nearly everybody. [[16]](#r16)[[20]](#r20) Version 9.5 replaced it by `max_wal_size`, with a default of 1 GB, and gave a formula for the change: 3 × `checkpoint_segments` × 16 MB. [[21]](#r21) For the old default that makes 144 MB, so the new default is about seven times as large. This setting doesn't set itself. But it speaks of something that an administrator knows, the space on the drive, and no longer of pieces.

**In the language of the scene**: for years the hotel had asked each guest which baker they'd like, and there was a leaflet with the right answer. Then somebody noticed that the hotel knew it all along.

Sources: [[15]](#r15)[[16]](#r16)[[17]](#r17)[[18]](#r18)[[19]](#r19)[[20]](#r20)[[21]](#r21)

<a id="rc-20"></a>
## `RC-20` Ousterhout & Martin
<!-- Real Cases |  | Two well-known authors argue about the length of a method, and what they agree on -->
**What people saw.** Two books give opposite advice. Robert Martin's *Clean Code* (2008) says that functions should be small, and then smaller than that. John Ousterhout's *A Philosophy of Software Design* warns of parts that are too small. Between September 2024 and February 2025 the two discussed it, partly online and partly in person, and published the whole text. This page uses its version of April 15, 2025. [[22]](#r22)

| Question | Ousterhout | Martin |
|---|---|---|
| What's the aim? | Less that a developer has to know, or that it's easier to see | Agrees, and adds: above all for the person who reads code that others wrote |
| How far should a method be cut? | Until the parts are shallow, and no further | Much further |
| How do you notice that it's too far? | Methods that can only be understood together. He calls them entangled | Judgment, with the rule that a method does one thing |
| Is entanglement bad? | Yes, it defeats the purpose of cutting | It's to be avoided too, but the gain of smaller parts can outweigh it, and a good order of the methods helps |

**What they agree on, in their own summary.** Cutting a program into parts is good. It's possible to cut too much, and the first edition of *Clean Code* doesn't say much about how to notice that. And the example that they argue about most, a small class of Martin's that computes prime numbers, isn't well divided on the inside. Martin adds that he wrote it to show how to cut into classes, not into methods. [[22]](#r22)

**What each one gives.** Ousterhout says that dividing code into small units is one of the most important ways to have less in your head at once, and that shorter methods are often good. Martin says that his advice was aimed at the very large functions of those days, and that he has been more balanced in the second edition. At the end he still disagrees with Ousterhout's conclusions. He has taken several of his ideas, and the whole discussion, into that second edition. [[22]](#r22)

**The cause of the disagreement**, as this page reads it, is what each of them counts. Martin looks at one method and asks how hard it is to read. Ousterhout looks at a task and asks how much has to be read for it. The seven classes show both. `WishService.find_wish` is perfectly readable. The answer to "what happens if room 212 has no wish?" takes four of them.

**A rule for your own code** that both could live with: cut where the reader of the caller **doesn't have to open** the new method. Its name and one sentence are enough, or it shouldn't exist.

**In the language of the scene**: Martin wants every person in the hotel to have one clear task. Ousterhout wants the guest to talk to one person. A good hotel can have both, if the tasks lie behind the desk.

Sources: [[22]](#r22)

# Build your own
You build the Park Hotel first and then the Harbor Hotel: a store for wishes out of seven classes, a program that counts what it asks of you, and the same store behind three methods. Python 3.9 or newer is enough, and all files go into one folder under the names that stand here, because the later ones use the earlier ones.

Two words of Python for a start. `__init__` is the function that runs when an object is made, and `self` is the object that a method was called on.

<a id="by-21"></a>
## `BY-21` A Wish Book in Four Steps
<!-- Build Your Own | About 290 lines | From seven small classes to three methods, with the count at each step -->
**Step 1: the folder.** Seven classes, each with one task. The function `open_desk` shows what every user has to write, and it's the user's code, not the module's.

```python
# Step 1: the folder. Seven classes keep the guests' wishes, and the user holds them together.
import os
import tempfile


class WishFile:
    def __init__(self, path):
        self.stream = open(path, "ab+")

    def flush(self):
        self.stream.flush()

    def close(self):
        self.stream.close()


class WishCodec:
    def __init__(self, encoding):
        self.encoding = encoding

    def encode(self, room, wish):
        return f"{room} {wish}\n".encode(self.encoding)

    def decode(self, line):
        return line.decode(self.encoding).rstrip("\n").split(" ", 1)


class WishLog:
    def __init__(self, file, codec):
        self.file, self.codec = file, codec

    def append(self, room, wish):
        self.file.stream.write(self.codec.encode(room, wish))

    def records(self):
        self.file.stream.seek(0)
        return [self.codec.decode(line) for line in self.file.stream]


class WishIndex:
    def __init__(self):
        self.wishes = {}

    def load(self, log):
        for room, wish in log.records():
            self.set(room, wish)

    def set(self, room, wish):
        self.wishes[room] = wish

    def find(self, room):
        return self.wishes[room]


class WishRepository:
    def __init__(self, log, index):
        self.log, self.index = log, index

    def save(self, room, wish):
        self.log.append(room, wish)
        self.index.set(room, wish)

    def find(self, room):
        return self.index.find(room)


class WishService:
    def __init__(self, repository):
        self.repository = repository

    def save_wish(self, room, wish):
        self.repository.save(room, wish)

    def find_wish(self, room):
        return self.repository.find(room)


class WishDesk:
    def __init__(self, service):
        self.service = service

    def put(self, room, wish):
        self.service.save_wish(room, wish)

    def get(self, room):
        return self.service.find_wish(room)


def open_desk(path):                      # what every user has to write, in this order
    file = WishFile(path)
    log = WishLog(file, WishCodec("utf-8"))
    index = WishIndex()
    index.load(log)                       # forget it, and the old wishes are gone
    return file, WishDesk(WishService(WishRepository(log, index)))


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "wishes.txt")
        file, desk = open_desk(path)
        desk.put("418", "birthday cake by six")
        file.flush()                      # forget it, and a crash takes the wish along
        file.close()
        file, desk = open_desk(path)
        print("after a restart, 418:", desk.get("418"))
        file.close()
```

```text
$ python3 step1.py
after a restart, 418: birthday cake by six
```

It works. Now read `open_desk` again as somebody who sees these classes for the first time. Which of its lines could you have guessed?

**Step 2: the count.** Python remembers the first line of every function, and a program can ask for it: `inspect.signature(put)` answers with the list of the values, here `room` and `wish`, and says for each whether it has a default. Names, values and calls with two values come from there. The rest is a list of sentences, because no program can find them.

```python
# Step 2: count what the user has to know. Python reads the signatures, people add the rest.
import inspect

from step1 import WishCodec, WishDesk, WishFile, WishIndex, WishLog, WishRepository, WishService


def count(used, told=()):
    """used: what the user writes. told: rules that no signature shows, one sentence each."""
    names = values = order = optional = 0
    for thing in used:
        names += 1
        for part in inspect.signature(thing).parameters.values():
            if part.name == "self":
                continue
            if part.default is part.empty:
                values += 1
            else:
                optional += 1
        needed = [p for p in inspect.signature(thing).parameters.values()
                  if p.name != "self" and p.default is p.empty and p.kind is not p.KEYWORD_ONLY]
        order += len(needed) > 1          # two values without a name can be swapped
    return {"names": names, "values": values, "order": order, "told": len(told),
            "must know": names + values + order + len(told), "may know": optional}


SHALLOW = [WishFile, WishFile.flush, WishFile.close, WishCodec, WishLog, WishIndex, WishIndex.load,
           WishRepository, WishService, WishDesk, WishDesk.put, WishDesk.get]
SHALLOW_TOLD = ["load the index before the first get or put", "flush after each put", "close at the end",
                "always the same encoding", "a room without a wish is a KeyError",
                "no line end in a wish, no space in a room", "one program at a time"]


def show(name, result):
    print(f"{name:<10}", "  ".join(f"{key} {value:>2}" for key, value in result.items()))


if __name__ == "__main__":
    show("shallow", count(SHALLOW, SHALLOW_TOLD))

    def put(room, wish): pass
    def put_later(room, wish, by=None): pass
    def put_urgent(room, wish, by): pass
    def codec(encoding): pass
    def codec_decided(): pass
    def must(used, told=()): return count(used, told)["must know"]
    changes = [("one more value with a default", must([put_later]) - must([put]), 0),
               ("one more value without a default", must([put_urgent]) - must([put]), 1),
               ("a setting moves inside", must([codec_decided]) - must([codec]), -1),
               ("an exception no longer comes", must([put], []) - must([put], ["KeyError"]), -1)]
    for what, found, expected in changes:
        assert found == expected, what
        print(f"{found:+d}  {what}")
```

```text
$ python3 step2.py
shallow    names 12  values 12  order  3  told  7  must know 34  may know  0
...
```

**Step 3: the concierge.** One class. Each method says in one sentence what's true afterwards. Everything else begins with `_`, which in Python means "not for you".

```python
# Step 3: the concierge. The same work behind three methods, and nothing to remember in between.
import json
import os
import tempfile


class WishBook:
    """Keeps one wish per room in a file. A wish survives a crash of the program. A power cut can take wishes along.
    One program at a time: two of them would delete each other's wishes."""

    def __init__(self, path):
        self._path, self._wishes, self._lines = path, {}, 0
        good = 0
        if os.path.exists(path):
            with open(path, "rb") as file:
                for line in file:
                    if not line.endswith(b"\n"):
                        break                       # the program died in the middle of this line
                    self._apply(*json.loads(line))
                    good += len(line)
            os.truncate(path, good)

    def put(self, room, wish):
        """Replaces the room's older wish."""
        if not isinstance(room, str) or not isinstance(wish, str):
            raise TypeError("a room and a wish are texts")
        self._write(room, wish)

    def get(self, room):
        """The wish, or None."""
        return self._wishes.get(room)

    def delete(self, room):
        """Afterwards the room has no wish. True if there was one."""
        found = room in self._wishes
        if found:
            self._write(room, None)
        return found

    def _write(self, room, wish):
        line = json.dumps([room, wish]).encode() + b"\n"
        with open(self._path, "ab", buffering=0) as file:   # no buffer, so there's nothing to flush
            end = file.tell()
            if file.write(line) != len(line):
                file.truncate(end)                  # half a line: the disk is full
                raise OSError("no room for this wish")
        self._apply(room, wish)
        if self._lines > 100 and self._lines > 2 * len(self._wishes):
            self._tidy()

    def _apply(self, room, wish):
        self._lines += 1
        if wish is None:
            self._wishes.pop(room, None)
        else:
            self._wishes[room] = wish

    def _tidy(self):                                # more than half of the lines are out of date
        with open(self._path + ".new", "wb") as file:
            for pair in self._wishes.items():
                file.write(json.dumps(pair).encode() + b"\n")
            file.flush()
            os.fsync(file.fileno())                 # the new book first, then the old one may go
        os.replace(self._path + ".new", self._path)
        self._lines = len(self._wishes)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "wishes.txt")
        book = WishBook(path)
        book.put("418", "birthday cake by six")
        book = WishBook(path)
        print("after a restart, 418:", book.get("418"))
        print("212:", book.get("212"), "| delete 212:", book.delete("212"))
        for day in range(250):
            book.put("418", f"breakfast at {day % 4 + 7}")
        with open(path, "rb") as file:
            print("lines in the file after 250 more changes:", len(file.readlines()))
```

```text
$ python3 step3.py
after a restart, 418: birthday cake by six
212: None | delete 212: False
lines in the file after 250 more changes: 51
```

Go through the seven sentences of step 2 and look where each one went. The loading is in `__init__`. The flush is gone, because the file is opened without a buffer. So is the closing. The encoding is decided inside: `json.dumps` turns a room and a wish into one line of text, such as `["418", "birthday cake by six"]`. It writes è as `\u00e8` and a line end as the two signs `\n`, so nothing in a wish can break the line. A missing wish is `None`. "One program at a time" is still there, now at the class, where people see it.

And 251 changes left only 51 lines in the file: at more than 100 lines it was tidied, twice. The count is 1 + 250 lines, minus 100 at each tidying.

**Step 4: the same answers.** Two bills can only be compared if both stores do the same. So both get 3,000 random orders, start again from their files every 500, and have to agree with a plain dictionary.

```python
def same_answers(orders):
    dice, truth = random.Random(37), {}
    with tempfile.TemporaryDirectory() as folder:
        one, two = os.path.join(folder, "one"), os.path.join(folder, "two")
        file, desk = step1.open_desk(one)
        book = WishBook(two)
        for number in range(orders):
            room, wish = str(dice.randrange(100, 160)), f"wish {number} crème"
            if dice.random() < 0.5:
                desk.put(room, wish)
                file.flush()
                book.put(room, wish)
                truth[room] = wish
            elif room in truth:
                assert desk.get(room) == book.get(room) == truth[room]
            if number % 500 == 499:                 # everybody starts again from the file
                file.close()
                file, desk = step1.open_desk(one)
                book = WishBook(two)
        file.close()
    return len(truth)
```

The lines around it print the two bills and count the signatures. They're in [`build/step4.py`](./build/step4.py).

```text
$ python3 step4.py
same answers for 60 rooms
shallow    names 12  values 12  order  3  told  7  must know 34  may know  0
deep       names  3  values  4  order  1  told  3  must know 11  may know  0
signatures that hold the wish: shallow 6 | deep 3
```

By hand for the deep one: 3 names, 4 values (a path, then a room and a wish, then a room), 1 call whose values can be swapped, 3 sentences. 3 + 4 + 1 + 3 = 11. `delete` isn't in the comparison, because the seven classes can't do it.

<a id="by-22"></a>
## `BY-22` Break It
<!-- Build Your Own |  | Three accidents that one version allows and the other one doesn't know -->
Each accident is a line that a user forgot, or a wish that nobody expected. The program `build/breakit.py` plays them with both stores. For the first one it starts a second program that dies right after `put`:

```python
import os, sys
import step1
from step3 import WishBook
if sys.argv[1] == "shallow":
    file, desk = step1.open_desk(sys.argv[2])
    desk.put("418", "birthday cake by six")        # no flush
else:
    WishBook(sys.argv[2]).put("418", "birthday cake by six")
os._exit(1)                                         # the program dies here
"""

```

```text
$ python3 breakit.py
shallow
  the program dies after put:    KeyError
  load forgotten:                KeyError
  a line end inside a wish, 418: 'no cake'
deep
  the program dies after put:    'birthday cake by six'
  load forgotten:                can't happen, there's no load
  a line end inside a wish, 418: None
the deep one's file cut at 81 places: every whole line is still there
```

- **The program dies.** With the seven classes the wish was still in the buffer, because nobody had called `flush`. The cake is never baked, and no error was shown.
- **The loading was forgotten.** The wish is in the file, and the store says that there's none.
- **A line end in a wish.** Room 212 wrote two lines, and the second one began with 418. After the restart room 418 has a wish that it never made. Where texts come from strangers, that's an attack and not an accident.

The last line of the output is a harder test. A file with two wishes is cut at every possible byte, as if the program had died there, and opened again. Every whole line must still be there, and the next `put` must work. Without the lines in `__init__` that cut off half a line, the next wish would be glued to the rest of the old one.

**What still breaks the deep one**: a power cut, and a second program with the same file. Both stand in its description. The line with `os.fsync` in `_tidy` is there for the power cut: without it the new book could still be on its way to the drive when the old one is already gone, and every wish would be at risk instead of the latest ones. On a Mac even `fsync` isn't a full promise ([`HL-18`](#hl-18)). If only the program dies while it tidies, nothing is lost: until the last step the old book is whole, and a half-written `.new` is overwritten at the next tidying. The second program is exercise 4.

<a id="by-23"></a>
## `BY-23` Exercises
<!-- Build Your Own |  | Four tasks from counting to a lock, with complete answers -->
1. **Count.** `send_mail(host, port, user, password, sender, to, subject, body, encoding, retries=3)`. A refused address is an exception, and a second call sends the mail twice. How many things must a user know? Which two decisions would you move inside first, and what's the sum afterwards?
2. **No exception.** Write `cut(text, start, end)` that returns the letters between two places and never raises. Then name a case in which that's a bad idea.
3. **Which cure?** You may either remove `WishService` and `WishDesk`, or offer `open_desk` as part of the module. Which one saves the user more? Guess, then count.
4. **Make a rule disappear.** "One program at a time" stands in the description of `WishBook`, and nobody checks it. Let the module check it.

<details><summary>Answer 1</summary>

```python
# Exercise 1: count a mail function by hand, then let the program count. Then move two decisions inside.
from step2 import count, show


def send_mail(host, port, user, password, sender, to, subject, body, encoding, retries=3): pass
def send(to, subject, body, sender=None): pass


before = count([send_mail], ["a refused address is an exception", "a second call sends the mail twice"])
after = count([send], ["a refused address is an exception", "a second call sends the mail twice"])
show("before", before)
show("after", after)
assert (before["must know"], after["must know"]) == (13, 7)
```

```text
$ python3 ex1.py
before     names  1  values  9  order  1  told  2  must know 13  may know  1
after      names  1  values  3  order  1  told  2  must know  7  may know  1
```

1 name, 9 values, 1 call whose values can be swapped, 2 sentences: 13. The server with its password and the encoding are the same for each mail of a program, so they belong into the module's own configuration, once. That takes away 5 values. The sender has a good default as well. 13 - 6 = 7. The second sentence, "sends the mail twice", stays: no wording makes it untrue. It needs a number for each mail that the server can recognize.
</details>

<details><summary>Answer 2</summary>

```python
def cut_strict(text, start, end):
    if not 0 <= start <= end <= len(text):
        raise IndexError(f"{start} to {end} in {len(text)} letters")
    return text[start:end]


def cut(text, start, end):
    """The letters of the text whose places lie from start up to, but not including, end."""
    return "".join(letter for place, letter in enumerate(text) if start <= place < end)
```

The trial is in [`build/ex2.py`](./build/ex2.py).

```text
$ python3 ex2.py
  0 to 8   strict 'birthday'   without an exception 'birthday'
  9 to 99  strict IndexError   without an exception 'cake'
 -3 to 2   strict IndexError   without an exception 'bi'
 20 to 30  strict IndexError   without an exception ''
  5 to 2   strict IndexError   without an exception ''
an amount of 1250 cut to 3 places: 125
```

The promise is worded so that there's an answer for every pair of numbers: "the letters whose places lie from start up to, but not including, end". For showing a preview that's perfect. In the last line an amount was cut to three digits, 1250 became 125, and nobody was told. Where the text is a number, an account or a name, the strict version is the right one.
</details>

<details><summary>Answer 3</summary>

```python
# Exercise 3: two cures for step 1. Which one saves the user more?
from step1 import WishDesk, WishFile, WishRepository, WishService, open_desk
from step2 import SHALLOW, SHALLOW_TOLD, count, show

show("step 1", count(SHALLOW, SHALLOW_TOLD))

without = [thing for thing in SHALLOW if thing not in (WishService, WishDesk, WishDesk.put, WishDesk.get)]
show("no layers", count(without + [WishRepository.save, WishRepository.find], SHALLOW_TOLD))

told = [rule for rule in SHALLOW_TOLD if "load" not in rule and "encoding" not in rule]
show("one door", count([open_desk, WishDesk.put, WishDesk.get, WishFile.flush, WishFile.close], told))
```

```text
$ python3 ex3.py
step 1     names 12  values 12  order  3  told  7  must know 34  may know  0
no layers  names 10  values 10  order  3  told  7  must know 30  may know  0
one door   names  5  values  4  order  1  told  5  must know 15  may know  0
```

The layers that only pass on save 4, the one door 19. That doesn't make the layers harmless: they cost the people who change the module, and this count is about those who use it.
</details>

<details><summary>Answer 4</summary>

```python
import fcntl
import os
import tempfile

from step3 import WishBook


class SafeBook(WishBook):
    def __init__(self, path):
        self._lock = open(path + ".lock", "w")      # not the book itself: _tidy puts a new file in its place
        try:
            fcntl.flock(self._lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            self._lock.close()
            raise RuntimeError("another program has this book open") from None
        super().__init__(path)
```

The trial with two programs stands below it in [`build/ex4.py`](./build/ex4.py).

```text
$ python3 ex4.py
without a lock, the second one sees: None
and afterwards the file says: None
with a lock: another program has this book open
afterwards: birthday cake by six
```

A rule in the user's head became an exception, and that's still one thing to know. The sum stays the same, and yet it's better: whoever forgets the rule now hears about it at once, instead of losing wishes later. A **lock** is a sign on a file that says "in use". `flock` asks the operating system to hang it up, and is refused as long as another program's sign hangs there. When a program ends, also by a crash, its sign is taken down. The output above shows what it prevents: the second program tidied the file by what it knew, and the cake for 418 was gone from the file itself. The lock lies on a second file, because tidying puts a new file in the place of the book, and a lock on the old one would protect nothing. This works on Mac and Linux. Windows has no `fcntl`.
</details>

The other programs lie next to this page: `ways.py`, `ways.py test`, `kinds.py`, `read_trace.py`, `put_cost.py`, `remove.py`, `bytes_run.py count` and `bytes_run.py time` (Java 22 or newer, macOS), `pgwal.py` (PostgreSQL).

# Reference
The errors, the words and the sources of this page, to look things up.

<a id="rf-24"></a>
## `RF-24` What People Get Wrong
<!-- Reference | To look something up | Eight beliefs, and what this page found instead -->
| Belief | What's true |
|---|---|
| "Small classes are good design." | Size says nothing about what a user has to know. Seven small classes asked for 34 facts, one larger class for 11 ([`MD-05`](#md-05)). |
| "More layers make a program easier to change." | Only if each layer hides something. A new value has to travel through every layer that just passes on ([`CS-07`](#cs-07)). |
| "A setting makes a module flexible." | A setting is a question to everybody. It's worth asking if users know something that the module can't ([`CS-08`](#cs-08)). |
| "The interface is the list of its methods." | The most expensive part stands in no signature: order, outcomes, limits ([`MD-04`](#md-04)). |
| "The Unix calls are deep, so use them." | They're deep for bytes. For lines of text all the gluing is left to you ([`RO-12`](#ro-12)). |
| "A deep module is slow." | Neither slow nor fast. `WishBook` was ten times slower than the seven classes, and nearly as fast with its file kept open. The price came from one decision inside, not from the small interface ([`DT-09`](#dt-09)). |
| "Deep means one big class." | It's about what the user sees. Inside there may be many parts ([`DT-09`](#dt-09)). |
| "Hide everything." | How it's done, yes. What isn't done, never ([`HL-18`](#hl-18)). |

<a id="rf-25"></a>
## `RF-25` Glossary
<!-- Reference |  | The words of this page, each in one sentence -->
| Word | Meaning |
|---|---|
| Buffer | Memory in which data waits until there's enough of it. |
| Classitis | Ousterhout's word for the habit of making classes as small as possible. |
| Deep module | Little to know, much work done. |
| Default | The value that holds when the user says nothing. |
| Encoding | The rule that turns letters into bytes. |
| Entangled methods | Methods that can only be understood by reading them together. |
| File descriptor | The small number that stands for an open file. |
| Implementation | The work inside a module. |
| Information leakage | One decision that's known in more than one module. |
| Interface | Everything that a user has to know, whether it stands in the code or not. |
| Module | A part of a program with an interface: a function, a class, a library, a service. |
| Pass-through method | A method that hands its values to another one with nearly the same signature, and does nothing else. |
| Shallow module | An interface that's large for the work behind it. |
| Temporal decomposition | Cutting a program by the order of its steps instead of by what each part has to know. |

<a id="rf-26"></a>
## `RF-26` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | John Ousterhout, "Modular Design", lecture notes of CS 190, Stanford, winter 2018 [link](https://web.stanford.edu/~ouster/cgi-bin/cs190-winter18/lecture.php?topic=modularDesign) | `read` |
| <a id="r2"></a>2 | Ken Thompson, Dennis Ritchie, *Unix Programmer's Manual*, first edition, November 3, 1971, section II, from `mount` to `write` [link](https://www.nokia.com/bell-labs/about/dennis-m-ritchie/man22.pdf). `close` stands in the [first half](https://www.nokia.com/bell-labs/about/dennis-m-ritchie/man21.pdf) | `read` |
| <a id="r3"></a>3 | Manual pages of macOS 27.3: open(2), read(2), write(2), lseek(2), close(2), fsync(2), printed on this computer with `man`. A copy on the web [link](https://keith.github.io/xcode-man-pages/fsync.2.html) | `read` |
| <a id="r4"></a>4 | Naoto Sato and others, "JEP 400: UTF-8 by Default" (Java 18) [link](https://openjdk.org/jeps/400) | `read` |
| <a id="r5"></a>5 | Inada Naoki, "PEP 686: Make UTF-8 mode default" (Python 3.15) [link](https://peps.python.org/pep-0686/) | `read` |
| <a id="r6"></a>6 | John Ousterhout, *A Philosophy of Software Design*, second edition, 2021, chapter "Design it Twice" | `lit` |
| <a id="r7"></a>7 | OpenJDK 26, `BufferedInputStream.java` [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/java.base/share/classes/java/io/BufferedInputStream.java) | `read` |
| <a id="r8"></a>8 | Linux 6.18, `fs/read_write.c`, function `vfs_read` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/fs/read_write.c) | `read` |
| <a id="r9"></a>9 | Linux 6.18, `net/socket.c`, `socket_file_ops` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/socket.c) | `read` |
| <a id="r10"></a>10 | Java 26, documentation of `FileInputStream` [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/io/FileInputStream.html) | `read` |
| <a id="r11"></a>11 | Java 26, documentation of `Scanner` [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/util/Scanner.html) | `read` |
| <a id="r12"></a>12 | Python 3.9, "Built-in Functions", `open` [link](https://docs.python.org/3.9/library/functions.html) | `read` |
| <a id="r13"></a>13 | Python 3.15, `pathlib`, `Path.unlink` [link](https://docs.python.org/3/library/pathlib.html) | `read` |
| <a id="r14"></a>14 | John Ousterhout, "Exception Handling", lecture notes of CS 190, Stanford, winter 2018 [link](https://web.stanford.edu/~ouster/cgi-bin/cs190-winter18/lecture.php?topic=exceptions) | `read` |
| <a id="r15"></a>15 | PostgreSQL 9.0, manual, "Write Ahead Log" [link](https://www.postgresql.org/docs/9.0/runtime-config-wal.html) | `read` |
| <a id="r16"></a>16 | PostgreSQL wiki, "Tuning Your PostgreSQL Server", opened on December 31, 2026 [link](https://wiki.postgresql.org/wiki/Tuning_Your_PostgreSQL_Server) | `read` |
| <a id="r17"></a>17 | Greg Smith, Tom Lane, commit `0f73aae`, "Allow the wal_buffers setting to be auto-tuned to a reasonable value", January 22, 2011 [link](https://github.com/postgres/postgres/commit/0f73aae13def660371c34c8feda6e684e6366bdb) | `read` |
| <a id="r18"></a>18 | PostgreSQL 9.1, release notes [link](https://www.postgresql.org/docs/release/9.1.0/) | `read` |
| <a id="r19"></a>19 | PostgreSQL 18, `xlog.c`, function `XLOGChooseNumBuffers` [link](https://raw.githubusercontent.com/postgres/postgres/REL_18_0/src/backend/access/transam/xlog.c) | `read` |
| <a id="r20"></a>20 | PostgreSQL 9.4, manual, "Write Ahead Log" [link](https://www.postgresql.org/docs/9.4/runtime-config-wal.html) | `read` |
| <a id="r21"></a>21 | PostgreSQL 9.5, release notes [link](https://www.postgresql.org/docs/release/9.5.0/) | `read` |
| <a id="r22"></a>22 | John Ousterhout, Robert C. Martin, "A Philosophy of Software Design vs Clean Code", held between September 2024 and February 2025, version of April 15, 2025 [link](https://raw.githubusercontent.com/johnousterhout/aposd-vs-clean-code/2ce0742228fbf850e15101f83308de2cd72144b2/README.md) | `read` |
| <a id="r23"></a>23 | Linux man-pages, fsync(2) [link](https://man7.org/linux/man-pages/man2/fsync.2.html) | `read` |
