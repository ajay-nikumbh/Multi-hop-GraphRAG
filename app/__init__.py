"""The application package: all the code the system runs, offline and online.

Everything importable lives under this one package so that every module can be
imported the same way (for example app.db.neo4j_client) from the API, the
ingest scripts, the evaluation and the tests, with no path tricks.
"""
