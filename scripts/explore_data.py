"""Read the raw PrimeKG edge file and print a full report, before any cleaning.

This will report the columns, the row count, unique nodes per type, edges per
relation type, example rows, which node types sit on each end of each
relation, exact duplicates, mirrored edges and how many nodes have a
description. It exists so that every quirk of the data is seen and understood
before any code depends on it. It never writes to the database.
"""
