"""Turn the raw PrimeKG edge file into clean node and edge tables.

This will keep only the relation types the project uses, remove the mirrored
copy of every edge (the raw file stores each link twice, once per direction),
build a table of unique nodes with their descriptions, and write
nodes_clean.csv and edges_clean.csv. It is separate from loading so that the
cleaning rules can be checked, with before and after counts, without touching
the database.
"""
