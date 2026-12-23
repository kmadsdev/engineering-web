<!-- AD-07.38 | plan | S -->
# Ubiquitous Language
`AD-07.38` [System Design](../../README.md) › Architecture Styles › Domain-Driven Design

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Every translation between what experts say and what code says is a place for a bug. The page starts with one method called `process()` and ends with a glossary that a build can check.

**Leads to**: [Bounded Contexts](../bounded-contexts/README.md), [Event Storming](../event-storming/README.md), [Subdomains (Core, Supporting, Generic)](../subdomains/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Translation Loss -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Translation Loss</h3></td>
    <td><code>TL-01</code></td><td>Overloaded Terms</td><td>How a loan was paid out before the documents arrived</td></tr>
    <tr><td><code>TL-02</code></td><td>Analyst as Translator</td><td>What is lost between expert, analyst and developer</td></tr>
    <!-- Practice -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Practice</h3></td>
    <td><code>PR-03</code></td><td>Domain Expert Interviews</td><td>"Normally" and "except when" as the best sources of rules</td></tr>
    <tr><td><code>PR-04</code></td><td>Names in Code</td><td>Reading a method aloud to a loan officer</td></tr>
    <tr><td><code>PR-05</code></td><td>Term Refactoring</td><td>Rename in code, database, screens and speech, in that order</td></tr>
    <!-- Upkeep -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Upkeep</h3></td>
    <td><code>UP-06</code></td><td>Language Boundaries</td><td>One word, two departments, two models</td></tr>
    <tr><td><code>UP-07</code></td><td>Glossary Checks in the Build</td><td>Finding forbidden words in class names</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-08</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-09</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Word**: "Approved", said by three people
- [L1] **Name**: A method called `process()` or `approveSubjectToDocuments()`
- [L2] **Conversation**: An expert who can correct the code by listening
- [L3] **Model**: Words and rules that fit together
- [L4] **Company**: Where the same word stops being the same

## Reference bank
Ipê's loan team, 6 developers, 4 loan officers, 38 agreed terms

## Running example
The word "approved", which means three different moments to three people in one loan
