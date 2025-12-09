# agents/mutator.py
from typing import List, Tuple
import random

from agents.analyzer import DNASequence

_BASES = ("A", "C", "G", "T")


class MutationSimulator:
    """
    Random point mutations, purely educational.
    """

    def mutate_with_rate(
        self, dna: DNASequence, rate: float
    ) -> Tuple[DNASequence, List[Tuple[int, str, str]]]:
        """
        Mutate each position independently with probability 'rate'.
        Returns (mutated_dna, changes) with
        changes as (position, from_base, to_base).
        """
        if not (0.0 <= rate <= 1.0):
            raise ValueError("rate must be in [0, 1]")

        seq = dna.sequence
        out = list(seq)
        changes: List[Tuple[int, str, str]] = []
        for i, b in enumerate(seq):
            if random.random() < rate:
                choices = [x for x in _BASES if x != b]
                nb = random.choice(choices)
                out[i] = nb
                changes.append((i, b, nb))
        mutated = DNASequence(name=dna.name + "_mutated", sequence="".join(out))
        return mutated, changes
