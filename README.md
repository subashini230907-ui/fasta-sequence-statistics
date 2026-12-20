# FASTA Sequence Statistics

A Python command-line tool that parses a FASTA file and reports the **length**,
**GC content (%)**, and **character composition** of every sequence.

## Requirements
- Python 3.8 or newer
- No third-party packages required (Python standard library only)

## Run
```bash
python sequence_stats.py input.fasta
```
Choose an output path with:
```bash
python sequence_stats.py input.fasta --output my_report.csv
```
The CSV contains one row per FASTA record.

## Public dataset for the submission
Use the *Escherichia coli* K-12 MG1655 reference genome, NCBI RefSeq
accession `NC_000913.3`:
https://www.ncbi.nlm.nih.gov/nuccore/NC_000913.3

On the NCBI record page, choose **Send to → File → FASTA → Create file**.
Save the downloaded file in this folder as `ecoli_k12.fasta`, then run:
```bash
python sequence_stats.py ecoli_k12.fasta --output sequence_report.csv
```
Commit `ecoli_k12.fasta` and `sequence_report.csv` to the public GitHub
repository. This makes the reported output reproducible by the reviewer.

## Decisions
- A line beginning with `>` starts a new FASTA record.
- Multi-line sequence lines are joined; whitespace is removed and letters are
  converted to uppercase.
- GC content is `(G + C) / sequence length × 100`.
- Composition counts every observed character, including ambiguous symbols
  such as `N`; ambiguous symbols are not counted as G or C.
- An empty sequence has length 0 and GC content 0.00%.

## Files
- `sequence_stats.py`: FASTA parser and statistics script.
- `example.fasta`: tiny local test input (not the public dataset).
- `example_report.csv`: output generated from the test input.
