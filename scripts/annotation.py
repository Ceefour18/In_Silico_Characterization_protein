from Bio import SeqIO
from Bio.SeqUtils.ProtParam import ProteinAnalysis
import os

def run_annotation(fasta_path):
    record   = SeqIO.read(fasta_path, "fasta")
    analysed = ProteinAnalysis(str(record.seq))

    helix, turn, sheet = analysed.secondary_structure_fraction()

    print(f"Instability:  {round(analysed.instability_index(), 2)}")
    print(f"GRAVY:        {round(analysed.gravy(), 2)}")
    print(f"Aromaticity:  {round(analysed.aromaticity(), 3)}")
    print(f"pI:           {round(analysed.isoelectric_point(), 2)}")
    print(f"Helix:        {round(helix, 3)}")
    print(f"Turn:         {round(turn, 3)}")
    print(f"Sheet:        {round(sheet, 3)}")

if __name__ == "__main__":
    fasta_path = os.path.join(os.path.dirname(__file__), "../data/sequence.fasta")
    run_annotation(fasta_path)