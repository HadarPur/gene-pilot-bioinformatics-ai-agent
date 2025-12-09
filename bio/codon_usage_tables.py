# bio/codon_usage_tables.py
"""
Codon usage tables (normalized frequencies) for example organisms.

These tables DO NOT instruct any design protocol.
They are purely analytical: measure bias, CAI, RSCU.
"""

# Simplified usage frequencies (0–1 normalized)
# Not suitable for real design workflows – EDUCATIONAL ONLY.

ECOLI_USAGE = {
    "GCT": 0.18, "GCC": 0.40, "GCA": 0.23, "GCG": 0.19,  # Ala
    "CGT": 0.36, "CGC": 0.36, "CGA": 0.07, "CGG": 0.11, "AGA": 0.05, "AGG": 0.05,  # Arg
    "AAT": 0.47, "AAC": 0.53,  # Asn
    "GAT": 0.63, "GAC": 0.37,  # Asp
    "TGT": 0.46, "TGC": 0.54,  # Cys
    "CAA": 0.34, "CAG": 0.66,  # Gln
    "GAA": 0.68, "GAG": 0.32,  # Glu
    "GGT": 0.35, "GGC": 0.37, "GGA": 0.13, "GGG": 0.15,  # Gly
    "CAT": 0.42, "CAC": 0.58,  # His
    "ATT": 0.49, "ATC": 0.39, "ATA": 0.12,  # Ile
    "TTA": 0.14, "TTG": 0.13, "CTT": 0.13, "CTC": 0.20, "CTA": 0.07, "CTG": 0.33,  # Leu
    "AAA": 0.76, "AAG": 0.24,  # Lys
    "ATG": 1.0,  # Met (single codon)
    "TTT": 0.58, "TTC": 0.42,  # Phe
    "CCT": 0.29, "CCC": 0.32, "CCA": 0.28, "CCG": 0.11,  # Pro
    "TCT": 0.18, "TCC": 0.22, "TCA": 0.15, "TCG": 0.14, "AGT": 0.16, "AGC": 0.15,  # Ser
    "ACT": 0.25, "ACC": 0.40, "ACA": 0.22, "ACG": 0.13,  # Thr
    "TGG": 1.0,  # Trp
    "TAT": 0.57, "TAC": 0.43,  # Tyr
    "GTT": 0.36, "GTC": 0.22, "GTA": 0.18, "GTG": 0.24,  # Val
    "TAA": 0.30, "TAG": 0.24, "TGA": 0.46,  # Stop (rare in real genes)
}


HUMAN_USAGE = {
    "GCT": 0.26, "GCC": 0.40, "GCA": 0.23, "GCG": 0.11,  # Ala
    "CGT": 0.08, "CGC": 0.19, "CGA": 0.11, "CGG": 0.21, "AGA": 0.21, "AGG": 0.20,  # Arg
    "AAT": 0.47, "AAC": 0.53,  # Asn
    "GAT": 0.63, "GAC": 0.37,  # Asp
    "TGT": 0.46, "TGC": 0.54,  # Cys
    "CAA": 0.25, "CAG": 0.75,  # Gln
    "GAA": 0.58, "GAG": 0.42,  # Glu
    "GGT": 0.16, "GGC": 0.34, "GGA": 0.25, "GGG": 0.25,  # Gly
    "CAT": 0.42, "CAC": 0.58,  # His
    "ATT": 0.36, "ATC": 0.47, "ATA": 0.17,  # Ile
    "TTA": 0.07, "TTG": 0.13, "CTT": 0.13, "CTC": 0.20, "CTA": 0.07, "CTG": 0.40,  # Leu
    "AAA": 0.43, "AAG": 0.57,  # Lys
    "ATG": 1.0, # Met (single codon)
    "TTT": 0.54, "TTC": 0.46, # Phe
    "CCT": 0.28, "CCC": 0.33, "CCA": 0.27, "CCG": 0.12, # Pro
    "TCT": 0.18, "TCC": 0.22, "TCA": 0.15, "TCG": 0.11, "AGT": 0.15, "AGC": 0.19, # Ser
    "ACT": 0.23, "ACC": 0.40, "ACA": 0.28, "ACG": 0.09, # Thr
    "TGG": 1.0, # Trp
    "TAT": 0.57, "TAC": 0.43, # Tyr
    "GTT": 0.18, "GTC": 0.24, "GTA": 0.11, "GTG": 0.47, # Val
    "TAA": 0.30, "TAG": 0.24, "TGA": 0.46, # Stop (rare in real genes)
}
