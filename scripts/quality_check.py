from Bio import SeqIO
from Bio.SeqUtils import molecular_weight
from Bio.SeqUtils.ProtParam import ProteinAnalysis
from collections import Counter
import os

def run_quality_check(fasta_path):
    record   = SeqIO.read(fasta_path, "fasta")
    seq      = record.seq
    analysed = ProteinAnalysis(str(seq))

    print(f"ID:               {record.id}")
    print(f"Length:           {len(seq)} aa")
    print(f"Invalid chars:    {set(seq) - set('ACDEFGHIKLMNPQRSTVWY')}")
    print(f"Molecular Weight: {round(molecular_weight(seq, seq_type='protein'), 2)} Da")
    print(f"pI:               {round(analysed.isoelectric_point(), 2)}")
    print(f"Instability:      {round(analysed.instability_index(), 2)}")
    print(f"GRAVY:            {round(analysed.gravy(), 2)}")

if __name__ == "__main__":
    fasta_path = os.path.join(os.path.dirname(__file__), "../data/sequence.fasta")
    run_quality_check(fasta_path)