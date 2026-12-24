"""Create the constraints and the two search indexes, and check the graph is ready.

This will create one uniqueness constraint per node label (before any data is
loaded, so every MERGE is fast), the vector index for search by meaning, the
full-text index for search by words, and a check that reports counts and
whether both indexes are online. Schema setup lives in its own file because
it must run at two different moments: constraints first, indexes last.
"""
