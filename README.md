# ST211 Automated Software Testing Coursework

**Student:** Muhammad Saad Marican
**Student ID:** 6805142018

This archive contains the root-level practice exercises, quizzes 01–07,
the Roman numeral conversion exercise, and mock-object exercises.

## Running the tests

Run the complete test collection from this directory:

```bash
python run_all_tests.py
```

The runner executes each exercise folder separately. This is intentional:
several coursework folders use the same simple module names (for example,
`bank.py`, `weather.py`, and `test_payment.py`), so isolated runs prevent
unrelated exercises from importing one another.

To run only the root-level practice tests:

```bash
python -m pytest
```

Some tests are deliberately marked as skipped or expected failures to
demonstrate pytest features. Those statuses are documented by their markers
and are not unexpected test failures.
