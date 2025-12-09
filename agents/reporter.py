# agents/reporter.py
from typing import Dict, Any
from textwrap import indent


class Reporter:
    """
    Turns the planner results into a human-readable text report.
    """

    def build_text_report(self, results: Dict[str, Any]) -> str:
        dna = results["dna"]
        mutated = results["mutated_dna"]
        stats = results["basic_stats"]
        motif_hits = results["motif_hits"]
        orfs = results["orfs"]
        impact = results["impact_report"]
        fitness_scores = results["fitness_scores"]
        suggestions = results["optimization_suggestions"]

        lines = []

        lines.append("=== GenePilot Report ===")
        lines.append("")
        lines.append("1. Basic statistics")
        lines.append(f"  Name: {stats['name']}")
        lines.append(f"  Length: {stats['length']} bp")
        lines.append(f"  GC content: {stats['gc_content']:.3f}")
        lines.append(
            f"  Base counts: A={stats['count_A']} C={stats['count_C']} "
            f"G={stats['count_G']} T={stats['count_T']}"
        )
        lines.append("")

        lines.append("2. Motif detection")
        if not motif_hits:
            lines.append("  No motifs requested.")
        else:
            for motif, idxs in motif_hits.items():
                if idxs:
                    lines.append(f"  Motif '{motif}': {len(idxs)} hits at positions {idxs}")
                else:
                    lines.append(f"  Motif '{motif}': no hits found.")
        lines.append("")

        lines.append("3. ORF overview (forward strand)")
        if not orfs:
            lines.append("  No ORFs above threshold length.")
        else:
            for i, orf in enumerate(orfs, start=1):
                lines.append(
                    f"  ORF {i}: frame={orf['frame']}, "
                    f"start={orf['start']}, end={orf['end']}, "
                    f"length_nt={orf['length_nt']}, length_aa={orf['length_aa']}"
                )
        lines.append("")

        lines.append("4. Mutation simulation")
        lines.append(f"  Original sequence: {dna.sequence}")
        lines.append(f"  Mutated  sequence: {mutated.sequence}")
        lines.append(f"  Number of point mutations: {len(results['mutations'])}")
        lines.append("")
        lines.append("  Impact:")
        lines.append(indent(impact, prefix="    "))
        lines.append("")

        lines.append("5. Heuristic sequence 'fitness'")
        lines.append(
            f"  GC content: {fitness_scores['gc_content']:.3f} "
            f"(penalty={fitness_scores['gc_penalty']:.3f})"
        )
        lines.append(
            f"  Longest homopolymer: {fitness_scores['longest_homopolymer']} "
            f"(penalty={fitness_scores['homopolymer_penalty']:.3f})"
        )
        lines.append(f"  Overall heuristic score: {fitness_scores['overall_score']:.3f}")
        lines.append("")

        lines.append("6. Optimization suggestions (high-level, non-design)")
        lines.append(indent(suggestions, prefix="  "))
        lines.append("")

        return "\n".join(lines)
