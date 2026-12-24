"""The HTTP endpoints: /ask, /health, /schema and /entity/search.

This will define each endpoint, call the router, retriever and answer code for
a question, turn known failures into clear status codes, and log each request
with its mode, latency and token count. It is separate from main.py so that
the endpoints can be read and tested without the application set-up around
them.
"""
