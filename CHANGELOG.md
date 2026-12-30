# Changelog

## 1.0.0 (2026-12-30)

First stable release of the offline evaluator. It checks whether an invoice reader preserves the right reference, date, currency and amounts across Arabic and English.

- 16 original text invoices with 96 expected fields, covering seven currencies.
- Blind export with opaque IDs, an [English and Arabic prompt](examples/prompt.md) and a [repeatable comparison procedure](docs/benchmark.md).
- Exact arithmetic and field scoring, including Arabic-Indic and Persian digits, plus separate checks for missing documents.
- Offline HTML and JSON reports. Compare two prediction files to see which individual fields improved or regressed.
- 20 tests, an Arabic guide and a contribution guide. Python 3.10 or later, no third-party packages.

The scope is text after OCR. The demonstration contains four deliberate errors. Use an independent test set to estimate performance on real invoices.
