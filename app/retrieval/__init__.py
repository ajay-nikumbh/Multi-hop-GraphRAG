"""The online half: find the facts that answer a question.

Everything in this package runs for every question and only ever reads from
the graph. It never imports the write helper. It is separate from answer/ so
that finding facts and writing sentences about them can be tested and judged
on their own.
"""
