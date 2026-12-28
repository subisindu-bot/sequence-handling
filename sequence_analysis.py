
import argparse
import csv
from Bio import SeqIO


def analyze_sequence(record):
    sequence = str(record.seq).upper()

    length = len(sequence)

    composition = {
        "A": sequence.count("A"),
        "T": sequence.count("T"),
        "G": sequence.count("G"),
        "C": sequence.count("C")
    }

    valid_bases = sum(composition.values())

    if valid_bases > 0:
        gc_content = (
            (composition["G"] + composition["C"])
            / valid_bases
        ) * 100
    else:
        gc_content = 0.0

    return {
        "Sequence_ID": record.id,
        "Length": length,
        "A": composition["A"],
        "T": composition["T"],
        "G": composition["G"],
        "C": composition["C"],
        "Other": length - valid_bases,
        "GC_Content_Percent": round(gc_content, 2)
    }


def main():
    parser = argparse.ArgumentParser(
        description="Analyze DNA sequences in a FASTA file."
    )

    parser.add_argument("input_file", help="Input FASTA file")
    parser.add_argument(
        "-o", "--output",
        default="sequence_results.csv",
        help="Output CSV filename"
    )

    args = parser.parse_args()

    results = []

    for record in SeqIO.parse(args.input_file, "fasta"):
        results.append(analyze_sequence(record))

    if not results:
        raise ValueError("No sequences found in the FASTA file.")

    fieldnames = list(results[0].keys())

    with open(args.output, "w", newline="") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)

    print("FASTA analysis completed!")
    print("Sequences analyzed:", len(results))
    print("Results saved to:", args.output)

    for result in results:
        print("\nSequence ID:", result["Sequence_ID"])
        print("Length:", result["Length"])
        print("GC Content:", result["GC_Content_Percent"], "%")
        print("Composition:", {
            base: result[base] for base in ["A", "T", "G", "C"]
        })


if __name__ == "__main__":
    main()


