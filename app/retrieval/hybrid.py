"""Find starting nodes by text search, then expand from them in the graph.

This will run vector search and full-text search over the question, merge the
two ranked lists with reciprocal rank fusion, and walk out from the best
starting nodes with Cypher. It is a separate mode because some questions
describe something ("a disease causing tremor") instead of naming it, and
generated Cypher has no named node to start from.
"""
