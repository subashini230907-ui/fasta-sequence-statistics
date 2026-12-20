#!/usr/bin/env python3
"""Report basic sequence statistics for every record in a FASTA file."""
import argparse
import csv
from collections import Counter

def read_fasta(path):
    """Yield (header, sequence) records from a FASTA file."""
    header, chunks = None, []
    with open(path, "r", encoding="utf-8") as handle:
        for line_number, raw_line in enumerate(handle, start=1):
            line = raw_line.strip()
            if not line:
                continue
            if line.startswith(">"):
                if header is not None:
                    yield header, "".join(chunks).upper()
                header, chunks = line[1:].strip(), []
                if not header:
                    raise ValueError(f"Empty FASTA header at line {line_number}")
            else:
                if header is None:
                    raise ValueError(f"Sequence data before first FASTA header (line {line_number})")
                chunks.append("".join(line.split()))
    if header is not None:
        yield header, "".join(chunks).upper()

def sequence_stats(header, sequence):
    counts = Counter(sequence)
    length = len(sequence)
    gc = counts["G"] + counts["C"]
    return {
        "sequence_id": header.split()[0],
        "description": header,
        "length": length,
        "gc_percent": round(gc / length * 100, 2) if length else 0.0,
        "composition": ";".join(f"{base}:{count}" for base, count in sorted(counts.items())),
    }

def main():
    parser = argparse.ArgumentParser(description="Calculate FASTA sequence statistics.")
    parser.add_argument("fasta", help="Input FASTA file")
    parser.add_argument("-o", "--output", default="sequence_report.csv",
                        help="Output CSV path (default: sequence_report.csv)")
    args = parser.parse_args()
    records = list(read_fasta(args.fasta))
    if not records:
        raise SystemExit("No FASTA records found. Check the input file.")
    rows = [sequence_stats(header, sequence) for header, sequence in records]
    with open(args.output, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=[
            "sequence_id", "description", "length", "gc_percent", "composition"])
        writer.writeheader()
        writer.writerows(rows)
    print(f"Processed {len(rows)} sequence(s).")
    print(f"Report saved to: {args.output}")

if __name__ == "__main__":
    main()
