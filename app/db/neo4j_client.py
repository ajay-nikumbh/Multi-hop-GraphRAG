"""The Neo4j driver and the helpers that run queries safely.

This will hold the one driver object for the whole application, a run_read()
helper that opens sessions in read mode with a timeout, a validate_read_only()
check that rejects any query that could change data, a run_write() helper that
only the ingest code may use, and the custom exceptions for timeouts, invalid
queries and write attempts.

It is its own file because it is the safety boundary of the system: Neo4j
Community Edition has no user permissions, so read-only behaviour has to be
enforced here, in code, in one place that can be reviewed and tested.
"""
