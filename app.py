# app.py
import argparse
from typing import List

from agents.planner import GenePilotPlanner
from agents.reporter import Reporter


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description="GenePilot: Educational Bioinformatics AI Agent"
    )
    p.add_argument(
        "--name", type=str, default="demo",
        help="Name/label for the input sequence."
    )
    p.add_argument(
        "--seq", type=str, default=None,
        help="DNA sequence (ACGT). If omitted, a built-in demo is used."
    )
    p.add_argument(
        "--motifs", type=str, default="ATG,CGT",
        help="Comma-separated list of motifs (IUPAC-supported)."
    )
    p.add_argument(
        "--mutation-rate", type=float, default=0.05,
        help="Per-base mutation probability in [0,1]."
    )
    p.add_argument(
        "--coding", action="store_true",
        help="Treat sequence as coding (frame 0) for impact explanation."
    )
    p.add_argument(
        "--min-aa-len", type=int, default=30,
        help="Minimum amino acid length for ORFs."
    )
    return p.parse_args()


def main():
    args = parse_args()

    if args.seq is None:
        # Demo sequence
        seq = "ATGGCCTTAGCGTACGTAGCTAGCTAGGCTTAA"
    else:
        seq = args.seq

    motifs: List[str] = [m.strip() for m in args.motifs.split(",") if m.strip()]

    planner = GenePilotPlanner()
    reporter = Reporter()

    results = planner.run(
        name=args.name,
        seq=seq,
        motifs=motifs,
        mutation_rate=args.mutation_rate,
        coding=args.coding,
        min_aa_len=args.min_aa_len,
    )

    report = reporter.build_text_report(results)
    print(report)


if __name__ == "__main__":
    main()
