"""Choose which retrieval mode should answer a question, and say why.

This will combine clear rules with a small, cheap model to pick one-shot
Cypher, hybrid search or the agent, return the reason with the choice, and
fall back to the agent when one-shot Cypher finds nothing. It is its own file
because the choice must be logged and evaluated on its own, separately from
how well each mode works.
"""
