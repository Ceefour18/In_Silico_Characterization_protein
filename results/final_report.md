# Functional Characterization of an Uncharacterized Protein from *Phaseolus vulgaris*

---

## 1. Title

**In Silico Functional Characterization of Uncharacterized Protein XP_068487117.1
from *Phaseolus vulgaris

---

## 2. Objective

The aim of this study was to computationally characterize the uncharacterized protein
XP_068487117.1 retrieved from NCBI using sequence quality analysis, homology search
via BLASTp, and functional annotation approaches including conserved domain analysis
and physicochemical property prediction. The study sought to predict the biological
function of this protein and provide a foundation for future experimental validation.

---

## 3. Methods

All analyses were performed using Python (v3.11) within Jupyter Notebooks, organized
into three analytical pipelines:

### 3.1 Sequence Quality Analysis (`01_sequence_quality.ipynb`)
- Protein sequence was loaded from a FASTA file using **Biopython (SeqIO)**
- Sequence validation was performed to check for invalid amino acid characters
  using a defined set of 20 standard amino acids
- Amino acid count and percentage composition were calculated using Python's
  built-in **Counter** module
- Hydrophobic, hydrophilic and neutral amino acid fractions were calculated
  manually using defined amino acid sets
- Sequence complexity was assessed by counting unique amino acids
- Physicochemical properties were computed using **Biopython ProteinAnalysis**:
  - Molecular weight (`Bio.SeqUtils.molecular_weight`)
  - Isoelectric point (pI)
  - Instability index
  - GRAVY score
  - Aromaticity
  - Secondary structure fractions (helix, turn, sheet)
- Amino acid composition was visualized as a bar chart using **matplotlib**

### 3.2 Homology Search (`02_blast_analysis.ipynb`)
- BLASTp search was performed against the NCBI non-redundant (nr) protein
  database using **Biopython NCBIWWW.qblast** with `hitlist_size=10`
- Results were saved as an XML file and parsed using **Biopython NCBIXML**
- Data was organized into a **pandas** DataFrame sorted by E-value
- High quality hits were filtered by identity >= 70% and coverage >= 50%,
  excluding LOW QUALITY protein annotations
- Organism names were extracted from hit titles using Python's **re** module
- Results were saved as a CSV file for reuse in notebook 03
- Four visualizations were produced using **matplotlib** and **numpy**:
  - Combined bar chart of all metrics for top 10 hits
  - Species distribution chart
  - Identity vs Coverage scatter plot
  - BLAST summary statistics

### 3.3 Functional Annotation (`03_functional_annotation.ipynb`)
- BLAST results and protein sequence were reloaded from files saved in notebook 02
- Top homologs were re-identified using the same quality filters
- Conserved domain analysis was performed by submitting the protein sequence
  to the **NCBI Conserved Domain Database (CDD)** via the batch CD-search
  web API (`bwrpsb.cgi`) using Python's **requests** library, with polling
  to wait for job completion
- Protein physicochemical properties were recalculated using
  **Biopython ProteinAnalysis**
- Functional predictions were made based on physicochemical properties
- Three visualizations were produced using **matplotlib**:
  - Secondary structure pie chart
  - Protein properties bar chart
  - Top BLAST hits identity bar chart
- A biological interpretation and final conclusion were generated

---

## 4. Results

### 4.1 Sequence Quality

| Property | Value |
|---|---|
| Protein ID | XP_068487117.1 |
| Description | Uncharacterized protein |
| Organism | *Phaseolus vulgaris* (Common Bean) |
| Sequence Length | 2,523 amino acids |
| Invalid Characters | None (sequence is clean) |
| Unique Amino Acids | 20/20 (all standard amino acids present) |
| Sequence Diversity | 100% |
| Molecular Weight | 287,677.28 Da (~287.7 kDa) |
| Isoelectric Point (pI) | 7.6 |
| Instability Index | 41.15 (UNSTABLE) |
| GRAVY Score | -0.27 (HYDROPHILIC) |
| Aromaticity | 0.101 |
| Helix Fraction | 27.5% |
| Turn Fraction | 29.0% |
| Sheet Fraction | 39.1% |

**Amino Acid Composition (top 5 most abundant):**

| Amino Acid | Count | Percentage |
|---|---|---|
| Leucine (L) | 232 | 9.2% |
| Serine (S) | 201 | 8.0% |
| Isoleucine (I) | 187 | 7.4% |
| Lysine (K) | 176 | 7.0% |
| Valine (V) | 162 | 6.4% |

**Amino Acid Composition (bottom 5 least abundant):**

| Amino Acid | Count | Percentage |
|---|---|---|
| Tryptophan (W) | 24 | 1.0% |
| Histidine (H) | 52 | 2.1% |
| Methionine (M) | 55 | 2.2% |
| Cysteine (C) | 65 | 2.6% |
| Tyrosine (Y) | 84 | 3.3% |

**Hydrophobicity Analysis:**

| Category | Amino Acids | Count | Percentage |
|---|---|---|---|
| Hydrophilic | RNDQEHKST | 1,249 | 49.5% |
| Hydrophobic | AILMFWVP | 983 | 39.0% |
| Neutral | CGY | 291 | 11.5% |
| **Total** | | **2,523** | **100.0%** |
| Hydrophobic/Hydrophilic Ratio | | 0.79 | (HYDROPHILIC) |

---

### 4.2 BLASTp Homology Search

A BLASTp search against the NCBI non-redundant (nr) database returned
**10 alignments** producing **12 HSP hits** in total.

**Full BLAST Results (sorted by E-value):**

| Accession | Length | Score | E-value | Identity % | Coverage % |
|---|---|---|---|---|---|
| XP_068487117.1 | 2523 | 13603.0 | 0.0 | 100.0 | 100.0 |
| XP_068504414.1 *(LOW QUALITY)* | 2534 | 13282.0 | 0.0 | 97.6 | 100.6 |
| XP_068479017.1 | 1785 | 9471.0 | 0.0 | 99.4 | 69.8 |
| KAK7357859.1 | 1989 | 6333.0 | 0.0 | 87.3 | 53.2 |
| XP_027923797.1 | 1727 | 5686.0 | 0.0 | 71.1 | 57.7 |
| XP_027911672.1 | 1598 | 5663.0 | 0.0 | 69.2 | 58.6 |
| XP_027922695.1 *(LOW QUALITY)* | 1799 | 5663.0 | 0.0 | 71.2 | 57.7 |
| XP_027927865.1 | 1617 | 5659.0 | 0.0 | 69.1 | 58.6 |
| XP_027922907.1 | 1496 | 5637.0 | 0.0 | 68.7 | 58.8 |
| XP_027903774.1 | 1718 | 5654.0 | 0.0 | 70.6 | 57.7 |
| KAK7357859.1 *(HSP 2)* | 1989 | 334.0 | 3.86e-26 | 63.8 | 3.7 |
| XP_027922695.1 *(HSP 2, LOW QUALITY)* | 1799 | 285.0 | 2.27e-20 | 39.0 | 7.0 |

**BLAST Summary Statistics:**

| Statistic | Value |
|---|---|
| Total hits (HSPs) | 12 |
| Average Identity % | 75.6% |
| Average Coverage % | 57.0% |
| Best hit Identity % | 100.0% |

After filtering (identity >= 70%, coverage >= 50%, excluding LOW QUALITY hits),
**5 of 12 hits** were retained as high quality homologs:

| Accession | Identity % | Coverage % | E-value |
|---|---|---|---|
| XP_068487117.1 | 100.0 | 100.0 | 0.0 |
| XP_068479017.1 | 99.4 | 69.8 | 0.0 |
| KAK7357859.1 | 87.3 | 53.2 | 0.0 |
| XP_027923797.1 | 71.1 | 57.7 | 0.0 |
| XP_027903774.1 | 70.6 | 57.7 | 0.0 |

---

### 4.3 Conserved Domain Analysis

The NCBI CDD batch CD-search tool identified **6 conserved domains**:

| Domain | Accession | Position | E-value | Bitscore | Function |
|---|---|---|---|---|---|
| PIF1 | pfam05970 | 2042-2406 | 3.55e-157 | 490.741 | DNA helicase |
| Helitron_like_N | pfam14214 | 1402-1583 | 1.10e-52 | 184.406 | DNA transposon |
| RPA1_DBD_C | cd04476 | 254-393 | 1.35e-29 | 117.024 | DNA binding (C domain) |
| RPA1_DBD_A_like | cd04480 | 26-110 | 3.49e-23 | 95.397 | DNA binding (A domain) |
| RPA1_DBD_B_like | cd04481 | 114-217 | 1.93e-10 | 59.982 | DNA binding (B domain) |
| SF1_C_RecD | cd18809 | 2452-2496 | 5.22e-10 | 57.957 | Helicase motor (ATP) |

**Domain architecture (schematic):**

```
Position:  26    110  114   217  254    393
           |--A--|    |--B--|    |--C--|        <- RPA1 DNA Binding Domains

Position:                   1402      1583
                             |--Helitron--|     <- Transposon Element

Position:                          2042    2406  2452  2496
                                    |--PIF1--|   |--SF1--|
                                         ^            ^
                                    Helicase     Helicase Motor
```

### 4.4 Functional Prediction

Based on physicochemical properties:

| Property | Value | Prediction |
|---|---|---|
| Instability Index | 41.15 | UNSTABLE (may require binding partners) |
| GRAVY Score | -0.27 | HYDROPHILIC (likely cytoplasmic) |
| Molecular Weight | 287.7 kDa | LARGE protein (may be multidomain) |
| Dominant Structure | Sheet 39.1% | Globular/enzymatic fold |

---

## 5. Functional Interpretation

The protein XP_068487117.1 demonstrates strong structural and functional
characteristics consistent with a **PIF1-family DNA helicase**. The PIF1 domain
(E-value: 3.55e-157) is the most statistically significant hit, strongly suggesting
the protein possesses DNA unwinding activity — a hallmark of helicases involved in
DNA replication and repair.

The three RPA1 DNA Binding Domains (A, B and C) spanning positions 26-393 are
characteristic of **Replication Protein A (RPA)** complexes, which protect and
stabilize single-stranded DNA intermediates during replication and repair. The
presence of all three OB-fold domains (A, B and C) suggests the protein can
effectively grip single-stranded DNA, consistent with known RPA1 subunit behavior.

The **SF1_C_RecD** domain (positions 2452-2496) provides the ATP hydrolysis motor
that powers DNA unwinding, confirming the protein has the full helicase machinery:
a DNA binding region (RPA1 domains), an unwinding domain (PIF1), and an
energy-providing motor (SF1).

The **Helitron_like_N** domain (positions 1402-1583) suggests a possible association
with Helitron-type transposable elements, which replicate via a rolling-circle
mechanism. This may indicate a role in genome rearrangement or that the protein
evolved from transposon-associated machinery.

Consistent with its predicted nuclear/DNA-associated function:
- The **GRAVY score of -0.27** confirms the protein is hydrophilic and likely
  soluble, consistent with a cytoplasmic or nuclear localization
- The **pI of 7.6** is near-neutral, typical of proteins operating at physiological pH
- The **beta-sheet dominated secondary structure (39.1%)** is characteristic of
  OB-fold and helicase domain architectures
- The **instability index of 41.15** suggests the protein may require interaction
  partners (such as RPA2/RPA3 subunits) for full stability in vivo

Taken together, the evidence strongly supports that XP_068487117.1 functions as a
**large, multidomain PIF1-family DNA helicase** with RPA-like DNA binding capability,
likely playing a critical role in **DNA replication, DNA repair and genome stability**
in *Phaseolus vulgaris*.

---

## 6. Conclusion

This study performed a comprehensive in silico characterization of the previously
uncharacterized protein XP_068487117.1 from *Phaseolus vulgaris*. The protein is
2,523 amino acids in length with a molecular weight of 287,677.28 Da (~287.7 kDa),
classifying it as a large multidomain protein. Sequence validation confirmed all
20 standard amino acids are present with 100% sequence diversity and no invalid
characters. BLASTp homology search against the NCBI non-redundant database returned
10 alignments (12 HSPs), with top hits showing up to 99.4% identity to related
proteins in *Phaseolus vulgaris* and 68.7-71.2% identity to *Vigna* species,
confirming strong conservation across legumes. After quality filtering, 5 of 12 hits
were retained as high quality homologs. Conserved domain analysis via the NCBI CDD
batch CD-search API identified 6 functional domains: PIF1 helicase,
Helitron_like_N transposon element, RPA1 DNA binding domains A, B and C, and an
SF1 helicase motor domain. Based on these findings, the protein is predicted to
function as a **PIF1-family DNA helicase** involved in DNA replication, DNA repair
and genome stability maintenance in *Phaseolus vulgaris*.

The following wet-lab experiments are recommended to validate these predictions:

1. **Helicase activity assay** — test ATP-dependent DNA unwinding (PIF1 domain)
2. **ATPase activity assay** — confirm SF1 motor domain functionality
3. **EMSA** — verify RPA1 domains A, B and C bind single-stranded DNA
4. **Co-IP or Y2H** — identify binding partners that stabilize the protein in vivo
5. **GFP tagging** — confirm cytoplasmic/nuclear subcellular localization
6. **CRISPR or RNAi knockdown** — assess effects on DNA replication and repair
7. **Transposon activity assay** — investigate Helitron domain activity

---

## 7. References

1. Altschul, S.F., Madden, T.L., Schäffer, A.A., Zhang, J., Zhang, Z., Miller, W.,
   & Lipman, D.J. (1997). Gapped BLAST and PSI-BLAST: a new generation of protein
   database search programs. *Nucleic Acids Research*, 25(17), 3389-3402.
   https://doi.org/10.1093/nar/25.17.3389

2. Marchler-Bauer, A., Bo, Y., Han, L., He, J., Lanczycki, C.J., Lu, S., ...
   & Bryant, S.H. (2017). CDD/SPARCLE: functional classification of proteins via
   subfamily domain architectures. *Nucleic Acids Research*, 45(D1), D200-D203.
   https://doi.org/10.1093/nar/gkw1129

3. Cock, P.J.A., Antao, T., Chang, J.T., Chapman, B.A., Cox, C.J., Dalke, A., ...
   & de Hoon, M.J.L. (2009). Biopython: freely available Python tools for
   computational molecular biology and bioinformatics. *Bioinformatics*, 25(11),
   1422-1423. https://doi.org/10.1093/bioinformatics/btp163

4. Boule, J.B., & Zakian, V.A. (2006). Roles of Pif1-like helicases in the
   maintenance of genomic stability. *Nucleic Acids Research*, 34(15), 4147-4153.
   https://doi.org/10.1093/nar/gkl561

5. Wold, M.S. (1997). Replication protein A: a heterotrimeric, single-stranded
   DNA-binding protein required for eukaryotic DNA metabolism.
   *Annual Review of Biochemistry*, 66, 61-92.
   https://doi.org/10.1146/annurev.biochem.66.1.61

6. Kapitonov, V.V., & Jurka, J. (2007). Helitrons on a roll: eukaryotic
   rolling-circle transposons. *Trends in Genetics*, 23(10), 521-529.
   https://doi.org/10.1016/j.tig.2007.08.004

