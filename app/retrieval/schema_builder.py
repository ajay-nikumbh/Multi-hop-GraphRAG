"""Build the short description of the graph that goes into the model's prompt.

This will read the live schema from the database and return only the labels,
properties and relationship patterns relevant to the current question, plus a
few fixed rules (no direction arrows, read only, always a LIMIT). It is its
own file because the schema is shared by query generation and the agent, and
because a trimmed, accurate schema is one of the biggest levers on query
quality.
"""
