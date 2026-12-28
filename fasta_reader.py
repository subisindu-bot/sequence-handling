
from Bio import SeqIO

# Read sequences from the FASTA file
for record in SeqIO.parse("sample.fasta", "fasta"):

    sequence = str(record.seq).upper()

    # Calculate sequence length
    length = len(sequence)

    # Count nucleotides
    A = sequence.count("A")
    T = sequence.count("T")
    G = sequence.count("G")
    C = sequence.count("C")

    # Calculate GC content
    gc_content = ((G + C) / length) * 100 if length > 0 else 0

    # Display results
    print("----------------------------")
    print("Sequence ID:", record.id)
    print("Sequence:", sequence)
    print("Length:", length)
    print("A:", A)
    print("T:", T)
    print("G:", G)
    print("C:", C)
    print("GC Content:", round(gc_content, 2), "%")


