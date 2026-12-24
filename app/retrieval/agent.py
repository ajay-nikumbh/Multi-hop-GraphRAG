"""The hop-by-hop agent that walks the graph when no path can be planned ahead.

This will be a LangGraph state machine that repeats three steps: expand one
hop from the current set of nodes, prune the new nodes down to the most
promising few, and decide whether the evidence is enough to stop. It is its
own file because it is the most open-ended mode, with its own state, limits
and trace of the paths it walked.
"""
