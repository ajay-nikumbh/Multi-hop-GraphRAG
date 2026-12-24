"""Turn a phrase from the user into the id of a real node in the graph.

This will search the full-text index for the phrase first and fall back to
vector search, return ranked candidates with scores, and flag a match as
uncertain when the best score is too low. It is its own file because every
retrieval mode needs a correct starting node, and a language model left to
type names itself invents names that are not in the graph.
"""
