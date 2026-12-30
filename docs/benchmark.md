# Compare two invoice readers

A fair comparison uses the same invoices, the same prompt and the same scoring rules. This protocol is for v1.0.0. Use only the synthetic examples provided here.

[View the first results and raw predictions](../benchmarks/v1.0.0/README.md). Keep this page and the predictions out of the model input.

## Prepare one blind packet per prompt language

Download and extract [v1.0.0](https://github.com/hassan-IG/bilingual-invoice-evals/archive/refs/tags/v1.0.0.zip) first. The main branch can contain additional invoices. Run these commands from the extracted release directory. On Windows, replace `python3` with `py -3` if needed.

```sh
python3 -m unittest discover -s tests -v
python3 evaluate.py export inputs.json
python3 examples/prepare_prompts.py inputs.json
```

The last command writes two UTF-8 text files under `outputs/`. Each is a complete message for one new session. The invoice data is identical in both. The language of the instruction changes. The v1.0.0 export contains 16 documents and 96 fields. On systems with LF line endings, the SHA-256 of `inputs.json` is `8ecaf2ae9b8c33ecf88f9442a14346eaefcc8d7f33af06ff618112566f750a3a`.

## Collect predictions

1. For each model, start a fresh session for each language. Disable memory, browsing, tools and repository access where the interface permits. Record anything you cannot turn off.
2. Send only the contents of `outputs/prompt-en.txt` in the English session. Use `outputs/prompt-ar.txt` in the Arabic session. Keep the same model and settings within each pair. Never include the README, the answer key or the demo.
3. Record the date, model identifier, interface, output limit and any sampling settings. Use the first complete response. Keep the raw text, even if the model returns invalid JSON. Document timeouts or refusals separately. Never silently repair a field.
4. Save the English responses as `outputs/a-en.json` and `outputs/b-en.json`, then do the same for Arabic with the suffix `-ar.json`. If a response is wrapped in a single Markdown code fence, preserve the original separately and disclose the formatting change. Report invalid responses as such.

## Compare both directions of change

```sh
python3 evaluate.py score outputs/a-en.json --json outputs/a-en-report.json
python3 evaluate.py score outputs/b-en.json --baseline outputs/a-en.json --html outputs/b-en.html --json outputs/b-en-report.json
python3 evaluate.py score outputs/a-ar.json --json outputs/a-ar-report.json
python3 evaluate.py score outputs/b-ar.json --baseline outputs/a-ar.json --html outputs/b-ar.html --json outputs/b-ar-report.json
```

The baseline is a point of comparison. A field called "fixed" is correct only in B, and a field called "regressed" is correct only in A. Both can be wrong. Compare the original predictions when the score is tied. Report exact field matches out of 96 and complete invoices out of 16 separately for each run.

## Interpret the result

These cases are small, synthetic and public. A model may have encountered them before. A perfect result can hide differences that appear on unfamiliar documents. Repeated prompts over the same 16 texts do not make a larger independent dataset. Avoid inferring a general winner, OCR accuracy, tax compliance or production readiness from this exercise.
