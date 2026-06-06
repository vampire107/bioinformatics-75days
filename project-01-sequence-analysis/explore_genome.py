from Bio import SeqIO

record = SeqIO.read("sars_cov_2.fasta", "fasta")

print(f"ID: {record.id}")
print(f"Description: {record.description}")
print(f"Sequence length: {len(record.seq)} bases")
print(f"First 100 bases: {record.seq[:100]}")

gc_count = record.seq.count("G") + record.seq.count("C")
gc_content = (gc_count / len(record.seq)) * 100
print(f"GC content: {gc_content:.2f}%")