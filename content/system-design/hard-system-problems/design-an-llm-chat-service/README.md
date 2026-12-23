<!-- AD-07.117 | plan | L -->
# Design an LLM Chat Service (ChatGPT)
`AD-07.117` [System Design](../../README.md) › System Design Practice Problems › Hard System Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

What only this problem teaches is a request that takes 10 s, holds expensive memory all the time and costs a measurable amount of money. The page starts with one token that leaves a GPU every 20 ms and ends with a company where the length of answers is a line in the budget.

**Needs**: [KV Caching](../../../machine-learning/serving-optimization/kv-caching/README.md), [Batching](../../../machine-learning/serving-optimization/batching/README.md), [Server-Sent Events (SSE)](../../../apis-backend/push-streaming-styles/server-sent-events/README.md). **Leads to**: [Serving Engines (vLLM, SGLang, TensorRT-LLM)](../../../machine-learning/serving-optimization/serving-engines/README.md), [Prefix (Prompt) Caching](../../../machine-learning/serving-optimization/prefix-caching/README.md), [Time to First Token & Tokens per Second](../../../machine-learning/serving-optimization/time-to-first-token-tokens-per-second/README.md), [Unit Economics](../../../cloud/finops/unit-economics/README.md), [VRAM Sizing](../../../machine-learning/local-ai-inference/vram-sizing/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Load Estimates -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Load Estimates</h3></td>
    <td><code>LE-01</code></td><td>Token Throughput</td><td>2,315 messages and 926,000 output tokens per second on average</td></tr>
    <tr><td><code>LE-02</code></td><td>GPU Fleet Size</td><td>From tokens per second to cards, for a small and a large model</td></tr>
    <tr><td><code>LE-03</code></td><td>GPU Cost per Message</td><td>Input, output and idle time, in fractions of a cent</td></tr>
    <tr><td><code>LE-04</code></td><td>GPU Memory per Conversation</td><td>128 KiB per token for REF-8B, computed</td></tr>
    <!-- Message Flow -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Message Flow</h3></td>
    <td><code>MF-05</code></td><td>Prompt Request Path</td><td>From Enter to the first word, with times</td></tr>
    <tr><td><code>MF-06</code></td><td>Token Streaming</td><td>An open answer of 10 s through every proxy</td></tr>
    <tr><td><code>MF-07</code></td><td>Disconnect & Resume</td><td>A phone in a lift, and tokens that were already paid for</td></tr>
    <tr><td><code>MF-08</code></td><td>Stop Button</td><td>Freeing a GPU within one token</td></tr>
    <tr><td><code>MF-09</code></td><td>Context Assembly</td><td>System text, memory, history and files within a limit</td></tr>
    <!-- GPU Serving -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>GPU Serving</h3></td>
    <td><code>GS-10</code></td><td>Admission & Token Budgets</td><td>Accepting by expected tokens, not by requests</td></tr>
    <tr><td><code>GS-11</code></td><td>Prefix-Aware Routing</td><td>Sending a conversation back to the GPU that remembers it</td></tr>
    <tr><td><code>GS-12</code></td><td>Prefill & Decode Pools</td><td>Two kinds of work that disturb each other</td></tr>
    <tr><td><code>GS-13</code></td><td>Priority for Paying Users</td><td>Who waits when all cards are full</td></tr>
    <tr><td><code>GS-14</code></td><td>Model Routing</td><td>A small model for small questions</td></tr>
    <tr><td><code>GS-15</code></td><td>Slow GPU Scale-Out</td><td>Minutes to load weights, so capacity is planned</td></tr>
    <!-- Conversation Data -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Conversation Data</h3></td>
    <td><code>CD-16</code></td><td>Conversation & Message Tables</td><td>Rows with real values, and answers with branches</td></tr>
    <tr><td><code>CD-17</code></td><td>Conversation History Growth</td><td>Text is small, until files and images arrive</td></tr>
    <tr><td><code>CD-18</code></td><td>Long Conversations</td><td>Cut, summarize or search, and what the user notices</td></tr>
    <tr><td><code>CD-19</code></td><td>Memory across Conversations</td><td>Facts about a person, and forgetting them</td></tr>
    <!-- Safety & Tools -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Safety & Tools</h3></td>
    <td><code>ST-20</code></td><td>Input & Output Moderation</td><td>Checking a text that isn't finished yet</td></tr>
    <tr><td><code>ST-21</code></td><td>Tool Calls & Web Search</td><td>A request that pauses in the middle</td></tr>
    <tr><td><code>ST-22</code></td><td>Usage Limits by Tokens</td><td>Fair shares for free and paid plans</td></tr>
    <!-- Architecture -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Architecture</h3></td>
    <td><code>AR-23</code></td><td>Chat Service Diagram</td><td>Gateway, orchestrator, pools, stores</td></tr>
    <tr><td><code>AR-24</code></td><td>Streaming API</td><td>Events with real bodies and an ID to continue from</td></tr>
    <tr><td><code>AR-25</code></td><td>Model Rollout</td><td>Changing an answer machine that nobody can fully test</td></tr>
    <!-- Failures & Scale -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Failures & Scale</h3></td>
    <td><code>FS-26</code></td><td>ChatGPT Redis Bug, 20 March 2023</td><td>Titles of other people's conversations, and what it teaches about shared connections</td></tr>
    <tr><td><code>FS-27</code></td><td>OpenAI Telemetry Outage, December 2024</td><td>A monitoring agent that crushed the control planes</td></tr>
    <tr><td><code>FS-28</code></td><td>Overload & Retry Behavior</td><td>10 s requests that are repeated after 5</td></tr>
    <tr><td><code>FS-29</code></td><td>Degraded Modes</td><td>Shorter answers, smaller models, a queue</td></tr>
    <tr><td><code>FS-30</code></td><td>Billion-User Chat</td><td>Regions, energy and chips at 100 times the messages</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-31</code></td><td>Formulas</td><td>Fleet size, memory and cost with worked numbers</td></tr>
    <tr><td><code>RF-32</code></td><td>Code Lab</td><td>Simulate a GPU pool with streaming, priorities and disconnects</td></tr>
    <tr><td><code>RF-33</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-34</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Token**: About four letters, 20 ms
- [L1] **Request**: 2,000 tokens read, 400 written
- [L2] **Batch**: 60 strangers on one GPU
- [L3] **GPU**: 80 GB, of which the conversations take half
- [L4] **Conversation**: A history that is sent again every time
- [L5] **Pool**: GPUs of one model, near their limit
- [L6] **Day**: 200 M messages, and a plan that is free
- [L7] **Bill**: Cents per user and month

## Reference service
20 M daily users, 10 messages each, 2,000 tokens in and 400 out, REF-8B and a larger model on REF-GPU

## Running example
"Explain sourdough to a child", from Enter to 400 streamed tokens, with a phone that loses its network halfway
