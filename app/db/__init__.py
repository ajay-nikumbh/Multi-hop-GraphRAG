"""Database access: the only package that talks to Neo4j directly.

Every query, from the ingest code and from the retrieval code, passes through
this package. Keeping database access behind one door is what makes it
possible to guarantee that the online half of the system can only read.
"""
