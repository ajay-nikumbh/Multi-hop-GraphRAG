"""Turn retrieved rows into a written answer and check it against the evidence.

This package receives rows, never a database connection. Keeping it apart
from retrieval/ means the model that writes sentences cannot fetch facts of
its own, which is what makes the answer checkable.
"""
