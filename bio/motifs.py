# bio/motifs.py
from typing import Dict, List
import re


class MotifDetector:
    """
    Motif detector supporting:
    - exact DNA motifs (ACGT)
    - IUPAC ambiguity codes: N, R, Y, etc.
    """

    IUPAC_MAP: Dict[str, str] = {
        "A": "A",
        "C": "C",
        "G": "G",
        "T": "T",
        "R": "[AG]",
        "Y": "[CT]",
        "S": "[GC]",
        "W": "[AT]",
        "K": "[GT]",
        "M": "[AC]",
        "B": "[CGT]",
        "D": "[AGT]",
        "H": "[ACT]",
        "V": "[ACG]",
        "N": "[ACGT]",
    }

    @classmethod
    def motif_to_regex(cls, motif: str) -> str:
        parts = []
        for c in motif.upper():
            if c not in cls.IUPAC_MAP:
                raise ValueError(f"Unsupported IUPAC symbol: {c}")
            parts.append(cls.IUPAC_MAP[c])
        return "".join(parts)

    def find_motif(self, seq: str, motif: str) -> List[int]:
        """
        Return 0-based start indices of motif occurrences in seq.
        """
        pattern = self.motif_to_regex(motif)
        regex = re.compile(pattern)
        return [m.start() for m in regex.finditer(seq)]
