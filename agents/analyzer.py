# agents/analyzer.py
from dataclasses import dataclass
from typing import List, Dict
from bio.motifs import MotifDetector
from bio.orf_finder import find_orfs
from bio.codon_tables import STANDARD_GENETIC_CODE

DNA_ALPHABET = set("ACGT")


def validate_dna(seq: str) -> str:
    """
    Normalize and validate a DNA sequence: A/C/G/T only.
    """
    s = seq.upper().replace(" ", "").replace("\n", "")
    if not s:
        raise ValueError("Empty sequence")
    invalid = {c for c in s if c not in DNA_ALPHABET}
    if invalid:
        raise ValueError(f"Invalid DNA symbols: {sorted(invalid)}")
    return s


@dataclass
class DNASequence:
    name: str
    sequence: str

    def __post_init__(self):
        self.sequence = validate_dna(self.sequence)

    @property
    def length(self) -> int:
        return len(self.sequence)

    def gc_content(self) -> float:
        gc = sum(1 for b in self.sequence if b in ("G", "C"))
        return gc / len(self.sequence)

    def window(self, start: int, end: int) -> "DNASequence":
        return DNASequence(
            name=f"{self.name}[{start}:{end}]",
            sequence=self.sequence[start:end],
        )


class ImpactExplainer:
    """
    Simple, rule-based mutation effect explanation.
    """

    def __init__(self):
        self.code = STANDARD_GENETIC_CODE

    @staticmethod
    def _transition_or_transversion(a: str, b: str) -> str:
        purines = {"A", "G"}
        pyrimidines = {"C", "T"}
        if (a in purines and b in purines) or (a in pyrimidines and b in pyrimidines):
            return "transition"
        return "transversion"

    def explain(
        self,
        original: DNASequence,
        mutated: DNASequence,
        coding: bool = False,
    ) -> str:
        if original.length != mutated.length:
            raise ValueError("Sequences must be of equal length")

        changes = [
            (i, original.sequence[i], mutated.sequence[i])
            for i in range(original.length)
            if original.sequence[i] != mutated.sequence[i]
        ]
        if not changes:
            return "No mutations; sequences are identical."

        lines: List[str] = [f"Total mutations: {len(changes)}"]
        for pos, ref, alt in changes:
            mut_type = self._transition_or_transversion(ref, alt)
            desc = f"Position {pos}: {ref}→{alt} ({mut_type})"
            if coding:
                codon_index = pos // 3
                codon_start = codon_index * 3
                if codon_start + 3 <= original.length:
                    ref_codon = original.sequence[codon_start:codon_start + 3]
                    alt_codon = mutated.sequence[codon_start:codon_start + 3]
                    aa_ref = self.code.get(ref_codon, "?")
                    aa_alt = self.code.get(alt_codon, "?")
                    if aa_ref == aa_alt:
                        effect = "synonymous (no amino acid change)"
                    elif aa_alt == "*":
                        effect = "nonsense (introduces stop codon)"
                    elif aa_ref == "*":
                        effect = "read-through (removes stop codon)"
                    else:
                        effect = "missense (amino acid substitution)"
                    desc += (
                        f"; codon {codon_index}: {ref_codon}->{alt_codon}, "
                        f"{aa_ref}->{aa_alt}, {effect}"
                    )
            lines.append(desc)

        return "\n".join(lines)


class Analyzer:
    """
    High-level analysis: basic stats, motifs, ORFs, impact.
    """

    def __init__(self):
        self.motif_detector = MotifDetector()
        self.impact_explainer = ImpactExplainer()

    def basic_stats(self, dna: DNASequence) -> Dict:
        seq = dna.sequence
        return {
            "name": dna.name,
            "length": dna.length,
            "gc_content": dna.gc_content(),
            "count_A": seq.count("A"),
            "count_C": seq.count("C"),
            "count_G": seq.count("G"),
            "count_T": seq.count("T"),
        }

    def detect_motifs(
        self, dna: DNASequence, motifs: List[str]
    ) -> Dict[str, List[int]]:
        hits: Dict[str, List[int]] = {}
        for m in motifs:
            hits[m] = self.motif_detector.find_motif(dna.sequence, m)
        return hits

    def find_orfs(self, dna: DNASequence, min_aa_len: int = 30) -> List[Dict]:
        return find_orfs(dna.sequence, min_aa_len=min_aa_len)

    def explain_mutations(
        self, original: DNASequence, mutated: DNASequence, coding: bool = False
    ) -> str:
        return self.impact_explainer.explain(original, mutated, coding=coding)
