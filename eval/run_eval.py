"""Run every system over the same benchmark questions and report the scores.

This will load the STaRK-Prime questions and official splits, run each system
(vector only, keyword only, one-shot Cypher with and without repair, hybrid
and the full router), record ranked answers, timing and cost per question,
and print the scores overall and broken down by hop count. It uses the
validation split by default; the test split needs an explicit flag.
"""
