from Bio.Blast import NCBIXML
import pandas as pd
import os

def parse_blast(xml_path, seq_length):
    with open(xml_path) as f:
        blast_record = NCBIXML.read(f)

    hits = []
    for alignment in blast_record.alignments:
        for hsp in alignment.hsps:
            hits.append({
                "Title"      : alignment.title[:60],
                "Length"     : alignment.length,
                "Score"      : hsp.score,
                "E-value"    : hsp.expect,
                "Identity %" : round((hsp.identities / hsp.align_length) * 100, 1),
                "Coverage %" : round((hsp.align_length / seq_length) * 100, 1)
            })

    df = pd.DataFrame(hits).sort_values("E-value").reset_index(drop=True)
    print(df.to_string(index=False))
    return df

if __name__ == "__main__":
    xml_path   = os.path.join(os.path.dirname(__file__), "../results/blast_results.xml")
    seq_length = 2523
    parse_blast(xml_path, seq_length)