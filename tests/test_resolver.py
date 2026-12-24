"""Tests for the entity resolver in app/retrieval/resolver.py.

This will check five kinds of input: an exact name, a name with an
apostrophe, a misspelling, an abbreviation, and a phrase that is not an entity
at all. Each case shows whether the resolver finds the right node or flags the
match as uncertain.
"""
