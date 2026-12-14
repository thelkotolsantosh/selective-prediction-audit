# Selective prediction audit

How many routing mistakes would a support team find if it reviewed its least confident predictions first? This offline Python tool replays a labeled batch against a fixed review budget and reports errors left in the automated queue.

## Run locally

Clone the repository and enter its root. Python 3.10+ includes all dependencies.

    python audit.py examples/tickets.csv --budget 3
    python -m unittest discover -s tests -v

The sample sends T1 and T2 for review. T3 and T4 tie at 0.72 and need two slots together, so one slot stays unused. T5 is a high-confidence mistake. Review captures one of two errors and leaves one error among three automated decisions. Try a budget of four and observe how the retained error rate changes.

## Input and method

Use the UTF-8 header in examples/tickets.csv. Provide unique IDs, case-sensitive actual and predicted class labels, and finite confidence in the predicted class from 0 to 1. Larger scores indicate greater confidence.

In audit.py the audit function validates the CSV and sorts by decimal confidence then ID. It takes the longest prefix of whole score groups that fits the budget. Labels only measure outcomes. The CLI writes JSON to stdout. Coverage is the automated fraction. Undefined rates appear as null. Tests in tests/ exercise boundaries and the example.

## Limits and development

This simulation assumes equal review effort. It measures errors available for inspection, regardless of whether reviewers correct them. Use held-out labels and keep private exports and review IDs outside Git. Sorting takes O(n log n) time and O(n) memory. A future extension could compare capture by ticket category. See CONTRIBUTING.md and the MIT LICENSE.
