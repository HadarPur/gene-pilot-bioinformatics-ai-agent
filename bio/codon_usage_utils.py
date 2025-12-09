# bio/codon_usage_utils.py
from typing import Dict
from bio.codon_tables import STANDARD_GENETIC_CODE


def compute_rscu(seq: str, usage_table: Dict[str, float]) -> float:
    """
    Compute a simple codon-usage bias score:
        RSCU = mean(usage(freq_of_codon) over all codons in seq)
    This is a simplified educational metric (not real-world RSCU).
    """

    seq = seq.upper()
    codons = [seq[i:i+3] for i in range(0, len(seq) - 2, 3)]
    codons = [c for c in codons if len(c) == 3 and c in STANDARD_GENETIC_CODE]

    if not codons:
        return 0.0

    scores = []
    for codon in codons:
        if codon in usage_table:
            scores.append(usage_table[codon])
    if not scores:
        return 0.0

    return sum(scores) / len(scores)


def compute_cai(seq: str, usage_table: Dict[str, float]) -> float:
    """
    Very simplified CAI approximation:
        CAI = geometric mean of usage_table[codon] for each codon in seq
    This is NOT suitable for real design.
    """

    import math

    seq = seq.upper()
    codons = [seq[i:i+3] for i in range(0, len(seq) - 2, 3)]
    values = []

    for codon in codons:
        if codon in usage_table:
            v = usage_table[codon]
            if v > 0:
                values.append(math.log(v))

    if not values:
        return 0.0

    return math.exp(sum(values) / len(values))
