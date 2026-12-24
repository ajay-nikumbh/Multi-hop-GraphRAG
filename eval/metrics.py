"""The ranking metrics: Hit@k, Recall@k and mean reciprocal rank.

This will hold one small function per metric, each comparing a ranked list of
predicted node ids with the set of correct ids. They are in their own file so
they can be unit-tested on tiny hand-made examples, since every reported
number depends on them being right.
"""
