"""The offline half: download, clean and load the data into the graph.

Everything in this package runs once, before the system answers any
questions, and is the only code allowed to write to the database. It is kept
apart from retrieval/ and api/ so that the write permission never leaks into
the code that handles user questions.
"""
