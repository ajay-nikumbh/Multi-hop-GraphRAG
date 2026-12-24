"""Build an embedding for every node and store it on the node.

This will load a local sentence-transformer model, turn each node's name and
description into a vector, and write the vectors back to the graph in batches,
skipping nodes that already have one so an interrupted run can resume. It is
its own step because it is by far the slowest part of the build and is the
step most likely to be re-run with a different model.
"""
