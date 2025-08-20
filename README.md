# FOL Research with IterGen

This project explores First-Order Logic (FOL) formula generation using the IterGen library for structured language model generation.

## Project Overview

The goal is to generate FOL formulas with specific constraints:
- **Predicates**: Only `Foo` (2 arguments) and `Bar` (3 arguments)
- **Variables**: x, y, z
- **Constants**: A, B, C  
- **Quantifiers**: forall, exists
- **No function symbols**

## Setup

### Prerequisites
- Python 3.10+
- CUDA-compatible GPU (optional, for acceleration)
- Git

### Installation

1. Clone this repository:
```bash
git clone <your-repo-url>
cd Itergen_project
```

2. Create and activate a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Clone IterGen locally (due to dependency compatibility issues):
```bash
git clone https://github.com/structuredllm/itergen.git
```

## Usage

Run the main FOL generation script:
```bash
python simple_itergen_fol.py
```

## Project Structure

```
Itergen_project/
├── simple_itergen_fol.py    # Main implementation
├── requirements.txt         # Python dependencies
├── README.md               # This file
├── .gitignore             # Git ignore rules
└── itergen/               # Local IterGen clone (gitignored)
```

## Grammar Definition

The FOL grammar is defined as:
```
start: formula
formula: predicate | quantified_formula
quantified_formula: quantifier variable predicate
predicate: foo_pred | bar_pred
foo_pred: "Foo(" term "," term ")"
bar_pred: "Bar(" term "," term "," term ")"
quantifier: "forall" | "exists"
term: variable | constant
variable: "x" | "y" | "z"
constant: "A" | "B" | "C"
```

## Known Issues

- **Dependency Compatibility**: Current versions of transformers library have API changes that affect IterGen compatibility
- **Installation Method**: Using local IterGen clone due to PyPI package naming issues
- **Model Compatibility**: Testing with various HuggingFace models to find compatible versions

## Troubleshooting

### Common Error: `_get_logits_warper`
This indicates a transformers API compatibility issue. Try:
1. Downgrading transformers: `pip install transformers==4.21.0`
2. Using different model architectures
3. Checking IterGen documentation for supported versions

### GPU Issues
Ensure CUDA-compatible PyTorch is installed:
```bash
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
```

## Research Context

This work is part of ongoing research into structured generation of logical formulas using constrained language models. The specific predicate constraints (Foo/Bar with fixed arities) are designed to test the model's ability to respect syntactic and semantic constraints in formal logic generation.

## Contributing

This is a research project. For questions or collaboration, please contact the research team.

## License

Research use only. Please cite appropriately if using this work in academic publications.
