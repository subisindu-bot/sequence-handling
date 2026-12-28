from Bio import SeqIO
import matplotlib.pyplot as plt

record = SeqIO.read("ecoli.fasta", "fasta")
sequence = str(record.seq).upper()

bases = ["A", "T", "G", "C"]
counts = [sequence.count(base) for base in bases]

plt.figure(figsize=(8, 5))
plt.bar(bases, counts)
plt.title("E. coli Nucleotide Composition")
plt.xlabel("Nucleotide")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("nucleotide_composition.png")
plt.close()
gc_count = sequence.count("G") + sequence.count("C")
gc_content = (gc_count / len(sequence)) * 100

plt.figure(figsize=(6, 5))
plt.bar(["GC Content", "AT Content"],
        [gc_content, 100 - gc_content])

plt.title("E. coli GC Content Analysis")
plt.ylabel("Percentage")
plt.ylim(0, 100)

plt.savefig("gc_content.png")
plt.show()