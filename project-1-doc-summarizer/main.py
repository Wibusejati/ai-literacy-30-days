from collections import Counter
import csv
from pathlib import Path
import re
from pypdf import PdfReader

BASE_DIR = Path(__file__).resolve().parent
INPUT_DIR = BASE_DIR / "input"
OUTPUT_DIR = BASE_DIR / "output"

STOPWORDS = {
    "yang", "dan", "di", "ke", "dari", "untuk", "pada", "dengan", "ini", "itu",
    "adalah", "atau", "juga", "dalam", "akan", "oleh", "sebagai", "the", "and",
    "is", "in", "to", "of", "a", "for", "on", "with", "that", "this", "are",
}


def read_document(path: Path) -> str:
    """Read text content from a .txt or .pdf file."""
    suffix = path.suffix.lower()
    if suffix == ".txt":
        return path.read_text(encoding="utf-8", errors="replace")
    if suffix == ".pdf":
        reader = PdfReader(path)
        return "\n".join(page.extract_text() or "" for page in reader.pages)
    raise ValueError(f"Unsupported file type: {path.suffix}")


def extract_key_points(text: str, count: int = 5) -> list[str]:
    """Extract up to `count` key sentences ranked by word frequency."""
    cleaned = re.sub(r"\s+", " ", text).strip()
    if not cleaned:
        return []

    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", cleaned) if len(s.strip()) >= 20]
    if not sentences:
        sentences = [line.strip() for line in text.splitlines() if line.strip()]
    if len(sentences) <= count:
        return sentences[:count]

    words = [w for w in re.findall(r"[a-zA-Z0-9]+", cleaned.lower()) if len(w) > 2 and w not in STOPWORDS]
    freq = Counter(words)

    def score(item: tuple[int, str]) -> float:
        tokens = re.findall(r"[a-zA-Z0-9]+", item[1].lower())
        return sum(freq[t] for t in tokens) / max(len(tokens), 1)

    top = sorted(enumerate(sentences), key=score, reverse=True)[:count]
    return [sentence for _, sentence in sorted(top, key=lambda x: x[0])]


def save_outputs(stem: str, points: list[str], output_dir: Path = OUTPUT_DIR) -> tuple[Path, Path]:
    """Save extracted key points to Markdown and CSV files."""
    output_dir.mkdir(parents=True, exist_ok=True)
    md_path = output_dir / f"{stem}_summary.md"
    csv_path = output_dir / f"{stem}_summary.csv"

    md_lines = [f"# Ringkasan: {stem}", ""]
    md_lines.extend(f"{i}. {pt}" for i, pt in enumerate(points, 1))
    md_path.write_text("\n".join(md_lines) + "\n", encoding="utf-8")

    with csv_path.open("w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["no", "poin_penting"])
        for i, pt in enumerate(points, 1):
            writer.writerow([i, pt])

    return md_path, csv_path


def process_all(input_dir: Path = INPUT_DIR, output_dir: Path = OUTPUT_DIR) -> int:
    """Process all .txt and .pdf files in `input_dir`."""
    input_dir.mkdir(parents=True, exist_ok=True)
    output_dir.mkdir(parents=True, exist_ok=True)

    files = sorted(p for p in input_dir.iterdir() if p.is_file() and p.suffix.lower() in {".txt", ".pdf"})
    if not files:
        print(f"Tidak ada file .txt atau .pdf di {input_dir}")
        return 0

    for path in files:
        text = read_document(path)
        points = extract_key_points(text)
        md_path, csv_path = save_outputs(path.stem, points, output_dir)
        print(f"Diproses: {path.name} -> {md_path.name}, {csv_path.name} ({len(points)} poin)")
    return len(files)


if __name__ == "__main__":
    process_all()
