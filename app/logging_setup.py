"""The single place where logging is configured.

This will hold one function that sets the log level from settings and a log
format that includes the module name. It is its own file because logging must
be configured exactly once, at start-up, by whichever entry point runs first
(the API, an ingest script or the evaluation). If each module configured
logging itself, messages would be duplicated or lost.
"""
