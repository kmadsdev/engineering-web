<!-- HP-04.12 | base | S -->
# Stacks
`HP-04.12` [Data Structures & Algorithms](../../README.md) › Data Structures › Linear Structures

A stack is one index that moves both ways, and the last thing put in is the first to come out. That's the order of everything that nests: brackets, function calls, formulas. This page goes from one store and one add to the parsers and virtual machines that run on it. After it you can evaluate a formula by hand with two stacks, and prove why brackets of two kinds can't be checked with counters.

**Needs**: [Arrays & Dynamic Arrays](../arrays-dynamic-arrays/README.md). **Leads to**: [Recursion](../../algorithm-paradigms/recursion/README.md), [Monotonic Stack](../../coding-patterns/monotonic-stack/README.md), [Queues & Deques](../queues-deques/README.md), [Lexing & Parsing](../../../languages-compilers/compiler-front-end/lexing-parsing/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Stack Operations -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Stack Operations</h3>
    <h8>One index, both ways</h8></td>
    <td><code>SO-01</code></td><td><a href="#so-01">Push, Pop & Linked Stacks</a></td><td>A store and an add, and why an array beats a linked stack</td></tr>
    <tr><td><code>SO-02</code></td><td><a href="#so-02">Min Stack & Queue from Two Stacks</a></td><td>What a second stack adds: the minimum at any time, or first in, first out</td></tr>
    <!-- Nested Structure -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Nested Structure</h3>
    <h8>What opened last closes first</h8></td>
    <td><code>NS-03</code></td><td><a href="#ns-03">Balanced Brackets</a></td><td>Why a counter is enough for one kind and never for two</td></tr>
    <tr><td><code>NS-04</code></td><td><a href="#ns-04">Shunting-Yard & Postfix Evaluation</a></td><td>Two stacks turn precedence into order, slot by slot</td></tr>
    <!-- Stack Machines -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Stack Machines</h3>
    <h8>Processors without named registers</h8></td>
    <td><code>SM-05</code></td><td><a href="#sm-05">Stack Machines</a></td><td>Why Java's bytecode for the formula is its postfix form</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Sizes and sources</h8></td>
    <td><code>RF-06</code></td><td><a href="#rf-06">Stacks in Systems</a></td><td>Where each one lives, how big it is and who overflows it</td></tr>
    <tr><td><code>RF-07</code></td><td><a href="#rf-07">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Slot**: one write and one increment.
    - Topics: [SO-01](#so-01)
- [L1] **Array**: the top is always in the line used last.
    - Topics: [SO-01](#so-01), [SO-02](#so-02)
- [L2] **Nesting**: open and close, in reverse order.
    - Topics: [NS-03](#ns-03)
- [L3] **Parser**: a stack turns a line of text into an order of operations.
    - Topics: [NS-04](#ns-04)
- [L4] **Machine**: Java, WebAssembly and Ethereum programs run on operand stacks.
    - Topics: [SM-05](#sm-05), [RF-06](#rf-06)

## Reference stack
| Parameter | Value | Origin |
|---|---|---|
| Memory | An array of 8-byte slots and one index `n` = number of slots in use | set |
| Input | `3 + 4 × (2 − 1)`: 9 tokens, 7 in postfix order | calc |
| Deepest point | 4 numbers on the value stack, 4 signs on the operator stack = 64 bytes | calc |
| **Where a fixed state fails** | 64 open brackets of two kinds: more than 2⁶⁴ possible states, so a 64-bit word can't hold them | calc, [NS-03](#ns-03) |
| **Where a careless reader fails** | 1,000,000 open brackets: 8 MB of slots on the heap, or 32 MB of call stack at 32 bytes per call, of which there are 8 | set, calc |

## Running example
The formula `3 + 4 × (2 − 1)` arrives as text. Its bracket is checked, its operators are put in order, a virtual machine runs it, and the result is 7. In the programs `×` is written `*`.

<a id="so-01"></a>
## `SO-01` Push, Pop & Linked Stacks
<!-- Stack Operations | One index, both ways | A store and an add, and why an array beats a linked stack -->
Where do you put a value that you'll need again soon, but after everything that comes later? On top of an array. `push` writes one slot and moves the index up, `pop` moves it down and reads.

```text
push(x):  a[n] = x;  n = n + 1            pop():  if n == 0: error;  n = n - 1;  return a[n]

after 3 4 2 1       after "-"             after "*"
| 1 |  <- top       |   |                 |   |
| 2 |               | 1 |  <- top         |   |
| 4 |               | 4 |                 | 4 |  <- top
| 3 |               | 3 |                 | 3 |       popped slots keep their old bits
```

The top is the slot written last, so its cache line is almost always in L1. The deep slots may drop out of the cache, and nobody asks for them until everything above is gone.

| | Array that doubles | Linked nodes |
|---|---|---|
| Memory per 8-byte value | 8 B, up to 16 B with free slots | 16 B (value and link) plus the allocator's own bytes |
| 1,000,000 pushes | 21 allocations with factor 2 | 1,000,000 allocations |
| Cost of one push on LAB-MAC | 0.41 ns | about 15 ns with its allocation and release |
| Slowest push | copies everything | the same as every other |

The two times are measured in [Append Latency](../arrays-dynamic-arrays/README.md#gr-16) and [Memmove vs Linked List](../arrays-dynamic-arrays/README.md#mc-18). By hand (**calc**): 15 / 0.41 = 37 times. The array is the default. A linked stack is for the case where no single push may copy, or where nodes exist already, as in an allocator's list of free blocks.

- **Two errors belong to the structure**: pop from an empty stack (underflow) and push beyond the last slot (overflow). An unchecked `n - 1` at 0 becomes the largest unsigned number, and the next access is far outside the array.
- **A popped reference still counts.** In a language with [garbage collection](../../../languages-compilers/runtime-memory/tracing-garbage-collection/README.md) the slot must be cleared, or the object stays alive until the slot is overwritten.

<!-- deepen: push and pop as x86-64 instructions and the stack engine, a lock-free (Treiber) stack and its ABA problem, segmented stacks and the hot split at a block border -->

<a id="so-02"></a>
## `SO-02` Min Stack & Queue from Two Stacks
<!-- Stack Operations |  | What a second stack adds: the minimum at any time, or first in, first out -->
A second stack answers questions that one can't. If it stores the minimum **as of each push**, the minimum after any pop is already there. If it takes over the content of the first, the order turns around and the pair is a queue.

| Value stack of the formula | Minimum stack beside it | Minimum |
|---|---|---:|
| `3 4 2 1` | `3 3 2 1` | 1 |
| `-` pops 1 and 2: `3 4` | `3 3` | 3 |
| and pushes 1: `3 4 1` | `3 3 1` | 1 |
| `*` pops 1 and 4, pushes 4: `3 4` | `3 3` | 3 |

**Queue, by hand** (**calc**): the 9 tokens are pushed into `in`. The first removal finds `out` empty and moves all 9 over, which reverses them, so `3` is on top. The next 8 removals are single pops. Each token is pushed twice and popped twice, 9 × 4 = 36 operations or 4 per token, though the first removal did 19 of them. That's [amortized](../../asymptotic-analysis/amortized-analysis/README.md) O(1).

- **Move only when `out` is empty.** Moving earlier puts newer tokens above older ones, and the order breaks.

<!-- deepen: minimum of a sliding window with two min stacks, storing the minimum only when it changes (and the bug with equal values), persistent queues in functional languages -->

<a id="ns-03"></a>
## `NS-03` Balanced Brackets
<!-- Nested Structure | What opened last closes first | Why a counter is enough for one kind and never for two -->
Is every bracket closed, in the right order? For one kind, count: plus one for `(`, minus one for `)`, never below zero, zero at the end. For two kinds, one counter each isn't enough: `([)]` has one of each open and one of each closed, both counters end at 0, and the text is wrong. With a stack, `)` finds `[` on top and reports the error at the third character.

**Could a cleverer fixed set of counters do it?** Count what a checker has to remember. Take two different beginnings of n open brackets, `([` and `((`. The ending `])` is right for the first and wrong for the second. If the checker were in the same state after both, it would give the same answer to both. So every beginning needs its own state:

1. With one kind, all beginnings of n brackets are the same text. Up to depth n there are n + 1 states.
2. With two kinds, there are 2 choices at each of n places: 2ⁿ beginnings of length n, and 1 + 2 + 4 + ... + 2ⁿ = 2ⁿ⁺¹ − 1 up to depth n.
3. **By hand for n = 2**: the empty text, `(`, `[`, `((`, `([`, `[(`, `[[` = 7 = 2³ − 1.

The program finds the same numbers without the argument, by trying every ending on every beginning:

```text
up to n open brackets   states, one kind   states, two kinds   (found by trying every ending)
                    1                  2                   3
                    2                  3                   7
                    3                  4                  15
                    4                  5                  31
                    5                  6                  63
```

From the two formulas (**calc**), the bits a checker needs up to depth n:

| Depth n | One kind: bits | Two kinds: bits |
|---:|---:|---:|
| 3 | 2 | 4 |
| 63 | 6 | 64 |
| 1,000,000 | 20 | 1,000,001 |

A counter to n needs log₂(n + 1) bits. Two kinds need n + 1 bits, one per open bracket, and that **is** a stack, with slots of one bit. So "a counter is enough" is right for one kind, and for two kinds every correct checker contains a stack, whatever it's called.

- **A regular expression has a fixed number of states**, so it can't check even one kind at unlimited depth.
- **The other limit**: a counter that isn't checked for "below zero" accepts `)(`.

<!-- deepen: the same argument as the Myhill-Nerode theorem and what it says about context-free languages, bit stacks in fast JSON parsers with their depth limits, error messages that name the opening bracket, HTML's stack of open elements and its repair rules -->

<a id="ns-04"></a>
## `NS-04` Shunting-Yard & Postfix Evaluation
<!-- Nested Structure |  | Two stacks turn precedence into order, slot by slot -->
In `3 + 4 × (2 − 1)` the first sign is executed last. A reader going from left to right must therefore hold `+` back until it knows what follows. Dijkstra compared the translation with shunting at a railway: numbers pass straight through, operators wait on a siding.

The rules, for operators that group from the left:

1. A number goes to the output.
2. An operator first sends out every operator on top of the stack that binds at least as strongly, up to an open bracket. Then it goes on the stack.
3. `(` goes on the stack. `)` sends out everything down to the `(` and removes it.
4. At the end, everything left goes out.

The output is in **postfix** order: operands first, then their operator, without brackets. A second stack evaluates it: numbers are pushed, an operator pops two and pushes the result. Both, from `stacks.py`, joined into one table:

| Step | Token | Operator stack | Output so far | | Postfix token | Value stack |
|---:|:---:|---|---|---|:---:|---|
| 1 | `3` | | `3` | | `3` | `3` |
| 2 | `+` | `+` | `3` | | `4` | `3 4` |
| 3 | `4` | `+` | `3 4` | | `2` | `3 4 2` |
| 4 | `*` | `+ *` | `3 4` | | `1` | `3 4 2 1` |
| 5 | `(` | `+ * (` | `3 4` | | `-` | `3 4 1` |
| 6 | `2` | `+ * (` | `3 4 2` | | `*` | `3 4` |
| 7 | `-` | `+ * ( -` | `3 4 2` | | `+` | `7` |
| 8 | `1` | `+ * ( -` | `3 4 2 1` | | | |
| 9 | `)` | `+ *` | `3 4 2 1 -` | | | |
| end | | | `3 4 2 1 - * +` | | | |

**Step 4 by hand**: `*` meets `+` on top. `+` binds less strongly (1 against 2), so it stays, and `*` goes above it. That one comparison is all of precedence. **Step 7**: `-` binds less than `*`, but the bracket between them stops the search.

The order of the numbers never changes, only the operators move. 9 tokens become 7, because the two brackets have done their work. Each token enters and leaves each stack at most once, so the cost is linear in the length.

- **The first popped value is the right operand.** `2 1 -` pops 1, then 2, and computes 2 − 1. Swapped, addition and multiplication still work, and the bug shows only with `-` and `/`.
- **"At least as strongly" is the rule for grouping from the left.** With "more strongly", `8 - 4 - 2` becomes 8 − (4 − 2) = 6 instead of 2. For powers, which group from the right, "more strongly" is the correct rule.
- **A minus sign in front of a number** is another operator with the same character. The parser tells them apart by the token before.
- Real compilers more often use recursive functions, one per level of grammar, with the [call stack](../../algorithm-paradigms/recursion/README.md) as the operator stack. [Lexing & Parsing](../../../languages-compilers/compiler-front-end/lexing-parsing/README.md) has both.

Sources: [[1]](#r1)
<!-- deepen: building a tree instead of postfix output, unary operators and function calls, precedence climbing side by side with the same formula, error positions for a missing bracket -->

<a id="sm-05"></a>
## `SM-05` Stack Machines
<!-- Stack Machines | Processors without named registers | Why Java's bytecode for the formula is its postfix form -->
If postfix order needs no brackets and no names for intermediate results, it makes a compact instruction set. The Java compiler turns `a + b * (c - d)` into exactly the 7 postfix tokens, and `javap -c -v` (Java 26) shows them:

```text
stack=4, locals=4, args_size=4
   0: iload_0        3                 a, b, c, d hold 3, 4, 2, 1
   1: iload_1        3 4
   2: iload_2        3 4 2
   3: iload_3        3 4 2 1           deepest point: 4 slots, as announced by stack=4
   4: isub           3 4 1
   5: imul           3 4
   6: iadd           7
   7: ireturn
```

Each instruction is 1 byte, because its operands are implied. The class file states the greatest depth for each method, so the virtual machine reserves the slots once and needs no check at each push. A verifier proves the number when the class is loaded.

- **WebAssembly** goes further: its validator follows the types on the stack, not the values, in a single pass over the code. [WebAssembly](../../../languages-compilers/from-source-to-execution/webassembly/README.md) shows the algorithm.
- **Registers instead of a stack** give fewer but longer instructions. [Interpreters & Bytecode](../../../languages-compilers/from-source-to-execution/interpreters-bytecode/README.md) compares them.
- **Undo and redo** are two stacks of commands, and a new edit empties the second: [Command](../../../low-level-design/behavioral-patterns/command/README.md).

Sources: [[2]](#r2)[[4]](#r4)
<!-- deepen: the formula in WebAssembly text and in CPython 3.14 bytecode, how a JIT compiler removes the stack, top-of-stack caching in interpreters, verification of a method whose branches meet with different depths -->

<a id="rf-06"></a>
## `RF-06` Stacks in Systems
<!-- Reference | Sizes and sources | Where each one lives, how big it is and who overflows it -->
Every stack has a last slot. The question is who can reach it, and what happens then.

| Stack | A slot holds | Limit | At the limit |
|---|---|---|---|
| Call stack of a thread | a [frame](../../algorithm-paradigms/recursion/README.md#fr-11), 32 B and more | 8 MiB is the usual size for a main thread | the process is killed (SIGSEGV) |
| Call stack in the JVM | a frame per method | set per thread | `StackOverflowError`, which can be caught |
| Operand stack in the JVM | one value, two slots for `long` and `double`. HotSpot uses 8 bytes per slot on a 64-bit machine [[6]](#r6) | 65,535 slots, a 16-bit field | the compiler refuses the method |
| Ethereum virtual machine | 256 bits | 1,024 items = 32 KiB | the transaction fails |
| The formula's two stacks | a number, a sign | 4 + 4 slots used | grows on the heap |

**By hand** (**calc**): 1,024 × 32 B = 32,768 B = 32 KiB.

- **Parser stack exhaustion**: a million open brackets are 1 MB of input. In a parser with its own stack they cost 8 MB of heap, in a recursive one they end the process. [Nesting Limits](../../algorithm-paradigms/recursion/README.md#lm-17) has those of real parsers.
- **What people get wrong**: "the stack" of a program and "a stack" are the same structure, but only the first has a fixed end that the program can't move. A stack in your own array fails with an error that you choose.

Words of this page: **top** is the slot written last, **postfix** the order with operators after their operands, **operand stack** the working memory of a stack machine, **underflow** a pop from an empty stack.

Sources: [[2]](#r2)[[3]](#r3)[[5]](#r5)[[6]](#r6)
<!-- deepen: interrupt and signal stacks, shadow stacks (Intel CET, Arm GCS), browser history as a stack that an insertion truncates, a failure from an operand-stack bug in an interpreter with its CVE -->

<a id="rf-07"></a>
## `RF-07` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Dijkstra, "ALGOL-60 Translation", ALGOL Bulletin Supplement 10, Mathematisch Centrum Amsterdam, 1961 [link](https://ir.cwi.nl/pub/9251/9251D.pdf) | `read` |
| <a id="r2"></a>2 | Java Virtual Machine Specification, SE 26, chapter 4 (Code attribute, `max_stack`) [link](https://docs.oracle.com/javase/specs/jvms/se26/html/jvms-4.html) | `read` |
| <a id="r3"></a>3 | Java Virtual Machine Specification, SE 26, chapter 2 (stacks and frames) [link](https://docs.oracle.com/javase/specs/jvms/se26/html/jvms-2.html) | `read` |
| <a id="r4"></a>4 | WebAssembly 3.0 specification, appendix Validation Algorithm [link](https://raw.githubusercontent.com/WebAssembly/spec/wasm-3.0/document/core/appendix/algorithm.rst) | `read` |
| <a id="r5"></a>5 | ethereum.org, "Ethereum Virtual Machine", read December 2026 [link](https://ethereum.org/developers/docs/evm/) | `read` |
| <a id="r6"></a>6 | HotSpot, JDK 26, `abstractInterpreter.hpp`, `stackElementSize` [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/hotspot/share/interpreter/abstractInterpreter.hpp) | `read` |
