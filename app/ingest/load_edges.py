"""Write the cleaned relationships into Neo4j, in batches.

This will read edges_clean.csv and, for each relationship type, attach the two
existing endpoint nodes in batches of 10,000, keeping the source of each fact.
It is separate from the node load because it must run after it, and because
Cypher cannot take a relationship type as a parameter, so this file needs its
own one-query-per-type logic and its own count of skipped rows.
"""
