
# DNA Sequence Analysis using Python

## Project Overview

This project analyzes DNA sequences stored in FASTA format using Python and Biopython.

The program automatically reads FASTA files and calculates basic sequence properties.

## Features

- FASTA file parsing using Biopython.
- Sequence length calculation.
- GC content calculation.
- Nucleotide composition (A, T, G, C).
- Identification of other or ambiguous bases.
- Export of results into CSV format.
- Supports different FASTA input files.

## Requirements

- Python 3
- Biopython

## Installation

Install Biopython using:

```bash
pip install biopython
```

## How to Run

Run the following command:

```bash
python sequence_analysis.py ecoli.fasta
```

To analyze another FASTA file:

```bash
python sequence_analysis.py sample.fasta -o sample_results.csv
```

## Dataset

Escherichia coli K-12 MG1655

NCBI Accession: NC_000913.3

## Output

The program generates CSV files containing:

- Sequence ID
- Sequence length
- A, T, G and C counts
- Other nucleotide count
- GC content percentage

## Author

Subiksha Ganesan
