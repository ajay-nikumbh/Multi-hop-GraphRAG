"""Write the cleaned nodes into Neo4j, in batches.

This will read nodes_clean.csv, give each node its own label (Disease, Gene,
Drug, Pathway or Phenotype) plus the shared Entity label, and write them in
batches of 10,000 with MERGE so that running it twice creates no duplicates.
Nodes are loaded in their own step, before any relationship, because a
relationship can only be attached to nodes that already exist.
"""
