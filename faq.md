# FAQ

## 1. What does this audit simulate?

It routes a limited number of low-confidence classifications to manual review.

## 2. Why measure errors left behind?

Confident mistakes can remain even when reviewers catch most uncertain cases.

## 3. Who can use the results?

QA leads can compare review capacity with the number of mistakes exposed.

## 4. How are ties handled?

Every record with the same numeric confidence stays in the same queue.

## 5. Which language runs the audit?

Python implements the command and the importable audit function.

## 6. How does it compare scores?

The standard decimal module treats 0.72 and 0.720 as equal.

## 7. Do I need model hardware?

Any machine running Python 3.10+ with memory for the CSV can use exported predictions.

## 8. How do I install dependencies?

Use a standard Python installation and run the script from the checkout.

## 9. What controls review capacity?

Pass a nonnegative number of tickets using --budget.

## 10. How do I run the demo?

Run python audit.py examples/tickets.csv --budget 3.

## 11. Where are the rules and fixtures?

audit.py contains selection and scoring. examples holds the CSV and tests contains regression cases.

## 12. Can actual labels influence selection?

Only confidence determines admission. IDs order the selected records within ties.

## 13. Which probability should I export?

Use the probability of the predicted class, including when predicting the negative class.

## 14. What does coverage mean?

It is the fraction of all rows left for automated handling.

## 15. Can I use this for invoice coding?

Replace ticket labels with accounting codes and keep the same four columns.

## 16. How do invalid rows affect output?

Validation stops the run before JSON is printed and the CLI exits with code 2.

## 17. Why is part of the budget unused?

The next group exceeds capacity or all predictions have already been selected.

## 18. Why is a metric null?

Capture needs at least one mistake and retained risk needs at least one automated prediction.

## 19. How do I test my checkout?

Run python -m unittest discover -s tests -v from the root.

## 20. What makes a useful contribution?

Supply a small example that demonstrates how a proposed rule alters the review queue.

## 21. Does this account for review time?

Each record costs one slot regardless of complexity.

## 22. Can the audit correct predictions?

It reports historical outcomes. Reviewers must resolve cases in their own workflow.

## 23. How could the report be extended?

Per-class breakdowns could reveal categories with unusually many confident mistakes.

## 24. What should I remove from exports?

Use opaque identifiers and category codes to avoid exposing customer details.

## 25. Where is a worked calculation?

The README traces the five sample tickets and explains the retained error rate.
