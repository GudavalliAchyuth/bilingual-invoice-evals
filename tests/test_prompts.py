import json
import unittest
from pathlib import Path

from evaluate import DATASET, export_inputs, read_json
from examples.prepare_prompts import make_packets


class BlindPackets(unittest.TestCase):
    def test_only_prompt_changes(self):
        source = json.dumps(export_inputs(read_json(DATASET)), ensure_ascii=False, indent=2)
        prompt_path = Path(__file__).resolve().parents[1] / "examples" / "prompt.md"
        packets = make_packets(source, prompt_path.read_text(encoding="utf-8"))
        self.assertTrue(packets["ar"].startswith("اقرأ"))
        self.assertTrue(packets["en"].startswith("Read"))
        for packet in packets.values():
            self.assertTrue(packet.endswith("\n\n" + source + "\n"))
            self.assertNotIn('"expected":', packet)

    def test_refuse_labelled_or_empty_inputs(self):
        for source in (DATASET.read_text(encoding="utf-8"), "{}", '{"ar-discount":"text"}'):
            with self.subTest(source=source[:12]), self.assertRaises(ValueError):
                make_packets(source, "```text\nA\n```\n```text\nB\n```")

    def test_duplicate_document_ids_do_not_leak_invoice_text(self):
        source = '{"doc-0123456789ab":"First invoice","doc-0123456789ab":"Second invoice"}'
        with self.assertRaisesRegex(ValueError, "duplicate document ID") as error:
            make_packets(source, "```text\nA\n```\n```text\nB\n```")
        self.assertNotIn("First invoice", str(error.exception))
        self.assertNotIn("Second invoice", str(error.exception))
