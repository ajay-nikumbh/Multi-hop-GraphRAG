"""Tests for the read-only safety checks in app/db/neo4j_client.py.

This will prove that validate_read_only rejects a query containing a write
keyword such as CREATE and accepts a plain MATCH. It is the first test written
because the read-only check is the safety boundary of the whole system.
"""
