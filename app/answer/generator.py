"""Write the answer in plain sentences, using only the rows the graph returned.

This will build a prompt from the question and the rows alone, with strict
rules (use only these rows, name the linking entity, never add outside facts,
give the exact count, say so plainly when the rows are empty), and return the
text plus the list of entities it named. It is its own file because writing
is a different job from retrieving, with its own failure modes.
"""
