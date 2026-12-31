<!-- HP-05.03 | deep | M -->
# Interfaces
`HP-05.03` [Low-Level Design](../../README.md) › Object-Oriented Design › Building Blocks · about 62 minutes

An interface is a list of things that you can ask for, without a word about who does them. Your phone's photo app says "keep this picture" and doesn't know whether it lands in memory, on a disk or in another country. That's why parts of a program can be replaced while everything around them stays as it is. After this page you can explain at dinner why a wedding needs a music book and not an organ, write an interface with tests that keep its promise, read the 16 bytes that make it work, and say what happens to strangers when you change it.

**Needs**: [Classes & Objects](../classes-objects/README.md). **Leads to**: [Polymorphism](../../four-pillars/polymorphism/README.md), [Interface Segregation](../../solid/interface-segregation/README.md), [Dependency Inversion](../../solid/dependency-inversion/README.md), [Adapter](../../structural-patterns/adapter/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 10 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Wedding Without an Organist</a></td><td>Why the music plays although the one who always plays is ill</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Held Note, Empty Chair & New Bell</a></td><td>Three days on which everybody follows the book and it still goes wrong</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">From Music Book to Interface</a></td><td>The same book inside a computer, its nine words, and where you used it today</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 15 minutes</td></tr>
    <!-- Interface Basics -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Interface Basics</h3>
    <h8>The parts</h8></td>
    <td nowrap><code>IF-04</code></td><td><a href="#if-04">Interface, Implementation & Caller</a></td><td>How four names, one store and one caller look in a program</td></tr>
    <tr><td nowrap><code>IF-05</code></td><td><a href="#if-05">Nominal vs Structural Typing</a></td><td>Whether a type must say that it plays by the book</td></tr>
    <tr><td nowrap><code>IF-06</code></td><td><a href="#if-06">Interface Size & Ownership</a></td><td>Why a book with one number finds nearly twice as many players, and who should write it</td></tr>
    <!-- Contracts -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Contracts</h3>
    <h8>What the names don't say</h8></td>
    <td nowrap><code>CT-07</code></td><td><a href="#ct-07">Implicit Requirements</a></td><td>Ten questions about put and list that no signature answers</td></tr>
    <tr><td nowrap><code>CT-08</code></td><td><a href="#ct-08">Contract Test Suite</a></td><td>How one set of checks tells for every store whether it keeps the promise</td></tr>
    <!-- Evolution -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Evolution</h3>
    <h8>The book changes</h8></td>
    <td nowrap><code>EV-09</code></td><td><a href="#ev-09">Adding a Method</a></td><td>Why a new method breaks every implementer, and five ways around it</td></tr>
    <tr><td nowrap><code>EV-10</code></td><td><a href="#ev-10">Single-Implementation Interfaces</a></td><td>When an interface with one implementation pays, and when it's a detour</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 24 minutes</td></tr>
    <!-- Interface Values -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Interface Values</h3>
    <h8>Sixteen bytes</h8></td>
    <td nowrap><code>IV-11</code></td><td><a href="#iv-11">Interface Values</a></td><td>What a variable of type BlobStore really holds, and how it finds put</td></tr>
    <tr><td nowrap><code>IV-12</code></td><td><a href="#iv-12">Interface Call in Slow Motion</a></td><td>put("avatar/42") from the caller to the store: seven instructions</td></tr>
    <tr><td nowrap><code>IV-13</code></td><td><a href="#iv-13">Method Tables (vtable, itable, itab)</a></td><td>Four languages, three places for the same table, and what each one costs</td></tr>
    <tr><td nowrap><code>IV-14</code></td><td><a href="#iv-14">Direct, Indirect & Inlined Calls</a></td><td>What an interface costs per call, measured, and when it matters</td></tr>
    <tr><td nowrap><code>IV-15</code></td><td><a href="#iv-15">Typed nil in Go</a></td><td>A fault that takes hours: the log says error: nil, and the program takes the way of errors</td></tr>
    <!-- Contracts in Depth -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Contracts in Depth</h3>
    <h8>Where a promise holds</h8></td>
    <td nowrap><code>WC-16</code></td><td><a href="#wc-16">Contract on the Wire</a></td><td>What put, get and list send, and three places that can keep a promise</td></tr>
    <!-- Evolution in Depth -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Evolution in Depth</h3>
    <h8>Compiled yesterday, called today</h8></td>
    <td nowrap><code>BC-17</code></td><td><a href="#bc-17">Binary Compatibility (AbstractMethodError)</a></td><td>What happens to a compiled store when its interface changes under it</td></tr>
    <tr><td nowrap><code>BC-18</code></td><td><a href="#bc-18">Optional Interfaces</a></td><td>How io.Copy asks "can you do more?", and how a wrapper silently says no</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Other people's changes</h8></td>
    <td nowrap><code>RC-19</code></td><td><a href="#rc-19">AWS SDKs & S3-Compatible Stores, January 2025</a></td><td>How a new default stopped uploads to stores that had changed nothing</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">Android removeFirst(), 2024</a></td><td>How a new method of List took over a name, and crashed apps on phones that don't have it</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 11 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Write it</h8></td>
    <td nowrap><code>BY-21</code></td><td><a href="#by-21">Three Stores</a></td><td>From one store to three, with a caller that never changes</td></tr>
    <tr><td nowrap><code>BY-22</code></td><td><a href="#by-22">One Contract</a></td><td>Twelve checks for three stores that all work, and 17 of 36 runs fail</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Two Stores That Lie</a></td><td>One breaks the promise and is caught, the other passes everything</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Exercises</a></td><td>From a missing check to a server that loses every third answer</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-25</code></td><td><a href="#rf-25">Common Mistakes</a></td><td>What people believe about interfaces, and what's true</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Glossary</a></td><td>Every term with its picture from the wedding</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A wedding, a music book, and an organist with a fever. No computer needed.

<a id="id-01"></a>
## `ID-01` Wedding Without an Organist
<!-- The Idea | A scene | Why the music plays although the one who always plays is ill -->
It's Saturday, eight in the morning. At eleven there's a wedding, and Wenzel, who plays the organ, calls with a fever. Jorinde runs the ceremony. She has never cared how an organ works. She has a book with numbered pieces, and when it's time, she calls "number 14, please", and music comes.

![A church seen from the front to the back. Benches on both sides, and above the entrance door a large golden organ on a gallery](./figures/organ.jpg)

*Figure 1: The organ stands above the entrance, behind everybody's back. Whoever sits in front hears the music and doesn't see who plays it. Photo: Uoaei1, [CC BY-SA 3.0 at](https://creativecommons.org/licenses/by-sa/3.0/at/deed.en), [source](https://commons.wikimedia.org/wiki/File:Stiftskirche_G%C3%B6ttweig_Orgel_03.JPG). Scaled down.*

So what does Jorinde need? Not an organ. **She needs somebody who can play number 14.** She finds two people who have the same book. Levent plays the accordion, but he has to leave at half past eleven. Nerea plays the trumpet and can come for the end. Neither of them has ever been in this church.

![Jorinde calls number 14. Beside her lies the music book. Three players each have their own way to number 14: Wenzel presses keys, Levent pulls the bellows, Nerea blows and presses valves](./figures/players.svg)

*Figure 2: The book says which notes. How a note is made, only the player knows, and Jorinde doesn't have to.*

At eleven the couple waits outside. Jorinde calls what she always calls: "Number 14, please." Levent looks into the book and plays it on his accordion. He has never seen an organ from the inside, and it doesn't matter. The doors open, and the couple walks in.

Look at what did *not* happen. Nobody explained to Jorinde how an accordion works. Nobody wrote a new book. **Because she only ever used the number, the player could be exchanged on the same morning.** If she had always called "Wenzel, the third key from the left", she would be without music now.

<a id="id-02"></a>
## `ID-02` Held Note, Empty Chair & New Bell
<!-- The Idea |  | Three days on which everybody follows the book and it still goes wrong -->
**The held note.** Number 14 is also played when the couple leaves. Below its last note the composer wrote: "Hold until the doors are open." Usually that takes ten seconds. Today the lock sticks.

![Three pictures. Nerea holds the last note while the couple walks to the doors. After 20 seconds the doors are still shut and she is red in the face. Then there is silence, and the couple stands before shut doors for 30 seconds](./figures/held-note.svg)

*Figure 3: Nerea played every note that's in the book. That a player needs no breath stood nowhere, because nobody had ever thought of it.*

Who made a mistake? The composer had an organ in mind, and an organ doesn't breathe: a machine blows the air. Wenzel once held this note for ten minutes. With an accordion it works as well, because Levent only turns the bellows. For Nerea it ends after 20 seconds, and the doors opened after 50. The book said *what* to play. It didn't say what the player has to be able to do. **What everybody silently expects, but nobody has written down, is found on the day of the wedding.**

So Jorinde does two things. She writes it into the book: "The note may last two minutes. Take breath as you like, but it must not go silent." And from now on every new player comes to a rehearsal on Friday. As long as the doors are shut, the note has to go on. So at the rehearsal **the doors are kept shut on purpose, for two whole minutes**, much longer than the 50 seconds of that Saturday. Nerea brings her brother and a second trumpet, and they breathe in turns until the doors open.

![Three pictures of the rehearsal. The new line stands in the book. Nerea and her brother play in turns, the doors stay shut for two minutes, and the note never stops. On Saturday Jorinde calls number 14 as always](./figures/rehearsal.svg)

*Figure 4: The rehearsal tries the hard case, not the usual one. Jorinde's call is the same as before. What changed is the player, and what the book promises.*

**The empty chair.** From her place, Jorinde can't see the gallery well. She sees a sign on a chair there. The rule is: no musician, no sign. A week later the sign says "Trumpet", so she calls "number 14, please". Nothing. The helper had put up the sign at nine, and Nerea is still stuck in traffic. **There was a sign, and nobody sat behind it.** Jorinde had asked "is there a sign?" when she wanted to know "is there somebody?"

![Three pictures. No sign and no musician: Jorinde doesn't call. A sign and Nerea on the chair: music. A sign and an empty chair: Jorinde calls, and it stays silent](./figures/empty-chair.svg)

*Figure 5: Two of the three cases are clear. The third looks like the second to somebody who only reads the sign.*

Since then the musicians put up the sign themselves, when they sit down.

![Two pictures. Nerea is on her way, the chair is empty and has no sign, and Jorinde waits. Then Nerea sits down and puts up her own sign, and Jorinde calls](./figures/own-sign.svg)

*Figure 6: Whoever isn't there can't put up a sign. So the sign means again what Jorinde takes it for.*

**The new bell.** In spring the publisher of the book writes: "The book has 50 numbers. From Easter on there's a new one, 51: ring the bell." The book is used all over the country, and most players own no bell. If the publisher simply demands it, every one of them breaks the rules of the book from Easter on. So another sentence stands below: "Whoever has no bell claps." Now everybody can play number 51 on the first day, most of them badly, and those who buy a bell play it well.

![Three pictures. The book demands a bell, and Levent has none. Then a line is added: whoever has no bell claps. Levent claps, and Nerea, who bought a bell, rings it](./figures/bell.svg)

*Figure 7: The one extra sentence is an answer for everybody who has no better one. Nobody has to buy anything by Easter.*

<a id="id-03"></a>
## `ID-03` From Music Book to Interface
<!-- The Idea |  | The same book inside a computer, its nine words, and where you used it today -->
You send your new profile picture to an app. One part of the app says "keep this under the name `avatar/42`". Another part keeps it. On the programmer's laptop that's a piece of memory, in the small version of the app a disk, and in the big one a machine in another building. The first part says the same sentence each time. The list of sentences that it may say is the **interface**.

![On the left the app, which says put avatar 42. In the middle the book with four names: put, get, delete, list. On the right three stores: memory, disk, and another computer. Today the disk is plugged in, the other two are possible](./figures/computer.svg)

*Figure 8: The wedding in a computer. The app is Jorinde, the four names are the numbers in the book, and the stores are Wenzel, Levent and Nerea. One of them sits on the chair at a time.*

| At the wedding | In the computer | In one sentence |
|---|---|---|
| The music book | **Interface** | The list of what can be asked for, without who does it or how. |
| One number in it | **Method** | One thing that can be asked for. |
| Jorinde | **Caller** | The part of the program that asks. |
| Wenzel, Levent, Nerea | **Implementation** | A part that can do everything on the list, in its own way. |
| What each player knows: this note is that valve | **Method table** | Where, for this kind of player, each method is found. |
| "It must not go silent" | **Contract** | What the players promise beyond the list. |
| The rehearsal with shut doors | **Contract test** | A program that tries whether an implementation keeps the promise. |
| No sign on the chair | **Nil** | The word of some languages for "there's nobody here". |
| "Whoever has no bell claps" | **Default method** | An answer that comes with the list, for those who have no better one. |

- **Where the picture stops being true.** A musician who can't do something says so, and a good one notices that a remark in the book makes no sense. A program does neither. If it has the four names, it's allowed to play, and whether it keeps the promise shows when it plays. Also, a player hears the hall and finds the way, while a program goes exactly where the table points.
- **Where you've met it.** Every "Share" button on a phone shows apps that its maker has never heard of. The same music app plays through the loudspeaker, a cable or wireless headphones. In both cases there's a list of what can be asked for, and whoever can do it may join in.

**In one breath**: An interface is a book of numbers that you can call, and whoever can play them may sit on the chair. So the player can change, and the caller doesn't notice. But a list of names isn't a promise yet: what isn't written down has to be written down, and tried out in the hard case, while the doors stay shut.

How does such a book look in a program, and what belongs in it?

# Level 2: How it works
The wedding is over. A guest, Ana, puts a new profile picture into a photo app. Now the app does Jorinde's job: it calls, and the stores play.

**Words of this level.** To **call** a method means to run it with given values, and the **caller** is the piece of program that does so. A **byte** is a number from 0 to 255, and every picture is a row of bytes. The **memory** of a computer forgets everything when the program ends, a **disk** doesn't. A **server** is a program on another computer that waits for questions and answers them over the network. The two talk in **HTTP**, the language of the web: a question such as `PUT` or `GET` with an address, and an answer with a number, for example 404 for "not found". A **key** is the name under which something is kept, and a **dictionary** is a simple table in memory that finds a value by its key. A **class** is a form from which a program makes objects, with the methods that belong to it. **Type** is the general word for what kind a value is: a number, a text, or an object of a certain class. Java, Go, Rust, C++ and C# are programming languages like Python. A **compiler** turns the text of a program into instructions for the processor and refuses text that breaks the rules of the language. An **exception** is how a program says "that didn't work": the call ends, and the caller gets an error instead of an answer. The **signature** of a method is its name, the kinds of values that it takes, and the kind that it gives back.

![Ana's phone sends a picture to the app. The app calls put on BlobStore. Behind it are MemoryStore for tests, DiskStore for one computer, and HttpStore, which passes the call to a server](./figures/system.svg)

*Figure 9: The app has one line to the right, and it ends at the interface. Which store stands behind it is decided once, when the program starts.*

One picture on its way, with the store on the disk:

1. Ana picks a picture. The phone sends 18,000 bytes to the app.
2. When the app started, it read in its configuration "use the disk", made a `DiskStore` and kept it as "the store".
3. The app calls `store.put("avatar/42", picture)`. It knows the four names, not the disk.
4. The computer looks up what `put` means for *this* store, and jumps there.
5. `DiskStore.put` writes a file. In `HttpStore` the same call would send a message over the network.
6. The call returns. The app answers the phone: "saved".

Steps 3 and 4 are this page.

## Reference store
| Parameter | Value | Origin |
|---|---|---|
| Interface | `BlobStore`. A **blob** is a row of bytes that the store doesn't look into | set |
| Its methods | `put(key, data)`, `get(key)`, `delete(key)`, `list()` | set |
| Implementations | `MemoryStore`, `DiskStore`, `HttpStore` | set |
| The example | `put("avatar/42", ...)` with 18,000 bytes | set |
| Key | text of 1 to 1,024 bytes. That's also the limit of S3, Amazon's large store for files [[1]](#r1) | set |
| Largest blob | 1,000,000 bytes | set |
| `list()` | all keys, sorted | set |
| Missing key | `get` raises `KeyError`, `delete` does nothing | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="if-04"></a>
## `IF-04` Interface, Implementation & Caller
<!-- Interface Basics | The parts | How four names, one store and one caller look in a program -->
The book, one player and Jorinde fit on one page. In Python the book is a class as well, but its methods only have a name and no instructions. The mark `@abstractmethod` above a method means: whoever wants to be a `BlobStore` has to bring this one. `class MemoryStore(BlobStore)` says "I play by this book".

```python
# Step 1: four names on a sheet, one player, and a caller that knows only the sheet.
from abc import ABC, abstractmethod

class BlobStore(ABC):
    @abstractmethod
    def put(self, key, data): "Keep these bytes under this name."
    @abstractmethod
    def get(self, key): "Give me the bytes with this name."
    @abstractmethod
    def delete(self, key): "Forget this name."
    @abstractmethod
    def list(self): "Which names are there?"

class MemoryStore(BlobStore):
    def __init__(self): self.blobs = {}
    def put(self, key, data): self.blobs[key] = data
    def get(self, key): return self.blobs[key]
    def delete(self, key): self.blobs.pop(key, None)
    def list(self): return list(self.blobs)

def save_avatar(store, user, picture):          # the caller: no word about where the bytes go
    store.put(f"avatar-{user}", picture)
    return len(store.get(f"avatar-{user}"))

if __name__ == "__main__":
    print("MemoryStore:", save_avatar(MemoryStore(), 42, bytes(18_000)), "bytes came back")
    try:
        BlobStore()
    except TypeError:
        print("BlobStore: refused, a sheet can't play")
```

```text
$ python3 step1.py
MemoryStore: 18000 bytes came back
BlobStore: refused, a sheet can't play
```

- **The caller names no store.** `save_avatar` gets one handed in. If it said `MemoryStore()` inside, it would be tied to it, like a Jorinde who always calls Wenzel. Handing in what a function needs is called [dependency injection](../../coupling-cohesion/dependency-injection/README.md).
- **One place decides.** Somewhere the program has to say `MemoryStore()` or `DiskStore(...)`. Keep that in one spot, at the start.
- **An interface can't be made into an object.** It has nothing that could run, so `BlobStore()` ends in an error. The same happens to a store that forgot `delete`: Python notices when the store is made, Java already when it's compiled.
- **A name costs nothing until somebody uses it.** Four stores need four times the work, one caller needs none. That's the bargain: the work moves to the side of the players.

<a id="if-05"></a>
## `IF-05` Nominal vs Structural Typing
<!-- Interface Basics |  | Whether a type must say that it plays by the book -->
Does a player have to sign that they play by this book, or is it enough that they can play all its numbers? Languages answer differently, and it decides who can make whom fit.

| | Nominal: "I sign" | Structural: "I can do it" |
|---|---|---|
| Rule | the type names the interface: `class DiskStore implements BlobStore` | the type has all methods, that's enough |
| Languages | Java, C#, Swift, Kotlin; Rust with `impl BlobStore for DiskStore`; Python with a base class, as in step 1 | Go, TypeScript [[2]](#r2), Python with `typing.Protocol` [[3]](#r3) |
| Who can connect the two | Java, C#, Kotlin: only the author of the type, in the line where the class begins [[36]](#r36). Rust: also the author of the interface [[35]](#r35). Swift: anybody, but since 6.0 it warns if neither of the two is yours [[33]](#r33) | nobody has to: it fits by itself, also between two strangers |
| A type from a stranger | Java, C#, Kotlin: needs a wrapper, an [adapter](../../structural-patterns/adapter/README.md). Rust, Swift: you can declare for it that it fits your own interface | fits if its names and signatures happen to fit |
| Fits by accident | hardly possible | possible: a `Cowboy` and a `Shape` both have `draw()` |
| The compiler reports a missing method | at the type | in Go at the place where the type is used as this interface |

- **Take the nominal way** if the promise is more than the signatures, and somebody should confirm that they've read it.
- **Take the structural way** if you want a small interface over types that others wrote, such as "anything with `read`".
- **Neither checks the promise.** Signing the book doesn't give Nerea more breath. Both ways compare names and types, nothing else.

<a id="if-06"></a>
## `IF-06` Interface Size & Ownership
<!-- Interface Basics |  | Why a book with one number finds nearly twice as many players, and who should write it -->
The more numbers a book has, the fewer people can play all of it. This can be counted. Python's own library has many classes that are used like files. How many of them can stand in for each other, if the interface asks for one method, then two, then more?

![A graph with six dots. With one method 43 classes fit, with two 36, with three 30, with five 25, with seven 23 and with ten methods 22](./figures/methods.svg)

*Figure 10: Whoever only asks for `read` can choose among nearly twice as many classes as somebody who asks for ten methods. Counted by [methods.py](methods.py) in Python 3.15.*

```text
$ python3 methods.py
Python 3.15, 325 classes from 29 modules
 1 methods, + read                       43 classes fit
 2 methods, + close                      36 classes fit
 3 methods, + write                      30 classes fit
 5 methods, + seek, tell                 25 classes fit
 7 methods, + readline, flush            23 classes fit
10 methods, + truncate, fileno, isatty   22 classes fit
```

- **Ask for what you use.** A function that only reads takes something with `read`. The proverb of the Go community says it so: "The bigger the interface, the weaker the abstraction" [[4]](#r4). Splitting a large interface by its users is [Interface Segregation](../../solid/interface-segregation/README.md).
- **Large interfaces teach people to lie.** `BufferedReader`, Python's class for reading files, is counted in every row although it can't write. It has a method `write`, inherited from the common base class, and calling it raises `UnsupportedOperation` [[5]](#r5). The name is there, the promise isn't.
- **Who owns the interface?** The advice for Go: it "generally" belongs to the code that uses it, and not to the one that implements it [[6]](#r6). The user knows which two of the twenty methods they need. With structural typing the user can write the interface even after the types exist. With signatures the user can own it as well: their own stores sign it, as `MemoryStore` does above, and a stranger's class gets an adapter. That's the idea of [Dependency Inversion](../../solid/dependency-inversion/README.md). A library publishes the interface itself if it wants others to plug something in.
- **If several teams implement it**, somebody has to own the text of the promise and its tests, and answer when a team asks "may I return them unsorted?" Without an owner, the first implementation becomes the rule, with all its accidents.

<a id="ct-07"></a>
## `CT-07` Implicit Requirements
<!-- Contracts | What the names don't say | Ten questions about put and list that no signature answers -->
Nerea's missing breath has a name in software: a requirement that everybody relies on and nobody wrote down. `put(key, data)` looks complete. Then somebody writes the second store, and the questions start. Together, the answers are the **contract**.

| Question | Our answer | What happens without one |
|---|---|---|
| Which keys are allowed? | 1 to 1,024 bytes, every character | `avatar/42` is a folder on a disk, and `../42` leads out of it |
| Is an empty blob a blob? | yes, and it isn't "missing" | a cleared note comes back as "not found" |
| What does `get` say about a missing key? | `KeyError` | one store raises an error, one gives `None`, one `FileNotFoundError` |
| Is `delete` of a missing key an error? | no | trying again after a lost answer fails |
| When is a `put` visible? | when it returns, to every caller | the old picture comes back for a minute |
| In which order does `list` answer? | sorted by key | callers get used to the order of the first store |
| Who owns the bytes after `put`? | the caller. The store made a copy | the caller reuses its buffer, and the stored picture changes |
| May two callers come at once? | not promised | both read, both write, and one change is lost ([Race Conditions](../../concurrency-basics/race-conditions-critical-sections/README.md)) |
| Can a `put` be half done? | no: the old blob or the new one | a reader gets half a picture |
| Does it survive a power cut? | not promised | somebody believes it does |

- **"Not promised" is an answer, too.** It tells the caller to take care of it. What's dangerous is an empty line.
- **Errors belong to the interface.** If `DiskStore` lets a `FileNotFoundError` through, callers catch it, and from then on they depend on the disk.
- **What isn't promised gets used all the same.** With enough callers, somebody relies on everything that can be observed. That's known as Hyrum's law ([Backward Compatibility](../../../apis-backend/contract-design/backward-compatibility/README.md)). For the order of `list` the honest choice is to promise it or to shuffle it on purpose.

<a id="ct-08"></a>
## `CT-08` Contract Test Suite
<!-- Contracts |  | How one set of checks tells for every store whether it keeps the promise -->
The rehearsal with shut doors is a program, too. It knows only the interface, so it runs against every store that exists, and against those that somebody will write next year.

![Twelve checks in a box in the middle. Arrows lead from it to MemoryStore, DiskStore and HttpStore. Each store gets the same questions](./figures/suite.svg)

*Figure 11: The checks belong to the interface, not to a store. A new store is finished when it passes them.*

- **It asks about the hard cases**: the key with a slash, the empty blob, the second `delete`. Seven of the ten lines above have a check. The two with "not promised" have none, and "half done" would need a program that dies in the middle. The limits aren't tested either: a store that takes an empty key, or cuts a key after 1,000 bytes, passes all twelve. Exercise 3 adds two checks for that.
- **It plays random rows of calls.** A plain dictionary answers each call as well, and the two are compared. That finds combinations that nobody thought of.
- **It runs against the real thing.** Programs are often tested with `MemoryStore`, because it's fast. That's only worth something if `MemoryStore` passes the same checks as the store in production. Otherwise you test against a player who never has to breathe.
- **It proves the presence of mistakes, not their absence.** A store can pass all checks and still break something that nobody asked about. `BY-23` has one.

You write such a suite in `BY-22`: three stores that all "work" fail 17 of 36 checks. When the two sides are different companies or teams, that's a subject of its own: [Contract Tests](../../../engineering-craft/test-levels/contract-tests/README.md).

<a id="ev-09"></a>
## `EV-09` Adding a Method
<!-- Evolution | The book changes | Why a new method breaks every implementer, and five ways around it -->
A new number for all players is easy to print and hard to live with. For the **implementers** a new method is a demand. For the **callers** it's nearly always harmless, since nobody calls it yet. The exceptions are a name that callers already use for something else (`RC-20`), and a caller that's newer than the interface it meets (`BC-17`). So first count who is outside: with three stores in your own project you change all four files in one afternoon. With ten thousand strangers you can't.

| Way | At the wedding | Stores that exist | Take it when |
|---|---|---|---|
| Just add it | everybody needs a bell | don't compile any more | you own all of them |
| **Default method** | whoever has no bell claps | keep working, maybe slowly | the new method can be made out of the old ones |
| **Optional interface** | a second, small book for those with a bell | keep working. The caller asks "can you?" | only some can do it, or some do it much better |
| Second version, `BlobStoreV2` | a new book beside the old one | keep working | the meaning of old methods changes |
| Don't add it: a function beside it | Jorinde hums it herself | don't notice | no store could do it better |

```java
interface BlobStore {
    void put(String key, byte[] data);
    byte[] get(String key);
    default void copy(String from, String to) {    // clapping: two trips, but every store can do it
        put(to, get(from));
    }
}
```

- **Java got this in version 8 for a reason of its own.** Its lists, sets and maps were interfaces that programs all over the world implemented. The designers wanted to add methods such as `forEach`. Their paper starts with the problem: once published, an interface can't get new methods without breaking existing implementations [[7]](#r7). Default methods came with Java 8 [[8]](#r8), and `Iterable.forEach` is one of them [[9]](#r9).
- **A default can be wrong.** `copy` from above isn't one step: another caller can delete `from` in between. If the promise says "all at once", there's no honest default.
- **Removing a method is the opposite.** It's harmless for the implementers, and it breaks the callers. Then callers first have to move away ([Expand & Contract](../../../system-design/system-evolution/expand-contract/README.md)).

What exactly breaks, and when, is in `BC-17`.

<a id="ev-10"></a>
## `EV-10` Single-Implementation Interfaces
<!-- Evolution |  | When an interface with one implementation pays, and when it's a detour -->
If only Wenzel ever plays, a book with "whoever can play it" is paper. Many programs have a `UserService` with one `UserServiceImpl` and nothing else, and every reader has to jump through one more file.

| Pays | Is a detour |
|---|---|
| there's a second one already, also if it's a fake for tests that takes the place of a slow network | "maybe we'll need another one some day" |
| the thing behind it is slow, costs money or belongs to somebody else | a calculation without memory: call the function |
| two teams want to work at the same time, and agree first on what one may ask of the other | both sides are changed by the same person in the same commit |
| strangers will implement it, as with the extensions of a browser | the interface copies every method of the one class |

- **An interface that's drawn from one example fits one example.** With only a disk in mind, somebody adds `folder()`, and `HttpStore` can't answer. The second implementation shows what was really common, so it's often cheaper to wait for it. In a private program an interface can be added later. In a published library it can't always.
- **Changing the vendor isn't free either.** An interface makes the calls the same. It doesn't move 40 terabytes, nor the permissions ([Vendor Lock-In & Portability](../../../cloud/cloud-models/vendor-lock-in-portability/README.md)).

So the caller says `put` and the right store answers. But the instruction in the program is always the same one. How does the processor know where to jump?

# Level 3: Under the hood
The two words behind `store`, one call instruction by instruction, and what changes in a compiled program when somebody edits the interface. Then two months in which a new method and a new default stopped other people's programs.

**Words of this level.** An **address** is the number of a place in memory. A **pointer** is a value that holds one. A **word** has 8 bytes here, the size of an address. **Hexadecimal** writes a byte with two characters, 0 to 9 and a to f, so `1c` is 28. A **register** (`x0`, `x1`, ...) is one of the few places inside the processor that hold a value while it's being used. A **cycle** is the processor's smallest step. **Binary**: the compiled form of a program, which exists without its text. **vtable**, **itable** and **itab** are three names for tables with the addresses of methods.

## Reference machine
| Parameter | Value | Origin |
|---|---|---|
| Computer | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns | the computer used |
| Programs | clang with `-O2`, Java 26, Python 3.15 | the computer used |
| Go | version 1.27.0, not installed here. Its lines are quoted, and its two words are rebuilt in C | source code |
| Load from the nearest cache | 4 cycles | typ |
| Byte order | the smallest part first (**little endian**) | the computer used |

<a id="iv-11"></a>
## `IV-11` Interface Values
<!-- Interface Values | Sixteen bytes | What a variable of type BlobStore really holds, and how it finds put -->
On the chair in the church there are two things to see: the sign, and the person. A variable that can hold "any store" has the same two parts. The first word says **what kind** it is, the second says **which one**.

In Go, both words lie side by side, 16 bytes in all. The first points to a table, the **itab**, that was made for one pair: this interface and this type. It holds the addresses of the type's methods, sorted by name [[10]](#r10)[[11]](#r11). This is the same layout, rebuilt in C, with the four methods of our store:

```c
// The two words of an interface value, rebuilt in C after Go's internal/abi/iface.go (go1.27.0).
// The order of the methods is Go's: sorted by name.
#include <stddef.h>
#include <stdint.h>
typedef struct { const void *bytes; long len; } Bytes;
typedef struct {
    const char *inter, *type;                  // which interface, which kind of store
    uint32_t hash, unused;
    void  (*delete)(void *self, const char *key);
    Bytes (*get)(void *self, const char *key);
    long  (*list)(void *self);
    void  (*put)(void *self, const char *key, Bytes data);
} Table;
typedef struct { const Table *table; void *data; } BlobStore;       // 16 bytes: what kind, and which one

void save_avatar(const BlobStore *app, Bytes picture) {              // app: the place where the program keeps its store
    app->table->put(app->data, "avatar/42", picture);
}
```

```text
$ python3 iface.py
one value 16 bytes, one table 56 bytes, put at offset 48
memory    00 01 00 00 70 00 00 00 | 00 10 00 00 70 00 00 00   is it nil? no
nil       00 00 00 00 00 00 00 00 | 00 00 00 00 00 00 00 00   is it nil? yes
typed nil 00 02 00 00 70 00 00 00 | 00 00 00 00 00 00 00 00   is it nil? no
save_avatar(memory)
  MemoryStore.put ran: avatar/42, 18000 bytes
save_avatar(typed nil)
  DiskStore.put ran, but there is no store: self is 0
```

![Three rows of 16 bytes each. The store in memory has a table address and a data address. Nil has zeros in both words. The typed nil has the address of the table for DiskStore and zeros in the second word](./figures/words.svg)

*Figure 12: Sign and person. The third row has a sign and nobody behind it. The values are those of the output above, the first byte is the smallest part of the address.*

- **How to read it**: `00 01 00 00 70` starts with the smallest part, so the table lies at address `0x7000000100`. The second word is `0x7000001000`, where the store itself begins.
- **56 bytes for a table** (**calc**): 8 for the interface, 8 for the type, 4 for a hash of the type and 4 unused, then 4 methods of 8 bytes. `put` comes last by name, so it stands at 24 + 3 × 8 = 48.
- **One table per pair, not per store.** A million values with a `*DiskStore` inside share one. The values themselves take 16 bytes each instead of 8 for a plain pointer, 16 MB against 8 MB for a million (**calc**).
- **The second word is always a pointer.** If you put a plain value into an interface instead of a pointer, Go has to put a copy of it somewhere and point there. The function for it, `convT`, asks for new memory on the heap [[11]](#r11). The compiler and the runtime avoid that in some cases, but in a tight loop it can cost more than the call.
- **Who fills the table?** If the types are first met at run time, for example through "is this thing a `BlobStore`?", the runtime does it. Both lists of methods are sorted, so it walks through them side by side once, and then keeps the result, also the answer "doesn't fit", in a hash table that starts with 512 entries [[11]](#r11).

Sources: [[10]](#r10)[[11]](#r11). Programs: [iface.py](iface.py), [iface.c](iface.c), [compiler.py](compiler.py).

<a id="iv-12"></a>
## `IV-12` Interface Call in Slow Motion
<!-- Interface Values |  | put("avatar/42") from the caller to the store: seven instructions -->
Jorinde looks at the sign, knows what this kind of player does for number 14, and nods to the person on the chair. The processor does the same in seven instructions. `x0` says where the app keeps its store.

```text
$ python3 iface.py code
 0.0 ns    0  mov  x3, x2
 0.4 ns    4  mov  x2, x1
 0.8 ns    8  ldp  x8, x0, [x0]
 2.5 ns   12  ldr  x4, [x8, #0x30]
 4.1 ns   16  adrp x1, 0x0
 4.5 ns   20  add  x1, x1, #0x0
 4.9 ns   24  br   x4
 5.3 ns  put begins, after 13 cycles
```

![Slow motion of one call. On the left the app's two words, in the middle the table of MemoryStore with delete, get, list and put, on the right the three stores. First both words are loaded, then the address of put, then the processor jumps into MemoryStore. With another pair of words the same instructions end in DiskStore or HttpStore](./figures/call.svg)

*Figure 13: No instruction names a store. Which one runs is decided by the two words, and the last two steps show the same code with another pair of words.*

| Time | Instruction | What happens | In the church |
|---:|---|---|---|
| 0.0 ns | `mov`, `mov` | the picture (address and length) moves to where `put` expects it | |
| 0.8 ns | `ldp x8, x0, [x0]` | both words at once: `x8` = table, `x0` = the store | look at sign and person |
| 2.5 ns | `ldr x4, [x8, #0x30]` | the address of `put`, at offset 48 of the table | number 14 is "these valves" |
| 4.1 ns | `adrp`, `add` | `x1` = the address of the text `avatar/42` | |
| 4.9 ns | `br x4` | jump to the address in `x4` | "number 14, please" |
| 5.3 ns | | the first instruction of `MemoryStore.put`, with `x0` as `self` | music |

By hand: 5 instructions of 1 cycle and 2 loads of 4 cycles are 13 cycles, × 0.41 ns = 5.3 ns (**calc**). That's a model in which one instruction waits for the other. A real processor works on several at once, and it guesses the jump before the address has arrived. What's left of the 5.3 ns is in `IV-14`.

- **The second word becomes `self`.** The caller hands it over without ever looking at it. That's also why a call on an empty chair can start at all (`IV-15`).
- **`0x30` is fixed when the caller is compiled.** The caller has no name `put` any more, only "the entry at 48". If somebody changes the order of the methods, old callers read the wrong entry (`BC-17`).

<a id="iv-13"></a>
## `IV-13` Method Tables (vtable, itable, itab)
<!-- Interface Values |  | Four languages, three places for the same table, and what each one costs -->
Every language needs the way from "this thing" to "its `put`". The question is only who carries the sign: the chair, or the player.

![Three ways to the same method. In C++ the object begins with a pointer to the table of its class. In Go and Rust the variable carries the pointer to the table beside the pointer to the object. In Java the object's header leads to the class, and there the table for the interface has to be found first](./figures/tables.svg)

*Figure 14: The address of `put` stands in a table in each of them. What differs is where the pointer to the table lies, and so who pays for it.*

| | Where the pointer to the table is | Price | Good to know |
|---|---|---|---|
| C++ | in each object, 8 bytes at its start | every object is larger, also if nobody uses the interface | the compiler orders the entries as they're declared [[13]](#r13) |
| Rust, Go | in each variable of the interface type, beside the data pointer [[10]](#r10)[[12]](#r12) | the variable has 16 bytes instead of 8 | a type can get new interfaces later, the objects stay as they are |
| Java | the object's header names the class. The class has a list of its interfaces with one table each [[14]](#r14) | the right interface has to be found in the list first | HotSpot, Java's usual runtime, skips the search at a call that always meets the same class: it remembers the first one there. When a second class comes, it searches again [[34]](#r34) |
| Python | nowhere: each call looks up the name `put` in the object and its classes | a search by name | that's why any object with a `put` will do |

A class with five interfaces shows the difference. In C++ an object usually has several such pointers, one per base class with virtual methods: with two bases and no data of its own it takes 16 bytes here instead of 8, which [slots.cpp](slots.cpp) checks. In Go it has none, and a new table appears only when somebody uses the type through that interface.

<a id="iv-14"></a>
## `IV-14` Direct, Indirect & Inlined Calls
<!-- Interface Values |  | What an interface costs per call, measured, and when it matters -->
An interface has the name of being slow. So here's the shortest possible method, one addition, called in five ways, and for comparison a copy of one 18,000-byte picture.

```text
$ python3 bench.py
one addition        0.41 ns
inlined away        0.41 ns
direct call         1.23 ns
through a table     1.23 ns
3 kinds, sorted     1.23 ns
3 kinds, mixed      8.11 ns
copy of 18 KB     255.00 ns
put, MemoryStore     2.2 us in the middle, 6 us for 1 in 100
put, DiskStore     506.8 us in the middle, 1522 us for 1 in 100
put, HttpStore     227.9 us in the middle, 566 us for 1 in 100
```

![Bars in nanoseconds per call. Inlined 0.41, direct 1.23, through a table 1.23, three kinds in blocks 1.23, three kinds in random order 8.1](./figures/calls.svg)

*Figure 15: The table itself costs nothing that can be measured here. A jump that can't be guessed does. Measured by [bench.py](bench.py) and [bench.c](bench.c).*

- **Direct and through a table are a tie** at 1.23 ns, 3 cycles. The load of the address runs beside the other work, and the processor guesses the target from last time, so nobody waits for the table.
- **Not calling at all is faster still.** If the compiler knows the target, it can put the body right into the caller ([Inlining](../../../languages-compilers/compiler-optimization/inlining-escape-analysis/README.md)). One addition is left, 1 cycle. Behind an interface it often can't, and that's the real price in tight loops.
- **Three kinds in random order cost 8.11 ns.** The control run right above it has the same three kinds, the same tables and the same memory, only sorted by kind, and takes 1.23 ns. So it's the order that costs: the guess is often wrong, and the work that was started has to be thrown away.
- **For a store it doesn't matter.** Copying the picture takes 255 ns, 200 times the call. A whole `put` in Python took 2.2 µs in memory, 506 on the disk (without waiting until it's safe from a power cut) and 227 to a server on the same computer. The disk took longer than the server in every run of this version, because that server keeps its pictures in memory, while `DiskStore` makes a new file each time and renames it. The absolute times change a lot from run to run. All three are far above the one nanosecond of the call.
- **Rule**: put the interface around work that takes microseconds, not around a single addition in a loop over a million numbers. There, hand over the whole row: `add_all(numbers)` is one call.

<a id="iv-15"></a>
## `IV-15` Typed nil in Go
<!-- Interface Values |  | A fault that takes hours: the log says error: nil, and the program takes the way of errors -->
The chair has a sign, and nobody sits on it. In Go this looks as follows. The lines are from the project's own list of questions [[15]](#r15), shortened, and weren't run here:

```go
func returnsError() error {
	var p *MyError = nil
	if bad() {
		p = ErrBad
	}
	return p // Will always return a non-nil error.
}
```

`error` is an interface with one method, and nil means "nothing went wrong". `p` is a plain pointer and nil. But `return p` turns it into an interface value and fills in both words: the kind is `*MyError`, the pointer is 0. An interface value is nil only if **both words** are empty [[15]](#r15), and the first one isn't. So `if err != nil` says yes, and the program handles an error that never happened.

**Why it takes hours**: the log makes it worse. When Go prints a value and its method stumbles over the nil pointer, the print function catches that and writes `<nil>` [[16]](#r16). So the line reads `error: <nil>`, right inside the branch that only runs if the error is *not* nil. Whoever reads it suspects everything except the word `return`.

| Where it comes from | Cure |
|---|---|
| a function has a variable of the plain type and returns it as an interface | `return nil` by hand on the good way, and declare the variable as `error` |
| a constructor gives back `*DiskStore`, and nil if the folder is missing. It's put into a field of type `BlobStore` | give back the error and stop there. Only fill the field after the check |
| `if store == nil` as a protection | it asks for the sign, not for the player. Check before the pointer becomes an interface value |

In our C program the last call shows the other half: `put` really starts, with a `self` of 0. If the method only touches fields after a check, all is well. If not, the program crashes inside the store, far from the line that caused it.

**Other languages** have one reference and no second word, so in Java, C# and Python "nobody" has no kind, and this trap doesn't exist there. In Rust a `&dyn BlobStore` can never be empty. "Maybe none" is a type of its own, `Option`, and the compiler demands the check.

<a id="wc-16"></a>
## `WC-16` Contract on the Wire
<!-- Contracts in Depth | Where a promise holds | What put, get and list send, and three places that can keep a promise -->
`HttpStore` plays by the same book, but its music comes out of another building. This is what goes through the cable, written down by a small program between the two. `>` is the question, `<` the answer.

```text
$ python3 wire.py
> PUT /avatar%2F42 HTTP/1.1
> Host: 127.0.0.1:...
> Accept-Encoding: identity
> Content-Length: 18000
> [an empty line, then 18,000 bytes]
< HTTP/1.1 204 No Content
< Server: ...
< Date: ...
< [an empty line, then 0 bytes]

> GET / HTTP/1.1
> Host: 127.0.0.1:...
> Accept-Encoding: identity
> [an empty line, then 0 bytes]
< HTTP/1.1 200 OK
< Server: ...
< Date: ...
< Content-Length: 13
< [an empty line, then 13 bytes] ["avatar/42"]
list gives ['avatar/42']

> GET /avatar%2F43 HTTP/1.1
> Host: 127.0.0.1:...
> Accept-Encoding: identity
> [an empty line, then 0 bytes]
< HTTP/1.1 404 Not Found
< Server: ...
< Date: ...
< Content-Length: 0
< [an empty line, then 0 bytes]
get gives a KeyError
```

| Bytes | Which line of the contract it carries |
|---|---|
| `PUT /avatar%2F42` | the slash of the key travels as `%2F`, its number in hexadecimal. A plain `/` would look like a folder to everybody on the way |
| `Content-Length: 18000` | how many bytes belong to the picture. If the line breaks earlier, the server sees that it's cut, and keeps the old one |
| `204 No Content` | done, and there's nothing to tell. `put` returns |
| `200` with `Content-Length: 0` | would be an empty blob |
| `404 Not Found` | no such key. The first version of our store took both for "nothing there", and so a cleared note was "missing" |

**The network adds an answer that no disk gives: silence.** If the connection breaks after the `PUT` was sent, or no answer comes in time, nobody knows whether it was done. An interface that was designed for memory has no word for that. Ours says: a `ConnectionError` means "maybe". Calling again is safe as long as nobody else writes the same key in between, because the same `put` twice leaves the same picture. If Ben wrote in between, Ana's repeated `put` covers his. HTTP promises just this for `PUT` and `DELETE` and calls it idempotent [[17]](#r17). More in [Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md).

So where can a promise be kept? At three places, and they catch different people:

![A round white power socket. The upper right hole is round, the upper left one is a narrow rectangle, and the third below has a flat edge](./figures/hospital-socket.jpg)

*Figure 16: A Danish socket for hospital equipment. Its left hole is rectangular, so that Europlugs don't get in: here the shape itself keeps the promise. Photo: RadioOnion, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:DanishHospitalSocket.png). Scaled down.*

| Place | Like | Catches | Doesn't catch |
|---|---|---|---|
| **The type** | the socket: the wrong plug doesn't go in | wrong use, before the program runs. A `Key` that can only be made from 1 to 1,024 bytes never has to be checked again | whatever types can't say: "sorted", "visible at once" |
| **A check at the door** | a guard | wrong values from everybody, also from strangers who don't use our class. The server refuses more than 1,000,000 bytes with `413` | wrong behavior behind the door |
| **The contract tests** | the rehearsal | stores that break the promise | callers that do, and cases that nobody tried |

Put as much as possible into the first place, and check at every door behind which strangers stand.

<a id="bc-17"></a>
## `BC-17` Binary Compatibility (AbstractMethodError)
<!-- Evolution in Depth | Compiled yesterday, called today | What happens to a compiled store when its interface changes under it -->
The musicians have last year's book at home. What happens if Jorinde calls from the new one? In software this is everyday life: a library is compiled in one year and runs beside parts from the next. [evolve.py](evolve.py) plays it with the real compiler and the real Java 26. A store is compiled against the old `BlobStore`. Then the interface changes, and the old store runs without being compiled again.

```text
$ python3 evolve.py
What changed                Old store, not compiled again               Compile it again
nothing                     put works, delete works                     ok
new method, no body         put works, AbstractMethodError              error
new method with default     put works, copy works                       ok
the same default in two     put works, IncompatibleClassChangeError     error
delete removed              put works, NoSuchMethodError                ok
delete returns boolean      put works, AbstractMethodError              error
caller newer than the rest  put works, NoSuchMethodError                ok
```

- **Loading never fails here, calling does.** Java lets the store in although a method is missing. By the language's rules, adding a method to an interface keeps old binaries compatible [[18]](#r18). The surprise comes at the first call, maybe months later.
- **`AbstractMethodError`**: the new name leads to an entry without content. A changed return type gives the same, since for the runtime `boolean delete` is another method than `void delete` [[19]](#r19).
- **A default method cures it**, for old binaries and for old source code.
- **Except when two defaults meet.** The store implements `BlobStore` and `Backup`, and both bring a `copy`. The runtime doesn't choose for you: `IncompatibleClassChangeError` [[19]](#r19), and the compiler refuses as well. The author of the store has to write their own `copy`, although they changed nothing.
- **The last row is the other direction**: the caller knows a method that the interface at run time doesn't have. That's the Android case below. The store compiles in the row `delete removed` only because it doesn't say `@Override`. With this mark, the compiler would report the method that overrides nothing.

**C++ has no names left at run time, only places.** So a wrong place isn't an error, it's another method. Here `copy` was added between `put` and `get`, and only the caller was compiled again:

```text
$ python3 slots.py
caller says put:  ran put avatar/42
caller says copy: ran get avatar/42
caller says get:  ran remove avatar/42
```

![Two tables side by side. The caller expects put, copy, get, remove. The old store has put, get, remove. So copy hits get, and get hits remove](./figures/slots.svg)

*Figure 17: The new caller asks for entry 3 and means `get`. In the store's old table, entry 3 is `remove`.*

Reading a picture deleted it, and nothing reported an error. By the rules of C++ this is [undefined behavior](../../../languages-compilers/compiler-optimization/undefined-behavior/README.md), so another compiler may do something else. The common convention for C++ on Linux and macOS orders the entries as they're declared [[13]](#r13). That's why libraries with a C++ interface never add in the middle. A new method at the end keeps old callers alive, but an old store has no entry there, and a new caller would read what lies behind its table. If others write the stores, what's left is a new interface, or compiling everything again. Go builds its tables from names, and all parts of a program are normally compiled together, so this can't happen there in the same way.

<a id="bc-18"></a>
## `BC-18` Optional Interfaces
<!-- Evolution in Depth |  | How io.Copy asks "can you do more?", and how a wrapper silently says no -->
Some players own a bell. Instead of demanding one from all, Jorinde can ask: "Do you happen to have a bell?" If so, she uses it, and if not, she does it the usual way.

Go's `io.Copy` is the best-known example. It moves bytes from any `Reader` to any `Writer`, each an interface with one method. Before it takes its own buffer of 32 KB, it asks both sides [[20]](#r20) (Go 1.27.0, shortened, not run here):

```go
// If the reader has a WriteTo method, use it to do the copy.
if wt, ok := src.(WriterTo); ok {
	return wt.WriteTo(dst)
}
// Similarly, if the writer has a ReadFrom method, use it to do the copy.
if rf, ok := dst.(ReaderFrom); ok {
	return rf.ReadFrom(src)
}
```

- **What it's good for**: nobody had to change, and those who can do better get the chance.
- **The trap is the wrapper.** Somebody puts a counter around a reader. The wrapper has `Read` and passes it on. It has no `WriteTo`, so the question is now answered with "no", although the reader inside could do it. Nothing breaks. It's only slower, or a feature is gone.
- **And nobody sees the question.** It isn't in the signature. Go's own web library extended its `ResponseWriter` with optional interfaces for years. When version 1.20 introduced a normal type for it, the release notes called them "not discoverable and clumsy to use" [[21]](#r21).
- **So**: optional interfaces for a faster way to the same result. If the result differs, put a method into the interface that answers "can you?", such as `writable()` in Python's file classes [[5]](#r5).

<a id="rc-19"></a>
## `RC-19` AWS SDKs & S3-Compatible Stores, January 2025
<!-- Real Cases | Other people's changes | How a new default stopped uploads to stores that had changed nothing -->
Amazon's S3 is a store with an interface over HTTP. Many other companies sell stores that understand the same calls, and call them "S3-compatible". Their customers use Amazon's own library, the AWS SDK, and only change the address.

**What people saw.** After an update of the library, uploads failed. The French provider Outscale quotes this answer of its store: "trailing checksum is not supported", an HTTP status 400 [[22]](#r22). Akamai lists three errors that can come with `PutObject`: `SignatureDoesNotMatch`, `MissingContentLength` and `NotImplemented` [[23]](#r23).

| Date | Event |
|---|---|
| December 2, 2024 | Amazon adds a line to its announcement that S3 now checks new objects by default: updated SDKs will follow "in the coming weeks" [[24]](#r24) |
| January 15 and 16, 2025 | the new versions appear, for example 1.36.0 of the Python library `boto3`. The announcement in its repository has a time stamp of 02:38 UTC on January 16, which is still the 15th in America [[25]](#r25) |
| afterwards | Outscale writes that its store doesn't have these checks yet, and lists seven products with the first version that fails [[22]](#r22) |
| December 2026 | both providers still have their warning online |

**What happened inside.** A checksum is a small number that's computed from all bytes, so that the receiver can see whether something changed on the way. Until then, sending one was mostly the caller's choice. From 1.36.0 on, the library adds one to every upload, if the caller sets nothing. It may stand behind the data, as a "trailer". This is the beginning of such a request in Amazon's manual [[26]](#r26):

```http
x-amz-content-sha256: STREAMING-AWS4-HMAC-SHA256-PAYLOAD-TRAILER
Content-Encoding: aws-chunked
x-amz-decoded-content-length: 66560
x-amz-trailer: x-amz-checksum-crc32c
Content-Length: 66824
```

```mermaid
sequenceDiagram
    participant A as Your program<br/>(unchanged)
    participant L as AWS library
    participant S as S3-compatible<br/>store (unchanged)
    A->>L: put_object(key, data)
    L->>S: version 1.35.99:<br/>PUT, data
    S-->>A: 200, saved
    Note over L: update to 1.36.0
    A->>L: put_object(key, data)
    L->>S: PUT, data in pieces,<br/>checksum behind them
    S-->>A: 400, trailing checksum<br/>is not supported
```

*Figure 18: The call is the same, the store is the same. What changed is how the part between them speaks. The messages are a sketch with Outscale's error text.*

**The value that decides** is `request_checksum_calculation`. Its new default is `when_supported`, and "supported" is meant from the view of Amazon's API: the operation can have a checksum. It doesn't say that the store on the other side was asked.

**What was changed.** Amazon kept the default. Its announcement says that the SDKs are made for the official services, and that new features may come before other stores support them [[25]](#r25). For those, its guide names the setting `when_required` [[27]](#r27). Akamai advised going back to 1.35.99 or trying that setting, and warned that it doesn't work in all cases: with version 2.23.5 of the command line, it helped `aws s3api put-object` and not `aws s3 cp` [[23]](#r23). Outscale saw this only up to version 2.23.4, and from 2.23.5 on both ways work with its store [[22]](#r22). So the two reports don't agree on this version. Neither page says when it was written, so nobody can tell from them which one is newer, and only a try with your own store tells.

**What to take from it.** The providers implement an interface that belongs to somebody else, and its owner has promised them nothing. If you use such a store, then you are the one who has to try the pair: this version of the library with this store. A contract suite against the real store, run before each update of the library, finds it before your customers do. With `when_required` you also give up the additional check, so set it for these stores only.

*At the wedding*: the publisher printed "and ring the bell" into every piece. The new books also reached players who had never signed anything with this publisher, and Jorinde heard about it when the music stopped.

<a id="rc-20"></a>
## `RC-20` Android removeFirst(), 2024
<!-- Real Cases |  | How a new method of List took over a name, and crashed apps on phones that don't have it -->
**What people saw.** On March 12, 2024, the Android app that Jake Wharton worked on crashed with an error that he called weird [[28]](#r28):

```text
java.lang.NoSuchMethodError: No interface method removeFirst()Ljava/lang/Object; in class Ljava/util/List; ...
```

The line in the program was `removeFirst()` on a list, written in Kotlin. Kotlin brings this function along in its own library.

**What happened inside.** Kotlin's `removeFirst()` was an **extension function**: it looks like a method of the list, but the compiler turns it into a call of a helper that's shipped with the app. Java 21 then gave the interface `List` real methods with these names [[29]](#r29). Kotlin's rule for this meeting is: "the member always wins" [[28]](#r28). So the next time the app was compiled, the same line meant something else.

![The same line, list.removeFirst(), compiled twice. With the old library it calls a helper inside the app and runs on every phone. With the new library it calls List.removeFirst, which exists on Android 15 and not on Android 14](./figures/android.svg)

*Figure 19: Nobody changed the line. The meaning of the name moved from the app to the phone, and older phones don't have it.*

**The decision that made it** was which library the app was compiled against. Wharton and his colleagues had moved their build to JDK 21 [[28]](#r28). With Android 15, it came to everybody who compiled for it with the usual tools: Google's list of changes describes that an app built with `compileSdk` 35 and allowed on Android 14 or older ends there in a `NoSuchMethodError` [[30]](#r30). That's the last row of `BC-17`: a caller that's newer than the interface it meets.

**What was changed.** Wharton's line was in a part of the app that was built as plain Java code, not with Kotlin's Android tools. For such parts he told the compiler with `-Xjdk-release` which Java they will really meet, and the call went to the helper again. For code built with the Android tools he wrote that this isn't needed, since there `compileSdk` sets the limit [[28]](#r28). With `compileSdk` 35 this limit moved, and so did the trouble. For that case Google recommends replacing the calls with `removeAt(0)` and `removeAt(list.lastIndex)`, and its checking tool reports the dangerous places [[30]](#r30). A request to have Kotlin itself prevent it was still open when this page was written [[31]](#r31).

**What to take from it.** A default method keeps old *implementers* alive. It doesn't protect *callers*: whoever compiles against the new interface may use names that an older one doesn't have. And in an interface with millions of users, every new name is already taken by somebody.

*At the wedding*: Jorinde always said "the first one, please", and the helper knew what she meant. Then the new book had a piece with just this name. She said the same words, and in the halls with the old book nobody knew it.

# Build your own
Three stores, and the rehearsal that finds out what they don't tell you. You need Python 3.9 or newer and nothing else. All files are in [build/](build/). Steps 1, 2 and 5 stand here in full, and you can type them. Steps 3 and 4 are longer, so the page shows their core: copy these two files from the folder.

<a id="by-21"></a>
## `BY-21` Three Stores
<!-- Build Your Own | Write it | From one store to three, with a caller that never changes -->
**Step 1** is in `IF-04`: the interface, `MemoryStore`, and the caller `save_avatar`. Save it as `step1.py`.

**Step 2** puts a second store beside it. Each key becomes a file.

```python
# Step 2: a second player, on the disk. The caller is the one of step 1, unchanged.
import os, tempfile
from step1 import BlobStore, MemoryStore, save_avatar

class DiskStore(BlobStore):
    def __init__(self, folder): self.folder = folder
    def path(self, key): return os.path.join(self.folder, key)
    def put(self, key, data):
        with open(self.path(key), "wb") as f: f.write(data)
    def get(self, key):
        with open(self.path(key), "rb") as f: return f.read()
    def delete(self, key): os.remove(self.path(key))
    def list(self): return os.listdir(self.folder)

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        for store in MemoryStore(), DiskStore(folder):
            print(f"{type(store).__name__}:", save_avatar(store, 42, bytes(18_000)), "bytes came back")
```

```text
$ python3 step2.py
MemoryStore: 18000 bytes came back
DiskStore: 18000 bytes came back
```

The caller is imported and not touched. The store looks finished.

**Step 3** goes across the network. The class is short, because the work is done by a server:

```python
class HttpStore(BlobStore):
    def __init__(self, port):
        self.line, self.used, self.seen = http.client.HTTPConnection("127.0.0.1", port, timeout=5), 0, {}
    def call(self, method, key, data=None):      # one line for all calls, a new one after a pause
        if time.monotonic() - self.used > 2: self.line.close()
        try:
            self.line.request(method, "/" + quote(key, safe=""), data)
            reply = self.line.getresponse()
            status, body = reply.status, reply.read()
        except BaseException: self.line.close(); raise
        self.used = time.monotonic()
        return status, body
    def put(self, key, data): self.call("PUT", key, data)
    def get(self, key):
        if key not in self.seen:                 # saves a trip the second time
            self.seen[key] = self.call("GET", key)[1]
        return self.seen[key] or None            # nothing came: the name doesn't exist
    def delete(self, key): self.call("DELETE", key)
    def list(self): return json.loads(self.call("GET", "")[1])
```

```text
$ python3 step3.py
MemoryStore: 18000 bytes came back
DiskStore: 18000 bytes came back
HttpStore: 18000 bytes came back
```

The other half of [step3.py](build/step3.py) is a web server of about 45 lines that listens on your own computer only, at a port that the system chooses, and ends with the program. Behind its door it's a caller itself: it has a `store` and calls the four methods. So the interface is there twice, once on each side of the network.

Three stores, and all say "18000 bytes came back". Would you put them into the app?

<a id="by-22"></a>
## `BY-22` One Contract
<!-- Build Your Own |  | Twelve checks for three stores that all work, and 17 of 36 runs fail -->
**Step 4** is the rehearsal. Each check gets a fresh store and calls the four methods. The last one plays 300 random calls and compares every answer with a plain dictionary.

```python
# Step 4: the promise, written down as checks. They call the four names and know no store.
import os, random, tempfile
from step1 import MemoryStore
from step2 import DiskStore
from step3 import HttpStore, Server

def need(true, words):
    if not true: raise AssertionError(words)

def missing(store, key):
    try: found = store.get(key)
    except KeyError: return
    raise AssertionError(f"get gave {found!r}, not a KeyError")

def same_bytes(s): s.put("avatar-42", b"\x00\xff"); need(s.get("avatar-42") == b"\x00\xff", "other bytes")
def missing_name(s): missing(s, "nobody")
def slash_in_name(s): s.put("avatar/42", b"Jo"); need(s.get("avatar/42") == b"Jo", "other bytes")
def dots_in_name(s): s.put("../42", b"Jo"); need(s.list() == ["../42"], f"list is {s.list()}")
def name_of_300(s): s.put("a" * 300, b"Jo"); need(s.list() == ["a" * 300], "not in the list")
def capital_letter(s):
    s.put("ana", b"1"); s.put("Ana", b"2")
    need(s.get("ana") == b"1", "Ana wrote over ana")
def empty_value(s): s.put("empty", b""); need(s.get("empty") == b"", f"get gave {s.get('empty')!r}")
def sorted_list(s):
    for key in "b10", "b9", "a", "c", "B": s.put(key, b"1")
    need(s.list() == ["B", "a", "b10", "b9", "c"], "another order")
def read_after_write(s):
    s.put("x", b"old"); s.get("x"); s.put("x", b"new")
    need(s.get("x") == b"new", f"get gave {s.get('x')!r}")
def delete_twice(s): s.put("x", b"1"); s.delete("x"); s.delete("x"); missing(s, "x")
def buffer_reused(s):
    buffer = bytearray(b"Jo"); s.put("x", buffer); buffer[0] = 0
    need(s.get("x") == b"Jo", "the store kept my buffer")
def random_calls(s, rounds=300):                 # any row of calls, compared with a plain dictionary
    dice, plain, keys = random.Random(42), {}, ["a", "A", "a/b", "é", "%2F", " ", "?", "..", "n" * 300]
    for i in range(rounds):
        key, what = dice.choice(keys), dice.choice(["put", "put", "get", "delete", "list"])
        if what == "put": plain[key] = dice.randbytes(dice.choice([0, 1, 50])); s.put(key, plain[key])
        elif what == "delete": plain.pop(key, None); s.delete(key)
        elif what == "list": need(s.list() == sorted(plain), f"call {i}: another list")
        elif key in plain: need(s.get(key) == plain[key], f"call {i}: other bytes")
        else: missing(s, key)

CHECKS = [same_bytes, missing_name, slash_in_name, dots_in_name, name_of_300, capital_letter, empty_value,
          sorted_list, read_after_write, delete_twice, buffer_reused, random_calls]
```

The rest of [step4.py](build/step4.py) makes a fresh store for each check and prints what went wrong:

```text
$ python3 step4.py
                 MemoryStore                DiskStore                  HttpStore
same_bytes       ok                         ok                         ok
missing_name     ok                         FileNotFoundError          get gave None, not a KeyError
slash_in_name    ok                         FileNotFoundError          ok
dots_in_name     ok                         list is []                 ok
name_of_300      ok                         OSError                    ok
capital_letter   ok                         Ana wrote over ana         ok
empty_value      ok                         ok                         get gave None
sorted_list      another order              another order              another order
read_after_write ok                         ok                         get gave b'old'
delete_twice     ok                         FileNotFoundError          get gave None, not a KeyError
buffer_reused    the store kept my buffer   ok                         ok
random_calls     call 6: another list       call 4: another list       call 6: another list
36 runs, 17 failed
```

Every store has the four names, and none of them keeps the promise:

- **The key with a slash**: `avatar/42` is a folder `avatar` for the disk, and there's no such folder. Worse is `../42`. The `put` succeeded, and the file lies *outside* the store's folder. If keys come from strangers, that's a security hole.
- **The key of 300 characters**: the file system of this Mac takes names of up to 255 characters. 255 times `é` still worked here, one more didn't.
- **Capital letters**: on a Mac's usual disk, `ana` and `Ana` are the same file. On most Linux systems this check passes, and so a store that was tested there fails here.
- **The empty blob**: `HttpStore` says "nothing came, so it doesn't exist".
- **Reading right after writing**: `HttpStore` kept the first answer to save a trip, and gives out the old picture.
- **The order of `list`**: three stores, three times not sorted.
- **The reused buffer**: `MemoryStore` kept the caller's bytes instead of a copy.

**Step 5** repairs them. The rules about keys and sizes stand in one function that all three use. The file on the disk is named by a fingerprint of the key: SHA-256 computes 64 characters from any text, and two different keys practically never get the same, and the key itself stands inside the file.

```python
# Step 5: the same three players after the rehearsal. The checks of step 4 didn't change.
import hashlib, http.client, json, os, tempfile
from step1 import BlobStore
from step3 import LARGEST, HttpStore as FirstHttpStore
from step4 import CHECKS, in_memory, on_disk, over_http, report

def checked(key, data=b""):                      # one door for all stores: what isn't promised is refused
    if not isinstance(key, str): raise TypeError("a name is a string")
    if not 1 <= len(key.encode()) <= 1024: raise ValueError("a name has 1 to 1,024 bytes")
    data = bytes(memoryview(data))               # a copy, and no number or text gets through
    if len(data) > LARGEST: raise ValueError(f"at most {LARGEST:,} bytes")
    return data

class MemoryStore(BlobStore):
    def __init__(self): self.blobs = {}
    def put(self, key, data): self.blobs[key] = checked(key, data)
    def get(self, key): checked(key); return self.blobs[key]
    def delete(self, key): checked(key); self.blobs.pop(key, None)
    def list(self): return sorted(self.blobs)

class DiskStore(BlobStore):                      # the file is named by a fingerprint, the key stands inside
    def __init__(self, folder): self.folder = folder
    def path(self, key): return os.path.join(self.folder, hashlib.sha256(key.encode()).hexdigest())
    def put(self, key, data):
        data, name = checked(key, data), key.encode()
        with tempfile.NamedTemporaryFile(dir=self.folder, suffix=".tmp", delete=False) as f:
            f.write(len(name).to_bytes(2, "big") + name + data)
        os.replace(f.name, self.path(key))       # readers see the old blob or the new one, never half
    def read(self, path):
        with open(path, "rb") as f: raw = f.read()
        end = 2 + int.from_bytes(raw[:2], "big")
        return raw[2:end].decode(), raw[end:]
    def get(self, key):
        checked(key)
        try: return self.read(self.path(key))[1]
        except FileNotFoundError: raise KeyError(key) from None
    def delete(self, key):
        checked(key)
        try: os.remove(self.path(key))
        except FileNotFoundError: pass
    def list(self):
        files = [f for f in os.listdir(self.folder) if not f.endswith(".tmp")]
        return sorted(self.read(os.path.join(self.folder, f))[0] for f in files)

class HttpStore(FirstHttpStore):                 # no memory of its own, and every status has its meaning
    def ask(self, method, key, data=None):
        try: status, body = self.call(method, key, data)
        except (http.client.HTTPException, OSError) as broken:       # hung up, silent or cut: maybe it was done
            raise ConnectionError(repr(broken)) from broken
        if status == 404: raise KeyError(key)
        if status in (400, 413): raise ValueError(f"the server refused {method}: {status}")
        if status not in (200, 204): raise ConnectionError(f"status {status}")
        return body
    def put(self, key, data): self.ask("PUT", key, checked(key, data))
    def get(self, key): checked(key); return self.ask("GET", key)
    def delete(self, key): checked(key); self.ask("DELETE", key)
    def list(self): return json.loads(self.ask("GET", ""))

STORES = dict(MemoryStore=in_memory(MemoryStore), DiskStore=on_disk(DiskStore),
              HttpStore=over_http(HttpStore, MemoryStore))

if __name__ == "__main__":
    report(CHECKS, **STORES)
```

```text
$ python3 step5.py
...
buffer_reused    ok                         ok                         ok
random_calls     ok                         ok                         ok
36 runs, 0 failed
```

It has a price: `list` on the disk now opens every file. For ten thousand pictures you'd keep the names in a second place, and then you'd have to keep the two in step. And nothing here survives a power cut for sure, because `put` doesn't wait until the disk has really written ([the contract](#ct-07) says "not promised").

<a id="by-23"></a>
## `BY-23` Two Stores That Lie
<!-- Build Your Own |  | One breaks the promise and is caught, the other passes everything -->
**Break it.** `LazyStore` has all four names and says thanks at once, but it only writes when three pictures are waiting. `PageStore` ends its list after 1,000 names. That happens easily: S3 returns at most 1,000 names per request and says that there are more [[32]](#r32). Whoever writes a store on top of it and doesn't ask again has built a `PageStore`.

```python
# Break it: two stores with all four names. One breaks the promise and is caught, the other breaks it where no check looks.
from step4 import CHECKS, in_memory, report
from step5 import MemoryStore

class LazyStore(MemoryStore):                    # says thanks at once and writes when three are waiting
    def __init__(self): super().__init__(); self.waiting = []
    def put(self, key, data):
        self.waiting.append((key, bytes(data)))
        if len(self.waiting) == 3:
            for one in self.waiting: super().put(*one)
            self.waiting = []

class PageStore(MemoryStore):                    # its list ends after 1,000 names, without a word
    def list(self): return super().list()[:1000]

if __name__ == "__main__":
    report(CHECKS, LazyStore=in_memory(LazyStore), PageStore=in_memory(PageStore))
    store = PageStore()
    for i in range(1200): store.put(f"avatar/{i:04}", b"Jo")
    print(f"1200 names put, {len(store.list())} listed")
```

```text
$ python3 break_it.py
                 LazyStore                  PageStore
same_bytes       KeyError                   ok
missing_name     ok                         ok
slash_in_name    KeyError                   ok
dots_in_name     list is []                 ok
name_of_300      not in the list            ok
capital_letter   KeyError                   ok
empty_value      KeyError                   ok
sorted_list      another order              ok
read_after_write KeyError                   ok
delete_twice     ok                         ok
buffer_reused    KeyError                   ok
random_calls     call 6: another list       ok
24 runs, 10 failed
1200 names put, 1000 listed
```

`LazyStore` inherits from `BlobStore`, Python accepts it, and ten checks catch it. `PageStore` passes all twelve and loses 200 names. **Green means: what we asked about is true.** Nobody had asked for name number 1,001. When something like this is found in production, the first step isn't the repair but a new check, and then it holds for every store.

<a id="by-24"></a>
## `BY-24` Exercises
<!-- Build Your Own |  | From a missing check to a server that loses every third answer -->
**1. The missing check.** Write the check that `PageStore` fails, and run it against the three stores of step 5.

<details><summary>Answer</summary>

```python
# Exercise 1: the check that PageStore can't pass.
from break_it import PageStore
from step4 import CHECKS, in_memory, need, report
from step5 import STORES

def list_of_1001(s):                             # one more than a page of the largest known server
    names = [f"{i:04}" for i in range(1001)]
    for name in reversed(names): s.put(name, b"")
    need(s.list() == names, f"{len(s.list())} names")

report([list_of_1001], PageStore=in_memory(PageStore), **STORES)
```

```text
$ python3 ex1.py
                 PageStore                  MemoryStore                DiskStore                  HttpStore
list_of_1001     1000 names                 ok                         ok                         ok
4 runs, 1 failed
```

The names go in from the last to the first, so the check also sees whether they're sorted. It takes the longest of all checks, since it makes 1,001 trips to the server.

</details>

**2. A fifth method.** Add `exists(key)`, so that no store has to change. Then let one store do it better.

<details><summary>Answer</summary>

```python
# Exercise 2: a fifth name for the sheet. No store has to change, and one may do better.
from step1 import BlobStore
from step5 import MemoryStore

def exists(self, key):                           # the default: slow, but true for every store
    self.fetched = getattr(self, "fetched", 0) + 1
    try: self.get(key); return True
    except KeyError: return False
BlobStore.exists = exists                        # in the real file it would stand inside the class

class QuickStore(MemoryStore):                   # its own way: looks at the name, not at the bytes
    def exists(self, key): return key in self.blobs

for store in MemoryStore(), QuickStore():
    store.put("avatar/42", bytes(18_000))
    answers = store.exists("avatar/42"), store.exists("avatar/43")
    print(f"{type(store).__name__:12}{answers}  {getattr(store, 'fetched', 0)} fetches")
```

```text
$ python3 ex2.py
MemoryStore (True, False)  2 fetches
QuickStore  (True, False)  0 fetches
```

That's clapping, and one player with a bell. The default fetches the whole picture to answer yes or no. It's right for every store and expensive for those across a network.

</details>

**3. One store, two shops.** Two shops should share one store without seeing each other. Write a `ShopStore` that puts `a/` in front of every key. Does it keep the whole contract?

<details><summary>Answer</summary>

```python
# Exercise 3: one store for two shops. A store around a store is again a store, nearly.
from step1 import BlobStore
from step4 import CHECKS, need, report
from step5 import MemoryStore

class ShopStore(BlobStore):
    def __init__(self, inner, shop): self.inner, self.front = inner, shop + "/"
    def put(self, key, data): self.inner.put(self.front + key, data)
    def get(self, key): return self.inner.get(self.front + key)
    def delete(self, key): self.inner.delete(self.front + key)
    def list(self): return [k[len(self.front):] for k in self.inner.list() if k.startswith(self.front)]

def longest_name(s): s.put("n" * 1024, b"Jo"); need(s.get("n" * 1024) == b"Jo", "other bytes")
def name_of_nothing(s):
    try: s.put("", b"Jo")
    except ValueError: return
    raise AssertionError("took an empty name")

def next_to_another_shop(check):
    both = MemoryStore(); ShopStore(both, "b").put("x", b"from b")
    check(ShopStore(both, "a"))
    need(both.get("b/x") == b"from b", "touched the other shop")

report(CHECKS + [longest_name, name_of_nothing], ShopStore=next_to_another_shop)
```

```text
$ python3 ex3.py
                 ShopStore
same_bytes       ok
missing_name     ok
slash_in_name    ok
dots_in_name     ok
name_of_300      ok
capital_letter   ok
empty_value      ok
sorted_list      ok
read_after_write ok
delete_twice     ok
buffer_reused    ok
random_calls     ok
longest_name     ValueError
name_of_nothing  took an empty name
14 runs, 2 failed
```

Nearly. The prefix takes 2 bytes, so a key of 1,024 bytes doesn't fit any more. And an empty key slips through, because the inner store sees `a/`. A wrapper has to check its own door: 1 to 1,022 bytes, and say so in its contract. Watch the name of the shop, too: if a customer may choose it, a shop called `a/b` reads what shop `a` keeps under `b/`.

</details>

**4. Lost answers.** The server does its work, but every third answer gets lost, and sometimes it simply stays silent. Write a `RetryStore` around any other store that hides it. Why is that allowed here?

<details><summary>Answer</summary>

```python
# Exercise 4: the server does the work, and every third answer gets lost on the way back.
import time
from step3 import Handler, Server
from step1 import BlobStore
from step4 import CHECKS, report
from step5 import HttpStore, MemoryStore

class Forgetful(Handler):
    def answer(self, status, body=b""):
        self.server.count = getattr(self.server, "count", 0) + 1
        if self.server.count % 3 == 0: self.close_connection = True      # hangs up without a word
        else: super().answer(status, body)

class Silent(Handler):                           # does the first job, then says nothing for a while
    def answer(self, status, body=b""):
        self.server.count = getattr(self.server, "count", 0) + 1
        if self.server.count > 1: return super().answer(status, body)
        time.sleep(0.5); self.close_connection = True

class RetryStore(BlobStore):                     # again a store: the caller doesn't notice it
    def __init__(self, inner, tries=3): self.inner, self.tries = inner, tries
    def again(self, work, *values):
        for left in reversed(range(self.tries)):
            try: return work(*values)
            except ConnectionError:
                if not left: raise
    def put(self, key, data): self.again(self.inner.put, key, data)
    def get(self, key): return self.again(self.inner.get, key)
    def delete(self, key): self.again(self.inner.delete, key)
    def list(self): return self.again(self.inner.list)

def lossy(wrap):
    def make(check):
        with Server(MemoryStore(), Forgetful) as port: check(wrap(HttpStore(port)))
    return make

report(CHECKS, HttpStore=lossy(lambda store: store), RetryStore=lossy(RetryStore))
server = Server(MemoryStore(), Silent)
with server as port:
    store = HttpStore(port)
    store.line.timeout = 0.1                     # wait for an answer this long, in seconds
    RetryStore(store).put("avatar/42", b"Jo"); tries = server.http.count
    print("silent server:", store.get("avatar/42"), "after", tries, "tries")
```

```text
$ python3 ex4.py
                 HttpStore                  RetryStore
same_bytes       ok                         ok
missing_name     ok                         ok
slash_in_name    ok                         ok
dots_in_name     ConnectionError            ok
name_of_300      ok                         ok
capital_letter   ConnectionError            ok
empty_value      ConnectionError            ok
sorted_list      ConnectionError            ok
read_after_write ConnectionError            ok
delete_twice     ConnectionError            ok
buffer_reused    ok                         ok
random_calls     ConnectionError            ok
24 runs, 7 failed
silent server: b'Jo' after 2 tries
```

It's allowed because the contract says that `put` and `delete` may be repeated: the second time changes nothing. An `append(key, data)` would add the bytes twice. And it's only safe with one writer. If Ana's `put` is repeated after Ben has written the same key, his newer picture is gone. The contract doesn't promise anything for two callers at once, and here you see why that line matters.

</details>

The page's other programs: [methods.py](methods.py) counts the classes (Python 3.10 or newer), [iface.py](iface.py) shows the 16 bytes, [wire.py](wire.py) the messages, [evolve.py](evolve.py) needs a JDK, [slots.py](slots.py) and [bench.py](bench.py) need clang.

# Reference
What people get wrong, every term, and the source of every number.

<a id="rf-25"></a>
## `RF-25` Common Mistakes
<!-- Reference | Look it up | What people believe about interfaces, and what's true -->
| What people say | What's true |
|---|---|
| "It implements the interface, so it works" | It has the names. Whether it keeps the promise is found by tests |
| "Every class needs an interface" | With one implementation and one team it's often a detour. Add it when the second one comes |
| "Interface calls are slow" | Here a call through a table took as long as a direct one. What costs is the lost inlining, and a target that can't be guessed |
| "`if err != nil` tells me whether there was an error" | In Go a value is nil only if both words are empty. A typed nil has a kind, so it isn't nil |
| "A new method with a default breaks nobody" | It can collide with another default, and callers who use it fail where the interface is older |
| "My old library loads, so it fits" | Java checks at the call, not at loading |
| "S3-compatible means it behaves like S3" | It means that somebody rebuilt the calls that they knew. Try your library against it |
| "With an interface we can change the vendor any time" | You can change the calls. The data and the permissions still have to move |
| "The tests are green with the fake, so production works" | Only if the fake passes the same contract tests as the real one |

<a id="rf-26"></a>
## `RF-26` Glossary
<!-- Reference |  | Every term with its picture from the wedding -->
| Term | Meaning | At the wedding |
|---|---|---|
| Interface | what can be asked for, without who does it | the music book |
| Method, signature | one entry with its name and its kinds of values | number 14 |
| Implementation | a type that has all methods of an interface | a player |
| Caller | the code that uses an interface | Jorinde |
| Contract | the promises beyond the signatures | the remark below the last note |
| Contract test | the same checks for every implementation | the rehearsal with shut doors |
| Nominal, structural typing | a type must name the interface, or having the methods is enough | sign the book, or just be able to play it |
| Interface value | in Go two words: what kind, and which one | the sign, and the person on the chair |
| vtable, itable, itab | tables with the addresses of the methods | which valve is which note |
| Typed nil | an interface value with a kind and an empty pointer | a sign on an empty chair |
| Default method | a body that comes with the interface | whoever has no bell claps |
| Optional interface | a second interface that the caller asks for at run time | "do you happen to have a bell?" |
| Binary compatible | old compiled programs still find what they need | last year's books can still be used |
| Adapter, wrapper | an implementation that passes the work on to something else | Nerea and her brother as one player |
| Idempotent | doing it twice changes no more than doing it once | shutting a door that's shut |

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Amazon S3 User Guide, Naming Amazon S3 objects [link](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-keys.html) | `read` |
| <a id="r2"></a>2 | TypeScript Handbook, Type Compatibility [link](https://www.typescriptlang.org/docs/handbook/type-compatibility.html) | `read` |
| <a id="r3"></a>3 | PEP 544, Protocols: Structural subtyping [link](https://peps.python.org/pep-0544/) | `read` |
| <a id="r4"></a>4 | Go Proverbs, after a talk by Rob Pike, 2015 [link](https://go-proverbs.github.io/) | `read` |
| <a id="r5"></a>5 | Python 3.15, io, Core tools for working with streams [link](https://docs.python.org/3.15/library/io.html) | `read` |
| <a id="r6"></a>6 | Go wiki, Code Review Comments, section Interfaces, at commit 1fbe55b [link](https://raw.githubusercontent.com/golang/wiki/1fbe55b8368d0b4b5b9e5ad0d205697a6772f525/CodeReviewComments.md) | `read` |
| <a id="r7"></a>7 | Brian Goetz, "Interface evolution via virtual extension methods", 4th draft [link](https://cr.openjdk.org/~briangoetz/lambda/Defender%20Methods%20v4.pdf) | `read` |
| <a id="r8"></a>8 | JEP 126, Lambda Expressions & Virtual Extension Methods, Java 8 [link](https://openjdk.org/jeps/126) | `read` |
| <a id="r9"></a>9 | Java SE 8, java.lang.Iterable [link](https://docs.oracle.com/javase/8/docs/api/java/lang/Iterable.html) | `read` |
| <a id="r10"></a>10 | Go 1.27.0, internal/abi/iface.go [link](https://raw.githubusercontent.com/golang/go/go1.27.0/src/internal/abi/iface.go) | `read` |
| <a id="r11"></a>11 | Go 1.27.0, runtime/iface.go [link](https://raw.githubusercontent.com/golang/go/go1.27.0/src/runtime/iface.go) | `read` |
| <a id="r12"></a>12 | The Rust Reference, Trait object types [link](https://doc.rust-lang.org/reference/types/trait-object.html) | `read` |
| <a id="r13"></a>13 | Itanium C++ ABI, 2.5 Virtual Table Layout [link](https://itanium-cxx-abi.github.io/cxx-abi/abi.html) | `read` |
| <a id="r14"></a>14 | OpenJDK 26, klassVtable.hpp [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/hotspot/share/oops/klassVtable.hpp) | `read` |
| <a id="r15"></a>15 | Go FAQ, "Why is my nil error value not equal to nil?", at commit 540d4ee [link](https://raw.githubusercontent.com/golang/website/540d4ee795d9944453a4432cd4b5a21c2cbd105e/_content/doc/faq.md) | `read` |
| <a id="r16"></a>16 | Go 1.27.0, fmt/print.go, catchPanic [link](https://raw.githubusercontent.com/golang/go/go1.27.0/src/fmt/print.go) | `read` |
| <a id="r17"></a>17 | RFC 9110, HTTP Semantics, 9.2.2 Idempotent Methods [link](https://www.rfc-editor.org/rfc/rfc9110.txt) | `read` |
| <a id="r18"></a>18 | Java Language Specification 26, chapter 13, Binary Compatibility [link](https://docs.oracle.com/javase/specs/jls/se26/html/jls-13.html) | `read` |
| <a id="r19"></a>19 | Java Virtual Machine Specification 26, chapter 6, invokeinterface [link](https://docs.oracle.com/javase/specs/jvms/se26/html/jvms-6.html) | `read` |
| <a id="r20"></a>20 | Go 1.27.0, io/io.go, copyBuffer [link](https://raw.githubusercontent.com/golang/go/go1.27.0/src/io/io.go) | `read` |
| <a id="r21"></a>21 | Go 1.20 Release Notes, HTTP ResponseController [link](https://raw.githubusercontent.com/golang/website/540d4ee795d9944453a4432cd4b5a21c2cbd105e/_content/doc/go1.20.md) | `read` |
| <a id="r22"></a>22 | OUTSCALE, AWS SDK and CLI Compatibility Warning [link](https://docs.outscale.com/en/userguide/AWS-SDK-and-CLI-Compatibility-Warning.html) | `read` |
| <a id="r23"></a>23 | Akamai, Use the AWS CLI and SDKs with Object Storage [link](https://techdocs.akamai.com/cloud-computing/docs/aws-cli-sdks-support-details) | `read` |
| <a id="r24"></a>24 | AWS News Blog, Introducing default data integrity protections for new objects in Amazon S3 [link](https://aws.amazon.com/blogs/aws/introducing-default-data-integrity-protections-for-new-objects-in-amazon-s3/) | `read` |
| <a id="r25"></a>25 | boto3, issue 4392, Announcement: S3 default integrity change [link](https://api.github.com/repos/boto/boto3/issues/4392) | `read` |
| <a id="r26"></a>26 | Amazon S3 API Reference, Signature calculations for trailing headers [link](https://docs.aws.amazon.com/AmazonS3/latest/API/sigv4-streaming-trailers.html) | `read` |
| <a id="r27"></a>27 | AWS SDKs and Tools Reference Guide, Data Integrity Protections for Amazon S3 [link](https://docs.aws.amazon.com/sdkref/latest/guide/feature-dataintegrity.html) | `read` |
| <a id="r28"></a>28 | Jake Wharton, "Kotlin's JDK release compatibility flag", 13 March 2024 [link](https://jakewharton.com/kotlins-jdk-release-compatibility-flag/) | `read` |
| <a id="r29"></a>29 | JEP 431, Sequenced Collections, Java 21 [link](https://openjdk.org/jeps/431) | `read` |
| <a id="r30"></a>30 | Android Developers, Behavior changes: Apps targeting Android 15 or higher [link](https://developer.android.com/about/versions/15/behavior-changes-15) | `read` |
| <a id="r31"></a>31 | Kotlin issue KT-71375 [link](https://youtrack.jetbrains.com/api/issues/KT-71375?fields=idReadable,summary,resolved) | `read` |
| <a id="r32"></a>32 | Amazon S3 API Reference, ListObjectsV2 [link](https://docs.aws.amazon.com/AmazonS3/latest/API/API_ListObjectsV2.html) | `read` |
| <a id="r33"></a>33 | Swift Evolution SE-0364, Warning for Retroactive Conformances of External Types, at commit d0aae69 [link](https://raw.githubusercontent.com/swiftlang/swift-evolution/d0aae69cad105358714847c79c2d4be5f16019fb/proposals/0364-retroactive-conformance-warning.md) | `read` |
| <a id="r34"></a>34 | OpenJDK wiki, HotSpot, PerformanceTechniques, archived copy [link](https://web.archive.org/web/2024/https://wiki.openjdk.org/display/HotSpot/PerformanceTechniques) | `read` |
| <a id="r35"></a>35 | The Rust Reference, Implementations, section Orphan rules [link](https://doc.rust-lang.org/reference/items/implementations.html) | `read` |
| <a id="r36"></a>36 | Kotlin documentation, Interfaces [link](https://kotlinlang.org/docs/interfaces.html) | `read` |
