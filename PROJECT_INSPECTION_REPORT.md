# Project repair and verification report

## Project details supplied by the user
- Student name: Muhammad Saad Marican
- Student ID: 6805142018

## Repairs completed
- Fixed the root access function so every path returns an access decision.
- Fixed factorial calculation so it computes the full product.
- Added the expected root `discount.py` module from the retained discount implementation.
- Fixed malformed parametrized discount test data.
- Corrected the even-number test data.
- Fixed the CSV header and removed the stray delimiter in the root login data.
- Separated login validation code from test code.
- Fixed data-driven test loader naming and made its JSON path independent of the working directory.
- Corrected weather function naming and expected test output.
- Fixed mock return-value configuration.
- Replaced the invalid strict-marker example with a registered marker.
- Removed a stale xfail marker from a test that passes.
- Prevented the quiz-02 bank module from performing a transaction or printing output when imported.
- Added positive-amount and initial-balance checks to the root and quiz bank examples.
- Updated the quiz-04 README identifier to the user-provided student ID.
- Added `run_all_tests.py` so every exercise suite runs in isolation and avoids collisions between repeated module names.
- Removed Python bytecode caches, pytest cache, and generated HTML coverage output from the deliverable.

## Test verification
The complete test runner was executed after the repairs: **312 passed, 2 skipped, and 4 xfailed** across all suites, with no unexpected failures. The skipped and expected-failure statuses are intentional coursework demonstrations of pytest skip/xfail features.

Run `python run_all_tests.py` from the project root to repeat the complete verification.

## Scope and limitations
- The supplied archive did not contain Git history, so authorship or commit history cannot be verified.
- Test examples and coursework content were retained where possible; changes above address defects that prevented reliable execution or produced incorrect results.
- Passing automated tests do not independently prove that every assignment requirement or lecturer-specific rubric has been satisfied.
