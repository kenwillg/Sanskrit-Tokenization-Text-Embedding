"""
Text Cleaning Script for Sanskrit Corpus (Āṅgirasasmṛti)
=========================================================
Reads raw_corpus.txt and produces cleaned_corpus.txt

Cleaning steps performed:
1. Normalize line endings (\r\n -> \n)
2. Remove metadata lines (lines starting with #)
3. Remove section headers (lines starting with ||)
4. Remove verse references (// Ang_... at end of lines)
5. Remove verse-end markers (trailing / and //)
6. Strip quotation marks (straight and curly)
7. Normalize punctuation and whitespace
8. Collapse multiple blank lines & deduplicate consecutive lines
9. Lowercase all text (preserving diacritics)
10. Remove empty lines, final trim
"""

import re
from pathlib import Path

INPUT_FILE = Path(__file__).parent / "raw_corpus.txt"
OUTPUT_FILE = Path(__file__).parent / "cleaned_corpus.txt"


def clean_corpus():
    # --- Read raw ---
    raw_text = INPUT_FILE.read_text(encoding="utf-8")

    # --- Step 1: Normalize line endings ---
    text = raw_text.replace("\r\n", "\n").replace("\r", "\n")

    # --- Split into lines for per-line processing ---
    lines = text.split("\n")

    cleaned_lines = []
    for line in lines:
        # Step 2: Strip whitespace
        line = line.strip()

        # Step 3: Remove metadata lines (start with #)
        if line.startswith("#"):
            continue

        # Step 4: Remove section header lines (start with ||)
        if line.startswith("||"):
            continue

        # Skip empty lines early
        if not line:
            cleaned_lines.append("")
            continue

        # Step 5: Remove verse references (// Ang_... at end of line)
        line = re.sub(r'\s*//\s*Ang_[\d,._]+\s*$', '', line)

        # Step 6: Remove verse-end markers
        # Remove trailing // (full verse end)
        line = re.sub(r'\s*//\s*$', '', line)
        # Remove trailing / (half-verse marker)
        line = re.sub(r'\s*/\s*$', '', line)

        # Step 7: Strip quotation marks (straight and curly/smart quotes)
        line = line.replace('"', '').replace('\u201c', '').replace('\u201d', '')
        line = line.replace("'", "").replace('\u2018', '').replace('\u2019', '')

        # Step 8: Normalize punctuation
        # Remove multiple consecutive punctuation (e.g., ".." -> ".")
        line = re.sub(r'([.!?])\1+', r'\1', line)
        # Remove spaces before punctuation
        line = re.sub(r'\s+([.!?,;:])', r'\1', line)
        # Ensure single space after punctuation (if followed by a letter)
        line = re.sub(r'([.!?,;:])\s*([A-Za-z\u0100-\u024F])', r'\1 \2', line)

        # Step 9: Collapse multiple spaces into one
        line = re.sub(r'\s+', ' ', line)

        # Step 10: Strip again after all processing
        line = line.strip()

        cleaned_lines.append(line)

    # --- Remove exact duplicate consecutive lines & collapse blanks ---
    deduped_lines = []
    prev_line = None
    for line in cleaned_lines:
        if line == "" and prev_line == "":
            continue  # Collapse multiple blank lines
        if line != "" and line == prev_line:
            continue  # Skip exact duplicate consecutive lines
        deduped_lines.append(line)
        prev_line = line

    # --- Lowercase all text (works with Unicode diacritics) ---
    deduped_lines = [line.lower() for line in deduped_lines]

    # --- Remove leading/trailing blank lines ---
    while deduped_lines and deduped_lines[0] == "":
        deduped_lines.pop(0)
    while deduped_lines and deduped_lines[-1] == "":
        deduped_lines.pop()

    # --- Join and write output ---
    cleaned_text = "\n".join(deduped_lines) + "\n"
    OUTPUT_FILE.write_text(cleaned_text, encoding="utf-8")

    # --- Print stats ---
    raw_lines = raw_text.count("\n") + 1
    raw_words = len(raw_text.split())
    clean_words = len(cleaned_text.split())
    clean_lines_count = cleaned_text.count("\n")

    # Count unique words
    unique_raw = len(set(raw_text.lower().split()))
    unique_clean = len(set(cleaned_text.split()))

    print("=" * 55)
    print("CORPUS CLEANING REPORT")
    print("=" * 55)
    print(f"Raw file:          {INPUT_FILE.name}")
    print(f"Cleaned file:      {OUTPUT_FILE.name}")
    print("-" * 55)
    print(f"Raw lines:         {raw_lines}")
    print(f"Cleaned lines:     {clean_lines_count}")
    print(f"Raw word count:    {raw_words}")
    print(f"Cleaned word count:{clean_words}")
    print(f"Raw unique words:  {unique_raw}")
    print(f"Clean unique words:{unique_clean}")
    print(f"Lines removed:     {raw_lines - clean_lines_count}")
    print(f"Words removed:     {raw_words - clean_words}")
    print("=" * 55)
    print(f"\nCleaned corpus saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    clean_corpus()
