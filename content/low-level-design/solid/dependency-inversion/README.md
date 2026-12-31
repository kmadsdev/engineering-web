<!-- HP-05.29 | plan | M -->
# Dependency Inversion
`HP-05.29` [Low-Level Design](../../README.md) › Design Principles › SOLID

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Business rules change for other reasons than databases do, so they shouldn't import them. The page goes from a function pointer that reverses one arrow to a kernel that never imports a driver.

**Needs**: [Interfaces](../../building-blocks/interfaces/README.md), [Dependency](../../class-relationships/dependency/README.md). **Leads to**: [Dependency Injection](../../coupling-cohesion/dependency-injection/README.md), [Repository](../../application-patterns/repository/README.md), [Adapter](../../structural-patterns/adapter/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Dependency Direction -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Dependency Direction</h3></td>
    <td><code>DD-01</code></td><td>Call Direction vs Import Direction</td><td>Why they can be opposite</td></tr>
    <tr><td><code>DD-02</code></td><td>Consumer-Owned Interfaces</td><td>Why moving one file changes who depends on whom</td></tr>
    <tr><td><code>DD-03</code></td><td>Function Pointer Structs in C</td><td>How the same inversion was done in 1973</td></tr>
    <!-- Decoupling Gains -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Decoupling Gains</h3></td>
    <td><code>DG-04</code></td><td>Database-Free Tests</td><td>How fast tests become when the rules stand alone</td></tr>
    <tr><td><code>DG-05</code></td><td>Storage Replacement</td><td>Files changed from PostgreSQL to DynamoDB, with and without the interface</td></tr>
    <tr><td><code>DG-06</code></td><td>Parallel Team Work</td><td>Who waits for whom while it's being built</td></tr>
    <!-- Inversion Mistakes -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Inversion Mistakes</h3></td>
    <td><code>IM-07</code></td><td>Transactions in Ports</td><td>The detail that comes through every storage port</td></tr>
    <tr><td><code>IM-08</code></td><td>Implementation-Shaped Interfaces</td><td>How the name IPostgresInvoices shows that nothing was inverted</td></tr>
    <tr><td><code>IM-09</code></td><td>Stable Dependencies</td><td>Why stable things can be imported directly</td></tr>
    <!-- Architecture-Level Inversion -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Architecture-Level Inversion</h3></td>
    <td><code>AL-10</code></td><td>Kernel Driver Interfaces</td><td>How Linux calls 10,000 drivers without importing one</td></tr>
    <tr><td><code>AL-11</code></td><td>Hexagonal, Clean & Onion Architecture</td><td>One rule behind three architecture drawings</td></tr>
    <tr><td><code>AL-12</code></td><td>Import Rules in the Build</td><td>Build rules that fail the wrong import</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-13</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-14</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Function pointer**: The call goes one way, the import goes the other
- [L1] **Interface**: Written in the words of its caller
- [L2] **Module**: Billing builds without a database driver
- [L3] **Architecture**: All arrows point to the rules
- [L4] **Platform**: A kernel that calls drivers it has never seen

## Reference modules
Billing with the rules, PostgresInvoices with the SQL, and InvoiceStore between them

## Running example
Invoices move from PostgreSQL to DynamoDB, and we count the changed files
