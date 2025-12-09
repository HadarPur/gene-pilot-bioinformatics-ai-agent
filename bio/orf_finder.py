# bio/orf_finder.py
from typing import List, Dict
from .codon_tables import STOP_CODONS, translate_cds

START_CODON = "ATG"


def find_orfs(seq: str, min_aa_len: int = 30) -> List[Dict]:
    """
    Find forward-strand ORFs in all three frames.
    Returns a list of dicts with:
      - frame (0,1,2)
      - start (nt index)
      - end (nt index, exclusive)
      - length_nt
      - length_aa
      - protein (translated)
    """
    seq = seq.upper()
    n = len(seq)
    orfs: List[Dict] = []

    for frame in range(3):
        i = frame
        while i <= n - 3:
            codon = seq[i:i + 3]
            if codon == START_CODON:
                # Walk until stop
                j = i
                while j <= n - 3:
                    codon_j = seq[j:j + 3]
                    if codon_j in STOP_CODONS:
                        end = j + 3
                        cds = seq[i:end]
                        protein = translate_cds(cds)
                        aa_len = len(protein)
                        if aa_len >= min_aa_len:
                            orfs.append(
                                {
                                    "frame": frame,
                                    "start": i,
                                    "end": end,
                                    "length_nt": end - i,
                                    "length_aa": aa_len,
                                    "protein": protein,
                                }
                            )
                        break
                    j += 3
            i += 3

    return orfs
