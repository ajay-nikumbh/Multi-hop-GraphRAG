"""Check that every entity named in an answer appears in the returned rows.

This will compare the names in the written answer with the names in the rows,
allowing only small spelling differences, and report any name that is not
backed by the evidence. It is its own file because it is the last safety check
before an answer is shown, and it must be simple enough to trust and test on
its own.
"""
