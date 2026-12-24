<div align="center">

# ui · Chat Interface

<img src="https://img.shields.io/badge/Interface-6366F1?style=for-the-badge" alt="group"/> <img src="https://img.shields.io/badge/Status-Planned-F59E0B?style=for-the-badge" alt="status"/>

**The React (JavaScript) chat screen that asks the API and shows the answer with its proof.**

</div>

<p align="center"><a href="../README.md">Home</a> | <a href="../docs/README.md">Documentation index</a></p>

<table width="100%">
<thead><tr><th width="8%"><img src="../docs/assets/spacer.svg" width="800" height="1" alt=""><br>Sr No</th><th width="30%"><img src="../docs/assets/spacer.svg" width="3000" height="1" alt=""><br>Part of the screen</th><th width="62%"><img src="../docs/assets/spacer.svg" width="6200" height="1" alt=""><br>What it shows</th></tr></thead>
<tbody>
<tr><td align="center">01</td><td><b>Answer</b></td><td>The written answer, built only from the rows the graph returned</td></tr>
<tr><td align="center">02</td><td><b>Path picture</b></td><td>The nodes and relationships walked, coloured by node type</td></tr>
<tr><td align="center">03</td><td><b>Query panel</b></td><td>The Cypher query that ran, after any repair</td></tr>
<tr><td align="center">04</td><td><b>Run details</b></td><td>Which retrieval mode answered, repairs, latency and token count</td></tr>
<tr><td align="center">05</td><td><b>Banner</b></td><td>Research demo, not medical advice</td></tr>
</tbody>
</table>

> [!NOTE]
> This is a separate JavaScript project with its own <code>package.json</code>. It talks to the system only through <code>POST /ask</code>, and it is created when the interface step is built.

<p align="center"><a href="../README.md">Home</a> | <a href="../docs/README.md">Documentation index</a></p>
