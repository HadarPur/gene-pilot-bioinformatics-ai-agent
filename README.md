# GenePilot: Autonomous Bioinformatics AI Agent for Sequence Analysis & Optimization

GenePilot is a modular, multi-agent bioinformatics system that autonomously performs **sequence analysis, mutation simulation, codon-usage profiling, heuristic optimization, and structured reporting**.  
It is designed as a **scalable research platform**, suitable for computational biology, AI-for-bio startups, and academic R&D pipelines.

---

## 🎯 **Core Idea**

GenePilot acts as an **autonomous AI agent** that ingests nucleotide sequences and performs:

- **Sequence quality & composition analysis**  
- **Motif detection with IUPAC support**  
- **ORF finding (multi-frame, codon-aware)**  
- **Mutation simulation (point mutations)**  
- **Codon usage scoring (RSCU, CAI)**  
- **GC / homopolymer / stability scoring**  
- **Biological interpretation of mutations**  
- **High-level optimization suggestions**  
- **Human-readable research-style reporting**

The system is built on **independent agents**, each with a single responsibility, coordinated through a central Planner.

---

## 📌 **Goals & Scope**

### **Primary goals**
- Accept **DNA or RNA input sequences**.
- Automatically compute:
  - statistical features  
  - ORF structure  
  - motif patterns  
  - mutation effects  
  - codon usage alignment  
  - heuristic “fitness” metrics  
- Output:
  - structured Python objects  
  - full research-grade text report  
  - interpretable mutation summaries  
  - optimization feedback  

### **Non-goals (for safety & scope)**
- No automated design of functional synthetic sequences  
- No lab-protocol generation  
- No expression-level engineering  
- No actionable genetic modifications  

GenePilot is strictly an **analytical and educational tool**.

---

## 🧱 **Environment Setup**

```bash
python -m venv gp-env
source gp-env/bin/activate     # Linux/Mac
gp-env\Scripts\activate        # Windows

pip install biopython pandas numpy scikit-learn matplotlib tqdm openai
```

---

## 🏗 **System Architecture**

### 🗂 Repository Layout

```
GenePilot/
├── agents/
│   ├── planner.py        # Orchestrates all agents
│   ├── analyzer.py       # Base stats, motifs, ORFs, mutation impact
│   ├── mutator.py        # Point mutation simulation
│   ├── optimizer.py      # GC, codon usage, homopolymers (advisory only)
│   ├── fitness.py        # Heuristic scoring system
│   └── reporter.py       # Human-readable report generator
│
├── bio/
│   ├── codon_tables.py       # Standard genetic code
│   ├── codon_usage_tables.py # E. coli & Human usage profiles
│   ├── codon_usage_utils.py  # RSCU & CAI calculations
│   ├── orf_finder.py         # Multi-frame ORF detection
│   └── motifs.py             # IUPAC motif engine
│
├── app.py         # CLI entry point
├── tests/         # Unit tests for agents & utilities
└── README.md
```

---

## 🔄 **High-Level Workflow**

```
User Input
    ↓
Planner Agent
    ↓
Analyzer ─ MotifDetector ─ ORFFinder ─ CodonUsage
    ↓
Mutator → Synthetic Mutant Generation
    ↓
Fitness Agent → Scoring & Evaluation
    ↓
Optimizer → High-Level Suggestions
    ↓
Reporter → Full Research Report
```

---

## ▶️ **Running the Application**

```bash
python app.py --seq ATGGCCTTAGCGTACGTAGCTAGCTAGGCTTAA --motifs ATG,CGT --coding
```

Options:

| Flag | Description |
|------|-------------|
| `--seq` | Input DNA sequence (string) |
| `--motifs` | Comma-separated list of motifs (IUPAC supported) |
| `--coding` | Interpret sequence as coding (frame 0) |
| `--mutation-rate` | Point mutation probability (default 0.05) |
| `--min-aa-len` | Minimum ORF length to report |

---

## 📊 **Outputs**

GenePilot returns:

### 1. **Structured Python dictionary**
Containing all intermediate values.

### 2. **Research-style human-readable report**
```
=== GenePilot Report ===
1. Basic statistics
2. Motif detection
3. ORF overview
4. Mutation simulation + impact interpretation
5. Fitness scoring
6. Optimization suggestions
```

### 3. **Modular results**
Useful for downstream ML / analyses.

---

## 🧪 **Testing**

Run unit tests:

```bash
pytest tests/
```

---

## 🔧 **Extensibility Roadmap**

- Transformer-based motif detection  
- ML-driven codon usage prediction  
- Evolutionary simulation agents  
- FastAPI UI backend  
- Distributed multi-agent scaling  

---

## 🔐 **Safety Notice**

GenePilot is **analysis-only**. It does **not**:

- design new biological constructs  
- generate experimental protocols  
- assist with genetic engineering  

