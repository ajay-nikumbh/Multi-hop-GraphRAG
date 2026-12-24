"""Generate a Cypher query from a question, check it, run it and repair it.

This will resolve the entities, build the trimmed schema, pick the closest
hand-written examples, ask the model for a query, validate that the query only
reads, run it with a timeout, and send a targeted repair message when it fails,
up to a fixed number of attempts. It is its own file because it is the core
retrieval mode and the most complex flow in the system.
"""
