"""Tests for the grounding check in app/answer/grounding.py.

This will check three answers: a clean one, one that names an entity missing
from the rows, and one with a small spelling difference. They prove the check
catches invented names without rejecting harmless spelling variation.
"""
