"""Join each extraction prompt with one unlabelled export. No model calls."""

import argparse
import json
import re
from pathlib import Path


def unique_documents(pairs):
    documents = {}
    for key, value in pairs:
        if key in documents:
            raise ValueError("duplicate document ID in export")
        documents[key] = value
    return documents


def make_packets(source: str, prompts: str) -> dict[str, str]:
    rows = json.loads(source, object_pairs_hook=unique_documents)
    if not isinstance(rows, dict) or not rows:
        raise ValueError("expected a nonempty, unlabelled export")
    if any(not re.fullmatch("doc-[0-9a-f]{12}", key)
           or not isinstance(text, str) or not text.strip()
           for key, text in rows.items()):
        raise ValueError("export the cases with evaluate.py export first")
    blocks = re.findall(r"^```text\n(.*?)\n```$", prompts, flags=re.M | re.S)
    if len(blocks) != 2:
        raise ValueError("expected the English and Arabic prompt blocks")
    return {lang: prompt.strip() + "\n\n" + source.strip() + "\n"
            for lang, prompt in zip(("en", "ar"), blocks)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    parser.add_argument("--output-dir", type=Path, default=Path("outputs"))
    args = parser.parse_args()
    try:
        source = args.inputs.read_text(encoding="utf-8-sig")
        prompts = Path(__file__).with_name("prompt.md").read_text(encoding="utf-8")
        packets = make_packets(source, prompts)
        args.output_dir.mkdir(exist_ok=True, parents=True)
        paths = {lang: args.output_dir / f"prompt-{lang}.txt" for lang in packets}
        if any(path.resolve() == args.inputs.resolve() for path in paths.values()):
            parser.error("input and output must be different files")
        for lang, path in paths.items():
            path.write_text(packets[lang], encoding="utf-8", newline="\n")
            print(path)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
