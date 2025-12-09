# agents/fitness.py
from typing import Dict
from agents.analyzer import DNASequence


def longest_homopolymer(seq: str) -> int:
    """
    Length of the longest run of identical bases.
    """
    if not seq:
        return 0
    max_run = 1
    current = 1
    for i in range(1, len(seq)):
        if seq[i] == seq[i - 1]:
            current += 1
            if current > max_run:
                max_run = current
        else:
            current = 1
    return max_run


class SequenceFitnessEvaluator:
    """
    Simple heuristic 'fitness' evaluation.
    This is NOT a biological fitness, only a code-quality/robustness proxy:
      - GC in reasonable range
      - limited homopolymers
    """

    def __init__(self, gc_low: float = 0.35, gc_high: float = 0.65):
        self.gc_low = gc_low
        self.gc_high = gc_high

    def compute(self, dna: DNASequence) -> Dict:
        gc = dna.gc_content()
        L = dna.length
        hp = longest_homopolymer(dna.sequence)

        # penalties are heuristic and dimensionless
        gc_penalty = 0.0
        if gc < self.gc_low:
            gc_penalty = self.gc_low - gc
        elif gc > self.gc_high:
            gc_penalty = gc - self.gc_high

        # penalize very long homopolymers
        homopolymer_penalty = max(0.0, (hp - 6) / 10.0)

        total_penalty = gc_penalty + homopolymer_penalty
        score = max(0.0, 1.0 - total_penalty)

        return {
            "name": dna.name,
            "length": L,
            "gc_content": gc,
            "longest_homopolymer": hp,
            "gc_penalty": gc_penalty,
            "homopolymer_penalty": homopolymer_penalty,
            "overall_score": score,
        }
