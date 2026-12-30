# Contributing

Start with a mistake an invoice reader could plausibly make. For example, a
reader might pick the English payment due date over the Arabic issue date, or
drop the leading zeros from a reference written in Arabic-Indic digits.

You can propose a case in an issue, add a regression test, or improve the
offline evaluator. For a scoring change, show a small example of how the
current and proposed scores differ.

## Keep examples synthetic

Write each invoice from scratch, including its identifiers and amounts.
Keep real invoices, customer and employer data, screenshots, credentials,
and private model logs out of issues, pull requests, and test fixtures.

## Add an invoice case

Check `data/cases.json` for similar cases. Append one object to the JSON array
and keep the file in UTF-8. Focus on a single challenge, with enough context
in the text for a reader to determine all six answers.

| Key | What to include |
| --- | --- |
| `id` | A unique lowercase ASCII slug, such as `mixed-due-date-first` |
| `language` | `ar`, `en`, or `mixed` |
| `challenge` | One short sentence in English explaining what a reader might miss |
| `text` | The invented invoice text with line breaks preserved |
| `expected` | An object with the six string fields below |

| Field | Expected answer |
| --- | --- |
| `invoice_id` | Invoice identifier with leading zeros preserved, for example `٠٠٠٧٣١` becomes `"000731"` |
| `issue_date` | Date of issue in `YYYY-MM-DD` format |
| `currency` | Three uppercase letters from ISO 4217, such as `AED` |
| `subtotal` | Amount after discounts and before tax |
| `tax` | Tax charged on this invoice |
| `total` | Invoice total before applying any payments |

Use nonnegative amounts with exactly two decimal places, such as `"15.00"`.
Check that `subtotal + tax = total` exactly. For example, if the subtotal is
`"100.00"`, tax is `"5.00"`, and the customer paid a deposit of `"40.00"`,
the expected total is `"105.00"`. The balance due is only `"65.00"`.

## Check your change

Run these commands from the repository root with Python 3.10 or later.
The evaluator uses the standard library and runs offline.

```sh
python3 -m unittest discover -s tests -v
python3 evaluate.py demo
```

If you have a local predictions file, you can also run
`python3 evaluate.py score predictions.json`. Keep private predictions local.

For a bug fix, include a regression test that catches the original problem.
In the pull request, explain the failure, the correct result, and which
checks you ran. Keep unrelated formatting changes separate.
