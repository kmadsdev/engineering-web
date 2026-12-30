<!-- ENG-14.05 | base | S -->
# JSON-RPC
`ENG-14.05` [Backend & APIs](../../README.md) › API Contracts › Request-Response Styles

JSON-RPC 2.0 is a short agreement about four fields. With them, any pipe that carries text in both directions becomes a system for calls: a socket, HTTP, or the standard input and output of a process. This page goes from the `id` that matches an answer to its question up to the language servers and AI tools built on it. After it you can write both ends, and know the five places where they usually break.

**Needs**: [JSON & CSV](../../../data-engineering/serialization-formats/json-csv/README.md). **Leads to**: [gRPC](../grpc/README.md), [WebSockets](../../push-streaming-styles/websockets/README.md), [Language Server Protocol (LSP)](../../../engineering-craft/code-intelligence/language-server-protocol/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Message Format -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Message Format</h3>
    <h8>Four fields and how they travel</h8></td>
    <td><code>MF-01</code></td><td><a href="#mf-01">Request & Response Fields</a></td><td>What each does, and what a missing id means compared with a null id</td></tr>
    <tr><td><code>MF-02</code></td><td><a href="#mf-02">Message Framing</a></td><td>Why the standard leaves framing to you, and what one stray line destroys</td></tr>
    <tr><td><code>MF-03</code></td><td><a href="#mf-03">Request Correlation</a></td><td>How the table of waiting ids works, and what leaks from it</td></tr>
    <tr><td><code>MF-04</code></td><td><a href="#mf-04">Batch Requests</a></td><td>Why an array of calls promises neither order nor atomicity</td></tr>
    <tr><td><code>MF-05</code></td><td><a href="#mf-05">Error Codes</a></td><td>What -32700 to -32603 mean, and where your own numbers go</td></tr>
    <!-- Production -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Production</h3>
    <h8>From a pipe to editors and AI agents</h8></td>
    <td><code>PR-06</code></td><td><a href="#pr-06">HTTP Transport & Payload Size</a></td><td>What is lost when every call is a POST with status 200</td></tr>
    <tr><td><code>PR-07</code></td><td><a href="#pr-07">Language Server & Model Context Protocols</a></td><td>Why editors and AI agents chose it over REST and gRPC</td></tr>
    <!-- Reference -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Sources</h8></td>
    <td><code>RF-08</code></td><td><a href="#rf-08">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Field**: `jsonrpc`, `method`, `params` and `id`, and what it means when one is missing.
    - Topics: [MF-01](#mf-01), [MF-05](#mf-05)
- [L1] **Frame**: A length or a line break that says where one message ends.
    - Topics: [MF-02](#mf-02)
- [L2] **Exchange**: A table of ids that wait for their answer.
    - Topics: [MF-03](#mf-03), [MF-04](#mf-04)
- [L3] **Transport**: A pipe that keeps its order, or HTTP with its own idea of success.
    - Topics: [PR-06](#pr-06)
- [L4] **Protocol**: Language servers and the Model Context Protocol, where both ends may ask.
    - Topics: [PR-07](#pr-07)

## Reference pipe
An editor plugin of the shop platform Orchard starts a local process and asks it for orders.

| Parameter | Value | Origin |
|---|---|---|
| Transport | stdin and stdout of a child process | set |
| Request 7 | `order.get` for `ord_7Q2M9KX4`, 76 B | set, calc |
| Its answer with the complete order | 295 B | calc |
| Rate | 10 calls/s | set |
| Calls that never get an answer | 1 in 1,000 | set |

## Running example
The plugin sends request 7 for `ord_7Q2M9KX4` and right after it request 8 for another order. Order 7 takes longer, so answer 8 comes first. The id puts it right:

```text
-> {"jsonrpc":"2.0","id":7,"method":"order.get","params":{"id":"ord_7Q2M9KX4"}}
-> {"jsonrpc":"2.0","id":8,"method":"order.get","params":{"id":"ord_2B8N5RZ1"}}
<- {"jsonrpc":"2.0","id":8,"result":{"id":"ord_2B8N5RZ1","status":"paid"}}
<- {"jsonrpc":"2.0","id":7,"result":{"id":"ord_7Q2M9KX4","status":"paid"}}
```

This is real output of [pipe_lab.mjs](pipe_lab.mjs), with Node.js 26.14 on both ends. The answers here are shortened to two fields.

<a id="mf-01"></a>
## `MF-01` Request & Response Fields
<!-- Message Format | Four fields and how they travel | What each does, and what a missing id means compared with a null id -->
A request names a method and gives it parameters. An answer carries either `result` or `error`, never both. The one field with a trap is `id`, because its absence has a meaning [[1]](#r1).

| `id` in the request | What it is | What the server does |
|---|---|---|
| `7` or `"a7"` | a call | answers, with exactly the same `id` |
| missing | a notification | must not answer, not even with an error |
| `null` | a call, legal but discouraged | answers with `null`, which looks like the answer to a request that couldn't be read |

- **A notification can fail and nobody knows.** In the lab, `order.gett` with an `id` brings back `Method not found`. The same misspelled name without an `id` brings back nothing. So use notifications only where a loss is harmless, such as progress.
- **Why `null` is discouraged**: version 1.0 used it to mark a notification, and version 2.0 uses it in answers to messages without a readable id. The Model Context Protocol forbids it [[3]](#r3).
- **`params` is an array or an object**, never a bare value. Take the object: names survive a new optional parameter, positions don't.
- **There's no field for metadata**: no trace id, no deadline, no token. Each protocol puts them somewhere else inside `params`.

Sources: [[1]](#r1)[[3]](#r3)
<!-- deepen: differences to version 1.0 field by field, `result: null` against a missing result, unknown extra members, method names with the reserved prefix `rpc.`, how a typed client is generated without a schema language (OpenRPC) -->

<a id="mf-02"></a>
## `MF-02` Message Framing
<!-- Message Format |  | Why the standard leaves framing to you, and what one stray line destroys -->
A pipe delivers bytes, not messages. One read can bring half a message, or two and a half. JSON-RPC says nothing about where a message ends, so each protocol has to. Two ways are common, and here is request 7 in both ([frames.mjs](frames.mjs)):

```text
Language Server Protocol: a header with the length, 98 bytes
0000 43 6f 6e 74 65 6e 74 2d 4c 65 6e 67 74 68 3a 20  Content-Length:
0010 37 36 0d 0a 0d 0a 7b 22 6a 73 6f 6e 72 70 63 22  76....{"jsonrpc"
0020 3a 22 32 2e 30 22 2c 22 69 64 22 3a 37 2c 22 6d  :"2.0","id":7,"m

Model Context Protocol: one message per line, 77 bytes
0000 7b 22 6a 73 6f 6e 72 70 63 22 3a 22 32 2e 30 22  {"jsonrpc":"2.0"
     ...
0040 5f 37 51 32 4d 39 4b 58 34 22 7d 7d 0a           _7Q2M9KX4"}}.
```

- **The length counts bytes, not characters** [[2]](#r2). `{"jsonrpc":"2.0","id":8,"method":"order.note","params":{"text":"Grüner Tee"}}` has 77 characters and 78 bytes in UTF-8. Whoever writes 77 leaves the last `}` in the pipe, and every message after it is off by one.
- **A line works** because JSON has no raw line break inside a string: it's written as `\n`, two characters. Only pretty-printed JSON breaks the rule, and MCP forbids it [[4]](#r4).

**One log line on stdout.** The server prints "order service ready" before its first message. What does each reader still understand of the next three messages? Each row applies the rule of a real client, read in its source, to the same bytes. The readers are small models of 10 lines, not the packages themselves:

| Framing and rule | Messages read | Errors |
|---|---|---:|
| header, name = everything before the first colon: `vscode-jsonrpc` [[5]](#r5) | none, for as long as the process lives | 3 |
| header, searched line by line: Neovim 0.13.0 [[6]](#r6) | 1, 2, 3 | 0 |
| one message per line, bad lines are reported: MCP TypeScript SDK 1.29.0 [[7]](#r7) | 1, 2, 3 | 1 |

In the first row the log line sticks to the next header, whose name then reads `order service ready\nContent-Length`. The reader drops this header, but not the message behind it, so that message sticks to the next header. It never gets back in step. Neovim looks for the line with `content-length` and skips the others on purpose, because some servers do write their logs there [[6]](#r6). With one message per line, the damage ends at the next line break.

So stdout belongs to the protocol alone, and logs go to stderr. MCP says it as a MUST NOT [[4]](#r4). The usual culprit isn't your own code: it's a library that prints a greeting, or a forgotten `print`.

Sources: [[2]](#r2)[[4]](#r4)[[5]](#r5)[[6]](#r6)[[7]](#r7)
<!-- deepen: run the three real packages instead of the models, a third framing (JSON text sequences, RFC 7464), maximum message size and memory, partial reads shown byte by byte, buffering of stdout in C and Python when it's a pipe (forgotten flush) -->

<a id="mf-03"></a>
## `MF-03` Request Correlation
<!-- Message Format |  | How the table of waiting ids works, and what leaks from it -->
The sender keeps a table: id on the left, whoever waits on the right. An answer looks up its id, wakes the one who waits, and deletes the row. That's the whole mechanism, and it allows any number of calls at once on one pipe.

```text
send 7        waiting: 7 -> Ana's window
send 8        waiting: 7 -> Ana's window, 8 -> Ben's window
receive 8     waiting: 7 -> Ana's window                       Ben has his order
receive 7     waiting: (empty)                                 Ana has hers
```

**What leaks.** If no answer comes, the row stays, with everything the waiting code holds. At 10 calls/s and 1 in 1,000 without an answer, that's 0.01/s, or 864 rows a day (**calc**). Four clients, read in their source, treat it differently:

| Client | First id | When a row leaves without an answer |
|---|---:|---|
| `vscode-jsonrpc`, state of December 2026 [[8]](#r8) | 0 | when the connection is closed. No time limit |
| Neovim 0.13.0 [[6]](#r6) | 1 | no time limit in this layer |
| MCP TypeScript SDK 1.29.0 [[9]](#r9) | 0 | after 60 s, unless the call sets another limit |
| go-ethereum 1.17.11 [[10]](#r10) | 1 | when the caller's context ends |

So a call without its own time limit can wait forever in half of them. And note the first ids: 0 is a valid id, so `if (msg.id)` in JavaScript takes the first call for a notification.

**An id above 2⁵³ comes back changed.** A client with 64-bit integers sends 9007199254740993, a Node.js server returns it:

```text
  -> {"jsonrpc":"2.0","id":9007199254740993,"method":"order.get","params":{"id":"ord_2B8N5RZ1"}}
  <- {"jsonrpc":"2.0","id":9007199254740992,"result":{"id":"ord_2B8N5RZ1","status":"paid"}}   NOBODY WAITS FOR 9007199254740992
```

JavaScript keeps numbers as 64-bit floats with 53 bits of precision, so above 2⁵³ only each second integer exists. RFC 8259 names ±(2⁵³ - 1) as the range on which all sides agree [[11]](#r11). Counting from 1 never gets there. Random 64-bit numbers and time stamps in nanoseconds do at once. Send those as strings.

Sources: [[6]](#r6)[[8]](#r8)[[9]](#r9)[[10]](#r10)[[11]](#r11)
<!-- deepen: late answer after a time limit (unknown id, log it or drop it), $/cancelRequest which still needs an answer, reuse of an id while it waits, go-ethereum's 32-bit counter that wraps after 49.7 days at 1,000 calls/s, backpressure when the table is full, memory per row measured -->

<a id="mf-04"></a>
## `MF-04` Batch Requests
<!-- Message Format |  | Why an array of calls promises neither order nor atomicity -->
A client may send several requests as one JSON array. It saves round trips and nothing else.

| Expectation | What the standard says [[1]](#r1) |
|---|---|
| "They run in this order" | the server may run them in any order, with any parallelism |
| "All or none" | nothing about it. Two can succeed and the third fail |
| "Answers come in the order of the calls" | any order. Match them by `id` |
| "One answer per call" | notifications get none. A batch of only notifications gets no answer at all, not even `[]` |

A batch with a debit and a credit is therefore two payments, not one. If two steps belong together, make them one method.

The array also has to wait for its slowest member. The Model Context Protocol added batches on 2025-03-26 and removed them in the next version, 2025-06-18 [[12]](#r12)[[13]](#r13). On a pipe they have little use, because calls can overlap anyway.
<!-- deepen: the pull request that removed batching and its reasons, limits per batch in Ethereum clients (number of calls, response size), rate limiting that counts a batch as one, a batch over HTTP measured against 10 parallel requests on HTTP/2 -->

<a id="mf-05"></a>
## `MF-05` Error Codes
<!-- Message Format |  | What -32700 to -32603 mean, and where your own numbers go -->
An error has a `code` for programs, a `message` of one sentence for people, and optional `data`. The range from -32768 to -32000 is reserved [[1]](#r1).

| Code | Meaning | Whose mistake | Try again? |
|---:|---|---|---|
| -32700 | the text isn't JSON | sender, or the framing | no |
| -32600 | JSON, but not a request | sender | no |
| -32601 | the method doesn't exist | sender, or an older server | no, ask for its abilities first |
| -32602 | wrong parameters | sender | no |
| -32603 | internal error | server | perhaps |
| -32000 to -32099 | for the server software | server | read its documentation |
| all others | your application | either | you decide, and say it in `data` |

- **Your own errors** ("order not found") go outside of the reserved range. The Language Server Protocol, for example, took -32899 to -32800 [[2]](#r2).
- **For the first two, the answer has `id: null`** if the id couldn't be read. No waiting row matches, so the caller learns nothing. Log these answers loudly.
- **Not in the list**: "too many requests", "not allowed", "busy, come back later". HTTP has numbers for them, here each protocol invents its own.

<!-- deepen: `data` with a machine-readable reason and a retry time, mapping to HTTP status and to gRPC codes, codes of Ethereum clients that differ for the same failure, errors of a tool against errors of the protocol in MCP -->

<a id="pr-06"></a>
## `PR-06` HTTP Transport & Payload Size
<!-- Production | From a pipe to editors and AI agents | What is lost when every call is a POST with status 200 -->
Over HTTP, JSON-RPC usually has one URL. Each call is a POST, and a failed call often comes back with status 200, because HTTP did its part. To every box in between, all calls look the same.

| A box in the middle wants to | REST: `GET /v1/orders/ord_7Q2M9KX4` | JSON-RPC: `POST /rpc` |
|---|---|---|
| cache the answer | possible | no: POST, and the question is in the body |
| repeat after a broken connection | yes, GET is safe | no, it can't know that `order.get` only reads |
| count failures | by status | sees 200 |
| limit or permit per operation | by method and path | has to parse the body |
| bytes of the call over HTTP/2, headers included | 551 | 649 |

The bytes come from the comparison in [REST](../rest/README.md), which has all five styles. Over the pipe the same call needs no headers: 77 + 296 = 373 B with line breaks, 98 + 318 = 416 B with length headers (**calc**).

If you use it over HTTP anyway, put the method name into a header or the path as well, and count errors in the server, by code.
<!-- deepen: a gateway that reads the body (cost per request), MCP's headers for method and name in its HTTP transport, status codes chosen by real servers, JSON-RPC over WebSocket with reconnect and lost answers -->

<a id="pr-07"></a>
## `PR-07` Language Server & Model Context Protocols
<!-- Production |  | Why editors and AI agents chose it over REST and gRPC -->
Both protocols connect a program with a helper that it starts itself, on the same machine. There's no URL, no port, no cache. What's needed is a process, a pipe, and calls in both directions.

| Need | JSON-RPC | REST | gRPC |
|---|---|---|---|
| Runs over stdin and stdout | yes | no, needs HTTP | not by itself, needs HTTP/2 |
| The helper asks the editor something | yes, both ends have a table | only over a second channel | inside a stream you design |
| A helper in any language in an afternoon | JSON and a loop | an HTTP server | generated code |
| Contract that a compiler checks | no | with extra tools | yes |

- **Each direction has its own ids.** The editor's request 7 and the server's request 7 can wait at the same time. A message with `method` is a question, one without is an answer.
- **The gain is arithmetic.** 10 editors and 20 languages need 200 integrations without a shared protocol, and 30 with one (**calc**). [Language Server Protocol (LSP)](../../../engineering-craft/code-intelligence/language-server-protocol/README.md) and [Model Context Protocol (MCP)](../../../ai-engineering/agent-protocols-frameworks/model-context-protocol/README.md) tell the rest.
- **MCP keeps lines on the pipe** in its version of 2026-07-28 too, and sends each message as a POST over HTTP [[14]](#r14).
- **Ethereum nodes** speak it to wallets over HTTP and WebSocket, and write amounts as hexadecimal strings such as `"0x400"` [[15]](#r15). This also avoids the problem with 2⁵³.

<!-- deepen: a session of each protocol with its first five messages, why MCP dropped the initialize handshake in 2026-07-28, capability negotiation as the answer to missing versions, security of a local helper that any web page can reach over HTTP -->

<a id="rf-08"></a>
## `RF-08` Sources
<!-- Reference | Sources | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | JSON-RPC Working Group, *JSON-RPC 2.0 Specification*, 26 March 2010, updated 4 January 2013 [link](https://www.jsonrpc.org/specification) | `read` |
| <a id="r2"></a>2 | Microsoft, *Language Server Protocol Specification 3.17* [link](https://microsoft.github.io/language-server-protocol/specifications/lsp/3.17/specification/) | `read` |
| <a id="r3"></a>3 | Model Context Protocol, version 2025-11-25, "Overview" [link](https://modelcontextprotocol.io/specification/2025-11-25/basic) | `read` |
| <a id="r4"></a>4 | Model Context Protocol, version 2025-11-25, "Transports" [link](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports) | `read` |
| <a id="r5"></a>5 | `vscode-jsonrpc`, `messageReader.ts`, with `messageBuffer.ts` next to it [link](https://raw.githubusercontent.com/microsoft/vscode-languageserver-node/8c3cad4a1460f9d874e698b595f8875dc3ebd80c/jsonrpc/src/common/messageReader.ts) | `read` |
| <a id="r6"></a>6 | Neovim 0.13.0, `lsp/rpc.lua` [link](https://raw.githubusercontent.com/neovim/neovim/v0.13.0/runtime/lua/vim/lsp/rpc.lua) | `read` |
| <a id="r7"></a>7 | MCP TypeScript SDK 1.29.0, `client/stdio.ts` [link](https://raw.githubusercontent.com/modelcontextprotocol/typescript-sdk/v1.29.0/src/client/stdio.ts) | `read` |
| <a id="r8"></a>8 | `vscode-jsonrpc`, `connection.ts` [link](https://raw.githubusercontent.com/microsoft/vscode-languageserver-node/8c3cad4a1460f9d874e698b595f8875dc3ebd80c/jsonrpc/src/common/connection.ts) | `read` |
| <a id="r9"></a>9 | MCP TypeScript SDK 1.29.0, `shared/protocol.ts` [link](https://raw.githubusercontent.com/modelcontextprotocol/typescript-sdk/v1.29.0/src/shared/protocol.ts) | `read` |
| <a id="r10"></a>10 | go-ethereum 1.17.11, `rpc/client.go` [link](https://raw.githubusercontent.com/ethereum/go-ethereum/v1.17.11/rpc/client.go) | `read` |
| <a id="r11"></a>11 | RFC 8259, *The JavaScript Object Notation (JSON) Data Interchange Format*, section 6, December 2017 [link](https://www.rfc-editor.org/rfc/rfc8259.txt) | `read` |
| <a id="r12"></a>12 | Model Context Protocol, changes in 2025-03-26 [link](https://modelcontextprotocol.io/specification/2025-03-26/changelog) | `read` |
| <a id="r13"></a>13 | Model Context Protocol, changes in 2025-06-18 [link](https://modelcontextprotocol.io/specification/2025-06-18/changelog) | `read` |
| <a id="r14"></a>14 | Model Context Protocol, version 2026-07-28, "Transports" [link](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports) | `read` |
| <a id="r15"></a>15 | ethereum.org, "JSON-RPC API", opened December 2026 [link](https://ethereum.org/en/developers/docs/apis/json-rpc/) | `read` |
