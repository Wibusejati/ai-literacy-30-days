import csv
from pathlib import Path
import tempfile
import unittest

from main import extract_key_points, process_all


class TestDocSummarizer(unittest.TestCase):
    def test_extract_key_points_limits_to_five_and_keeps_order(self):
        text = (
            "Sistem AI membantu meringkas dokumen panjang dengan cepat. "
            "Cuaca hari ini cukup cerah di luar ruangan. "
            "Ringkasan dokumen memudahkan tim memahami poin utama laporan. "
            "Kopi pagi membuat suasana kerja menjadi lebih santai. "
            "Ekstraksi poin penting dari dokumen PDF menghemat waktu analisis. "
            "Format Markdown dan CSV mempermudah berbagi hasil ringkasan. "
            "Catatan tambahan ini hanya pelengkap kalimat saja."
        )
        points = extract_key_points(text, count=5)
        self.assertEqual(len(points), 5)
        positions = [text.index(p) for p in points]
        self.assertEqual(positions, sorted(positions))

    def test_process_all_writes_md_and_csv(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            inp, out = root / "input", root / "output"
            inp.mkdir()
            (inp / "sample.txt").write_text(
                "Kalimat pertama tentang proyek. Kalimat kedua tentang ringkasan.",
                encoding="utf-8",
            )
            processed = process_all(inp, out)
            self.assertEqual(processed, 1)
            self.assertTrue((out / "sample_summary.md").exists())
            with (out / "sample_summary.csv").open(encoding="utf-8-sig") as f:
                rows = list(csv.reader(f))
            self.assertEqual(rows[0], ["no", "poin_penting"])
            self.assertEqual(len(rows), 3)


if __name__ == "__main__":
    unittest.main()
