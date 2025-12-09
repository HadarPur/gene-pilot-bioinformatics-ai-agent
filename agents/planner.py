# agents/planner.py
from typing import List, Dict, Any

from agents.analyzer import DNASequence, Analyzer
from agents.mutator import MutationSimulator
from agents.fitness import SequenceFitnessEvaluator
from agents.optimizer import SequenceOptimizer


class GenePilotPlanner:
    """
    Orchestrates the full 'agent' pipeline for a single sequence.
    """

    def __init__(self):
        self.analyzer = Analyzer()
        self.mutator = MutationSimulator()
        self.fitness = SequenceFitnessEvaluator()
        self.optimizer = SequenceOptimizer()

    def run(
        self,
        name: str,
        seq: str,
        motifs: List[str],
        mutation_rate: float = 0.05,
        coding: bool = False,
        min_aa_len: int = 30,
    ) -> Dict[str, Any]:
        # Construct DNA object
        dna = DNASequence(name=name, sequence=seq)

        basic_stats = self.analyzer.basic_stats(dna)
        motif_hits = self.analyzer.detect_motifs(dna, motifs)
        orfs = self.analyzer.find_orfs(dna, min_aa_len=min_aa_len)

        mutated_dna, changes = self.mutator.mutate_with_rate(dna, mutation_rate)
        impact = self.analyzer.explain_mutations(dna, mutated_dna, coding=coding)

        fitness_scores = self.fitness.compute(dna)
        suggestions = self.optimizer.suggest(dna)

        return {
            "dna": dna,
            "mutated_dna": mutated_dna,
            "basic_stats": basic_stats,
            "motif_hits": motif_hits,
            "orfs": orfs,
            "mutations": changes,
            "impact_report": impact,
            "fitness_scores": fitness_scores,
            "optimization_suggestions": suggestions,
        }
