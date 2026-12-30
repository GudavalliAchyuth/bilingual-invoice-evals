## What changes?

Describe the failure or missing case. Link a related issue if there is one.

## How can a reviewer verify it?

Give the case ID or test name, the expected result, and any change in scoring.

## Checks

- [ ] I used only synthetic examples and checked the diff for private data and credentials.
- [ ] I checked any changed answers against the invoice text and verified the arithmetic.
- [ ] I ran `python3 -m unittest discover -s tests -v` and `python3 evaluate.py demo`, or explained any skipped checks below.
