# First extraction results on v1.0.0

30 December 2026 · [Release v1.0.0](https://github.com/hassan-IG/bilingual-invoice-evals/releases/tag/v1.0.0) · [Scoring procedure](../../docs/benchmark.md)

Two independent GPT sessions in ChatGPT Work returned all six fields correctly on each of the same 16 fictional invoices. The instructions changed language between sessions. The invoices did not change.

| Interface | Instruction | Matched fields | Fully correct invoices | Output |
| --- | --- | --- | --- | --- |
| ChatGPT Work, GPT agent | English | 96/96 | 16/16 | [JSON](work-en.json) |
| ChatGPT Work, GPT agent | Arabic | 96/96 | 16/16 | [JSON](work-ar.json) |
| Claude | Pending | No result | No result | No completed run |

Both completed runs matched 30/30 fields on five Arabic documents, 30/30 on five English documents and 36/36 on six bilingual documents. Neither omitted an invoice.

## What was measured

Each GPT session started with a new context. It was instructed to use the unlabelled invoice text, keep the first prediction, and avoid the answer key, web searches, calculators and the scoring code. The sessions could read their input and write their output. The English instructions were supplied separately from the JSON export. The Arabic instructions and the same JSON were supplied together in one text file. Scoring took place separately after collection.

Exact model variant and sampling settings were unavailable. These observations describe ChatGPT Work sessions. They do not establish an API model comparison, and we have no head-to-head result yet.

## Reproduce the scores

Download [the v1.0.0 archive](https://github.com/hassan-IG/bilingual-invoice-evals/archive/refs/tags/v1.0.0.zip) and extract it. Download the two JSON files linked above into the extracted project root. Run the following commands there.

```sh
python3 evaluate.py score work-en.json --require-perfect
python3 evaluate.py score work-ar.json --baseline work-en.json --require-perfect
```

Use the released data even if newer examples have been added to the main branch. The scorer counts every missing invoice as six field errors. The v1.0.0 export has 16 documents and the SHA-256 value given in [the protocol](../../docs/benchmark.md).

## Interpretation

This set was created with AI assistance and is publicly available. A model might have encountered the examples before. Sixteen clean texts provide little evidence about real scans, OCR errors, long tables or unfamiliar layouts. The next useful test is an independent case where a reader can choose the wrong value even when the arithmetic balances. Please use invented data in [a case proposal](https://github.com/hassan-IG/bilingual-invoice-evals/issues/new?template=new_case.md).
