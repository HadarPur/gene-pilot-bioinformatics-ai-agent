# agents/optimizer.py
from textwrap import wrap
from agents.analyzer import DNASequence
from agents.fitness import SequenceFitnessEvaluator

from bio.codon_usage_tables import ECOLI_USAGE, HUMAN_USAGE
from bio.codon_usage_utils import compute_rscu, compute_cai

class SequenceOptimizer:
    """
    High-level advisory 'optimizer'.

    It does NOT output new synthetic sequences.
    It only explains where GC/homopolymer properties could be improved.
    """

    def __init__(self):
        self.fitness = SequenceFitnessEvaluator()

    def suggest(self, dna: DNASequence) -> str:
        scores = self.fitness.compute(dna)
        gc = scores["gc_content"]
        hp = scores["longest_homopolymer"]
        score = scores["overall_score"]

        # Codon usage (if coding)
        seq = dna.sequence
        rscu_ecoli = compute_rscu(seq, ECOLI_USAGE)
        rscu_human = compute_rscu(seq, HUMAN_USAGE)
        cai_ecoli = compute_cai(seq, ECOLI_USAGE)
        cai_human = compute_cai(seq, HUMAN_USAGE)

        lines = []
        lines.append(
            f"Sequence '{dna.name}' length={dna.length}, GC={gc:.3f}, "
            f"longest homopolymer={hp}, heuristic score={score:.3f}."
        )

        if gc < 0.35:
            lines.append(
                "GC content is relatively low. In many contexts, slightly increasing GC content "
                "can improve duplex stability, but excessive GC can introduce secondary structure."
            )
        elif gc > 0.65:
            lines.append(
                "GC content is relatively high. Slightly reducing GC content may improve synthesis "
                "and amplification reliability."
            )
        else:
            lines.append(
                "GC content is in a moderate range. This is generally favorable for stability and synthesis."
            )

        if hp > 6:
            lines.append(
                "There are long homopolymer runs (>6 bases). These can cause slippage during sequencing "
                "or amplification; consider breaking them up in a real design context."
            )
        else:
            lines.append(
                "Homopolymer runs are modest. This typically reduces sequencing and PCR slippage issues."
            )

        lines.append(
            "Note: This optimizer is advisory only and does not produce concrete synthetic designs. "
            "Real-world synthetic constructs must be designed and reviewed with appropriate tools and expertise."
        )

        lines.append(
            f"Codon-usage (educational metrics): "
            f"RSCU_Ecoli={rscu_ecoli:.3f}, RSCU_Human={rscu_human:.3f}, "
            f"CAI_Ecoli={cai_ecoli:.3f}, CAI_Human={cai_human:.3f}."
        )

        lines.append(
            "Interpretation: Values closer to 1.0 indicate stronger alignment with the organism's "
            "codon-usage pattern. This system does not modify sequences or provide optimization designs."
        )

        return "\n".join(wrap(" ".join(lines), width=100))
